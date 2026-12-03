#!/usr/bin/env python3
import csv
import sys
from pathlib import Path

ROOT = Path("/users/miststudent/research/workload-2/signal")

if len(sys.argv) != 2 or not sys.argv[1].replace("-", "").replace("_", "").isalnum():
    sys.exit("Usage: extract_events.py EXPERIMENT")

directory = ROOT / "results" / "experiments" / sys.argv[1]

with (directory / "global-drift-catalogue.csv").open() as f:
    rows = list(csv.DictReader(f))

# Exploratory selection: stronger trajectories, not statistical significance.
candidates = [
    {
        "time": float(r["start_seconds"]),
        "frequency": float(r["frequency_mhz"]),
        "drift": float(r["drift_mhz_s"]),
        "score": float(r["mean_signal"])
    }
    for r in rows
    if float(r["mean_signal"]) >= 0.19
]

# Group trajectories using overlap in time and frequency.
parent = list(range(len(candidates)))

def find(i):
    while parent[i] != i:
        parent[i] = parent[parent[i]]
        i = parent[i]
    return i

def union(a, b):
    a, b = find(a), find(b)
    if a != b:
        parent[b] = a

for i, a in enumerate(candidates):
    for j in range(i + 1, len(candidates)):
        b = candidates[j]

        if abs(a["time"] - b["time"]) <= 10:
            if abs(a["frequency"] - b["frequency"]) <= 0.4:
                union(i, j)

groups = {}
for i, candidate in enumerate(candidates):
    groups.setdefault(find(i), []).append(candidate)

events = []

for group in groups.values():
    strongest = max(group, key=lambda x: x["score"])
    events.append({
        "start_seconds": min(x["time"] for x in group),
        "end_seconds": max(x["time"] for x in group) + 10,
        "centre_frequency_mhz": strongest["frequency"],
        "representative_drift_mhz_s": strongest["drift"],
        "peak_mean_signal": strongest["score"],
        "trajectory_count": len(group)
    })

events.sort(key=lambda e: e["start_seconds"])

output = directory / "event-catalogue.csv"
fields = [
    "start_seconds", "end_seconds", "centre_frequency_mhz",
    "representative_drift_mhz_s", "peak_mean_signal",
    "trajectory_count"
]

with output.open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(events)

print(f"PASS: {len(candidates)} stronger trajectories grouped")
print(f"Candidate events: {len(events)}")
print(f"Catalogue: {output}")
