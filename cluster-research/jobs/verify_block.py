#!/usr/bin/env python3
"""MIST Site 03 - Archive Data Block verification.

Usage: verify_block.py BLOCK_NUMBER   (0-3)
[miststudent@loginNode research]$ scp -r miststudent@10.0.0.11:/users/miststudent/research/workload-1/archive-blocks
usage: scp [-346ABCOpqRrsTv] [-c cipher] [-D sftp_server_path] [-F ssh_config]
           [-i identity_file] [-J destination] [-l limit] [-o ssh_option]
           [-P port] [-S program] [-X sftp_option] source ... target
[miststudent@loginNode research]$ scp -r miststudent@10.0.0.11:/users/miststudent/research/workload-1/archive-blocks
Computes the SHA-256 of one archive block and compares it with the
expected value in SHA256SUMS. Exits non-zero on any failure so Slurm
marks the array task as FAILED.
"""
import argparse
import hashlib
import os
from pathlib import Path

RESEARCH = Path(os.environ.get("MIST_RESEARCH", "/users/miststudent/research"))
BLOCKS = RESEARCH / "workload-1/archive-blocks"
CHUNK_SIZE = 8 * 1024 * 1024  # 8 MiB

parser = argparse.ArgumentParser()
parser.add_argument("block_number", type=int, choices=range(4))
args = parser.parse_args()

block = BLOCKS / f"archive-block-{args.block_number:02d}"
manifest = BLOCKS / "SHA256SUMS"

print(f"Verifying {block.name}")
print(f"Block path: {block}")

if not block.is_file() or not manifest.is_file():
    raise SystemExit("FAIL: Required recovery files are missing.")

# Read the block in chunks and compute its SHA-256.
digest = hashlib.sha256()
size = 0
with open(block, "rb") as source:
    while chunk := source.read(CHUNK_SIZE):
        digest.update(chunk)
        size += len(chunk)
actual = digest.hexdigest()

# Find the expected checksum for this block in the manifest.
# Lines look like "<64 hex chars>  archive-block-00" ("*" marks binary mode).
expected = None
for line in manifest.read_text().splitlines():
    parts = line.split()
    if len(parts) != 2:
        continue
    checksum, name = parts
    if Path(name.lstrip("*")).name == block.name:
        if expected is not None:
            raise SystemExit(f"FAIL: {block.name} is listed more than once in SHA256SUMS.")
        expected = checksum.lower()

print(f"Size:     {size} bytes")
print(f"Expected: {expected}")
print(f"Actual:   {actual}")

if expected is None:
    raise SystemExit(f"FAIL: No checksum for {block.name} in SHA256SUMS.")
if actual != expected:
    raise SystemExit(f"FAIL: {block.name} checksum mismatch.")

print(f"PASS: {block.name} verified.")
