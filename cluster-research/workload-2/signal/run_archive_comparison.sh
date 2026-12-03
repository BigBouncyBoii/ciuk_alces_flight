#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if [[ $# -ne 3 ]]; then
    echo "Usage: bash run_archive_comparison.sh EXPERIMENT/FREQUENCY-RANGE TASK_ID RANK" >&2
    exit 1
fi

REGION="$1"
TASK="$2"
RANK="$3"

case "$REGION" in
    /*|*..*|*//*)
        echo "Invalid investigation path" >&2
        exit 1
        ;;
esac

[[ "$TASK" =~ ^[0-7]$ ]] || {
    echo "TASK_ID must be 0-7" >&2
    exit 1
}

[[ "$RANK" =~ ^([1-9]|[1-4][0-9]|50)$ ]] || {
    echo "RANK must be 1-50" >&2
    exit 1
}

SOURCE="$ROOT/results/recurrence/$REGION/task-$TASK.csv"
ARCHIVE="$ROOT/archive/historical-timing-record.csv"
PROGRAM="$ROOT/bin/compare_archive"
OUTPUT_DIR="$ROOT/results/archive-comparisons/$REGION"

[[ -f "$SOURCE" ]] || {
    echo "Recurrence results missing: $SOURCE" >&2
    exit 1
}

[[ -f "$ARCHIVE" ]] || {
    echo "Historical archive missing" >&2
    exit 1
}

[[ -x "$PROGRAM" ]] || {
    echo "Compile your comparison program first: bash build_archive_comparison.sh" >&2
    exit 1
}

VALUES=$(awk -F, -v n="$RANK" 'NR == n+1 {print $2, $3}' "$SOURCE")

[[ -n "$VALUES" ]] || {
    echo "Selected recurrence hypothesis not found" >&2
    exit 1
}

read -r PERIOD PHASE <<< "$VALUES"

mkdir -p "$OUTPUT_DIR"

OUTPUT="$OUTPUT_DIR/task-${TASK}-rank-${RANK}.csv"

"$PROGRAM" "$ARCHIVE" "$PERIOD" "$PHASE" "$OUTPUT"

# MIST_AUTO_HISTORICAL_VISUALISATION_V1
python3 "$ROOT/internal/plot_archive_comparisons.py"

echo "Hypothesis: period=$PERIOD seconds, phase=$PHASE seconds"
echo "Comparison: $OUTPUT"
