#!/usr/bin/env python3
"""Analyse validation confidence for a completed AI experiment."""

import argparse
import json
import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

base = Path(__file__).resolve().parent
results = Path(os.environ.get("MIST_AI_RESULTS", base / "results"))

parser = argparse.ArgumentParser()
parser.add_argument("experiment")
args = parser.parse_args()

if not args.experiment.replace("-", "").replace("_", "").isalnum():
    parser.error("Invalid experiment name")

experiment = results / args.experiment
validation = base / "data" / "validation.npz"

with np.load(experiment / "validation_predictions.npz",
             allow_pickle=False) as data:
    predictions = data["predictions"]
    probabilities = data["probabilities"]

with np.load(validation, allow_pickle=False) as data:
    actual = data["labels"]

if (len(actual) != len(predictions)
        or probabilities.shape != (len(actual), 3)):
    raise ValueError("Prediction and validation dimensions differ")

confidence = probabilities.max(axis=1)
correct = predictions == actual

if not np.all(np.isfinite(probabilities)):
    raise ValueError("Non-finite probabilities")

output = results / "confidence" / args.experiment
output.mkdir(parents=True, exist_ok=True)

# Confidence distribution: correct versus incorrect predictions.
plt.figure(figsize=(9, 5))
bins = np.linspace(0, 1, 11)
plt.hist(
    [confidence[correct], confidence[~correct]],
    bins=bins,
    stacked=True,
    label=["Correct", "Incorrect"],
    edgecolor="black",
    linewidth=0.5
)
plt.xlabel("Predicted-class confidence")
plt.ylabel("Number of observations")
plt.title("Confidence distribution")
plt.legend()
plt.tight_layout()
plt.savefig(output / "confidence_distribution.png", dpi=140)
plt.close()

# Reliability: observed accuracy versus mean confidence by bin.
bin_results = []
for low, high in zip(bins[:-1], bins[1:]):
    mask = ((confidence >= low) &
            (confidence <= high if high == 1 else confidence < high))
    if not mask.any():
        continue
    bin_results.append({
        "lower": float(low),
        "upper": float(high),
        "count": int(mask.sum()),
        "mean_confidence": float(confidence[mask].mean()),
        "observed_accuracy": float(correct[mask].mean())
    })

fig, ax = plt.subplots(figsize=(9, 7))

ax.plot(
    [0, 1], [0, 1],
    "--", color="gray", linewidth=1.5,
    label="Perfect calibration"
)

ax.scatter(
    [b["mean_confidence"] for b in bin_results],
    [b["observed_accuracy"] for b in bin_results],
    s=[max(20, b["count"] * 2) for b in bin_results],
    alpha=0.8,
    label="Validation observations"
)

ax.set_xlabel("Mean predicted confidence")
ax.set_ylabel("Observed accuracy")
fig.suptitle("Confidence reliability", fontsize=15, y=0.97)

ax.set_xlim(0, 1.05)
ax.set_ylim(0, 1.05)
ax.grid(alpha=0.25)

ax.legend(
    loc="lower center",
    bbox_to_anchor=(0.5, 1.12),
    ncol=2,
    frameon=False
)

fig.text(
    0.5, 0.025,
    "On the line: well calibrated  |  Below: overconfident  |  Above: underconfident\n"
    "Larger circles represent more validation observations.",
    ha="center",
    fontsize=10
)

fig.subplots_adjust(
    left=0.12,
    right=0.96,
    bottom=0.17,
    top=0.75
)

fig.savefig(output / "confidence_reliability.png", dpi=140)
plt.close(fig)

summary = {
    "experiment": args.experiment,
    "observations": int(len(actual)),
    "accuracy": float(correct.mean()),
    "mean_confidence_correct": float(confidence[correct].mean()),
    "mean_confidence_incorrect": float(confidence[~correct].mean()),
    "bins": bin_results,
    "synthetic_validation": True
}

(output / "confidence_summary.json").write_text(
    json.dumps(summary, indent=2) + "\n"
)

print(f"Confidence analysis completed: {args.experiment}")
print(f"Output: {output}")
