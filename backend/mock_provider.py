"""
MOCK / DEMO DATA PROVIDER
Labelled explicitly as mock/demo data for academic and hackathon presentations.
Simulates:
- Bengaluru -> Salem -> Madurai journey
- Salem heavy rain & localized curb flooding scenario
- Evaluated alternative candidate stops (Stop A, Stop B, Stop C)
"""

from typing import Dict, Any

MOCK_DEMO_DATA: Dict[str, Any] = {
    "journey": {
        "journeyId": "demo-001",
        "busId": "KA-01-SB-8821",
        "origin": "Bengaluru",
        "destination": "Madurai",
        "currentSegment": "Bengaluru-Salem",
        "currentLocation": "Thoppur Ghats (Approaching Salem)",
        "upcomingCity": "Salem",
        "distanceKm": 35.4,
        "etaMinutes": 42,
        "currentSpeedKmH": 58,
        "totalDistanceKm": 435.0,
        "distanceRemainingKm": 248.0,
        "estimatedArrival": "18:45 (3h 15m remaining)",
        "routeStatus": "On Schedule • Caution Weather Ahead",
        "lastUpdate": "Just now",
        "waypoints": [
            {"name": "Bengaluru (Majestic Terminal)", "type": "ORIGIN", "lat": 12.9716, "lng": 77.5946, "isCompleted": True},
            {"name": "Hosur", "type": "INTERMEDIATE", "lat": 12.7409, "lng": 77.8253, "isCompleted": True},
            {"name": "Dharmapuri", "type": "INTERMEDIATE", "lat": 12.1211, "lng": 78.1582, "isCompleted": True},
            {"name": "Salem (Scheduled Stop)", "type": "INTERMEDIATE", "lat": 11.6643, "lng": 78.1460, "isUpcoming": True},
            {"name": "Namakkal", "type": "INTERMEDIATE", "lat": 11.2189, "lng": 78.1674, "isUpcoming": False},
            {"name": "Karur", "type": "INTERMEDIATE", "lat": 10.9601, "lng": 78.0766, "isUpcoming": False},
            {"name": "Dindigul", "type": "INTERMEDIATE", "lat": 10.3673, "lng": 77.9803, "isUpcoming": False},
            {"name": "Madurai (Mattuthavani)", "type": "DESTINATION", "lat": 9.9252, "lng": 78.1198, "isUpcoming": False},
        ],
    },
    
    # UNHEALTHY / UNSAFE SCENARIO (DEMO DEFAULT)
    "unsafe_scenario": {
        "weather": {
            "city": "Salem",
            "temperatureC": 23.5,
            "condition": "Heavy Rain & Thunderstorms",
            "rainfallMmPerHour": 48.0,
            "windSpeedKmH": 34.0,
            "humidityPct": 92,
            "forecastTime": "16:15 (Expected Arrival Window)",
        },
        "alerts": [
            {
                "id": "ALT-SLM-01",
                "title": "Severe Waterlogging & Low-Lying Curb Inundation",
                "severity": "HIGH",
                "location": "Salem Old Bus Stand & Meyyanur Bypass",
                "description": "Intense cloudburst (48mm/hr) detected. Storm drains over capacity near scheduled boarding platforms.",
                "recommendedAction": "Reroute passenger boarding/drop-off to elevated high-ground shelter.",
            }
        ],
        "stop_safety": {
            "stopId": "salem-demo-stop",
            "stopName": "Salem Scheduled Stop (Old Bus Stand)",
            "riskLevel": "HIGH",
            "score": 78,
            "reasons": [
                "Heavy rainfall near the scheduled stop (48 mm/hr)",
                "High hazard severity in the stop area: curb water pooling 20cm",
                "Traffic bottleneck on station approach (+14 min delay)",
            ],
            "alternativeSearchRequired": True,
        },
        "alternative_stops": {
            "originalStop": "Salem Demo Stop (Old Bus Stand)",
            "candidates": [
                {
                    "name": "Stop A (Salem New Bus Stand Bay 3)",
                    "distanceKm": 0.8,
                    "riskLevel": "LOW",
                    "score": 22,
                    "features": ["Elevated dry concrete concourse", "Full rain canopy", "Zero flood risk"],
                },
                {
                    "name": "Stop B (AVR Circle Elevated Shelter)",
                    "distanceKm": 1.2,
                    "riskLevel": "MODERATE",
                    "score": 49,
                    "features": ["Covered bus bay", "Moderate street drainage", "Slight pedestrian queue"],
                },
                {
                    "name": "Stop C (Kandhampatti Bypass Platform)",
                    "distanceKm": 1.5,
                    "riskLevel": "HIGH",
                    "score": 74,
                    "features": ["Open-air waiting bench", "Low elevation", "Puddle accumulation"],
                },
            ],
            "recommended": "Stop A (Salem New Bus Stand Bay 3)",
            "recommendationReason": "Stop A is 0.8 km away with LOW risk (Score: 22). It offers an elevated concrete platform and complete overhead rain shelter.",
        },
    },

    # SAFE SCENARIO (FOR VERIFYING THE 'KEEP ORIGINAL STOP' BRANCH)
    "safe_scenario": {
        "weather": {
            "city": "Salem",
            "temperatureC": 28.0,
            "condition": "Partly Cloudy",
            "rainfallMmPerHour": 0.0,
            "windSpeedKmH": 12.0,
            "humidityPct": 55,
            "forecastTime": "16:15 (Expected Arrival Window)",
        },
        "alerts": [],
        "stop_safety": {
            "stopId": "salem-demo-stop",
            "stopName": "Salem Scheduled Stop (Old Bus Stand)",
            "riskLevel": "LOW",
            "score": 15,
            "reasons": [
                "Dry pavement and clear visibility",
                "Normal traffic circulation at boarding bay",
                "Zero active hazard advisories",
            ],
            "alternativeSearchRequired": False,
        },
        "alternative_stops": {
            "originalStop": "Salem Scheduled Stop",
            "candidates": [],
            "recommended": "Salem Scheduled Stop (Original)",
            "recommendationReason": "Current scheduled stop is safe to use. No alternative reroute needed.",
        },
    },
}
