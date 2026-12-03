#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

mkdir -p "$ROOT/bin"

g++ -std=c++17 -O2 -Wall -Wextra \
    "$ROOT/compare_archive.cpp" \
    -o "$ROOT/bin/compare_archive"

echo "PASS: Student archive comparison compiled"
