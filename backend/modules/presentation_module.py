"""
Presentation Module: Converts structured safety scores into concise, human-readable explanations.
Functions deterministically without requiring an LLM connection.
"""

class PresentationService:
    def format_driver_alert(self, stop_name: str, risk_level: str, recommended_stop: str, distance_km: float) -> str:
        if risk_level == "HIGH":
            return (
                f"ALERT: {stop_name} has high flood risk at arrival window. "
                f"Recommended Reroute: {recommended_stop} ({distance_km} km away, dry covered bay)."
            )
        return f"{stop_name} is operating normally with clear accessibility."

    def format_passenger_message(self, stop_name: str, is_safe: bool, recommended_stop: str) -> str:
        if not is_safe:
            return (
                f"For your safety, a drier covered platform at {recommended_stop} is recommended "
                f"due to water accumulation at {stop_name}."
            )
        return f"Your scheduled drop-off at {stop_name} is safe and clear."

presentation_service = PresentationService()
