#!/usr/bin/env python3
import csv
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path("/users/miststudent/research/workload-2/signal")

if len(sys.argv) not in (2, 4):
    sys.exit("Usage: plot_event_timeline.py EXPERIMENT [MIN_MHZ MAX_MHZ]")

frequency_limits = (1400.0, 1425.6)
if len(sys.argv) == 4:
    low, high = map(float, sys.argv[2:4])
    if not 1400.0 <= low < high <= 1425.6:
        sys.exit("Frequency window must be within 1400–1425.6 MHz")
    frequency_limits = (low, high)

directory = ROOT / "results" / "experiments" / sys.argv[1]

with (directory / "event-catalogue.csv").open() as f:
    events = list(csv.DictReader(f))

fig, ax = plt.subplots(figsize=(15, 7))

times = np.array([
    (float(e["start_seconds"]) + float(e["end_seconds"])) / 2
    for e in events
])

frequencies = np.array([
    float(e["centre_frequency_mhz"])
    for e in events
])

scores = np.array([
    float(e["peak_mean_signal"])
    for e in events
])

durations = np.array([
    float(e["end_seconds"]) - float(e["start_seconds"])
    for e in events
])

scatter = ax.scatter(
    times,
    frequencies,
    c=scores,
    s=40 + durations * 5,
    cmap="inferno",
    edgecolors="white",
    linewidths=0.5,
    alpha=0.85
)

for t, f, duration in zip(times, frequencies, durations):
    ax.plot(
        [t - duration / 2, t + duration / 2],
        [f, f],
        color="gray",
        alpha=0.35,
        linewidth=1
    )

ax.set(
    title="MIST Site 03 — Distributed Signal Analysis",
    xlabel="Observation time (seconds)",
    ylabel="Candidate centre frequency (MHz)",
    xlim=(0, 600),
    ylim=frequency_limits
)

ax.grid(alpha=0.15)

fig.colorbar(
    scatter,
    ax=ax,
    label="Peak trajectory mean signal (not significance)"
)

fig.tight_layout()

output = directory / (
    "event-timeline.png" if len(sys.argv) == 2
    else f"event-timeline-{frequency_limits[0]:g}-{frequency_limits[1]:g}MHz.png"
)
fig.savefig(output, dpi=160)
plt.close(fig)

print(f"PASS: Event timeline generated: {output}")
