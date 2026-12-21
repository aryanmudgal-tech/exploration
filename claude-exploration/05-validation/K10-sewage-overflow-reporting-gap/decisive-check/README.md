# K10 decisive check: is the missing size of Georgia's sewage spills real?

Checked on 2026-12-21. All sources were opened that day unless a line says otherwise.

**Answer: NO. The gap is not real in EPA's holdings as a whole.** The size is blank in one EPA file and present in another.

- In EPA's sewer overflow and bypass file, 0 of 1,357 Georgia events have a volume or a flow rate. That blank is complete, and it is not a one-day download fault.
- EPA's ICIS-NPDES national data set, a separate public download, lists the same spills as "single-event violations". Their comment field usually states a quantity. Matched on permit and date, it supplies an amount for 1,020 of the 1,357 events (75 percent).
- Where Georgia's own list and EPA's comment both give an amount, the two numbers are identical on 174 of 184 permit-days.
- The launch finding cannot be published as worded. A narrower one can (see "What this does to the launch finding").

A "permit-day" is one permit on one start date. Labels: **VERIFIED** means read in the source on 2026-12-21, with the source key in brackets. **INFERENCE** means reasoned from verified facts.

## The question

EPA's overflow file shows no volume and no flow rate for any Georgia event, while Georgia's own list gives a quantity for most rows. Is that a real gap in what EPA holds, or an artefact of using one file?

## Method

1. Measure how complete the blank is: by permit, quarter, report version and dated copy of the file.
2. Look for the same events in a second EPA source, and test whether an amount is there.
3. Compare those amounts with Georgia's own published lists, with two controls for chance.
4. Repeat the test for the other states that use the same submission route.
5. Read what the federal rule and EPA's technical documents say about the volume field.

## Results

### 1. The blank in the overflow file is complete

All VERIFIED [C1, C2, C3].

| Test | Result |
|---|---|
| Georgia events with a volume or a rate, current file | 0 of 1,357 |
| Same, file with all report versions | 0 of 1,357 |
| Georgia permits with any volume or rate | 0 of 95 |
| By start year | 0 of 368 (2025), 0 of 989 (2026) |
| By quarter received | 0 in each of 7 quarters |
| Copy of 2026-09-16 | 0 of 1,092 |
| Copy of 2026-10-29 | 0 of 1,200 |
| Copy of 2025-09-18 | no Georgia events in the file yet |

Other Georgia fields do arrive: duration on 1,357 of 1,357 events, cause on 1,285, corrective action on 1,346 and receiving water on 1,354.

### 2. A second EPA file has the amounts

The ICIS-NPDES data set has a table of single-event violations. EPA says such violations can include sewer overflows [C5]. Since 2025-04-01, most Georgia rows there carry a comment in the form "QUANTITY: 500; LATLONG: ...". The earliest such comment and the earliest Georgia event in the overflow file have the same date, 2025-04-01.

| Test | Result |
|---|---|
| Overflow-file events with a violation on the same permit within one day | 1,328 of 1,357 (98%) |
| Permit-days with an amount in a violation comment, same date | 1,017 of 1,101 (92%) |
| Events that can take their own amount, same date | 1,020 of 1,357 (75%) |
| Same, allowing one day either side | 1,060 of 1,357 (78%) |

All VERIFIED [C1, C4]. "Own amount" means each violation row is used once. A separate recount in SQL gave the same 1,017 and 1,020.

EPA's Envirofacts data service is a third public route to the same table. Of 12 violation rows sampled at random, it served 11, all with the same amount as the bulk file. Those rows were created 2 to 13 days after the spill. Several were updated later, so this does not prove the amount was there from the first day. VERIFIED [C6].

### 3. They are the state's numbers

Six of Georgia's dated 30-day lists were used, from 2026-01-05 to 2026-12-21. Two "zero" amounts were removed, because Georgia says zero means "not determined" [C7].

| Test | Result |
|---|---|
| State permit-days with an amount | 192 |
| Of those, EPA's violation comment also has an amount | 184 of 192 (96%) |
| Identical number on both sides | 174 of 184 (95%) |
| Of the 184, also in the overflow file, where the volume is blank | 162 |
| Of those 162, identical number in the violation comment | 152 (94%) |

All VERIFIED [C1, C4, C7].

**Controls for chance.** Shuffling the EPA amounts between permit-days gave 2 identical pairs on average (at most 9) instead of 174. Moving the dates by 7, 14 or 28 days cut the match rate from 92 percent to about 25 percent. For permits with fewer than 20 events it fell from 89 percent to 2 percent or less.

### 4. What is still missing for Georgia

337 of the 1,357 events (25 percent) have no amount of their own in either file. Of these, 262 fall on days when the same permit had several spills. VERIFIED [C1, C4].

EPA's batch rules reject a second new violation row for the same permit, violation code and date [C8], and Georgia's 1,632 rows since 2025-04-01 are all distinct on those three fields [C4]. On 31 such days that could be tested against Georgia's lists, the EPA comment held one spill's amount on 28 and neither one spill's amount nor the total on 3.

### 5. Other states on the same route

EPA's file marks how each report arrived. Three states' own systems feed it: Georgia, Arizona and Kentucky. Extreme-event reports are set apart below because EPA's guide omits the volume for them [C9].

| Source | Events where a volume is expected | With volume or rate in the overflow file | Amount found only in EPA's violation comments | No size found |
|---|---|---|---|---|
| EPA's own reporting tool | 4,301 | 4,301 (100%) | not tested | 0 |
| Georgia | 1,357 | 0 | 1,020 | 337 |
| Arizona | 228 | 0 | 0 | 228 |
| Kentucky | 43 | 19 | 0 | 23 |

VERIFIED [C1, C4]. One more Kentucky event states an amount in its description text. Whether Arizona holds volumes itself was not checked.

### 6. What the rule and EPA's documents say

- The volume in gallons is one of the data elements states share with EPA for each overflow event. It may be left blank when an extreme weather event causes overflows too numerous to count. VERIFIED [C10, Appendix A, Table 2].
- EPA's template for state developers links both the volume and the rate field to that data element, yet marks each as optional in the file format. EPA states that fields linked this way are required even where the format does not enforce them. VERIFIED [C16].
- The date for overflow event reports is 2025-12-21. States send the data within 40 days of receiving a report. EPA may approve later dates, up to 2028-12-21. VERIFIED [C10, sections 127.16, 127.21, 127.23, 127.24].
- EPA's list of approved later dates (updated 2026-12-01) has no entry for Georgia, Arizona or Kentucky. VERIFIED [C11].
- EPA's Phase 2 dashboard lists the overflow report application as not deployed for Georgia and Kentucky, and as deployed for Arizona since 2020-01-01. VERIFIED [C12]. Georgia events are already arriving, so that status may lag, or the feed may not be regarded as final (INFERENCE).
- EPA describes the overflow data set as still in development. VERIFIED [C13].

This check does not assess whether anyone met a requirement.

### 7. Which explanation fits

| Explanation | Verdict |
|---|---|
| Never submitted to EPA | Contradicted for about three quarters of events. The amount is in EPA's violation table, on rows whose agency type is "State". |
| Submitted but not shown in this file | This is what the public record shows. |
| Mapping fault | The likeliest cause (INFERENCE). The amount goes into a comment on one record and does not reach the volume field of the other. |

Evidence for a mapping fault:

- Georgia's reporting form asks for a discharge volume and a structure type [C14]. Both are blank in EPA's overflow file on all 1,357 events, although the free text for "other" structures arrives on 205.
- The wet-weather flag is "N" on all 1,357 Georgia events, including all 69 with a weather-related cause. For EPA's own tool it is "Y" on 1,262 of 1,302 such events [C1].
- Kentucky's volumes do arrive by the same route, so EPA's column works for it [C1].
- EPA's published schema lets a report omit the whole volume block [C15]. That part of the schema was last modified in June 2024, before Georgia's first event. EPA's guide says the receiving system accepts every file that passes the schema check and does not yet return a response file [C8]. An omission would therefore not be flagged (INFERENCE).

**Still unknown:** which side drops the number. The state system may leave it out, or EPA's loading step may lose it. The submitted files are not public, so public sources cannot settle this. The evidence leans toward the sending side (INFERENCE).

## What this does to the launch finding

**Withdraw:** "Georgia's spills reach EPA's national file without their size." A reader with the ICIS-NPDES download could rebut it quickly.

**Safe replacement:** "EPA's sewer overflow file gives no size for any of 1,357 Georgia spills. Another EPA file holds the amount, in a comment, for about 1,020 of them."

- **It is a smaller story.** It is about where a number is stored, not whether EPA has it. One mapping fix could end it.
- **It is more useful to data users.** The amounts can be recovered with a join, and EPA's page for the overflow file does not mention the violation table [C13].
- **The file-level contrast got stronger.** Reports through EPA's own tool have a size in 4,301 of 4,301 cases, against 19 of 1,628 from state systems.
- **The deep dive's stop rule is half met.** It says to stop at the status table if the size finding is an artefact *and* no other field-level difference is found. The first half is now true. The second is not, given Arizona, the wet-weather flag and the lost same-day spills.
- **One route to the deep dive's pass condition is closed.** That route was to have the missing volumes confirmed by an agency or a second EPA source. The second source shows most of them present. The other route, a documented reason for at least 90 percent of unmatched rows, is untouched by this check.

## Corrections to earlier notes in this repository

- **"Arizona 0 of 33" should be 0 of 228.** The earlier count dropped 224 Arizona events because their requirement code is labelled "Anticipated bypass notice". By report type, 221 of them are standard event reports and 3 carry an unrecognised type code. The 33 it kept were 29 extreme-event reports, which need no volume, and 4 bypass notices.
- **"19 of 1,433" should be 19 of 1,628**, and Georgia is 83 percent of that group, not 95 percent.
- **The single-event violation table was not considered** in the earlier K10 notes.

## Limits

- The violation comment gives no unit. Gallons is inferred from the identical numbers in Georgia's list, which is in gallons.
- Matching uses permit and date. On days with several spills it cannot prove which spill an amount belongs to.
- Amounts are as entered and were not validated.
- Georgia's six lists cover only parts of the period.

**Access limits**

- EPA's ECHO web services and detailed facility report pages were not opened, because their robots.txt files disallow automated access. Their public documentation lists no overflow-event service.
- The eCFR site returned a CAPTCHA page. The rule was read in the 2025 printed edition on GovInfo instead.
- GovInfo's API was over its shared limit and was not used.
- One page on enviro.epa.gov was requested once, at the same moment as the robots.txt file that disallows it. It held no data and nothing from it is used.
- The echo.epa.gov site asks for 10 seconds between requests. A final check that the links in this file respond made five small requests to it about 3 seconds apart, which was too fast. The data downloads kept to the 10 seconds.

## How to re-run

Needs `curl`, `unzip`, `shasum` and Python 3 (standard library only). From this folder:

```sh
sh scripts/fetch.sh  /path/to/downloads            # about 23 MB, with pauses between requests
sh scripts/run_all.sh /path/to/downloads outputs   # writes every table used above
```

The full chain was run from an empty folder on 2026-12-21. EPA refreshes these files often, so later totals will differ. Hashes of the files used are in `outputs/sha256_inputs.txt`.

- Headline counts: `outputs/size_by_source.csv`, `outputs/size_by_start_quarter.csv`, `13_event_level_summary.txt`
- State comparison and controls: `07_three_way.txt`, `14_controls.txt`
- What is still missing: `11_multispill_days.txt`, `16_what_is_left.txt`
- `txt.py`, `docx_txt.py`, `xlsx_dump.py` and `det_rows.py` are readers for EPA's documents and are not part of the run.

Outputs are totals only. Addresses are replaced by a digest when Georgia's lists are read, and no permit numbers are written.

## Sources

| Key | Source | URL |
|---|---|---|
| C1 | EPA overflow and bypass file, current versions (file dated 2026-12-21) | https://echo.epa.gov/files/echodownloads/current_sewer_overflow_and_collection_systems_tables.zip |
| C2 | Same, all versions (file dated 2026-12-21) | https://echo.epa.gov/files/echodownloads/all_sewer_overflow_and_collection_systems_tables.zip |
| C3 | Internet Archive copies of C1: 20250918205510, 20260916220830, 20261029063302 | https://web.archive.org/web/20260916220830id_/https://echo.epa.gov/files/echodownloads/current_sewer_overflow_and_collection_systems_tables.zip |
| C4 | ICIS-NPDES national data set, table NPDES_SE_VIOLATIONS.csv (file dated 2026-12-20) | https://echo.epa.gov/files/echodownloads/npdes_downloads.zip |
| C5 | EPA, Known Data Problems (updated 2026-11-12) | https://echo.epa.gov/resources/echo-data/known-data-problems |
| C6 | EPA Envirofacts data service, table icis.icis_npdes_violation | https://data.epa.gov/dmapservice/icis.icis_npdes_violation/1:3/json |
| C7 | Georgia EPD, sewage spills report page and dated lists | https://epd.georgia.gov/watershed-protection-branch/wastewater/sewage-spills-report and https://epd.georgia.gov/document/document/sewagespillsreport20261221/download |
| C8 | EPA, ICIS-NPDES batch user guide (rule SEV030; section 6.1) | https://www.exchangenetwork.net/schema/ICIS/5/ICIS-NPDES_Batch_User_Guide_v5.16.docx |
| C9 | EPA, example XML document (section 51) | https://www.exchangenetwork.net/schema/ICIS/5/ICIS-NPDES_Example_XML_Instance_Document_v5.16.docx |
| C10 | 40 CFR part 127, 2025 edition | https://www.govinfo.gov/content/pkg/CFR-2025-title40-vol24/pdf/CFR-2025-title40-vol24-part127.pdf |
| C11 | EPA, approved alternate Phase 2 deadlines (updated 2026-12-01) | https://www.epa.gov/compliance/approved-alternate-phase-2-compliance-deadlines |
| C12 | EPA, Phase 2 implementation dashboard (refreshed 2026-12-21) | https://edap.epa.gov/public/extensions/eRule_Phase2/eRule_Phase2.html |
| C13 | EPA, overflow download summary (updated 2025-06-25) | https://echo.epa.gov/tools/data-downloads/sewer-overflow-download-summary |
| C14 | Georgia EPD, spill e-reporting guidance (July 2025) | https://epd.georgia.gov/document/document/geos-spill-e-reporting-public-guidance-last-updated-july-2025/download |
| C15 | EPA, ICIS XML schema v5.16 | https://www.exchangenetwork.net/schema/ICIS/5/ICIS_Schema_v5.16.zip |
| C16 | EPA, article on overflow payloads, with the data exchange template of 2026-11-30 attached | https://usepa.servicenowservices.com/oeca_icis/en/information-related-to-sewer-overflow-and-potw-payloads?id=kb_article_view&sys_kb_id=aa2f11961b346a1c9ee5404fe54bcbd6 |
