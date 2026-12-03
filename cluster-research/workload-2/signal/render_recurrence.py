#!/usr/bin/env python3
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = Path("/users/miststudent/research/workload-2/signal")
investigation = __import__("sys").argv[1]
directory = root / "results" / "recurrence" / investigation
candidate_file = root / "results" / "student-investigations" / investigation / "candidate-events.csv"

with candidate_file.open(newline="") as stream:
    events = [
        (float(row["time_seconds"]), float(row["relative_strength"]))
        for row in csv.DictReader(stream)
    ]

hypotheses = []
for path in sorted(directory.glob("task-*.csv")):
    with path.open(newline="") as stream:
        hypotheses.extend(csv.DictReader(stream))

hypotheses.sort(key=lambda row: float(row["score"]), reverse=True)

selected = []
for hypothesis in hypotheses:
    period = float(hypothesis["period"])
    if all(abs(period - float(previous["period"])) > 10 for previous in selected):
        selected.append(hypothesis)
    if len(selected) == 3:
        break

fig, axes = plt.subplots(len(selected), 1, figsize=(13, 7), sharex=True)
if len(selected) == 1:
    axes = [axes]

for ax, hypothesis in zip(axes, selected):
    period = float(hypothesis["period"])
    phase = float(hypothesis["phase"])
    predictions = []
    t = phase
    while t < 600:
        predictions.append(t)
        t += period

    weak = [event for event in events if event[1] < 2.0]
    strong = [event for event in events if event[1] >= 2.0]

    ax.scatter(
        [event[0] for event in weak],
        [event[1] for event in weak],
        s=20, color="#edc99b", alpha=0.65,
        label="Weaker candidate", zorder=3
    )
    ax.scatter(
        [event[0] for event in strong],
        [event[1] for event in strong],
        s=65, color="#d98519", edgecolors="#7b4a0c",
        linewidths=0.7, label="Strong candidate", zorder=4
    )
    for prediction in predictions:
        ax.axvline(prediction, color="#159a91", linestyle="--", alpha=0.6)

    ax.set_ylabel("Relative strength")
    ax.set_title(
        f"Period {period:.2f}s | Phase {phase:.2f}s | "
        f"Score {float(hypothesis['score']):.3f}"
    )
    ax.grid(alpha=0.15)

axes[-1].set_xlabel("Observation time (seconds)")
fig.suptitle("MIST Site 03 — Recurrence Hypothesis Comparison")
fig.tight_layout()

output = directory / "recurrence-comparison.png"
fig.savefig(output, dpi=140)
plt.close(fig)

print(f"PASS: Created {output}")
for hypothesis in selected:
    print(
        f"Period {hypothesis['period']}s, "
        f"phase {hypothesis['phase']}s, "
        f"score {hypothesis['score']}"
    )
