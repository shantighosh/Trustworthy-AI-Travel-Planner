
import pandas as pd
from pathlib import Path
import math


class RecommendationEngine:

    def __init__(self, dataset_path=None):

        if dataset_path is None:
            project_root = Path(__file__).resolve().parent.parent
            dataset_path = (
                project_root
                / "data"
                / "processed"
                / "destination_features.csv"
            )

        self.df = pd.read_csv(dataset_path)

        required_columns = [
            "destination_id",
            "destination",
            "state",
            "average_budget_inr",
            "destination_score",
            "category",
            "rating",
            "duration_hours",
            "weather_score",
            "rain_risk_score",
            "latitude",
            "longitude",
            "month"
        ]

        missing = [
            col for col in required_columns
            if col not in self.df.columns
        ]

        if missing:
            raise ValueError(
                f"Missing columns in CSV: {missing}"
            )

        print("Destination dataset loaded successfully!")

    # ==========================================
    # DESTINATION RECOMMENDATION
    # ==========================================

    def recommend_destinations(
        self,
        budget,
        days,
        people,
        interests=None,
        month=None,
        top_n=5
    ):

        if budget <= 0 or days <= 0 or people <= 0:
            raise ValueError(
                "Budget, days and people must be positive."
            )

        if interests is None:
            interests = []

        interests = [
            str(item).strip().lower()
            for item in interests
        ]

        data = self.df.copy()

        numeric_columns = [
            "average_budget_inr",
            "destination_score",
            "rating",
            "duration_hours",
            "weather_score",
            "rain_risk_score",
            "latitude",
            "longitude",
            "month"
        ]

        for col in numeric_columns:
            data[col] = pd.to_numeric(
                data[col], errors="coerce"
            )

        data = data.dropna(subset=numeric_columns)

        if month is not None:
            data = data[data["month"] == month]

        data = data.drop_duplicates(
            subset=["destination_id"]
        )

        # Estimate total destination budget
        data["estimated_total_cost"] = (
            data["average_budget_inr"] * people
        )

        data = data[
            data["estimated_total_cost"] <= budget
        ]

        available_hours = days * 6

        data = data[
            data["duration_hours"] <= available_hours
        ]

        if data.empty:
            return {
                "message": "No destinations found within your budget and trip duration.",
                "total_found": 0,
                "recommendations": []
            }

        # 1. Budget score: maximum 30
        data["budget_score"] = (
            1 - data["estimated_total_cost"] / budget
        ) * 30

        data["budget_score"] = (
            data["budget_score"].clip(0, 30)
        )

        # 2. Destination score: maximum 25
        data["destination_score_part"] = (
            data["destination_score"].clip(0, 100) / 100
        ) * 25

        # 3. Rating score: maximum 15
        data["rating_score"] = (
            data["rating"].clip(0, 5) / 5
        ) * 15

        # 4. Interest matching score: maximum 15
        def calculate_interest_score(category):

            category = str(category).lower()

            if not interests:
                return 15

            for interest in interests:
                if interest in category:
                    return 15

            return 0

        data["interest_score"] = data["category"].apply(
            calculate_interest_score
        )

        # 5. Weather score: maximum 15
        data["weather_score_part"] = (
            data["weather_score"].clip(0, 1) * 15
        )

        # Calculate final recommendation score
        data["recommendation_score"] = (
            data["budget_score"]
            + data["destination_score_part"]
            + data["rating_score"]
            + data["interest_score"]
            + data["weather_score_part"]
        )

        data = data.sort_values(
            by="recommendation_score",
            ascending=False
        )

        results = data.head(top_n)

        recommendations = []

        for _, row in results.iterrows():

            recommendations.append({
                "destination": str(row["destination"]),
                "state": str(row["state"]),
                "category": str(row["category"]),
                "estimated_budget": round(
                    row["estimated_total_cost"], 2
                ),
                "rating": float(row["rating"]),
                "visit_duration_hours": float(
                    row["duration_hours"]
                ),
                "destination_score": round(
                    row["recommendation_score"], 2
                ),
                "weather_score": float(row["weather_score"]),
                "rain_risk_score": float(
                    row["rain_risk_score"]
                ),
                "latitude": float(row["latitude"]),
                "longitude": float(row["longitude"])
            })

        return {
            "message": "Recommendations generated successfully!",
            "total_found": len(data),
            "recommendations": recommendations
        }

    # ==========================================
    # ITINERARY GENERATION
    # ==========================================

    def generate_itinerary(
        self,
        destination,
        days,
        people,
        budget
    ):

        if days <= 0 or people <= 0 or budget <= 0:
            raise ValueError(
                "Days, people and budget must be positive."
            )

        data = self.df.copy()

        # Convert required columns into numbers
        numeric_columns = [
            "latitude",
            "longitude",
            "duration_hours",
            "average_budget_inr"
        ]

        for col in numeric_columns:
            data[col] = pd.to_numeric(
                data[col], errors="coerce"
            )

        data = data.dropna(
            subset=numeric_columns + ["destination"]
        )

        # Remove extra spaces from destination names
        data["destination"] = (
            data["destination"].astype(str).str.strip()
        )

        # Keep one record for each attraction
        data = data.drop_duplicates(
            subset=["destination_id"]
        )

        # Find the destination selected by the user
        selected = data[
            data["destination"].str.lower()
            == destination.strip().lower()
        ]

        if selected.empty:
            raise ValueError(
                "Selected destination was not found."
            )

        main_place = selected.iloc[0]

        main_lat = float(main_place["latitude"])
        main_lon = float(main_place["longitude"])

        # Calculate distance between two places
        def calculate_distance(lat1, lon1, lat2, lon2):

            earth_radius = 6371

            lat1 = math.radians(lat1)
            lon1 = math.radians(lon1)
            lat2 = math.radians(lat2)
            lon2 = math.radians(lon2)

            dlat = lat2 - lat1
            dlon = lon2 - lon1

            a = (
                math.sin(dlat / 2) ** 2
                + math.cos(lat1)
                * math.cos(lat2)
                * math.sin(dlon / 2) ** 2
            )

            c = 2 * math.atan2(
                math.sqrt(a),
                math.sqrt(1 - a)
            )

            return earth_radius * 2 * math.atan2(
                math.sqrt(a),
                math.sqrt(1 - a)
            )

        # Calculate distance from selected destination
        data["distance_from_selected"] = data.apply(
            lambda row: calculate_distance(
                main_lat,
                main_lon,
                float(row["latitude"]),
                float(row["longitude"])
            ),
            axis=1
        )
        # Update selected place with calculated distance
        main_place = data.loc[main_place.name]
        # Find nearby places within 100 km
        nearby = data[
            (data["distance_from_selected"] <= 100)
            & (
                data["destination"].str.lower()
                != destination.strip().lower()
            )
        ]

        nearby = nearby.sort_values(
            by="distance_from_selected"
        )

        # Start with selected destination
        places = [main_place]

        # Add nearby attractions
        for _, row in nearby.head(days * 3).iterrows():
            places.append(row)

        # Create day-wise itinerary
        itinerary = []

        current_day_places = []
        current_hours = 0
        day_number = 1

        for place in places:

            duration = float(place["duration_hours"])

            # Maximum planned visiting time: 6 hours per day
            if (
                current_day_places
                and current_hours + duration > 6
            ):

                itinerary.append({
                    "day": day_number,
                    "places": current_day_places
                })

                day_number += 1
                current_day_places = []
                current_hours = 0

            if day_number > days:
                break

            current_day_places.append({
                "place": str(place["destination"]),
                "state": str(place["state"]),
                "duration_hours": duration,
                "distance_km": round(
                    float(place["distance_from_selected"]), 2
                ),
                "latitude": float(place["latitude"]),
                "longitude": float(place["longitude"])
            })

            current_hours += duration

        # Add the last day's places
        if current_day_places:
            itinerary.append({
                "day": day_number,
                "places": current_day_places
            })

        return {
            "message": "Itinerary generated successfully!",
            "destination": destination,
            "total_days": days,
            "itinerary": itinerary
        }


# ==========================================
# TEST THE RECOMMENDATION ENGINE
# ==========================================

if __name__ == "__main__":

    engine = RecommendationEngine()

    result = engine.recommend_destinations(
        budget=15000,
        days=4,
        people=2,
        interests=["beach", "adventure"],
        month=3,
        top_n=5
    )

    print("\nRECOMMENDATION RESULT")
    print("--------------------")

    print(result["message"])
    print("Total destinations found:", result["total_found"])

    for item in result["recommendations"]:

        print("\nDestination:", item["destination"])
        print("State:", item["state"])
        print("Category:", item["category"])
        print("Estimated budget:", item["estimated_budget"])
        print("Rating:", item["rating"])
        print(
            "Visit duration:",
            item["visit_duration_hours"],
            "hours"
        )
        print("Recommendation score:", item["destination_score"])
        print("Latitude:", item["latitude"])
        print("Longitude:", item["longitude"])
