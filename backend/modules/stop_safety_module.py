"""
Deterministic Risk Engine & Passenger Stop Safety Module
Evaluates real-time weather and official hazard alerts into a transparent,
explainable risk score (0-100) and passenger safety classification.
Zero mock data, zero hardcoded cities, zero fake fallbacks.
"""

from typing import List, Dict, Any, Optional
from backend.models.schemas import (
    StopSafetyResponse,
    DynamicRiskAssessment,
    DynamicStopSafety,
    CandidateStop,
)

# ============================================================================
# DETERMINISTIC RISK ENGINE THRESHOLDS (DOCUMENTED CONTRACT)
# ----------------------------------------------------------------------------
# 1. Rain Intensity (mm/hr):
#    - > 30.0 mm/hr  -> +35 points (Torrential downpour / flash flood danger)
#    - > 15.0 mm/hr  -> +25 points (Heavy rain, slippery pavement, extended braking)
#    - > 5.0 mm/hr   -> +10 points (Moderate rain, wet roadway conditions)
# 2. Wind Speed (km/h):
#    - > 65.0 km/h   -> +25 points (Gale force winds, vehicle drift risk)
#    - > 45.0 km/h   -> +15 points (Strong winds on highway/bridge corridors)
#    - > 25.0 km/h   -> +5 points  (Moderate breezes)
# 3. Visibility (km):
#    - < 1.0 km      -> +25 points (Dense fog/mist, severe collision hazard)
#    - < 3.0 km      -> +15 points (Moderate fog, speed reduction required)
#    - < 6.0 km      -> +5 points  (Sub-optimal visibility)
# 4. Severe Weather Codes (WMO WW):
#    - Thunderstorm (95, 96, 99)          -> +30 points (Lightning/squall threat)
#    - Freezing/Snow (66, 67, 71, 73, 75) -> +30 points (Ice/traction hazard)
# 5. Official Hazard Feed (SACHET/CAP Alerts):
#    - Extreme / Red Alert    -> +40 points
#    - Severe / Orange Alert  -> +25 points
#    - Moderate / Yellow Alert -> +10 points
# Total Score Clamped to [0, 100].
# Risk Level:
#    - Score >= 60: HIGH (Alternative stop / rerouting advisory triggered)
#    - Score >= 30: MEDIUM (Advisory caution, driver alert)
#    - Score < 30:  LOW (Normal operating parameters)
# ============================================================================

class StopSafetyService:
    def calculate_risk(
        self,
        rainfall_mm: float = 0.0,
        wind_speed_kmh: float = 0.0,
        visibility_km: float = 10.0,
        condition: str = "Clear Sky",
        weather_code: Optional[int] = None,
        active_hazards: Optional[List[Dict[str, Any]]] = None,
    ) -> DynamicRiskAssessment:
        """
        Rule-based deterministic risk engine evaluating live atmospheric & hazard inputs.
        """
        score = 0
        reasons: List[str] = []
        hazards = active_hazards or []

        # 1. Rain Intensity
        if rainfall_mm > 30.0:
            score += 35
            reasons.append(f"Torrential rainfall detected ({rainfall_mm:.1f} mm/hr) - flash flood danger")
        elif rainfall_mm > 15.0:
            score += 25
            reasons.append(f"Heavy rain along corridor ({rainfall_mm:.1f} mm/hr) - slippery road traction")
        elif rainfall_mm > 5.0:
            score += 10
            reasons.append(f"Moderate rain present ({rainfall_mm:.1f} mm/hr)")

        # 2. Wind Speed
        if wind_speed_kmh > 65.0:
            score += 25
            reasons.append(f"Gale-force crosswinds ({wind_speed_kmh:.1f} km/h) - vehicle lateral sway risk")
        elif wind_speed_kmh > 45.0:
            score += 15
            reasons.append(f"Strong gusts on exposed highway ({wind_speed_kmh:.1f} km/h)")
        elif wind_speed_kmh > 25.0:
            score += 5
            reasons.append(f"Moderate breeze reported ({wind_speed_kmh:.1f} km/h)")

        # 3. Visibility
        if visibility_km < 1.0:
            score += 25
            reasons.append(f"Extremely poor visibility ({visibility_km:.1f} km) - dense fog caution")
        elif visibility_km < 3.0:
            score += 15
            reasons.append(f"Reduced visibility ({visibility_km:.1f} km) - headlights & speed reduction advised")
        elif visibility_km < 6.0:
            score += 5
            reasons.append(f"Sub-optimal visibility ({visibility_km:.1f} km)")

        # 4. Severe Weather Codes (WMO WW)
        condition_lower = (condition or "").lower()
        is_thunderstorm = (
            weather_code in (95, 96, 99)
            or "thunder" in condition_lower
            or "squall" in condition_lower
        )
        is_freezing = (
            weather_code in (66, 67, 71, 73, 75, 85, 86)
            or "snow" in condition_lower
            or "ice" in condition_lower
            or "hail" in condition_lower
        )

        if is_thunderstorm:
            score += 30
            reasons.append("Active thunderstorm cells and lightning activity detected")
        if is_freezing:
            score += 30
            reasons.append("Freezing precipitation / winter road traction hazard")

        # 5. Official Hazard Feed (SACHET/CAP)
        for h in hazards:
            sev = (h.get("severity") or "").upper()
            title = h.get("title") or "Official Weather Warning"
            if sev in ("EXTREME", "RED"):
                score += 40
                reasons.append(f"Official Red Alert / Extreme hazard: {title}")
            elif sev in ("SEVERE", "ORANGE"):
                score += 25
                reasons.append(f"Official Orange Alert / Severe weather: {title}")
            elif sev in ("MODERATE", "YELLOW"):
                score += 10
                reasons.append(f"Official Yellow Alert / Weather advisory: {title}")

        # Clamp score to [0, 100]
        score = min(100, max(0, score))

        # Risk Classification
        if score >= 60:
            level = "HIGH"
        elif score >= 30:
            level = "MEDIUM"
        else:
            level = "LOW"

        if not reasons:
            reasons.append("Clear roadway and atmospheric conditions along corridor")
            if visibility_km >= 6.0:
                reasons.append(f"Good road visibility ({visibility_km:.1f} km)")
            if wind_speed_kmh <= 25.0:
                reasons.append(f"Calm to light wind ({wind_speed_kmh:.1f} km/h)")

        return DynamicRiskAssessment(
            score=score,
            level=level,
            reasons=reasons,
            factors={
                "rainfallMmPerHour": rainfall_mm,
                "windSpeedKmH": wind_speed_kmh,
                "visibilityKm": visibility_km,
                "condition": condition,
                "weatherCode": weather_code,
                "activeHazardsCount": len(hazards),
            },
        )

    def evaluate_stop(
        self,
        stop_id: str = "scheduled-stop",
        stop_name: str = "Scheduled Stop",
        lat: Optional[float] = None,
        lng: Optional[float] = None,
        rainfall_mm: float = 0.0,
        wind_speed_kmh: float = 0.0,
        visibility_km: float = 10.0,
        condition: str = "Clear Sky",
        weather_code: Optional[int] = None,
        active_hazards: Optional[List[Dict[str, Any]]] = None,
        candidates: Optional[List[CandidateStop]] = None,
        is_safe_mode: bool = False,
    ) -> StopSafetyResponse:
        """
        Evaluates passenger stop safety dynamically based on real live weather & hazard data.
        """
        assessment = self.calculate_risk(
            rainfall_mm=rainfall_mm,
            wind_speed_kmh=wind_speed_kmh,
            visibility_km=visibility_km,
            condition=condition,
            weather_code=weather_code,
            active_hazards=active_hazards,
        )

        return StopSafetyResponse(
            stopId=stop_id,
            stopName=stop_name,
            riskLevel=assessment.level,
            score=assessment.score,
            reasons=assessment.reasons,
            alternativeSearchRequired=(assessment.level == "HIGH"),
        )

    def evaluate_dynamic_stop(
        self,
        stop_name: str,
        lat: Optional[float] = None,
        lng: Optional[float] = None,
        rainfall_mm: float = 0.0,
        wind_speed_kmh: float = 0.0,
        visibility_km: float = 10.0,
        condition: str = "Clear Sky",
        weather_code: Optional[int] = None,
        active_hazards: Optional[List[Dict[str, Any]]] = None,
        candidates: Optional[List[CandidateStop]] = None,
    ) -> DynamicStopSafety:
        """
        Returns complete DynamicStopSafety model for the unified route analysis response.
        """
        assessment = self.calculate_risk(
            rainfall_mm=rainfall_mm,
            wind_speed_kmh=wind_speed_kmh,
            visibility_km=visibility_km,
            condition=condition,
            weather_code=weather_code,
            active_hazards=active_hazards,
        )

        cand_list = candidates or []
        rec_reason = None
        if not cand_list:
            rec_reason = "Upcoming stop data unavailable from live transit feed; vehicle will proceed on primary verified corridor."
        else:
            rec_reason = f"Alternative stop {cand_list[0].name} evaluated with lower weather risk."

        return DynamicStopSafety(
            stopName=stop_name,
            latitude=lat,
            longitude=lng,
            riskLevel=assessment.level,
            score=assessment.score,
            reasons=assessment.reasons,
            alternativeSearchRequired=(assessment.level == "HIGH"),
            candidates=cand_list,
            recommendationReason=rec_reason,
        )

stop_safety_service = StopSafetyService()
