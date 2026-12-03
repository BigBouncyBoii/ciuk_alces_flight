import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = "/users/miststudent/research/results/reconstructed"

data = np.memmap(
    f"{root}/OBS-2021-0317-B.f32",
    dtype="float32",
    mode="r",
    shape=(4096, 60000)
)

# Reduce resolution for browser viewing, preserving the signal.
image = np.asarray(data).reshape(
    512, 8, 600, 100
).mean(axis=(1, 3))

fig, ax = plt.subplots(figsize=(14, 6))

ax.imshow(
    image,
    origin="lower",
    aspect="auto",
    cmap="gray",
    extent=[0, 600, 1400, 1425.6],
    interpolation="nearest",
    vmin=-0.08,
    vmax=0.15
)

ax.set_xlabel("Observation time (seconds)")
ax.set_ylabel("Frequency (MHz)")
ax.set_title("MIST Site 03 — Recovered Observation OBS-2021-0317-B")

fig.tight_layout()

destination = "/users/miststudent/research/results/OBS-2021-0317-B.png"
fig.savefig(destination, dpi=140)
plt.close(fig)

print(f"PASS: Preview created: {destination}")
