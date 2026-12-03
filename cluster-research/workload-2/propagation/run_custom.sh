#!/bin/bash
#SBATCH --job-name=mist-custom
#SBATCH --partition=nodes
#SBATCH --cpus-per-task=1
#SBATCH --mem=2G
#SBATCH --time=00:05:00
#SBATCH --output=/users/miststudent/research/results/propagation-custom-%A_%a.out

set -euo pipefail

RESEARCH=/users/miststudent/research
BASE="$RESEARCH/workload-2/propagation"
RESULTS="$RESEARCH/results/propagation/custom"
MODEL="$RESEARCH/results/propagation/wave_custom"
CONFIG="$BASE/custom_experiments.csv"

ID="${SLURM_ARRAY_TASK_ID:?Submit as a Slurm array}"

if [[ ! -x "$MODEL" ]]; then
    echo "ERROR: Custom model not compiled. Run build.sh first."
    exit 1
fi

if [[ ! -f "$CONFIG" ]]; then
    echo "ERROR: Missing custom_experiments.csv"
    exit 1
fi

MATCHES=$(awk -F, -v id="$ID" '
    NR > 1 && $1 == id { count++ }
    END { print count+0 }
' "$CONFIG")

if [[ "$MATCHES" != 1 ]]; then
    echo "ERROR: Expected exactly one configuration for experiment $ID; found $MATCHES"
    exit 1
fi

IFS=, read -r id environment source resolution pulse_width < <(
    awk -F, -v id="$ID" '
        NR > 1 && $1 == id { print $0 }
    ' "$CONFIG"
)

case "$environment" in
    open|building|ridge) ;;
    *) echo "ERROR: Invalid environment: $environment"; exit 1 ;;
esac

case "$source" in
    A|B|C) ;;
    *) echo "ERROR: Invalid source: $source"; exit 1 ;;
esac

case "$resolution" in
    1|2|4) ;;
    *) echo "ERROR: Resolution must be 1, 2 or 4"; exit 1 ;;
esac

case "$pulse_width" in
    8|12|16) ;;
    *) echo "ERROR: Pulse width must be 8, 12 or 16"; exit 1 ;;
esac

RUN_DIR="$RESULTS/experiment-$ID"
mkdir -p "$RUN_DIR"

# Invalidate previous results before starting a new experiment.
rm -f "$RUN_DIR/comparison.json"
cd "$RUN_DIR"

printf 'id,environment,source,resolution,pulse_width\n%s,%s,%s,%s,%s\n' \
    "$ID" "$environment" "$source" "$resolution" "$pulse_width" \
    > configuration.csv

echo "MIST custom experiment $ID"
echo "Environment: $environment"
echo "Source: $source"
echo "Resolution: ${resolution}x"
echo "Pulse width: $pulse_width"
echo "Compute node: $(hostname)"
echo "Started: $(date -Is)"

START=$(python3 -c 'import time; print(time.perf_counter())')

"$MODEL" "$environment" "$source" "$resolution" "$pulse_width"

END=$(python3 -c 'import time; print(time.perf_counter())')

ELAPSED=$(python3 -c \
    'import sys; print(f"{float(sys.argv[2])-float(sys.argv[1]):.3f}")' \
    "$START" "$END")

printf 'elapsed_seconds\n%s\n' "$ELAPSED" > runtime.csv

echo "Elapsed wall time: ${ELAPSED} seconds"
# Generate student-facing plots and archive comparison.
# A plotting failure must fail the Slurm task rather than report success.
PYTHON="$RESEARCH/.venv/bin/python"
ARCHIVE="$BASE/archived-receiver.csv"
PLOTTER="$BASE/plot_custom.py"

if [[ ! -x "$PYTHON" || ! -f "$PLOTTER" || ! -f "$ARCHIVE" ]]; then
    echo "ERROR: Custom plotting dependencies are missing."
    exit 1
fi

"$PYTHON" "$PLOTTER" "$RUN_DIR" "$ARCHIVE"

echo "Custom experiment $ID complete"
