
#!/usr/bin/env python3
"""
MIST Site 03 — Model Comparison

Compare completed AI training experiments.
Uses saved results; does not retrain models.
"""

import argparse
import json
import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np

BASE = Path(__file__).resolve().parent
RESULTS = Path(
    os.environ.get("MIST_AI_RESULTS", str(BASE / "results"))
)
CLASSES = ["BACKGROUND", "RFI", "TRANSIENT"]

parser = argparse.ArgumentParser(
    description="Compare MIST AI training experiments"
)
parser.add_argument(
    "experiments",
    nargs="+",
    help="Names of completed experiments"
)
args = parser.parse_args()

records = []

for name in args.experiments:
    if not name or not all(
        c.isalnum() or c in "-_" for c in name
    ):
        parser.error(f"Invalid experiment name: {name}")

    path = RESULTS / name / "summary.json"

    if not path.is_file():
        parser.error(f"Missing results for experiment: {name}")

    with path.open() as f:
        record = json.load(f)

    if record.get("class_order") != CLASSES:
        parser.error(f"Unexpected class order in {name}")

    records.append(record)

output = RESULTS / "comparisons" / (
    "_vs_".join(args.experiments)
)

if len(str(output)) > 240:
    parser.error("Too many or excessively long experiment names")

output.mkdir(parents=True, exist_ok=True)

names = args.experiments
accuracies = [r["accuracy"] * 100 for r in records]
balanced = [
    r["balanced_accuracy"] * 100 for r in records
]
times = [r["training_seconds"] for r in records]

# 1. Model accuracy comparison

x = np.arange(len(names))
width = 0.36

fig, ax = plt.subplots(figsize=(9, 5))

ax.bar(
    x - width / 2,
    accuracies,
    width,
    label="Accuracy"
)
ax.bar(
    x + width / 2,
    balanced,
    width,
    label="Balanced accuracy"
)

ax.set_xticks(x)
ax.set_xticklabels(names, rotation=20, ha="right")
ax.set_ylabel("Validation accuracy (%)")
ax.set_ylim(0, 100)
ax.set_title("MIST — Model Performance Comparison")
ax.legend()
ax.grid(axis="y", alpha=0.2)

fig.tight_layout()
fig.savefig(output / "accuracy_comparison.png", dpi=150)
plt.close(fig)

# 2. Training time comparison

fig, ax = plt.subplots(figsize=(9, 5))

ax.bar(names, times)
ax.set_ylabel("Model training time (seconds)")
ax.set_title("MIST — Training Cost Comparison")
ax.tick_params(axis="x", rotation=20)
ax.grid(axis="y", alpha=0.2)

fig.tight_layout()
fig.savefig(output / "training_time.png", dpi=150)
plt.close(fig)

# 3. Confusion matrices

for name, record in zip(names, records):
    matrix = np.asarray(
        record["confusion_matrix"], dtype=int
    )

    if matrix.shape != (3, 3):
        parser.error(f"Invalid confusion matrix for {name}")

    fig, ax = plt.subplots(figsize=(7, 6))

    image = ax.imshow(matrix, cmap="Blues")
    fig.colorbar(image, ax=ax, label="Observations")

    ax.set_xticks(range(3))
    ax.set_yticks(range(3))
    ax.set_xticklabels(CLASSES, rotation=30, ha="right")
    ax.set_yticklabels(CLASSES)

    ax.set_xlabel("Predicted classification")
    ax.set_ylabel("Actual classification")
    ax.set_title(f"MIST — Confusion Matrix: {name}")

    for row in range(3):
        for col in range(3):
            ax.text(
                col, row, str(matrix[row, col]),
                ha="center", va="center",
                color=(
                    "white"
                    if matrix[row, col] > matrix.max() / 2
                    else "black"
                )
            )

    fig.tight_layout()
    fig.savefig(
        output / f"confusion_{name}.png",
        dpi=150
    )
    plt.close(fig)

# 4. Class-specific recall comparison

fig, ax = plt.subplots(figsize=(9, 5))

for record, name in zip(records, names):
    recalls = [
        record["classification_report"][label]["recall"] * 100
        for label in CLASSES
    ]
    ax.plot(
        CLASSES, recalls,
        marker="o", label=name
    )

ax.set_ylim(0, 100)
ax.set_ylabel("Recall (%)")
ax.set_title("MIST — Class-Specific Recall")
ax.legend()
ax.grid(alpha=0.2)

fig.tight_layout()
fig.savefig(output / "class_recall.png", dpi=150)
plt.close(fig)

# 5. Summary for later analysis

summary = {
    "experiments": names,
    "accuracy": accuracies,
    "balanced_accuracy": balanced,
    "training_seconds": times,
    "class_order": CLASSES
}

(output / "comparison.json").write_text(
    json.dumps(summary, indent=2) + "\n"
)

print("MIST MODEL COMPARISON COMPLETE")
print("=" * 40)

for name, record in zip(names, records):
    print(
        f"{name}: "
        f"accuracy={record['accuracy']:.2%}, "
        f"training={record['training_seconds']:.3f}s"
    )

print()
print(f"Visualisations saved to: {output}")

