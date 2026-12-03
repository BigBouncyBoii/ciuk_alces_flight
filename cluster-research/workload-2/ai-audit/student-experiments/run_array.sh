#!/bin/bash
#SBATCH --job-name=mist-ai-array
#SBATCH --partition=nodes
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=1G
#SBATCH --time=00:05:00
#SBATCH --output=/users/miststudent/research/results/ai-array-%A_%a.log

set -euo pipefail

RESEARCH=/users/miststudent/research
BASE="$RESEARCH/workload-2/ai-audit/student-experiments"
PYTHON="$RESEARCH/.venv/bin/python"

export MIST_AI_RESULTS="$RESEARCH/results/ai-training"
export OMP_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1

CONFIG="${1:-}"

if [[ -z "$CONFIG" || ! -f "$CONFIG" ]]; then
    echo "ERROR: Provide an existing experiment configuration file."
    exit 1
fi

if [[ -z "${SLURM_ARRAY_TASK_ID:-}" ]]; then
    echo "ERROR: Submit this script as a Slurm job array."
    exit 1
fi

# Each non-empty, non-comment line defines one experiment.
LINE=$(awk '
    /^[[:space:]]*($|#)/ { next }
    { print }
' "$CONFIG" | sed -n "${SLURM_ARRAY_TASK_ID}p")

if [[ -z "$LINE" ]]; then
    echo "ERROR: No experiment for array task $SLURM_ARRAY_TASK_ID"
    exit 1
fi

read -r -a ARGS <<< "$LINE"

if [[ ${#ARGS[@]} -eq 0 ]]; then
    echo "ERROR: Empty experiment configuration."
    exit 1
fi

NAME="${ARGS[0]}"
OPTIONS=("${ARGS[@]:1}")

echo "========================================"
echo "MIST SITE 03 — PARALLEL MODEL TRAINING"
echo "========================================"
echo "Array job: ${SLURM_ARRAY_JOB_ID}"
echo "Task: ${SLURM_ARRAY_TASK_ID}"
echo "Compute node: $(hostname)"
echo "Experiment: $NAME"
echo "Parameters: ${OPTIONS[*]}"
echo

mkdir -p "$MIST_AI_RESULTS"

"$PYTHON" "$BASE/train_model.py" \
    --name "$NAME" "${OPTIONS[@]}"

echo
echo "Experiment $NAME complete."

