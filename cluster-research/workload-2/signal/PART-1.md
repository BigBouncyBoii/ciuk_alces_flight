# MIST Site 03 — Workload 2A

## Part 1: The Case of the Mysterious Signal

**Time:** 35–45 minutes for Workload 2A, including Part 2.

**Mission:** Investigate unusual radio activity using manual analysis and HPC to identify and test promising signals.

Start in `/users/miststudent/research`.

### 1. Examine the observation

Run:

    /users/miststudent/research/.venv/bin/python workload-2/signal/render_recovered_observation.py

Open **Recovered Observation** in the MIST viewer.

Look for unusual activity across 1400–1425.6 MHz.

### 2. Try a manual investigation

Choose an interesting 0.5 MHz frequency region:

    /users/miststudent/research/.venv/bin/python workload-2/signal/investigate_region.py manual01 MIN_MHZ MAX_MHZ

Replace `MIN_MHZ` and `MAX_MHZ` with your chosen limits.

Examine the result under **Your Signal Investigations**.

Could you realistically investigate the entire observation this way?

### 3. Build your detector

Open `workload-2/signal/detect_candidates.cpp` and complete:

    bool local_peak = TODO_LOCAL_PEAK;
    bool candidate = TODO_DETECTION_RULE;

A candidate must be a local peak that meets the detection threshold.

Compile:

    bash workload-2/signal/build_detector.sh

### 4. Search with HPC

Submit an eight-band parallel scan:

    bash workload-2/signal/submit_experiment.sh investigation01

Record the Slurm job ID and check completion:

    sacct -j JOB_ID --format=JobID,JobName,State,ExitCode

Replace `JOB_ID` with your job number. Wait until all eight tasks complete.

Rank the results:

    /users/miststudent/research/.venv/bin/python workload-2/signal/rank_regions.py workload-2/signal/results/experiments/investigation01

View the shortlist:

    head -n 11 workload-2/signal/results/experiments/investigation01/ranked-regions.csv

Choose a promising region and investigate it:

    /users/miststudent/research/.venv/bin/python workload-2/signal/investigate_region.py investigation01 MIN_MHZ MAX_MHZ

Examine the results in the viewer.

### 5. Test for recurrence

Choose a shortlisted region and submit:

    bash workload-2/signal/submit_recurrence.sh EXPERIMENT/FREQUENCY-RANGE

Replace `EXPERIMENT/FREQUENCY-RANGE` with the investigation identifier shown in your results.

Check the Slurm job with `sacct`.

Once all eight tasks complete, render:

    /users/miststudent/research/.venv/bin/python workload-2/signal/render_recurrence.py EXPERIMENT/FREQUENCY-RANGE

Examine the predicted events and candidate detections under **Your Signal Investigations**.

Does the evidence support recurrence? What remains uncertain?

### 6. Continue to the historical archive

MIST Control has recovered eight historical timing measurements.

**Open `PART-2.md`** to compare your investigation with the historical record.

Record your findings, frequencies, job IDs and useful plots on your team's evidence board.

---

**JINKIES! A pattern is a clue, not a conclusion.**

This is NOT a race. Follow the evidence.

MIST Control
