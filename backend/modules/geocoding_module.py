"""
Geocoding Module: Dynamically resolves any place or city name into latitude,
longitude, and regional area details.
Combines:
  1. Indian City Alias Normalization (e.g. Bangalore -> Bengaluru, Ananthapur -> Anantapur).
  2. Open-Meteo Geocoding API with population & administrative feature weighting.
  3. OpenWeather Direct Geocoding API as high-reliability fallback for Indian localities.
"""

import math
import urllib.parse
from typing import Optional, Dict, Any, List
import httpx
from backend.config import settings

GEOCODING_API_URL = "https://geocoding-api.open-meteo.com/v1/search"

# Common Indian city naming variants and historical names mapped to standard query names
INDIAN_CITY_ALIASES: Dict[str, str] = {
    "bangalore": "Bengaluru",
    "bengaluru": "Bengaluru",
    "ananthapur": "Anantapur",
    "ananthapuram": "Anantapur",
    "anantapuramu": "Anantapur",
    "anantapur": "Anantapur",
    "calcutta": "Kolkata",
    "bombay": "Mumbai",
    "madras": "Chennai",
    "gurgaon": "Gurugram",
    "trivandrum": "Thiruvananthapuram",
    "cochin": "Kochi",
    "baroda": "Vadodara",
    "pondicherry": "Puducherry",
    "pondy": "Puducherry",
    "mysore": "Mysuru",
    "mangalore": "Mangaluru",
    "belgaum": "Belagavi",
    "hubli": "Hubballi",
    "gulbarga": "Kalaburagi",
    "shimoga": "Shivamogga",
    "bellary": "Ballari",
    "tumkur": "Tumakuru",
    "bijapur": "Vijayapura",
    "chickmagalur": "Chikkamagaluru",
    "chikkamagaluru": "Chikkamagaluru",
    "vizag": "Visakhapatnam",
    "waltair": "Visakhapatnam",
    "trichy": "Tiruchirappalli",
    "tanjore": "Thanjavur",
    "tuticorin": "Thoothukudi",
    "banaras": "Varanasi",
    "benaras": "Varanasi",
    "kashi": "Varanasi",
    "allahabad": "Prayagraj",
    "poona": "Pune",
    "simla": "Shimla",
    "secunderabad": "Secunderabad",
    "bhubaneshwar": "Bhubaneswar",
    "calicut": "Kozhikode",
    "cannannore": "Kannur",
    "palghat": "Palakkad",
    "quilon": "Kollam",
    "alleppey": "Alappuzha",
}

class GeocodingService:
    @staticmethod
    def _geocode_openweather(query: str) -> Optional[Dict[str, Any]]:
        """Fallback to OpenWeather Direct Geocoding for Indian cities."""
        api_key = (settings.OPENWEATHER_API_KEY or "").strip()
        if not api_key:
            return None
        try:
            clean_q = urllib.parse.quote(f"{query},IN")
            url = f"http://api.openweathermap.org/geo/1.0/direct?q={clean_q}&limit=5&appid={api_key}"
            with httpx.Client(timeout=4.0) as client:
                res = client.get(url)
                if res.status_code == 200:
                    results = res.json()
                    if results and isinstance(results, list):
                        match = results[0]
                        lat = float(match.get("lat"))
                        lon = float(match.get("lon"))
                        name = match.get("name") or query
                        state = match.get("state") or ""
                        print(f"[GEOCODING] OpenWeather resolved \"{query}\" -> {name}, {state} ({lat}, {lon})")
                        return {
                            "name": name,
                            "latitude": lat,
                            "longitude": lon,
                            "country": "India",
                            "country_code": "IN",
                            "admin1": state,
                            "elevation": None,
                            "timezone": "Asia/Kolkata",
                        }
        except Exception as e:
            print(f"[GEOCODING] OpenWeather geocode error for \"{query}\": {e}")
        return None

    @staticmethod
    def geocode(place_name: str) -> Optional[Dict[str, Any]]:
        """
        Converts any user-entered place name into geographic coordinates.
        1. Normalizes Indian city aliases (e.g. Bangalore -> Bengaluru, Ananthapur -> Anantapur).
        2. Queries Open-Meteo Geocoding API, prioritising Indian cities and scoring by population.
        3. Falls back to OpenWeather Direct Geocoding if Open-Meteo yields no Indian match.
        """
        if not place_name or not str(place_name).strip():
            print("[GEOCODING] Search query: <EMPTY>")
            print("[WEATHER ERROR] Geocoding failed: empty place name provided")
            return None

        raw_query = str(place_name).strip()
        lower_q = raw_query.lower()

        # Apply alias mapping if known
        clean_query = INDIAN_CITY_ALIASES.get(lower_q, raw_query)
        if clean_query.lower() != raw_query.lower():
            print(f"[GEOCODING] Aliased \"{raw_query}\" -> \"{clean_query}\"")

        # 0. Check VBUS Master Boarding Point dataset for instant AP, TN, TS match
        from backend.modules.master_stops_dataset import MASTER_STOPS_DATASET
        for item in MASTER_STOPS_DATASET:
            if (
                item["city"].lower() == clean_query.lower()
                or item["city"].lower() == lower_q
                or f"{item['stop_name']}, {item['city']}".lower() in lower_q
                or f"{item['city']} {item['stop_name']}".lower() in lower_q
                or item["stop_name"].lower() == lower_q
            ):
                print(f"[GEOCODING] Master Dataset resolved \"{place_name}\" -> {item['city']} ({item['stop_name']}), {item['state']} ({item['lat']}, {item['lng']})")
                return {
                    "name": item["city"] if item["city"].lower() == clean_query.lower() else f"{item['city']} ({item['stop_name']})",
                    "latitude": item["lat"],
                    "longitude": item["lng"],
                    "country": "India",
                    "country_code": "IN",
                    "admin1": f"{item['district']}, {item['state']}",
                    "elevation": None,
                    "timezone": "Asia/Kolkata",
                }

        encoded_query = urllib.parse.quote(clean_query)
        request_url = f"{GEOCODING_API_URL}?name={encoded_query}&count=10&language=en&format=json"
        
        print(f"[GEOCODING] Search query: {clean_query}")

        last_error = None
        # Query Open-Meteo with 1-time retry for transient issues
        for attempt in range(2):
            try:
                with httpx.Client(timeout=5.0) as client:
                    res = client.get(request_url)
                    
                    if res.status_code == 200:
                        data = res.json()
                        results: List[Dict[str, Any]] = data.get("results") or []
                        
                        if results:
                            # Filter and score Indian locations
                            def score_result(r: Dict[str, Any]) -> int:
                                c_code = (r.get("country_code") or "").upper()
                                c_name = (r.get("country") or "").lower()
                                is_india = (c_code == "IN" or "india" in c_name)
                                if not is_india:
                                    return -1000000
                                pop = r.get("population") or 0
                                f_code = (r.get("feature_code") or "").upper()
                                bonus = 0
                                if f_code == "PPLC":
                                    bonus = 10_000_000  # Capital
                                elif f_code == "PPLA":
                                    bonus = 5_000_000   # Major state capital
                                elif f_code == "PPLA2":
                                    bonus = 1_000_000   # District headquarters
                                elif f_code == "PPL":
                                    bonus = 100_000
                                return pop + bonus

                            sorted_results = sorted(results, key=score_result, reverse=True)
                            best = sorted_results[0]
                            best_c_code = (best.get("country_code") or "").upper()

                            # If best candidate is in India (or no other options)
                            if best_c_code == "IN" or "india" in (best.get("country") or "").lower():
                                try:
                                    lat = float(best.get("latitude"))
                                    lng = float(best.get("longitude"))
                                    if math.isfinite(lat) and math.isfinite(lng):
                                        return {
                                            "name": best.get("name") or clean_query,
                                            "latitude": lat,
                                            "longitude": lng,
                                            "country": best.get("country", "India"),
                                            "country_code": best.get("country_code", "IN"),
                                            "admin1": best.get("admin1", ""),
                                            "elevation": best.get("elevation"),
                                            "timezone": best.get("timezone", "Asia/Kolkata"),
                                        }
                                except (TypeError, ValueError):
                                    pass

                        # If Open-Meteo returned no Indian candidate, trigger OpenWeather geocoding fallback
                        print(f"[GEOCODING] Open-Meteo had no top Indian match for \"{clean_query}\", trying OpenWeather fallback...")
                        ow_match = GeocodingService._geocode_openweather(clean_query)
                        if ow_match:
                            return ow_match

                        if not results:
                            print(f"[WEATHER ERROR] Geocoding failed for \"{clean_query}\": no results found")
                            return None
                    elif res.status_code in (500, 502, 503, 504, 429):
                        last_error = f"HTTP {res.status_code}"
                        continue
            except (httpx.RequestError, httpx.TimeoutException) as exc:
                last_error = str(exc)
                continue

        # Final OpenWeather fallback if Open-Meteo had transient error
        ow_match = GeocodingService._geocode_openweather(clean_query)
        if ow_match:
            return ow_match

        print(f"[WEATHER ERROR] Geocoding failed for \"{clean_query}\": {last_error}")
        return None

    @staticmethod
    def geocode_place(place_name: str) -> Optional[Dict[str, Any]]:
        """Converts user-entered place name into coordinates (alias)."""
        return GeocodingService.geocode(place_name)

    @staticmethod
    def geocodePlace(place_name: str) -> Optional[Dict[str, Any]]:
        """Converts user-entered place name into coordinates (camelCase alias)."""
        return GeocodingService.geocode(place_name)

geocoding_service = GeocodingService()
geocodePlace = GeocodingService.geocode
geocode_place = GeocodingService.geocode

