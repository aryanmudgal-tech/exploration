# K13 validation: monitor of late-arriving manufacturer reports of medical-device problems

> **Correction, 2026-12-21.** A later check of 270 randomly drawn reports ([decisive check](decisive-check/README.md)) confirmed the count of late reports but not the explanation given here. About 42% (95% interval 39.6% to 45.6%) describe a look-back review by the manufacturer, which is not most of them. About 18% are back-reporting tied to a recall, and about 20% have no text in the public feed. Any wording here that says most late reports come from retrospective reviews is withdrawn.


Independent replication and stress test of the first analyst's numbers. All data were fetched on 2026-12-18 with new code (the first analyst's scripts were not read or reused).

Evidence labels: **VERIFIED** = source opened or computed today (URL given); **INFERENCE** = reasoned from verified facts; **SPECULATION** = guess.

Scope limits applied to everything in this folder: product-code and month or day level only; no manufacturer names or rankings; "late" means only "FDA received the report more than N days after the awareness date the manufacturer supplied". Nothing here is a finding that any reporting rule was broken.

## 1. Verdict in five lines

1. The first analyst's counts reproduce exactly under their definitions. Their "six months old" count used one fixed cutoff date for all eleven months, which undercounts the stated concept by about 92,000 reports.
2. The most feared objection (follow-up reports inflate lateness) does not hold. In openFDA one record is one initial report; follow-ups are stored in separate fields and records with follow-ups are almost all on time.
3. The method matches the BMJ 2025 study to within half a percentage point once the study's sample is matched. That sample is, in effect, the reports that never received a follow-up, which is about 64% of manufacturer reports; on the full population the lateness shares are lower.
4. The 2026 result is real in the data but very concentrated: five product codes hold 77.7% of the 181-day-plus reports, one code holds 46.7%, and 57.8% of those reports say in their own narrative that they come from a retrospective review.
5. The share of reports with no awareness date is not usable as a headline metric: ten receipt days in August and September 2026 have nearly every manufacturer report missing the date (a feed artifact, by inference), and the share fell from 13.3% to 0.4% after September 2026.

## 2. Data sources (all opened 2026-12-18)

| Source | URL | Use | Notes |
|---|---|---|---|
| openFDA device adverse-event API | https://api.fda.gov/device/event.json | all counts | `last_updated` 2026-12-09; 27,115,485 records; latest FDA receipt date 2026-11-30 |
| openFDA bulk download index | https://api.fda.gov/download.json | record-level sample | 380 partitions, about 19 GB zipped; three partitions (84 MB zipped, 123,687 records) downloaded |
| openFDA device recall API | https://api.fda.gov/device/recall.json | recall counts, join test | `last_updated` 2026-12-18; 60,043 records |
| openFDA device classification API | https://api.fda.gov/device/classification.json | product-code names | |
| openFDA field reference | https://open.fda.gov/fields/deviceevent.yaml | field meanings | |
| openFDA limits and parameters | https://open.fda.gov/apis/authentication/ and https://open.fda.gov/apis/query-parameters/ | rate limits | no key: 240 requests a minute, 1,000 a day per address |
| FDA MDR data files page | https://www.fda.gov/medical-devices/medical-device-reporting-mdr-how-report-medical-device-problems/mdr-data-files | bulk-file sizes, migration note | "Content current as of: 11/16/2026" |
| FDA AEMS page | https://www.fda.gov/safety/fda-adverse-event-monitoring-system-aems | migration status | "Content current as of: 03/11/2026" |
| Everhart et al., BMJ 2025, doi 10.1136/bmj-2024-081518 | full text via https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11898541/fullTextXML | calibration target | |
| Federal Register 83 FR 40973 (2018-17770) and 2024-19414 | https://www.federalregister.gov/documents/2018/08/17/2018-17770/ and https://www.federalregister.gov/documents/2024/08/29/2024-19414/ | summary-reporting schedule | text fetched through the Federal Register API |
| 21 CFR 803.3, 803.10, 803.19, 803.50, 803.56 | https://www.ecfr.gov/api/versioner/v1/full/2026-11-02/title-21.xml?part=803 | definitions | |

Access limitations recorded, not worked around:
- `https://www.accessdata.fda.gov/MAUDE/ftparea/*.zip` (the FDA bulk MAUDE files) answered HTTP 302 to an "abuse-detection-apology" page for a plain scripted request. The FDA bulk files were therefore not used. VERIFIED.
- openFDA refused `count` requests with `limit=1000` without a key (HTTP 403, `API_KEY_MISSING`); without `limit` a count returns the 100 most frequent terms (dates return every day). VERIFIED.
- openFDA returned HTTP 414 for a query string of about 7.5 KB, and HTTP 500 for `count` on `summary_report_flag`, `exemption_number`, `noe_summarized`. VERIFIED.

## 3. Field meanings (task 2a)

- `date_received`: "Date the report was received by the FDA." (openFDA field reference, VERIFIED.) In the bulk sample it equals `date_added` for 88 to 98% of manufacturer records. It is the receipt date of the initial report.
- `date_manufacturer_received`: "Date when the applicant, manufacturer, corporate affiliate, etc. receives information that an adverse event or medical device malfunction has occurred... For follow-up reports, the date that the follow-up information was received." (same source, VERIFIED.) The second sentence is the documented ambiguity.
- `type_of_report`: an array. In 2026, 3,287,781 of 3,287,803 manufacturer records carry "Initial submission" and 835,816 also carry "Followup". A follow-up is not a separate record. VERIFIED by count.
- `suppl_dates_fda_received`, `suppl_dates_mfr_received`: semicolon-separated dates of each follow-up, kept apart from the base dates. VERIFIED in records.
- `date_report`: is overwritten by follow-ups (later than FDA receipt in 76 to 88% of records with follow-ups, under 1% of records without). Do not use it for lateness. VERIFIED in the sample.
- `summary_report_flag`, `exemption_number`, `noe_summarized`, and the narrative opening "This report summarizes N malfunction events" (required by 83 FR 40973) are the only public markers of summary or exemption channels.

Record-level test (file `outputs/followup_check_sample.json`, 117,146 manufacturer records in three bulk partitions, not a random sample):

| Partition | Records with follow-up | Base awareness date equals last follow-up date | Base awareness date after FDA receipt | 181+ days, with follow-up | 181+ days, without follow-up |
|---|---|---|---|---|---|
| 2021 Q1 (part 6 of 6) | 8,079 of 20,885 | 429 (5.3%) | 31 (0.4%) | 20 (0.2%) | 2,749 of 12,806 (21.5%) |
| 2026 Q1 (part 9 of 9) | 14,296 of 48,363 | 225 (1.6%) | 4 | 174 (1.2%) | 6,336 of 34,067 (18.6%) |
| 2026 Q3 (part 13 of 13) | 12,046 of 47,898 | 111 (0.9%) | 1 | 186 (1.5%) | 8,100 of 35,852 (22.6%) |

Conclusion (INFERENCE from the table): follow-ups do not inflate the lateness count. Where a follow-up does overwrite the base awareness date, the effect is to make the report look on time or to give a negative lag, not to make it look late. "Initial reports only" is already what one record means.

## 4. Method

- Population: `report_source_code:"Manufacturer report"`, FDA receipt dates 2019-01-01 to 2026-11-30.
- Lag: `date_received` minus `date_manufacturer_received`, in calendar days, per record.
- Buckets: 0 to 30; 31 to 180; 181 or more; negative (awareness after receipt); missing awareness date. These are the BMJ study's categories.
- The API has no computed fields, so each bucket is counted exactly with one OR-clause per receipt day (`date_received:D AND date_manufacturer_received:[* TO D-181]`), one request per quarter, grouped by `date_received` (`scripts/lagq.py`). A single-day direct query matched the grouped result (4,091 = 4,091 for 2026-09-15).
- Second base for comparison: the same plus `type_of_report:"Initial submission"` and `summary_report_flag:N`. It differs from the first base by under 0.2% of late reports.
- Calibration base: manufacturer records with no "Followup" value and `summary_report_flag:N`, receipt 2019-09-01 to 2022-12-31.
- Feed-artifact rule: a receipt day with at least 1,000 manufacturer reports of which at least 90% have no awareness date.
- Burst rule (illustrative only): monthly 181+ count above the trailing 12-month median plus 3 scaled MADs and at least twice that median.

About 500 API requests were made in total, all cached.

## 5. Replication of the first analyst's claims

| Claim | Their number | This replication | Status |
|---|---|---|---|
| Records in openFDA device events | about 27.1 million | 27,115,485 | REPRODUCED |
| Manufacturer reports received January to November 2026 | 3,287,803 | 3,287,803 | REPRODUCED |
| Awareness date at least six months older than FDA receipt | 366,174 (11.1%) | 366,174 with their filter (awareness between 2000-01-01 and 2025-06-30, applied to all months). Per-record lag of 181 days or more: **458,568 (13.9%)** | PARTLY: number reproduced, definition does not measure the stated concept |
| No awareness date | 431,929 (13.1%) | 431,929 (13.1%). Of these, 167,091 fall on ten feed-artifact days and 269,681 are one product code | REPRODUCED, but not interpretable as stated |
| September 2026 burst | 73,568 | 73,568 with their filter. Per-record 181+: **93,673 (23.2% of 403,225)**; August 83,790 (20.5%); January 62,486 (22.8%) | PARTLY |
| Recall API records / open / open and initiated before 2022 | 60,043 / 14,906 / 1,960 | 60,043 / 14,906 / 1,960. The 1,960 product-level records are 779 distinct recall events | REPRODUCED |

## 6. Series 2019 to 2026 and calibration (task 2c)

All manufacturer reports, by FDA receipt year (`outputs/yearly_summary.csv`; monthly in `outputs/monthly_series.csv`; daily in `outputs/daily_all_mfr.csv`):

| Year | Reports | 0 to 30 days | 31 to 180 | 181+ | No awareness date |
|---|---|---|---|---|---|
| 2019 | 1,294,599 | 87.5% | 7.3% | 1.5% | 3.7% |
| 2020 | 1,508,418 | 82.0% | 3.3% | 1.0% | 13.7% |
| 2021 | 1,904,866 | 75.0% | 3.5% | 7.2% | 14.3% |
| 2022 | 2,804,768 | 76.4% | 3.2% | 10.2% | 10.0% |
| 2023 | 2,159,105 | 77.0% | 1.8% | 4.1% | 17.1% |
| 2024 | 2,449,746 | 73.7% | 2.2% | 5.8% | 18.2% |
| 2025 | 2,684,274 | 77.7% | 1.4% | 4.3% | 16.7% |
| 2026 (Jan to Nov) | 3,287,803 | 71.2% | 1.7% | 13.9% | 13.1% |

Calibration against the BMJ study, receipt 2019-09-01 to 2022-12-31 (`outputs/bmj_calibration.json`):

| | Reports | 0 to 30 | 31 to 180 | 181+ | Missing or invalid |
|---|---|---|---|---|---|
| BMJ 2025, published | 4,432,548 | 71.0% | 4.5% | 9.1% | 15.5% |
| This work, records with no follow-up, not summary | 4,302,464 | 70.5% | 4.4% | 9.2% | 15.9% |
| This work, all manufacturer reports | 6,779,618 | 77.5% | 4.0% | 6.6% | 11.9% |

INFERENCE: the paper's "initial reports" sample corresponds to records that had no follow-up at download time (the paper reports 4,528,153 before exclusions; today 4,364,587 records in that window have no follow-up, and 2,415,031 have one; event-type counts match within about 3%). The match validates the lag method. It also means the paper's percentages describe about two thirds of manufacturer reports, the two thirds with more lateness. A monitor should use all manufacturer records and say so.

## 7. Stress tests on 2026 (tasks 2b, 2d)

File `outputs/breakdown_2026.json`.

- **Concentration.** Of the 458,568 reports with lag of 181 days or more: QBJ 214,262 (46.7%), OSR 58,103 (12.7%), QLG 55,191 (12.0%), PZE 15,247 (3.3%), QFG 13,493 (2.9%). Top five: **77.7%**. Names of these codes are in `outputs/product_code_names.json` (three are continuous glucose monitoring codes). The top five codes change every year (2019: 50.8%; 2021: 92.2%; 2022: 88.9%; 2025: 75.3%). 42.2% of the year's 181+ reports arrived on 30 receipt days.
- **Event type.** 445,569 malfunction (97.2%), 12,276 injury, 479 death. Of 11,837 manufacturer death reports, 479 (4.0%) had lag of 181+ days and 1,343 (11.3%) more than 30.
- **Summary and exemption channels.** Only 11,579 of 3,287,803 reports carry any public marker (summary flag Y 4,739; non-blank exemption number 10,234; narrative "report summarizes" 1,803). Among them 787 have lag 181+, which is 0.17% of all 181+ reports. The summary-reporting schedule in 83 FR 40973 allows up to about 122 days (aware 1 October, due 31 January), so it can explain the 31 to 122 day range (45,620 reports in 2026) but not 181+.
- **Retrospective reviews.** 265,003 of the 458,568 (57.8%) contain the word "retrospective" in the narrative; 178,940 contain the phrase "retrospective review". Sampled narratives say the complaint was reassessed as reportable after a retrospective review linked to a corrective-action process. The reports themselves therefore state an explanation for most of the 2026 volume. Whether that explanation changes the regulatory position is not something public data can settle.
- **Legal sources.** 307 of the 181+ reports mention litigation, lawsuit, attorney, plaintiff or legal. Public structured fields cannot isolate litigation-driven batches (no attorney occupation value appears in 2026 manufacturer reports).
- **Remedial action.** 153,714 of the 181+ reports (33.5%) list "Recall" as a remedial action.
- **Threshold sensitivity.** More than 30 days: 515,975; more than 33: 497,920; more than 122: 470,355; more than 180: 458,568; more than 365: 303,846; more than 730: 135,146.
- **Feed artifacts** (`outputs/bursts_and_artifacts.json`). Ten days (2026-08-19 to 08-24 and 2026-09-03 to 09-06) hold 169,270 manufacturer reports of which 167,091 have no awareness date, across more than 100 product codes per day in the sample. One earlier day (2024-04-19) shows the same pattern. Excluding these days, 2026 missing share is 8.5% and the 181+ share is 14.7%. Missing share January to July 2026: 13.3%; October to November 2026: 0.4%. For the dental-implant code DZE the missing share went from 78% in June 2026 to 1% in October 2026.
- **Recall join.** `product_code` is missing on only 359 of 60,043 recall records, so a product-code and month join is feasible; QBJ, QLG and QFG have recall records initiated in 2025 and 2026, OSR and PZE have none (`outputs/recall_checks.json`). A join at product-code level shows co-occurrence only.

## 8. Migration status (task 2e)

- VERIFIED: the FDA MDR data files page says "In 2026, the data in the MAUDE Database will become available in the FDA's Adverse Event Monitoring System (AEMS)."
- VERIFIED: openFDA device events were still updated on 2026-12-09 and include receipts to 2026-11-30 with both date fields.
- VERIFIED in the bulk sample: report keys jump from about 25.9 million to 50,000,018 and above for receipts from 2026-07-16; the feed-artifact days and the collapse of the missing-date share follow within weeks.
- Trade press (Emergo by UL, published 2026-05-07, updated 2026-06-29, read through a summarising tool) reported that FDA expected to replace MAUDE with AEMS by 2026-07-20. INFERENCE: the key change marks that cutover.
- NOT FOUND: any FDA or openFDA statement on whether the openFDA device-event endpoint or the bulk files continue long term. The openFDA updates page has no notice about it. Continuity is unresolved.

## 9. Definitions a first public version should use

1. Unit: one openFDA record with manufacturer source. State that this is one initial report and that follow-ups are not counted.
2. Lag: FDA receipt date minus the awareness date supplied by the manufacturer, per record, calendar days.
3. Headline bucket: 181 days or more. Show 31 to 122 and 123 to 180 separately and label the first as overlapping with permitted quarterly summary reporting.
4. Denominator: all manufacturer reports for that product code and receipt month, with the count of undated reports shown beside it, never folded in.
5. Exclude and list feed-artifact days. Mark a structural break at 2026-07-16.
6. Report by product code and receipt month only, with the share of reports that self-describe as retrospective review, the share listing a recall as remedial action, and any recall records for the same code.
7. Wording: "reports FDA received more than 180 days after the awareness date the manufacturer supplied". No "violation", "illegal", "concealed", and no all-industry percentage as the headline.
8. Freeze and publish a snapshot date with every figure; the feed revises history.

## 10. Caveats

- Counts are of reports, not events or patients; the API results are unvalidated per the openFDA disclaimer.
- Awareness dates are self-reported and missing for 13% of 2026 reports.
- Product-code counts can count a multi-device report under more than one code. Top-five figures rely on the 100 most frequent codes per quarter.
- The three bulk partitions are not a random sample; they are used for within-partition comparisons only.
- The inference about the BMJ sample rests on matching counts, not on reading the paper's code.
- December 2026 receipts were not yet in the feed.

## 11. How to re-run

Python 3 standard library only. Run from an empty working directory; set `K13_CACHE` to a cache folder if wanted.

```
python3 -I scripts/series.py OUTDIR              # about 225 requests, 12 minutes
python3 -I scripts/replicate_claims.py OUTDIR
python3 -I scripts/bmj_calibration.py OUTDIR     # about 50 requests
python3 -I scripts/breakdown.py OUTDIR           # about 110 requests
python3 -I scripts/narrative_terms.py OUTDIR
python3 -I scripts/recall_checks.py OUTDIR
python3 -I scripts/bursts.py OUTDIR              # offline
# optional record-level check (downloads are about 84 MB, keep them outside the repository):
python3 -I scripts/slim_bulk.py slim.tsv PART1.json.zip PART2.json.zip PART3.json.zip
python3 -I scripts/followup_check.py slim.tsv OUTDIR/followup_check_sample.json
```

Partitions used: `2021q1/device-event-0006-of-0006`, `2026q1/device-event-0009-of-0009`, `2026q3/device-event-0013-of-0013` under `https://download.open.fda.gov/device/event/`. The whole run stays under the keyless limit of 1,000 requests a day only if nothing else on the same address is using openFDA. `outputs/bmj_calibration.json` also contains an "all manufacturer reports" block that was added from `yearly_summary.csv` after the script ran.
