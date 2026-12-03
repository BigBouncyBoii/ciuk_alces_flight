#!/usr/bin/env python3
"""MIST Site 03 - Archive Data Block verification exercise."""

import argparse
import hashlib
from pathlib import Path

RESEARCH = Path("/users/miststudent/research")
BLOCKS = RESEARCH / "workload-1/archive-blocks"

parser = argparse.ArgumentParser()
parser.add_argument("block_number", type=int, choices=range(4))
args = parser.parse_args()

block = BLOCKS / f"archive-block-{args.block_number:02d}"
manifest = BLOCKS / "SHA256SUMS"

print(f"Verifying {block.name}")

if not block.is_file() or not manifest.is_file():
    raise SystemExit("Required recovery files are missing.")

# TODO 1: Read the block in binary mode.
# Process the file in chunks rather than loading the entire block into memory.
# TODO 2: Calculate its SHA-256 checksum using hashlib.
# TODO 3: Find the expected checksum in SHA256SUMS.
# TODO 4: Compare the two checksums.
# TODO 5: Exit with a non-zero status if verification fails.

print("Verification logic not yet implemented.")
raise SystemExit(1)
