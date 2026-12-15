
from pathlib import Path
import subprocess
import sys

from recommendation_engine import RecommendationEngine
from trust_validation import run_validation
from robustness_testing import RobustnessTester


def main():

    print("\n" + "=" * 60)
    print(" TRUSTWORTHY AI SMART TRAVEL PLANNER")
    print("=" * 60)

    # USER INPUT
    budget = 15000
    days = 4
    people = 2
    interests = ["beach", "adventure"]
    month = 3

    # STEP 1: RECOMMENDATIONS
    print("\n[STEP 1] DESTINATION RECOMMENDATIONS")

    engine = RecommendationEngine()

    recommendations = engine.recommend_destinations(
        budget=budget,
        days=days,
        people=people,
        interests=interests,
        month=month,
        top_n=10
    )

    if recommendations is None or len(recommendations) == 0:
        print("No suitable destinations found.")
        return

    for index, item in enumerate(recommendations, start=1):
        print(f"\nRecommendation {index}")

        if isinstance(item, dict):
            print("Destination:", item.get("destination"))
            print("State:", item.get("state"))
            print("Category:", item.get("category"))
            print("Estimated Budget:", item.get("estimated_budget"))
            print("Rating:", item.get("rating"))
            print("Recommendation Score:", item.get("recommendation_score"))

        else:
            print("Destination:", item)

    # STEP 2: TRUST VALIDATION
    print("\n[STEP 2] TRUST VALIDATION")

    try:
        run_validation()
    except Exception as error:
        print("Trust validation could not complete:")
        print(error)

    # STEP 3: FAIRNESS EVALUATION
    print("\n[STEP 3] FAIRNESS EVALUATION")

    fairness_script = (
        Path(__file__).resolve().parent
        / "fairness_evaluation.py"
    )

    try:
        result = subprocess.run(
            [sys.executable, str(fairness_script)],
            check=False
        )

        if result.returncode == 0:
            print("\nFairness evaluation completed.")
        else:
            print("\nFairness evaluation reported an error.")

    except Exception as error:
        print("Could not run fairness evaluation:", error)

    # STEP 4: ROBUSTNESS TESTING
    print("\n[STEP 4] ROBUSTNESS TESTING")

    try:
        tester = RobustnessTester()
        tester.run_all_tests()
    except Exception as error:
        print("Robustness testing could not complete:")
        print(error)

    # FINAL MESSAGE
    print("\n" + "=" * 60)
    print(" TRUSTWORTHY AI TESTING FINISHED")
    print("=" * 60)

    print("Please review all generated reports and test results.")


if __name__ == "__main__":
    main()
