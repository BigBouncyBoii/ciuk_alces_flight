import csv
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RESEARCH = Path("/users/miststudent/research")
RESULTS = RESEARCH / "results/propagation"
SCALES = (1, 2, 4)

if len(sys.argv) != 3:
    raise SystemExit("Usage: plot_resolution.py ENVIRONMENT SOURCE")

environment, source = sys.argv[1:]

if environment not in ("open", "building", "ridge"):
    raise SystemExit("Invalid environment")

if source not in ("A", "B", "C"):
    raise SystemExit("Invalid source")

HYPOTHESIS = f"resolution-{environment}-{source}"

fig, (signal_ax, runtime_ax) = plt.subplots(
    2, 1, figsize=(11, 8), constrained_layout=True
)

runtimes = []
available = []

for scale in SCALES:
    folder = RESULTS / HYPOTHESIS / f"{scale}x"
    trace_path = folder / "receiver.csv"
    runtime_path = folder / "runtime.csv"

    if not trace_path.is_file() or not runtime_path.is_file():
        print(f"Skipping {scale}x: results not yet available")
        continue

    with trace_path.open(newline="") as f:
        trace = list(csv.DictReader(f))

    with runtime_path.open(newline="") as f:
        runtime = next(csv.DictReader(f))

    # Each increase in resolution also increases the timestep count.
    # Divide the timestep index by the scale for a common time axis.
    times = [int(row["step"]) / scale for row in trace]
    amplitudes = [float(row["amplitude"]) for row in trace]
    seconds = float(runtime["elapsed_seconds"])

    signal_ax.plot(times, amplitudes, label=f"{scale}x")
    available.append(scale)
    runtimes.append(seconds)

if not available:
    raise SystemExit("No completed resolution experiments found")

signal_ax.set(
    title="Receiver signal at different numerical resolutions",
    xlabel="Normalised simulation time",
    ylabel="Receiver amplitude",
)
signal_ax.legend()
signal_ax.grid(alpha=0.25)

runtime_ax.bar([f"{s}x" for s in available], runtimes)
runtime_ax.set(
    title="Measured computation time",
    xlabel="Resolution",
    ylabel="Elapsed seconds",
)

for i, seconds in enumerate(runtimes):
    runtime_ax.text(i, seconds, f"{seconds:.3f}s",
                    ha="center", va="bottom")

output = RESULTS / HYPOTHESIS / "resolution-comparison.png"
fig.savefig(output, dpi=150)
print(f"Resolution comparison ready: {output}")
