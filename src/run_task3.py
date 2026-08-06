import subprocess
import sys

scripts = [
    "prepare_data.py",
    "profile_inference.py",
    "detect_bottlenecks.py",
    "optimize_serving.py",
    "compare_before_after.py",
    "estimate_cost.py",
    "validate_quality.py",
    "explain_predictions.py",
    "simulate_failure.py",
    "generate_final_report.py"
]

print("=" * 70)
print("PLACEMUX TASK 3")
print("COMPLETE PIPELINE")
print("=" * 70)

for script in scripts:

    print(f"\nRunning {script}")

    result = subprocess.run(
        [sys.executable, f"src/{script}"]
    )

    if result.returncode != 0:
        print(f"\nFAILED : {script}")
        sys.exit(1)

print("\n" + "=" * 70)
print("TASK 3 PIPELINE COMPLETED SUCCESSFULLY")
print("=" * 70)