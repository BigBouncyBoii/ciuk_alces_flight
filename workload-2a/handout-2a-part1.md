# Workload 2A — Part 1: The Case of the Mysterious Signal (Printed Handout)

Transcribed from the 7-page scan (`AC04F1F4973D449FD2DC04D2F0E0D0BC_2A_part1.pdf`). Headings give the PDF page number and printed page labels are retained, including “SIG- 1 - 1 of 6” on page 1 and “SIG 1 - 7 of 6” on page 7 (scanned rotated 90° clockwise). Page 1 carries the MIST masthead (“Moosebird Institute of Supercomputing Technology”), continuation pages carry the Alces Flight logo, all pages carry the `SIG-1` badge, and all pages carry the notice “©2026 ConcertIM Limited. All rights reserved.” Code blocks in the printed handout include a literal `None` header label from the organiser’s exporter; omitted from fenced code blocks below.

## Page 1 — Workload 2A, Part 1: The Case of the Mysterious Signal

*SIG- 1 - 1 of 6*

**Time:** 35–45 minutes (maximum 60 minutes elapsed) | **Available marks:** 18

### Incoming message from MIST Control

**JINKIES!** The recovered observation contains some unusual activity. The workload evidence points to a faint signal hidden somewhere in the spectrogram you just built. Can you find it?

What is a spectrogram?

A spectrogram shows signal intensity across time and frequency. Signals can be narrow-band or wide-band, isolated or crowded together. Brighter regions indicate stronger activity, but our signal is faint and could easily be buried among other signals, or hard to distinguish from background noise.

Look for subtle patterns and recurring activity. Do not expect a perfectly defined signal; different detection methods and thresholds may reveal different candidates.

Investigate the evidence manually, then use C++ and HPC to search for activity that might otherwise be missed.

**Work as a team. Record your evidence. This is NOT a race.**

---

### 1. Render the observation

```sh
cd /users/miststudent/research

/users/miststudent/research/.venv/bin/python workload-2/signal/render_recovered_observation.py
```

Look for **Recovered Observation** in the MIST viewer (1400–1425.6 MHz, 600 seconds).

**Record:** What looks unusual, repeated or localised?

## Page 2 — Investigate manually & Complete the C++ detector

*SIG 1 - 2 of 6*

### 2. Investigate manually

Choose an interesting **0.5 MHz** frequency region:

```sh
/users/miststudent/research/.venv/bin/python workload-2/signal/investigate_region.py manual01 MIN_MHZ MAX_MHZ
```

For example: `1406.500 1407.000`

Examine the resulting spectrogram under **Your Signal Investigations** - if you have run the job correctly, an output should pop up in your viewer after 30-60 seconds. You can go ahead and submit additional 0.5Mhz regions to investigate further.

Consider whether the features appear structured, repeated or distinguishable from noise and interference. Brightness alone does not establish significance.

**Record:** What caught your attention? How practical would it be to inspect the entire observation manually?

**Answer:** We'd be here a while! We need a scanning and ranking system. We've given you a C++ template to get started.

### 3. Complete the C++ detector

Navigate to the signal investigation directory:

```sh
cd /users/miststudent/research/workload-2/signal
```

Open `detect_candidates.cpp` and complete:

```cpp
bool local_peak = TODO_LOCAL_PEAK;

bool candidate = TODO_DETECTION_RULE;
```

A candidate must be a local peak compared with neighbouring time bins within the same frequency channel **and** meet the detection threshold.

Compile:

## Page 3 — Run the HPC frequency scan & Shortlist promising regions

*SIG 1 - 3 of 6*

```sh
bash build_detector.sh
```

**Checkpoint:** `PASS: Student detector compiled and installed`

### 4. Run the HPC frequency scan

From your research directory:

```sh
cd /users/miststudent/research

bash workload-2/signal/submit_experiment.sh investigation01
```

Slurm distributes the observation across eight independent frequency bands - use the `squeue` command to view your jobs.

Record your job ID and check completion:

```sh
sacct -j JOB_ID --format=JobID,JobName,State,ExitCode
```

Confirm all eight array tasks completed successfully.

### 5. Shortlist promising regions

Rank the detected activity:

```sh
/users/miststudent/research/.venv/bin/python workload-2/signal/rank_regions.py workload-2/signal/results/experiments/investigation01
```

Inspect the leading results:

```sh
head -n 11 workload-2/signal/results/experiments/investigation01/ranked-regions.csv
```

## Page 4 — Compare four regions & Test for recurrence

*SIG 1 - 4 of 6*

**Select the four highest-ranked frequency regions.**

Generate an investigation spectrogram for each, replacing the frequency boundaries:

```sh
/users/miststudent/research/.venv/bin/python workload-2/signal/investigate_region.py investigation01 MIN_MHZ MAX_MHZ
```

Repeat for all four regions, then compare their spectrograms under **Your Signal Investigations**.

**Record:** Which regions look most promising? Do they agree with your manual investigation? Could the highest-ranked result be misleading?

### 6. Test for recurrence

Could the candidate events follow a repeating schedule, or might the apparent pattern be coincidental?

Test your **four shortlisted regions** for recurrence.

Replace `EXPERIMENT/FREQUENCY-RANGE` with your investigation directory and frequency range.

For example: `investigation01/1406.500-1407.000`

Submit the recurrence investigation:

```sh
bash workload-2/signal/submit_recurrence.sh EXPERIMENT/FREQUENCY-RANGE
```

Check the Slurm job ID using `sacct`. Once all eight tasks have completed, render the results:

```sh
/users/miststudent/research/.venv/bin/python workload-2/signal/render_recurrence.py EXPERIMENT/FREQUENCY-RANGE
```

Repeat for your other three shortlisted regions.

Examine the recurrence comparisons under **Your Signal Investigations** in the MIST viewer.

## Page 5 — Identify your recurrence hypothesis & Understanding your results

*SIG 1 - 5 of 6*

Dashed lines show predicted event times; circles show candidate detections.

Each region produces three leading recurrence hypotheses. Compare their periods, scores and visual evidence.

### Identify your recurrence hypothesis

To use a recurrence hypothesis in Part 2, you need its task number and candidate rank.

Record the period and phase of your chosen hypothesis. Search the recurrence results using these values.

For example, for a period of 52.5000 seconds and a phase of 18.0000 seconds:

```sh
grep -n ',52.5000,18.0000,' workload-2/signal/results/recurrence/EXPERIMENT/FREQUENCY-RANGE/task-*.csv
```

Replace the period, phase and investigation path with your own values.

The result identifies the task filename, line number and candidate data.

- **Task number:** The number in the filename (0–7).
- **Candidate rank:** The line number minus one, because the first line contains the column headings.

For example, a result on line 13 of `task-5.csv` identifies task 5, candidate rank 12.

Record both numbers alongside your chosen hypothesis. You will need them for your historical comparison in Part 2.

These example values are illustrative only. Use the results from your own investigation.

### Understanding your results

The ranking score helps you decide which frequency regions deserve further investigation. It is not a confidence percentage or a probability that a signal is genuine.

A high score may reflect strong detections, repeated activity or other features used by the ranking algorithm. Compare the number of detections, active seconds, episodes and peak scores. Different combinations may suggest different types of activity. Select a region because you can explain why it interests you, not simply because it ranks first.

**Build your confidence by testing your hypothesis against additional evidence**, including recurrence analysis and historical comparisons.

A high ranking score is a starting point, not a scientific conclusion.

## Page 6 — Historical archive & Evidence Board

*SIG 1 - 6 of 6*

**Record:** Which of your four regions provides the most credible recurrence hypothesis, if any? What supports it? Which alternatives appear weaker, and what remains unexplained?

If time is running short, prioritise comparing the results you have rather than starting additional investigations.

**Remember:** A high recurrence score is not proof of periodicity. An inconclusive result is a valid scientific finding.

---

### 7. The historical archive — another piece of evidence!

**ZOINKS!** MIST Control has recovered a partial timing record from an earlier investigation.

It contains eight historical measurements, but no frequency information and no confirmed explanation. Can your most credible recurrence hypothesis account for some of these earlier observations?

You'll need to complete another C++ program to investigate.

#### Open Part 2: Historical Archive Comparison

Use your printed Workload 2A — Part 2 Technical Field Guide. A digital reference is also available at:

```text
workload-2/signal/PART-2.md
```

Part 2 explains how to complete, compile and run your comparison program, interpret the results and examine the Historical Timing Comparison panel in the viewer.

The archived measurements are available in:

```text
workload-2/signal/archive/historical-timing-record.csv
```

**Remember:** Historical agreement can support a hypothesis, but it does not establish where the signal originated or what caused it.

### 8. Add to the Evidence Board

## Page 7 — Evidence Board note & Final word from MIST Control

*SIG 1 - 7 of 6*

Use your historical comparison to complete item 4 of your Workload 2A evidence board. You don't need a separate submission for Part 2.

---

### A final word from MIST Control

An unusual pattern is a clue, not a conclusion. Test your ideas, compare alternatives, question your assumptions and follow the evidence.

**Those meddling students who document their methods are the hardest ones to fool!**
