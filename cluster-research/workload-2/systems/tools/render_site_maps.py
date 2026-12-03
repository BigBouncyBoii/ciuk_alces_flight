#!/usr/bin/env python3
"""Render two consistent, fictional MIST Site 03 facilities maps."""

import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Patch
from matplotlib.lines import Line2D

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "archive"
OUTPUT = ROOT / "maps"
OUTPUT.mkdir(parents=True, exist_ok=True)

MAPS = [
    ("site03-site-plan-1987.csv", 1987, "site03-plan-1987"),
    ("site03-site-survey-2026.csv", 2026, "site03-survey-2026"),
]

# Fixed schematic geography shared between both documents.
AREAS = {
    "S03-OBS": (25, 64, 65, 28),
    "S03-NY": (24, 20, 62, 34),
    "S03-SC": (24, 101, 64, 33),
    "S03-OPS": (132, 84, 44, 35),
}

FOOTPRINTS = {
    "B-01": (12, 9),
    "B-02": (13, 10),
    "B-03": (15, 11),
    "B-04": (15, 10),
    "B-05": (19, 13),
    "B-06": (12, 10),
}

for source, year, basename in MAPS:
    with (ARCHIVE / source).open() as f:
        features = list(csv.DictReader(f))

    historical = year == 1987

    paper = "#f3eddd" if historical else "#f5f7f4"
    ink = "#504b40" if historical else "#344850"
    road = "#d2c5a9" if historical else "#c9d0cc"
    building = "#9e8970" if historical else "#7d9093"
    boundary = "#958a74" if historical else "#82969a"

    fig, ax = plt.subplots(figsize=(11.7, 8.3))
    fig.patch.set_facecolor(paper)
    ax.set_facecolor(paper)

    ax.set_xlim(0, 200)
    ax.set_ylim(150, 0)
    ax.set_aspect("equal")

    # Main access road and service tracks.
    ax.plot([185, 145, 112, 75, 45],
            [95, 95, 90, 76, 76],
            color=road, linewidth=18, solid_capstyle="round", zorder=1)

    ax.plot([75, 67, 50, 43],
            [76, 55, 43, 35],
            color=road, linewidth=10, solid_capstyle="round", zorder=1)

    ax.plot([75, 65, 45],
            [76, 98, 115],
            color=road, linewidth=10, solid_capstyle="round", zorder=1)

    # Site area boundaries.
    for code, (x, y, w, h) in AREAS.items():
        ax.add_patch(Rectangle(
            (x, y), w, h,
            facecolor="#b5bd9d" if historical else "#c9d8bf",
            edgecolor=boundary,
            alpha=0.20,
            linewidth=1.3,
            linestyle="--",
            zorder=0
        ))

    # Modern cleared ground in the North Service Yard.
    if not historical:
        ax.add_patch(Rectangle(
            (31, 25), 34, 22,
            facecolor="#e3e5dc",
            edgecolor="none",
            linewidth=0.0,
            zorder=2
        ))

    # Fenced South Equipment Compound.
    ax.add_patch(Rectangle(
        (27, 104), 57, 25,
        fill=False, edgecolor=boundary,
        linewidth=1.5, linestyle=(0, (4, 2)), zorder=3
    ))

    for feature in features:
        x = float(feature["x"])
        y = float(feature["y"])
        kind = feature["feature_type"]
        identifier = feature["feature_id"]

        if kind == "building":
            w, h = FOOTPRINTS.get(identifier, (12, 9))
            ax.add_patch(Rectangle(
                (x - w / 2, y - h / 2), w, h,
                facecolor=building, edgecolor=ink,
                linewidth=1.1, zorder=5
            ))
            ax.text(x, y, identifier, ha="center", va="center",
                    fontsize=8, weight="bold", color="white", zorder=6)

        elif kind == "instrument":
            if historical:
                continue
            ax.scatter(x, y, marker="^", s=110,
                       color="#47718d", edgecolor=ink, zorder=7)
            ax.annotate("RX-01", (x, y), xytext=(9, -12),
                        textcoords="offset points", fontsize=9, color=ink)

        elif kind == "site_area":
            labels = {
                "S03-OBS": (29, 91),
                "S03-NY": (29, 23),
                "S03-SC": (29, 132),
                "S03-OPS": (133, 120),
            }
            lx, ly = labels[identifier]
            ax.text(lx, ly, feature["label"],
                    fontsize=9, weight="bold", color=ink, zorder=8)

    # North indicator: schematic orientation only.
    ax.annotate("GRID UP", xy=(192, 12), xytext=(192, 27),
                arrowprops=dict(arrowstyle="->", color=ink, lw=1.5),
                ha="center", fontsize=8, color=ink)

    ax.set_xticks(range(0, 201, 20))
    ax.set_yticks(range(0, 151, 20))
    ax.tick_params(labelsize=8, colors=ink)
    ax.grid(alpha=0.10, color=ink)

    ax.set_xlabel("Local site grid X", color=ink)
    ax.set_ylabel("Local site grid Y", color=ink)

    title = (
        "MIST SITE 03  |  HISTORICAL FACILITIES PLAN  |  1987"
        if historical else
        "MIST SITE 03  |  CURRENT SITE SURVEY  |  2026"
    )
    ax.set_title(title, fontsize=14, weight="bold", color=ink, pad=20)

    legend = [
        Patch(facecolor=building, edgecolor=ink, label="Recorded building"),
        Patch(facecolor=road, label="Access / service route"),
        Line2D([0], [0], color=boundary, linestyle="--",
               label="Site area / compound"),
        *([] if historical else [
            Line2D([0], [0], marker="^", color="none",
                   markerfacecolor="#47718d", label="Observation receiver")
        ]),
    ]
    ax.legend(handles=legend, loc="upper right", fontsize=8,
              framealpha=0.95)

    fig.text(
        0.5, 0.035,
        f"MIST Facilities & Estates  |  SITE03-MAP-{year}  |  "
        "Schematic local grid — not to scale",
        ha="center", fontsize=9, color=ink
    )

    for extension in ("pdf", "png"):
        fig.savefig(
            OUTPUT / f"{basename}.{extension}",
            dpi=170, bbox_inches="tight",
            facecolor=paper
        )

    plt.close(fig)
    print(f"Created: {basename}.pdf and {basename}.png")
