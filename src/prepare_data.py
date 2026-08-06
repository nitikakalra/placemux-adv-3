from pathlib import Path
from datetime import datetime
import json
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_ROOT / "data"
MODEL_DIR = PROJECT_ROOT / "models"
OUTPUT_DIR = PROJECT_ROOT / "outputs"

OUTPUT_DIR.mkdir(exist_ok=True)


def load_dataset(path, name):
    if not path.exists():
        raise FileNotFoundError(f"{name} not found: {path}")

    df = pd.read_csv(path)

    print(f"{name} loaded successfully.")
    print(f"Rows : {len(df)}")
    print(f"Columns : {len(df.columns)}")

    return df


def find_models():

    model_files = sorted(MODEL_DIR.glob("*.joblib"))

    if not model_files:
        raise FileNotFoundError("No model found inside models directory.")

    print("\nAvailable Models")

    for model in model_files:
        print(f"  • {model.name}")

    selected_model = None

    for model in model_files:
        if "retrained" in model.stem.lower():
            selected_model = model
            break

    if selected_model is None:
        selected_model = model_files[0]

    print(f"\nSelected Model : {selected_model.name}")

    return selected_model, model_files


def main():

    print("=" * 70)
    print("PLACEMUX TASK 3")
    print("PREPARING PERFORMANCE PROFILING DATA")
    print("=" * 70)

    resumes = load_dataset(DATA_DIR / "Resume.csv", "Resume Dataset")
    jobs = load_dataset(DATA_DIR / "jobs.csv", "Job Dataset")

    selected_model, model_files = find_models()

    summary = {
        "task": "Performance Profiling & Bottleneck Elimination",
        "timestamp": datetime.now().isoformat(),
        "status": "READY",
        "resume_rows": len(resumes),
        "resume_columns": len(resumes.columns),
        "job_rows": len(jobs),
        "job_columns": len(jobs.columns),
        "available_models": [m.name for m in model_files],
        "selected_model": selected_model.name
    }

    output_file = OUTPUT_DIR / "experiment_log.json"

    with open(output_file, "w") as f:
        json.dump(summary, f, indent=4)

    print("\nExperiment log saved:")
    print(output_file)

    print("\nEnvironment Ready.")
    print("Ready for latency profiling.")


if __name__ == "__main__":
    main()