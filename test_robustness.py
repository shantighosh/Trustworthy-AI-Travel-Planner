
import sys
from pathlib import Path

# Add src folder to Python path
PROJECT_ROOT = Path(__file__).resolve().parent
SRC_PATH = PROJECT_ROOT / "src"

sys.path.insert(0, str(SRC_PATH))

from recommendation_engine import RecommendationEngine


def run_robustness_tests():

    print("\n" + "=" * 60)
    print(" TRUSTWORTHY AI - ROBUSTNESS TESTING")
    print("=" * 60)

    engine = RecommendationEngine()

    test_cases = [
        {
            "name": "Normal input",
            "budget": 15000,
            "days": 4,
            "people": 2,
            "interests": ["beach", "adventure"],
            "month": 3
        },
        {
            "name": "Small budget",
            "budget": 1000,
            "days": 3,
            "people": 2,
            "interests": ["nature"],
            "month": 4
        },
        {
            "name": "Large budget",
            "budget": 100000,
            "days": 7,
            "people": 4,
            "interests": ["culture"],
            "month": 5
        },
        {
            "name": "One traveller",
            "budget": 10000,
            "days": 3,
            "people": 1,
            "interests": ["nature"],
            "month": 6
        },
        {
            "name": "Multiple travellers",
            "budget": 50000,
            "days": 5,
            "people": 10,
            "interests": ["adventure"],
            "month": 7
        },
        {
            "name": "Different month",
            "budget": 20000,
            "days": 4,
            "people": 2,
            "interests": ["beach"],
            "month": 12
        },
        {
            "name": "Zero budget",
            "budget": 0,
            "days": 4,
            "people": 2,
            "interests": ["nature"],
            "month": 3
        },
        {
            "name": "Negative budget",
            "budget": -5000,
            "days": 4,
            "people": 2,
            "interests": ["nature"],
            "month": 3
        },
        {
            "name": "Invalid month",
            "budget": 15000,
            "days": 4,
            "people": 2,
            "interests": ["beach"],
            "month": 15
        }
    ]

    results = []

    for test in test_cases:
        print("\nTest:", test["name"])

        try:
            recommendations = engine.recommend_destinations(
                budget=test["budget"],
                days=test["days"],
                people=test["people"],
                interests=test["interests"],
                month=test["month"],
                top_n=5
            )

            if recommendations is None:
                status = "WARNING"
                message = "No result returned"

            elif len(recommendations) == 0:
                status = "PASS"
                message = "No recommendations returned"

            else:
                status = "PASS"
                message = f"{len(recommendations)} recommendations returned"

            print("Status:", status)
            print("Result:", message)

        except (ValueError, TypeError) as error:
            status = "PASS"
            message = f"Input rejected: {error}"
            print("Status:", status)
            print("Result:", message)

        except Exception as error:
            status = "FAIL"
            message = str(error)
            print("Status:", status)
            print("Error:", message)

        results.append({
            "test_name": test["name"],
            "status": status,
            "message": message
        })

    # Summary
    passed = sum(r["status"] == "PASS" for r in results)
    failed = sum(r["status"] == "FAIL" for r in results)
    warnings = sum(r["status"] == "WARNING" for r in results)

    print("\n" + "=" * 60)
    print(" ROBUSTNESS TEST SUMMARY")
    print("=" * 60)
    print("Total tests:", len(results))
    print("Passed:", passed)
    print("Failed:", failed)
    print("Warnings:", warnings)

    # Save report
    import csv

    report_path = PROJECT_ROOT / "data" / "processed" / "robustness_report.csv"
    report_path.parent.mkdir(parents=True, exist_ok=True)

    with open(report_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["test_name", "status", "message"]
        )
        writer.writeheader()
        writer.writerows(results)

    print("\nReport saved at:", report_path)


if __name__ == "__main__":
    run_robustness_tests()
