import asyncio
import httpx
from backend.config import settings

async def verify_route_service(client: httpx.AsyncClient) -> dict:
    """
    Live verification of the Route Service:
    Tests real driving route calculation between Bengaluru and Madurai.
    Uses OpenRouteService if OPENROUTESERVICE_API_KEY exists, otherwise uses OSRM.
    """
    api_name = 'Route Service'
    ors_key = (settings.OPENROUTESERVICE_API_KEY or "").strip()
    has_ors_key = bool(ors_key and not ors_key.startswith("your_") and "placeholder" not in ors_key.lower())
    
    # Coordinates for live verification: Bengaluru -> Madurai
    bengaluru_lat, bengaluru_lon = 12.9716, 77.5946
    madurai_lat, madurai_lon = 9.9252, 78.1198

    # 1. Try OpenRouteService if key is available
    if has_ors_key:
        try:
            url = "https://api.openrouteservice.org/v2/directions/driving-car/geojson"
            headers = {
                "Authorization": ors_key,
                "Content-Type": "application/json",
                "User-Agent": "SmartBusRouteVerification/1.0"
            }
            payload = {
                "coordinates": [
                    [bengaluru_lon, bengaluru_lat],
                    [madurai_lon, madurai_lat]
                ]
            }
            res = await client.post(url, headers=headers, json=payload, timeout=12.0)
            if res.status_code == 200:
                data = res.json()
                features = data.get("features", [])
                if features:
                    summary = features[0].get("properties", {}).get("summary", {})
                    dist_km = summary.get("distance", 0.0) / 1000.0
                    dur_min = summary.get("duration", 0.0) / 60.0
                    return {
                        'api_name': api_name,
                        'status': 'Configured',
                        'provider': 'OpenRouteService',
                        'live_tested': 'Yes',
                        'result': 'PASS',
                        'reason': f'Real driving route verified via OpenRouteService ({dist_km:.1f} km, {dur_min:.0f} mins)'
                    }
        except Exception as e:
            print(f"[VERIFY] OpenRouteService verification error: {e}")

    # 2. Try OSRM public routing API (No API key required)
    try:
        osrm_url = (
            f"https://router.project-osrm.org/route/v1/driving/"
            f"{bengaluru_lon},{bengaluru_lat};{madurai_lon},{madurai_lat}"
            f"?overview=full&geometries=geojson"
        )
        res = await client.get(osrm_url, headers={"User-Agent": "SmartBusRouteVerification/1.0"}, timeout=12.0)
        if res.status_code == 200:
            data = res.json()
            if data.get("code") == "Ok" and data.get("routes"):
                route = data["routes"][0]
                dist_km = float(route.get("distance", 0.0)) / 1000.0
                dur_min = float(route.get("duration", 0.0)) / 60.0
                reason = f"Real driving route verified via OSRM ({dist_km:.1f} km, {dur_min:.0f} mins)"
                if not has_ors_key:
                    reason += " [OPENROUTESERVICE_API_KEY required for OpenRouteService, seamlessly using OSRM fallback]"
                return {
                    'api_name': api_name,
                    'status': 'Configured',
                    'provider': 'OSRM',
                    'live_tested': 'Yes',
                    'result': 'PASS',
                    'reason': reason
                }
            else:
                return {
                    'api_name': api_name,
                    'status': 'Configured',
                    'provider': 'OSRM',
                    'live_tested': 'Yes',
                    'result': 'FAIL',
                    'reason': f"OSRM returned code: {data.get('code', 'Unknown')}"
                }
        else:
            return {
                'api_name': api_name,
                'status': 'Configured',
                'provider': 'OSRM',
                'live_tested': 'Yes',
                'result': 'FAIL',
                'reason': f"OSRM returned HTTP {res.status_code}"
            }
    except Exception as e:
        return {
            'api_name': api_name,
            'status': 'Configured',
            'provider': 'OSRM',
            'live_tested': 'Yes',
            'result': 'FAIL',
            'reason': f"Routing connection error: {str(e)}"
        }

async def verify_geocoding_service(client: httpx.AsyncClient) -> dict:
    """
    Live verification of the Geocoding Service:
    Tests Open-Meteo Geocoding API for Salem to resolve coordinates.
    """
    api_name = 'Geocoding Service'
    try:
        geo_url = 'https://geocoding-api.open-meteo.com/v1/search'
        geo_params = {'name': 'Salem', 'count': 10, 'language': 'en', 'format': 'json'}
        geo_res = await client.get(geo_url, params=geo_params, timeout=10.0)
        if geo_res.status_code == 200:
            geo_data = geo_res.json()
            results = geo_data.get('results', [])
            if results and len(results) > 0:
                selected = results[0]
                for r in results:
                    if (r.get("country_code") or "").upper() == "IN":
                        selected = r
                        break
                lat = selected.get("latitude")
                lng = selected.get("longitude")
                return {
                    'api_name': api_name,
                    'status': 'Configured',
                    'provider': 'Open-Meteo Geocoding',
                    'live_tested': 'Yes',
                    'result': 'PASS',
                    'reason': f'Real geocoding verified for Salem ({lat}, {lng})'
                }
            else:
                return {
                    'api_name': api_name,
                    'status': 'Configured',
                    'provider': 'Open-Meteo Geocoding',
                    'live_tested': 'Yes',
                    'result': 'FAIL',
                    'reason': 'Geocoding returned 0 results for Salem'
                }
        else:
            return {
                'api_name': api_name,
                'status': 'Configured',
                'provider': 'Open-Meteo Geocoding',
                'live_tested': 'Yes',
                'result': 'FAIL',
                'reason': f'HTTP {geo_res.status_code}'
            }
    except Exception as e:
        return {
            'api_name': api_name,
            'status': 'Configured',
            'provider': 'Open-Meteo Geocoding',
            'live_tested': 'Yes',
            'result': 'FAIL',
            'reason': f'Geocoding error: {str(e)}'
        }

async def verify_open_weather(client: httpx.AsyncClient) -> dict:
    """
    Live verification of OpenWeather API:
    Tests live current weather using Salem coordinates and user's OpenWeather key.
    """
    api_name = 'OpenWeather API'
    ow_key = (settings.OPENWEATHER_API_KEY or settings.WEATHER_API_KEY or "").strip()
    has_ow_key = bool(ow_key and not ow_key.startswith("your_") and "placeholder" not in ow_key.lower())

    if not has_ow_key:
        return await verify_open_meteo(client)

    try:
        url = f"{settings.OPENWEATHER_URL}?lat=11.6643&lon=78.1460&appid={ow_key}&units=metric"
        res = await client.get(url, timeout=10.0)
        if res.status_code == 200:
            data = res.json()
            temp = data.get("main", {}).get("temp")
            desc = data.get("weather", [{}])[0].get("description", "Clear").title()
            return {
                'api_name': api_name,
                'status': 'Configured',
                'provider': 'OpenWeatherMap',
                'live_tested': 'Yes',
                'result': 'PASS',
                'reason': f'Live weather in Salem verified ({temp} °C, {desc}, OpenWeatherMap)'
            }
        else:
            return {
                'api_name': api_name,
                'status': 'Configured',
                'provider': 'OpenWeatherMap',
                'live_tested': 'Yes',
                'result': 'FAIL',
                'reason': f'HTTP {res.status_code}: {res.text[:150]}'
            }
    except Exception as e:
        return {
            'api_name': api_name,
            'status': 'Configured',
            'provider': 'OpenWeatherMap',
            'live_tested': 'Yes',
            'result': 'FAIL',
            'reason': f'Connection error: {str(e)}'
        }

async def verify_open_meteo(client: httpx.AsyncClient) -> dict:
    """
    Live verification of Open-Meteo Weather API (fallback):
    Tests live forecast using Salem coordinates.
    """
    api_name = 'Open-Meteo Weather API'
    try:
        url = settings.OPEN_METEO_URL
        params = {
            'latitude': 11.6643,
            'longitude': 78.1460,
            'current': 'temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,rain,weather_code,cloud_cover,wind_speed_10m',
            'hourly': 'temperature_2m,relative_humidity_2m,precipitation_probability,precipitation,rain,weather_code,visibility,wind_speed_10m',
            'timezone': 'auto',
            'forecast_days': '2'
        }
        res = await client.get(url, params=params, timeout=10.0)
        if res.status_code == 200:
            data = res.json()
            current = data.get('current', {})
            if 'temperature_2m' in current:
                temp = current.get('temperature_2m')
                return {
                    'api_name': api_name,
                    'status': 'Configured',
                    'provider': 'Open-Meteo',
                    'live_tested': 'Yes',
                    'result': 'PASS',
                    'reason': f'Live forecast verified ({temp} °C in Salem)'
                }
            else:
                return {
                    'api_name': api_name,
                    'status': 'Configured',
                    'provider': 'Open-Meteo',
                    'live_tested': 'Yes',
                    'result': 'FAIL',
                    'reason': 'Forecast missing current temperature'
                }
        else:
            return {
                'api_name': api_name,
                'status': 'Configured',
                'provider': 'Open-Meteo',
                'live_tested': 'Yes',
                'result': 'FAIL',
                'reason': f'Forecast HTTP {res.status_code}'
            }
    except Exception as e:
        return {
            'api_name': api_name,
            'status': 'Configured',
            'provider': 'Open-Meteo',
            'live_tested': 'Yes',
            'result': 'FAIL',
            'reason': f'Forecast error: {str(e)}'
        }

async def verify_india_hazard_feed(client: httpx.AsyncClient) -> dict:
    """
    Live verification of India Hazard Feed (SACHET/CAP NDMA Portal).
    """
    api_name = 'India Hazard Feed (SACHET/CAP)'
    try:
        res = await client.get('https://sachet.ndma.gov.in/', timeout=8.0, follow_redirects=True)
        if res.status_code == 200:
            return {
                'api_name': api_name,
                'status': 'Configured',
                'live_tested': 'Yes',
                'result': 'PASS',
                'reason': 'Official NDMA SACHET portal active and reachable.'
            }
        else:
            return {
                'api_name': api_name,
                'status': 'Configured',
                'live_tested': 'Yes',
                'result': 'FAIL',
                'reason': f'HTTP {res.status_code} from alert provider.'
            }
    except Exception as e:
        return {
            'api_name': api_name,
            'status': 'Configured',
            'live_tested': 'Yes',
            'result': 'FAIL',
            'reason': f'Connection error: {str(e)}'
        }

async def verify_all_apis() -> list:
    """Verifies all integrated services concurrently."""
    async with httpx.AsyncClient(verify=False) as client:
        route_task = verify_route_service(client)
        geo_task = verify_geocoding_service(client)
        weather_task = verify_open_weather(client)
        hazard_task = verify_india_hazard_feed(client)
        
        results = await asyncio.gather(route_task, geo_task, weather_task, hazard_task)
    return list(results)

if __name__ == '__main__':
    results = asyncio.run(verify_all_apis())
    for r in results:
        print(r.get('api_name'))
        print(r.get('status'))
        if 'provider' in r:
            print(f"Provider: {r['provider']}")
        print(f"Live Tested: {r.get('live_tested')}")
        print(r.get('result'))
        print()
