from pathlib import Path
import json

PROJECT_ROOT = Path(__file__).resolve().parent

DATA_DIR = PROJECT_ROOT / "data"
MODEL_DIR = PROJECT_ROOT / "models"
OUTPUT_DIR = PROJECT_ROOT / "outputs"

print("=" * 70)
print("PLACEMUX TASK 3")
print("FINAL PERFORMANCE VERIFICATION")
print("=" * 70)

checks = 0
passed = 0


def check(condition, message):
    global checks, passed

    checks += 1

    if condition:
        passed += 1
        print(f"[PASS] {message}")
    else:
        print(f"[FAIL] {message}")


print("\n[1] Checking datasets...")

check((DATA_DIR / "Resume.csv").exists(), "Resume dataset exists")
check((DATA_DIR / "jobs.csv").exists(), "Job dataset exists")

print("\n[2] Checking models...")

joblib_files = list(MODEL_DIR.glob("*.joblib"))

check(len(joblib_files) >= 2, "Model files available")

print("\n[3] Checking generated reports...")

required_files = [
    "experiment_log.json",
    "latency_profile.json",
    "baseline_latency.csv",
    "bottleneck_report.json",
    "optimization_summary.json",
    "optimized_latency.json",
    "before_after_comparison.json",
    "before_after_latency.csv",
    "performance_comparison.json",
    "cost_analysis.json",
    "validation_report.json",
    "explainability_report.json",
    "failure_simulation.json",
    "final_performance_report.json"
]

for file in required_files:
    check(
        (OUTPUT_DIR / file).exists(),
        file
    )

print("\n[4] Checking latency improvement...")

comparison = json.load(
    open(OUTPUT_DIR / "performance_comparison.json")
)

check(
    comparison["optimized_mean_ms"] <
    comparison["baseline_mean_ms"],
    "Latency improved"
)

check(
    comparison["latency_improvement_percent"] > 0,
    "Improvement percentage calculated"
)

print("\n[5] Checking quality...")

validation = json.load(
    open(OUTPUT_DIR / "validation_report.json")
)

check(
    validation["quality_status"] == "UNCHANGED",
    "Model quality maintained"
)

print("\n" + "=" * 70)

print(f"Passed : {passed}/{checks}")

if passed == checks:

    print("\nFINAL RESULT : PASS")

else:

    print("\nFINAL RESULT : FAIL")

print("=" * 70)