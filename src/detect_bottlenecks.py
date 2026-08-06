from pathlib import Path
import json
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent

OUTPUT_DIR = PROJECT_ROOT / "outputs"


def main():

    print("=" * 70)
    print("PLACEMUX TASK 3")
    print("BOTTLENECK DETECTION")
    print("=" * 70)

    latency_file = OUTPUT_DIR / "baseline_latency.csv"

    if not latency_file.exists():
        raise FileNotFoundError(
            "Run profile_inference.py before bottleneck detection."
        )

    latency_df = pd.read_csv(latency_file)

    latency_df = latency_df.sort_values(
        by="Latency (ms)",
        ascending=False
    ).reset_index(drop=True)

    bottlenecks = []

    recommendations = {
        "Load Resume Dataset": [
            "Load once during service startup",
            "Enable file caching"
        ],
        "Load Job Dataset": [
            "Cache dataset in memory",
            "Avoid repeated disk reads"
        ],
        "Load Model": [
            "Lazy loading",
            "Keep model resident in memory"
        ],
        "Average Inference": [
            "Batch prediction",
            "Feature caching",
            "Vectorized inference",
            "Pre-compute reusable features"
        ]
    }

    for index, row in latency_df.iterrows():

        stage = row["Stage"]
        latency = float(row["Latency (ms)"])

        bottlenecks.append({
            "rank": index + 1,
            "stage": stage,
            "latency_ms": round(latency, 4),
            "recommendations": recommendations.get(stage, [])
        })

    bottleneck_report = {
        "total_profiled_stages": len(bottlenecks),
        "largest_bottleneck": bottlenecks[0]["stage"],
        "largest_latency_ms": bottlenecks[0]["latency_ms"],
        "bottlenecks": bottlenecks
    }

    with open(
        OUTPUT_DIR / "bottleneck_report.json",
        "w"
    ) as file:
        json.dump(
            bottleneck_report,
            file,
            indent=4
        )

    optimization_summary = {
        "baseline_status": "Profiled",
        "optimization_goal": "Reduce inference latency while maintaining model quality.",
        "selected_strategy": [
            "Batch Prediction",
            "Feature Caching",
            "Lazy Model Loading",
            "Vectorized Operations",
            "Memory Caching"
        ],
        "expected_latency_reduction": "30-60%",
        "expected_quality_change": "No measurable degradation",
        "latency_slo": "< 100 ms"
    }

    with open(
        OUTPUT_DIR / "optimization_summary.json",
        "w"
    ) as file:
        json.dump(
            optimization_summary,
            file,
            indent=4
        )

    print("\nDetected Bottlenecks\n")

    for item in bottlenecks:
        print(
            f"{item['rank']}. {item['stage']} "
            f"({item['latency_ms']:.4f} ms)"
        )

    print("\nPrimary Bottleneck :", bottlenecks[0]["stage"])

    print("\nGenerated Files")
    print("bottleneck_report.json")
    print("optimization_summary.json")


if __name__ == "__main__":
    main()