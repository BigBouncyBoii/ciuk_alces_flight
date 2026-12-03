
#!/bin/bash
# MIST Site 03 — Submit parallel AI experiments

set -euo pipefail

RESEARCH=/users/miststudent/research
BASE="$RESEARCH/workload-2/ai-audit/student-experiments"

if [[ $# -ne 1 ]]; then
    echo "Usage: bash submit_array.sh CONFIG_FILE"
    exit 1
fi

CONFIG="$(realpath -- "$1")"

if [[ ! -f "$CONFIG" || ! -r "$CONFIG" ]]; then
    echo "ERROR: Configuration file is missing or unreadable."
    exit 1
fi

# Read experiments, ignoring blank lines and comments.
mapfile -t EXPERIMENTS < <(
    awk '
        /^[[:space:]]*($|#)/ { next }
        { print }
    ' "$CONFIG"
)

COUNT=${#EXPERIMENTS[@]}

if (( COUNT == 0 )); then
    echo "ERROR: No experiments defined."
    exit 1
fi

# Validate names and options before submitting jobs.
declare -A SEEN=()

for LINE in "${EXPERIMENTS[@]}"; do
    read -r -a ARGS <<< "$LINE"
    NAME="${ARGS[0]}"

    if [[ ! "$NAME" =~ ^[a-zA-Z0-9_-]+$ ]]; then
        echo "ERROR: Invalid experiment name: $NAME"
        exit 1
    fi

    if [[ -v SEEN[$NAME] ]]; then
        echo "ERROR: Duplicate experiment name: $NAME"
        exit 1
    fi

    SEEN[$NAME]=1

    if (( ${#ARGS[@]} < 2 )); then
        echo "ERROR: No training options for $NAME"
        exit 1
    fi
done

# Enforce bounded student experiment configurations.
PYTHON="$RESEARCH/.venv/bin/python"

"$PYTHON" "$BASE/validate_experiments.py" "$CONFIG"

# Limit concurrent jobs to protect the cluster.
MAX_CONCURRENT=2

# Ensure Slurm can create its log files.
mkdir -p "$RESEARCH/results"

echo "MIST SITE 03 — AI EXPERIMENT SUBMISSION"
echo "--------------------------------------"
echo "Experiments: $COUNT"
echo "Maximum concurrent tasks: $MAX_CONCURRENT"
echo "Configuration: $CONFIG"
echo

sbatch \
    --chdir="$RESEARCH" \
    --array="1-${COUNT}%${MAX_CONCURRENT}" \
    "$BASE/run_array.sh" "$CONFIG"
