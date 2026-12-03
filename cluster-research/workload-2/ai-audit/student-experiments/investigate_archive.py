#!/usr/bin/env python3
"""Investigate archived classifier evaluation records."""

import argparse
import csv
from pathlib import Path

CLASSES = ("BACKGROUND", "RFI", "TRANSIENT")

ARCHIVE = (
    Path(__file__).resolve().parent.parent
    / "historical-archive/evaluation-records.csv"
)

parser = argparse.ArgumentParser(
    description="Investigate archived classifier performance"
)

parser.add_argument(
    "--analysis",
    choices=("performance", "errors", "confidence"),
    required=True,
    help="Scientific analysis to perform",
)

parser.add_argument(
    "--confidence-range",
    nargs=2,
    type=float,
    metavar=("LOW", "HIGH"),
    help="Optional confidence interval for the confidence analysis",
)

args = parser.parse_args()

if args.confidence_range:
    low, high = args.confidence_range
    if not (0 <= low < high <= 1):
        parser.error("Confidence range must satisfy 0 <= LOW < HIGH <= 1")
    if args.analysis != "confidence":
        parser.error("--confidence-range requires --analysis confidence")

with ARCHIVE.open(newline="") as handle:
    records = list(csv.DictReader(handle))

if not records:
    raise SystemExit("ERROR: Archive contains no records")

for record in records:
    if (
        record["reference_class"] not in CLASSES
        or record["predicted_class"] not in CLASSES
    ):
        raise SystemExit("ERROR: Unrecognised classification label")

    probabilities = [
        float(record[f"probability_{name.lower()}"])
        for name in CLASSES
    ]
    record["_confidence"] = max(probabilities)

def accuracy(rows):
    if not rows:
        return None
    return sum(
        row["reference_class"] == row["predicted_class"]
        for row in rows
    ) / len(rows)

print("MIST ARCHIVE INVESTIGATION")
print("=" * 40)
print(f"Archive observations: {len(records)}")

if args.analysis == "performance":
    print(f"Overall accuracy: {accuracy(records):.2%}")
    print("\nRecall by reference class:")

    for name in CLASSES:
        subset = [
            row for row in records
            if row["reference_class"] == name
        ]
        print(f"  {name}: {accuracy(subset):.2%} (n={len(subset)})")


    # Visual evidence generated for this investigation only.
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    labels = ["OVERALL", *CLASSES]
    values = [accuracy(records)] + [
        accuracy([
            row for row in records
            if row["reference_class"] == name
        ])
        for name in CLASSES
    ]

    output_dir = (
        Path(__file__).resolve().parents[3]
        / "results/ai-training/historical-investigation/performance"
    )
    output_dir.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.bar(labels, [value * 100 for value in values])

    ax.set_ylim(0, 100)
    ax.set_ylabel("Accuracy / recall (%)")
    ax.set_title("2021 Archive — Classification Performance")

    for bar, value in zip(bars, values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            value * 100 + 1,
            f"{value:.1%}",
            ha="center"
        )

    fig.tight_layout()
    output = output_dir / "class-performance.png"
    fig.savefig(output, dpi=150)
    plt.close(fig)

    print(f"Visual evidence: {output}")

elif args.analysis == "errors":
    print("\nConfusion matrix (actual rows, predicted columns)")
    print(" " * 14 + " ".join(f"{c[:5]:>7}" for c in CLASSES))

    for actual in CLASSES:
        counts = [
            sum(
                row["reference_class"] == actual
                and row["predicted_class"] == predicted
                for row in records
            )
            for predicted in CLASSES
        ]
        print(f"{actual:>12}: " + " ".join(f"{n:>7}" for n in counts))


    # Generate visual evidence for the selected errors investigation.
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    matrix = [
        [
            sum(
                row["reference_class"] == actual
                and row["predicted_class"] == predicted
                for row in records
            )
            for predicted in CLASSES
        ]
        for actual in CLASSES
    ]

    output_dir = (
        Path(__file__).resolve().parents[3]
        / "results/ai-training/historical-investigation/errors"
    )
    output_dir.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(7, 6))
    image = ax.imshow(matrix, cmap="Blues", vmin=0)

    ax.set_xticks(range(len(CLASSES)), CLASSES)
    ax.set_yticks(range(len(CLASSES)), CLASSES)
    ax.set_xlabel("Predicted classification")
    ax.set_ylabel("Reference classification")
    ax.set_title("2021 Archive — Classification Errors")

    for i, row in enumerate(matrix):
        for j, count in enumerate(row):
            ax.text(
                j, i, str(count),
                ha="center", va="center",
                color="white" if count > 100 else "black"
            )

    fig.colorbar(image, ax=ax, label="Observations")
    fig.tight_layout()

    output = output_dir / "confusion-matrix.png"
    fig.savefig(output, dpi=150)
    plt.close(fig)

    print(f"Visual evidence: {output}")

elif args.analysis == "confidence":
    if args.confidence_range:
        intervals = [tuple(args.confidence_range)]
    else:
        intervals = [
            (0.0, 0.5),
            (0.5, 0.7),
            (0.7, 0.9),
            (0.9, 1.0),
        ]

    print("\nConfidence interval | Count | Accuracy")

    for low, high in intervals:
        subset = [
            row for row in records
            if low <= row["_confidence"] < high
            or (high == 1.0 and row["_confidence"] == 1.0)
        ]

        result = accuracy(subset)
        value = f"{result:.2%}" if result is not None else "N/A"

        print(f"{low:.2f}–{high:.2f} | {len(subset):>5} | {value}")


if args.analysis == "confidence":
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    labels = []
    counts = []
    accuracies = []

    for low, high in intervals:
        subset = [
            row for row in records
            if low <= row["_confidence"] < high
            or (high == 1.0 and row["_confidence"] == 1.0)
        ]
        labels.append(f"{low:.2f}-{high:.2f}")
        counts.append(len(subset))
        result = accuracy(subset)
        accuracies.append(result * 100 if result is not None else 0)

    output_dir = (
        Path(__file__).resolve().parents[3]
        / "results/ai-training/historical-investigation/confidence"
    )
    output_dir.mkdir(parents=True, exist_ok=True)

    if args.confidence_range:
        labels.insert(0, "Complete archive")
        counts.insert(0, len(records))
        accuracies.insert(0, accuracy(records) * 100)

    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.bar(labels, accuracies)

    ax.set_ylim(0, 110)
    ax.set_ylabel("Observed accuracy (%)")
    ax.set_xlabel("Prediction confidence interval")
    ax.set_title("2021 Archive — Confidence and Accuracy")

    for bar, count, value in zip(bars, counts, accuracies):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            value + 2,
            f"{value:.1f}%\\nn={count}",
            ha="center",
            fontsize=9
        )

    fig.tight_layout()

    if args.confidence_range:
        low, high = args.confidence_range
        filename = f"confidence-{low:.3f}-{high:.3f}.png"
    else:
        filename = "confidence-overview.png"

    output = output_dir / filename
    fig.savefig(output, dpi=150)
    plt.close(fig)

    print(f"Visual evidence: {output}")

print("\nInvestigation complete.")
