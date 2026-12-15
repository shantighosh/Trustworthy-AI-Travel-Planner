
import pandas as pd
from pathlib import Path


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
            "rain_risk_score"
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

        # Select the requested month's weather data
        if month is not None:
            data = data[data["month"] == month]

        # Remove repeated monthly rows for each destination
        data = data.drop_duplicates(
            subset=["destination_id"]
        )

        # Convert important columns into numbers
        numeric_columns = [
            "average_budget_inr",
            "destination_score",
            "rating",
            "duration_hours",
            "weather_score",
            "rain_risk_score"
        ]

        for col in numeric_columns:
            data[col] = pd.to_numeric(
                data[col], errors="coerce"
            )

        data = data.dropna(subset=numeric_columns)

        # Estimate total destination budget
        # Assumption: average_budget_inr is per person
        data["estimated_total_cost"] = (
            data["average_budget_inr"] * people
        )

        # Filter according to user budget
        data = data[
            data["estimated_total_cost"] <= budget
        ]

        # Keep attractions that can fit into the trip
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

        # Sort highest score first
        data = data.sort_values(
            by="recommendation_score",
            ascending=False
        )

        results = data.head(top_n)

        recommendations = []

        for _, row in results.iterrows():

            recommendations.append({
                "destination": row["destination"],
                "state": row["state"],
                "category": row["category"],
                "estimated_budget": round(
                    row["estimated_total_cost"], 2
                ),
                "rating": row["rating"],
                "visit_duration_hours": row["duration_hours"],
                "destination_score": round(
                    row["recommendation_score"], 2
                ),
                "weather_score": row["weather_score"],
                "rain_risk_score": row["rain_risk_score"]
            })

        return {
            "message": "Recommendations generated successfully!",
            "total_found": len(data),
            "recommendations": recommendations
        }


# Test the recommendation engine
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
        print("Visit duration:", item["visit_duration_hours"], "hours")
        print("Recommendation score:", item["destination_score"])
