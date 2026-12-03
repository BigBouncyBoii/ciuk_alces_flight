# MIST Site 03 — Workload 2A
## Part 2: Historical Archive Comparison

**Mission:** Compare your recurrence hypothesis against eight historical timing measurements recovered by MIST Control.

### 1. Examine the archive

Historical measurements:

`workload-2/signal/archive/historical-timing-record.csv`

Each measurement has a ±3-second uncertainty window. For example, an event at 120.4 seconds can match a prediction between 117.4 and 123.4 seconds.

### 2. Complete the C++ program

From the signal directory, open `compare_archive.cpp` and complete three TODOs:

1. **Predictions:** Generate event times from your selected period and phase over 0–600 seconds.
2. **Matching:** Match predictions to historical measurements within their uncertainty windows. Each event can be matched only once.
3. **Statistics:** Calculate archive coverage, prediction precision and mean absolute timing error. Handle zero denominators safely.

Set `implementation_complete` to `true`.

### 3. Compile

From `/users/miststudent/research`:

    bash workload-2/signal/build_archive_comparison.sh

### 4. Run the comparison

Use your selected investigation, Slurm task (0–7) and candidate rank (1–50):

    bash workload-2/signal/run_archive_comparison.sh EXPERIMENT/FREQUENCY-RANGE TASK_ID RANK

Example:

    bash workload-2/signal/run_archive_comparison.sh investigation01/1406.500-1407.000 3 18

### 5. Review the results

Open **Historical Timing Comparison** in the MIST viewer.

Use the reported coverage, precision, timing error and comparison graph to assess your hypothesis.

A partial match or zero matches are both valid findings. A low timing error based on very few matches is not necessarily convincing evidence.

### 6. Evidence Board

Use your results to complete **item 4 — Historical Comparison** of your Workload 2A evidence board.

No separate Part 2 submission is required.

---

**A historical match is evidence, not proof.**

*This is NOT a race.*

MIST Control
