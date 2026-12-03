#!/bin/bash
set -euo pipefail

ROOT=/users/miststudent/research/workload-2/signal
cd "$ROOT"

MARKER="$ROOT/bin/.student-detector-built"
rm -f "$MARKER"

TEMP=$(mktemp "$ROOT/bin/.detect_candidates.XXXXXX")
trap 'rm -f "$TEMP"' EXIT

echo "Compiling student candidate detector..."

g++ -std=c++17 -O2 -Wall -Wextra \
    detect_candidates.cpp \
    -o "$TEMP"

chmod 755 "$TEMP"
mv -f "$TEMP" "$ROOT/bin/detect_candidates"

touch "$MARKER"
echo "PASS: Student detector compiled and installed"
