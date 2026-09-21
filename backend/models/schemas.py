from pydantic import BaseModel, Field
from typing import List, Optional, Any, Dict

class UpcomingLocationResponse(BaseModel):
    currentSegment: str = Field(..., description="Active route segment, e.g. Bengaluru-Salem")
    upcomingCity: str = Field(..., description="Next city or key stop")
    distanceKm: float = Field(..., description="Distance to upcoming city in kilometers")
    etaMinutes: int = Field(..., description="Estimated travel time in minutes")

class StopSafetyResponse(BaseModel):
    stopId: str
    stopName: Optional[str] = "Scheduled Stop"
    riskLevel: str = Field(..., description="LOW | MODERATE | HIGH")
    score: int = Field(..., description="Risk score from 0 to 100")
    reasons: List[str] = Field(..., description="Explainable deterministic safety factors")
    alternativeSearchRequired: bool = Field(..., description="True if stop is unsafe and alternatives needed")

class CandidateStop(BaseModel):
    name: str
    distanceKm: float
    riskLevel: str
    score: int
    features: Optional[List[str]] = None

class AlternativeStopsResponse(BaseModel):
    originalStop: str
    candidates: List[CandidateStop]
    recommended: str
    recommendationReason: Optional[str] = None

class RoutePoint(BaseModel):
    name: str
    type: str  # ORIGIN | INTERMEDIATE | DESTINATION
    lat: float
    lng: float
    isUpcoming: bool = False
    isCompleted: bool = False

class RouteResponse(BaseModel):
    journeyId: str
    origin: str
    destination: str
    intermediateCities: List[str]
    totalDistanceKm: float
    distanceCoveredKm: float
    waypoints: List[RoutePoint]

class WeatherData(BaseModel):
    city: str
    temperatureC: float
    condition: str
    rainfallMmPerHour: float
    windSpeedKmH: float
    humidityPct: int
    forecastTime: str
    apparentTemperatureC: Optional[float] = None
    weatherCode: Optional[int] = None
    cloudCoverPct: Optional[int] = None
    precipitationMm: Optional[float] = None
    precipitationProbabilityPct: Optional[int] = None
    visibilityMeters: Optional[float] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    visibilityKm: Optional[float] = None
    dataSource: Optional[str] = "Open-Meteo"
    error: Optional[str] = None

class LocationWeatherInfo(BaseModel):
    locationName: str
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    temperatureC: Optional[float] = None
    condition: Optional[str] = None
    rainfallMmPerHour: Optional[float] = None
    precipitationProbabilityPct: Optional[int] = None
    humidityPct: Optional[int] = None
    windSpeedKmH: Optional[float] = None
    visibilityKm: Optional[float] = None
    apparentTemperatureC: Optional[float] = None
    forecastTime: Optional[str] = None
    areaDetails: Optional[str] = None
    distanceKm: Optional[float] = None
    etaMinutes: Optional[int] = None
    error: Optional[str] = None

class NormalizedRouteResponse(BaseModel):
    provider: str  # "OpenRouteService" or "OSRM"
    distanceMeters: float
    distanceKm: float
    durationSeconds: float
    durationMinutes: float
    geometry: Optional[Any] = None
    routeCoordinates: List[Dict[str, float]] = []
    steps: List[Any] = []
    error: Optional[str] = None

class DynamicRouteWeatherResponse(BaseModel):
    source: LocationWeatherInfo
    destination: LocationWeatherInfo
    upcomingLocation: Optional[LocationWeatherInfo] = None
    waypoints: List[LocationWeatherInfo] = []
    totalDistanceKm: Optional[float] = None
    etaMinutes: Optional[int] = None
    currentSegment: Optional[str] = None
    provider: Optional[str] = None
    routeCoordinates: Optional[List[Dict[str, float]]] = None
    error: Optional[str] = None

class AlertData(BaseModel):
    id: str
    title: str
    severity: str  # LOW | MODERATE | HIGH
    location: str
    description: str
    recommendedAction: str

class JourneyStatusResponse(BaseModel):
    busId: str
    journeyId: str
    origin: str
    destination: str
    currentLocation: str
    nextLocation: str
    currentSpeedKmH: int
    distanceRemainingKm: float
    estimatedArrival: str
    routeStatus: str
    lastUpdate: str

class RouteAnalysisRequest(BaseModel):
    source: str = Field(..., description="Origin city or location name")
    destination: str = Field(..., description="Destination city or location name")

class DynamicRiskAssessment(BaseModel):
    score: int = Field(..., description="Risk score 0-100")
    level: str = Field(..., description="LOW | MEDIUM | HIGH")
    reasons: List[str] = Field(default_factory=list, description="Explainable deterministic safety factors")
    factors: Dict[str, Any] = Field(default_factory=dict, description="Numerical atmospheric and hazard factors")

class DynamicStopSafety(BaseModel):
    stopName: str
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    riskLevel: str
    score: int
    reasons: List[str]
    alternativeSearchRequired: bool
    candidates: List[CandidateStop] = []
    recommendationReason: Optional[str] = None

class RouteAnalysisResponse(BaseModel):
    source: LocationWeatherInfo
    destination: LocationWeatherInfo
    upcomingLocation: Optional[LocationWeatherInfo] = None
    route: NormalizedRouteResponse
    weatherSamples: List[LocationWeatherInfo] = []
    hazards: Dict[str, Any] = Field(default_factory=lambda: {"active": False, "alerts": []})
    riskAssessment: DynamicRiskAssessment
    stopSafety: DynamicStopSafety
    journeyTelemetry: Dict[str, Any] = Field(default_factory=dict)
    error: Optional[str] = None

