#!/usr/bin/env python3
"""MIST Site 03 - Reconstruct a recovered observation.

Joins archive-block-00 .. archive-block-03 in numerical order into
results/reconstructed/OBS-2021-0317-B.f32. The original blocks are only
read, never modified.
"""
import os
import re
from pathlib import Path

RESEARCH = Path(os.environ.get("MIST_RESEARCH", "/users/miststudent/research"))
BLOCKS = RESEARCH / "workload-1/archive-blocks"
OUTPUT = RESEARCH / "results/reconstructed/OBS-2021-0317-B.f32"
EXPECTED_BLOCKS = 4
CHUNK_SIZE = 8 * 1024 * 1024  # 8 MiB

print("MIST SITE 03 - OBSERVATION RECONSTRUCTION")

# 1. Identify the Archive Data Blocks.
pattern = re.compile(r"archive-block-(\d+)")
found = {}
for path in BLOCKS.iterdir():
    match = pattern.fullmatch(path.name)
    if match and path.is_file():
        found[int(match.group(1))] = path

# 2. Arrange them in numerical order and check none are missing or extra.
if sorted(found) != list(range(EXPECTED_BLOCKS)):
    raise SystemExit(
        f"FAIL: expected blocks 00-{EXPECTED_BLOCKS - 1:02d}, found {sorted(found)}"
    )
blocks = [found[n] for n in range(EXPECTED_BLOCKS)]

# 3-5. Read each block as binary and write them in sequence to OUTPUT.
# Write to a temporary file first so a failure never leaves a partial output.
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
temp = OUTPUT.with_name(OUTPUT.name + ".partial")
total = 0
with open(temp, "wb") as output:
    for block in blocks:
        size = 0
        with open(block, "rb") as source:
            while chunk := source.read(CHUNK_SIZE):
                output.write(chunk)
                size += len(chunk)
        print(f"Added {block.name}: {size} bytes")
        total += size

expected_total = sum(block.stat().st_size for block in blocks)
if total != expected_total or temp.stat().st_size != expected_total:
    temp.unlink()
    raise SystemExit("FAIL: reconstructed size does not match the blocks.")
if total % 4 != 0:
    temp.unlink()
    raise SystemExit("FAIL: size is not a whole number of 32-bit floats.")

temp.replace(OUTPUT)
print(f"Reconstructed observation: {OUTPUT}")
print(f"Total size: {total} bytes ({total // 4} float32 values)")
