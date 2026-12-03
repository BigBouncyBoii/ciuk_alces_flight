# Workload 2A — Part 2: The Historical Archive Comparison (Printed Handout)

Transcribed from the 6-page scan (`AC36A0344A1FA647F39D9151C22A96B8_2A_pt_2.pdf`). Headings give the PDF page number and printed page numbers (`1`–`6`) are retained. Page 1 carries the MIST masthead (“Moosebird Institute of Supercomputing Technology”), continuation pages carry the Alces Flight logo, and all pages carry the notice “©2026 ConcertIM Limited. All rights reserved.” Code blocks in the printed handout include a literal `None` header label from the organiser’s exporter; omitted from fenced code blocks below.

## Page 1 — Workload 2A, Part 2: The Historical Archive Comparison

*Page 1*

Time: Included within Workload 2A

### Incoming message from MIST Control

**WOWSERS! Another piece of evidence has surfaced!**

MIST Control has recovered a partial timing record from an earlier investigation. It contains eight historical measurements, each with an associated timing uncertainty.

You've already investigated the recovered observation and identified possible recurring activity. Now let's see how credible your recurrence hypothesis is when compared with the historical record.

**Your challenge:** Build a C++ program to compare your predicted events with the archived measurements.

### Choosing a recurrence hypothesis

Before comparing against the historical archive, review the recurrence results from your four shortlisted regions.

As a team, identify the hypothesis with the highest recurrence score. This is a useful starting point for your historical comparison, but it is not necessarily the most credible explanation.

Record its:

- Frequency region
- Period
- Phase
- Recurrence score

Use this hypothesis for your initial comparison. If the historical evidence suggests that another candidate deserves attention, you can investigate that alternative too.

**Remember:** A high recurrence score is not proof of periodicity, and agreement with historical measurements does not establish the signal's physical origin.

---

## Page 2 — Examine the historical record & Complete your C++ comparison program

*Page 2*

### 1. Examine the historical record

The archive is located at:

`workload-2/signal/archive/historical-timing-record.csv`

It contains three columns:

| Column | Meaning |
|---|---|
| `record_id` | Historical measurement identifier |
| `time_seconds` | Recorded event time |
| `uncertainty_seconds` | Timing uncertainty |

There are eight measurements, each with an uncertainty of ±3 seconds.

A measurement recorded at 120.4 seconds can therefore match a predicted event between 117.4 and 123.4 seconds.

### 2. Complete your C++ comparison program

Navigate to the signal investigation directory:

```sh
cd /users/miststudent/research/workload-2/signal
```

Open `compare_archive.cpp` and complete the three TODO sections.

#### TODO 1 — Generate predictions

Generate predicted event times between 0 and 600 seconds using your selected period and phase:

`phase, phase + period, phase + 2 × period, ...`

#### TODO 2 — Match events

Compare predicted events with historical measurements.

- A match must fall within the measurement's uncertainty.
- Each archived measurement can be matched only once.
- Each prediction can be matched only once.

## Page 3 — Calculate statistics, Compile & Run your comparison

*Page 3*

#### TODO 3 — Calculate statistics

Calculate:

| Statistic | Calculation |
|---|---|
| Archive coverage | Matched measurements ÷ total archived measurements |
| Prediction precision | Matched predictions ÷ total predicted events |
| Mean absolute timing error | Total absolute timing error ÷ number of matches |

Handle zero denominators safely.

The supplied program already handles archive loading, input validation and CSV output.

**Checkpoint:** Complete all three TODOs and change `implementation_complete` to `true`.

### 3. Compile your program

From your research directory:

```sh
cd /users/miststudent/research
bash workload-2/signal/build_archive_comparison.sh
```

Resolve any compilation errors before continuing.

### 4. Run your comparison

Choose a recurrence hypothesis from your completed Slurm results.

You need:

- Your investigation directory and frequency region.
- The Slurm task number (0–7).
- The candidate rank (1–50).

#### Identify your recurrence hypothesis

Record the **period** and **phase** of your chosen hypothesis. Search the recurrence results using these values.

For example, for a period of 52.5000 seconds and a phase of 18.0000 seconds:

## Page 4 — Identify your recurrence hypothesis & Run your historical comparison

*Page 4*

```sh
grep -n ',52.5000,18.0000,' workload-2/signal/results/recurrence/EXPERIMENT/FREQUENCY-RANGE/task-*.csv
```

Replace the period, phase and investigation path with your own values.

The result identifies the **task filename, line number and candidate data**.

- **Task number:** The number in the filename (0–7).
- **Candidate rank:** The line number minus one, because the first line contains the column headings.

For example, a result on line 13 of `task-5.csv` identifies task 5, candidate rank 12.

Record both numbers alongside your chosen hypothesis. If multiple results appear, use the recurrence score to identify the corresponding candidate.

#### Run your historical comparison

```sh
bash workload-2/signal/run_archive_comparison.sh EXPERIMENT/FREQUENCY-RANGE TASK_ID RANK
```

For example:

```sh
bash workload-2/signal/run_archive_comparison.sh investigation01/1413.500-1414.000 5 12
```

In this example, `5` identifies Slurm recurrence task 5 and `12` identifies candidate rank 12 within that task.

These example values are illustrative only. Replace the investigation directory, frequency range, task number and candidate rank with those associated with your chosen recurrence hypothesis.

Your C++ program compares the selected hypothesis against the historical archive and saves the results under:

```text
workload-2/signal/results/archive-comparisons/EXPERIMENT/FREQUENCY-RANGE/
```

## Page 5 — Examine the visualisation, Interpret your findings & Evidence Board

*Page 5*

You can repeat this with other hypotheses to explore how their results differ.

### 5. Examine the visualisation

Open **Historical Timing Comparison** in the MIST viewer.

The panel displays:

- Historical measurements and their uncertainty windows.
- Predicted recurrence events.
- Archive coverage.
- Prediction precision.
- Mean absolute timing error.

Use the graph and statistics together to assess your hypothesis.

### 6. Interpret your findings

**JINKIES!** What does the evidence actually tell you?

Consider:

- How many historical measurements agree with your predictions?
- How many predicted events find a historical match?
- How closely do the matched timings agree?
- What remains unexplained?
- Could another recurrence hypothesis produce similar results?

A partial match can provide useful evidence. A zero-match result is also valid and may challenge your hypothesis.

A small timing error based on only one or two matches does not necessarily indicate a strong hypothesis.

**No predetermined winning frequency or recurrence pattern exists.** Your task is to assess the credibility of the hypothesis you investigated, not to find an organiser-preferred answer.

### 7. Add to the Evidence Board

Bring together your findings from **Parts 1 and 2**.

Here are some examples of what you can include:

1. **Initial observation:** What first caught your attention?
2. **HPC investigation:** Which frequency regions did you shortlist, and why?
3. **Recurrence:** What pattern did you investigate, and what did you find?
4. **Historical comparison:** Did the historical measurements support or challenge your hypothesis?

## Page 6 — Evidence Board conclusion & Final word from MIST Control

*Page 6*

5. **Conclusion:** What does your evidence suggest, and what remains uncertain?

Include **relevant frequencies and one or two useful plots** to support your conclusions.

You don't need to document every experiment. Focus on your strongest evidence.

**Remember: a good investigation doesn't have to produce a definitive answer.**

---

### A final word from MIST Control

**ZOINKS!** A historical match is evidence, not proof. A missing match is evidence too.

Question your assumptions, explain your results and follow the evidence.

**This is NOT a race!**
