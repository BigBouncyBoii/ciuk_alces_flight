# MIST Site 03: Executive Conclusion

**Bottom line:** Four separate things were reported at Site 03, and each has an ordinary explanation. **The signal** was real and probably came from a transmitter on the site. **The "haunted computers"** were incomplete records. **The AI's confidence** came from selective reporting. **The ghost moose** was a person, probably in costume. Location and one researcher's interest connect the 2021 signal to the 2024 intruder. That connection is suggestive but not proven.

---

## 1. What was actually observed

| Source | Observation (fact) |
|---|---|
| **2A Signal** (Slurm jobs 21, 42–45, 74, 82) | A recording of OBS-2021-0317-B (1400–1425.6 MHz, 600 s) was verified and rebuilt. It contains **a faint narrowband burst train at ~1409.4 MHz** that repeats every **~39 s or ~78 s**, together with six bright broadband sweeping arcs. |
| **2A vs 2021 timing record** | The **78 s** cadence matches **6 of 8** archived event times, with a mean error of 0.28 s. The **39 s** cadence matches **8 of 8**, but it predicts 8 events that the archive never recorded. The other candidate regions match only 2 or 3 of 8. |
| **2B Propagation** (27-run sweep, job 90) | The closest match to the archived receiver trace is an **off-axis source over open ground**: **North Service Yard** gives NRMSE **0.0135** and **South Equipment Compound** gives **0.0159**. A source in line with the receiver (Old Observatory) fits worst in open terrain (0.1166). A higher grid resolution did not improve the fit. |
| **2C AI audit** (600 records) | The 2021 classifier's true accuracy is **84.67%**. The report's **94.04%** can be reproduced exactly using only the **403 predictions made with ≥80% confidence**. TRANSIENT recall is **75%**. **67 errors** are RFI and TRANSIENT swapped with each other, and **24** wrong predictions had ≥80% confidence. Our retrained models reached 82.7% and 83.0%. |
| **2D Logs, 17 Mar 2021** | All six jobs completed. A second **Vale** login (session 117) came from **a different IP, `10.3.0.44`**, during the capture. The instrument-interface inventory returned **PARTIAL**. The archive manifest completed **OK at 09:07:14, before the capture ended at 09:10:00**. At 09:14 a configuration comparison failed: **baseline record missing**. |
| **2D Site, 2024–2026** | The service entrance by the computing annex had been **tampered with**, and the patrol found a light and fresh footprints. They reported a **tall figure, possibly with antlers**. Recovered in 2026: **a fur covering, two lightweight antler-shaped pieces**, a work light, size-11 boots, and straps. **Mercer was refused access to the annex or not authorised three times in 2024**, the last request pending on **9 Apr**, three days before the **12 Apr** break-in. |

## 2. Fact vs interpretation

| Claim | Status | Why |
|---|---|---|
| A periodic signal at ~1409.4 MHz exists in the 2021 data | **Fact** | It was found by two independent methods (candidate ranking and drift search) and matches the independent timing record. |
| Its true period is 78 s, not 39 s | **Open** | 78 s gives better precision. 39 s explains every archived time. Each needs an extra assumption: a phase jump, or gaps in the record. |
| The source was on the ground at Site 03 | **Interpretation (strong)** | An off-axis source over open ground fits the propagation model best. Low NRMSE is a numerical match, not proof. |
| It came from the North Service Yard rather than the South Compound | **Unresolved** | The two sites sit symmetrically about the receiver line, and their scores differ by only 0.0024. |
| "The AI confirmed a transient signal" | **Not supported** | 94% was measured on a filtered subset. The model's most common confusion is RFI vs TRANSIENT, which is exactly the question at issue. Mercer and the report itself both say a classification can't establish origin. |
| "The computers were haunted" | **Unsupported** | Every job completed. The anomalies are missing records, not misbehaving machines. Ellis asked people not to use this phrase. |
| Vale personally opened session 117 | **Likely** | Vale's 09:24 email describes requesting that inventory. Why it came from a different IP is unexplained. |
| An unauthorised person entered in April 2024 | **Fact** | Patrol report, tampered lock, and the contractor's confirmation in the Gazette. |
| The intruder wore antlers | **Interpretation** | The patrol said the antlers "may have been" there. The contractor declined to confirm. |
| The 2026 costume items were used in 2024 | **Interpretation** | There are no dates and no chain of custody. The field notes leave unrelated storage open. |
| Mercer was the intruder | **Not established** | Mercer had a motive pattern but no evidence places them on site. The register says it does not record attendance. |
| Ghost moose or Roman curse | **Unsupported** | The Gazette's own historian says there is "no archaeological evidence". |
| The site closed because of the observation | **Contradicted** | The closure notice cites infrastructure cost and says it is not an assessment of the observations. |

## 3. Where accounts agree and where they differ

**Agree**
- Vale's email and the system log: an inventory was requested during the observation and came back **partial**.
- Stone's email and the 09:14:02 log entry: the configuration **baseline was missing**.
- Our 2A analysis and the 2021 timing record: the same burst train to within **~0.3 s**.
- The patrol report and the 2026 inventory: a portable light, a tall figure possibly with antlers, then later **fur and antler-shaped pieces** found in storage.
- The Gazette and the security report: there was an **unauthorised entry**.

**Differ**
- **Mercer and the circulated report.** Mercer asked for the figures to go out "with the current reporting scope clearly identified", and Reed approved on condition "its limitations remain attached". The recovered report gives **94.04% with no scope**, and the ≥80% confidence filter is missing from it.
- **Vale vs Mercer (2021).** Vale said the observation was not "fully characterised" without a baseline. Mercer wanted to circulate results anyway. Stone recorded "differing views" and no final determination.
- **Patrol vs Gazette.** The patrol described a figure that was "unusually tall". A Gazette witness said "twelve feet, possibly fifteen".
- **The manifest and the capture.** The archive was declared complete **2 min 46 s before the capture finished**. Ellis's `archive-sync` at 09:11 may have finished the transfer, but no record confirms it.

## 4. What explains the reported activity

| Reported activity | Best explanation | Confidence |
|---|---|---|
| **The "mysterious signal" (2021)** | A **site-based or nearby transmitter** producing a regular ~39/78 s narrowband burst, received over open ground from a position off the receiver line. The **South Equipment Compound's environmental monitor** (`INF-SC-07`) was still active in 2021 and sits at a best-fit location. A periodic telemetry device of that kind could produce such a signal, but nothing ties this particular unit to the signal. Because the instrument configuration baseline is missing, **interference from local equipment cannot be ruled out**. | Medium |
| **The "haunted computers" (2021)** | **Incomplete record-keeping.** That covers a partial inventory, a missing baseline, a manifest written before capture ended, and sessions with no logout. Nothing failed. | High |
| **The "suspiciously confident" AI** | The headline accuracy was computed on **only the model's confident predictions**, and the limits on that figure were later dropped. The real figure is **84.67%**, and the model is weakest at telling RFI from TRANSIENT. | High |
| **The "ghost moose" (2024)** | **A person in a costume.** The evidence is a tampered lock, a work light, footprints, and later fur and antler pieces. The entry point was at the **computing annex**, which is next to the **North Service Yard**, the 2B best fit. Someone had repeatedly asked to inspect "equipment associated with the 2021 observation" there and been refused. **This suggests someone wanted to check the 2021 equipment. It does not identify who.** | Medium (person); Low (identity and motive) |

## 5. What remains uncertain

- Whether the burst period is **39 s or 78 s**, and whether the source was **north or south** of the receiver line.
- **Who owned the transmitter.** It could be site equipment, outside RFI, or something deliberate. No configuration baseline exists to check against.
- Who made the **unattributed 09:14 comparison request**. At that time only sessions 114 (Ellis) and 115 (Vale) were still open.
- Whether the 2026 items are **the same** ones seen in 2024, and **who** wore them.

> **Different events at Site 03 have different explanations.** The evidence supports a real, terrestrial-looking periodic signal, an over-sold AI result, gaps in the records, and a human intruder. It does **not** support a ghost, and it does not establish who sent the signal or who wore the antlers.
