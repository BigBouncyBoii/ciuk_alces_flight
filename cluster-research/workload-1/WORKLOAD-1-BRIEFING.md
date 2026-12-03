# MIST SITE 03
## WORKLOAD 1 — THE ARCHIVE RECONSTRUCTION

MIST Control | Student Workspace Briefing

### YOUR ASSIGNMENT

You've received your printed Investigator Briefing and Technical Field Guide.

Your task is to verify four recovered Archive Data Blocks using a Slurm job array, then reconstruct the original observation.

The starter programs are deliberately incomplete. You must finish them before submitting your evidence.

### START HERE

Work from your research directory:

    cd /users/miststudent/research

Your files are:

- workload-1/archive-blocks/
  Four data blocks and checksum manifest.

- jobs/evidence_intake.sh
  Slurm array starter script.

- jobs/verify_block.py
  Block verification starter.

- jobs/reconstruct_observation.py
  Reconstruction starter.

- workload-1/WORKLOAD-1-FIELD-GUIDE.md
  Copyable technical examples.

### YOUR CHECKLIST

1. Inspect the recovered files and checksum manifest.
2. Complete the block-verification program.
3. Configure and submit a four-task Slurm array.
4. Check all four task results and logs.
5. Complete the reconstruction program.
6. Confirm the reconstructed observation exists.
7. Submit your evidence for independent validation.

### SUBMIT YOUR EVIDENCE

When your work is ready:

    mist-check-evidence ARRAY_JOB_ID

Replace ARRAY_JOB_ID with your original Slurm verification array job number.

MIST Control will validate your evidence and coordinate the next investigation.

The terminal may remain active while validation and the Workload 2 release are processed.

Wait for the terminal response and follow the instructions displayed.

Do not resubmit your Slurm array or start another Evidence Intake check while the first check is running.

### NEED HELP?

Use the printed Technical Field Guide or the digital reference in this directory.

Ask MIST Control for a Clue Card at any time. There is no penalty.

This is NOT a race.

---

MIST Control — End of Workspace Briefing
