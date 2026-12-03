#!/bin/bash
#SBATCH --job-name=mist-drift
#SBATCH --partition=nodes
#SBATCH --array=0-7
#SBATCH --cpus-per-task=1
#SBATCH --mem=2G
#SBATCH --time=00:10:00

set -euo pipefail

ROOT=/users/miststudent/research/workload-2/signal
: "${EXPERIMENT:?EXPERIMENT must be supplied}"
: "${SLURM_ARRAY_TASK_ID:?Must run through Slurm}"

[[ "$EXPERIMENT" =~ ^[a-zA-Z0-9_-]+$ ]] || exit 1

BAND=$SLURM_ARRAY_TASK_ID
OUTPUT="$ROOT/results/experiments/$EXPERIMENT"

"$ROOT/bin/drift_search" \
    "$OUTPUT/band-${BAND}.f32" \
    "$OUTPUT/drift-band-${BAND}.csv" \
    "$BAND"

echo "PASS: Drift search completed for band $BAND"
