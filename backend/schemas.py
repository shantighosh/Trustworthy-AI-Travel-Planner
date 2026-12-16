
from pydantic import BaseModel, Field
from typing import List, Optional


class RecommendationRequest(BaseModel):
    budget: float = Field(gt=0, description="Total travel budget in INR")
    days: int = Field(gt=0, le=30)
    people: int = Field(gt=0, le=50)
    interests: List[str] = Field(default_factory=list)
    month: Optional[int] = Field(default=None, ge=1, le=12)
    top_n: int = Field(default=5, ge=1, le=20)


class DestinationRecommendation(BaseModel):
    destination: str
    state: str
    category: str
    estimated_budget: float
    rating: float
    visit_duration_hours: float
    destination_score: float
    weather_score: float
    rain_risk_score: float

    # New location fields
    latitude: float
    longitude: float


class RecommendationResponse(BaseModel):
    message: str
    total_found: int
    recommendations: List[DestinationRecommendation]

class ItineraryRequest(BaseModel):
    destination: str
    days: int = Field(gt=0, le=30)
    people: int = Field(gt=0, le=50)
    budget: float = Field(gt=0)


class ItineraryResponse(BaseModel):
    message: str
    destination: str
    total_days: int
    itinerary: List[dict]
