#!/bin/bash
#SBATCH --job-name=mist-signal-v3
#SBATCH --partition=nodes
#SBATCH --array=0-7
#SBATCH --cpus-per-task=1
#SBATCH --mem=2G
#SBATCH --time=00:10:00

set -euo pipefail

ROOT=/users/miststudent/research/workload-2/signal

: "${EXPERIMENT:?Experiment name must be supplied}"
: "${SLURM_ARRAY_TASK_ID:?Run this script through Slurm}"

[[ "$EXPERIMENT" =~ ^[a-zA-Z0-9_-]+$ ]] || {
    echo "ERROR: Invalid experiment name"
    exit 1
}

BAND=$SLURM_ARRAY_TASK_ID
TW=${TW:-9}
FW=${FW:-11}
THRESHOLD=${THRESHOLD:-4.5}

OBSERVATION="/users/miststudent/research/results/reconstructed/OBS-2021-0317-B.f32"

[[ -f "$OBSERVATION" ]] || {
    echo "ERROR: Reconstructed Workload 1 observation is missing"
    exit 1
}

OUTPUT="$ROOT/results/experiments/$EXPERIMENT"

[[ -d "$OUTPUT" ]] || {
    echo "ERROR: Experiment directory missing: $OUTPUT"
    exit 1
}

"$ROOT/bin/process_band" \
    "$OBSERVATION" \
    "$OUTPUT/band-${BAND}.f32" \
    "$BAND" "$TW" "$FW" 1

"$ROOT/bin/detect_candidates" \
    "$OUTPUT/band-${BAND}.f32" \
    "$OUTPUT/candidates-band-${BAND}.csv" \
    "$BAND" "$THRESHOLD"

echo "PASS: Experiment $EXPERIMENT, band $BAND completed"
