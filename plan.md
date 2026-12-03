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
