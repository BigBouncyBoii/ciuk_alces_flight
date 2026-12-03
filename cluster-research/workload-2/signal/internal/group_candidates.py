#!/usr/bin/env python3
import csv
import sys
from pathlib import Path

ROOT = Path("/users/miststudent/research/workload-2/signal")

if len(sys.argv) != 2 or not sys.argv[1].replace("-", "").replace("_", "").isalnum():
    sys.exit("Usage: group_candidates.py EXPERIMENT")

directory = ROOT / "results" / "experiments" / sys.argv[1]
detections = []

for band in range(8):
    with (directory / f"candidates-band-{band}.csv").open() as f:
        for row in csv.DictReader(f):
            detections.append({
                "channel": int(row["channel"]),
                "frequency": float(row["frequency_mhz"]),
                "time": int(round(float(row["time_seconds"]))),
                "score": float(row["score"]),
            })

# Connected components across adjacent time/frequency detection cells.
positions = {
    (d["channel"], d["time"]): i
    for i, d in enumerate(detections)
}

parent = list(range(len(detections)))
size = [1] * len(detections)

def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x

def union(a, b):
    a, b = find(a), find(b)
    if a == b:
        return
    if size[a] < size[b]:
        a, b = b, a
    parent[b] = a
    size[a] += size[b]

for i, d in enumerate(detections):
    ch, t = d["channel"], d["time"]
    for dc in (-1, 0, 1):
        for dt in (-1, 0, 1):
            if dc == 0 and dt == 0:
                continue
            j = positions.get((ch + dc, t + dt))
            if j is not None:
                union(i, j)

groups = {}
for i, d in enumerate(detections):
    groups.setdefault(find(i), []).append(d)

catalogue = []

for group in groups.values():
    if len(group) < 3:
        continue

    catalogue.append({
        "start_seconds": min(d["time"] for d in group),
        "end_seconds": max(d["time"] for d in group),
        "min_frequency_mhz": min(d["frequency"] for d in group),
        "max_frequency_mhz": max(d["frequency"] for d in group),
        "peak_score": max(d["score"] for d in group),
        "detection_cells": len(group),
    })

catalogue.sort(key=lambda x: x["peak_score"], reverse=True)

output = directory / "candidate-catalogue.csv"

with output.open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=[
        "start_seconds", "end_seconds",
        "min_frequency_mhz", "max_frequency_mhz",
        "peak_score", "detection_cells"
    ])
    writer.writeheader()
    writer.writerows(catalogue)

print(f"PASS: {len(detections)} detections analysed")
print(f"Candidate structures (3+ cells): {len(catalogue)}")
print(f"Catalogue: {output}")
