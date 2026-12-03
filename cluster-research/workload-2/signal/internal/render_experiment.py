#!/usr/bin/env python3

import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path("/users/miststudent/research/workload-2/signal")

parser = argparse.ArgumentParser()
parser.add_argument("experiment")
parser.add_argument("--slot", choices=("a", "b"), required=True)
parser.add_argument("--publish", action="store_true")
args = parser.parse_args()

if not args.experiment.replace("-", "").replace("_", "").isalnum():
    parser.error("Invalid experiment name")

directory = ROOT / "results" / "experiments" / args.experiment

image = np.empty((4096, 1200), dtype=np.float32)

for band in range(8):
    path = directory / f"band-{band}.f32"
    if not path.is_file() or path.stat().st_size != 122880000:
        raise SystemExit(f"STOP: Missing or incomplete band: {path}")

    data = np.memmap(
        path, dtype="<f4", mode="r", shape=(512, 60000)
    )
    image[band * 512:(band + 1) * 512] = (
        data.reshape(512, 1200, 50).mean(axis=2)
    )

# Shared display scale for comparable processing experiments.
# Display settings do not alter the underlying scientific data.
low, high = -0.0895, 0.9651

fig, ax = plt.subplots(figsize=(16, 8))
plot = ax.imshow(
    image,
    origin="lower",
    aspect="auto",
    extent=[0, 600, 1400, 1425.6],
    cmap="inferno",
    vmin=low,
    vmax=high,
    interpolation="nearest"
)
ax.set(
    title=f"MIST Site 03 — Processing Experiment {args.slot.upper()}",
    xlabel="Observation time (seconds)",
    ylabel="Frequency (MHz)"
)
fig.colorbar(plot, ax=ax, label="Processed signal intensity")
fig.tight_layout()

output = directory / "processed-spectrogram.png"
fig.savefig(output, dpi=140)

# Student-owned output collected by the MIST image publisher.
viewer_output = (
    Path("/users/miststudent/research/workload-2/signal/results/viewer")
    / f"experiment-{args.slot}.png"
)
viewer_output.parent.mkdir(parents=True, exist_ok=True)

import shutil
shutil.copyfile(output, viewer_output)

print(
    f"PASS: Overview ready for automatic publication: {viewer_output}",
    flush=True
)
plt.close(fig)

print(f"PASS: Rendered {output}")

if args.publish:
    import shutil

    destination = Path(
        "/users/demouser/mist-incident/viewer/public/workload-2/2a"
    )
    destination.mkdir(parents=True, exist_ok=True)

    import os
    import tempfile

    def publish_image(source, target):
        with tempfile.NamedTemporaryFile(
            dir=destination, suffix=".png", delete=False
        ) as temporary:
            temporary_path = Path(temporary.name)

        try:
            shutil.copyfile(source, temporary_path)
            os.chmod(temporary_path, 0o644)
            os.replace(temporary_path, target)
        finally:
            temporary_path.unlink(missing_ok=True)

    publish_image(
        output,
        destination / f"experiment-{args.slot}.png"
    )

    if args.slot == "b":
        timeline = directory / "event-timeline.png"
        if timeline.is_file():
            publish_image(
                timeline,
                destination / "event-timeline.png"
            )

    print(f"PASS: Published Experiment {args.slot.upper()}")
