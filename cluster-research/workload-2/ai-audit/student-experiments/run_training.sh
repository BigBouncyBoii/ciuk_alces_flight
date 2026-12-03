#!/bin/bash
#SBATCH --job-name=mist-ai-train
#SBATCH --partition=nodes
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=1G
#SBATCH --time=00:05:00
#SBATCH --output=/users/miststudent/research/results/ai-train-%j.log

set -euo pipefail

RESEARCH=/users/miststudent/research
BASE="$RESEARCH/workload-2/ai-audit/student-experiments"
PYTHON="$RESEARCH/.venv/bin/python"

if [[ $# -lt 1 ]]; then
    echo "Usage: sbatch run_training.sh EXPERIMENT_NAME [training options]"
    exit 1
fi

NAME="$1"
shift

echo "========================================"
echo "MIST SITE 03 — MODEL TRAINING"
echo "========================================"
echo "Experiment: $NAME"
echo "Slurm job: ${SLURM_JOB_ID:-unknown}"
echo "Compute node: $(hostname)"
echo "CPUs allocated: ${SLURM_CPUS_PER_TASK:-1}"
echo

export MIST_AI_RESULTS="$RESEARCH/results/ai-training"
mkdir -p "$MIST_AI_RESULTS"

export OMP_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1

"$PYTHON" "$BASE/train_model.py" \
    --name "$NAME" "$@"

echo
echo "Training job complete."
