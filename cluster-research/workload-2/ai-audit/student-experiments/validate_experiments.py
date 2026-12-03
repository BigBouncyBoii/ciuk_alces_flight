#!/usr/bin/env python3
"""Validate bounded MIST AI experiment configurations."""

import argparse
import re
import shlex
from pathlib import Path

ALLOWED = {
    "--trees": {"50", "100", "200"},
    "--depth": {"4", "8", "12"},
    "--min-leaf": {"1", "2", "4"},
    "--max-features": {"sqrt", "log2", "all"},
    "--class-weight": {"none", "balanced"},
}

DEFAULTS = {
    "--trees": "100",
    "--depth": "5",
    "--min-leaf": "1",
    "--max-features": "sqrt",
    "--class-weight": "none",
}

MAX_EXPERIMENTS = 6

parser = argparse.ArgumentParser(
    description="Validate MIST AI experiment configurations"
)
parser.add_argument(
    "config",
    type=Path,
    help="Experiment configuration file"
)
args = parser.parse_args()

if not args.config.is_file():
    parser.error("Configuration file does not exist")

lines = [
    line.strip()
    for line in args.config.read_text().splitlines()
    if line.strip() and not line.lstrip().startswith("#")
]

errors = []
names = set()
configurations = set()

if not 1 <= len(lines) <= MAX_EXPERIMENTS:
    errors.append(
        f"Expected 1–{MAX_EXPERIMENTS} experiments; found {len(lines)}"
    )

for number, line in enumerate(lines, 1):
    try:
        tokens = shlex.split(line)
    except ValueError as exc:
        errors.append(f"Experiment {number}: {exc}")
        continue

    if not tokens:
        errors.append(f"Experiment {number}: Empty configuration")
        continue

    name, *options = tokens

    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,39}", name):
        errors.append(f"Experiment {number}: Invalid experiment name")

    if name in names:
        errors.append(f"Experiment {number}: Duplicate name '{name}'")
    names.add(name)

    if len(options) % 2:
        errors.append(f"Experiment {number}: Incomplete parameter pair")
        continue

    configuration = dict(DEFAULTS)
    seen = set()

    for key, value in zip(options[::2], options[1::2]):
        if key not in ALLOWED:
            errors.append(
                f"Experiment {number}: Unsupported parameter '{key}'"
            )
            continue

        if key in seen:
            errors.append(
                f"Experiment {number}: Repeated parameter '{key}'"
            )
        seen.add(key)

        if value not in ALLOWED[key]:
            errors.append(
                f"Experiment {number}: Invalid value '{value}' for {key}"
            )
        else:
            configuration[key] = value

    signature = tuple(sorted(configuration.items()))

    if signature in configurations:
        errors.append(
            f"Experiment {number}: Duplicate model configuration"
        )
    configurations.add(signature)

if errors:
    print("MIST EXPERIMENT VALIDATION: FAILED")
    for error in errors:
        print(f"  - {error}")
    raise SystemExit(1)

print("MIST EXPERIMENT VALIDATION: PASS")
print(f"Experiments: {len(lines)}")
print("All configurations satisfy the experiment limits.")
print("Scientific interpretation remains the team's responsibility.")
