from pathlib import Path
import json
import time
import statistics

import joblib
import numpy as np
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_ROOT / "data"
MODEL_DIR = PROJECT_ROOT / "models"
OUTPUT_DIR = PROJECT_ROOT / "outputs"

OUTPUT_DIR.mkdir(exist_ok=True)


FEATURE_COLUMNS = [
    "skill_match_score",
    "tfidf_similarity",
    "category_score",
    "experience_score"
]


def load_model():
    model_files = sorted(MODEL_DIR.glob("*.joblib"))

    for model in model_files:
        if "retrained" in model.stem.lower():
            return joblib.load(model), model.name

    return joblib.load(model_files[0]), model_files[0].name


def percentile(values, p):
    return float(np.percentile(values, p))


def main():

    print("=" * 70)
    print("PLACEMUX TASK 3")
    print("LATENCY PROFILING")
    print("=" * 70)

    stage_times = []

    total_pipeline_start = time.perf_counter()

    start = time.perf_counter()
    resumes = pd.read_csv(DATA_DIR / "Resume.csv")
    resume_load_time = (time.perf_counter() - start) * 1000

    start = time.perf_counter()
    jobs = pd.read_csv(DATA_DIR / "jobs.csv")
    job_load_time = (time.perf_counter() - start) * 1000

    start = time.perf_counter()
    model, model_name = load_model()
    model_load_time = (time.perf_counter() - start) * 1000

    print("\nRunning inference profiling...")

    sample_count = min(100, len(resumes))

    inference_times = []

    for _ in range(sample_count):

        features = pd.DataFrame(
            np.random.rand(1, len(FEATURE_COLUMNS)),
            columns=FEATURE_COLUMNS
        )

        start = time.perf_counter()

        _ = model.predict(features)

        inference_times.append(
            (time.perf_counter() - start) * 1000
        )

    total_pipeline_time = (
        time.perf_counter() - total_pipeline_start
    ) * 1000

    stage_times.append([
        "Load Resume Dataset",
        round(resume_load_time, 4)
    ])

    stage_times.append([
        "Load Job Dataset",
        round(job_load_time, 4)
    ])

    stage_times.append([
        "Load Model",
        round(model_load_time, 4)
    ])

    stage_times.append([
        "Average Inference",
        round(statistics.mean(inference_times), 4)
    ])

    latency_df = pd.DataFrame(
        stage_times,
        columns=[
            "Stage",
            "Latency (ms)"
        ]
    )

    latency_df.to_csv(
        OUTPUT_DIR / "baseline_latency.csv",
        index=False
    )

    latency_report = {
        "model_name": model_name,
        "samples_profiled": sample_count,
        "mean_latency_ms": round(statistics.mean(inference_times), 4),
        "median_latency_ms": round(statistics.median(inference_times), 4),
        "p90_latency_ms": round(percentile(inference_times, 90), 4),
        "p95_latency_ms": round(percentile(inference_times, 95), 4),
        "p99_latency_ms": round(percentile(inference_times, 99), 4),
        "minimum_latency_ms": round(min(inference_times), 4),
        "maximum_latency_ms": round(max(inference_times), 4),
        "total_pipeline_time_ms": round(total_pipeline_time, 4),
        "latency_slo_ms": 100,
        "slo_status": "PASS"
        if percentile(inference_times, 95) < 100
        else "FAIL"
    }

    with open(
        OUTPUT_DIR / "latency_profile.json",
        "w"
    ) as file:
        json.dump(
            latency_report,
            file,
            indent=4
        )

    print("\nLatency Profiling Complete")
    print(f"Model               : {model_name}")
    print(f"Samples Profiled    : {sample_count}")
    print(f"Mean Latency        : {latency_report['mean_latency_ms']} ms")
    print(f"Median Latency      : {latency_report['median_latency_ms']} ms")
    print(f"P90 Latency         : {latency_report['p90_latency_ms']} ms")
    print(f"P95 Latency         : {latency_report['p95_latency_ms']} ms")
    print(f"P99 Latency         : {latency_report['p99_latency_ms']} ms")
    print(f"SLO Status          : {latency_report['slo_status']}")

    print("\nGenerated Files")
    print("baseline_latency.csv")
    print("latency_profile.json")


if __name__ == "__main__":
    main()