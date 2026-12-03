# MIST Site 03 — Evidence Analysis

Source: the 14 files in `archive/`. They describe three connected episodes: an observation on 17 March 2021 whose records were left incomplete, the site's closure in 2021–22, and an "antlered figure" break-in in April 2024. Items found in September 2026 are the last piece. This analysis keeps what the records show separate from what can only be inferred.

## 1. What was observed (direct records)

**17 March 2021, the observation day** (`authentication.log`, `system-events.log`, `scheduler-accounting.csv`)

- Logins: Ellis at 08:34 from `.12`, Vale at 08:58 from `.18`, and Mercer at 09:00 from `.21`. A second Vale session (117) opened at 09:04:07 from **a different address, `10.3.0.44`**, and closed after 2½ minutes.
- During session 117, an inventory of the `instrument-interface` configuration was requested and came back **`status=PARTIAL`**.
- The archive manifest for dataset OBS-2021-0317-B finished `OK` at **09:07:14**, but the capture job (`obs-capture`) didn't finish until **09:10:00**. The data was staged and listed before the observation had ended.
- At 09:14:00 someone requested a configuration comparison, and it failed because the **baseline record was missing**. No user is recorded for that request. Mercer had logged out at 09:13. Sessions 114 (Ellis) and 115 (Vale) have no logout recorded.

**12 April 2024, the security incident** (`site03-security-incident-2024.txt`)

- The service entrance near the former computing annex was found unlocked, and the lock showed signs of tampering.
- A portable light had been set up near the entrance, and there were fresh footprints.
- The patrol reported a figure that looked "unusually tall" and "may have been wearing" an antler-shaped head covering.
- Stored items appeared to have been moved. No major equipment was missing, and no one was identified.

**21 September 2026, the recovery** (`site03-recovery-inventory-2026.txt`)

- Recovered: a large fabric covering with synthetic fur, two lightweight antler-shaped pieces, a work light of unknown ownership, muddy boots (about UK size 11), and some cables and straps.

## 2. Facts vs. interpretations

| Statement | Status |
|---|---|
| A Vale login came from a second IP during the observation | **Fact** (log) |
| Vale personally made that login | **Interpretation.** It's supported by Vale's 09:24 message ("I requested an inventory during the observation… partial"), but it's also consistent with someone else using Vale's key |
| The 2021 configuration baseline is missing | **Fact** (log, and Stone's 2021-03-18 message) |
| "The computers were haunted" | **Interpretation.** Ellis explicitly asked people not to say this. Incomplete inventory records explain the symptoms |
| Someone got in without authorisation in April 2024 | **Fact.** Tampered lock, light, footprints; contractor confirmation quoted in the Gazette |
| The intruder wore antlers | **Interpretation.** The patrol's wording is "appeared" and "may have been" |
| The 2026 costume items are the ones used in 2024 | **Interpretation.** Nothing links them: the deposits aren't dated, there's no chain of custody, and 2.5 years passed |
| The boots are "likely men's" | **Interpretation.** Size alone doesn't establish who wore them |
| Ghost moose or a Roman curse | **Unsupported.** The tabloid's own historian says there is "no archaeological evidence" |
| Site 03 closed because the observation was rejected | **Contradicted.** The closure notice says the decision is about infrastructure cost and "should not be interpreted as" a judgement on the observations |

## 3. Disagreements and inconsistencies

**Between people (2021):**

- **Vale:** without a configuration baseline, the observation is not "fully characterised".
- **Mercer:** circulate the preliminary classifier results now, with their scope stated, while also saying they are not independent confirmation of the signal's origin.
- **Reed:** approved circulating the summary, but "not approval of a final explanation".
- **Stone:** "differing views" about whether the review can be closed; no final determination was recorded.

**Between records:**

- **Building B-03 has three different stories.** It is "Computing Annex, RETIRED" in `site03-buildings.csv` and "Annex 03" in the 1987 site plan. In 2024 it still existed: Mercer's March request and the incident report both refer to it. It is **missing from the 2026 survey**. The other two missing buildings, B-02 and B-06, are recorded as DEMOLISHED; B-03 isn't. Either the survey left it out, or it was demolished after 2024 without a record.
- **The manifest was finished before the capture.** The archive manifest completed about 3 minutes before `obs-capture` ended, so the archived dataset may be incomplete.
- **Minor:**
  - Job 41022 shows 08:50:58 (dispatch) in the system log and 08:51:04 (start) in the accounting file. This is probably queue delay.
  - The accounting CSV timestamps have no timezone.
  - Asset IDs use `NSY` while the facility code is `S03-NY`. This is the kind of thing Ellis meant by "inventory references… require reconciliation".
- **The 2024 light vs. the 2026 light:** the 2024 report says a light was set up at the entrance but doesn't say whether it was removed. The 2026 work light (Item 02) might be the same one or might not.

## 4. What might explain the 2024 activity

1. **A person in a costume, trying to get into the computing annex** (most consistent with the physical evidence). The forced lock was at the annex entrance; a light was brought in; items were moved but not taken. Antlers would add height, which explains "unusually tall". The costume might have been meant to scare off witnesses or to play on the local legend.
2. **Someone after the missing 2021 records.** This is circumstantial only. Mercer applied three times in 2024: deferred, then refused specifically for the computing annex, then a request still *pending* three days before the break-in. The stated aim each time was to verify the "historical equipment configuration and archived observation records", which is exactly the baseline that went missing. That gives a motive and a location match, but **nothing puts Mercer or anyone else at the site.**
3. **A prank or local thrill-seekers.** The Gazette's own "amateur dramatics" line fits this. The costume may also have been dumped later, after the publicity.
4. **The costume is unrelated stored material.** The 2026 notes explicitly leave open "previous authorised activities… or unrelated storage".
5. **An authorised visitor who was misidentified.** Unlikely: no approved visit falls near 12 April (Stone was approved for February, Vale for January and May). Also, the register doesn't record who actually turned up.

The 2021 "haunted computers" episode is best explained by incomplete inventory and configuration records, together with a manifest generated before the capture finished. Nothing in the files suggests a cause beyond that.

## 5. What would settle the open questions

- Find out whether B-03 still exists, and correct the 2026 survey if it does.
- Check whether the 2026 work light matches the one recorded in 2024.
- Look for the configuration baseline among the computing equipment recovered in 2026.
- Find the outcome of Mercer's April 2024 request, and any patrol or CCTV logs from around 12 April.
- Find out which session issued the 09:14 comparison request, and why `10.3.0.44` was used.
