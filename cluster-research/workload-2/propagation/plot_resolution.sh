#!/bin/bash
set -euo pipefail

RESEARCH=/users/miststudent/research
BASE="$RESEARCH/workload-2/propagation"

if [[ $# -ne 2 ]]; then
    echo "Usage: bash workload-2/propagation/plot_resolution.sh ENVIRONMENT SOURCE"
    exit 1
fi

"$RESEARCH/.venv/bin/python" "$BASE/plot_resolution.py" "$1" "$2"

echo "Resolution comparison generated."
echo "View it in the MIST browser under Workload 2B."
