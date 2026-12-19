# K02 validation: PREA audit report corpus (independent replication and stress test)

Work date: 2026-12-18. All sources were opened on that date unless stated.
Labels: VERIFIED (opened or computed today, source given), INFERENCE (reasoned from verified facts), SPECULATION, NOT VERIFIED.

This folder holds aggregate results only. It contains no auditor names, no facility names, no audit numbers and no narrative text from reports. Nothing here says that any audit, auditor, agency or facility did anything wrong: the numbers describe what public documents state.

## 1. What was computed

1. A fresh pull of the National PREA Resource Center audit directory (state-by-state CSV export) and directory-level counts (audits, statuses, auditor-name concentration, onsite spans).
2. A re-parse, with a new parser, of the first analyst's five-state report sample (DE, ME, NH, SD, VT; 84 reports).
3. A new sample of 232 final audit reports from eight state-by-facility-type strata that the first analyst did not touch, including three large systems (California prisons, New York prisons, Texas jails).
4. Ten reports read by eye against the parser; three pages rendered to images to check the payer field.
5. Comparison with the Bureau of Justice Statistics (BJS) Survey of Sexual Victimization and with the PREA Auditor Handbook's numeric requirements.

## 2. Data sources (all accessed 2026-12-18)

| Source | URL | Used for |
|---|---|---|
| PREA Resource Center, Directory of PREA Audits | https://www.prearesourcecenter.org/audit/directory | page count, status-filter counts |
| Same, CSV export by state (`?d=XX&_format=csv`) | https://www.prearesourcecenter.org/audit/directory/prea-audits.csv | directory rows |
| Same, final-report ZIP export (`?d=XX&c=TYPE&field_audit_completion_status_value_1[Completed]=Completed&_format=audit_zip`) | https://www.prearesourcecenter.org/audit/directory/prea-audits.zip | report PDFs |
| robots.txt of that site | https://www.prearesourcecenter.org/robots.txt | does not disallow `/audit/` |
| PREA Auditor Handbook v2.1 (Nov 2022; PDF dated 2022-12-23) | https://bja.ojp.gov/doc/prea-auditor-handbook.pdf | interview minimums (tables 2-5), time estimate (table 6) |
| BJS, Sexual Victimization Reported by Adult Correctional Authorities, 2021-2022, Statistical Tables (NCJ 310551, Oct 2026, revised 2026-11-19) | https://bjs.ojp.gov/document/svraca2122st.pdf | national and state-system counts |
| BJS, PREA Data Collection Activities, 2025 (NCJ 311083, Mar 2026) | https://bjs.ojp.gov/document/pdca25.pdf | status of later collection years |
| BJS Survey of Sexual Victimization page | https://bjs.ojp.gov/data-collection/survey-sexual-victimization-ssv | list of publications |
| 28 CFR 115.87, 115.89, 115.401, 115.403, 115.404 (eCFR, version 2026-06-01) | https://www.ecfr.gov/current/title-28/part-115 | legal definitions |

Access limits met (not worked around):
- The unfiltered CSV export returned HTTP 500. State-filtered exports returned 200 for all 62 jurisdiction codes (10 were empty).
- Each audit page links its report on `prearesourcecenter.my.salesforce.com`, whose robots.txt disallows all paths for generic crawlers. Those links were not fetched. Only the directory's own ZIP export was used.
- NACJD/ICPSR pages (where BJS says codebooks and datasets live) returned HTTP 403 (browser challenge). Whether facility-level Survey of Sexual Victimization files are public or restricted is NOT VERIFIED.
- The directory's two date filters both act as lower bounds, so a date window cannot be requested; strata were chosen by state and facility type.

## 3. Method

Directory. 62 state/territory exports, 1.5 s apart; rows concatenated; audit numbers checked for uniqueness. "Completed" means `Completion Status == "Completed"` exactly. Auditor concentration uses the exact string in the `Auditor` column (one name per row; normalising case and punctuation gives the same 167). Onsite span = end date minus start date plus one (calendar days, not working days).

Report sample. Eight strata fixed before looking at any report: CA Lockup, CA Prison, IL Jail, NY Prison, OH Juvenile, OK Prison, TX Jail, WA Community Confinement, completed audits only. Every report the ZIP returned was used (a census inside each stratum). This is not a random national sample.

Parser (`scripts/04_parse_reports.py`). Input is `pdftotext -layout` text. Fields are located by question wording, not question number. Table cells are integers or "not stated" (the form tells auditors to type "X" when information cannot be provided). Two templates are handled: the Online Audit System report (PDF producer "Prince") and an older Word-form report. Reports with an agency-level section carry two findings blocks, which are added.

Definitions used:
- standards exceeded / met / not met: the counts printed in the report's findings summary (cross-checked against the per-standard "Auditor Overall Determination" lines).
- corrective action before the final report: the header shows an interim-report date.
- population: the number entered for people confined on the first day of the onsite visit.
- allegations: the "Total" row of the report's 12-month sexual abuse and sexual harassment overview tables, as typed by the auditor.

## 4. Replication of the first analyst's claims

| Claim | Result | My number | Note |
|---|---|---|---|
| About 4,085 audits initiated since 2022-06-30 | REPRODUCED | 4,085 on the directory page; 4,051 rows reachable through state exports | 34 rows (0.8%) are not in any state export; cause not found |
| About 3,536 completed, latest 2026-11-20 | PARTLY | 3,536 rows with status "Completed" in the exports (latest onsite end 2026-11-20); the site's own status filter says 3,570 | 11 more rows are "Completed without Report". "Completed" does not mean a report is downloadable: 232 of 244 completed rows in my strata had one (95.1%) |
| 167 distinct auditors | REPRODUCED | 167 distinct names on completed audits | lead auditor only |
| 10 busiest auditors = 36.2% of completed audits | REPRODUCED | 1,281 of 3,536 = 36.23% | top 5 = 20.1%, top 25 = 63.0%, largest single count 151 |
| 81 of 83 parsed reports (five small states) list zero standards not met | REPRODUCED | 81 of 83 Online Audit System reports; 82 of 84 when the one older-format report is also parsed | both exceptions list 1 standard not met |
| 20 of 84 state zero allegations | REPRODUCED | 20 of 84 state zero sexual abuse allegations | 18 of 84 if sexual harassment must also be zero |

Also matched: 472 sexual abuse allegations, 57 criminal and 400 administrative investigations, 44 reports with a standard exceeded, 33 with an interim date (Online Audit System reports). VERIFIED by `outputs/replication_five_state_sample.json`.

## 5. Extension: 232 reports from eight new strata

Composition: 55 NY prison, 50 CA prison, 38 TX jail, 24 OH juvenile, 23 OK prison, 19 IL jail, 18 WA community confinement, 5 CA lockup. 55 distinct lead auditors, 60 agencies, final reports dated 2022 to 2026. Full detail in `outputs/sample_results.json` and `outputs/sample_by_stratum.csv`.

| Measure | Result |
|---|---|
| Findings summary parsed | 231 of 232 (one older-format report holds free text where the count should be) |
| Zero standards not met in the final report | 226 of 231 (97.8%) |
| Final reports with a standard not met | 5 (3, 4, 16, 16 and 28 standards); all 5 followed an interim report |
| At least one standard exceeded | 152 of 231 (65.8%); five or more: 93 (40.3%); median 2 |
| Median standards exceeded by stratum | NY prison 16, OK prison 11, TX jail 4, CA prison 0, OH juvenile 0 |
| Interim report issued (corrective action period) | 44 of 232 (19.0%); by stratum 3.6% (NY prison) to 31.6% (IL jail), 3 of 5 CA lockups |
| Days from onsite end to final report | median 43 without an interim report, 223 with one |
| Population on day one | median 607; 10th to 90th percentile 25 to 2,633; 3 facilities held nobody |
| Onsite span (calendar days) | 1 day 25, 2 days 52, 3 days 102, 4 days 42, 5-10 days 8, impossible spans 3 (32, 94, 96 days) |
| Sexual abuse allegations, prior 12 months | stated in 231; sum 3,339; median 5; 90th percentile 36; maximum 317 |
| Reports stating zero sexual abuse allegations | 43 of 231 (18.6%); zero abuse and zero harassment: 30 (13.0%) |
| Same, by population on day one | 1-50 people: 23 of 37 (62%); 51-250: 11 of 35; 251-1,000: 5 of 81; over 1,000: 1 of 75 (1.3%) |
| Sexual harassment allegations | sum 1,581; median 2 |
| Administrative outcomes, sexual abuse (as stated) | ongoing 1,302 (40.4%), unfounded 504, unsubstantiated 1,305, substantiated 114 (3.5%) |
| Criminal outcomes, sexual abuse (as stated) | ongoing 891, referred 141, indicted 10, convicted 4, acquitted 2 |
| Reports with a Total row that is not the sum of its detail rows | 33 of 232 (14.2%) |
| Reports with "X" or other non-numeric cells | 7 of 232 (3.0%) |
| Sexual abuse allegations equal the sum of all stated outcomes | 117 of 228 comparable reports (51%) |

Parser accuracy (`outputs/manual_check.json`). Ten reports read by eye: 144 of 150 scalar fields confirmed correct, 0 wrong, 2 not extracted (older-format report), 4 not checked; 60 of 60 tables correct in every cell.

Layout stability. Four layouts in 232 reports: three numbering versions of the Online Audit System template (the sexual abuse table is question 92 in 2022-2024 reports, 72 in 2024-2025, 79 in 2025-2026) and the older Word form (6 reports, 2.6%). Five reports add an agency-level section with a second findings block. Selected answers to multiple-choice questions are drawings, not text. Yes/no answers carry hidden "Selected:" / "Unelected:" labels in the text layer of 188 of the 226 Online Audit System reports and no such labels in the other 38 (all in the two newer numbering versions). INFERENCE: wording-anchored parsing of numeric fields is reliable for this template family; choice fields need position data and will break when the template changes.

Payer field (`outputs/who_paid_heuristic.json`, experimental). Using text positions from `pdftohtml -xml`, exactly one option was identified in all 226 Online Audit System reports: third-party entity 102, audited facility or parent agency 87, government employer or consortium 36, other 1. 101 of the 102 "third-party" reports also list a contractor in the directory. Three pages rendered to images agreed with the heuristic (3 of 3).

Handbook checks. The Handbook sets minimum interview counts by population (tables 2-5) and at least 12 random staff interviews. It states that the PREA Management Office "does not prescribe a minimum amount of time" on site; table 6 is an estimate for one auditor working alone. Results: 9 of 226 reports are below the confined-person interview minimum, but in 7 of those the auditor interviewed at least as many people as the facility held; 2 remain. 23 of 232 report fewer than 12 random staff interviews (staff headcount was not parsed, so small facilities cannot be excluded). 66 of 232 have an onsite span below the table 6 estimate, but that is not a rule, and 68 of 164 reports where the answer is readable say non-certified support staff helped.

Comparison with BJS. VERIFIED: the latest BJS adult tables cover 2021 and 2022. They give national estimates by facility type and counts for each state prison system and the federal system (tables 19-22). They give no facility-level counts; jails are sampled. BJS reported in March 2026 that 2023 collection was complete and 2024 collection had begun; no tables for those years were listed. Rough plausibility check: in the three prison strata the audit reports state 3,859 abuse plus harassment allegations against 186,473 average daily population, 20.7 per 1,000; BJS reports 20.9 per 1,000 for all prisons in 2022. Summing the latest report per facility for each state prison agency gives totals 1.2 to 2.0 times the BJS 2022 state rows (New York 761 against 612; California 1,920 against 1,277; Oklahoma 234 against 120). The periods (2022 to 2026 against 2022) and category definitions differ, so this shows the same order of magnitude and nothing more. INFERENCE: the corpus adds facility-level and more recent figures that BJS does not publish, but it is not a national record: each facility appears about once in three years with a rolling window, cells are typed by hand, and 28 CFR 115.89 already requires each agency to publish its own aggregated data yearly on its own website.

## 6. Objections tested

| # | Objection | Verdict | Evidence |
|---|---|---|---|
| 1 | "Zero allegations" mostly reflects tiny facilities, not blind audits | NEEDS_CAVEAT | 62% of facilities with 1-50 people state zero sexual abuse allegations against 1.3% over 1,000; three facilities were empty on day one |
| 2 | The allegation and outcome tables are hand-typed and not comparable | NEEDS_CAVEAT (outcome tables close to unusable without cleaning) | 14.2% of reports have a Total that is not its row sum; 3.0% have "X" cells; allegations equal outcomes in only 51%; the three investigation columns sum to 4,163 against 3,339 allegations, so auditors read the "both" column in different ways; 40% of administrative outcomes are "ongoing" |
| 3 | "97.8% fully compliant" hides the corrective-action step, which is the system working as designed | NEEDS_CAVEAT | 28 CFR 115.404 gives 180 days to fix failures before the final determination; 19.0% of reports had an interim report; 39 of the 226 zero-failure finals came after one; the final report does not state how many standards failed at the interim stage in a fixed field |
| 4 | Auditor concentration has innocent causes and the count is of lead names only | NEEDS_CAVEAT | 36 of 226 audits were paid by a government employer or consortium and 102 by a third-party entity; 32 of 168 readable reports say other certified auditors helped; only 14 of 55 auditors in the sample appear in more than one agency, so auditor and agency effects cannot be separated (variance in standards exceeded between agencies 0.83, between auditors 0.77) |
| 5 | The Handbook has no minimum for days on site, so that "objective check" does not exist | FATAL for the onsite-days check; the interview-minimum check survives with a caveat | Handbook text quoted above; only 2 of 226 reports fall below the interview minimum once population is taken into account |
| 6 | BJS already publishes this; the corpus is not a national record | NEEDS_CAVEAT | see comparison above: BJS has no facility-level table and stops at 2022, but the corpus is neither annual nor complete (502 completed jail audits in the whole directory) |
| 7 | "Completed" audits are not the same as available final reports | NEEDS_CAVEAT | 12 of 244 completed rows had no report in the ZIP (7 with onsite visits in October 2026) |

## 7. Definitions a first public version needs

- Unit: one final audit report, identified by audit number; report date = "Date Final Report Submitted". State the template version for every record.
- Denominator for any rate: reports with a parsed value, shown beside the count of reports not parsed.
- "Fully compliant final report": zero standards not met in every findings block. Always shown with the share that had an interim report.
- "Corrective action period": interim-report date present.
- "Allegations": the Total row as typed, sexual abuse and sexual harassment kept separate, 12 months before the audit, with a flag when the Total differs from the row sum or a cell is "X". No rates without population on day one or average daily population. No ranking of facilities.
- "Auditor": the lead-auditor name string in the official directory, used only for counts.
- Interview check: random plus targeted interviews against the Handbook table for the report's facility type and day-one population, counted as short only when interviews are also fewer than the population.
- No onsite-days "minimum".

## 8. Strongest finding supported today

In 231 parsed final reports from eight state-by-facility-type strata (2022-2026), 226 (97.8%) list zero standards not met, 44 of 232 (19%) were issued after an interim report and corrective-action period, and all 5 reports with a failed standard were among those; in the directory export, 10 lead-auditor names account for 1,281 of 3,536 completed audits (36.2%).
Caveat: the strata are whole groups chosen by state and facility type, not a random national sample; a final report records the position after up to 180 days of corrective action; and the name count covers lead auditors only and says nothing about audit quality.

## 9. Feasibility notes

- Volume: 316 PDFs = 216 MB (0.68 MB each); INFERENCE about 2.3 GB for roughly 3,400 reports. Text extraction took about 0.2 s per report.
- Rate limits: none stated; 62 CSV requests and 13 ZIP requests all returned 200. The largest ZIP (55 reports, 40 MB) took 15 s.
- What broke: unfiltered CSV export (HTTP 500); date filters are lower bounds only; the per-report links sit on a host that disallows crawlers; question numbers changed twice; older Word-form reports; reports with a second agency-level block; "X" cells; radio buttons as drawings; hidden answer labels missing from 38 of 226 reports.
- Hardest step: not parsing. It is deciding what the hand-typed tables mean (which column holds "both", why totals differ, what "ongoing" covers) and linking facilities across audit cycles.
- Risks to keeping it running: the site is run under a federal cooperative agreement whose funding was reported as cut and partly restored (first analyst's note, not re-checked today); there is no documented API or licence; a new template version can silently change choice fields.
- Adjacent existing work found today: one public repository for an advocacy site parses the same three summary counts for one state's youth-facility reports (GitHub code search for the template string). No corpus-wide dataset was found in 5 GitHub searches, 1 OpenAlex query, 1 Hacker News query and 1 web search.

## 10. How to re-run

Requires `curl`, `unzip`, poppler (`pdftotext`, `pdftohtml`) and Python 3 (standard library only). Keep downloads outside this folder.

```
sh scripts/01_fetch_directory.sh  WORK/csv
python3 -I scripts/02_directory_stats.py WORK/csv WORK/directory_stats.json
sh scripts/03_fetch_report_zips.sh WORK/zips
# unzip each bundle to WORK/pdf/<STRATUM>/ and convert:
#   pdftotext -layout FILE.pdf WORK/txt/<STRATUM>__<AUDITNUMBER>.txt
python3 -I scripts/04_parse_reports.py WORK/txt WORK/parsed.jsonl
python3 -I scripts/06_analyze.py WORK/parsed.jsonl WORK/csv WORK/out
python3 -I scripts/07_extras.py  WORK/parsed.jsonl WORK/csv WORK/txt WORK/out/extras.json
python3 -I scripts/08_who_paid.py WORK/pdf WORK/txt WORK/csv WORK/out/who_paid.json
python3 -I scripts/09_support_staff.py WORK/txt WORK/out/support_staff.json
python3 -I scripts/05_manual_view.py WORK/txt/<one file>.txt     # raw view for checking by eye
```

The directory changes daily, so counts will drift. `WORK/parsed.jsonl` holds audit numbers and must not be copied into a public folder without review.

## 11. Not done

No full-corpus download. No random national sample. Community confinement, juvenile and lockup strata are one state each. Staff headcount, file-review samples and per-standard text were not analysed. Agency annual reports under 28 CFR 115.89 were not collected, so the audit-stated counts were not reconciled with any agency's own figures. NACJD holdings were not checked (HTTP 403). Nobody was contacted.
