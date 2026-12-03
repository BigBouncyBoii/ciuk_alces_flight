# Workload 2D: The Ghost in the Machine (handout transcript)

Transcribed from the [6-page scan](../2d.pdf). Every page carries the notice "©2026 ConcertIM Limited. All rights reserved." The scan prints a "None" label above each command block; it is omitted here. Files on the cluster: `~/research/workload-2/systems/` (copy in [cluster-research/workload-2/systems/](../cluster-research/workload-2/systems/)).

## SYS - 1 of 6

MIST · Moosebird Institute of Supercomputing Technology

**Workload 2D: The Ghost in the Machine**

**Time:** 15–20 minutes (maximum 30 minutes elapsed) | **Available marks:** 3

### A Message from MIST Control

**RUH-ROH! SOMEBODY FOUND THE LOGS.**

Morgan Ellis apparently kept everything.

Your machine has recovered computing records from 17 March 2021, historical site plans, correspondence, and several documents concerning the subsequent history of Site 03.

Unfortunately, no one left a clear explanation. Overlapping jobs, incomplete records, abandoned buildings, and increasingly peculiar paperwork litter the scene.

Your task is to examine the available evidence and establish what it tells us about Site 03.

**This is NOT a race.** You don't need to inspect every file or every timeline event. And please remember: shouting "JINKIES!" is not a substitute for citing your evidence.

### A mystery best solved together

Systems Forensics brings together evidence from across Site 03.

You can investigate these records individually, divide the work between teammates, or tackle them together as a group.

If your team has already explored the signal, radio propagation and AI investigations, this is a good opportunity to compare those findings with the historical computing records and the later history of the site.

Different investigators may notice different connections.

**MIST Control recommends comparing notes before drawing your final conclusions.**

## SYS - 2 of 6

### 1. Enter the archive

*Every mystery starts somewhere. Ours starts with a directory.*

Enter the workspace:

```sh
cd ~/research/workload-2/systems
```

List the recovered documents:

```sh
ls archive
```

The archive contains several types of evidence:

| Evidence | Location |
| --- | --- |
| Scheduler, authentication and system events | `archive/` |
| Historical equipment and job records | Main workspace |
| Building and asset registers | `archive/` |
| Historical site maps | `maps/` and Observation Viewer |
| Administrative and operational correspondence | `archive/` |
| Later site records and local reporting | `archive/` |

These records were created at different times, by different people, for different purposes.

**MIST Control tip:** A document's existence does not guarantee that everything written in it is accurate.

## SYS - 3 of 6

### 2. Reconstruct the original incident

*Zoinks! Somebody's been using the scheduler*

Generate the historical timeline:

```sh
mkdir -p ~/research/results/systems

python3 tools/build_timeline.py --archive archive --output ~/research/results/systems/timeline.json
```

Open the **MIST Observation Viewer** and navigate to:

**Workload 2 → Investigation 2D → Systems Forensics → Incident Timeline**

The reconstructed timeline combines scheduler, authentication and operational system events.

Focus on the observation window: **09:00–09:10 UTC.**

Select a few relevant event markers and examine their details.

You may find it useful to compare events from different sources or consult the original records.

**You do not need to read all 44 events.**

Consider what the timeline establishes, what it suggests and what it cannot tell you.

**Checkpoint:** Record one or two findings about the observation period, including the evidence supporting them.

### 3. Site 03, then and now

*Somebody's been keeping the old maps.*

Read the funding and closure notice:

## SYS - 4 of 6

```sh
less archive/site03-closure-notice-2021.txt
```

Then open **Historical Site Records** in the Observation Viewer.

Compare the **1987 Facilities Plan** and **2026 Site Survey**.

Use **Expand View** to examine either map more closely.

Additional information is available in the building and asset registers:

```sh
less archive/site03-buildings.csv

less archive/site03-assets.csv
```

Consider how the site changed over time and what the available records establish about its facilities.

**Checkpoint:** Identify one or two significant findings from the historical site records.

### 4. The files nobody asked for

*RUH-ROH! Apparently, the paperwork didn't stop when the Institute did.*

Your machine has also recovered documents concerning events at Site 03 after the original observation.

These include a security incident report, local newspaper coverage and an equipment recovery inventory.

To explore them, return to your Systems Forensics directory and list the archive:

```sh
ls archive
```

Look for the documents concerning the security incident, newspaper report and recovered equipment.

To read a document, type `less` followed by its filename. For example:

## SYS - 5 of 6

```sh
less archive/moosebird-gazette-2024.txt
```

Press `q` to return to the terminal.

As you read, consider:

- What was actually observed?
- Which details are interpretations rather than established facts?
- Where do the accounts agree or differ?
- What might explain the reported activity?

#### A little more digging...

**JINKIES! Somebody kept the correspondence, too.**

The archive also contains correspondence and access requests. These may help establish who remained interested in Site 03, what activities were authorised and how the later reports connect to its history.

Look for these records in `archive/` and use `less` to examine anything relevant.

**Remember:** Requesting access, receiving permission and actually entering a building are not the same thing.

**Checkpoint:** Identify one potentially significant connection between the records. How strongly does the evidence support it?

You don't need to examine every document.

### 5. Add to the Evidence Board

*And we would have gotten away with it, too...*

Actually, MIST Control has been advised to stop saying that.

**RUH-ROH! Time to compare notes!**

Bring your Systems Forensics findings together with evidence from the signal, radio propagation and AI investigations.

Add three things to your team's evidence board:

## SYS - 6 of 6

1. **What the records establish:** Your most important findings, supported by specific evidence.
2. **What the evidence suggests:** A plausible explanation or connection between records, including findings from other investigations.
3. **What remains uncertain:** An important gap, alternative explanation or claim that cannot yet be verified.

You don't need a lengthy report. A few defensible findings are enough.

**Remember:** Different events at Site 03 may have different explanations.

**THIS IS NOT A RACE.**

### A Final Message from MIST Control

**WOWSERS! YOU'VE FOLLOWED THE EVIDENCE!**

You've reconstructed a historical computing timeline, examined changes to Site 03 and explored some rather unexpected archive material.

Unfortunately, the computer has declined to provide a definitive explanation. Something about insufficient evidence and refusing to speculate.

Typical.

Compare your findings with your teammates and decide which observations matter most to your wider investigation.

**END OF INVESTIGATION 2D**
