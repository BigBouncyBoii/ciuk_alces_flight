#!/bin/bash
set -euo pipefail

if [[ $# -ne 1 || ! "$1" =~ ^[0-9]+$ ]]; then
    echo "Usage: bash workload-2/propagation/plot_experiment.sh EXPERIMENT_ID"
    exit 1
fi

ID="$1"
RESEARCH=/users/miststudent/research
BASE="$RESEARCH/workload-2/propagation"
RUN_DIR="$RESEARCH/results/propagation/experiment-$ID"

if [[ ! -d "$RUN_DIR" ]]; then
    echo "Experiment $ID has no results. Run the experiment first."
    exit 1
fi

ROW=$(awk -F, -v id="$ID" '$1 == id {print; exit}' "$BASE/experiments.csv")

if [[ -z "$ROW" ]]; then
    echo "Experiment $ID not found in experiments.csv"
    exit 1
fi

IFS=, read -r id environment source <<< "$ROW"

cd "$RUN_DIR"

"$RESEARCH/.venv/bin/python" "$BASE/plot_wave.py" "$environment" "$source"
"$RESEARCH/.venv/bin/python" "$BASE/plot_receiver.py" "$environment" "$source"

"$RESEARCH/.venv/bin/python" "$BASE/plot_archive.py"

echo "Plots ready: $RUN_DIR/wavefield.png and receiver.png"
