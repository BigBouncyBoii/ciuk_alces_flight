#!/bin/bash
#SBATCH --job-name=calibration
#SBATCH --partition=nodes
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=1G
#SBATCH --time=00:05:00
#SBATCH --output=/users/miststudent/research/results/calibration-%j.log

set -euo pipefail

RESEARCH=/users/miststudent/research

echo "MIST Instrument Calibration"
echo "Job ID: ${SLURM_JOB_ID}"
echo "Compute node: $(hostname)"
echo "Preparing calibration observation..."
echo "Checking instrument reference and processing environment..."
sleep 60
echo "Preparation complete."
echo "Starting observation processing..."

"$RESEARCH/.venv/bin/python" \
    "$RESEARCH/lib/plot_calibration.py" \
    "$RESEARCH/data/CAL-2026-001.npz" \
    "$RESEARCH/results/CAL-2026-001.png"

echo "Calibration processing complete."
