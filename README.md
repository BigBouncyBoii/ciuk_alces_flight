# ciuk_alces_flight

Team notes for the **CIUK 2026 Student Cluster Challenge** (MIST Site 03 scenario).

## The story so far

The Moosebird Institute of Supercomputing and Technology (MIST) was founded in 1978 and closed in 2021. MIST Control has restored equipment from its Site 03, and each team runs it as a small cluster: one login node and three compute nodes.

1. **Calibration (done).** Slurm job 8 rendered the calibration spectrogram `CAL-2026-001`. It shows a clean test tone at **1406.4 MHz** from 65 to 104 s, which confirms the scheduler, compute nodes and Python environment work. See [calibration/](calibration/).
2. **Unexpected jobs.** Straight after the calibration, jobs 9–12 (`archive-scan-01..03`, `mist-restore-2021`) ran under the `mist-archive` account. They recovered a 2021 observation, `OBS-2021-0317-B`, as four Archive Data Blocks.
3. **Workload 1, the Archive Reconstruction (PASS).** Slurm array job 13 checked all four blocks' SHA-256 against `SHA256SUMS`, and all passed. The blocks were joined in order into `results/reconstructed/OBS-2021-0317-B.f32`, and `mist-check-evidence 13` returned **PASS**. See [workload-1/SUMMARY.md](workload-1/SUMMARY.md).
4. **Workload 2 (released).** There are four investigation pathways, and the team combines its findings into a final evidence statement. One team member must also collect the sealed Site 03 evidence envelope from MIST Control.

| Pathway | Topic | Marks | Handout | Cluster folder |
| --- | --- | --- | --- | --- |
| 2A | Signal investigation: "The Case of the Mysterious Signal" | 18 | On cluster: [README](cluster-research/workload-2/signal/README.md), [PART-1](cluster-research/workload-2/signal/PART-1.md), [PART-2](cluster-research/workload-2/signal/PART-2.md) | `workload-2/signal/` |
| 2B | Radio propagation | – | On cluster: [README](cluster-research/workload-2/propagation/README.md) | `workload-2/propagation/` |
| 2C | AI audit: "The Case of the Suspiciously Confident Computer" | 18 | [Transcript](workload-2/2C-ai-audit-handout.md) · [scan](2C.pdf) | `workload-2/ai-audit/` |
| 2D | Systems forensics: "The Ghost in the Machine" | 3 | [Transcript](workload-2/2D-systems-forensics-handout.md) · [scan](2d.pdf) | `workload-2/systems/` |

Scoring requirements for output files are in [TECHNICAL-COMPLETION.md](cluster-research/workload-2/TECHNICAL-COMPLETION.md).

## Connecting to the cluster

Each team has one 1U dual-CPU server. Connect the router's LAN port to server NIC 1 (round red sticker), power the router from the server's USB port and allow up to five minutes for startup. Join the team Wi-Fi, then:

```sh
ssh miststudent@10.0.0.11
```

Notes:

- **No internet on the cluster.** `git clone` and `git push` won't work there. Copy files with `scp` or `rsync` from a laptop.
- **No admin rights.** `miststudent` has no `sudo` rights. Git 2.52, Python (`~/research/.venv`) and Slurm (`node01–03`, partition `nodes`) are already installed.
- **Key login.** To log in without typing the password each time, run `ssh-copy-id miststudent@10.0.0.11` once from your laptop.

## Repository layout

| Path | Contents |
| --- | --- |
| [mist-handouts.md](mist-handouts.md) | Transcript of the opening handouts: equipment guide, history of MIST, welcome from Site 03 ([scan](2026-12-03%2014-08.pdf)) |
| [plan.md](plan.md) | Team checklist, findings table and ARC-A (Workload 1) handout transcript ([scan](2026-12-03%2014-43.pdf)) |
| [calibration/](calibration/) | Calibration spectrogram, Slurm log, job script and measured results |
| [workload-1/](workload-1/) | [Summary](workload-1/SUMMARY.md), our completed verification and reconstruction scripts ([jobs/](workload-1/jobs/)), and a noise-level plot of the observation |
| [workload-2/](workload-2/) | Transcripts of the 2C and 2D handouts |
| [cluster-research/](cluster-research/) | Snapshot of the cluster's `~/research`, without the archive blocks, the 983 MB `.f32` or `.venv` |
| `2026-12-03 14-29.pdf` | Handout scan (not yet transcribed) |

## Key locations on the cluster

| What | Path |
| --- | --- |
| Research workspace | `~/research` |
| Calibration job and output | `jobs/calibration.sh` → `results/CAL-2026-001.png` |
| Archive blocks and checksums | `workload-1/archive-blocks/` |
| Reconstructed observation | `results/reconstructed/OBS-2021-0317-B.f32` (4,096 channels × 60,000 samples, float32, 1400–1425.6 MHz, 600 s) |
| Evidence Intake result | `results/evidence-intake-status.json` |
| Original starter scripts (backup) | `~/research/starter-backup/` |
| Workload 2 materials | `workload-2/` |
