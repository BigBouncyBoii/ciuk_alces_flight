# MIST Site 03 — Workload 2D

## Systems Forensics — Quick Reference

Working directory: /users/miststudent/research/workload-2/systems

Follow your printed investigation briefing. This README provides commands,
evidence locations and viewer navigation.

Investigation time: approximately 15–20 minutes.

## 1. Explore the Recovered Records

Move to the Systems Forensics directory:

    cd ~/research/workload-2/systems

List the available evidence:

    ls
    ls archive
    ls maps

Read an individual document:

    less archive/moosebird-gazette-2024.txt

Useful Linux commands:

    ls       List files
    less     Read a document (press q to exit)
    cat      Display file contents
    grep     Search for matching text

Example — search the archive for a term:

    grep -in "Mercer" archive/*.txt

## 2. Reconstruct the Incident Timeline

Create the results directory:

    mkdir -p ~/research/results/systems

Generate the timeline:

    python3 tools/build_timeline.py --archive archive --output ~/research/results/systems/timeline.json

Viewer: Workload 2 > Investigation 2D > Systems Forensics > Incident Timeline

Start with the 17 March 2021, 09:00–09:10 UTC observation window.

Select timeline markers to inspect individual events.
You do not need to examine all 44 events.

## 3. Explore Historical Site Records

Viewer: Workload 2 > Investigation 2D > Systems Forensics > Historical Site Records

Compare the 1987 facilities plan with the 2026 site survey.
Use Expand View to enlarge the maps.

Useful supporting files:

    less archive/site03-closure-notice-2021.txt
    less archive/site03-buildings.csv
    less archive/site03-assets.csv
    less archive/site03-security-incident-2024.txt
    less archive/moosebird-gazette-2024.txt
    less archive/site03-recovery-inventory-2026.txt

Additional scheduler, authentication, equipment and access records
are available in the workspace and archive/.

## 4. Evidence Board

Follow the Systems Forensics evidence requirements in your printed briefing.

Use specific records, dates or timeline events to support your findings.
You do not need to inspect every file or resolve the entire mystery.

---

THIS IS NOT A RACE.

MIST Control
