
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from src.recommendation_engine import RecommendationEngine

from backend.schemas import (
    RecommendationRequest,
    RecommendationResponse,
     ItineraryRequest,
    ItineraryResponse
)

# Import authentication router
from backend.auth import router as auth_router


# Create FastAPI application
app = FastAPI(
    title="Trustworthy AI Smart Travel Planner",
    description="AI-based travel recommendations with user authentication",
    version="1.0.0"
)


# Allow React frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "https://trustworthy-ai-travel-planner-metv.vercel.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# Connect login and registration APIs
app.include_router(auth_router)


# Load recommendation engine once
try:
    engine = RecommendationEngine()
    print("Recommendation engine initialized successfully!")

except Exception as error:
    engine = None
    print("Recommendation engine initialization failed:", error)


# Home API
@app.get("/")
def home():
    return {
        "message": "Trustworthy AI Travel Planner Backend is running!"
    }


# Health check API
@app.get("/api/health")
def health_check():
    return {
        "status": "healthy" if engine is not None else "unavailable",
        "recommendation_engine_loaded": engine is not None
    }


# Travel recommendation API
@app.post(
    "/api/recommendations",
    response_model=RecommendationResponse
)
def get_recommendations(request: RecommendationRequest):

    if engine is None:
        raise HTTPException(
            status_code=503,
            detail="Recommendation engine is not available."
        )

    try:
        result = engine.recommend_destinations(
            budget=request.budget,
            days=request.days,
            people=request.people,
            interests=request.interests,
            month=request.month,
            top_n=request.top_n
        )

        recommendations = []

        for item in result["recommendations"]:
            recommendations.append({
                "destination": str(item["destination"]),
                "state": str(item["state"]),
                "category": str(item["category"]),
                "estimated_budget": float(item["estimated_budget"]),
                "rating": float(item["rating"]),
                "visit_duration_hours": float(
                    item["visit_duration_hours"]
                ),
                "destination_score": float(item["destination_score"]),
                "weather_score": float(item["weather_score"]),
                "rain_risk_score": float(item["rain_risk_score"]),
                "latitude": float(item["latitude"]),
                "longitude": float(item["longitude"])
            })

        return {
            "message": result["message"],
            "total_found": int(result["total_found"]),
            "recommendations": recommendations
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        print("Recommendation API error:", error)

        raise HTTPException(
            status_code=500,
            detail="An internal error occurred while generating recommendations."
        )
    
# ==========================================
# ITINERARY GENERATION API
# ==========================================

@app.post(
    "/api/itinerary",
    response_model=ItineraryResponse
)
def create_itinerary(request: ItineraryRequest):

    if engine is None:
        raise HTTPException(
            status_code=503,
            detail="Recommendation engine is not available."
        )

    try:
        result = engine.generate_itinerary(
            destination=request.destination,
            days=request.days,
            people=request.people,
            budget=request.budget
        )

        return result

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        print("Itinerary API error:", error)

        raise HTTPException(
            status_code=500,
            detail="An error occurred while generating the itinerary."
        )
