#!/bin/bash
#SBATCH --job-name=mist-evidence-intake
#SBATCH --partition=nodes
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=1G
#SBATCH --time=00:05:00
#SBATCH --output=/users/miststudent/research/results/evidence-intake-%j.log
set -euo pipefail

RESEARCH="/users/miststudent/research"
BLOCK_NUMBER="${1:-}"

# Validate: must be a single digit 0-3
if [[ ! "$BLOCK_NUMBER" =~ ^[0-3]$ ]]; then
    echo "Usage: sbatch $0 <BLOCK_NUMBER 0-3>" >&2
    exit 1
fi

echo "MIST SITE 03 - EVIDENCE INTAKE"
echo "Slurm Job: ${SLURM_JOB_ID}"
echo "Block Number: ${BLOCK_NUMBER}"
echo "Compute Node: $(hostname)"

# Verify the Archive Data Block with the given number.
# If verification fails, set -e stops the script here and the job is marked FAILED.
"$RESEARCH/.venv/bin/python" "$RESEARCH/jobs/verify_block.py" "$BLOCK_NUMBER"

echo "Task completed."
