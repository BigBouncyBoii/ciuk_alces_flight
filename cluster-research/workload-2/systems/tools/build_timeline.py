#!/usr/bin/env python3
"""Combine recovered Site 03 records without interpreting their meaning."""

import argparse
import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

def timestamp(value):
    value = value.strip()
    if value.endswith("Z"):
        value = value[:-1] + "+00:00"
    dt = datetime.fromisoformat(value)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--archive", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    events = []

    with (args.archive / "scheduler-accounting.csv").open() as f:
        for row in csv.DictReader(f):
            for kind, field in (("job_start", "start_time"),
                                ("job_end", "end_time")):
                events.append({
                    "time": timestamp(row[field]),
                    "source": "scheduler-accounting",
                    "type": kind,
                    "host": row["node"],
                    "detail": f'job={row["job_id"]} user={row["user"]} '
                              f'name={row["job_name"]} state={("STARTED" if kind == "job_start" else row["state"])}'
                })

    pattern = re.compile(
        r"^(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\s+(\S+)\s+(.+)$"
    )

    for filename, source in (
        ("authentication.log", "authentication"),
        ("system-events.log", "system-events")
    ):
        with (args.archive / filename).open() as f:
            for line_number, line in enumerate(f, 1):
                line = line.strip()
                if not line or line.startswith("#"):
                    continue

                match = pattern.match(line)
                if not match:
                    raise ValueError(
                        f"Unrecognised record: {filename}:{line_number}"
                    )

                time, host, detail = match.groups()
                events.append({
                    "time": timestamp(time),
                    "source": source,
                    "type": "log_event",
                    "host": host,
                    "detail": detail
                })

    events.sort(key=lambda event: (
        event["time"], event["source"], event["detail"]
    ))

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(events, indent=2) + "\n")

    print(f"Timeline generated: {len(events)} events")
    print(f"Output: {args.output}")

if __name__ == "__main__":
    main()
