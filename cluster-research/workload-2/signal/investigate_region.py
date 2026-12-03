#!/usr/bin/env python3
import argparse
from pathlib import Path

ROOT = Path("/users/miststudent/research/workload-2/signal")
F_START = 1400.0
F_STEP = 0.00625
CHANNELS = 4096

parser = argparse.ArgumentParser(
    description="Investigate a selected frequency region in the recovered observation."
)

parser.add_argument("experiment", help="Processing experiment name")
parser.add_argument("low_mhz", type=float, help="Lower frequency in MHz")
parser.add_argument("high_mhz", type=float, help="Upper frequency in MHz")

args = parser.parse_args()

if not args.experiment.replace("-", "").replace("_", "").isalnum():
    parser.error("Experiment name must contain only letters, numbers, - or _")

f_end = F_START + CHANNELS * F_STEP

if not (F_START <= args.low_mhz < args.high_mhz <= f_end):
    parser.error(f"Frequency range must be within {F_START}–{f_end} MHz")

if args.high_mhz - args.low_mhz > 0.500001:
    parser.error("Select a frequency region no wider than 0.5 MHz")

c0 = max(0, int((args.low_mhz - F_START) / F_STEP))
c1 = min(CHANNELS, int((args.high_mhz - F_START) / F_STEP + 0.999999))

manual_mode = args.experiment == "manual01"

print("MIST Signal Investigation")
print("-------------------------")
print(f"Experiment:      {args.experiment}")
print(f"Frequency range: {args.low_mhz:.3f}–{args.high_mhz:.3f} MHz")
print(f"Channels:        {c0}–{c1-1} ({c1-c0} channels)")
print("Observation:     600 seconds")

import csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

if manual_mode:
    # Before HPC processing: investigate the reconstructed observation directly.
    observation = Path(
        "/users/miststudent/research/results/reconstructed/OBS-2021-0317-B.f32"
    )
    if not observation.is_file():
        parser.error("Reconstructed observation not found. Complete Workload 1 first.")

    print("Mode:            Manual exploration (no HPC scan required)")
    print("Reading selected channels from reconstructed observation...", flush=True)

    data = np.memmap(
        observation, dtype=np.float32, mode="r",
        shape=(CHANNELS, 60000)
    )
    region = np.array(data[c0:c1], copy=True)

else:
    # After HPC processing: investigate the existing processed band files.
    directory = ROOT / "results" / "experiments" / args.experiment
    if not directory.is_dir():
        parser.error(f"Experiment not found: {args.experiment}")

    first_band = c0 // 512
    last_band = (c1 - 1) // 512

    print(f"Processed bands: {first_band}–{last_band}")
    print("Reading selected channels from processed bands...", flush=True)

    parts = []
    for band in range(first_band, last_band + 1):
        path = directory / f"band-{band}.f32"
        if not path.is_file():
            parser.error(f"Missing processed band: {band}")

        data = np.memmap(
            path, dtype=np.float32, mode="r",
            shape=(512, 60000)
        )
        local_start = max(c0, band * 512) - band * 512
        local_end = min(c1, (band + 1) * 512) - band * 512
        parts.append(np.array(data[local_start:local_end], copy=True))

    region = np.concatenate(parts, axis=0)

print()
print("Region selected. No scientific conclusion has been assigned.")

# Reduce to 0.1-second time bins.
region = region.reshape(region.shape[0], 6000, 10).mean(axis=2)

# Channel-wise robust background normalisation.
baseline = np.median(region, axis=1, keepdims=True)
region -= baseline

mad = np.median(np.abs(region), axis=1, keepdims=True)
scale = np.maximum(1.4826 * mad, 0.01)
normalised = region / scale

# Combine weak positive activity while limiting extreme interference.
profile = np.mean(np.clip(normalised, 0, 5), axis=0)
profile = np.convolve(profile, np.ones(10) / 10, mode="same")

# Retain up to 60 local maxima, at least 5 seconds apart.
candidates = []
for i in range(1, len(profile) - 1):
    if profile[i] > profile[i-1] and profile[i] >= profile[i+1]:
        candidates.append((float(profile[i]), i * 0.1))

candidates.sort(reverse=True)

selected = []
for score, time in candidates:
    if all(abs(time - previous) >= 5 for _, previous in selected):
        selected.append((score, time))
    if len(selected) == 60:
        break

selected.sort(key=lambda item: item[1])

# Keep outputs separate for each selected region.
region_name = f"{args.low_mhz:.3f}-{args.high_mhz:.3f}"
output_dir = ROOT / "results" / "student-investigations" / args.experiment / region_name
try:
    output_dir.mkdir(parents=True, exist_ok=False)
except FileExistsError:
    print(
        f"ERROR: Investigation already exists: {args.experiment} / {region_name}",
        flush=True
    )
    print(
        "Choose a different experiment name, such as "
        "'first-look', 'follow-up', or 'noise-check'.",
        flush=True
    )
    print("Existing results have NOT been changed.", flush=True)
    raise SystemExit(1)

with (output_dir / "candidate-events.csv").open("w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["time_seconds", "relative_strength"])
    for score, time in selected:
        writer.writerow([f"{time:.1f}", f"{score:.5f}"])

print("Generating investigation plots...", flush=True)

# Spectrogram.
fig, ax = plt.subplots(figsize=(14, 5))
limits = np.percentile(region, [5, 99.5])

im = ax.imshow(
    region,
    origin="lower",
    aspect="auto",
    extent=[0, 600, F_START + c0 * F_STEP, F_START + c1 * F_STEP],
    cmap="magma",
    vmin=limits[0],
    vmax=limits[1]
)

ax.set_xlabel("Observation time (seconds)")
ax.set_ylabel("Frequency (MHz)")
ax.set_title("Selected Frequency Region")
fig.colorbar(im, ax=ax, label="Processed intensity")
fig.tight_layout()
fig.savefig(output_dir / "spectrogram.png", dpi=150)
plt.close(fig)

# Burst-activity plot.
fig, ax = plt.subplots(figsize=(14, 4))
ax.plot(np.arange(6000) * 0.1, profile, linewidth=1)

for score, time in selected:
    ax.scatter(time, score, s=22, color="orange", zorder=3)

ax.set_xlabel("Observation time (seconds)")
ax.set_ylabel("Relative detection strength")
ax.set_title("Candidate Burst Activity")
ax.set_xlim(0, 600)
ax.grid(alpha=0.2)
fig.tight_layout()
fig.savefig(output_dir / "burst-activity.png", dpi=150)
plt.close(fig)

print()
print(f"PASS: Investigation outputs created in {output_dir}")
print(f"Candidate peaks: {len(selected)}")
print("Files: spectrogram.png, burst-activity.png, candidate-events.csv")
print("These are candidate detections, not confirmed recurring events.")
