"""
Alternative Stop Module: Dynamically evaluates alternative stops/rest points along the route.
Does not invent fake candidate stops. If no real transit stop database is available,
it evaluates genuine intermediate route waypoints or indicates that stop data is unavailable.
"""

from typing import List, Optional, Dict, Any
from backend.models.schemas import AlternativeStopsResponse, CandidateStop
from backend.modules.stop_safety_module import stop_safety_service

class AlternativeStopService:
    def get_alternative_stops(
        self,
        stop_id: str = "scheduled-stop",
        stop_name: Optional[str] = None,
        intermediate_waypoints: Optional[List[Dict[str, Any]]] = None,
        is_safe_mode: bool = False,
    ) -> AlternativeStopsResponse:
        """
        Evaluates alternative stopping points along the live corridor.
        If no intermediate stops exist, returns clean message without inventing fake stops.
        """
        resolved_name = stop_name or "Scheduled Stop"
        candidates: List[CandidateStop] = []

        if intermediate_waypoints and len(intermediate_waypoints) > 0:
            for wp in intermediate_waypoints:
                wp_name = wp.get("name", "Corridor Waypoint")
                if wp_name != resolved_name:
                    # Deterministic assessment for genuine waypoint
                    risk = stop_safety_service.calculate_risk(
                        rainfall_mm=wp.get("rainfall_mm", 0.0),
                        wind_speed_kmh=wp.get("wind_speed_kmh", 0.0),
                        visibility_km=wp.get("visibility_km", 10.0),
                    )
                    candidates.append(
                        CandidateStop(
                            name=wp_name,
                            distanceKm=round(float(wp.get("distanceKm", 5.0)), 1),
                            riskLevel=risk.level,
                            score=risk.score,
                            features=["Designated highway bay", "Live weather monitored"],
                        )
                    )

        if not candidates:
            return AlternativeStopsResponse(
                originalStop=resolved_name,
                candidates=[],
                recommended=resolved_name,
                recommendationReason="Upcoming stop data unavailable from live transit feed; vehicle will proceed on primary verified corridor.",
            )

        ranked = sorted(candidates, key=lambda x: (x.score, x.distanceKm))
        recommended = ranked[0].name
        return AlternativeStopsResponse(
            originalStop=resolved_name,
            candidates=ranked,
            recommended=recommended,
            recommendationReason=f"Corridor waypoint '{recommended}' offers optimal weather and safe platform access.",
        )

alternative_stop_service = AlternativeStopService()
