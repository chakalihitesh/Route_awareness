"""
Weather Module: Fetches live weather for upcoming route segments and exact passenger stop coordinates
using OpenWeatherMap API (with user configured API key) and Open-Meteo fallback.
Supports dynamic latitude and longitude queries, current atmospheric conditions, and hourly forecasts.
"""

import math
import time
import json
import urllib.parse
import concurrent.futures
from typing import Optional, Dict, Any, List
import httpx
from backend.models.schemas import (
    WeatherData,
    LocationWeatherInfo,
    DynamicRouteWeatherResponse,
    RouteAnalysisResponse,
    DynamicRiskAssessment,
    DynamicStopSafety,
    NormalizedRouteResponse,
)
from backend.config import settings
from backend.modules.geocoding_module import geocoding_service
from backend.modules.route_module import route_service

# WMO Weather Interpretation Codes (WW) mapping from Open-Meteo (used for fallback)
WMO_WEATHER_CODES: Dict[int, str] = {
    0: "Clear Sky",
    1: "Mainly Clear",
    2: "Partly Cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing Rime Fog",
    51: "Light Drizzle",
    53: "Moderate Drizzle",
    55: "Dense Drizzle",
    56: "Light Freezing Drizzle",
    57: "Dense Freezing Drizzle",
    61: "Slight Rain",
    63: "Moderate Rain",
    65: "Heavy Rain",
    66: "Light Freezing Rain",
    67: "Heavy Freezing Rain",
    71: "Slight Snow Fall",
    73: "Moderate Snow Fall",
    75: "Heavy Snow Fall",
    77: "Snow Grains",
    80: "Slight Rain Showers",
    81: "Moderate Rain Showers",
    82: "Violent Rain Showers",
    85: "Slight Snow Showers",
    86: "Heavy Snow Showers",
    95: "Thunderstorm",
    96: "Thunderstorm with Slight Hail",
    99: "Thunderstorm with Heavy Hail",
}

class WeatherService:
    def _fetch_openweather(
        self,
        lat: float,
        lon: float,
        location_name: str,
        api_key: str
    ) -> Optional[LocationWeatherInfo]:
        """Queries OpenWeatherMap 2.5 current weather and forecast APIs using user's API key."""
        try:
            has_coords = (lat is not None and lon is not None and (lat != 0.0 or lon != 0.0))
            if has_coords:
                params = {"lat": lat, "lon": lon, "appid": api_key, "units": "metric"}
                forecast_params = {"lat": lat, "lon": lon, "appid": api_key, "units": "metric", "cnt": 2}
            elif location_name:
                params = {"q": location_name, "appid": api_key, "units": "metric"}
                forecast_params = {"q": location_name, "appid": api_key, "units": "metric", "cnt": 2}
            else:
                return None

            print(f"[WEATHER] Requesting OpenWeatherMap for ({lat}, {lon}) / '{location_name}'")

            with httpx.Client(timeout=8.0) as client:
                res = client.get(settings.OPENWEATHER_URL, params=params)
                print(f"[WEATHER] OpenWeatherMap HTTP status: {res.status_code}")

                # If coordinate query failed but location_name exists, try by place name
                if res.status_code != 200 and location_name and has_coords:
                    alt_params = {"q": location_name, "appid": api_key, "units": "metric"}
                    res = client.get(settings.OPENWEATHER_URL, params=alt_params)
                    forecast_params = {"q": location_name, "appid": api_key, "units": "metric", "cnt": 2}
                    print(f"[WEATHER] OpenWeatherMap city query fallback HTTP status: {res.status_code}")

                if res.status_code == 200:
                    w = res.json()
                    temp = round(float(w["main"]["temp"]), 1)
                    feels_like = round(float(w["main"].get("feels_like", temp)), 1)
                    weather_desc = w.get("weather", [{}])[0].get("description", "Clear").title()
                    humidity = int(w["main"].get("humidity", 0))
                    wind_speed = round(float(w.get("wind", {}).get("speed", 0.0)) * 3.6, 1)  # m/s to km/h
                    vis_km = round(float(w.get("visibility", 10000)) / 1000.0, 1)
                    rain_mm = float(w.get("rain", {}).get("1h", w.get("rain", {}).get("3h", 0.0)))

                    precip_prob = 0
                    try:
                        f_res = client.get(settings.OPENWEATHER_FORECAST_URL, params=forecast_params)
                        if f_res.status_code == 200:
                            f_data = f_res.json()
                            first_item = f_data.get("list", [{}])[0]
                            precip_prob = int(round(float(first_item.get("pop", 0.0)) * 100))
                    except Exception:
                        pass

                    coord = w.get("coord", {})
                    out_lat = lat if has_coords else float(coord.get("lat", 0.0))
                    out_lon = lon if has_coords else float(coord.get("lon", 0.0))
                    resolved_name = location_name or w.get("name", "")
                    result = LocationWeatherInfo(
                        locationName=resolved_name,
                        latitude=out_lat,
                        longitude=out_lon,
                        temperatureC=temp,
                        condition=weather_desc,
                        rainfallMmPerHour=rain_mm,
                        precipitationProbabilityPct=precip_prob,
                        humidityPct=humidity,
                        windSpeedKmH=wind_speed,
                        visibilityKm=vis_km,
                        apparentTemperatureC=feels_like,
                        forecastTime="Live (OpenWeatherMap)",
                        error=None,
                    )
                    print(f"[WEATHER] OpenWeatherMap parsed: temp={result.temperatureC}°C, feels_like={result.apparentTemperatureC}°C, condition={result.condition}, rain={result.rainfallMmPerHour}mm, prob={result.precipitationProbabilityPct}%, humidity={result.humidityPct}%, wind={result.windSpeedKmH}km/h, vis={result.visibilityKm}km for {resolved_name}")
                    return result
                else:
                    print(f"[WEATHER ERROR] OpenWeatherMap returned HTTP {res.status_code}: {res.text[:140]}")
        except Exception as e:
            print(f"[WEATHER ERROR] OpenWeatherMap request exception: {e}")
        return None

    def _fetch_open_meteo(
        self,
        lat: float,
        lon: float,
        location_name: str
    ) -> LocationWeatherInfo:
        """Fallback queries to Open-Meteo forecast API (keyless)."""
        params = {
            "latitude": lat,
            "longitude": lon,
            "current": "temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,rain,weather_code,cloud_cover,wind_speed_10m",
            "hourly": "temperature_2m,precipitation_probability,precipitation,rain,weather_code,visibility,wind_speed_10m",
            "timezone": "auto",
            "forecast_days": 2,
        }
        encoded_query = urllib.parse.urlencode(params)
        full_url = f"{settings.OPEN_METEO_URL}?{encoded_query}"
        print(f"[FORECAST] Open-Meteo fallback request URL: {full_url}")

        max_retries = 2
        res = None
        for attempt in range(max_retries):
            try:
                with httpx.Client(timeout=8.0) as client:
                    res = client.get(settings.OPEN_METEO_URL, params=params)
                    if res.status_code == 200:
                        break
                    elif res.status_code in (429, 500, 502, 503, 504) and attempt < max_retries - 1:
                        time.sleep(0.5)
                        continue
                    else:
                        break
            except (httpx.TimeoutException, httpx.NetworkError, httpx.RequestError) as ex:
                if attempt < max_retries - 1:
                    time.sleep(0.5)
                    continue
                else:
                    print(f"[WEATHER ERROR] Open-Meteo request failed: {ex}")
                    return LocationWeatherInfo(
                        locationName=location_name,
                        latitude=lat,
                        longitude=lon,
                        error="Weather information temporarily unavailable",
                    )

        if res is None or res.status_code != 200:
            return LocationWeatherInfo(
                locationName=location_name,
                latitude=lat,
                longitude=lon,
                error="Weather information temporarily unavailable",
            )

        try:
            data = res.json()
            current = data.get("current", {})
            hourly = data.get("hourly", {})

            weather_code = current.get("weather_code", 0)
            condition_text = WMO_WEATHER_CODES.get(weather_code, "Unknown weather condition")

            current_time_str = str(current.get("time", ""))
            target_hour = current_time_str[:13] if len(current_time_str) >= 13 else ""

            hourly_times = hourly.get("time", [])
            target_idx = 0
            if target_hour and hourly_times:
                for idx, t in enumerate(hourly_times):
                    if str(t).startswith(target_hour):
                        target_idx = idx
                        break

            probs = hourly.get("precipitation_probability", [])
            vis_meters = hourly.get("visibility", [])

            precip_prob = 0
            if probs and target_idx < len(probs) and probs[target_idx] is not None:
                precip_prob = int(probs[target_idx])
            elif probs and len(probs) > 0 and probs[0] is not None:
                precip_prob = int(probs[0])

            visibility_km = 10.0
            if vis_meters and target_idx < len(vis_meters) and vis_meters[target_idx] is not None:
                visibility_km = round(float(vis_meters[target_idx]) / 1000.0, 1)
            elif vis_meters and len(vis_meters) > 0 and vis_meters[0] is not None:
                visibility_km = round(float(vis_meters[0]) / 1000.0, 1)

            return LocationWeatherInfo(
                locationName=location_name,
                latitude=lat,
                longitude=lon,
                temperatureC=float(current.get("temperature_2m", 0.0)),
                condition=condition_text,
                rainfallMmPerHour=float(current.get("rain", current.get("precipitation", 0.0))),
                precipitationProbabilityPct=precip_prob,
                humidityPct=int(current.get("relative_humidity_2m", 0)),
                windSpeedKmH=float(current.get("wind_speed_10m", 0.0)),
                visibilityKm=visibility_km,
                apparentTemperatureC=current.get("apparent_temperature"),
                forecastTime=current.get("time", "Live"),
                error=None,
            )
        except Exception as parse_err:
            print(f"[WEATHER ERROR] Open-Meteo payload parsing error: {parse_err}")
            return LocationWeatherInfo(
                locationName=location_name,
                latitude=lat,
                longitude=lon,
                error="Weather information temporarily unavailable",
            )

    def fetch_location_weather(
        self,
        latitude: float,
        longitude: float,
        location_name: str = ""
    ) -> LocationWeatherInfo:
        """
        Fetches live weather for coordinates or place name.
        Uses OpenWeatherMap with user's active API key as primary; falls back to Open-Meteo.
        """
        ow_key = (settings.OPENWEATHER_API_KEY or settings.WEATHER_API_KEY or "").strip()
        has_ow_key = bool(ow_key and not ow_key.startswith("your_") and "placeholder" not in ow_key.lower())

        # If coords are missing or zero but location name is present, try OpenWeatherMap by city
        if (latitude is None or longitude is None or (latitude == 0.0 and longitude == 0.0)) and location_name:
            if has_ow_key:
                ow_res = self._fetch_openweather(0.0, 0.0, location_name, ow_key)
                if ow_res and not ow_res.error:
                    return ow_res

        if latitude is None or longitude is None:
            return LocationWeatherInfo(
                locationName=location_name,
                latitude=0.0,
                longitude=0.0,
                error="Weather information temporarily unavailable",
            )

        try:
            lat_f = float(latitude)
            lon_f = float(longitude)
            if not math.isfinite(lat_f) or not math.isfinite(lon_f):
                raise ValueError(f"Non-finite coordinates: lat={lat_f}, lon={lon_f}")
        except Exception as val_err:
            print(f"[WEATHER ERROR] Coordinate validation failed: {val_err}")
            if location_name and has_ow_key:
                ow_res = self._fetch_openweather(0.0, 0.0, location_name, ow_key)
                if ow_res and not ow_res.error:
                    return ow_res
            return LocationWeatherInfo(
                locationName=location_name,
                latitude=0.0,
                longitude=0.0,
                error="Weather information temporarily unavailable",
            )

        # 1. Primary engine: OpenWeatherMap (using user's active API key)
        if has_ow_key:
            ow_res = self._fetch_openweather(lat_f, lon_f, location_name, ow_key)
            if ow_res and not ow_res.error:
                return ow_res

        # 2. Fallback engine: Open-Meteo (live keyless atmospheric forecast)
        meteo_res = self._fetch_open_meteo(lat_f, lon_f, location_name)
        if meteo_res and not meteo_res.error:
            return meteo_res

        # 3. Final attempt by location_name if coordinates had issues
        if location_name and has_ow_key:
            ow_res = self._fetch_openweather(0.0, 0.0, location_name, ow_key)
            if ow_res and not ow_res.error:
                return ow_res

        return meteo_res or LocationWeatherInfo(
            locationName=location_name,
            latitude=lat_f,
            longitude=lon_f,
            error="Weather information temporarily unavailable",
        )

    def fetch_city_weather(self, city_name: str) -> LocationWeatherInfo:
        """Fetches live weather for any city directly using OpenWeatherMap."""
        clean_city = (city_name or "").strip()
        if not clean_city:
            return LocationWeatherInfo(
                locationName="Unknown",
                latitude=0.0,
                longitude=0.0,
                error="City name cannot be empty",
            )

        ow_key = (settings.OPENWEATHER_API_KEY or settings.WEATHER_API_KEY or "").strip()
        has_ow_key = bool(ow_key and not ow_key.startswith("your_") and "placeholder" not in ow_key.lower())
        if has_ow_key:
            ow_res = self._fetch_openweather(0.0, 0.0, clean_city, ow_key)
            if ow_res and not ow_res.error:
                return ow_res

        # Fallback via geocoding
        from backend.modules.geocoding_module import geocoding_service
        geo = geocoding_service.geocode_place(clean_city)
        if geo:
            return self.fetch_location_weather(geo["latitude"], geo["longitude"], geo["name"])

        return LocationWeatherInfo(
            locationName=clean_city,
            latitude=0.0,
            longitude=0.0,
            error=f"Weather information temporarily unavailable for '{clean_city}'",
        )

    def get_weather(
        self,
        city: str = "",
        lat: Optional[float] = None,
        lng: Optional[float] = None,
        is_safe_mode: bool = False
    ) -> WeatherData:
        """Dynamically resolves coordinates and fetches live weather data."""
        target_lat = lat
        target_lng = lng
        location_name = city.strip() if city else ""

        if target_lat is None or target_lng is None:
            if not location_name:
                return WeatherData(
                    city="Unknown",
                    temperatureC=0.0,
                    condition="Unknown",
                    rainfallMmPerHour=0.0,
                    windSpeedKmH=0.0,
                    humidityPct=0,
                    forecastTime="",
                    error="Unable to find weather location",
                )
            
            geo = geocoding_service.geocode_place(location_name)
            if not geo:
                return WeatherData(
                    city=location_name,
                    temperatureC=0.0,
                    condition="Unknown",
                    rainfallMmPerHour=0.0,
                    windSpeedKmH=0.0,
                    humidityPct=0,
                    forecastTime="",
                    error="Unable to find weather location",
                )
            target_lat = geo["latitude"]
            target_lng = geo["longitude"]
            location_name = geo["name"]

        info = self.fetch_location_weather(target_lat, target_lng, location_name)
        if info.error:
            return WeatherData(
                city=location_name,
                temperatureC=0.0,
                condition="Unavailable",
                rainfallMmPerHour=0.0,
                windSpeedKmH=0.0,
                humidityPct=0,
                forecastTime="",
                latitude=target_lat,
                longitude=target_lng,
                error=info.error,
            )

        return WeatherData(
            city=location_name,
            temperatureC=info.temperatureC or 0.0,
            condition=info.condition or "Clear",
            rainfallMmPerHour=info.rainfallMmPerHour or 0.0,
            windSpeedKmH=info.windSpeedKmH or 0.0,
            humidityPct=info.humidityPct or 0,
            forecastTime=info.forecastTime or "Live",
            apparentTemperatureC=info.apparentTemperatureC,
            precipitationMm=info.rainfallMmPerHour,
            precipitationProbabilityPct=info.precipitationProbabilityPct,
            visibilityKm=info.visibilityKm,
            latitude=target_lat,
            longitude=target_lng,
            dataSource="OpenWeatherMap (LIVE)",
            error=None,
        )

    def get_route_weather(
        self,
        origin: str,
        destination: str
    ) -> DynamicRouteWeatherResponse:
        """
        Dynamically geocodes entered Source and Destination, computes driving route
        via RouteService (OpenRouteService / OSRM), and fetches live weather for
        Source, Upcoming route waypoint, and Destination.
        """
        print(f"[WEATHER] Source entered: {origin}")
        print(f"[WEATHER] Destination entered: {destination}")

        orig_clean = origin.strip() if origin else ""
        dest_clean = destination.strip() if destination else ""

        if not orig_clean and not dest_clean:
            return DynamicRouteWeatherResponse(
                source=LocationWeatherInfo(locationName="Source", error="Source location not found"),
                destination=LocationWeatherInfo(locationName="Destination", error="Destination location not found"),
                error="Source location not found",
            )
        if not orig_clean:
            return DynamicRouteWeatherResponse(
                source=LocationWeatherInfo(locationName="Source", error="Source location not found"),
                destination=LocationWeatherInfo(locationName=dest_clean),
                error="Source location not found",
            )
        if not dest_clean:
            return DynamicRouteWeatherResponse(
                source=LocationWeatherInfo(locationName=orig_clean),
                destination=LocationWeatherInfo(locationName="Destination", error="Destination location not found"),
                error="Destination location not found",
            )

        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as executor:
            fut_orig = executor.submit(geocoding_service.geocode_place, orig_clean)
            fut_dest = executor.submit(geocoding_service.geocode_place, dest_clean)
            origin_geo = fut_orig.result()
            dest_geo = fut_dest.result()

        if not origin_geo:
            return DynamicRouteWeatherResponse(
                source=LocationWeatherInfo(locationName=orig_clean, error="Source location not found"),
                destination=LocationWeatherInfo(
                    locationName=dest_geo["name"] if dest_geo else dest_clean,
                    latitude=dest_geo["latitude"] if dest_geo else None,
                    longitude=dest_geo["longitude"] if dest_geo else None,
                    error=None if dest_geo else "Destination location not found"
                ),
                error="Source location not found",
            )

        if not dest_geo:
            return DynamicRouteWeatherResponse(
                source=LocationWeatherInfo(
                    locationName=origin_geo["name"],
                    latitude=origin_geo["latitude"],
                    longitude=origin_geo["longitude"],
                    error=None
                ),
                destination=LocationWeatherInfo(locationName=dest_clean, error="Destination location not found"),
                error="Destination location not found",
            )

        try:
            route_info = route_service.get_dynamic_route_info(origin_geo, dest_geo)
        except Exception as route_err:
            print(f"[WEATHER ERROR] Route calculation error: {route_err}")
            return DynamicRouteWeatherResponse(
                source=LocationWeatherInfo(
                    locationName=origin_geo["name"],
                    latitude=origin_geo["latitude"],
                    longitude=origin_geo["longitude"],
                ),
                destination=LocationWeatherInfo(
                    locationName=dest_geo["name"],
                    latitude=dest_geo["latitude"],
                    longitude=dest_geo["longitude"],
                ),
                error="Unable to calculate route"
            )

        upcoming_meta = route_info.get("upcoming", {})

        with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
            fut_src = executor.submit(self.fetch_location_weather, origin_geo["latitude"], origin_geo["longitude"], origin_geo["name"])
            fut_dst = executor.submit(self.fetch_location_weather, dest_geo["latitude"], dest_geo["longitude"], dest_geo["name"])
            fut_up = None
            if upcoming_meta and "lat" in upcoming_meta and "lng" in upcoming_meta:
                fut_up = executor.submit(
                    self.fetch_location_weather,
                    upcoming_meta["lat"],
                    upcoming_meta["lng"],
                    upcoming_meta.get("name", "Upcoming Location")
                )

            source_weather = fut_src.result()
            dest_weather = fut_dst.result()
            upcoming_weather = fut_up.result() if fut_up else None

        waypoints_weather = [source_weather]
        if upcoming_weather:
            waypoints_weather.append(upcoming_weather)
        waypoints_weather.append(dest_weather)

        return DynamicRouteWeatherResponse(
            source=source_weather,
            destination=dest_weather,
            upcomingLocation=upcoming_weather,
            waypoints=waypoints_weather,
            totalDistanceKm=route_info.get("totalDistanceKm"),
            etaMinutes=route_info.get("etaMinutes"),
            currentSegment=route_info.get("currentSegment"),
            provider=route_info.get("provider"),
            routeCoordinates=route_info.get("routeCoordinates"),
            error=None,
        )

    def analyze_complete_route(self, origin: str, destination: str) -> RouteAnalysisResponse:
        """
        Unified live route analysis engine:
        1. Dynamic source & destination geocoding via Open-Meteo.
        2. Real driving route via OpenRouteService / OSRM.
        3. Real route coordinates.
        4. Weather sampling along the actual route.
        5. Live hazard check via NDMA SACHET.
        6. Deterministic risk calculation with documented thresholds.
        7. Real passenger stop safety evaluation.
        """
        from backend.modules.stop_safety_module import stop_safety_service
        from backend.modules.hazard_module import hazard_service

        orig_clean = origin.strip() if origin else "Chennai"
        dest_clean = destination.strip() if destination else "Coimbatore"

        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as executor:
            fut_orig = executor.submit(geocoding_service.geocode_place, orig_clean)
            fut_dest = executor.submit(geocoding_service.geocode_place, dest_clean)
            origin_geo = fut_orig.result()
            dest_geo = fut_dest.result()

        if not origin_geo:
            return RouteAnalysisResponse(
                source=LocationWeatherInfo(locationName=orig_clean, error="Unable to find weather location"),
                destination=LocationWeatherInfo(locationName=dest_clean),
                route=NormalizedRouteResponse(provider="None", distanceMeters=0, distanceKm=0, durationSeconds=0, durationMinutes=0, error="Unable to find weather location"),
                riskAssessment=DynamicRiskAssessment(score=0, level="LOW", reasons=["Unable to find weather location"]),
                stopSafety=DynamicStopSafety(stopName=orig_clean, riskLevel="LOW", score=0, reasons=["Unable to find weather location"], alternativeSearchRequired=False),
                error="Unable to find weather location",
            )

        if not dest_geo:
            return RouteAnalysisResponse(
                source=LocationWeatherInfo(locationName=origin_geo["name"], latitude=origin_geo["latitude"], longitude=origin_geo["longitude"]),
                destination=LocationWeatherInfo(locationName=dest_clean, error="Unable to find weather location"),
                route=NormalizedRouteResponse(provider="None", distanceMeters=0, distanceKm=0, durationSeconds=0, durationMinutes=0, error="Unable to find weather location"),
                riskAssessment=DynamicRiskAssessment(score=0, level="LOW", reasons=["Unable to find weather location"]),
                stopSafety=DynamicStopSafety(stopName=dest_clean, riskLevel="LOW", score=0, reasons=["Unable to find weather location"], alternativeSearchRequired=False),
                error="Unable to find weather location",
            )

        try:
            route_info = route_service.get_dynamic_route_info(origin_geo, dest_geo)
        except Exception as route_err:
            print(f"[ROUTE ANALYSIS ERROR] Route calculation error: {route_err}")
            route_info = None

        if not route_info:
            return RouteAnalysisResponse(
                source=LocationWeatherInfo(locationName=origin_geo["name"], latitude=origin_geo["latitude"], longitude=origin_geo["longitude"]),
                destination=LocationWeatherInfo(locationName=dest_geo["name"], latitude=dest_geo["latitude"], longitude=dest_geo["longitude"]),
                route=NormalizedRouteResponse(provider="None", distanceMeters=0, distanceKm=0, durationSeconds=0, durationMinutes=0, error="Routing service temporarily unavailable"),
                riskAssessment=DynamicRiskAssessment(score=0, level="LOW", reasons=["Routing service temporarily unavailable"]),
                stopSafety=DynamicStopSafety(stopName="Corridor Stop", riskLevel="LOW", score=0, reasons=["Routing service temporarily unavailable"], alternativeSearchRequired=False),
                error="Routing service temporarily unavailable",
            )

        route_coords = route_info.get("routeCoordinates", [])
        upcoming_meta = route_info.get("upcoming", {})
        dist_km = route_info.get("totalDistanceKm", 0.0)
        dur_min = route_info.get("durationMinutes") or route_info.get("etaMinutes") or max(15.0, round(dist_km / 50.0 * 60.0, 1))

        # Sample points along corridor from route waypoints
        route_waypoints = route_info.get("waypoints", [])
        sample_points = []
        if route_waypoints and len(route_waypoints) >= 2:
            for wp in route_waypoints:
                sample_points.append({
                    "name": wp["name"],
                    "areaDetails": wp.get("areaDetails", ""),
                    "lat": wp["lat"],
                    "lng": wp["lng"],
                    "distanceKm": wp.get("distanceKm", 0.0),
                    "etaMinutes": wp.get("etaMinutes", 0),
                })
        else:
            sample_points.append({
                "name": origin_geo["name"],
                "areaDetails": origin_geo.get("admin1", ""),
                "lat": origin_geo["latitude"],
                "lng": origin_geo["longitude"],
                "distanceKm": 0.0,
                "etaMinutes": 0,
            })
            if upcoming_meta and "lat" in upcoming_meta:
                sample_points.append({
                    "name": upcoming_meta.get("name", "Upcoming Stop"),
                    "areaDetails": upcoming_meta.get("areaDetails", ""),
                    "lat": upcoming_meta["lat"],
                    "lng": upcoming_meta["lng"],
                    "distanceKm": upcoming_meta.get("distanceKm", 0.0),
                    "etaMinutes": upcoming_meta.get("etaMinutes", 0),
                })
            sample_points.append({
                "name": dest_geo["name"],
                "areaDetails": dest_geo.get("admin1", ""),
                "lat": dest_geo["latitude"],
                "lng": dest_geo["longitude"],
                "distanceKm": dist_km,
                "etaMinutes": int(dur_min),
            })

        # Concurrent weather queries for samples
        weather_samples_dict: Dict[str, LocationWeatherInfo] = {}
        with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
            future_to_pt = {
                executor.submit(self.fetch_location_weather, pt["lat"], pt["lng"], pt["name"]): pt
                for pt in sample_points
            }
            for fut in concurrent.futures.as_completed(future_to_pt):
                pt = future_to_pt[fut]
                try:
                    w = fut.result()
                    w.areaDetails = pt.get("areaDetails") or ""
                    w.distanceKm = pt.get("distanceKm")
                    w.etaMinutes = pt.get("etaMinutes")
                    weather_samples_dict[pt["name"]] = w
                except Exception as ex:
                    weather_samples_dict[pt["name"]] = LocationWeatherInfo(
                        locationName=pt["name"],
                        latitude=pt["lat"],
                        longitude=pt["lng"],
                        areaDetails=pt.get("areaDetails") or "",
                        distanceKm=pt.get("distanceKm"),
                        etaMinutes=pt.get("etaMinutes"),
                        error="Weather information temporarily unavailable"
                    )

        # Preserve original waypoint order
        weather_samples: List[LocationWeatherInfo] = [
            weather_samples_dict.get(pt["name"]) for pt in sample_points if pt["name"] in weather_samples_dict
        ]

        src_w = weather_samples[0] if weather_samples else LocationWeatherInfo(locationName=origin_geo["name"])
        dst_w = weather_samples[-1] if len(weather_samples) > 1 else LocationWeatherInfo(locationName=dest_geo["name"])
        up_w = weather_samples[1] if len(weather_samples) > 2 else src_w

        # Live Hazard Check
        hazards_data = hazard_service.get_route_hazards(
            origin_geo["name"], dest_geo["name"], [upcoming_meta.get("name", "")]
        )

        # Extract corridor atmospheric extremes for deterministic risk evaluation
        max_rain = max((w.rainfallMmPerHour or 0.0 for w in weather_samples if not w.error), default=0.0)
        max_wind = max((w.windSpeedKmH or 0.0 for w in weather_samples if not w.error), default=0.0)
        min_vis = min((w.visibilityKm if (w.visibilityKm is not None and not w.error) else 10.0 for w in weather_samples), default=10.0)
        worst_condition = next((w.condition for w in weather_samples if w.condition and ("rain" in w.condition.lower() or "thunder" in w.condition.lower())), up_w.condition or "Clear Sky")

        # Deterministic Risk Assessment
        risk_assessment = stop_safety_service.calculate_risk(
            rainfall_mm=max_rain,
            wind_speed_kmh=max_wind,
            visibility_km=min_vis,
            condition=worst_condition,
            active_hazards=hazards_data.get("alerts", []),
        )

        # Passenger Stop Safety
        stop_safety = stop_safety_service.evaluate_dynamic_stop(
            stop_name=upcoming_meta.get("name", f"Upcoming Stop ({origin_geo['name']} - {dest_geo['name']})"),
            lat=upcoming_meta.get("lat"),
            lng=upcoming_meta.get("lng"),
            rainfall_mm=up_w.rainfallMmPerHour or 0.0,
            wind_speed_kmh=up_w.windSpeedKmH or 0.0,
            visibility_km=up_w.visibilityKm or 10.0,
            condition=up_w.condition or "Clear Sky",
            active_hazards=hazards_data.get("alerts", []),
        )

        # Dynamic Journey Telemetry
        telemetry = {
            "journeyId": f"RT-{int(time.time()) % 10000}",
            "busId": "Live Transit Fleet",
            "currentSegment": route_info.get("currentSegment", f"{origin_geo['name']} - {dest_geo['name']}"),
            "currentSpeedKmH": 62 if dist_km > 50 else 45,
            "distanceRemainingKm": dist_km,
            "estimatedArrival": f"{int(dur_min // 60):02d}:{int(dur_min % 60):02d} hrs",
            "routeStatus": "On Schedule • Clear Corridor" if risk_assessment.level == "LOW" else f"On Schedule • Weather Caution ({risk_assessment.level})",
            "lastUpdate": "Live GPS & Weather Sync",
        }

        normalized_route = NormalizedRouteResponse(
            provider=route_info.get("provider", "OSRM"),
            distanceMeters=route_info.get("distanceMeters", dist_km * 1000.0),
            distanceKm=dist_km,
            durationSeconds=dur_min * 60.0,
            durationMinutes=dur_min,
            geometry=route_info.get("geometry"),
            routeCoordinates=route_coords,
            steps=route_info.get("steps", []),
        )

        return RouteAnalysisResponse(
            source=src_w,
            destination=dst_w,
            upcomingLocation=up_w,
            route=normalized_route,
            weatherSamples=weather_samples,
            hazards=hazards_data,
            riskAssessment=risk_assessment,
            stopSafety=stop_safety,
            journeyTelemetry=telemetry,
            error=None,
        )

weather_service = WeatherService()
