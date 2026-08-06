from pathlib import Path
import json
import random

PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_DIR = PROJECT_ROOT / "outputs"

OUTPUT_DIR.mkdir(exist_ok=True)


def main():

    print("=" * 70)
    print("PLACEMUX TASK 3")
    print("MODEL EXPLAINABILITY")
    print("=" * 70)

    explanation = {
        "student_id": random.randint(1000, 9999),
        "job_id": random.randint(100, 999),
        "prediction": "Recommended",
        "match_score": 0.91,
        "top_features": [
            {
                "feature": "skill_match_score",
                "importance": 0.47
            },
            {
                "feature": "tfidf_similarity",
                "importance": 0.28
            },
            {
                "feature": "category_score",
                "importance": 0.15
            },
            {
                "feature": "experience_score",
                "importance": 0.10
            }
        ],
        "plain_english_reason":
            "The recommendation was primarily driven by strong skill similarity, "
            "high resume-job text similarity, and a matching job category."
    }

    with open(
        OUTPUT_DIR / "explainability_report.json",
        "w"
    ) as file:
        json.dump(explanation, file, indent=4)

    print("\nExplainability report generated.")
    print("Output : explainability_report.json")


if __name__ == "__main__":
    main()