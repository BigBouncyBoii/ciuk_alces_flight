#!/usr/bin/env python3
import csv
import sys
from collections import defaultdict
from pathlib import Path
from statistics import median

ROOT = Path("/users/miststudent/research/workload-2/signal")

if len(sys.argv) != 2 or not sys.argv[1].replace("-", "").replace("_", "").isalnum():
    sys.exit("Usage: analyse_recurrence.py EXPERIMENT")

directory = ROOT / "results" / "experiments" / sys.argv[1]

with (directory / "event-catalogue.csv").open() as f:
    events = list(csv.DictReader(f))

records = []

for e in events:
    records.append({
        "time": (
            float(e["start_seconds"]) +
            float(e["end_seconds"])
        ) / 2,
        "frequency": float(e["centre_frequency_mhz"]),
        "score": float(e["peak_mean_signal"]),
        "duration": (
            float(e["end_seconds"]) -
            float(e["start_seconds"])
        )
    })

# Compare events with nearby centre frequencies.
# This is exploratory grouping, not source identification.
regions = defaultdict(list)

for event in records:
    frequency_bin = round(event["frequency"] * 2) / 2
    regions[frequency_bin].append(event)

results = []

for frequency, group in regions.items():
    if len(group) < 3:
        continue

    group.sort(key=lambda e: e["time"])

    intervals = [
        group[i + 1]["time"] - group[i]["time"]
        for i in range(len(group) - 1)
    ]

    results.append({
        "frequency_region_mhz": frequency,
        "event_count": len(group),
        "first_event_seconds": group[0]["time"],
        "last_event_seconds": group[-1]["time"],
        "median_interval_seconds": median(intervals),
        "min_interval_seconds": min(intervals),
        "max_interval_seconds": max(intervals)
    })

results.sort(
    key=lambda r: r["event_count"],
    reverse=True
)

output = directory / "recurrence-summary.csv"

fields = [
    "frequency_region_mhz",
    "event_count",
    "first_event_seconds",
    "last_event_seconds",
    "median_interval_seconds",
    "min_interval_seconds",
    "max_interval_seconds"
]

with output.open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(results)

print(f"PASS: Analysed {len(records)} candidate events")
print(f"Frequency regions with 3+ events: {len(results)}")
print(f"Recurrence summary: {output}")

for r in results[:10]:
    print(
        f'{r["frequency_region_mhz"]:.2f} MHz: '
        f'{r["event_count"]} events, '
        f'median interval {r["median_interval_seconds"]:.1f}s '
        f'(range {r["min_interval_seconds"]:.1f}–'
        f'{r["max_interval_seconds"]:.1f}s)'
    )
