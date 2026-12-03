#!/bin/bash
set -euo pipefail

ROOT=/users/miststudent/research/workload-2/signal

if [[ $# -lt 1 || $# -gt 4 ]]; then
    echo "Usage: bash submit_experiment.sh NAME [TIME_WINDOW] [FREQ_WINDOW] [THRESHOLD]"
    exit 1
fi

EXPERIMENT=$1
TW=${2:-9}
FW=${3:-11}
THRESHOLD=${4:-4.5}

[[ "$EXPERIMENT" =~ ^[a-zA-Z0-9_-]+$ ]] || {
    echo "ERROR: Invalid experiment name"
    exit 1
}

for WINDOW in "$TW" "$FW"; do
    [[ "$WINDOW" =~ ^[0-9]+$ ]] || {
        echo "ERROR: Windows must be positive odd integers"
        exit 1
    }
done

(( TW >= 1 && TW <= 31 && TW % 2 == 1 )) || {
    echo "ERROR: Time window must be odd, between 1 and 31"
    exit 1
}

(( FW >= 1 && FW <= 15 && FW % 2 == 1 )) || {
    echo "ERROR: Frequency window must be odd, between 1 and 15"
    exit 1
}

[[ "$THRESHOLD" =~ ^[0-9]+([.][0-9]+)?$ ]] || {
    echo "ERROR: Threshold must be a positive number"
    exit 1
}

awk -v t="$THRESHOLD" 'BEGIN { exit !(t > 0) }' || {
    echo "ERROR: Threshold must be greater than zero"
    exit 1
}

OBSERVATION="/users/miststudent/research/results/reconstructed/OBS-2021-0317-B.f32"

if [[ ! -f "$OBSERVATION" ]]; then
    echo "ERROR: Workload 1 observation has not been reconstructed."
    echo "Complete Workload 1 and pass Evidence Intake before starting an experiment."
    exit 1
fi

# Require a successfully compiled student detector.
if [[ ! -f "$ROOT/bin/.student-detector-built" ]]; then
    echo "ERROR: Student detector has not been compiled successfully."
    echo "Complete the two TODO expressions in detect_candidates.cpp."
    echo "Then run: bash build_detector.sh"
    exit 1
fi

OUTPUT="$ROOT/results/experiments/$EXPERIMENT"

mkdir -p "$ROOT/results/experiments"

if ! mkdir "$OUTPUT" 2>/dev/null; then
    echo "ERROR: Experiment already exists: $EXPERIMENT"
    exit 1
fi

mkdir "$OUTPUT/logs"

cat > "$OUTPUT/parameters.txt" <<EOF
experiment=$EXPERIMENT
time_window=$TW
frequency_window=$FW
threshold=$THRESHOLD
bands=8
EOF

# Permit the student execution account to write results.
setfacl -R -m u:miststudent:rwX "$OUTPUT"

if [[ "$(id -un)" == "root" ]]; then
    SUBMIT=(runuser -u miststudent --)
else
    SUBMIT=()
fi

if ! "${SUBMIT[@]}" sbatch \
    --chdir="$ROOT" \
    --output="$OUTPUT/logs/slurm-%A_%a.out" \
    --error="$OUTPUT/logs/slurm-%A_%a.err" \
    --export=ALL,EXPERIMENT="$EXPERIMENT",TW="$TW",FW="$FW",THRESHOLD="$THRESHOLD" \
    "$ROOT/internal/run_slurm.sh"; then
    echo "ERROR: Slurm submission failed"
    echo "Experiment directory retained: $OUTPUT"
    exit 1
fi

echo "PASS: Experiment $EXPERIMENT submitted"
