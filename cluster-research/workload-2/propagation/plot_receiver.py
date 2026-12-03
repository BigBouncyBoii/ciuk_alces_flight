import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

if len(sys.argv) != 3:
    raise SystemExit("Usage: plot_receiver.py ENVIRONMENT SOURCE")

environment, source = sys.argv[1:]

data = np.genfromtxt("receiver.csv", delimiter=",", names=True)

fig, ax = plt.subplots(figsize=(10, 4))

ax.plot(data["step"], data["amplitude"], color="#FA4616", linewidth=1.2)
ax.axhline(0, color="grey", linewidth=0.7)

ax.set_title(f"MIST Site 03 — {environment.title()}, Source {source}")
ax.set_xlabel("Simulation time step")
ax.set_ylabel("Receiver amplitude")
ax.set_xlim(0, 800)
ax.grid(alpha=0.2)

fig.tight_layout()
fig.savefig("receiver.png", dpi=150)
plt.close(fig)

print(f"Created receiver.png: {environment}, Source {source}")
