#!/usr/bin/env python3
"""Plot one MIST student-defined propagation experiment."""

import csv
import json
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon

if len(sys.argv) != 3:
    raise SystemExit("Usage: plot_custom.py EXPERIMENT_DIRECTORY ARCHIVE_CSV")

directory = Path(sys.argv[1])
archive_path = Path(sys.argv[2])

with (directory / "configuration.csv").open(newline="") as f:
    configurations = list(csv.DictReader(f))

if len(configurations) != 1:
    raise SystemExit("Expected exactly one experiment configuration")

config = configurations[0]
experiment_id = int(config["id"])
environment = config["environment"]
source = config["source"]
scale = int(config["resolution"])
pulse_width = int(config["pulse_width"])

if environment not in ("open", "building", "ridge"):
    raise SystemExit("Invalid environment")
if source not in ("A", "B", "C"):
    raise SystemExit("Invalid source")
if scale not in (1, 2, 4):
    raise SystemExit("Invalid resolution")
if pulse_width not in (8, 12, 16):
    raise SystemExit("Invalid pulse width")

def read_receiver(path):
    with path.open(newline="") as f:
        rows = list(csv.DictReader(f))
    return (
        np.array([float(row["step"]) for row in rows]),
        np.array([float(row["amplitude"]) for row in rows]),
    )

steps, amplitudes = read_receiver(directory / "receiver.csv")
archive_steps, archive = read_receiver(archive_path)

equivalent_steps = steps / scale

if archive_steps.min() < equivalent_steps.min() or archive_steps.max() > equivalent_steps.max():
    raise SystemExit("Simulation does not cover archived time range")

aligned = np.interp(archive_steps, equivalent_steps, amplitudes)
archive_range = float(np.ptp(archive))

if archive_range <= 0:
    raise SystemExit("Archived receiver has no amplitude range")

rmse = float(np.sqrt(np.mean((aligned - archive) ** 2)))
nrmse = rmse / archive_range

description = (
    f"Source {source} — {environment.title()} — "
    f"{scale}x resolution — pulse width {pulse_width}"
)

# Receiver trace.
fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(equivalent_steps, amplitudes, linewidth=1.2)
ax.axhline(0, color="grey", linewidth=0.7)
ax.set(
    title=f"MIST Site 03 — {description}",
    xlabel="Equivalent 1x simulation step",
    ylabel="Receiver amplitude",
)
ax.grid(alpha=0.2)
fig.tight_layout()
fig.savefig(directory / "receiver.png", dpi=150)
plt.close(fig)

# Comparison against archived observation.
fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(archive_steps, archive, color="black", alpha=0.75,
        linewidth=1.2, label="Archived receiver")
ax.plot(archive_steps, aligned, linewidth=1.2,
        label=f"Simulation (NRMSE {nrmse:.5f})")
ax.set(
    title=f"MIST Site 03 — Archive Comparison — {description}",
    xlabel="Archived receiver step",
    ylabel="Receiver amplitude",
)
ax.grid(alpha=0.2)
ax.legend()
fig.tight_layout()
fig.savefig(directory / "archive-comparison.png", dpi=150)
plt.close(fig)

# Wavefield, with physical locations scaled to grid resolution.
field = np.loadtxt(directory / "wavefield.csv", delimiter=",")
fig, ax = plt.subplots(figsize=(10, 6))
limit = max(float(np.max(np.abs(field))), 1e-12)

image = ax.imshow(
    field, origin="lower", cmap="RdBu_r",
    vmin=-limit, vmax=limit,
    extent=(0, 200, 0, 150),
)

source_y = {"A": 75, "B": 35, "C": 115}[source]
ax.scatter(40, source_y, marker="*", s=130, color="yellow",
           edgecolors="black", label=f"Source {source}")
ax.scatter(160, 75, marker="x", s=100, color="black", label="Receiver")

if environment == "building":
    ax.add_patch(Rectangle(
        (89.5, 59.5), 21, 31,
        facecolor="grey", edgecolor="black",
        alpha=0.75, label="Control building",
    ))
elif environment == "ridge":
    ridge = [(94.5, 44.5), (95.5, 44.5)]
    ridge += [
        (x + 0.5, 45 + (x - 95) // 2 - 0.5)
        for x in range(95, 126)
    ]
    ridge += [(125.5, 105.5), (94.5, 105.5)]
    ax.add_patch(Polygon(
        ridge, closed=True, facecolor="grey",
        edgecolor="black", alpha=0.75,
        label="Terrain ridge",
    ))

snapshot_step = int((directory / "snapshot-step.txt").read_text().strip())
ax.set_title(f"MIST Site 03 — {description} — Step {snapshot_step}")
ax.set_xlabel("Physical X (1x grid units)")
ax.set_ylabel("Physical Y (1x grid units)")
ax.legend()
fig.colorbar(image, ax=ax, label="Wave amplitude")
fig.savefig(directory / "wavefield.png", dpi=150, bbox_inches="tight")
plt.close(fig)

metadata = {
    "id": experiment_id,
    "environment": environment,
    "source": source,
    "resolution": scale,
    "pulse_width": pulse_width,
    "nrmse": round(nrmse, 8),
}

(directory / "comparison.json").write_text(
    json.dumps(metadata, indent=2) + "\n"
)

print(f"PASS: Custom experiment {experiment_id} plotted; NRMSE {nrmse:.5f}")
