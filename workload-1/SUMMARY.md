# Workload 1: The Archive Reconstruction (summary)

**Result: PASS.** MIST Evidence Intake accepted verification array job **13** at 15:01 on 2026-12-03, and Workload 2 was released.

```json
{"status": "PASS", "job_id": "13", "message": "Evidence Intake verified. Workload 2 released."}
```

Source: `~/research/results/evidence-intake-status.json` (copy in [cluster-research/results/](../cluster-research/results/evidence-intake-status.json)).

## The task

Handout ARC-A ([scan](../2026-12-03%2014-43.pdf)) asked the team to:

1. Verify four recovered Archive Data Blocks independently on the cluster, using a four-task Slurm array.
2. Combine the verified blocks in numerical order into `research/results/reconstructed/OBS-2021-0317-B.f32`.
3. Submit the array job ID with `mist-check-evidence`.

It also said to leave the original blocks unchanged and not to interpret the observation yet.

## Inputs

All inputs are in `~/research/workload-1/archive-blocks/`, written by the `mist-archive` account at 14:37.

| File | Size (bytes) | Expected SHA-256 (`SHA256SUMS`) |
| --- | --- | --- |
| `archive-block-00` | 245,760,000 | `c136455a46286ef48599fa7437ca73f36ebf8ad44da29c888b2cfc11fe98ee1e` |
| `archive-block-01` | 245,760,000 | `7b6f3f5efe741fcca612aee0586c408f9ceb449a5006c54bfda94d97cee9ff0b` |
| `archive-block-02` | 245,760,000 | `cf1b1acd5c05817f76497c15a57792e5da8b5c61333bf796b75614d821b3fa3d` |
| `archive-block-03` | 245,760,000 | `c66c89f2af922f4a235637518ce1825aa1e8986cce6e2bfa0aea695e590f4c26` |

## What we built

The starter scripts in `~/research/jobs/` contained only TODOs and always exited with status 1. We completed them. Our versions are in [jobs/](jobs/), and the untouched starters are backed up on the cluster in `~/research/starter-backup/`.

| Script | What it does |
| --- | --- |
| [evidence_intake.sh](jobs/evidence_intake.sh) | Slurm batch script with `#SBATCH --array=0-3`. Each task runs `verify_block.py $SLURM_ARRAY_TASK_ID` and writes `results/evidence-intake-%A_%a.log`. `set -e` makes a failed verification fail the task. |
| [verify_block.py](jobs/verify_block.py) | Reads one block in 8 MiB chunks, computes its SHA-256 with `hashlib`, and finds the expected value in `SHA256SUMS`. Prints the size, the expected and actual checksums, and PASS or FAIL. Exits with status 1 if the block or manifest is missing, the block has no manifest entry or a duplicate one, or the checksums differ. |
| [reconstruct_observation.py](jobs/reconstruct_observation.py) | Finds `archive-block-NN` files and requires exactly blocks 00–03. Concatenates them in numerical order in binary mode, in 8 MiB chunks, to a `.partial` file. Checks the total size equals the sum of the blocks and is a multiple of 4 bytes (float32), then renames the file into place. It only reads the blocks. |

Before deploying, we tested the scripts locally on fake blocks. Valid blocks passed and reconstructed identically to `cat`. A tampered block, a missing manifest line and a missing block each exited with status 1.

## Results

### Verification (Slurm array job 13, node01, 14:53)

| Task | State | Exit code | Actual SHA-256 matches expected? |
| --- | --- | --- | --- |
| 13_0 | COMPLETED | 0:0 | Yes: PASS |
| 13_1 | COMPLETED | 0:0 | Yes: PASS |
| 13_2 | COMPLETED | 0:0 | Yes: PASS |
| 13_3 | COMPLETED | 0:0 | Yes: PASS |

Logs: `~/research/results/evidence-intake-13_{0..3}.log` (copies in [cluster-research/results/](../cluster-research/results/)). The array was accidentally submitted a second time as job 17, which passed identically. Evidence Intake used job 13.

### Reconstruction (15:01)

- Output: `~/research/results/reconstructed/OBS-2021-0317-B.f32`
- Size: 983,040,000 bytes (4 × 245,760,000), i.e. 245,760,000 float32 values
- SHA-256: `c3c23ce1d2b776b152826ad9b527dac6e72a04c0ee0851fe6cd7f4ed620b15ab`
- Independent check: identical to `cat archive-block-0{0,1,2,3} | sha256sum`

## What we observed in the file

These were read-only checks with no interpretation, as the handout asked.

- The file is raw little-endian float32 with no header. All values are finite, the mean is about 0, the standard deviation is about 1.13 and the range is about −6.4 to +6.4.
- Workload 2A's `render_recovered_observation.py` gives the layout: a **4,096 × 60,000** array (frequency channels × time samples), stored one channel after another and covering **1400–1425.6 MHz over 600 s**.
- The noise level (standard deviation per segment of the file) rises and falls smoothly through **exactly 4 cycles from start to end**, between about 0.65 and 1.4. Because the file is stored by channel, the x-axis below is **frequency**: the noise level ripples 4 times across the 25.6 MHz band. That looks like the receiver's frequency response, not the signal Workload 2A asks you to find.

![Noise level along OBS-2021-0317-B (x = fraction of file = 1400 → 1425.6 MHz)](OBS-2021-0317-B-envelope.png)

Interpreting the observation is left for Workload 2A.

## Context and open questions

- **The "unexpected jobs" were submitted by a real account.** Slurm accounting shows jobs 9–12 (`archive-scan-01..03`, `mist-restore-2021`) were submitted by the `mist-archive` account at 14:34–14:36, just after our calibration (job 8).
- **The restore log points somewhere else.** `restore-2021-12.log` reports the restored observation at `/users/demouser/mist-incident/evidence/OBS-2021-0317-B.npz`. That is a different user and format, and its SHA-256 (`78f30a36…3ef8`) matches none of the blocks.
- **Intact is not the same as authentic.** The blocks match `SHA256SUMS`, but that manifest came from the same source as the blocks. `archive-scan-11.log` warns: "An archive index is not evidence of a record's accuracy."

## Housekeeping on the cluster

- After submission, a teammate rewrote `~/research/jobs/evidence_intake.sh` as a non-array script that takes a block number. Our array version is in [jobs/](jobs/).
- `~/research/jobs/verify_block.py` has stray terminal output pasted into its docstring (lines 5–9). It still runs.
- A snapshot of the cluster's `~/research` (minus the archive blocks, the `.f32` and `.venv`) is in [cluster-research/](../cluster-research/).

## Next

Workload 2 has been released (see [packet-2-release.txt](../cluster-research/workload-2/packet-2-release.txt)), covering signal, propagation, AI audit and systems forensics. One team member must also collect the sealed Site 03 evidence envelope from MIST Control.
