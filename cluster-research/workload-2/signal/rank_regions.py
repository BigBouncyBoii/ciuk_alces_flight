#!/usr/bin/env python3
"""Exploratory ranking of 0.5 MHz regions from eight candidate catalogues."""

import argparse
import csv
import math
from collections import defaultdict
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("experiment_dir", type=Path)
args = parser.parse_args()

root = args.experiment_dir
regions = defaultdict(list)

for band in range(8):
    path = root / f"candidates-band-{band}.csv"
    if not path.is_file():
        parser.error(f"Missing candidate catalogue: {path}")

    with path.open(newline="") as f:
        for row in csv.DictReader(f):
            frequency = float(row["frequency_mhz"])
            time = float(row["time_seconds"])
            strength = float(row["score"])

            if not (1400.0 <= frequency < 1425.0):
                continue

            index = int((frequency - 1400.0) / 0.5)
            regions[index].append((time, strength))

results = []

for index in range(50):
    events = regions[index]
    start = 1400.0 + index * 0.5
    end = start + 0.5

    by_time = defaultdict(list)
    for time, strength in events:
        by_time[round(time)].append(strength)

    times = sorted(by_time)
    strengths = [max(values) for values in by_time.values()]

    episodes = 0
    previous = None
    for time in times:
        if previous is None or time - previous > 5:
            episodes += 1
        previous = time

    activity = math.log1p(len(times))
    repetition = math.log1p(episodes)
    peak = max(strengths, default=0.0)
    score = activity * repetition * math.log1p(peak)

    results.append({
        "min_mhz": f"{start:.3f}",
        "max_mhz": f"{end:.3f}",
        "detections": len(events),
        "active_seconds": len(times),
        "episodes": episodes,
        "peak_score": f"{peak:.3f}",
        "ranking_score": f"{score:.4f}",
    })

results.sort(key=lambda r: float(r["ranking_score"]), reverse=True)

output = root / "ranked-regions.csv"
with output.open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=list(results[0]))
    writer.writeheader()
    writer.writerows(results)

print(f"PASS: Ranked {len(results)} frequency regions")
print(f"Output: {output}")
print("\nTop 10 regions:")

for rank, row in enumerate(results[:10], 1):
    print(
        f"{rank:2}. {row['min_mhz']}-{row['max_mhz']} MHz "
        f"| episodes={row['episodes']:3} "
        f"| score={row['ranking_score']}"
    )
