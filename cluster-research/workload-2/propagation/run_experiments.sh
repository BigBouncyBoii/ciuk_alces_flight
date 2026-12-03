#!/bin/bash
#SBATCH --job-name=mist-radio
#SBATCH --partition=nodes
#SBATCH --cpus-per-task=1
#SBATCH --mem=1G
#SBATCH --time=00:05:00
#SBATCH --output=/users/miststudent/research/results/propagation-slurm-%A_%a.out

set -euo pipefail

BASE=/users/miststudent/research/workload-2/propagation

IFS=, read -r id environment source < <(
    awk -F, -v id="$SLURM_ARRAY_TASK_ID" \
        'NR>1 && $1==id {print $1","$2","$3}' \
        "$BASE/experiments.csv"
)

if [[ -z "${environment:-}" || -z "${source:-}" ]]; then
    echo "ERROR: Experiment configuration not found"
    exit 1
fi

RUN_DIR="/users/miststudent/research/results/propagation/experiment-$id"
mkdir -p "$RUN_DIR"
cd "$RUN_DIR"

echo "Experiment $id: $environment, source $source"
echo "Compute node: $(hostname)"

"/users/miststudent/research/results/propagation/wave" "$environment" "$source"

echo "Experiment $id complete"
