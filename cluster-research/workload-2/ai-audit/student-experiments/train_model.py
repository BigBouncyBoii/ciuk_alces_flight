
#!/usr/bin/env python3
"""
MIST Site 03 — Student Model Training

Train and evaluate a Random Forest classifier using
synthetic observations.

The historical classifier is never modified.
"""

import argparse
import json
import time
from pathlib import Path

import joblib
import numpy as np

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    classification_report,
    confusion_matrix,
)

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
RESULTS = Path(
    __import__("os").environ.get(
        "MIST_AI_RESULTS", str(BASE / "results")
    )
)

CLASSES = ["BACKGROUND", "RFI", "TRANSIENT"]


def positive_integer(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError(
            "Value must be a positive integer"
        )
    return number


parser = argparse.ArgumentParser(
    description="Train a MIST experimental classifier"
)

parser.add_argument("--name", required=True)
parser.add_argument(
    "--trees", type=positive_integer, default=100
)
parser.add_argument(
    "--depth", type=positive_integer, default=5
)
parser.add_argument(
    "--min-leaf", type=positive_integer, default=1
)
parser.add_argument(
    "--max-features",
    choices=["sqrt", "log2", "all"],
    default="sqrt",
)
parser.add_argument(
    "--class-weight",
    choices=["none", "balanced"],
    default="none",
)

args = parser.parse_args()

# Keep experiment names safe for directory creation.
if (
    not args.name
    or not all(
        c.isalnum() or c in "-_" for c in args.name
    )
):
    parser.error(
        "--name must contain only letters, "
        "numbers, hyphens or underscores"
    )

output = RESULTS / args.name

if output.exists():
    parser.error(
        f"Experiment '{args.name}' already exists"
    )

output.mkdir(parents=True)

with np.load(DATA / "train.npz") as data:
    X_train = data["features"]
    y_train = data["labels"]

with np.load(DATA / "validation.npz") as data:
    X_val = data["features"]
    y_val = data["labels"]

parameters = {
    "n_estimators": args.trees,
    "max_depth": args.depth,
    "min_samples_leaf": args.min_leaf,
    "max_features": (
        None if args.max_features == "all"
        else args.max_features
    ),
    "class_weight": (
        None if args.class_weight == "none"
        else args.class_weight
    ),
    "random_state": 2021,
    "n_jobs": 1,
}

model = RandomForestClassifier(**parameters)

start = time.perf_counter()
model.fit(X_train, y_train)
training_seconds = time.perf_counter() - start

predictions = model.predict(X_val)
probabilities = model.predict_proba(X_val)

accuracy = accuracy_score(y_val, predictions)
balanced_accuracy = balanced_accuracy_score(
    y_val, predictions
)

report = classification_report(
    y_val,
    predictions,
    labels=CLASSES,
    output_dict=True,
    zero_division=0,
)

matrix = confusion_matrix(
    y_val, predictions, labels=CLASSES
)

summary = {
    "experiment": args.name,
    "parameters": parameters,
    "training_samples": len(y_train),
    "validation_samples": len(y_val),
    "accuracy": float(accuracy),
    "balanced_accuracy": float(balanced_accuracy),
    "training_seconds": training_seconds,
    "class_order": CLASSES,
    "classification_report": report,
    "confusion_matrix": matrix.tolist(),
    "feature_importances": (
        model.feature_importances_.tolist()
    ),
}

(output / "summary.json").write_text(
    json.dumps(summary, indent=2) + "\n"
)

np.savez_compressed(
    output / "validation_predictions.npz",
    predictions=predictions,
    probabilities=probabilities,
)

joblib.dump(model, output / "model.joblib")

print("MIST MODEL TRAINING COMPLETE")
print("=" * 40)
print(f"Experiment: {args.name}")
print(f"Trees: {args.trees}")
print(f"Maximum depth: {args.depth}")
print(f"Minimum leaf samples: {args.min_leaf}")
print(f"Validation accuracy: {accuracy:.2%}")
print(f"Balanced accuracy: {balanced_accuracy:.2%}")
print(f"Training time: {training_seconds:.3f}s")
print(f"Results: {output}")
