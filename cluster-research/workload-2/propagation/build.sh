#!/bin/bash
set -euo pipefail

BASE=/users/miststudent/research/workload-2/propagation
RESULTS=/users/miststudent/research/results/propagation

mkdir -p "$RESULTS"

BUILD_DIR=$(mktemp -d "$RESULTS/.build-XXXXXX")
trap 'rm -rf "$BUILD_DIR"' EXIT

g++ -O2 -std=c++17 "$BASE/wave.cpp"     -o "$BUILD_DIR/wave"

g++ -O2 -std=c++17 "$BASE/wave_resolution.cpp"     -o "$BUILD_DIR/wave_resolution"

g++ -O2 -std=c++17 "$BASE/wave_custom.cpp"     -o "$BUILD_DIR/wave_custom"

install -m 755 "$BUILD_DIR/wave" "$RESULTS/wave"
install -m 755 "$BUILD_DIR/wave_resolution" "$RESULTS/wave_resolution"
install -m 755 "$BUILD_DIR/wave_custom" "$RESULTS/wave_custom"

echo "PASS: All three MIST propagation models compiled successfully."
