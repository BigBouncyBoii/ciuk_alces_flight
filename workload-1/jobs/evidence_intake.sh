#!/bin/bash
#SBATCH --job-name=mist-evidence-intake
#SBATCH --partition=nodes
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=1G
#SBATCH --time=00:05:00
#SBATCH --array=0-3
#SBATCH --output=/users/miststudent/research/results/evidence-intake-%A_%a.log
set -euo pipefail
RESEARCH="/users/miststudent/research"
echo "MIST SITE 03 - EVIDENCE INTAKE"
echo "Slurm Array Job: ${SLURM_ARRAY_JOB_ID}"
echo "Array Task: ${SLURM_ARRAY_TASK_ID}"
echo "Compute Node: $(hostname)"
# Each array task (0-3) verifies the Archive Data Block with the same number.
# If verification fails, set -e stops the script here and the task is marked FAILED.
"$RESEARCH/.venv/bin/python" "$RESEARCH/jobs/verify_block.py" "$SLURM_ARRAY_TASK_ID"
echo "Task completed."
