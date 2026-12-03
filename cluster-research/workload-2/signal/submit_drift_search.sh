#!/bin/bash
set -euo pipefail

ROOT=/users/miststudent/research/workload-2/signal

if [[ $# -ne 1 || ! "$1" =~ ^[a-zA-Z0-9_-]+$ ]]; then
    echo "Usage: bash submit_drift_search.sh EXPERIMENT"
    exit 1
fi

EXPERIMENT="$1"
OUTPUT="$ROOT/results/experiments/$EXPERIMENT"

if [[ ! -d "$OUTPUT" ]]; then
    echo "ERROR: Experiment directory not found: $OUTPUT"
    exit 1
fi

for BAND in {0..7}; do
    if [[ ! -s "$OUTPUT/band-${BAND}.f32" ]]; then
        echo "ERROR: Missing processed band $BAND"
        echo "Wait for the processing Slurm array to finish."
        exit 1
    fi
done

if [[ "$(id -un)" == "root" ]]; then
    SUBMIT=(runuser -u miststudent --)
else
    SUBMIT=()
fi

"${SUBMIT[@]}" sbatch \
    --chdir="$ROOT" \
    --output="$OUTPUT/logs/drift-%A_%a.out" \
    --error="$OUTPUT/logs/drift-%A_%a.err" \
    --export=ALL,EXPERIMENT="$EXPERIMENT" \
    "$ROOT/internal/run_drift_search.sh"
