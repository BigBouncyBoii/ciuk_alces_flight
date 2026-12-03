# Workload 2A: The Case of the Mysterious Signal (summary)

**Technical checkpoints: PASS (18/18 automated scoring files verified).**
**Part 2 (Historical Timing Comparison): COMPLETE** across all four shortlisted frequency regions and competing harmonic hypotheses.

All required outputs reside under `/users/miststudent/research/workload-2/signal/results/experiments/investigation01/` on `10.0.0.11`, with non-binary copies of code, CSVs, logs and plots archived in this folder (`.f32` band files are excluded due to size: 8 × 118 MiB).

---

## 1. Automated Technical Completion Verification (18 pts)

| Requirement (`TECHNICAL-COMPLETION.md`) | Path on cluster (`/users/miststudent/research/...`) | Status | Details |
| --- | --- | --- | --- |
| Detector built marker | `workload-2/signal/bin/.student-detector-built` | PASS | Compiled `detect_candidates.cpp` via `build_detector.sh` (`g++ -std=c++17 -O2 -Wall -Wextra`, 0 warnings) |
| Experiment parameters | `workload-2/signal/results/experiments/investigation01/parameters.txt` | PASS | `experiment=investigation01`, `time_window=9`, `frequency_window=11`, `threshold=4.5`, `bands=8` |
| Processed 8-band data | `workload-2/signal/results/experiments/investigation01/band-{0..7}.f32` | PASS | All 8 files present, 122,880,000 bytes (118 MiB) each |
| Candidate catalogues | `workload-2/signal/results/experiments/investigation01/candidates-band-{0..7}.csv` | PASS | 13,952 total candidate cells across 8 bands (Slurm Job **21**, tasks `21_0..21_7`, all `COMPLETED`, ExitCode `0:0`, empty `.err`) |
| Ranked frequency regions | `workload-2/signal/results/experiments/investigation01/ranked-regions.csv` | PASS | 50 regions (0.5 MHz bins, 1400.0–1425.0 MHz) ranked via `.venv/bin/python rank_regions.py` |

Local copies: [parameters.txt](results/parameters.txt), [ranked-regions.csv](results/ranked-regions.csv), [candidates-band-0..7.csv](results/), [Job 21 logs](logs/).

---

## 2. What We Built (C++ Completions)

Untouched starter files were backed up on the cluster to `/users/miststudent/backups-2a/{detect_candidates,compare_archive}.cpp.orig` before editing.

| Program | Completed logic | Build command & check |
| --- | --- | --- |
| [detect_candidates.cpp](code/detect_candidates.cpp) | `bool local_peak = (bins[b] > bins[b - 1]) && (bins[b] > bins[b + 1]);` (strict local maximum vs immediate neighbouring 1-second time bins in the same frequency channel) and `bool candidate = local_peak && (score >= threshold);` | `bash build_detector.sh` → `PASS: Student detector compiled and installed` |
| [compare_archive.cpp](code/compare_archive.cpp) | **TODO 1:** generate `predicted` times `t = phase, phase + period, ... <= duration` (600 s) using the clock-aligned `phase` returned by `historical_phase()` (not `observation_phase`). **TODO 2:** 1-to-1 nearest-unused matching between `archive` records and `predicted` events within `record.uncertainty` (±3.0 s), matching `historical_phase()`. **TODO 3:** zero-safe `match_fraction` (`matched / archive.size()`), `prediction_precision` (`matched / predicted.size()`), and `mean_error` (`total_error / matched`). Flipped `implementation_complete = true`. | `bash build_archive_comparison.sh` → `PASS: Student archive comparison compiled` |

---

## 3. Slurm Job Ledger

All 7 Slurm array jobs (56 array tasks total) completed cleanly with `ExitCode = 0:0` and empty stderr logs.

| Job ID | Array | Job name | Purpose / Target | Nodes | Elapsed | Status |
| ---: | --- | --- | --- | --- | --- | --- |
| **21** | `0-7` | `mist-signal-v3` | 8-band processing (`TW=9, FW=11`) + candidate detection (`threshold=4.5`) for `investigation01` | `node01`, `node02` | 2–3 s | `COMPLETED (0:0)` |
| **42** | `0-7` | `mist-recurrence` | Recurrence period scan (20–155 s, 0.25 s step) on Rank #1 `investigation01/1409.000-1409.500` | `node01`, `node02` | 0–1 s | `COMPLETED (0:0)` |
| **43** | `0-7` | `mist-recurrence` | Recurrence period scan on Rank #2 `investigation01/1417.500-1418.000` | `node01`, `node03` | 0–3 s | `COMPLETED (0:0)` |
| **44** | `0-7` | `mist-recurrence` | Recurrence period scan on Rank #3 `investigation01/1415.000-1415.500` | `node01`, `node02` | 0–1 s | `COMPLETED (0:0)` |
| **45** | `0-7` | `mist-drift` | Distributed drift trajectory search across all 8 bands (`investigation01`) | `node01`–`node03` | 0–1 s | `COMPLETED (0:0)` |
| **74** | `0-7` | `mist-recurrence` | Recurrence period scan on Rank #4 `investigation01/1412.000-1412.500` | `node01`, `node02` | 0–1 s | `COMPLETED (0:0)` |
| **82** | `0-7` | `mist-recurrence` | Follow-up recurrence scan on centred window `investigation01/1409.250-1409.750` | `node01`, `node02` | 0–1 s | `COMPLETED (0:0)` |

---

## 4. Part 1 Findings (Handout Prompts Answered)

### Step 1 — Initial observation (`OBS-2021-0317-B`, 1400–1425.6 MHz, 600 s)

> **Record:** *What looks unusual, repeated or localised?*

Rendering `OBS-2021-0317-B.f32` (`render_recovered_observation.py` → [OBS-2021-0317-B.png](plots/OBS-2021-0317-B.png)) and the 8-band processed overview ([processed-spectrogram.png](plots/processed-spectrogram.png)) reveals three distinct classes of activity:

1. **Six bright, sweeping broadband/chirped arcs** spanning 10–20 MHz each across 600 s:
   - Arc 1: `t ≈ 32–98 s`, sweeping up `~1401.7 → 1413.5 MHz`
   - Arc 2: `t ≈ 96–175 s`, sweeping down `~1422.8 → 1403.5 MHz`
   - Arc 3: `t ≈ 170–272 s`, U-shaped arc bottoming at `~1409.5 MHz` (`t ≈ 180–198 s`) and sweeping up to `~1424.3 MHz`
   - Arc 4: `t ≈ 295–385 s`, sweeping down `~1418.2 → 1403.0 MHz`
   - Arc 5: `t ≈ 412–480 s`, sweeping down `~1425.3 → 1410.0 MHz`
   - Arc 6: `t ≈ 488–575 s`, sweeping up `~1410.4 → 1425.6 MHz`
2. **Scattered isolated short tilted bursts** across `1402–1422 MHz` with no obvious common frequency band.
3. **A faint, localised horizontal train of ~14 short bursts near `1409.0–1409.8 MHz`** stretching across the entire observation from `t ≈ 38 s` to `t ≈ 553 s` at roughly regular ~39 s intervals — far dimmer than the six sweeping arcs, and partially obscured where Arcs 1–4 cross or graze `1409.0–1409.8 MHz`.

*Continuity note from Workload 1:* The smooth 4-cycle power envelope observed across the flat file in Workload 1 ([`workload-1/SUMMARY.md`](../workload-1/SUMMARY.md)) is a **frequency-domain bandpass ripple** rather than a time-domain oscillation: across 64 frequency chunks (`4096` channels row-major), raw channel standard deviation oscillates between `0.796` and `1.268`, whereas across 60 time chunks it stays flat (`1.051–1.075`). This explains why background subtraction (`process_band`) and per-channel median/MAD normalisation are essential before thresholding.

![Recovered raw observation OBS-2021-0317-B](plots/OBS-2021-0317-B.png)
![Processed 8-band overview spectrogram](plots/processed-spectrogram.png)

### Step 2 — Manual investigation (`manual01/1409.000-1409.500`)

> **Record:** *What caught your attention? How practical would it be to inspect the entire observation manually?*

- Running `investigate_region.py manual01 1409.0 1409.5` on the raw reconstructed observation ([spectrogram](plots/manual01-1409.000-1409.500/spectrogram.png), [burst activity](plots/manual01-1409.000-1409.500/burst-activity.png)) shows both razor-thin vertical/steep sweep crossings (`t ≈ 82.3, 161.6, 325.8 s`, raw strength `1.53–3.00`) and weaker, slightly tilted ~4–6 s bursts (`t ≈ 41.6, 120.2, 234.6, 271.4, 317.2, 346.8, 390.3, 473.5, 506.5, 553.4 s`, raw strength `0.76–1.22`).
- **Practicality:** The observation spans `25.6 MHz` (`4,096` channels × `60,000` time samples = 245.76 million floats). At `0.5 MHz` per manual plot, inspecting the whole band without overlap requires **52 separate manual runs** (over 100 with 50% overlap to catch signals straddling bin boundaries, as indeed happened at `1409.5 MHz`), and raw noise depresses faint burst contrast by >2× compared to HPC-processed bands (`relative_strength` rises from `~0.9–1.2` in `manual01` to `~2.0–2.8` in `investigation01`). Brightness alone is misleading: the brightest pixels across the whole observation belong to the sweeping arcs (`peak_score = 21.376` at `1408.49 MHz, t = 329 s`), not the recurring `~1409.4 MHz` bursts.

### Steps 4–5 — HPC scan & shortlisting the top four regions (`investigation01`, Job 21)

Per-band candidate counts (13,952 total cells, threshold `4.5`): Band 0: 654, Band 1: 1,410, Band 2: 1,511, Band 3: 2,637, Band 4: 2,260, Band 5: 2,285, Band 6: 1,869, Band 7: 1,326.

Top 10 of 50 regions in [ranked-regions.csv](results/ranked-regions.csv) (bold = four shortlisted regions investigated in detail):

| Rank | Frequency region (MHz) | Detections | Active s | Episodes (gap > 5 s) | Peak score | Ranking score | Physical features seen in spectrogram |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | --- |
| **1** | **`1409.000–1409.500`** | **402** | **29** | **12** | **19.657** | **26.4165** | **Recurring train of narrowband bursts (~39 s / ~78 s cadence) PLUS crossings of Arcs 1, 2, 3 (bottom edge), 4 (`t = 326 s` produces peak `19.657`)** |
| **2** | **`1417.500–1418.000`** | **432** | **23** | **9** | **14.048** | **19.8400** | 6 steep sweeping-arc crossings + 3 scattered isolated tilted bursts; no consistent cadence |
| **3** | **`1415.000–1415.500`** | **389** | **22** | **8** | **15.376** | **19.2613** | 5 steep sweeping-arc crossings + 2–3 isolated bursts (including one bright blob at `t ≈ 228 s`) |
| **4** | **`1412.000–1412.500`** | **401** | **20** | **6** | **13.733** | **15.9370** | 5 steep sweeping-arc crossings + 2 isolated bursts (`t ≈ 455 s, 580 s`) |
| 5 | `1411.000–1411.500` | 381 | 19 | 6 | 12.924 | 15.3522 | Sweeping-arc crossings |
| 6 | `1415.500–1416.000` | 376 | 16 | 6 | 15.092 | 15.3174 | Sweeping-arc crossings + isolated burst |
| 7 | `1413.000–1413.500` | 343 | 16 | 6 | 14.059 | 14.9515 | Sweeping-arc crossings + isolated burst |
| 8 | `1420.000–1420.500` | 341 | 14 | 6 | 15.754 | 14.8530 | Sweeping-arc crossings + isolated dot |
| 9 | `1412.500–1413.000` | 351 | 16 | 6 | 13.754 | 14.8387 | Sweeping-arc crossings |
| 10 | `1416.000–1416.500` | 338 | 16 | 6 | 12.852 | 14.4909 | Sweeping-arc crossings |
| *(16)* | *`1409.500–1410.000`* | *525* | *19* | *5* | *11.612* | *13.6049* | *Upper half of the `~1409.4 MHz` burst train (incl. `t ≈ 435 s`), heavily contaminated by the base of Arc 3 (`t ≈ 170–205 s`)* |

> **Record:** *Which regions look most promising? Do they agree with your manual investigation? Could the highest-ranked result be misleading?*

- **Most promising:** `1409.000–1409.500 MHz` stands cleanly apart not just because it ranks #1 (`26.4165`), but because its **12 distinct episodes across 29 active seconds** visually correspond to a sustained train of short bursts spanning the full 600 s window — agreeing with our visual inspection of `OBS-2021-0317-B.png` and `manual01`.
- **Why ranking score can mislead:** Notice that `1417.500–1418.000 MHz` actually has **more raw detections (`432`)** than `1409.000–1409.500` (`402`), and `1409.500–1410.000 MHz` has **525 detections** (rank #16) because Arc 3 sits horizontally across it for ~25 seconds! Meanwhile, `1409.000–1409.500`'s `peak_score` of `19.657` comes from **Arc 4 crossing at `t = 327 s` (`1409.00 MHz`)**, NOT from the recurring bursts themselves (whose peak cell scores are `4.5–10.0`). Even the #1 region's ranking score is partially inflated by interfering sweeps, and Regions #2–#4 (`6–9` episodes) are **entirely** composed of broadband sweep crossings plus 1–3 unrelated isolated bursts.
- **Grid-boundary effect discovered:** Inspecting the zoomed spectrogram of `1409.000–1409.500` ([spectrogram](plots/1409.000-1409.500/spectrogram.png)) revealed that the burst train is centred around **`~1409.4 MHz`** (`1409.0–1409.8 MHz`), so the fixed `0.5 MHz` grid boundary at `1409.5 MHz` clips the upper part of several bursts (especially `t ≈ 435.6 s`, whose strength jumps from `0.644` in `1409.0–1409.5` to `2.101` in our centred follow-up window [`1409.250–1409.750`](plots/1409.250-1409.750/spectrogram.png)).
- **Independent drift-search corroboration (Job 45):** Running `submit_drift_search.sh` + `reduce_drift.py` + `extract_events.py` + `analyse_recurrence.py` (`44` grouped drift events across the full band; [event-timeline.png](plots/event-timeline.png), [recurrence-summary.csv](results/recurrence-summary.csv)) independently singles out `1409.50 MHz` (`1409.25–1409.75 MHz` bin) as the only band with dense repeating events (**8 events**, median interval `47.5 s`, vs at most 3 events in any other 0.5 MHz bin).

![Zoomed spectrogram of Rank #1 region 1409.000-1409.500 MHz](plots/1409.000-1409.500/spectrogram.png)
![Follow-up centred spectrogram 1409.250-1409.750 MHz](plots/1409.250-1409.750/spectrogram.png)

### Step 6 — Recurrence analysis across all four shortlisted regions (Jobs 42, 43, 44, 74 + follow-up Job 82)

Each shortlisted region was searched over periods `20–155 s` (`0.25 s` step, `0.5 s` phase step, `±3.0 s` tolerance, `relative_strength ≥ 0.5`). Top three distinct leading hypotheses per region (`render_recurrence.py`):

| Region (Slurm Job) | Leading #1 (`Period / Phase / Score / Task,Rank`) | Leading #2 | Leading #3 | Visual assessment of recurrence |
| --- | --- | --- | --- | --- |
| **`1409.000–1409.500`** (Job 42) | **`78.00 s` / `77.00 s` / `0.4118`** (`matched 7/7`, **Task 3, Rank 1**) | **`39.25 s` / `35.50 s` / `0.3738`** (`12/15`, **Task 1, Rank 1**); *also `39.00 s` / `0.50 s` / `0.3628` (`12/16`, **Task 1, Rank 2**)* | `58.50 s` / `36.50 s` / `0.3162` (`6/10`, **Task 2, Rank 1**) | **Credible harmonic family (`~39 s` & `~78 s`).** Dashed predictions align with real strong bursts (`strength 1.9–4.0`), not noise. |
| `1417.500–1418.000` (Job 43) | `56.25 s` / `5.50 s` / `0.3516` (`9/11`, Task 2, Rank 1) | `78.50 s` / `6.00 s` / `0.3111` (`7/8`, Task 3, Rank 1) | `88.75 s` / `68.50 s` / `0.2791` (`6/6`, Task 4, Rank 3) | **Not credible (noise-floor artefact).** Real orange spikes are 6 arc crossings + 3 random blobs; dashed lines mostly match `~0.5–0.6` noise dots. |
| `1415.000–1415.500` (Job 44) | `57.50 s` / `6.50 s` / `0.3520` (`9/11`, Task 2, Rank 1) | `75.00 s` / `11.00 s` / `0.3043` (`7/8`, Task 3, Rank 1) | `46.25 s` / `16.50 s` / `0.3023` (`10/13`, Task 1, Rank 4) | **Not credible (noise-floor artefact).** Predictions hit empty-region noise dots (`0.5–0.6`) and miss most arc crossings. |
| `1412.000–1412.500` (Job 74) | `69.25 s` / `13.50 s` / `0.3830` (`9/9`, Task 2, Rank 1) | `56.50 s` / `20.50 s` / `0.3459` (`9/11`, Task 2, Rank 10) | `45.25 s` / `42.50 s` / `0.3253` (`11/13`, Task 1, Rank 1) | **Not credible (noise-floor artefact).** Despite `0.3830` score (`9/9`), only 2 of 9 predictions hit real spikes; 7 hit `~0.5–0.6` noise dots. |
| *Follow-up `1409.250–1409.750`* (Job 82) | *`79.75 s` / `79.50 s` / `0.3636` (`6/7`, Task 3, Rank 1)* | *`40.00 s` / `38.50 s` / `0.3577` (`11/15`, Task 1, Rank 1)* | *`117.25 s` / `82.50 s` / `0.3226` (`5/5`, Task 5, Rank 1)* | *Independently recovers the same `~39–40 s` / `~78–80 s` / `~117 s` harmonic family (1×, 2×, 3×) despite stronger Arc 3 contamination.* |

> **Record:** *Which of your four regions provides the most credible recurrence hypothesis, if any? What supports it? Which alternatives appear weaker, and what remains unexplained?*

- **Most credible region:** **`1409.000–1409.500 MHz`** is the only shortlisted region with genuinely recurring narrowband bursts above the noise floor.
- **Why Regions #2–#4 are weaker despite scores of `0.35–0.38`:** Inspection of `recurrence_search.cpp` (line 464) shows it retains every candidate event with `relative_strength >= 0.5`. In quiet regions (`1412.0–1412.5`, `1415.0–1415.5`, `1417.5–1418.0`), the background noise peaks sit at `0.50–0.65`, creating ~35–40 noise-floor dots across 600 s that accidentally fall within `±3 s` of arbitrary grids (e.g., `69.25 s` in `1412.0–1412.5` scores `0.3830` with `9/9` matches while hitting only 2 real spikes!). By contrast, in `1409.000–1409.500`, the baseline sits below `0.5`, so matches reflect genuine `2.0–4.0` bursts.
- **Crucial algorithmic caveat on `78.00 s` vs `39.00 / 39.25 s`:** `recurrence_search.cpp` applies an explicit short-period penalty (`score *= min(1.0, period / 60.0)`). For `1409.000–1409.500` (`27` events `≥ 0.5`), **`P = 78.00 s`** (`7/7` matched) has raw F1 `= 0.4118` and factor `1.0` → **`0.4118`**. **`P = 39.25 s`** (`12/15` matched) has **higher raw F1 `= 0.5714`**, penalised by `39.25 / 60 = 0.654` → `0.3738` (and **`P = 39.00 s`**, `12/16` matched, raw F1 `= 0.5581 × 0.650 = 0.3628`).
- **What remains unexplained in Part 1:** (a) Individual bursts exhibit `±2–5 s` timing jitter and slight alternating frequency drifts (`~±0.025–0.05 MHz/s`), plus ~3–4 s internal sub-pulse striping; (b) `P = 78.00 s` matches 7/7 even-cycle bursts cleanly but leaves ~6–7 intermediate odd-cycle bursts (`41.6, 120.2, 271.4, 346.8, 435.6, 506.4 s`) unexplained; (c) Arcs 1–4 overlap the band at `t ≈ 82, 161, 175–198, 326 s`, confounding exact burst arrival times during those cycles.

![Recurrence hypothesis comparison for 1409.000-1409.500 MHz](plots/1409.000-1409.500/recurrence-comparison.png)

---

## 5. Part 2 Findings — Historical Timing Comparison

The historical record ([historical-timing-record.csv](results/historical-timing-record.csv)) contains 8 measurements (`±3.0 s` each, no frequency metadata):

| Record ID | Time (s) | Uncertainty | Interval from previous (`Δt`) | Match under `P = 78.00 s` (`φ = 4.10 s`) | Match under `P = 39.00 s` (`φ = 4.10 s`) |
| --- | ---: | ---: | ---: | --- | --- |
| `MIST-01` | 43.2 | ±3.0 s | — | **MISS** (nearest `82.10 s`, `+38.90 s` — exact half-period off!) | **MATCH** (`43.10 s`, err `-0.10 s`) |
| `MIST-02` | 120.4 | ±3.0 s | 77.2 s | **MISS** (nearest `82.10 s`, `-38.30 s` — exact half-period off!) | **MATCH** (`121.10 s`, err `+0.70 s`) |
| `MIST-03` | 160.1 | ±3.0 s | **39.7 s** | **MATCH** (`160.10 s`, err `0.00 s`) | **MATCH** (`160.10 s`, err `0.00 s`) |
| `MIST-04` | 237.6 | ±3.0 s | 77.5 s | **MATCH** (`238.10 s`, err `+0.50 s`) | **MATCH** (`238.10 s`, err `+0.50 s`) |
| `MIST-05` | 316.2 | ±3.0 s | 78.6 s | **MATCH** (`316.10 s`, err `-0.10 s`) | **MATCH** (`316.10 s`, err `-0.10 s`) |
| `MIST-06` | 393.7 | ±3.0 s | 77.5 s | **MATCH** (`394.10 s`, err `+0.40 s`) | **MATCH** (`394.10 s`, err `+0.40 s`) |
| `MIST-07` | 472.8 | ±3.0 s | 79.1 s | **MATCH** (`472.10 s`, err `-0.70 s`) | **MATCH** (`472.10 s`, err `-0.70 s`) |
| `MIST-08` | 550.1 | ±3.0 s | 77.3 s | **MATCH** (`550.10 s`, err `0.00 s`) | **MATCH** (`550.10 s`, err `0.00 s`) |

### Comparison across hypotheses (`run_archive_comparison.sh`)

We started with the highest-scoring recurrence hypothesis across all four shortlisted regions (`1409.000–1409.500`, **Task 3, Rank 1**, `P = 78.00 s`, `score = 0.4118`), then systematically tested competing harmonics within `1409.000–1409.500` and the top hypothesis from each of the other three shortlisted regions:

| Region | Task, Rank | Recurrence score | Period (s) | Obs. phase (s) | Aligned hist. phase (s) | Predicted | Matched / 8 | Archive coverage | Prediction precision | Mean abs. error (s) | Interpretation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| **`1409.000–1409.500`** | **Task 3, Rank 1** | **0.4118** | **78.0000** | 77.0000 | 4.1000 | 8 | **6 / 8** | **75.0%** | **75.0%** | **0.2833 s** | **Best balanced match.** Hits `MIST-03..08` with 0.28 s mean error; misses `MIST-01..02` by half a period (`~39 s`). |
| **`1409.000–1409.500`** | **Task 1, Rank 2** | **0.3628** | **39.0000** | 0.5000 | 4.1000 | 16 | **8 / 8** | **100.0%** | **50.0%** | **0.3125 s** | **Best coverage (`8/8`) & explains the `39.7 s` jump.** Lower precision (`8/16`) because 8 predicted cycles lack archived entries. |
| `1409.000–1409.500` | Task 1, Rank 1 | 0.3738 | 39.2500 | 35.5000 | 2.2000 | 16 | **8 / 8** | **100.0%** | 50.0% | 0.7750 s | Slightly drifted `39.25 s` harmonic; still hits `8/8` (`±1.75 s` edge residuals). |
| `1409.000–1409.500` | Task 3, Rank 13 | 0.4118 | 79.5000 | 75.0000 | 75.7000 | 7 | 5 / 8 | 62.5% | 71.4% | 1.5800 s | Tied recurrence score (`0.4118`), but period drift loses `MIST-03` (`-4.9 s`) and degrades error >5× (`1.58 s`). |
| `1409.000–1409.500` | Task 2, Rank 1 | 0.3162 | 58.5000 | 36.5000 | 43.1000 | 10 | 3 / 8 | 37.5% | 30.0% | 0.1667 s | **Low-error trap:** 3:2 rational alias (`1.5 × 39 s`) hits 3/8 events with tiny error (`0.17 s`) while failing on 5/8 archive records and 7/10 predictions! |
| `1417.500–1418.000` | Task 2, Rank 1 | 0.3516 | 56.2500 | 5.5000 | 44.6000 | 10 | 3 / 8 | 37.5% | 30.0% | 1.7167 s | Weak / chance-level overlap. |
| `1415.000–1415.500` | Task 2, Rank 1 | 0.3520 | 57.5000 | 6.5000 | 45.7000 | 10 | 3 / 8 | 37.5% | 30.0% | 2.0333 s | Weak / chance-level overlap. |
| `1412.000–1412.500` | Task 2, Rank 1 | 0.3830 | 69.2500 | 13.5000 | 48.2000 | 8 | 2 / 8 | 25.0% | 25.0% | 1.8500 s | Weak / chance-level overlap despite `#2` recurrence score (`0.3830`). |

Viewer SVG charts archived in [plots/archive-comparisons/investigation01/](plots/archive-comparisons/investigation01/) (and [index.json](plots/archive-comparisons/index.json)):
- [1409.000-1409.500 `task-3-rank-1.svg` (`P = 78.00 s`, 6/8, 75% / 75%, 0.28 s)](plots/archive-comparisons/investigation01/1409.000-1409.500/task-3-rank-1.svg)
- [1409.000-1409.500 `task-1-rank-2.svg` (`P = 39.00 s`, 8/8, 100% / 50%, 0.31 s)](plots/archive-comparisons/investigation01/1409.000-1409.500/task-1-rank-2.svg)
- [1409.000-1409.500 `task-1-rank-1.svg` (`P = 39.25 s`, 8/8, 100% / 50%, 0.78 s)](plots/archive-comparisons/investigation01/1409.000-1409.500/task-1-rank-1.svg)
- [1409.000-1409.500 `task-2-rank-1.svg` (`P = 58.50 s`, 3/8, 0.17 s trap)](plots/archive-comparisons/investigation01/1409.000-1409.500/task-2-rank-1.svg)

### Part 2 `Consider:` questions answered

- **How many historical measurements agree with our predictions?** `6/8` (`75.0%`) for our primary `P = 78.00 s` hypothesis (Task 3, Rank 1), and **`8/8` (`100.0%`)** for its exact half-period harmonic `P = 39.00 s` (Task 1, Rank 2) and `P = 39.25 s` (Task 1, Rank 1). By contrast, all three other shortlisted regions match only `2/8` to `3/8` (`25%–37.5%`).
- **How many predicted events find a historical match?** `6/8` (`75.0%` precision) for `P = 78.00 s` (`4.1 s` and `82.1 s` have no archived entry); `8/16` (`50.0%` precision) for `P = 39.00 s` (8 of 16 predicted ticks lack an archived record).
- **How closely do the matched timings agree?** Sub-second agreement — **`0.2833 s`** mean absolute error (`max 0.70 s`) for `P = 78.00 s` and **`0.3125 s`** (`max 0.70 s`) for `P = 39.00 s`, well inside the `±3.0 s` uncertainty window (roughly 10× tighter than the tolerance).
- **What remains unexplained?**
  1. **The half-period step between `MIST-02` (`120.4 s`) and `MIST-03` (`160.1 s`, `Δt = 39.7 s`):** Under `P = 78.00 s`, `MIST-01` (`43.2 s`) and `MIST-02` (`120.4 s`) are exactly half a period out of phase with `MIST-03..08`. Under `P = 39.00 s`, no phase jump is required, **but** we must explain why 8 of the 16 predicted cycles are absent from the historical archive (e.g., an incomplete/intermittent archive — MIST Control describes it as a *"partial timing record"* — or alternating/variable burst amplitude).
  2. **Clock origin & frequency gap:** The historical archive has an independent time origin (aligned via `historical_phase()`) and **no frequency information**, so timing agreement alone cannot prove the historical measurements came from `1409.0–1409.8 MHz`.
  3. **Physical origin:** Timing regularity at `~39 s` / `~78 s` does not identify whether the source is astrophysical, an uncharacterised terrestrial/site instrument cycle (note Workload 2D shows `mercer`'s `ai-telemetry` job and incomplete baseline instrument-interface configuration overlapping the `09:00–09:10 UTC` 17 Mar 2021 window!), or another periodic emitter.
- **Could another recurrence hypothesis produce similar results?** **Yes — specifically harmonics and sub-harmonics!** Both `P = 78.00 s` (`75%` coverage, `75%` precision, `0.28 s` error) and `P = 39.00 s` (`100%` coverage, `50%` precision, `0.31 s` error) are tightly supported, trading off coverage against precision. Meanwhile, `P = 58.50 s` (`1.5 × 39 s`) illustrates how a misleading alias can achieve an even lower mean error (`0.17 s`) on just `3/8` matches, and `P = 79.50 s` shows that tied recurrence scores (`0.4118`) inside the observation can perform noticeably worse (`5/8`, `1.58 s` error) against independent historical data.

---

## 6. Evidence Board Copy (Workload 2A — 5 Required Items)

Ready to transcribe directly onto the Site 03 Evidence Board:

1. **Initial observation:** Raw spectrogram `OBS-2021-0317-B` (`1400–1425.6 MHz`, `600 s`) is visually dominated by **six bright sweeping broadband arcs** and scattered isolated bursts, plus a **faint horizontal train of ~14 short bursts near `1409.0–1409.8 MHz`** spanning `~38–553 s`. Manual 0.5 MHz inspection (`manual01/1409.000-1409.500`) confirms weak bursts buried in raw noise (`strength 0.8–1.2`), demonstrating that scanning all 52+ 0.5 MHz windows manually is impractical and raw brightness favours interference over recurring faint signals.
2. **HPC investigation:** Completed `detect_candidates.cpp` (strict temporal local peak `&& score >= threshold`), ran 8-band Slurm array **Job 21** (`TW=9, FW=11, threshold=4.5`, 13,952 detections, all 8 tasks `0:0`), and shortlisted the top 4 ranked regions from `ranked-regions.csv`:
   - **#1 `1409.000–1409.500 MHz`** (12 episodes, 29 active s, 402 detections, score `26.4165`) — genuine recurring burst train (plus arc crossings; centred follow-up `1409.250–1409.750` recovers clipped `t ≈ 435.6 s` burst).
   - **#2 `1417.500–1418.000 MHz`** (9 episodes, score `19.8400`), **#3 `1415.000–1415.500 MHz`** (8 episodes, score `19.2613`), **#4 `1412.000–1412.500 MHz`** (6 episodes, score `15.9370`) — visually confirmed to be sweeping-arc crossings and isolated bursts, showing ranking score alone is not proof of a target signal.
3. **Recurrence:** Ran 8-task Slurm recurrence scans across all 4 shortlisted regions (Jobs **42, 43, 44, 74** + follow-up **82**). Only **`1409.000–1409.500 MHz`** shows credible periodicity aligned with strong bursts (`strength 1.9–4.0`): **`P = 78.00 s`, obs. phase `77.00 s`, score `0.4118` (Task 3, Rank 1, 7/7)** and its half-period harmonic **`P = 39.25 s` (`0.3738`, Task 1, Rank 1, 12/15) / `P = 39.00 s` (`0.3628`, Task 1, Rank 2, 12/16)** (noting `recurrence_search.cpp` penalises periods `< 60 s` by `P/60`). Regions #2–#4 yield spurious `0.35–0.38` scores driven by `~0.5–0.6` noise-floor dots.
4. **Historical comparison:** Completed `compare_archive.cpp` (`implementation_complete = true`) and tested against the 8 historical timings (`±3.0 s`):
   - **`1409.000–1409.500`, Task 3, Rank 1 (`P = 78.00 s`, aligned phase `4.10 s`):** **75.0% coverage (6/8)**, **75.0% precision (6/8)**, **0.28 s mean error** — tightly matches `MIST-03..08` (`160.1–550.1 s`), misses `MIST-01..02` (`43.2, 120.4 s`) by an exact half-period (`~39 s`).
   - **`1409.000–1409.500`, Task 1, Rank 2 (`P = 39.00 s`, aligned phase `4.10 s`):** **100.0% coverage (8/8)**, **50.0% precision (8/16)**, **0.31 s mean error** — accounts for all 8 archive timings including the `39.7 s` `MIST-02→03` step, leaving 8 predicted cycles unrecorded.
   - Regions #2–#4 match only `2/8`–`3/8` (`1.72–2.03 s` mean error), strongly disfavouring them; `P = 58.50 s` (`3/8`, `0.17 s`) exemplifies why low error on few matches is misleading.
5. **Conclusion:** **Observation:** A faint, narrowband recurring burst train exists across `~1409.0–1409.8 MHz` with a `~39.0 s` / `~78.0 s` harmonic cadence that independently matches `6/8` to `8/8` historical timing records to within `~0.3 s`. **Uncertainties:** (i) Whether the fundamental cadence is `~39.0 s` with an incomplete historical record or `~78.0 s` with a half-period phase shift between `120.4 s` and `160.1 s`; (ii) burst timing jitter (`±2–5 s`), alternating slight frequency drift, and overlap with broadband sweeping arcs; (iii) the historical record carries no frequency data and an independent clock origin; and (iv) **timing agreement does not prove physical origin** — local equipment/instrument-interface interference (see Workload 2D's missing baseline config & concurrent jobs during `09:00–09:10 UTC`) remains an open alternative alongside any external radio source.
- **Recommended Evidence Board plots (pick 2):**
  1. [`plots/1409.000-1409.500/spectrogram.png`](plots/1409.000-1409.500/spectrogram.png) (or [`plots/1409.000-1409.500/recurrence-comparison.png`](plots/1409.000-1409.500/recurrence-comparison.png))
  2. [`plots/archive-comparisons/investigation01/1409.000-1409.500/task-3-rank-1.svg`](plots/archive-comparisons/investigation01/1409.000-1409.500/task-3-rank-1.svg) alongside [`task-1-rank-2.svg`](plots/archive-comparisons/investigation01/1409.000-1409.500/task-1-rank-2.svg)
