# MIST SITE 03
## WORKLOAD 1 — DIGITAL TECHNICAL FIELD GUIDE

MIST Control | Copyable Syntax and Troubleshooting Reference

Use this guide alongside your printed Investigator Briefing and Technical Field Guide.

All commands assume you are working from your research directory:

    cd /users/miststudent/research

## 1. CHECK YOUR SCRIPTS

Before submitting jobs, check for syntax errors:

    bash -n jobs/evidence_intake.sh
    python3 -m py_compile jobs/verify_block.py
    python3 -m py_compile jobs/reconstruct_observation.py

No output usually means the syntax check passed.

This does not guarantee that your program works correctly.

## 2. SLURM ARRAY SYNTAX

A four-task array uses:

    #SBATCH --array=0-3

Each task receives its own identifier:

    echo "$SLURM_ARRAY_TASK_ID"

Submit your completed script:

    sbatch jobs/evidence_intake.sh

Keep the array job ID returned by Slurm.

Check queued or running jobs:

    squeue -u "$USER"

Inspect completed tasks:

    sacct -j JOB_ID --format=JobID,State,ExitCode

Replace JOB_ID with the number returned by sbatch.

A successful task normally reports COMPLETED and ExitCode 0:0.

Check every array task and its logs.

## 3. PYTHON — BINARY FILES

Scientific observations may contain binary data rather than readable text.

Python uses rb to open files for binary reading and wb for binary writing.

For example:

    with open("sample.bin", "rb") as source:
        sample = source.read(1024)

This reads up to 1,024 bytes from a binary file.

Large files can be processed in smaller chunks to avoid loading everything into memory.

When reconstructing an observation, remember that the order of the original data blocks matters.

## 4. PYTHON — SHA-256

Python's hashlib library calculates checksums:

    import hashlib

    digest = hashlib.sha256()
    digest.update(b"example data")

    print(digest.hexdigest())

For a real file, update the digest using its binary contents.

Compare the calculated checksum against the expected value in SHA256SUMS.

A missing file, missing checksum or mismatch must be treated as a failure.

To report failure to the calling environment:

    raise SystemExit(1)

This allows Slurm to recognise a failed verification task.

## 5. PYTHON — FINDING FILES

Use pathlib to locate files:

    from pathlib import Path

    folder = Path("samples")
    files = sorted(folder.glob("sample-*.bin"))

Check that every expected file is present.

Finding some files does not mean you've found them all.

## 6. SLURM LOGS

Slurm can create a separate output file for each array task:

    #SBATCH --output=results/task-%A_%a.log

Here:

- %A is the array job ID.
- %a is the individual task ID.

Inspect the logs to confirm that each task processed the intended input.

A completed job is not proof that verification was correct.

## 7. COMMON PROBLEMS

Unbound variable:
Check variable spelling and whether the variable has been defined.

Permission denied:
Check file permissions and workspace location.

File not found:
Check the filename, path and current directory.

Job completed but verification failed:
Check error handling, checksums and task logs.

Reconstruction failed:
Check for missing blocks, incorrect file order and binary operations.

Syntax check produces no output:
This is normally expected when the command succeeds.

## 8. INDEPENDENT EVIDENCE INTAKE

Once verification and reconstruction are complete:

    mist-check-evidence ARRAY_JOB_ID

Replace ARRAY_JOB_ID with your original Slurm verification array job ID.

MIST Control will validate your evidence and coordinate the release of the next investigation.

The terminal may remain active while validation and release are processed.

Wait for the terminal response and follow its instructions.

Do not resubmit your Slurm array or start another Evidence Intake check while the first check is running.

## STILL STUCK?

Ask MIST Control for a Clue Card.

There is no penalty for asking for help.

This is NOT a race.

---

MIST Site 03 — End of Digital Technical Reference
