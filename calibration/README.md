# Site 03 calibration run: CAL-2026-001

Files copied from the cluster login node (`miststudent@10.0.0.11`) on 2026-12-03.

| File | Source on cluster |
| --- | --- |
| [CAL-2026-001.png](CAL-2026-001.png) | `~/research/results/CAL-2026-001.png` |
| [calibration-8.log](calibration-8.log) | `~/research/results/calibration-8.log` |
| [calibration.sh](calibration.sh) | `~/research/jobs/calibration.sh` (the Slurm job script) |
| [plot_calibration.py](plot_calibration.py) | `~/research/lib/plot_calibration.py` (makes the spectrogram) |

## Job

| Item | Value |
| --- | --- |
| Slurm job ID | 8 |
| State | COMPLETED |
| Compute node | node01 |
| Start | 2026-12-03 14:32:51 |
| End | 2026-12-03 14:33:54 |
| Input | `~/research/data/CAL-2026-001.npz` |
| Output | `~/research/results/CAL-2026-001.png` |
| Log | `~/research/results/calibration-8.log` |

To rerun it, run `sbatch ~/research/jobs/calibration.sh` on the login node.

## Observation

![CAL-2026-001 spectrogram](CAL-2026-001.png)

The spectrogram covers 1400.0 to 1412.7 MHz in 128 channels 0.1 MHz wide, over 180 s sampled once per second.

These values were measured from the `.npz` input data:

| Measure | Value |
| --- | --- |
| Background noise | median 0.004, standard deviation 0.213 (relative power) |
| Signal frequency | 1406.4 MHz (channel 64) |
| Signal duration | t = 65 s to 104 s (40 samples above background + 5σ) |
| Mean signal power | 2.45 (relative) |
| Peak signal power | 2.87 at t = 73 s |

**What it shows:** a single steady signal at 1406.4 MHz, confined to one channel 0.1 MHz wide, switching on at 65 s and off after 104 s, about 12σ above the noise floor. Outside that window the band holds only noise.

## Still to check

- [ ] Find the procedure's expected result (in the archive or from MIST Control) and compare it with 1406.4 MHz, 65 to 104 s.
- [ ] Record whether the system is functioning as expected.
