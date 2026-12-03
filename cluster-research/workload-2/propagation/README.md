# MIST Site 03 — Workload 2B

## Radio Propagation — Quick Reference

Working directory: /users/miststudent/research

Follow your printed investigation briefing. Use this reference for commands,
syntax and result locations.

Results appear in the MIST Observation Viewer under Radio Propagation Investigation.

## 1. Propagation Experiments

Build the models:

    bash workload-2/propagation/build.sh

Inspect the supplied configurations:

    cat workload-2/propagation/experiments.csv

Run selected experiments using their IDs (example):

    sbatch --array=0,2,5 workload-2/propagation/run_experiments.sh

After the jobs complete, generate plots for each selected experiment:

    bash workload-2/propagation/plot_experiment.sh 5

Replace 5 with the experiment ID.

Viewer: Propagation Experiments

## 2. Computational Resolution

Run the 1x, 2x and 4x resolution comparison (example):

    sbatch --export=ALL,MIST_ENV=open,MIST_SOURCE=C --array=1,2,4 workload-2/propagation/run_resolution.sh

After completion:

    bash workload-2/propagation/plot_resolution.sh open C

Replace open and C with your selected environment and source.

Viewer: Computational Resolution

## 3. Custom Experiments — REQUIRED

Edit:

    workload-2/propagation/custom_experiments.csv

CSV format:

    id,environment,source,resolution,pulse_width
    1,open,B,2,12

The example demonstrates syntax, not a recommended configuration.

Allowed values:

    id            Unique non-negative integer
    environment   open, building, ridge
    source        A, B, C
    resolution    1, 2, 4
    pulse_width   8, 12, 16

Submit your custom experiment (example ID):

    sbatch --array=1 workload-2/propagation/run_custom.sh

Replace 1 with your custom experiment ID.

Plots and archive comparisons are generated automatically.

Viewer: Your Custom Experiments

IMPORTANT: Use a new ID for each experiment.
Reusing an ID may overwrite earlier results.

## 4. Check Job Status

Running jobs:

    squeue -u "$USER"

Completed jobs:

    sacct -u "$USER" --format=JobID,JobName,State,ExitCode

## 5. Evidence Board

Follow the four evidence items in your printed Workload 2B briefing.

Include relevant configurations, numerical results and one or two useful plots.

Remember: Lower NRMSE indicates a closer numerical match,
not proof of physical origin.

---

THIS IS NOT A RACE. Investigate carefully.

MIST Control
