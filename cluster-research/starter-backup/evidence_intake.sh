#!/bin/bash
#SBATCH --job-name=mist-evidence-intake
#SBATCH --partition=nodes
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=1G
#SBATCH --time=00:05:00
#SBATCH --output=/users/miststudent/research/results/evidence-intake-%A_%a.log

# TODO: Configure a Slurm job array for the four Archive Data Blocks.

set -euo pipefail

RESEARCH="/users/miststudent/research"

echo "MIST SITE 03 - EVIDENCE INTAKE"
echo "Slurm Array Job: ${SLURM_ARRAY_JOB_ID}"
echo "Array Task: ${SLURM_ARRAY_TASK_ID}"
echo "Compute Node: $(hostname)"

# TODO: Use SLURM_ARRAY_TASK_ID to identify this task's Archive Data Block.

# TODO: Run the block verification program on the assigned block.

echo "Task completed."
