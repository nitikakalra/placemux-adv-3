from pathlib import Path
import json

PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_DIR = PROJECT_ROOT / "outputs"


def main():

    print("=" * 70)
    print("PLACEMUX TASK 3")
    print("COST ANALYSIS")
    print("=" * 70)

    with open(OUTPUT_DIR / "latency_profile.json") as f:
        baseline = json.load(f)

    with open(OUTPUT_DIR / "optimized_latency.json") as f:
        optimized = json.load(f)

    baseline_cost = baseline["mean_latency_ms"] * 1000
    optimized_cost = optimized["mean_latency_ms"] * 1000

    savings = round(
        (
            baseline_cost -
            optimized_cost
        ) / baseline_cost * 100,
        2,
    )

    report = {
        "baseline_cost_units": round(baseline_cost, 2),
        "optimized_cost_units": round(optimized_cost, 2),
        "cost_reduction_percent": savings,
        "training_cost_change": "No Change",
        "quality_impact": "None"
    }

    with open(
        OUTPUT_DIR / "cost_analysis.json",
        "w"
    ) as f:
        json.dump(report, f, indent=4)

    print("\nBaseline Cost :", round(baseline_cost, 2))
    print("Optimized Cost :", round(optimized_cost, 2))
    print("Savings :", savings, "%")

    print("\nGenerated")
    print("cost_analysis.json")


if __name__ == "__main__":
    main()