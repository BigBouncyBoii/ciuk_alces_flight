#!/usr/bin/env python3
"""Produce a spectrogram from a MIST calibration observation."""

from pathlib import Path
import argparse

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

parser = argparse.ArgumentParser()
parser.add_argument("observation", type=Path)
parser.add_argument("output", type=Path)
args = parser.parse_args()

with np.load(args.observation) as data:
    frequency = data["frequency_mhz"]
    time = data["time_seconds"]
    power = data["power"]

fig, ax = plt.subplots(figsize=(11, 5.5))

image = ax.imshow(
    power,
    origin="lower",
    aspect="auto",
    extent=[time[0], time[-1], frequency[0], frequency[-1]],
    cmap="viridis",
    interpolation="nearest",
    vmin=-0.5,
    vmax=2.5,
)

ax.set_title("MIST Instrument Calibration | CAL-2026-001")
ax.set_xlabel("Observation time (seconds)")
ax.set_ylabel("Frequency (MHz)")
fig.colorbar(image, ax=ax, label="Relative signal power")
fig.tight_layout()

args.output.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(args.output, dpi=150)
plt.close(fig)

print(f"Spectrogram created: {args.output}")
print(f"Frequency channels: {len(frequency)}")
print(f"Observation duration: {len(time)} seconds")
