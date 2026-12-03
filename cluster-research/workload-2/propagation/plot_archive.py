import csv
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def read_trace(path):
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    return (
        [int(r["step"]) for r in rows],
        [float(r["amplitude"]) for r in rows]
    )

base = Path(__file__).resolve().parent
run_dir = Path.cwd()

archive_steps, archive = read_trace(base / "archived-receiver.csv")
sim_steps, simulated = read_trace(run_dir / "receiver.csv")

if archive_steps != sim_steps:
    raise SystemExit("ERROR: Archive and simulation steps do not match")

rmse = math.sqrt(
    sum((a - b) ** 2 for a, b in zip(archive, simulated))
    / len(archive)
)
span = max(archive) - min(archive)
nrmse = rmse / span if span else float("nan")

fig, ax = plt.subplots(figsize=(11, 5))
ax.plot(archive_steps, archive, label="Archived receiver", linewidth=1)
ax.plot(sim_steps, simulated, label="Simulation", linewidth=1.2, alpha=0.85)

ax.set(
    title="MIST Site 03 — Receiver comparison",
    xlabel="Simulation step",
    ylabel="Receiver amplitude"
)
ax.grid(alpha=0.25)
ax.legend()
fig.tight_layout()
fig.savefig(run_dir / "archive-comparison.png", dpi=160)

with open(run_dir / "comparison.txt", "w") as f:
    f.write(f"NRMSE: {nrmse:.4f}\n")

print(f"Archive comparison ready. NRMSE: {nrmse:.4f}")
