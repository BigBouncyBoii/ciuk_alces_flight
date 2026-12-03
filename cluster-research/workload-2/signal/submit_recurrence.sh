#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -ne 1 ]; then
    echo "Usage: bash submit_recurrence.sh EXPERIMENT/FREQUENCY-RANGE" >&2
    exit 1
fi

ROOT=/users/miststudent/research/workload-2/signal
REGION="$1"

case "$REGION" in
    /*|*..*|*//*)
        echo "Invalid investigation path" >&2
        exit 1
        ;;
esac

if [ ! -f "$ROOT/results/student-investigations/$REGION/candidate-events.csv" ]; then
    echo "Cannot find candidate events for $REGION" >&2
    exit 1
fi

LOGDIR="$ROOT/results/recurrence/$REGION/logs"
mkdir -p "$LOGDIR"

sbatch --array=0-7 \
    --chdir="$ROOT" \
    --output="$LOGDIR/slurm-%A_%a.out" \
    --error="$LOGDIR/slurm-%A_%a.err" \
    --export=ALL,INVESTIGATION="$REGION" \
    "$ROOT/internal/run_recurrence.sh"
