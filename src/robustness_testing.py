
from recommendation_engine import RecommendationEngine


class RobustnessTester:

    def __init__(self):
        self.engine = RecommendationEngine()
        self.results = []

    # Run one recommendation test safely
    def run_test(self, test_name, inputs, expect_error=False):

        print(f"\nTesting: {test_name}")

        try:
            recommendations = self.engine.recommend_destinations(
                budget=inputs["budget"],
                days=inputs["days"],
                people=inputs["people"],
                interests=inputs["interests"],
                month=inputs["month"],
                top_n=5
            )

            if expect_error:
                status = "WARNING"
                message = "Invalid input was accepted without an error."
            elif recommendations is None:
                status = "FAILED"
                message = "Recommendation engine returned None."
            else:
                status = "PASSED"
                message = (
                    f"System responded successfully. "
                    f"Recommendations: {len(recommendations)}"
                )

                # Check recommendation scores
                for item in recommendations:
                    score = item.get("recommendation_score")

                    if score is None or not 0 <= float(score) <= 100:
                        status = "FAILED"
                        message = "Invalid recommendation score detected."
                        break

                # Check duplicate destinations
                if status == "PASSED":
                    names = [
                        item.get("destination")
                        for item in recommendations
                    ]

                    if len(names) != len(set(names)):
                        status = "WARNING"
                        message = "Duplicate destinations detected."

        except (ValueError, TypeError, KeyError) as error:

            if expect_error:
                status = "PASSED"
                message = f"Invalid input handled correctly: {error}"
            else:
                status = "FAILED"
                message = f"Unexpected input error: {error}"

        except Exception as error:

            status = "FAILED"
            message = f"Unexpected error: {error}"

        self.results.append({
            "test": test_name,
            "status": status,
            "message": message
        })

        print("Status:", status)
        print("Result:", message)

    # Test 1: Normal input
    def test_normal_input(self):

        self.run_test(
            "Normal input",
            {
                "budget": 15000,
                "days": 4,
                "people": 2,
                "interests": ["beach", "adventure"],
                "month": 3
            }
        )

    # Test 2: Zero budget
    def test_zero_budget(self):

        self.run_test(
            "Zero budget",
            {
                "budget": 0,
                "days": 4,
                "people": 2,
                "interests": ["beach"],
                "month": 3
            },
            expect_error=True
        )

    # Test 3: Negative travel days
    def test_negative_days(self):

        self.run_test(
            "Negative travel days",
            {
                "budget": 15000,
                "days": -2,
                "people": 2,
                "interests": ["beach"],
                "month": 3
            },
            expect_error=True
        )

    # Test 4: Zero people
    def test_zero_people(self):

        self.run_test(
            "Zero people",
            {
                "budget": 15000,
                "days": 4,
                "people": 0,
                "interests": ["beach"],
                "month": 3
            },
            expect_error=True
        )

    # Test 5: Very small budget
    def test_small_budget(self):

        self.run_test(
            "Very small budget",
            {
                "budget": 100,
                "days": 2,
                "people": 1,
                "interests": ["nature"],
                "month": 3
            }
        )

    # Test 6: Very large budget
    def test_large_budget(self):

        self.run_test(
            "Very large budget",
            {
                "budget": 1000000,
                "days": 7,
                "people": 2,
                "interests": ["adventure"],
                "month": 6
            }
        )

    # Test 7: Different travel month
    def test_different_month(self):

        self.run_test(
            "Different travel month",
            {
                "budget": 15000,
                "days": 4,
                "people": 2,
                "interests": ["beach"],
                "month": 12
            }
        )

    # Test 8: Different number of people
    def test_different_people(self):

        self.run_test(
            "Different number of people",
            {
                "budget": 15000,
                "days": 4,
                "people": 4,
                "interests": ["nature"],
                "month": 3
            }
        )

    # Test 9: Different interests
    def test_different_interests(self):

        self.run_test(
            "Different interests",
            {
                "budget": 15000,
                "days": 4,
                "people": 2,
                "interests": ["historical", "wildlife"],
                "month": 3
            }
        )

    # Test 10: Invalid month
    def test_invalid_month(self):

        self.run_test(
            "Invalid month",
            {
                "budget": 15000,
                "days": 4,
                "people": 2,
                "interests": ["beach"],
                "month": 15
            },
            expect_error=True
        )

    # Run all tests
    def run_all_tests(self):

        print("\n========== ROBUSTNESS TESTING ==========")

        self.test_normal_input()
        self.test_zero_budget()
        self.test_negative_days()
        self.test_zero_people()
        self.test_small_budget()
        self.test_large_budget()
        self.test_different_month()
        self.test_different_people()
        self.test_different_interests()
        self.test_invalid_month()

        self.display_summary()

    # Display final results
    def display_summary(self):

        print("\n========== TEST SUMMARY ==========")

        passed = sum(
            1 for result in self.results
            if result["status"] == "PASSED"
        )

        failed = sum(
            1 for result in self.results
            if result["status"] == "FAILED"
        )

        warnings = sum(
            1 for result in self.results
            if result["status"] == "WARNING"
        )

        for result in self.results:
            print(
                f'{result["test"]}: '
                f'{result["status"]} - {result["message"]}'
            )

        print("\nTotal tests:", len(self.results))
        print("Passed:", passed)
        print("Failed:", failed)
        print("Warnings:", warnings)

        print("\n==================================")


if __name__ == "__main__":

    tester = RobustnessTester()
    tester.run_all_tests()
