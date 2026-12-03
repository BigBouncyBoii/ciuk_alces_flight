# Workload 2B: Radio Propagation

**The Case of the Mysterious Transmission** asks which source and propagation conditions best explain the archived receiver trace. Allow 35–45 minutes, up to 60 minutes including computation and discussion. [Printed briefing, RAD pages 1–6](../2b.pdf)

**Marks:** 18. **Required for scoring:** four configurations, four receiver comparisons and three resolution levels ([TECHNICAL-COMPLETION.md](../cluster-research/workload-2/TECHNICAL-COMPLETION.md)).

Cluster files: `~/research/workload-2/propagation/` (copy in [cluster-research/workload-2/propagation/](../cluster-research/workload-2/propagation/)). Quick reference: [README](../cluster-research/workload-2/propagation/README.md).

## The question

The recovered 2021 evidence includes a receiver recording, [archived-receiver.csv](../cluster-research/workload-2/propagation/archived-receiver.csv), with 800 time steps of amplitude. **Which source position and environment produce a signal like it?**

The simulator `wave.cpp` models a radio pulse on a 200 × 150 grid. The receiver is at (160, 75).

| Setting | Options |
| --- | --- |
| Source | **A** Old Observatory Grounds (40, 75), directly in line with the receiver · **B** North Service Yard (40, 35) · **C** South Equipment Compound (40, 115) |
| Environment | **open** · **building** · **ridge** |
| Resolution (resolution and custom runs) | 1×, 2×, 4× |
| Pulse width (custom runs) | 8, 12, 16 |

Each run's simulated receiver signal is compared with the archive recording using **NRMSE**. Lower means a closer numerical match, **not proof of physical origin**.

## Steps

### What the printed briefing asks for

1. **Compare possible transmission paths (RAD 1–3).** Choose four of the nine supplied configurations covering at least two sources and two environments. Plot each one. In **Propagation Experiments**, inspect the wavefield, receiver trace and comparison with the archive. Compare arrival time, signal shape, later activity and NRMSE. Hold the source fixed to test the environment, or hold the environment fixed to test the source.
2. **Challenge the leading explanation (RAD 3–4).** Choose at least one additional supplied configuration. Write down the expected outcome **before running it**, then run and plot it and compare the result with the prediction. Shortlist up to three hypotheses in the viewer, including a leader and at least one plausible alternative.
3. **Test numerical reliability (RAD 4–5).** Keep one promising source and environment fixed. Run it at 1×, 2× and 4× resolution and generate one comparison. In **Computational Resolution**, inspect whether the 2× and 4× simulated curves move closer together in arrival time and shape. Compare runtimes and explain whether the extra cost changed the interpretation. Agreement between simulated curves tests convergence. Agreement with the archived trace tests the fit to the observation.
4. **Design a custom experiment (RAD 5–6).** Choose a question, record your prediction, and add a configuration with a unique ID to `custom_experiments.csv`. Choose the source, environment, resolution and pulse width from the table above. Submit the job, then inspect its wavefield, receiver measurements and archive comparison in **Your Custom Experiments**. Explain what you changed, why, and whether the outcome supported your prediction. One purposeful custom experiment is sufficient.

### Cluster commands and team progress

Run everything from `cd ~/research` on the cluster.

- [x] **1. Build the simulators.** Run `bash workload-2/propagation/build.sh`. Expect `PASS: All three MIST propagation models compiled successfully.`
- [x] **2. Run four supplied experiments** from [experiments.csv](../cluster-research/workload-2/propagation/experiments.csv), for example IDs 0, 2, 5 and 7, which cover every environment and every source: `sbatch --array=0,2,5,7 workload-2/propagation/run_experiments.sh` (job 32)
- [x] **3. Plot and compare each one** once `squeue -u "$USER"` is empty: `bash workload-2/propagation/plot_experiment.sh N` for N in 0, 2, 5 and 7.
- [ ] Record the prediction and result for the additional supplied configuration and save the hypothesis shortlist in the viewer (RAD 3–4).
- [x] **4. Run the resolution comparison (job 36).** Submit `sbatch --export=ALL,MIST_ENV=open,MIST_SOURCE=C --array=1,2,4 workload-2/propagation/run_resolution.sh`, then run `bash workload-2/propagation/plot_resolution.sh open C`.
- [x] **5. Run a custom experiment (required), done as a 27-run sweep in job 90.** Add a line to `workload-2/propagation/custom_experiments.csv`, such as `1,building,B,2,12`, then run `sbatch --array=1 workload-2/propagation/run_custom.sh`. Use a new ID for every run.
- [ ] **6. Check jobs** with `sacct -u "$USER" --format=JobID,JobName,State,ExitCode`. Each must show COMPLETED with exit code 0:0.
- [ ] **7. Fill in the results below** and add one or two plots from the MIST Observation Viewer (Radio Propagation Investigation).

Expected outputs (paths under `~/research`):

```text
results/propagation/experiment-N/receiver.csv
results/propagation/experiment-N/comparison.txt
results/propagation/resolution-NAME/{1x,2x,4x}/receiver.csv
results/propagation/resolution-NAME/{1x,2x,4x}/runtime.csv
```

## Results

### Supplied experiments

Slurm array job ID: **32**. All four tasks were COMPLETED with exit code 0:0 on node01.

| ID | Environment | Source | Peak receiver step | NRMSE vs archive | Notes |
| --- | --- | --- | --- | --- | --- |
| 0 | open | A | 345 | 0.1166 | Worst match |
| 2 | building | B | 359 | 0.0444 | |
| 5 | open | C | 360 | **0.0159** | Best match |
| 7 | ridge | A | 521 | 0.0725 | Ridge delays the peak by about 175 steps |

Peak steps come from `results/propagation-slurm-32_N.out`. NRMSE values come from `results/propagation/experiment-N/comparison.txt`. All supplied runs use pulse width 12 (`wave.cpp` line 105).

### Resolution comparison (environment open, source C)

Slurm array job ID: **36**. All three tasks were COMPLETED with exit code 0:0 on node01. Outputs are in `results/propagation/resolution-open-C/`.

| Resolution | Runtime (`runtime.csv`) | Relative to 1× | NRMSE vs archive | Notes |
| --- | --- | --- | --- | --- |
| 1× | 0.400 s | 1× | **0.0159** | Same as experiment 5 |
| 2× | 3.019 s | 7.5× | 0.0711 | |
| 4× | 24.840 s | 62× | 0.0778 | |

**More detail did not give a closer match. It made the match worse.** The archive recording is best reproduced by the 1× model, so the extra 8–60× compute bought nothing for this question. NRMSE here was computed the same way as `plot_custom.py`: the simulation was aligned to the archive steps (step ÷ scale), and RMSE was divided by the archive's amplitude range. The 1× value matches the official `comparison.txt`.

Doubling the resolution makes each run about 8× slower. The grid has 4× as many cells, and the time step also has to halve.

### Custom experiments

**Full sweep, Slurm array job 90.** All 27 combinations of environment × source × pulse width ran at 1× resolution (IDs 1–27), and all 27 tasks were COMPLETED. NRMSE values are from `results/propagation-custom-90_N.out`, and plots are in `results/propagation/custom/experiment-N/`.

NRMSE (lower = closer to the archive recording):

| Environment | Source | Pulse 8 | Pulse 12 | Pulse 16 |
| --- | --- | --- | --- | --- |
| open | A | 0.2163 (ID 1) | 0.1166 (ID 2) | 0.1033 (ID 3) |
| open | B | 0.1239 (ID 4) | **0.0135 (ID 5) best** | 0.0309 (ID 6) |
| open | C | 0.1208 (ID 7) | 0.0159 (ID 8) | 0.0322 (ID 9) |
| building | A | 0.0963 (ID 10) | 0.0690 (ID 11) | 0.0696 (ID 12) |
| building | B | 0.0551 (ID 13) | 0.0444 (ID 14) | 0.0497 (ID 15) |
| building | C | 0.0543 (ID 16) | 0.0453 (ID 17) | 0.0508 (ID 18) |
| ridge | A | 0.0791 (ID 19) | 0.0725 (ID 20) | 0.0721 (ID 21) |
| ridge | B | 0.0720 (ID 22) | 0.0704 (ID 23) | 0.0712 (ID 24) |
| ridge | C | 0.0726 (ID 25) | 0.0739 (ID 26) | 0.0742 (ID 27) |

Findings:

- **Best combination: open, source B, pulse width 12 (NRMSE 0.0135).** It is slightly better than the best supplied experiment (open, C: 0.0159).
- **The custom model is consistent with the supplied model.** IDs 2, 8, 14 and 20 reproduce supplied experiments 0, 5, 2 and 7 (0.1166, 0.0159, 0.0444 and 0.0725).
- **Sources B and C are effectively indistinguishable.** They sit symmetrically 40 cells either side of the receiver's line, so the model cannot reliably say which side the source was on. The difference of 0.0135 vs 0.0159 is small.
- **Open ground with an off-axis source fits best.** Every open B/C run at pulse 12 or 16 beats every building and ridge run. The ridge runs all sit near 0.07 whatever the source or pulse.
- **Pulse width 12 fits best for open ground.** Pulse 8 is much worse (about 0.12).
- **Caveat.** A low NRMSE is a numerical match, not proof of where the 2021 signal came from. Cross-check against the 2D site maps to see what actually stood around Site 03.

## Links to the rest of the investigation

- **Workload 1:** the `mist-archive` restore jobs recovered the 2021 observation `OBS-2021-0317-B`. The archive receiver recording here is part of the same 2021 evidence.
- **2D, Systems Forensics:** the 1987 site plan, 2026 survey and building register show what actually stood around Site 03. Check whether the best-matching environment (building or ridge) matches the real site.
- **2A, Signal:** 2A looks for the signal inside the observation. 2B asks whether ordinary propagation effects, such as reflections or blocking, could explain what the receiver recorded.

## Evidence board

Use the four entries requested on RAD page 6. The team's recorded results below can support each entry. Include the relevant configurations, numerical results and one or two plots. [Handout](../2b.pdf#page=6)

| Required entry | Evidence to use |
| --- | --- |
| **Leading explanation** — give the most likely source and environment. | North Service Yard (B), open terrain, pulse width 12 at 1× gave the closest tested match, NRMSE **0.0135**. |
| **Alternative explanation** — explain why another configuration remains plausible. | South Equipment Compound (C) under the same conditions scored **0.0159**. B and C lie on opposite sides of the receiver centreline at equal offsets, and both traces fit closely. |
| **Numerical reliability** — explain accuracy and computational cost. | For open/C, runtime rose from **0.400 s** at 1× to **3.019 s** at 2× and **24.840 s** at 4×. Archive NRMSE rose from **0.0159** to **0.0711** and **0.0778**. Use the resolution overlay to judge whether timing and shape converge between 2× and 4×. |
| **Custom experiment** — describe the change, result and interpretation. | At open/B and 1×, pulse widths 8, 12 and 16 gave NRMSE **0.1239**, **0.0135** and **0.0309**. Width 12 best reproduced the archive among those three. |

- [ ] Attach one or two viewer plots that support the board, such as the archive overlay for open/B and the three-resolution comparison for open/C.
