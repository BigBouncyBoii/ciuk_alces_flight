
#!/usr/bin/env python3
"""
MIST Site 03 — Student AI Experimental Dataset

Synthetic educational data, not real radio observations.
The historical classifier and its original data are unchanged.
"""

from pathlib import Path
import numpy as np

SEED = 20210317
rng = np.random.default_rng(SEED)

OUTPUT = Path(__file__).resolve().parent / "data"
OUTPUT.mkdir(parents=True, exist_ok=True)

FEATURES = [
    "signal_strength",
    "repetition_regularity",
    "burst_duration",
    "frequency_drift",
]

CLASSES = ["BACKGROUND", "RFI", "TRANSIENT"]

# Class centres and variation deliberately allow overlap.
PROFILES = {
    "BACKGROUND": ([2.5, 0.25, 5.0, 0.15],
                   [1.6, 0.18, 4.0, 0.15]),
    "RFI":        ([6.0, 0.75, 22.0, 0.30],
                   [2.0, 0.20, 10.0, 0.20]),
    "TRANSIENT":  ([5.5, 0.45, 15.0, 0.55],
                   [2.2, 0.23, 9.0, 0.25]),
}


def generate(count_per_class):
    X, y = [], []

    for label in CLASSES:
        means, spreads = PROFILES[label]

        samples = rng.normal(
            loc=means,
            scale=spreads,
            size=(count_per_class, 4),
        )

        # Keep synthetic measurements within valid ranges.
        samples[:, 0] = np.clip(samples[:, 0], 0, None)
        samples[:, 1] = np.clip(samples[:, 1], 0, 1)
        samples[:, 2] = np.clip(samples[:, 2], 0, None)
        samples[:, 3] = np.clip(samples[:, 3], 0, 1)

        X.append(samples)
        y.extend([label] * count_per_class)

    X = np.vstack(X)
    y = np.array(y)

    order = rng.permutation(len(y))
    return X[order], y[order]


def save_dataset(name, count_per_class):
    X, y = generate(count_per_class)

    path = OUTPUT / f"{name}.npz"

    np.savez_compressed(
        path,
        features=X,
        labels=y,
        feature_names=np.array(FEATURES),
        synthetic=True,
        seed=SEED,
    )

    print(f"{name}: {len(y)} observations -> {path}")


if __name__ == "__main__":
    save_dataset("train", 600)
    save_dataset("validation", 200)
    save_dataset("test", 200)

    print("MIST student datasets generated successfully.")
