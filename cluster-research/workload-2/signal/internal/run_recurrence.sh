#!/bin/bash
#SBATCH --job-name=mist-recurrence
#SBATCH --partition=nodes
#SBATCH --array=0-7
#SBATCH --cpus-per-task=1
#SBATCH --mem=1G
#SBATCH --time=00:05:00

set -euo pipefail

ROOT=/users/miststudent/research/workload-2/signal
: "${INVESTIGATION:?Investigation directory required}"
: "${SLURM_ARRAY_TASK_ID:?Must run through Slurm}"

INPUT="$ROOT/results/student-investigations/$INVESTIGATION/candidate-events.csv"
OUTPUT="$ROOT/results/recurrence/$INVESTIGATION"

[[ -f "$INPUT" ]] || {
    echo "ERROR: Candidate-event file missing: $INPUT"
    exit 1
}

mkdir -p "$OUTPUT"

TASK=$SLURM_ARRAY_TASK_ID
MIN=$((20 + TASK * 17))
MAX=$((MIN + 16))

"$ROOT/bin/recurrence_search" \
    "$INPUT" "$MIN" "$MAX" \
    "$OUTPUT/task-${TASK}.csv"

echo "PASS: Recurrence search task $TASK completed ($MIN–$MAX seconds)"
