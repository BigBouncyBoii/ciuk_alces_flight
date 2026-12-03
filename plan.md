# Site 03 challenge checklist

Bring the team’s cluster online, complete the standard Site 03 calibration and record what the resulting observation shows.

## Preparation

- [x] Publish the [challenge handouts](mist-handouts.md) and the [setup summary](README.md) on GitHub.
- [ ] Check the team has the server, both server power cables, Wi-Fi router, USB power cable, RJ45 cable, Wi-Fi password slip and investigation materials.

## Bring the cluster online

- [ ] Position the server securely at the team table and connect both power cables.
- [ ] Connect the router’s LAN port to server NIC 1 (round red sticker) using the RJ45 cable. Connect the router’s USB power cable to the server.
- [ ] Power on the server and allow up to five minutes for the login node and three compute nodes to start. Keep the router connected throughout the challenge.
- [ ] Join the allocated team Wi-Fi using the password slip. Confirm every team member sees the MIST welcome message and shell prompt after running `ssh miststudent@10.0.0.11` with the organiser-provided account password.

## Calibrate and record findings

- [ ] Locate the standard Site 03 calibration procedure in the challenge materials, or request it from MIST Control.
- [ ] Run the calibration as directed and record where it wrote the output.
- [ ] Compare the output with the procedure’s expected result and record whether the system is functioning as expected.
- [ ] Examine the resulting observation and write down what it shows, citing the relevant output.

## Parallel task — find a reference for the observation

One teammate can do this on the login node while the others run calibration. The aim is to have a reference ready when the new observation arrives. The handout says the restored archive contains job scripts, files and logs.

- [ ] Locate the archive using the login welcome message, the team account’s README or MIST Control. Record its path.
- [ ] Look for a previous calibration log, example observation or description of the expected output. Record the most relevant file path and the line or value that makes it useful.
- [ ] When the calibration team has an output path, compare the same field in both files. Record the expected and observed values, including units if applicable. If the archive gives no baseline, record that and ask MIST Control what to use.

From inside the archive directory, this lists candidate files up to three levels deep. It only reads directory entries and uses no compute job.

```sh
find . -maxdepth 3 -type f \( -iname '*calib*' -o -iname '*observ*' -o -iname '*readme*' -o -iname '*.log' \) -print | head -80
```

Open a relevant text file with `less`. In a long file, type `/calib` and press Enter to jump to a matching line.

## Team findings

| Item | Team entry |
| --- | --- |
| Calibration output file or job ID | Job 8 on node01 → `~/research/results/CAL-2026-001.png`, log `calibration-8.log` ([details](calibration/README.md)) |
| Archive reference file and line | |
| Expected and actual result | |
| Observation and supporting evidence | Narrow-band signal at 1406.4 MHz from t = 65 to 104 s, about 12σ above noise ([spectrogram](calibration/CAL-2026-001.png)) |

## Archive reconstruction checklist

- [ ] Obtain printed page 2 of ARC-A from MIST Control for the materials list and steps 1–4.
- [ ] Verify the four original Archive Data Blocks independently on the cluster. Preserve the originals and record the Slurm verification array job ID.
- [ ] Confirm all four array tasks succeeded and each block has a corresponding verification result.
- [ ] Complete and run the reconstruction program. Combine the verified blocks in numerical order and check that `~/research/results/reconstructed/OBS-2021-0317-B.f32` exists.
- [ ] Run `mist-check-evidence ARRAY_JOB_ID` with the verification array’s ID from `sbatch`. Wait for the terminal response and record the Evidence Intake decision.

## The Archive Reconstruction — handout transcript

Source: [ARC-A scan](2026-12-03%2014-43.pdf). The PDF contains printed pages 1, 3 and 4 of 4. Each page carries the notice “©2026 ConcertIM Limited. All rights reserved.”

### ARC-A — 1 of 4

MIST · Moosebird Institute of Supercomputing Technology

**THE ARCHIVE RECONSTRUCTION**

**WELL, THIS IS AWKWARD.**

First, congratulations on completing your calibration.

Second, it appears we have a small problem.

Shortly after your calibration job completed, the machines started reporting unexpected computing activity. Jobs appeared that nobody here at the conference remembers submitting. MIST Control has looked into it, and it appears these jobs are associated with research conducted before the Institute closed in 2021.

This is rather peculiar, considering those systems were supposed to have been retired five years ago.

Further investigation has turned up something interesting. Our automated recovery system has retrieved four Archive Data Blocks associated with a historical observation, but the original observation is not available as a complete file.

We don't yet know whether these records relate to the unexpected activity.

Before we start chasing ghosts, we need to establish whether the recovered evidence is intact. And that's where you come in.

**YOUR MISSION**

Verify the four recovered blocks independently using the cluster, reconstruct the original observation and submit your results for independent Evidence Intake.

**You are not being asked to explain what the observation means. Not yet.**

Your immediate responsibility is to establish that the recovered data is intact.

**WHAT YOU'VE GOT**

The following materials are available in your user home-directory (type “cd” and press return to return to home-directory at any time):

*[Printed page 2 is missing from the scan. The next available page begins at step 5.]*

### ARC-A — 3 of 4

5. **Complete and run the reconstruction program.** Combine the four verified blocks in numerical order to reconstruct the original observation.
6. **Check the reconstructed observation.** Confirm that the reconstructed file exists at the required location.
7. **Request independent Evidence Intake.** Submit your verification array job ID to the MIST Evidence Intake system.

**WHAT SUCCESS LOOKS LIKE**

Successful completion requires:

- Four successful Slurm array tasks.
- Four corresponding block-verification results.
- A reconstructed observation at the required location.

Your reconstructed observation must be saved as:

```text
research/results/reconstructed/OBS-2021-0317-B.f32
```

When you are ready, run:

```sh
mist-check-evidence ARRAY_JOB_ID
```

Replace `ARRAY_JOB_ID` with the number returned by `sbatch` for your verification array.

MIST Control will check the evidence.

**Please wait for the terminal response. Do not resubmit the array while the check is running.**

If validation takes longer than expected, follow the instructions displayed by MIST.

Remember: a completed computing job does not necessarily mean that its scientific evidence has been accepted.

**YOUR TOOLS, YOUR CHOICE**

MIST Site 03 provides *Python* starter scripts and examples because the original research environment used Python, and MIST Control has prepared these to help you get started. You are not required to use Python if you prefer a different language.

You may implement your solution in another programming language, provided that it:

- Runs on the supplied cluster without requiring additional external services.
- Performs the required verification and reconstruction tasks.

### ARC-A — 4 of 4

- Produces the required output files in the specified locations and formats.
- Reports errors and unsuccessful verification appropriately.
- Meets the requirements checked by MIST Control's independent evidence validation.

The automated validator assesses the evidence your solution produces, not which programming language you choose.

**Important:** If you choose a different language, you are responsible for adapting the supplied starter scripts and ensuring that your solution works with the Slurm workflow.

The Technical Field Guide uses Python for its examples, but these are references, not prescribed solutions.

**JINKIES! NEED A CLUE?**

Even experienced investigators sometimes need a little help.

Consult your printed Technical Field Guide or the digital guide in your research workspace.

You may also ask MIST Control for a **Clue Card** at any time.

**There is no penalty for requesting assistance.**

Take your time, check your work and make sure you understand what your results demonstrate. This is not a race.

**ONE LAST THING...**

Something unusual has happened with the Site 03 machines.

We have unexpected computing activity, recovered archive data and rather more questions than we had when the day began. But unusual does not necessarily mean supernatural.

And an interesting observation is not necessarily a trustworthy one.

**The truth is in the evidence. Probably.**

First, prove that the data is intact. Leave the original Archive Data Blocks unchanged and resist the temptation to jump to conclusions about what they contain.

We'll have plenty of time for theories later. For now, let's see what the evidence actually tells us.
