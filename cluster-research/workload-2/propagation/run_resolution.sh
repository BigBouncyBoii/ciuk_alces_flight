#!/bin/bash
#SBATCH --job-name=mist-resolution
#SBATCH --partition=nodes
#SBATCH --cpus-per-task=1
#SBATCH --mem=2G
#SBATCH --time=00:05:00
#SBATCH --output=/users/miststudent/research/results/propagation-resolution-%A_%a.out

set -euo pipefail

RESEARCH=/users/miststudent/research
RESULTS="$RESEARCH/results/propagation"
MODEL="$RESULTS/wave_resolution"

SCALE="${SLURM_ARRAY_TASK_ID:?Submit as a Slurm array}"

if [[ ! "$SCALE" =~ ^(1|2|4)$ ]]; then
    echo "ERROR: Resolution must be 1, 2 or 4"
    exit 1
fi

ENVIRONMENT="${MIST_ENV:?Set MIST_ENV to open, building or ridge}"
SOURCE="${MIST_SOURCE:?Set MIST_SOURCE to A, B or C}"

case "$ENVIRONMENT" in
    open|building|ridge) ;;
    *) echo "ERROR: Invalid environment: $ENVIRONMENT"; exit 1 ;;
esac

case "$SOURCE" in
    A|B|C) ;;
    *) echo "ERROR: Invalid source: $SOURCE"; exit 1 ;;
esac

RUN_DIR="$RESULTS/resolution-${ENVIRONMENT}-${SOURCE}/${SCALE}x"
mkdir -p "$RUN_DIR"
cd "$RUN_DIR"

echo "MIST resolution experiment: ${SCALE}x"
echo "Compute node: $(hostname)"
echo "Started: $(date -Is)"

START=$(python3 -c 'import time; print(time.perf_counter())')

"$MODEL" "$ENVIRONMENT" "$SOURCE" "$SCALE"

END=$(python3 -c 'import time; print(time.perf_counter())')
ELAPSED=$(python3 -c 'import sys; print(f"{float(sys.argv[2])-float(sys.argv[1]):.3f}")' "$START" "$END")

printf 'resolution,elapsed_seconds\n%s,%s\n' \
    "$SCALE" "$ELAPSED" > runtime.csv

echo "Elapsed wall time: ${ELAPSED} seconds"
echo "Resolution ${SCALE}x complete"
