from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional, List

from backend.config import settings
from backend.models.schemas import (
    UpcomingLocationResponse,
    StopSafetyResponse,
    AlternativeStopsResponse,
    RouteResponse,
    WeatherData,
    AlertData,
    JourneyStatusResponse,
    DynamicRouteWeatherResponse,
    NormalizedRouteResponse,
    RouteAnalysisRequest,
    RouteAnalysisResponse,
    LocationWeatherInfo,
)
from backend.modules.route_module import route_service
from backend.modules.weather_module import weather_service
from backend.modules.hazard_module import hazard_service
from backend.modules.stop_safety_module import stop_safety_service
from backend.modules.alternative_stop_module import alternative_stop_service
from backend.modules.geocoding_module import geocoding_service

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="Proactive Route Intelligence and Passenger Stop Safety API",
)

# Enable CORS for Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows Next.js on localhost:3000
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def health_check():
    return {
        "status": "online",
        "service": settings.PROJECT_NAME,
        "version": settings.VERSION,
        "mode": "Dynamic Open-Meteo & OSRM/OpenRouteService Active",
    }

@app.get(f"{settings.API_PREFIX}/geocode")
def geocode_place(
    query: Optional[str] = Query(None, description="Place name to convert to coordinates"),
    place: Optional[str] = Query(None, description="Alternative alias for place name"),
):
    """Converts user-entered place name into latitude and longitude using Open-Meteo Geocoding."""
    search_term = query or place or ""
    result = geocoding_service.geocode_place(search_term)
    if not result:
        return {"found": False, "error": "Unable to find weather location"}
    return {"found": True, "location": result}

@app.get(f"{settings.API_PREFIX}/master-stops")
def get_master_stops(state: Optional[str] = None, city: Optional[str] = None):
    """Returns VBUS Master Boarding Points Dataset for Andhra Pradesh, Tamil Nadu, and Telangana."""
    from backend.modules.master_stops_dataset import MASTER_STOPS_DATASET
    stops = MASTER_STOPS_DATASET
    if state:
        stops = [s for s in stops if s["state"].lower() == state.strip().lower()]
    if city:
        stops = [s for s in stops if s["city"].lower() == city.strip().lower()]

    unique_cities = sorted(list(set(s["city"] for s in MASTER_STOPS_DATASET)))
    by_state = {}
    for s in MASTER_STOPS_DATASET:
        st = s["state"]
        if st not in by_state:
            by_state[st] = {}
        c = s["city"]
        if c not in by_state[st]:
            by_state[st][c] = []
        by_state[st][c].append(s["stop_name"])

    return {
        "totalStops": len(stops),
        "cities": unique_cities,
        "byState": by_state,
        "stops": stops
    }

@app.get(f"{settings.API_PREFIX}/directions", response_model=NormalizedRouteResponse)
def get_directions(
    sourceLat: float = Query(..., description="Source Latitude"),
    sourceLon: float = Query(..., description="Source Longitude"),
    destLat: float = Query(..., description="Destination Latitude"),
    destLon: float = Query(..., description="Destination Longitude"),
):
    """
    Returns normalized driving route calculated via OpenRouteService (if configured)
    or free public OSRM fallback router.
    """
    return route_service.get_route(sourceLat, sourceLon, destLat, destLon)

@app.get(f"{settings.API_PREFIX}/route-weather", response_model=DynamicRouteWeatherResponse)
def get_route_weather(
    origin: str = Query(..., description="User-entered Source location/city"),
    destination: str = Query(..., description="User-entered Destination location/city"),
):
    """
    Dynamic Route Weather API:
    1. Geocodes user-entered Source and Destination into latitude & longitude.
    2. Computes driving route via OpenRouteService (or OSRM fallback).
    3. Obtains coordinates of upcoming locations along the actual driving route.
    4. Calls Open-Meteo for Source, Destination, and upcoming route coordinates.
    5. Returns 8 atmospheric metrics along with route distance, ETA, and geometry.
    """
    return weather_service.get_route_weather(origin=origin, destination=destination)

@app.get(f"{settings.API_PREFIX}/weather/city", response_model=LocationWeatherInfo)
def get_city_weather(
    city: str = Query(..., description="City name to fetch live OpenWeather data for")
):
    """Fetches live weather for a single city using OpenWeatherMap (with Open-Meteo fallback)."""
    return weather_service.fetch_city_weather(city)

@app.get(f"{settings.API_PREFIX}/weather", response_model=LocationWeatherInfo)
def get_weather_info(
    city: Optional[str] = Query(None, description="City name"),
    lat: Optional[float] = Query(None, description="Latitude"),
    lon: Optional[float] = Query(None, description="Longitude"),
):
    """Fetches live weather by city name or coordinates."""
    if lat is not None and lon is not None:
        return weather_service.fetch_location_weather(lat, lon, city or "")
    elif city:
        return weather_service.fetch_city_weather(city)
    return LocationWeatherInfo(locationName="Unknown", error="Please provide city or lat/lon coordinates")

@app.get(f"{settings.API_PREFIX}/test-dynamic-weather")
def test_dynamic_weather(
    source: str = Query("Chennai", description="Source location name"),
    destination: str = Query("Coimbatore", description="Destination location name"),
):
    """
    Test endpoint for dynamic route weather flow:
    Accepts arbitrary source and destination place names, dynamically resolves their
    coordinates via Open-Meteo Geocoding, computes driving route, and fetches live weather.
    """
    print(f"[TEST] Dynamic weather test triggered for: {source} -> {destination}")
    src_geo = geocoding_service.geocode_place(source)
    dst_geo = geocoding_service.geocode_place(destination)

    src_weather = None
    if src_geo:
        src_weather = weather_service.fetch_location_weather(
            src_geo["latitude"], src_geo["longitude"], src_geo["name"]
        )

    dst_weather = None
    if dst_geo:
        dst_weather = weather_service.fetch_location_weather(
            dst_geo["latitude"], dst_geo["longitude"], dst_geo["name"]
        )

    route_info = None
    if src_geo and dst_geo:
        try:
            route_info = route_service.get_dynamic_route_info(src_geo, dst_geo)
        except Exception as e:
            print(f"[TEST] Route calculation exception: {e}")

    return {
        "source": {
            "query": source,
            "name": src_geo["name"] if src_geo else None,
            "latitude": src_geo["latitude"] if src_geo else None,
            "longitude": src_geo["longitude"] if src_geo else None,
            "weather": src_weather,
        },
        "destination": {
            "query": destination,
            "name": dst_geo["name"] if dst_geo else None,
            "latitude": dst_geo["latitude"] if dst_geo else None,
            "longitude": dst_geo["longitude"] if dst_geo else None,
            "weather": dst_weather,
        },
        "route": {
            "provider": route_info.get("provider") if route_info else None,
            "distanceKm": route_info.get("totalDistanceKm") if route_info else None,
            "etaMinutes": route_info.get("etaMinutes") if route_info else None,
            "upcoming": route_info.get("upcoming") if route_info else None,
        }
    }

@app.get(f"{settings.API_PREFIX}/route", response_model=RouteResponse)
def get_route(
    origin: Optional[str] = Query(None),
    destination: Optional[str] = Query(None),
    journeyId: str = "demo-001"
):
    """Returns the full journey route, distance, and waypoints."""
    if origin and destination:
        o_geo = geocoding_service.geocode_place(origin)
        d_geo = geocoding_service.geocode_place(destination)
        if o_geo and d_geo:
            info = route_service.get_dynamic_route_info(o_geo, d_geo)
            from backend.models.schemas import RoutePoint
            wps = [
                RoutePoint(name=w["name"], type=w["type"], lat=w["lat"], lng=w["lng"])
                for w in info.get("waypoints", [])
            ]
            return RouteResponse(
                journeyId=journeyId,
                origin=o_geo["name"],
                destination=d_geo["name"],
                intermediateCities=[info["upcoming"]["name"]],
                totalDistanceKm=info["totalDistanceKm"],
                distanceCoveredKm=0.0,
                waypoints=wps,
            )
    return route_service.get_route_details(journey_id=journeyId)

@app.get(f"{settings.API_PREFIX}/upcoming-location", response_model=UpcomingLocationResponse)
def get_upcoming_location(
    lat: Optional[float] = Query(None),
    lng: Optional[float] = Query(None),
    origin: Optional[str] = Query(None),
    destination: Optional[str] = Query(None),
    journeyId: str = "demo-001"
):
    """
    Returns the current segment, upcoming city, distance in km, and ETA in minutes.
    Dynamically computes upcoming location along driving route when origin and destination are given.
    """
    if origin and destination:
        o_geo = geocoding_service.geocode_place(origin)
        d_geo = geocoding_service.geocode_place(destination)
        if o_geo and d_geo:
            info = route_service.get_dynamic_route_info(o_geo, d_geo)
            up = info["upcoming"]
            return UpcomingLocationResponse(
                currentSegment=info["currentSegment"],
                upcomingCity=up["name"],
                distanceKm=up["distanceKm"],
                etaMinutes=up["etaMinutes"],
            )
    return route_service.get_upcoming_location(lat=lat, lng=lng, journey_id=journeyId)

@app.get(f"{settings.API_PREFIX}/weather", response_model=WeatherData)
def get_weather(
    city: Optional[str] = None,
    lat: Optional[float] = None,
    latitude: Optional[float] = None,
    lng: Optional[float] = None,
    lon: Optional[float] = None,
    longitude: Optional[float] = None,
    safe: bool = False
):
    """Returns real-time weather conditions from Open-Meteo (or safe demo scenario)."""
    resolved_lat = lat if lat is not None else latitude
    resolved_lng = lng if lng is not None else (lon if lon is not None else longitude)
    return weather_service.get_weather(city=city or "", lat=resolved_lat, lng=resolved_lng, is_safe_mode=safe)

@app.post(f"{settings.API_PREFIX}/route-analysis", response_model=RouteAnalysisResponse)
def analyze_route_endpoint(payload: RouteAnalysisRequest):
    """
    Unified Live Route Analysis Endpoint:
    1. Dynamic geocoding for source and destination.
    2. Real driving route from OpenRouteService / OSRM.
    3. Route coordinates geometry.
    4. Open-Meteo weather sampling along the corridor.
    5. Real hazard check from NDMA SACHET / CAP.
    6. Deterministic risk calculation with documented thresholds.
    7. Dynamic passenger stop safety evaluation.
    """
    return weather_service.analyze_complete_route(payload.source, payload.destination)

@app.get(f"{settings.API_PREFIX}/route-analysis", response_model=RouteAnalysisResponse)
def analyze_route_get_endpoint(
    source: str = Query("Chennai", description="Source city or place"),
    destination: str = Query("Coimbatore", description="Destination city or place"),
):
    """GET variant of the unified live route analysis endpoint."""
    return weather_service.analyze_complete_route(source, destination)

@app.get(f"{settings.API_PREFIX}/alerts", response_model=List[AlertData])
def get_alerts(
    city: Optional[str] = Query(None),
    lat: Optional[float] = Query(None),
    lng: Optional[float] = Query(None),
    safe: bool = False
):
    """Returns active official NDMA SACHET / CAP hazard advisories."""
    return hazard_service.get_alerts(city=city, lat=lat, lng=lng)

@app.get(f"{settings.API_PREFIX}/stop-safety", response_model=StopSafetyResponse)
def get_stop_safety(
    stopId: str = Query("scheduled-stop"),
    stopName: Optional[str] = Query(None),
    lat: Optional[float] = Query(None),
    lng: Optional[float] = Query(None),
    city: Optional[str] = Query(None),
    safe: bool = False
):
    """
    Returns deterministic risk score and safety classification based on live weather and hazard data.
    """
    target_city = stopName or city or "Scheduled Stop"
    target_lat = lat
    target_lng = lng
    
    if (target_lat is None or target_lng is None) and city:
        geo = geocoding_service.geocode_place(city)
        if geo:
            target_lat = geo.get("latitude")
            target_lng = geo.get("longitude")
            target_city = geo.get("name", target_city)

    weather = None
    if target_lat is not None and target_lng is not None:
        weather = weather_service.fetch_location_weather(target_lat, target_lng, target_city)

    alerts = hazard_service.get_alerts(city=target_city, lat=target_lat, lng=target_lng)

    rain = weather.rainfallMmPerHour if (weather and weather.rainfallMmPerHour is not None) else 0.0
    wind = weather.windSpeedKmH if (weather and weather.windSpeedKmH is not None) else 0.0
    vis = weather.visibilityKm if (weather and weather.visibilityKm is not None) else 10.0
    cond = weather.condition if (weather and weather.condition) else "Clear Sky"

    return stop_safety_service.evaluate_stop(
        stop_id=stopId,
        stop_name=target_city,
        lat=target_lat,
        lng=target_lng,
        rainfall_mm=rain,
        wind_speed_kmh=wind,
        visibility_km=vis,
        condition=cond,
        active_hazards=[{"title": a.title, "severity": a.severity} for a in alerts],
    )

@app.get(f"{settings.API_PREFIX}/alternative-stops", response_model=AlternativeStopsResponse)
def get_alternative_stops(
    stopId: str = Query("scheduled-stop"),
    stopName: Optional[str] = Query(None),
    safe: bool = False
):
    """
    Returns candidate stopping points along the live corridor.
    Informs driver cleanly if specific transit candidate stops are not published in live feed.
    """
    return alternative_stop_service.get_alternative_stops(stop_id=stopId, stop_name=stopName)

@app.get(f"{settings.API_PREFIX}/journey-status", response_model=JourneyStatusResponse)
def get_journey_status(
    origin: Optional[str] = Query(None),
    destination: Optional[str] = Query(None),
    journeyId: str = "live-journey"
):
    """Returns live telemetry and operational status for the journey."""
    src = origin or "Chennai"
    dst = destination or "Coimbatore"
    res = weather_service.analyze_complete_route(src, dst)
    telem = res.journeyTelemetry
    return JourneyStatusResponse(
        busId=telem.get("busId", "Live Transit Fleet"),
        journeyId=journeyId,
        origin=res.source.locationName,
        destination=res.destination.locationName,
        currentLocation=res.source.locationName,
        nextLocation=res.upcomingLocation.locationName if res.upcomingLocation else res.destination.locationName,
        currentSpeedKmH=telem.get("currentSpeedKmH", 55),
        distanceRemainingKm=telem.get("distanceRemainingKm", res.route.distanceKm),
        estimatedArrival=telem.get("estimatedArrival", "On Schedule"),
        routeStatus=telem.get("routeStatus", "Normal Operations"),
        lastUpdate="Live GPS & Weather Sync",
    )

@app.get(f"{settings.API_PREFIX}/verify-apis")
async def verify_apis_endpoint():
    """Live verification and status check for external cloud API keys and routing services."""
    from backend.verify_apis import verify_all_apis
    results = await verify_all_apis()
    
    summary_lines = []
    for r in results:
        summary_lines.append(r.get("api_name", ""))
        summary_lines.append(r.get("status", "Configured"))
        if "provider" in r:
            summary_lines.append(f"Provider: {r['provider']}")
        summary_lines.append(f"Live Tested: {r.get('live_tested', 'No')}")
        summary_lines.append(r.get("result", "FAIL"))
        if r.get("result") == "FAIL" and r.get("reason"):
            summary_lines.append(f"Reason: {r['reason']}")
        summary_lines.append("")

    return {
        "appMode": settings.APP_MODE,
        "summary": "\n".join(summary_lines).strip(),
        "results": results
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
