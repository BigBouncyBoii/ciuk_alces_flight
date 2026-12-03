#!/usr/bin/env python3
"""Render historical timing comparisons as browser-native SVG.

Uses Python's standard library only. Student C++ summary statistics
remain authoritative; the graph does not infer individual matches.
"""

import csv
import html
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path("/users/miststudent/research/workload-2/signal")
ARCHIVE = ROOT / "archive/historical-timing-record.csv"
RESULTS = ROOT / "results/archive-comparisons"
OUTPUT = ROOT / "results/historical-comparison-viewer"

FIELDS = (
    "period", "phase", "predicted", "archived", "matched",
    "match_fraction", "prediction_precision", "mean_error_seconds"
)


def number(value):
    result = float(value)
    if not math.isfinite(result):
        raise ValueError("Non-finite numerical value")
    return result


def load_archive():
    with ARCHIVE.open(newline="") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)

    if not rows:
        raise ValueError("Historical timing archive is empty")

    archive = []

    for row in rows:
        event_time = number(row["time_seconds"])
        uncertainty = number(row["uncertainty_seconds"])

        if uncertainty < 0:
            raise ValueError("Negative archive uncertainty")

        archive.append({
            "id": row["record_id"],
            "time": event_time,
            "uncertainty": uncertainty
        })

    return archive


def load_comparison(path):
    with path.open(newline="") as handle:
        reader = csv.DictReader(handle)

        if not set(FIELDS).issubset(reader.fieldnames or []):
            raise ValueError("Missing comparison CSV fields")

        rows = list(reader)

    if len(rows) != 1:
        raise ValueError("Expected one comparison summary row")

    summary = {
        field: number(rows[0][field])
        for field in FIELDS
    }
    if rows[0].get("observation_phase_seconds") not in (None, ""):
        summary["observation_phase_seconds"] = number(
            rows[0]["observation_phase_seconds"]
        )
    return summary


def predicted_events(period, phase, end_time):
    if period <= 0:
        raise ValueError("Period must be positive")

    phase = phase % period
    events = []
    current = phase

    while current <= end_time:
        events.append(current)
        current += period

        if len(events) > 10000:
            raise ValueError("Too many predicted events")

    return events


def svg_text(x, y, value, size=14, colour="#263746",
             anchor="start", weight="normal"):
    return (
        f'<text x="{x}" y="{y}" '
        f'font-size="{size}" fill="{colour}" '
        f'text-anchor="{anchor}" font-weight="{weight}">'
        f'{html.escape(str(value))}</text>'
    )


def render_svg(archive, summary, title, destination):
    width = 1200
    left = 150
    right = 55
    top = 125
    row_height = 54
    bottom = 175

    height = top + row_height * (len(archive) + 1) + bottom

    # Match the 600-second observation window used by compare_archive.
    end_time = 600.0

    period = summary["period"]
    phase = summary["phase"]
    observation_phase = summary.get("observation_phase_seconds")
    events = predicted_events(period, phase, end_time)

    plot_width = width - left - right

    def x_position(time):
        return left + (time / end_time) * plot_width

    elements = [
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        '<g font-family="Arial, Helvetica, sans-serif">'
    ]

    elements.append(
        svg_text(
            width / 2, 38,
            "Historical Timing Comparison",
            25, "#173b52", "middle", "bold"
        )
    )

    elements.append(
        svg_text(
            width / 2, 67,
            title,
            15, "#405568", "middle"
        )
    )

    elements.append(
        svg_text(
            width / 2, 93,
            f"Period: {period:.3f} s    Historical phase: {phase:.3f} s",
            15, "#405568", "middle"
        )
    )

    if observation_phase is not None:
        elements.append(
            svg_text(
                width / 2, 114,
                f"Current observation phase: {observation_phase:.3f} s | "
                "Historical clock independently aligned",
                13, "#405568", "middle"
            )
        )

    plot_bottom = top + row_height * (len(archive) + 1)

    # Time grid.
    tick_step = 60

    for tick in range(0, int(end_time) + 1, tick_step):
        x = x_position(tick)

        elements.append(
            f'<line x1="{x:.2f}" y1="{top}" '
            f'x2="{x:.2f}" y2="{plot_bottom}" '
            'stroke="#e0e7eb" stroke-width="1"/>'
        )

        elements.append(
            svg_text(
                f"{x:.2f}", plot_bottom + 27,
                str(tick), 12, "#526575", "middle"
            )
        )

    elements.append(
        svg_text(
            width / 2, plot_bottom + 58,
            "Time from observation start (seconds)",
            15, "#263746", "middle"
        )
    )

    # Predicted events are displayed on a separate horizontal track.
    prediction_y = top + row_height / 2

    elements.append(
        svg_text(
            left - 15, prediction_y + 5,
            "Predictions", 13, "#b35330", "end", "bold"
        )
    )

    for event in events:
        x = x_position(event)

        elements.append(
            f'<line x1="{x:.2f}" y1="{top}" '
            f'x2="{x:.2f}" y2="{plot_bottom}" '
            'stroke="#d98c6b" stroke-width="1" '
            'stroke-dasharray="4 5" opacity="0.45"/>'
        )

        elements.append(
            f'<line x1="{x:.2f}" y1="{prediction_y - 13:.2f}" '
            f'x2="{x:.2f}" y2="{prediction_y + 13:.2f}" '
            'stroke="#b35330" stroke-width="3"/>'
        )

    # Historical measurements and uncertainty windows.
    for index, row in enumerate(archive):
        y = top + row_height * (index + 1.5)

        low = x_position(row["time"] - row["uncertainty"])
        high = x_position(row["time"] + row["uncertainty"])
        centre = x_position(row["time"])

        elements.append(
            svg_text(
                left - 15, y + 5,
                row["id"], 13, "#176b8a", "end"
            )
        )

        elements.append(
            f'<line x1="{low:.2f}" y1="{y:.2f}" '
            f'x2="{high:.2f}" y2="{y:.2f}" '
            'stroke="#176b8a" stroke-width="4"/>'
        )

        for cap in (low, high):
            elements.append(
                f'<line x1="{cap:.2f}" y1="{y - 9:.2f}" '
                f'x2="{cap:.2f}" y2="{y + 9:.2f}" '
                'stroke="#176b8a" stroke-width="2"/>'
            )

        elements.append(
            f'<circle cx="{centre:.2f}" cy="{y:.2f}" '
            'r="6" fill="#176b8a"/>'
        )

    stats_y = plot_bottom + 95

    elements.append(
        svg_text(
            width / 2, stats_y,
            (
                f"Archive coverage: {summary['match_fraction']:.1%}"
                f"     |     Prediction precision: "
                f"{summary['prediction_precision']:.1%}"
                f"     |     Mean timing error: "
                f"{summary['mean_error_seconds']:.2f} s"
            ),
            15, "#173b52", "middle", "bold"
        )
    )

    elements.append(
        svg_text(
            width / 2, stats_y + 35,
            "Blue: archived measurements and uncertainty. "
            "Orange: predicted recurrence events.",
            12, "#526575", "middle"
        )
    )

    elements.append(
        svg_text(
            width / 2, stats_y + 57,
            "Visual proximity does not establish a match. "
            "Statistics are calculated by the student C++ program.",
            12, "#526575", "middle"
        )
    )

    elements.extend(["</g>", "</svg>"])

    destination.parent.mkdir(parents=True, exist_ok=True)

    temporary = destination.with_suffix(".svg.tmp")
    temporary.write_text("\n".join(elements) + "\n")
    temporary.replace(destination)

    return len(events)


def main():
    archive = load_archive()
    OUTPUT.mkdir(parents=True, exist_ok=True)

    files = (
        sorted(RESULTS.rglob("task-*-rank-*.csv"))
        if RESULTS.exists()
        else []
    )

    index = []
    failures = []

    for source in files:
        try:
            relative = source.relative_to(RESULTS)

            if len(relative.parts) != 3:
                raise ValueError(
                    "Expected EXPERIMENT/FREQUENCY-RANGE/file.csv"
                )

            if not re.fullmatch(
                r"task-[0-7]-rank-(?:[1-9]|[1-4][0-9]|50)",
                source.stem
            ):
                raise ValueError("Invalid hypothesis filename")

            summary = load_comparison(source)

            image_relative = relative.with_suffix(".svg")
            destination = OUTPUT / image_relative

            region = "/".join(relative.parts[:-1])
            hypothesis = source.stem

            count = render_svg(
                archive,
                summary,
                f"Frequency investigation: {relative.parts[1]} MHz | {hypothesis}",
                destination
            )

            index.append({
                "region": region,
                "display_name": f"Frequency investigation: {relative.parts[1]} MHz",
                "hypothesis": hypothesis,
                "image": image_relative.as_posix(),
                "period": summary["period"],
                "phase": summary["phase"],
                "observation_phase_seconds": summary.get("observation_phase_seconds"),
                "predicted": summary["predicted"],
                "archived": summary["archived"],
                "matched": summary["matched"],
                "archive_coverage": summary["match_fraction"],
                "prediction_precision": summary["prediction_precision"],
                "mean_error_seconds": summary["mean_error_seconds"],
                "visualised_predictions": count
            })

        except (ValueError, KeyError, OSError) as exc:
            failures.append(f"{source}: {exc}")

    temporary = OUTPUT / ".index.json.tmp"
    destination = OUTPUT / "index.json"

    temporary.write_text(json.dumps(index, indent=2) + "\n")
    temporary.replace(destination)

    print(f"Historical comparisons discovered: {len(files)}")
    print(f"Visualisations generated: {len(index)}")
    print(f"Viewer metadata: {destination}")

    for failure in failures:
        print(f"WARNING: {failure}", file=sys.stderr)

    if failures:
        sys.exit(1)


if __name__ == "__main__":
    main()
