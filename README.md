# MIST Site 03 investigation

Team notes for the **CIUK 2026 Student Cluster Challenge** (MIST Site 03 scenario).

[Evidence report and board plan · The Signal and the Flying Moose](evidence-report.md)

## Team summary

On 17 March 2021, before the institute closed, Site 03 recorded ten minutes of radio data. In 2026 our team tested the restored cluster, verified all four pieces of the recording and put them back together. We used that recording and the site archives to investigate two questions. What produced the radio bursts? What did people see at the abandoned site three years later? [Challenge briefing](workload%202.pdf) · [Archive recovery](workload-1/SUMMARY.md)

| Investigation | What we found |
| --- | --- |
| 2A · Signal | Faint bursts repeat near **1409 MHz**. A 78-second pattern fits six of eight archived event times. A 39-second pattern fits all eight but predicts eight extra events. [Signal report](workload-2a/SUMMARY.md) |
| 2B · Radio paths | We tested 27 combinations. A simulated transmitter sending across open ground from the **North Service Yard** gave the closest match. The **South Equipment Compound** fit almost as well. [Simulation results](cluster-research/workload-2/propagation/NOTES-2B.md) |
| 2C · AI audit | The old classifier was right **84.67%** of the time across 600 examples. We could reproduce its published **94.04%** by counting only the 403 examples where it was at least 80% confident. [Evaluation records](cluster-research/workload-2/ai-audit/historical-archive/evaluation-records.csv) |
| 2D · Site records | The 2021 logs confirm the recording finished. The instrument settings are incomplete, so interference from site equipment remains possible. In 2024 a patrol found footprints and a portable light near the computing annex and reported a tall figure that appeared to have antlers. [Site investigation](workload-2d/site03-analysis.md) |

### Our conclusion about the Flying Moose

**A local transmitter could explain the radio bursts. Whether anyone deliberately sent them remains unknown.** The North Service Yard is an interesting lead because the old plan puts the computing annex nearby. That places our closest simulated source near the later sighting, but the events were three years apart and a second location fits the recording almost as well. [Site plan](cluster-research/workload-2/systems/maps/site03-plan-1987.pdf) · [Simulation results](cluster-research/workload-2/propagation/NOTES-2B.md)

**Someone dressed as the Flying Moose could explain the sighting.** The legend predates the institute. The patrol’s 2024 account fits the synthetic fur and two antler-shaped pieces recovered in 2026. Those items could also have been unrelated material in storage. Their owner, the identity of the figure and any connection to the 2021 signal remain unknown. [Security report](cluster-research/workload-2/systems/archive/site03-security-incident-2024.txt) · [Recovery inventory](cluster-research/workload-2/systems/archive/site03-recovery-inventory-2026.txt)

## Investigation handouts

| Pathway | Topic | Marks | Handout | Cluster folder |
| --- | --- | --- | --- | --- |
| 2A | Signal investigation: "The Case of the Mysterious Signal" | 18 | [Part 1 transcript](workload-2/2A-part1-signal-handout.md) · [scan](2A%20part1.pdf) · on cluster: [PART-1](cluster-research/workload-2/signal/PART-1.md), [PART-2](cluster-research/workload-2/signal/PART-2.md) | `workload-2/signal/` |
| 2B | Radio propagation | 18 | On cluster: [README](cluster-research/workload-2/propagation/README.md) | `workload-2/propagation/` |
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
| [workload-2/](workload-2/) | Transcripts of the 2A Part 1, 2C and 2D handouts |
| [NOTES-2B.md](cluster-research/workload-2/propagation/NOTES-2B.md) | Workload 2B notes and results (inside the cluster mirror, next to the propagation files) |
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
