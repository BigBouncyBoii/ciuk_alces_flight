# MIST Site 03 — Workload 2C

## AI Investigation — Quick Reference

Investigation time: approximately 45 minutes.

Use alongside your printed investigation briefing.
Do not modify the recovered historical evidence.

## 1. The 2021 Evidence

Set up your working environment:

    cd /users/miststudent/research/workload-2/ai-audit/student-experiments

    export PYTHON=/users/miststudent/research/.venv/bin/python
    export MIST_AI_RESULTS=/users/miststudent/research/results/ai-training

Read the historical report:

    cat ../historical-archive/2021-classifier-report.md

Submit the three supplied model experiments:

    bash submit_array.sh experiments.txt

Continue to the independent audit while the jobs run.

## 2. Independent Model Audit

    nano audit_report.py

Complete the three TODO exercises:

- Overall accuracy: correct predictions / total observations.
- Class recall: correct predictions for a class / total reference observations in that class.
- Confusion matrix: count reference and predicted class combinations.

Rows represent reference classes.
Columns represent predicted classes.

Save and run:

    "$PYTHON" audit_report.py

Viewer: Workload 2C > Independent Model Audit

Compare the historical and independent results, including
the effect of confidence-based selection.

## 3. Model Reliability

Check experiment status:

    squeue -u miststudent

Once trial-medium has completed:

    "$PYTHON" analyse_confidence.py trial-medium

Viewer: Workload 2C > Model Reliability

Examine confidence, observed correctness and sample counts.

## 4. Model Experiments

Compare two completed configurations:

    "$PYTHON" compare_models.py trial-small trial-medium

Viewer: Workload 2C > Model Experiments

Compare accuracy, class recall and training time.
Additional comparisons are optional.

## 5. Evidence Board

Follow Section 6 of your printed investigation briefing.

Historical evaluation and experimental training use
separate datasets.

THIS IS NOT A RACE.
