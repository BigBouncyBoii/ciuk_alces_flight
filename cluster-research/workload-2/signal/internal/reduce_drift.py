#!/usr/bin/env python3
import csv
import sys
from pathlib import Path

ROOT = Path("/users/miststudent/research/workload-2/signal")

if len(sys.argv) != 2 or not sys.argv[1].replace("-", "").replace("_", "").isalnum():
    sys.exit("Usage: reduce_drift.py EXPERIMENT")

directory = ROOT / "results" / "experiments" / sys.argv[1]
rows = []

for band in range(8):
    path = directory / f"drift-band-{band}.csv"
    if not path.is_file():
        sys.exit(f"ERROR: Missing band {band}: {path}")

    with path.open() as f:
        for row in csv.DictReader(f):
            row["band"] = int(row["band"])
            row["start_seconds"] = float(row["start_seconds"])
            row["frequency_mhz"] = float(row["frequency_mhz"])
            row["drift_mhz_s"] = float(row["drift_mhz_s"])
            row["mean_signal"] = float(row["mean_signal"])
            rows.append(row)

# Retain the strongest result within each local time-frequency
# neighbourhood. This is a provisional deduplication method.
rows.sort(key=lambda r: r["mean_signal"], reverse=True)

selected = []

for row in rows:
    duplicate = any(
        abs(row["start_seconds"] - other["start_seconds"]) <= 5
        and abs(row["frequency_mhz"] - other["frequency_mhz"]) <= 0.15
        and abs(row["drift_mhz_s"] - other["drift_mhz_s"]) <= 0.0251
        for other in selected
    )
    if not duplicate:
        selected.append(row)

output = directory / "global-drift-catalogue.csv"

fields = [
    "band", "start_seconds", "frequency_mhz",
    "drift_mhz_s", "mean_signal"
]

with output.open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(selected)

print(f"PASS: Combined {len(rows)} distributed trajectory results")
print(f"Distinct candidate trajectories: {len(selected)}")
print(f"Global catalogue: {output}")
