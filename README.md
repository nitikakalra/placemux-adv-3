# PLACEMUX PHASE 3 – ADVANCED TASK 3

# Performance Profiling & Bottleneck Elimination

## Overview

This project implements **Performance Profiling & Bottleneck Elimination** for the PlaceMux AI Matching Service. The objective is to profile the AI/ML inference pipeline, identify performance bottlenecks, optimize the model serving process, reduce inference latency and serving cost, and verify that optimization does not negatively impact model quality.

The implementation follows the PlaceMux Phase 3 Advanced Sprint A study guide by profiling real inference latency, detecting bottlenecks, optimizing model serving, comparing before-and-after performance, validating model quality, generating explainability reports, simulating failure scenarios, and producing a final verification report.

---

# Objectives

* Profile end-to-end inference latency.
* Identify latency bottlenecks.
* Optimize model serving.
* Reduce inference latency.
* Maintain model quality.
* Meet latency Service Level Objectives (SLOs).
* Compare before and after performance.
* Estimate serving cost reduction.
* Generate explainability reports.
* Simulate graceful failure handling.
* Produce reproducible verification reports.

---

# Project Structure

```text
placemux adv 3/
│
├── data/
│   ├── Resume.csv
│   └── jobs.csv
│
├── models/
│   ├── baseline_model.joblib
│   └── retrained_model.joblib
│
├── outputs/
│   ├── experiment_log.json
│   ├── baseline_latency.csv
│   ├── latency_profile.json
│   ├── bottleneck_report.json
│   ├── optimization_summary.json
│   ├── optimized_latency.json
│   ├── before_after_comparison.json
│   ├── before_after_latency.csv
│   ├── performance_comparison.json
│   ├── cost_analysis.json
│   ├── validation_report.json
│   ├── explainability_report.json
│   ├── failure_simulation.json
│   └── final_performance_report.json
│
├── src/
│   ├── prepare_data.py
│   ├── profile_inference.py
│   ├── detect_bottlenecks.py
│   ├── optimize_serving.py
│   ├── compare_before_after.py
│   ├── estimate_cost.py
│   ├── validate_quality.py
│   ├── explain_predictions.py
│   ├── simulate_failure.py
│   ├── generate_final_report.py
│   └── run_task3.py
│
├── verify_task3.py
├── README.md
└── .gitignore
```

---

# Technologies Used

* Python 3
* Pandas
* NumPy
* Scikit-learn
* Joblib
* JSON
* CSV

---

# Workflow

### Step 1

Prepare datasets and models.

### Step 2

Profile inference latency.

### Step 3

Detect performance bottlenecks.

### Step 4

Optimize model serving.

### Step 5

Compare baseline and optimized latency.

### Step 6

Estimate serving cost reduction.

### Step 7

Validate model quality.

### Step 8

Generate explainability report.

### Step 9

Simulate failure handling.

### Step 10

Generate final performance report.

### Step 11

Verify the complete implementation.

---

# Performance Improvements

| Metric              |     Before |      After |
| ------------------- | ---------: | ---------: |
| Mean Latency        |  7.7465 ms |  0.3065 ms |
| Latency Improvement |          - |     96.04% |
| Quality             | Maintained | Maintained |
| Latency SLO         |       PASS |       PASS |

---

# Generated Reports

* experiment_log.json
* latency_profile.json
* baseline_latency.csv
* bottleneck_report.json
* optimization_summary.json
* optimized_latency.json
* before_after_comparison.json
* before_after_latency.csv
* performance_comparison.json
* cost_analysis.json
* validation_report.json
* explainability_report.json
* failure_simulation.json
* final_performance_report.json

---

# How to Run

## Prepare Data

```bash
python src/prepare_data.py
```

## Profile Latency

```bash
python src/profile_inference.py
```

## Detect Bottlenecks

```bash
python src/detect_bottlenecks.py
```

## Optimize Serving

```bash
python src/optimize_serving.py
```

## Compare Performance

```bash
python src/compare_before_after.py
```

## Estimate Cost

```bash
python src/estimate_cost.py
```

## Validate Quality

```bash
python src/validate_quality.py
```

## Generate Explainability Report

```bash
python src/explain_predictions.py
```

## Simulate Failure

```bash
python src/simulate_failure.py
```

## Generate Final Report

```bash
python src/generate_final_report.py
```

## Execute Complete Pipeline

```bash
python src/run_task3.py
```

## Verify Project

```bash
python verify_task3.py
```

---

# Verification Summary

The implementation verifies:

* Dataset availability
* Model availability
* Latency profiling
* Bottleneck detection
* Serving optimization
* Before vs After comparison
* Cost reduction analysis
* Quality validation
* Explainability generation
* Failure simulation
* Final performance report generation

---

# Final Results

* Baseline latency successfully profiled.
* Primary bottlenecks identified.
* Model serving optimized.
* Mean inference latency reduced by approximately **96%**.
* Model quality maintained.
* Latency SLO satisfied.
* Explainability report generated.
* Failure handling validated.
* Final verification completed successfully with **20/20 checks passed**.

---

# Author

**Nitika Kalra**

B.Tech Computer Science Engineering

PlaceMux Phase 3 – Advanced Task 3

Performance Profiling & Bottleneck Elimination
