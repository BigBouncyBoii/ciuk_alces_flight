# The Signal and the Flying Moose

**Site 03 evidence report and board plan · CIUK 2026 Student Cluster Challenge**

Read each row from left to right. Use the captions below on the board and keep the dates visible so visitors can distinguish the original recording from our later investigation.

## Top row · Introduction → Calibration → Workload 1

| Panel | Caption for the board | What to display |
| --- | --- | --- |
| **Introduction** | In 2021, Site 03 recorded unusual radio bursts. Three years later, a patrol reported an antlered figure at the closed site. Could the two events be connected? | Put a moose silhouette beside the title. Underneath, draw a timeline: **2021 · Recording → 2024 · Sighting → 2026 · Investigation**. [Challenge briefing](workload%202.pdf) |
| **Calibration** | In 2026, we tested the restored cluster with a known radio tone. It showed up clearly at **1406.4 MHz**, so we could see that our processing worked. | Circle the tone on the plot and label it **2026 test signal**. [Calibration plot](calibration/CAL-2026-001.png) |
| **Workload 1 · Recover the recording** | We checked each of the four archive pieces against its recorded checksum. All four passed. Joining them in order gave us the ten-minute 2021 recording for our signal search. | Make four paper pieces labelled **00, 01, 02, 03**. Tick each one and join them into a strip. Draw an arrow from the strip to the 2A plot. [Recovery report](workload-1/SUMMARY.md) |

## Middle row · Workload 2A → 2B → 2C → 2D

| Panel | Caption for the board | What to display |
| --- | --- | --- |
| **2A · What did we detect?** | Faint bursts recur near **1409 MHz**. A 78-second interval fits six of eight archived event times. A 39-second interval fits all eight but predicts eight extra bursts. The exact interval is uncertain. | Circle the faint bursts on the plot. Label them **2021 recording**. [Signal plot](workload-2a/plots/1409.000-1409.500/spectrogram.png) · [Timing results](workload-2a/SUMMARY.md) |
| **2B · Where could the signal have come from?** | Of 27 simulations, a transmitter sending across open ground from the **North Service Yard** gave the closest match. The **South Equipment Compound** fit almost as well. | Put a pin at each location on the old map. Circle the computing annex beside the North Service Yard. [Site map](cluster-research/workload-2/systems/maps/site03-plan-1987.pdf) · [Simulation results](cluster-research/workload-2/propagation/NOTES-2B.md) |
| **2C · How reliable was the old AI?** | The classifier correctly labelled **85%** of all 600 archived examples. We reproduced its published **94%** by counting only the 403 examples where it was at least 80% confident. | Put the two percentages side by side. Write **all 600 cases** under 85% and **403 high-confidence cases** under 94%. [Historical report](cluster-research/workload-2/ai-audit/historical-archive/2021-classifier-report.md) · [Evaluation records](cluster-research/workload-2/ai-audit/historical-archive/evaluation-records.csv) |
| **2D · What about the moose?** | The 2021 logs confirm the recording finished, although the instrument settings are incomplete. In 2024, a patrol found footprints and a light near the computing annex and reported a figure that appeared to have antlers. In 2026, investigators recovered synthetic fur and two antler-shaped pieces. | Pin up two separate tags, **2024 · Patrol report** and **2026 · Recovery inventory**. Draw a dotted line from the annex on the map to the patrol tag. Label it **Same area, three years after the signal**. [Incident timeline](cluster-research/results/systems/timeline.json) · [Patrol report](cluster-research/workload-2/systems/archive/site03-security-incident-2024.txt) · [Recovery inventory](cluster-research/workload-2/systems/archive/site03-recovery-inventory-2026.txt) |

## Bottom row · Our conclusion

Give the team’s conclusion the full width of the board.

> **A local transmitter could explain the 2021 radio bursts. Someone dressed as the Flying Moose of local legend could explain the 2024 sighting.** Our closest simulated radio source was near the annex where the patrol found signs of activity, but a second location fits the radio data almost as well. The fur and antler-shaped pieces could also have been unrelated items in storage. Who produced the signal, who the patrol saw, and whether the two events were connected remain unknown.
