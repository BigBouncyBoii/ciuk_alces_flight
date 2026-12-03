# MIST Site 03 — Technical Completion Requirements

## How scoring works

Your team can earn 60 technical points.

Judges award the remaining 40 points for teamwork, scientific investigation, your evidence board and conclusions.

Technical points are awarded for producing the required evidence, not for reaching a particular scientific conclusion.

## Using your own code

You may change the supplied programs, write your own code or use another programming language.

You must produce the required output files in the correct locations and formats for automated scoring.

The investigation READMEs explain the supported workflows.

You do not need to run every possible experiment.

## Technical points

| Investigation | Points | Required evidence |
|---|---:|---|
| Workload 1 — Evidence Intake | 3 | Successful evidence verification |
| Workload 2A — Signal Investigation | 18 | Processing, candidate catalogues and ranked regions |
| Workload 2B — Radio Propagation | 18 | Four configurations, four receiver comparisons and three resolution levels |
| Workload 2C — AI Audit | 18 | Model evaluation, confidence analysis and comparison of two models |
| Workload 2D — Systems Forensics | 3 | Valid incident timeline |
| Total | 60 | |

## Required output files

All paths are relative to:

/users/miststudent/research/

### Workload 1

results/evidence-intake-status.json
results/evidence-intake-success.marker

### Workload 2A

For an experiment named NAME:

workload-2/signal/results/experiments/NAME/parameters.txt
workload-2/signal/results/experiments/NAME/band-0.f32 through band-7.f32
workload-2/signal/results/experiments/NAME/candidates-band-0.csv through candidates-band-7.csv
workload-2/signal/results/experiments/NAME/ranked-regions.csv

### Workload 2B

For propagation experiments:

results/propagation/experiment-N/receiver.csv
results/propagation/experiment-N/comparison.txt

Supported custom experiment outputs may also be recognised.

For a resolution investigation named NAME:

results/propagation/resolution-NAME/1x/receiver.csv
results/propagation/resolution-NAME/1x/runtime.csv
results/propagation/resolution-NAME/2x/receiver.csv
results/propagation/resolution-NAME/2x/runtime.csv
results/propagation/resolution-NAME/4x/receiver.csv
results/propagation/resolution-NAME/4x/runtime.csv

### Workload 2C

results/ai-training/NAME/summary.json
results/ai-training/confidence/NAME/confidence_summary.json
results/ai-training/comparisons/NAME/comparison.json

Model comparison requires two distinct evaluated models.

### Workload 2D

results/systems/timeline.json

The timeline must contain valid incident events.

## Before you finish

DO NOT SHUT DOWN YOUR COMPUTER.

Keep your computer running until a judge has:

1. Reviewed your evidence board.
2. Confirmed your technical score has been recorded.
3. Authorised shutdown.

THIS IS NOT A RACE.

MIST Control
