#!/usr/bin/env python3
"""MIST Site 03 — Independent Historical Model Audit.

Complete the three TODO functions, then investigate the recovered
2021 evaluation records.

Do not assume that a reported accuracy figure is correct.
"""

import csv
from pathlib import Path

CLASSES = ("BACKGROUND", "RFI", "TRANSIENT")

ARCHIVE = (
    Path(__file__).resolve().parent.parent
    / "historical-archive/evaluation-records.csv"
)


def calculate_accuracy(records):
    """Return the fraction of correctly classified observations."""

    # TODO 1:
    # Count records where reference_class equals predicted_class.
    # Divide by the number of records.
    # Return None if there are no records.

    if not records:
        return None
    correct = sum(1 for r in records
                  if r["reference_class"].strip() == r["predicted_class"].strip())
    return correct / len(records)


def calculate_recall(records, class_name):
    """Return recall for one reference class."""

    # TODO 2:
    # Select records whose reference_class matches class_name.
    # Calculate the fraction correctly classified.
    # Return None if the class has no observations.

    in_class = [r for r in records
                if r["reference_class"].strip() == class_name]
    return calculate_accuracy(in_class)



def calculate_confusion_matrix(records):
    """Return a 3x3 matrix: reference rows, predicted columns."""

    # TODO 3:
    # Build a matrix in CLASSES order.
    # Rows represent reference classes.
    # Columns represent predicted classes.
    # Count observations for every reference/predicted pair.

    index = {name: i for i, name in enumerate(CLASSES)}
    matrix = [[0] * len(CLASSES) for _ in CLASSES]
    for r in records:
        matrix[index[r["reference_class"].strip()]][index[r["predicted_class"].strip()]] += 1
    return matrix


def publish_confusion_matrix(matrix):
    """Print and plot the student's independently calculated matrix."""

    print("\nConfusion matrix (reference rows, predicted columns)")
    print(" " * 14 + " ".join(f"{c[:5]:>7}" for c in CLASSES))

    for name, row in zip(CLASSES, matrix):
        print(f"{name:>12}: " + " ".join(f"{n:>7}" for n in row))

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(7, 6))
    image = ax.imshow(matrix, cmap="Blues", vmin=0)

    ax.set_xticks(range(len(CLASSES)), CLASSES)
    ax.set_yticks(range(len(CLASSES)), CLASSES)
    ax.set_xlabel("Predicted classification")
    ax.set_ylabel("Reference classification")
    ax.set_title("Independent Audit — Confusion Matrix")

    for i, row in enumerate(matrix):
        for j, count in enumerate(row):
            ax.text(
                j, i, str(count),
                ha="center", va="center",
                color="white" if count > 100 else "black"
            )

    fig.colorbar(image, ax=ax, label="Observations")
    fig.tight_layout()

    output = (
        Path(__file__).resolve().parents[3]
        / "results/ai-training/independent-audit/confusion-matrix.png"
    )
    output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, dpi=150)
    plt.close(fig)

    print(f"Visual evidence: {output}")

    print("Audit chart ready for viewer publication.")



def investigate_selection(records):
    """Explore how confidence-based selection changes reported accuracy."""

    print("\nEVALUATION SELECTION INVESTIGATION")
    print("=" * 42)
    print("Threshold   Retained   Excluded   Accuracy")

    for threshold in (0.50, 0.60, 0.70, 0.75, 0.80, 0.85, 0.90):
        selected = [
            record for record in records
            if max(
                float(record["probability_background"]),
                float(record["probability_rfi"]),
                float(record["probability_transient"])
            ) >= threshold
        ]

        accuracy = calculate_accuracy(selected)

        if accuracy is None:
            accuracy_text = "N/A"
        else:
            accuracy_text = f"{accuracy:.2%}"

        print(
            f"{threshold:>9.2f}   "
            f"{len(selected):>8}   "
            f"{len(records) - len(selected):>8}   "
            f"{accuracy_text:>8}"
        )

    print("\nCompare these results with the recovered 2021 report.")
    print("What does the selection change about the evidence?")

def main():
    with ARCHIVE.open(newline="") as handle:
        records = list(csv.DictReader(handle))

    print("MIST SITE 03 — INDEPENDENT MODEL AUDIT")
    print("=" * 42)
    print(f"Recovered observations: {len(records)}")

    overall = calculate_accuracy(records)
    print(f"Overall accuracy: {overall:.2%}")

    print("\nRecall by reference class:")
    for name in CLASSES:
        recall = calculate_recall(records, name)
        print(f"  {name}: {recall:.2%}")

    matrix = calculate_confusion_matrix(records)
    publish_confusion_matrix(matrix)
    investigate_selection(records)




if __name__ == "__main__":
    main()
