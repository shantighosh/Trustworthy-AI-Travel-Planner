from pathlib import Path
import sys
import json
import numpy as np
import pandas as pd
from datetime import datetime

# --------------------------------------------------
# PROJECT CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(BASE_DIR / "src"))

from model_package import (
    load_model,
    load_destination_data,
    FEATURE_COLUMNS
)

OUTPUT_DIR = BASE_DIR / "data" / "processed" / "fairness_reports"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

TOP_PERCENT = 20
MIN_GROUP_SIZE = 5

# --------------------------------------------------
# HEADER
# --------------------------------------------------

print("=" * 60)
print("TRUSTWORTHY AI TRAVEL PLANNER")
print("FAIRNESS AND RECOMMENDATION DISTRIBUTION AUDIT")
print("=" * 60)

# --------------------------------------------------
# STEP 1: LOAD MODEL AND DATASET
# --------------------------------------------------

print("\n1. Loading model and dataset...")

model = load_model()
df = load_destination_data()

print("Model loaded successfully.")
print("Dataset records:", len(df))

# --------------------------------------------------
# STEP 2: GENERATE PREDICTIONS
# --------------------------------------------------

print("\n2. Generating recommendation scores...")

missing = [
    column for column in FEATURE_COLUMNS
    if column not in df.columns
]

if missing:
    raise ValueError(f"Missing model features: {missing}")

df = df.copy()

df["predicted_suitability_score"] = np.clip(
    model.predict(df[FEATURE_COLUMNS]),
    0,
    100
)

df = df.dropna(subset=["destination_id"])

df = df.drop_duplicates(
    subset=["destination_id"],
    keep="first"
)

print("Predictions generated:", len(df))

# --------------------------------------------------
# STEP 3: IDENTIFY TOP RECOMMENDATIONS
# --------------------------------------------------

print("\n3. Identifying top recommendations...")

threshold = np.percentile(
    df["predicted_suitability_score"],
    100 - TOP_PERCENT
)

df["top_recommendation"] = (
    df["predicted_suitability_score"] >= threshold
)

print("Top recommendation threshold:", round(threshold, 2))

# --------------------------------------------------
# STEP 4: GROUP FAIRNESS AUDIT
# --------------------------------------------------

def evaluate_group_fairness(data, group_column):

    results = []

    total_records = len(data)

    total_top = data["top_recommendation"].sum()

    overall_top_rate = (
        total_top / total_records * 100
        if total_records else 0
    )

    overall_mean = data[
        "predicted_suitability_score"
    ].mean()

    for group, group_data in data.groupby(
        group_column,
        dropna=False
    ):

        count = len(group_data)

        group_top = int(
            group_data["top_recommendation"].sum()
        )

        group_top_rate = (
            group_top / count * 100
            if count else 0
        )

        group_share = count / total_records * 100

        top_share = (
            group_top / total_top * 100
            if total_top else 0
        )

        results.append({

            "Group": str(group),

            "Total_Destinations": count,

            "Average_Suitability_Score": round(
                group_data[
                    "predicted_suitability_score"
                ].mean(), 2
            ),

            "Median_Suitability_Score": round(
                group_data[
                    "predicted_suitability_score"
                ].median(), 2
            ),

            "Minimum_Score": round(
                group_data[
                    "predicted_suitability_score"
                ].min(), 2
            ),

            "Maximum_Score": round(
                group_data[
                    "predicted_suitability_score"
                ].max(), 2
            ),

            "Group_Dataset_Share_Percent": round(
                group_share, 2
            ),

            "Top_Recommendation_Count": group_top,

            "Top_Recommendation_Rate_Percent": round(
                group_top_rate, 2
            ),

            "Share_Of_Top_Recommendations_Percent": round(
                top_share, 2
            ),

            "Average_Score_Difference": round(
                group_data[
                    "predicted_suitability_score"
                ].mean() - overall_mean, 2
            ),

            "Sample_Status": (
                "SUFFICIENT"
                if count >= MIN_GROUP_SIZE
                else "SMALL_SAMPLE"
            )
        })

    return pd.DataFrame(results)


# --------------------------------------------------
# STEP 5: STATE-WISE AUDIT
# --------------------------------------------------

print("\n4. Performing state-wise recommendation audit...")

state_report = evaluate_group_fairness(
    df,
    "state"
)

state_report = state_report.sort_values(
    "Average_Suitability_Score",
    ascending=False
)

state_report.to_csv(
    OUTPUT_DIR / "state_fairness_report.csv",
    index=False
)

print("\nSTATE-WISE RESULTS")

print(state_report.to_string(index=False))


# --------------------------------------------------
# STEP 6: CATEGORY-WISE AUDIT
# --------------------------------------------------

print("\n5. Performing category-wise recommendation audit...")

category_report = evaluate_group_fairness(
    df,
    "category"
)

category_report = category_report.sort_values(
    "Average_Suitability_Score",
    ascending=False
)

category_report.to_csv(
    OUTPUT_DIR / "category_fairness_report.csv",
    index=False
)

print("\nCATEGORY-WISE RESULTS")

print(category_report.to_string(index=False))


# --------------------------------------------------
# STEP 7: GENERATE SUMMARY
# --------------------------------------------------

print("\n6. Generating fairness audit summary...")

summary = {

    "project": "Trustworthy AI Travel Planner",

    "audit_type": "Geographical and Category Distribution Audit",

    "generated_at": datetime.now().isoformat(),

    "total_destinations": int(len(df)),

    "total_states": int(df["state"].nunique()),

    "total_categories": int(df["category"].nunique()),

    "overall_average_score": round(
        float(df["predicted_suitability_score"].mean()),
        2
    ),

    "top_recommendation_threshold": round(
        float(threshold), 2
    ),

    "top_recommendation_percentage": TOP_PERCENT,

    "small_group_threshold": MIN_GROUP_SIZE,

    "limitations": [

        "This audit examines geographical and category distribution.",

        "It does not establish demographic fairness.",

        "The dataset does not contain real tourist preference labels.",

        "Different recommendation scores do not automatically indicate unfairness.",

        "Small groups require careful interpretation."

    ]

}

with open(
    OUTPUT_DIR / "fairness_summary.json",
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        summary,
        file,
        indent=4
    )


# --------------------------------------------------
# STEP 8: COMPLETION
# --------------------------------------------------

print("\n" + "=" * 60)

print("FAIRNESS EVALUATION COMPLETED")

print("=" * 60)

print("\nGenerated Reports:")

print(OUTPUT_DIR / "state_fairness_report.csv")

print(OUTPUT_DIR / "category_fairness_report.csv")

print(OUTPUT_DIR / "fairness_summary.json")

print("\nTotal destinations evaluated:", len(df))

print("\nAudit completed successfully.")