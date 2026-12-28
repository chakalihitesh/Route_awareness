"""
Route Module: Responsible for live driving route calculations, distance, duration,
route geometry, turn-by-turn steps, and upcoming stop detection.
Powered by:
  1. OpenRouteService (when OPENROUTESERVICE_API_KEY is available)
  2. OSRM (Open Source Routing Machine - free public routing fallback, no API key required)
Zero Google Maps / Google Routes dependencies.
"""

import math
import time
from typing import Optional, Dict, Any, List
import httpx
from backend.models.schemas import UpcomingLocationResponse, RouteResponse, RoutePoint
from backend.config import settings

def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Haversine geodesic fallback distance between two coordinate pairs."""
    R = 6371.0
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return round(R * c * 1.25, 1)

_REVERSE_GEO_CACHE: Dict[str, Dict[str, str]] = {}

def downsample_coordinates(coords: List[Dict[str, float]], max_points: int = 600) -> List[Dict[str, float]]:
    """Crops and uniformly downsamples coordinates for high-speed transfer and SVG mapping."""
    if len(coords) <= max_points:
        return coords
    step = math.ceil(len(coords) / max_points)
    sampled = [coords[i] for i in range(0, len(coords) - 1, step)]
    sampled.append(coords[-1])
    return sampled

def reverse_geocode_point_details(lat: float, lng: float, fallback_name: str = "") -> Dict[str, str]:
    """
    Fast reverse-geocoding of sampled corridor points using OpenWeather Geo API.
    Returns: {"name": str, "area": str}
    """
    cache_key = f"{round(lat, 2)}_{round(lng, 2)}"
    if cache_key in _REVERSE_GEO_CACHE:
        return _REVERSE_GEO_CACHE[cache_key]

    api_key = (settings.OPENWEATHER_API_KEY or "").strip()
    if api_key:
        try:
            url = f"http://api.openweathermap.org/geo/1.0/reverse?lat={lat}&lon={lng}&limit=1&appid={api_key}"
            with httpx.Client(timeout=1.5) as client:
                res = client.get(url)
                if res.status_code == 200:
                    data = res.json()
                    if data and isinstance(data, list):
                        item = data[0]
                        name = item.get("name")
                        state = item.get("state", "")
                        country = item.get("country", "India")
                        if name:
                            area_str = f"{state}, {country}".strip(", ") if state else country
                            result = {"name": name, "area": area_str}
                            _REVERSE_GEO_CACHE[cache_key] = result
                            return result
        except Exception:
            pass

    # Fallback to Nominatim if needed
    try:
        url = f"https://nominatim.openstreetmap.org/reverse?lat={lat}&lon={lng}&format=json"
        with httpx.Client(timeout=1.0) as client:
            res = client.get(url, headers={"User-Agent": "SmartBusRouteIntelligence/1.0"})
            if res.status_code == 200:
                data = res.json()
                addr = data.get("address", {})
                name = (
                    addr.get("city") or
                    addr.get("town") or
                    addr.get("county") or
                    addr.get("state_district") or
                    addr.get("suburb") or
                    data.get("name")
                )
                state = addr.get("state", "")
                if name:
                    result = {"name": str(name), "area": state or "Transit Corridor"}
                    _REVERSE_GEO_CACHE[cache_key] = result
                    return result
    except Exception:
        pass

    result = {"name": fallback_name, "area": "Transit Corridor"}
    return result

def reverse_geocode_point(lat: float, lng: float, fallback_name: str = "") -> str:
    """Fast reverse-geocoding of sampled route points (name only)."""
    return reverse_geocode_point_details(lat, lng, fallback_name)["name"]

class RouteService:
    def _call_openrouteservice(
        self,
        source_lat: float,
        source_lon: float,
        dest_lat: float,
        dest_lon: float,
        api_key: str
    ) -> Optional[Dict[str, Any]]:
        """Queries OpenRouteService directions API using driving-car profile."""
        try:
            url = "https://api.openrouteservice.org/v2/directions/driving-car/geojson"
            headers = {
                "Authorization": api_key,
                "Content-Type": "application/json",
                "User-Agent": "SmartBusRouteService/1.0"
            }
            payload = {
                "coordinates": [
                    [source_lon, source_lat],
                    [dest_lon, dest_lat]
                ]
            }
            with httpx.Client(timeout=10.0) as client:
                res = client.post(url, headers=headers, json=payload)
                if res.status_code == 200:
                    data = res.json()
                    features = data.get("features", [])
                    if features:
                        feature = features[0]
                        props = feature.get("properties", {})
                        summary = props.get("summary", {})
                        dist_m = float(summary.get("distance", 0.0))
                        dur_s = float(summary.get("duration", 0.0))
                        geom = feature.get("geometry", {})
                        coords = geom.get("coordinates", [])
                        raw_coords = [{"lat": pt[1], "lng": pt[0]} for pt in coords]
                        route_coords = downsample_coordinates(raw_coords, max_points=600)
                        segments = props.get("segments", [{}])[0]
                        steps = segments.get("steps", [])
                        return {
                            "provider": "OpenRouteService",
                            "distanceMeters": dist_m,
                            "distanceKm": round(dist_m / 1000.0, 1),
                            "durationSeconds": dur_s,
                            "durationMinutes": round(dur_s / 60.0, 1),
                            "geometry": geom,
                            "routeCoordinates": route_coords,
                            "steps": steps,
                        }
                print(f"[ROUTE ERROR] OpenRouteService HTTP {res.status_code}: {res.text[:160]}")
        except Exception as e:
            print(f"[ROUTE ERROR] OpenRouteService request exception: {e}")
        return None

    def _call_osrm(
        self,
        source_lat: float,
        source_lon: float,
        dest_lat: float,
        dest_lon: float
    ) -> Optional[Dict[str, Any]]:
        """Queries free public OSRM driving router with 1-time transient retry."""
        url = (
            f"https://router.project-osrm.org/route/v1/driving/"
            f"{source_lon},{source_lat};{dest_lon},{dest_lat}"
            f"?overview=full&geometries=geojson&steps=true"
        )
        headers = {"User-Agent": "SmartBusRoutingEngine/1.0"}
        for attempt in range(2):
            try:
                with httpx.Client(timeout=10.0) as client:
                    res = client.get(url, headers=headers)
                    if res.status_code == 200:
                        data = res.json()
                        if data.get("code") == "Ok" and data.get("routes"):
                            route = data["routes"][0]
                            dist_m = float(route.get("distance", 0.0))
                            dur_s = float(route.get("duration", 0.0))
                            geom = route.get("geometry", {})
                            coords = geom.get("coordinates", [])
                            raw_coords = [{"lat": pt[1], "lng": pt[0]} for pt in coords]
                            route_coords = downsample_coordinates(raw_coords, max_points=600)
                            legs = route.get("legs", [])
                            steps = legs[0].get("steps", []) if legs else []
                            return {
                                "provider": "OSRM",
                                "distanceMeters": dist_m,
                                "distanceKm": round(dist_m / 1000.0, 1),
                                "durationSeconds": dur_s,
                                "durationMinutes": round(dur_s / 60.0, 1),
                                "geometry": geom,
                                "routeCoordinates": route_coords,
                                "steps": steps,
                            }
                    elif res.status_code in (429, 500, 502, 503, 504) and attempt == 0:
                        time.sleep(0.5)
                        continue
            except Exception as e:
                if attempt == 0:
                    time.sleep(0.5)
                    continue
                print(f"[ROUTE ERROR] OSRM request exception: {e}")
        return None

    def get_route(
        self,
        sourceLatitude: float,
        sourceLongitude: float,
        destinationLatitude: float,
        destinationLongitude: float
    ) -> Dict[str, Any]:
        """
        Reusable routing service:
        If OPENROUTESERVICE_API_KEY exists -> use OpenRouteService
        Else -> use OSRM (free public routing, no key required)
        Returns normalized data:
        {
          provider,
          distanceMeters,
          distanceKm,
          durationSeconds,
          durationMinutes,
          geometry,
          routeCoordinates,
          steps
        }
        """
        ors_key = (settings.OPENROUTESERVICE_API_KEY or "").strip()
        has_ors_key = bool(ors_key and not ors_key.startswith("your_") and "placeholder" not in ors_key.lower())

        if has_ors_key:
            ors_result = self._call_openrouteservice(
                sourceLatitude, sourceLongitude, destinationLatitude, destinationLongitude, ors_key
            )
            if ors_result:
                return ors_result
            print("[ROUTE] OpenRouteService unavailable, falling back to OSRM...")

        # OSRM public routing API (No API key required)
        osrm_result = self._call_osrm(
            sourceLatitude, sourceLongitude, destinationLatitude, destinationLongitude
        )
        if osrm_result:
            return osrm_result

        # Final geodesic fallback if both routers are down
        print("[ROUTE ERROR] Both ORS and OSRM failed, using geodesic interpolation")
        dist_km = haversine_km(sourceLatitude, sourceLongitude, destinationLatitude, destinationLongitude)
        dist_m = dist_km * 1000.0
        dur_s = (dist_km / 50.0) * 3600.0
        interp_coords = [
            {"lat": sourceLatitude, "lng": sourceLongitude},
            {"lat": round(sourceLatitude + (destinationLatitude - sourceLatitude) * 0.35, 4),
             "lng": round(sourceLongitude + (destinationLongitude - sourceLongitude) * 0.35, 4)},
            {"lat": round(sourceLatitude + (destinationLatitude - sourceLatitude) * 0.70, 4),
             "lng": round(sourceLongitude + (destinationLongitude - sourceLongitude) * 0.70, 4)},
            {"lat": destinationLatitude, "lng": destinationLongitude},
        ]
        return {
            "provider": "OSRM (Geodesic fallback)",
            "distanceMeters": dist_m,
            "distanceKm": dist_km,
            "durationSeconds": dur_s,
            "durationMinutes": round(dur_s / 60.0, 1),
            "geometry": {"type": "LineString", "coordinates": [[c["lng"], c["lat"]] for c in interp_coords]},
            "routeCoordinates": interp_coords,
            "steps": [],
        }

    # camelCase alias for get_route
    def getRoute(self, sourceLatitude: float, sourceLongitude: float, destinationLatitude: float, destinationLongitude: float) -> Dict[str, Any]:
        return self.get_route(sourceLatitude, sourceLongitude, destinationLatitude, destinationLongitude)

    def get_dynamic_route_info(self, origin_geo: Dict[str, Any], dest_geo: Dict[str, Any]) -> Dict[str, Any]:
        """
        Computes dynamic route between origin and destination using OpenRouteService or OSRM.
        Samples upcoming location coordinates directly along the actual driving route.
        """
        o_lat = origin_geo["latitude"]
        o_lng = origin_geo["longitude"]
        d_lat = dest_geo["latitude"]
        d_lng = dest_geo["longitude"]

        route_data = self.get_route(o_lat, o_lng, d_lat, d_lng)
        route_coords = route_data.get("routeCoordinates", [])

        dist_km = route_data["distanceKm"]
        eta_minutes = int(route_data["durationMinutes"])

        # Sample 3 key intermediate corridor stops along the driving route (25%, 50%, 75%)
        if len(route_coords) >= 6:
            p25 = route_coords[int(len(route_coords) * 0.25)]
            p50 = route_coords[int(len(route_coords) * 0.50)]
            p75 = route_coords[int(len(route_coords) * 0.75)]
            up_lat, up_lng = p25["lat"], p25["lng"]
            mid_lat, mid_lng = p50["lat"], p50["lng"]
            appr_lat, appr_lng = p75["lat"], p75["lng"]
        else:
            up_lat = round(o_lat + (d_lat - o_lat) * 0.25, 4)
            up_lng = round(o_lng + (d_lng - o_lng) * 0.25, 4)
            mid_lat = round(o_lat + (d_lat - o_lat) * 0.50, 4)
            mid_lng = round(o_lng + (d_lng - o_lng) * 0.50, 4)
            appr_lat = round(o_lat + (d_lat - o_lat) * 0.75, 4)
            appr_lng = round(o_lng + (d_lng - o_lng) * 0.75, 4)

        from backend.modules.master_stops_dataset import find_nearest_dataset_stop

        ds_up = find_nearest_dataset_stop(up_lat, up_lng, preferred_city=origin_geo.get("name"))
        ds_mid = find_nearest_dataset_stop(mid_lat, mid_lng)
        ds_appr = find_nearest_dataset_stop(appr_lat, appr_lng, preferred_city=dest_geo.get("name"))

        up_name = ds_up["short_name"]
        up_area = f"{ds_up['district']}, {ds_up['state']}"
        mid_name = ds_mid["short_name"]
        mid_area = f"{ds_mid['district']}, {ds_mid['state']}"
        appr_name = ds_appr["short_name"]
        appr_area = f"{ds_appr['district']}, {ds_appr['state']}"

        upcoming_dict = {
            "name": up_name,
            "areaDetails": up_area,
            "lat": ds_up["lat"],
            "lng": ds_up["lng"],
            "distanceKm": round(dist_km * 0.25, 1),
            "etaMinutes": max(5, int(eta_minutes * 0.25)),
            "stopName": ds_up["stop_name"],
            "cityName": ds_up["city"],
            "districtName": ds_up["district"],
            "stateName": ds_up["state"],
        }

        mid_dict = {
            "name": mid_name,
            "areaDetails": mid_area,
            "lat": ds_mid["lat"],
            "lng": ds_mid["lng"],
            "distanceKm": round(dist_km * 0.50, 1),
            "etaMinutes": max(10, int(eta_minutes * 0.50)),
            "stopName": ds_mid["stop_name"],
            "cityName": ds_mid["city"],
            "districtName": ds_mid["district"],
            "stateName": ds_mid["state"],
        }

        appr_dict = {
            "name": appr_name,
            "areaDetails": appr_area,
            "lat": ds_appr["lat"],
            "lng": ds_appr["lng"],
            "distanceKm": round(dist_km * 0.75, 1),
            "etaMinutes": max(15, int(eta_minutes * 0.75)),
            "stopName": ds_appr["stop_name"],
            "cityName": ds_appr["city"],
            "districtName": ds_appr["district"],
            "stateName": ds_appr["state"],
        }

        return {
            "provider": route_data["provider"],
            "totalDistanceKm": dist_km,
            "distanceMeters": route_data["distanceMeters"],
            "etaMinutes": max(10, eta_minutes),
            "durationMinutes": max(10, eta_minutes),
            "currentSegment": f"{origin_geo['name']} - {dest_geo['name']}",
            "routeCoordinates": route_coords,
            "geometry": route_data["geometry"],
            "upcoming": upcoming_dict,
            "intermediateStops": [upcoming_dict, mid_dict, appr_dict],
            "waypoints": [
                {
                    "name": origin_geo["name"],
                    "areaDetails": origin_geo.get("admin1", ""),
                    "lat": o_lat,
                    "lng": o_lng,
                    "type": "ORIGIN",
                    "distanceKm": 0.0,
                    "etaMinutes": 0,
                },
                {
                    "name": up_name,
                    "areaDetails": up_area,
                    "lat": ds_up["lat"],
                    "lng": ds_up["lng"],
                    "type": "INTERMEDIATE",
                    "distanceKm": round(dist_km * 0.25, 1),
                    "etaMinutes": max(5, int(eta_minutes * 0.25)),
                },
                {
                    "name": mid_name,
                    "areaDetails": mid_area,
                    "lat": ds_mid["lat"],
                    "lng": ds_mid["lng"],
                    "type": "INTERMEDIATE",
                    "distanceKm": round(dist_km * 0.50, 1),
                    "etaMinutes": max(10, int(eta_minutes * 0.50)),
                },
                {
                    "name": appr_name,
                    "areaDetails": appr_area,
                    "lat": ds_appr["lat"],
                    "lng": ds_appr["lng"],
                    "type": "INTERMEDIATE",
                    "distanceKm": round(dist_km * 0.75, 1),
                    "etaMinutes": max(15, int(eta_minutes * 0.75)),
                },
                {
                    "name": dest_geo["name"],
                    "areaDetails": dest_geo.get("admin1", ""),
                    "lat": d_lat,
                    "lng": d_lng,
                    "type": "DESTINATION",
                    "distanceKm": dist_km,
                    "etaMinutes": eta_minutes,
                },
            ],
            "steps": route_data.get("steps", [])
        }

    def get_upcoming_location(
        self,
        lat: Optional[float] = None,
        lng: Optional[float] = None,
        origin: str = "Chennai",
        destination: str = "Coimbatore",
        journey_id: str = "live-journey",
    ) -> UpcomingLocationResponse:
        from backend.modules.geocoding_module import geocoding_service
        o_geo = geocoding_service.geocode_place(origin) or {"name": origin, "latitude": 13.0827, "longitude": 80.2707}
        d_geo = geocoding_service.geocode_place(destination) or {"name": destination, "latitude": 11.0168, "longitude": 76.9558}
        info = self.get_dynamic_route_info(o_geo, d_geo)
        up = info["upcoming"]
        return UpcomingLocationResponse(
            currentSegment=info["currentSegment"],
            upcomingCity=up["name"],
            distanceKm=up["distanceKm"],
            etaMinutes=up["etaMinutes"],
        )

    def get_route_details(
        self,
        origin: str = "Chennai",
        destination: str = "Coimbatore",
        journey_id: str = "live-journey",
    ) -> RouteResponse:
        """Returns journey route details using live routing (OpenRouteService / OSRM)."""
        from backend.modules.geocoding_module import geocoding_service
        o_geo = geocoding_service.geocode_place(origin) or {"name": origin, "latitude": 13.0827, "longitude": 80.2707}
        d_geo = geocoding_service.geocode_place(destination) or {"name": destination, "latitude": 11.0168, "longitude": 76.9558}
        info = self.get_dynamic_route_info(o_geo, d_geo)
        wps = [
            RoutePoint(name=w["name"], type=w["type"], lat=w["lat"], lng=w["lng"])
            for w in info.get("waypoints", [])
        ]
        return RouteResponse(
            journeyId=journey_id,
            origin=o_geo["name"],
            destination=d_geo["name"],
            intermediateCities=[info["upcoming"]["name"]],
            totalDistanceKm=info["totalDistanceKm"],
            distanceCoveredKm=0.0,
            waypoints=wps,
        )

route_service = RouteService()
