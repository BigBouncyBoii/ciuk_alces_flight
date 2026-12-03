# The Signal and the Flying Moose

*MIST Site 03 · CIUK 2026 Student Cluster Challenge*

## Introduction · Two mysteries at Site 03

On **17 March 2021**, Site 03 recorded ten minutes of radio activity. On **12 April 2024**, after the research site had closed, a security patrol saw a tall figure moving between the buildings. The local paper invoked the legend of the Flying Moose. In 2026, we reopened the radio archive to ask what made the bursts and whether the patrol’s story could help explain them. [Challenge briefing](workload%202.pdf) · [Moosebird Gazette](cluster-research/workload-2/systems/archive/moosebird-gazette-2024.txt)

## Calibration · Could we hear a signal we knew was there?

We started the restored cluster and ran a calibration script through Slurm, its job scheduler. The graph showed a line at **1406.4 MHz** for about 40 seconds. That line was the test signal standing out from the background noise. We could now use the cluster to examine the mystery recording. [2026 calibration plot](calibration/CAL-2026-001.png)

## Workload 1 · Putting ten minutes back together

The 2021 recording survived in four pieces. Each piece matched the digital fingerprint kept in the archive. We joined pieces **00, 01, 02 and 03** in order, recovering the full ten minutes for the search. [Archive recovery record](workload-1/SUMMARY.md)

## Workload 2A · A rhythm in the recording

Near **1409 MHz**, faint bursts kept coming back. We compared their timing with eight events listed in the old observing notes. A burst every **78 seconds** would account for six of the eight. A burst every **39 seconds** would account for all eight, but would also predict eight more that the notes never mention. We could see repetition. Its exact pace remains uncertain. [Burst plot](workload-2a/plots/1409.000-1409.500/spectrogram.png) · [Timing evidence](workload-2a/SUMMARY.md)

## Workload 2B · Where might a transmitter have stood?

We tested 27 ways a radio pulse could travel across the site. The closest match came from a simulated transmitter in the **North Service Yard**, sending across open ground near the computing annex. A transmitter in the **South Equipment Compound** produced a pulse almost as close to the recording. That leaves two plausible places on the map. [Site map](cluster-research/workload-2/systems/maps/site03-plan-1987.pdf) · [Simulation results](cluster-research/workload-2/propagation/NOTES-2B.md)

## Workload 2C · Could we trust the old computer’s verdict?

The old AI sorted radio observations into background noise, interference and short-lived signals. The 2021 report put its accuracy at **94%**. We reproduced that figure when we counted the 403 examples where the computer was at least 80% confident. Across all 600 examples, it got **85%** right. The harder cases mattered, and the published score alone could tell us little about who or what sent these particular bursts. [2021 report](cluster-research/workload-2/ai-audit/historical-archive/2021-classifier-report.md) · [Original scores](cluster-research/workload-2/ai-audit/historical-archive/evaluation-records.csv)

## Workload 2D · What did the patrol actually see?

**17 March 2021.** The computer logged the end of the recording at 09:10. Some instrument settings were missing, leaving gaps in our picture of the equipment that morning. [System records](cluster-research/results/systems/timeline.json)

**12 April 2024.** Near the computing annex, the patrol found fresh footprints and a portable light beside an unsecured entrance. The patrol thought the tall figure might be wearing an antler-shaped head covering. Three days later, the newspaper tied the sighting to local folklore. [Patrol report](cluster-research/workload-2/systems/archive/site03-security-incident-2024.txt) · [15 April newspaper story](cluster-research/workload-2/systems/archive/moosebird-gazette-2024.txt)

**21 September 2026.** A recovery crew found fabric covered in synthetic fur and two lightweight, antler-shaped pieces. The inventory leaves their owner, purpose and connection to the sighting open. [Recovery crew’s inventory](cluster-research/workload-2/systems/archive/site03-recovery-inventory-2026.txt)

## Conclusion · One place, three years apart

**A local transmitter could explain the 2021 bursts. A person dressed as the Flying Moose of local legend could explain the 2024 sighting.** The strongest link is the computing annex. Our closest radio simulation placed a transmitter nearby, and three years later the patrol found signs of entry there. The southern site also fits the radio evidence, and the fur and antler pieces could have been unrelated items in storage. Who sent the bursts, who the patrol saw, and whether they had anything to do with each other remain open questions.
