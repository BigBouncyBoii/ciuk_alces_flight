from pathlib import Path
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon

if len(sys.argv) != 3:
    raise SystemExit("Usage: plot_wave.py open|building|ridge A|B|C")

environment, source = sys.argv[1:]

if environment not in ("open", "building", "ridge"):
    raise SystemExit("Unknown environment")
if source not in ("A", "B", "C"):
    raise SystemExit("Unknown source")

source_y = {"A": 75, "B": 35, "C": 115}[source]
field = np.loadtxt("wavefield.csv", delimiter=",")

fig, ax = plt.subplots(figsize=(10, 6))

limit = np.max(np.abs(field))
if limit == 0:
    limit = 1.0

image = ax.imshow(
    field, origin="lower", cmap="RdBu_r",
    vmin=-limit, vmax=limit
)

ax.scatter(40, source_y, marker="*", s=130,
           color="yellow", edgecolors="black",
           label=f"Source {source}")

ax.scatter(160, 75, marker="x", s=100,
           color="black", label="Receiver")

if environment == "building":
    ax.add_patch(Rectangle(
        (89.5, 59.5), 21, 31,
        facecolor="grey", edgecolor="black",
        alpha=0.75, label="Control building"
    ))

elif environment == "ridge":
    ridge = [(94.5, 44.5), (95.5, 44.5)]
    ridge += [(x + 0.5, 45 + (x - 95) // 2 - 0.5)
              for x in range(95, 126)]
    ridge += [(125.5, 105.5), (94.5, 105.5)]
    ax.add_patch(Polygon(
        ridge, closed=True, facecolor="grey",
        edgecolor="black", alpha=0.75,
        label="Terrain ridge"
    ))

snapshot_step = int(Path("snapshot-step.txt").read_text().strip())

ax.set_title(
    f"MIST Site 03 — {environment.title()}, "
    f"Source {source} (Step {snapshot_step})"
)
ax.set_xlabel("Grid X")
ax.set_ylabel("Grid Y")
ax.legend()

fig.colorbar(image, ax=ax, label="Wave amplitude")
fig.savefig("wavefield.png", dpi=150, bbox_inches="tight")
plt.close(fig)

print(f"Created wavefield.png: {environment}, Source {source}")
