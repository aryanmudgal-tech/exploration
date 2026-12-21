# K02 decisive check: do the allegation counts in PREA audit reports match the agencies' own yearly counts?

Checked on 2026-12-21. All sources were opened that day unless a line says otherwise.

**Answer: YES, broadly, where the two records can be compared. They do not agree exactly, and they are probably not independent of each other (INFERENCE, explained below).**

- Three states publish sexual abuse allegations by prison in a form that fits the audit report's own definition: Illinois, Georgia and South Carolina. In 75 audits of state-run prisons there, the audit reports state 710 allegations and the agencies published 749 for the matching year. The audit total is 5.2 percent lower.
- Of those 75 pairs, 20 agree exactly, 30 are within 10 percent, 46 are within 25 percent, 16 are 25 to 50 percent apart, and 13 differ by more than half. In 10 of those 13 the audit figure is the higher one. Eight of the 13 differ by only one or two allegations.
- Measured in allegations, 44 of the 75 pairs are within one and 63 are within three.
- The two records cover slightly different months. If that were the only difference, about 62 of the 75 pairs (range 56 to 67) would be within 25 percent and about 5 (range 2 to 9) would be more than half apart. The different months explain roughly half of the gap, not all of it.
- Two more states could be compared only with abuse and harassment added together. Pennsylvania (15 pairs) agrees more loosely: 9 within 25 percent, 3 more than half apart. New York (4 pairs) is too small to judge.
- **The launch finding survives.** It rests on standards and corrective action, not on allegation counts, so this check neither proves nor weakens it. What the check adds is that the allegation counts can be published as a fair copy of what the agencies themselves count.

A difference between two records does not show that either one is wrong. This folder contains no facility name, auditor name, audit number or report text.

Labels: **VERIFIED** means read or computed on 2026-12-21, with the source key in brackets or the output file named. **INFERENCE** means reasoned from verified facts. **SPECULATION** is marked as such. Every count in the result tables is VERIFIED in that sense: it was computed with the scripts in this folder and is stored in `outputs/`.

## The question

Every PREA audit report has a table in which the auditor states how many sexual abuse allegations the facility received in the 12 months before the audit. Under 28 CFR 115.89 the agency that runs the facility must also publish aggregated figures every year (rule cited in `../README.md`, opened there on 2026-12-18). If the two disagree badly, a dataset built from the audit reports would be spreading bad numbers. If they agree, the counts are usable. It had not been checked in this repository: the parent folder's README (section 11) lists it as not done.

## How "agree" was judged, and when each rule was fixed

Fixed before any result was seen:

- The audit figure is the Total row of the report's sexual abuse table, exactly as typed.
- The audit's 12 months are taken to end the day before the first onsite day. A pair is "fair" if at least 274 of those days (nine months) fall in one calendar year that the agency has published by prison.
- The percent difference is audit minus agency, divided by agency. Two zeros count as exact. An agency zero against an audit figure above zero counts as more than half apart.
- Every other audit goes to a second test: does its figure lie between the agency's figures for the two years it straddles?
- Each result is set beside what would be expected if the audit had simply counted the agency's own records over its own 12 months. This "different months only" benchmark is calculated exactly, not simulated.

**Not fixed beforehand.** I had set no number for "broadly agree" when Illinois and Georgia were compared. That is a weakness. To repair it I added a third state as a fresh test and wrote the mark down first, at 22:39:47 UTC, before requesting any South Carolina audit report. (South Carolina's own 2023 report had been opened by then, because that is how the state was found.) The mark was: at least half of the pairs within 25 percent or within one allegation, and the summed counts within 15 percent. Fewer than half, or totals more than 25 percent apart, was to be reported as a contradiction, and anything in between as mixed.

## Which states could be compared

I looked at 25 states: the 15 named in the task and 10 more found with one web search. The published pages of 17 could be read; 8 of those 17 give PREA allegations by prison. Five states were compared.

| State | What the agency publishes | Used here? | Source |
|---|---|---|---|
| Illinois | By prison; abuse separate from harassment; all outcomes; 2022 to 2025 | Yes, main test | [IL] |
| Georgia | By prison; abuse separate; all outcomes; 2022 to 2024 | Yes, main test | [GA] |
| South Carolina | By prison; abuse separate; all outcomes; 2022 to 2025 | Yes, main test (fresh state) | [SC] |
| Pennsylvania | By prison, but abuse and harassment are combined; 2022 to 2025 | Yes, combined counts only | [PA] |
| New York | By prison, but closed cases only and everything combined; 2021 to 2023 | Yes, combined counts only | [NY] |
| Wisconsin | By prison, abuse and harassment combined | No. 18 audits would qualify by date, but the export limit set for this check was used up | [WI] |
| Massachusetts | By prison and type | No. Only 4 prison audits qualify by date | [MA] |
| Alaska | By prison and type | No. The directory lists no completed prison audit | [AK] |
| Texas | By unit for criminal-code cases only: 440 cases in 2023, against 847 inmate-on-inmate abuse allegations statewide | No, different thing counted | [TX] |
| Virginia | By region | No | [VA] |
| California, Oklahoma, North Carolina, Washington, New Jersey, Louisiana | Statewide totals only | No | [CA] [OK] [NC] [WA] [NJ] [LA] |
| Oregon | The statistics page lists no report | No | [OR] |
| Ohio, Michigan, Colorado, Florida, Kentucky, Maine, Minnesota, Idaho | Not read, see "Access limits" | No | |

All rows but the last VERIFIED at the sources named.

## Definitions, read before comparing

| Record | What is counted | Abuse kept apart from harassment? | Inmate or staff accused kept apart? | Outcomes included | Which 12 months |
|---|---|---|---|---|---|
| Audit report form [DIR] | Allegations from every source, not only those investigated | Yes | Yes | All | The 12 months before the audit |
| Illinois [IL] | Cases supplied by each prison | Yes | Yes | All, including ongoing | Calendar year in which the case is alleged to have occurred |
| Georgia [GA] | Allegations entered by each prison in the agency's system | Yes | Yes | All, including those later classed as not meeting the PREA definition | Calendar year reported |
| South Carolina [SC] | All PREA allegations made | Yes | Yes | All, including pending | Calendar year |
| Pennsylvania [PA] | Allegation types, so one report alleging both abuse and harassment counts twice (2,592 types in 2,317 incidents in 2024) | Not by prison | Yes | All, including ongoing | Calendar year |
| New York [NY] | Closed allegations | Not by prison | Not by prison | Closed cases only | Calendar year |

All VERIFIED. Only the first three states match the audit form closely enough for a clean test of sexual abuse counts. South Carolina's heading "staff sexual misconduct" was treated as staff sexual abuse.

## Method

1. Take the completed prison audits of the five agencies from the audit directory and link each one to its row in the agency's table. That gives 236 audits (Georgia 88, New York 55, Illinois 38, Pennsylvania 32, South Carolina 23).
2. Read the allegation table from each report with the parser already used in the parent folder (`../scripts/04_parse_reports.py`, unchanged). Reports were on disk for 223 of the 236.
3. Read the agencies' yearly tables with `scripts/01_agency_tables.py` and check every row and column against the printed totals.
4. Sort the 223 audits: 105 fair pairs (99 different facilities), 52 for the range test, and 66 that touch a year the agency has not published by prison.
5. Read the allegation table of all 157 usable reports by eye beside the agency's row. No parsing error was found.
6. Compare, then test the innocent explanations.

**Quality of the agency tables.** Five yearly reports are scans (Pennsylvania 2022 and 2023, South Carolina 2023 to 2025). Text recognition misread some digits, so I typed those tables from the page images; they pass the same arithmetic checks. A few printed totals do not equal the sum of their rows (Illinois 2024 and 2025, Georgia 2022, South Carolina 2025). None of this changes any prison's sexual abuse count. One Illinois harassment cell for 2025 contradicted both its outcomes and the prison's own total, and was replaced by the sum of its outcomes.

## Results

### 1. Sexual abuse allegations, state-run prisons

"Within" columns are cumulative. Figures in brackets are the number expected, with a 95 percent range, if the different months were the only cause.

| Group | Pairs | Exact | Within 10% | Within 25% | 25% to 50% apart | More than half apart | Within 1 | Within 3 | Audit total | Agency total |
|---|---|---|---|---|---|---|---|---|---|---|
| **All three states** | **75** | **20** (35, 28 to 42) | **30** (47, 40 to 54) | **46** (62, 56 to 67) | **16** | **13** (5, 2 to 9) | **44** (59, 53 to 65) | **63** (72, 68 to 74) | **710** | **749** (-5.2%) |
| Illinois | 26 | 4 | 8 | 15 | 4 | 7 | 14 | 22 | 232 | 242 (-4.1%) |
| Georgia | 34 | 13 | 18 | 24 | 8 | 2 | 24 | 30 | 370 | 388 (-4.6%) |
| South Carolina | 15 | 3 | 4 | 7 | 4 | 4 | 6 | 11 | 108 | 119 (-9.2%) |
| *Georgia, private and county prisons (not in the total above)* | 11 | 5 | 5 | 7 | 0 | 4 | 8 | 9 | 40 | 46 (-13.0%) |

Direction. The audit figure is higher in 24 of the 75 pairs, lower in 31 and equal in 20. Among the 13 pairs more than half apart it is higher in 10 and lower in 3; in 2 of the 13 the agency shows zero. The largest gap among the 13 is seven allegations; the largest of all is ten, at two prisons where the agency shows 47 and 37. The mean gap over all 75 pairs is 1.9 allegations; the different months alone would give 0.9. Fifteen of the 75 pairs lie outside what the different months alone allow, where at most about four would be expected.

The correlation is 0.97, but that partly reflects prison size: large prisons have more allegations in both records. Tests 3 and 4 below deal with that.

### 2. South Carolina, the fresh test

South Carolina **passes the mark written down beforehand**: 9 of 15 pairs are within 25 percent or one allegation, and the totals are 9.2 percent apart. It is clearly looser than the first two states. Four of its 15 pairs are more than half apart, where the different months alone would give none or one, and it did badly on the range test (result 6).

### 3. Is the match better than chance?

If each audit is set beside a different prison audited in the same state and matched to the same year, about 8 of 75 pairs fall within 25 percent. With the right prison it is 46. About 58 would be more than half apart, against 13.

### 4. Does the audit follow the right year, or only the size of the prison?

In 70 comparisons the agency's figure for an adjoining year differed from the matching year. The audit figure was closer to the matching year in 50, closer to the other year in 16, and tied in 4. The mean gap was 1.9 allegations for the matching year and 5.3 for the adjoining one.

### 5. Other counts

| Count | Pairs | Exact | Within 10% | Within 25% | More than half apart (audit higher, lower) | Audit total | Agency total |
|---|---|---|---|---|---|---|---|
| Three states, inmate-on-inmate abuse | 75 | 32 | 35 | 52 | 8 (5, 3) | 497 | 532 |
| Three states, staff-on-inmate abuse | 75 | 36 | 37 | 41 | 26 (19, 7) | 212 | 217 |
| Three states, harassment | 75 | 21 | 31 | 40 | 20 (11, 9) | 649 | 664 |
| Three states, abuse and harassment together | 75 | 19 | 38 | 56 | 11 (6, 5) | 1,359 | 1,413 |
| Pennsylvania, abuse and harassment together | 15 | 0 | 4 | 9 | 3 (3, 0) | 1,908 | 1,840 |
| New York, all closed cases | 4 | 2 | 2 | 2 | 1 (0, 1) | 13 | 15 |
| **Every fair pair in five states, on the closest count published** | **105** | **27** | **41** | **64** | **21** (15, 6) | | |

Staff-on-inmate counts match less often than inmate-on-inmate counts, although the totals are close. The numbers per prison are small, and 9 of the 26 large gaps are cases where the agency shows zero.

Pennsylvania's totals are 3.7 percent apart, but 13 of its 15 pairs lie outside what the different months alone allow. The agency's way of counting types rather than reports may be part of the reason (INFERENCE), but it cannot explain the three pairs more than half apart, where the audit figure is the higher one. One of those three is a repeated table, described below. Split by who is accused, Pennsylvania's inmate-on-inmate counts match poorly: 5 of 15 within 25 percent, with the audits 12 percent higher in total (698 against 622).

### 6. Audits that straddle two years

| Group | Audits | Between the two agency figures | Below both | Above both | Between, or one off | Expected between (range) |
|---|---|---|---|---|---|---|
| Illinois, abuse | 12 | 7 | 2 | 3 | 9 | 7.4 (4 to 10) |
| Georgia state-run, abuse | 9 | 4 | 3 | 2 | 6 | 6.6 (5 to 8) |
| Georgia private and county, abuse | 3 | 3 | 0 | 0 | 3 | 2.5 (2 to 3) |
| South Carolina, abuse | 5 | 0 | 4 | 1 | 1 | 2.5 (1 to 4) |
| Pennsylvania, combined | 10 | 2 | 6 | 2 | 3 | 6.8 (4 to 9) |
| New York, closed cases | 13 | 8 | 5 | 0 | 11 | 10.9 (8 to 13) |

This test is less kind than the main one. On sexual abuse, 14 of 29 audits fall between the two years and 19 of 29 are between them or one off. Georgia, South Carolina and Pennsylvania do worse than the different months would explain. In one South Carolina audit the report states 6 and the agency shows 23 and 29.

### 7. Does "zero allegations" mean zero?

Among the 86 pairs in the three states (all operators), 12 audits state zero sexual abuse allegations. The agency also shows zero for 9 of them and one allegation for the other 3. In 3 further pairs the agency shows zero and the audit states 1, 1 and 3. Among the six straddling audits that state zero, the agency shows no more than two in either year for five, and three in both years for one. In that last case the audit's own harassment table lists three staff cases with the same outcomes as the agency's staff misconduct row, so the cases were probably entered in a different table (INFERENCE).

## The innocent explanations

| Explanation | Test | Result |
|---|---|---|
| Different months | Gap per 100 agency allegations, by days shared | Explains about half. Pairs sharing 274 to 304 days: 29 per 100 (months alone would give 16). 305 to 334 days: 16 (9). 335 to 366 days: 14 (5). |
| The 12 months end earlier than the visit | Move the window back in steps | Small effect. Ending it about 30 days before the visit cuts the mean gap from 1.90 to 1.76. |
| The same case is called abuse in one record and harassment in the other | Add the two together for the 13 pairs more than half apart | Explains many large gaps. In 8 of the 13 the combined counts are within one allegation. |
| Cases later classed as not PREA (Georgia) | Compare with and without them | The audits fit better with them included: summed gap 50 against 63, exact matches 13 against 10. |
| Late entries | Compare the same year in successive agency reports | Could not be tested in Illinois, Georgia, South Carolina or Pennsylvania, which reprint earlier totals unchanged. Agencies' own figures do move: California lowered statewide totals by 1 to 2 percent in later reports, and New York changed its figure for 25 of 45 prisons for 2021 and 27 of 43 for 2022, by about one case on average. |
| Small numbers | Split at five agency allegations | Large percentage gaps come mostly from tiny counts. With five or more, 2 of 40 pairs are more than half apart. Under five, 11 of 35 are, yet 27 of those 35 are within one allegation. |
| Audit figures run high at small prisons and low at large ones | Group the pairs in three ways | Partly an effect of grouping. For prisons with fewer than five allegations the audit total is 37 percent higher if they are grouped by the agency figure, 3 percent higher if grouped by the audit figure, and 19 percent higher (74 against 62) if grouped by the average of the two. For larger prisons it is 9, 6 and 7 percent lower. A small tilt may be real. |
| The report's own table does not add up | Look at the flagged reports | 6 of 86 pairs carry the flag. In all six the typed total is within two of the agency's figure, so these look like typing slips (INFERENCE). |
| The auditor entered the number of files sampled, not the number of allegations | Compare the two numbers | Not a general cause. Where they are equal and the agency shows five or more, 6 of 21 audits are more than 25 percent low. Where they differ, 9 of 34 are. |
| A table carried over from another report | Search 205 reports with enough numbers for repeated tables | One clear repeat: two reports on different Pennsylvania prisons, three months apart, share 21 of 24 overview cells and all 54 outcome cells. The figure is close to the agency's for one prison and far above it for the other. The cause is not known. Three other partial matches look like coincidence. |

These tests were written after the main results were seen, so treat them as exploratory. What is left after them is a real gap of about one allegation per prison that I cannot explain case by case.

## Are the two records independent?

Probably not, and this matters for what the answer means.

- Before the visit the prison fills in a questionnaire for the auditor. In the three main states, 54 reports quote its total for abuse and harassment. In 28 of the 54 the auditor's table shows exactly the same number (18 of 20 in Georgia, 9 of 26 in Illinois, 1 of 8 in South Carolina). VERIFIED in `outputs/questionnaire.json`.
- Illinois and Georgia say that their yearly tables are also built from what each prison supplies [IL] [GA]. VERIFIED.
- INFERENCE: both numbers largely come from the same prison records. Agreement shows that the audit reports copy those records faithfully. It does not show that the records are complete, and it says nothing about abuse that was never reported or never written down.

## What this does to the idea

**The launch finding survives as written.** The deep dive (section 12) words it as: "In the eight strata, nearly every final report lists every standard met; at least one in five of those records corrective action on the way, and the summary does not show it." No allegation count enters that sentence.

What changes around it (all INFERENCE from the results above):

1. **The allegation counts are fit to publish**, described as what the audit report states and with the 12-month window shown. They are about the right size, usually follow the right year and lean only slightly low overall.
2. **A headline saying that audit counts do not match agency counts is ruled out** by this evidence.
3. **"One in seven reports has a table that does not add up" stays true but means less.** It should not be used to suggest that the totals are unreliable.
4. **A stated zero can usually be taken as zero or one for a state prison.** The deep dive's figure of 62 percent zeros is for facilities holding 1 to 50 people. This check did not reach facilities of that kind.
5. **The planned side-by-side pilot is feasible but partial.** Only 8 of the 17 states whose pages could be read publish allegations by prison, and only 5 of those keep abuse apart from harassment.
6. **The product should** show the agency's figure beside the audit's where one exists, flag repeated tables and tables that do not add up, and never rank prisons on small counts.
7. **The result removes a risk; it does not add a selling point.** Agreement makes the dataset more trustworthy and no more newsworthy.

Suggested wording: "Nearly every PREA audit report in the eight groups studied lists every standard met; at least one in five of those records corrective action on the way, and the summary does not show it. Where they could be checked, the reports' sexual abuse counts broadly match the agencies' own: 710 against 749 across 75 state prison audits in three states."

## Limits

- **Narrow coverage.** The clean test covers state-run prisons in three states. Jails, lockups, juvenile and community facilities and federal prisons were not tested. The pairs are every audit that qualified and had a report on disk, not a random sample of the country.
- **Little overlap with the launch finding's own sample.** Of its eight groups, only New York prisons appear here, with four fair pairs. This check is about the same table in the same kind of report, not the same reports.
- **Few auditors.** Six lead auditors stand behind the 75 main pairs, and in two of the three states one person led every audit compared. The result may partly reflect how those people work. Fifteen stand behind all 105 pairs.
- **The pass mark came late.** It was set after two of the three main states had been seen.
- **An assumed window.** The reports do not give the exact 12 months. Illinois describes its table by when the case is alleged to have occurred, while the audits count allegations received. The effect of that cannot be separated.
- **A strict benchmark.** It assumes that allegations fall evenly over the year. Real allegations come in clusters, so the different months may explain somewhat more than it credits (INFERENCE).
- **Percentages are harsh on small counts.** One allegation against zero counts as more than half apart.
- **Some hand-typed tables.** Five scanned agency reports were typed by eye, as described above.

## Access limits (not worked around)

- The audit directory's robots.txt sets no crawl delay and does not disallow the directory [ROB]. This check was limited to four export requests and used all four, at least 29 seconds apart. That limit, not the site, is why Wisconsin was not tested.
- `www.michigan.gov`, `cdoc.colorado.gov`, `corrections.ky.gov` and `maine.gov` answered the request for robots.txt with HTTP 403. Nothing else was requested from them.
- `www.fdc.myflorida.com` and `www.dc.state.fl.us` disallow all paths for general clients. Nothing else was requested.
- `mn.gov` asks automated visitors to come between 00:00 and 12:00 GMT. It was 22:36 GMT, so nothing else was requested.
- `drc.ohio.gov` answered every address tried, including its home page, with HTTP 404. `www.idoc.idaho.gov` answered HTTP 404 for the one address found.
- **One slip.** I fetched three North Carolina reports from `files.nc.gov`, which the agency's page links to, before reading that host's robots.txt. When I did ask for it, the answer was HTTP 403. I made no further request there. No number here depends on those files; they only showed that North Carolina publishes statewide totals.
- Nobody was contacted, no account was created, and about 250 MB was downloaded.

## Sources

All opened 2026-12-21.

| Key | Source |
|---|---|
| [DIR] | National PREA Resource Center, directory of audits: https://www.prearesourcecenter.org/audit/directory . Final reports came from the site's own bundle export, `https://www.prearesourcecenter.org/audit/directory/prea-audits.zip?d=IL&c=Prison&field_audit_completion_status_value_1[Completed]=Completed&_format=audit_zip` (44 reports), and the same with `d=GA` (88), `d=PA` (41) and `d=SC` (31). New York's reports are the prison group of the earlier sample described in `../README.md`, exported 2026-12-18. |
| [ROB] | https://www.prearesourcecenter.org/robots.txt |
| [IL] | Illinois Department of Corrections: https://idoc.illinois.gov/programs/prisonrapeeliminationactof2003.html ; yearly reports https://idoc.illinois.gov/content/dam/soi/en/web/idoc/programs/documents/2022-Annual-Illinois-Department-of-Corrections-PREA-Report.pdf and the same address with 2023, 2024 and 2025 |
| [GA] | Georgia Department of Corrections: https://gdc.georgia.gov/organization/about-gdc/research-and-reports-0/prison-rape-elimination-act-prea/prea-annual-reports ; https://gdc.georgia.gov/document/prea-annual-report/2022-prea-annual-report/download ; https://gdc.georgia.gov/document/prea-annual-report/2023-prea-annual-report/download ; https://gdc.georgia.gov/document/prea-annual-report/2024-prea-annual-report-0/download |
| [SC] | South Carolina Department of Corrections: https://doc.sc.gov/preaweb ; https://doc.sc.gov/sites/doc/files/Documents/PREA/prea_annual_2022.pdf and the same address with 2023, 2024 and 2025 |
| [PA] | Pennsylvania Department of Corrections: https://www.pa.gov/agencies/cor/about-us/prison-rape-elimination-act ; yearly reports under https://www.pa.gov/content/dam/copapwp-pagov/en/cor/documents/about-us/rights,-laws,-regulations-and-acts/prea/statistics-and-reports/prea-annual-reports/ , files `2022%20PREA%20Annual%20Report.pdf`, `2023-prea-annual-report.pdf`, `2024-prea-annual-report.pdf` and `2025-prea-annual-report.pdf` |
| [NY] | New York State Department of Corrections and Community Supervision: https://doccs.ny.gov/about-prea ; https://doccs.ny.gov/annual-report-sexual-victimization-2019-2023 ; https://doccs.ny.gov/annual-report-sexual-victimization-2018-2022 |
| [CA] | https://www.cdcr.ca.gov/prea/prea/reports-audits/ and its yearly reports for 2021 to 2025, including https://www.cdcr.ca.gov/prea/wp-content/uploads/sites/186/2026/11/2025-PREA-Annual-Report-Final-Signed.pdf |
| [OK] | https://oklahoma.gov/doc/prison-rape-elimination-act.html |
| [TX] | https://www.tdcj.texas.gov/documents/PREA_SPP_Report_2023.pdf |
| [NC] | https://www.dac.nc.gov/information-and-services/prea-office |
| [WA] | https://doc.wa.gov/corrections/prison-rape-elimination-act-prea/resources ; https://doc.wa.gov/sites/default/files/2025-02/400-RE004-2022.pdf |
| [VA] | https://vadoc.virginia.gov/general-public/prison-rape-elimination-act-reports/ ; https://vadoc.virginia.gov/media/lwofmgcf/vadoc-prea-annual-report-2023.pdf |
| [OR] | https://www.oregon.gov/doc/prison-rape-elimination-act/Pages/statistics-and-reports.aspx |
| [WI] | https://doc.wi.gov/Documents/AboutDOC/PREA/Annual%20Reports/2023DOCPREAAnnualReport.pdf |
| [MA] | https://www.mass.gov/doc/prea-annual-report-2023/download |
| [NJ] | https://nj.gov/corrections/pdf/PREA/2023/2023_Annual_Report.pdf |
| [LA] | https://doc.la.gov/wp-content/uploads/2024/10/PREA-Annual-Report-2023.pdf |
| [AK] | https://doc.alaska.gov/prea/annual-reports/2023%20Annual%20PREA%20Report.pdf |

## How to re-run

`WORK` is an empty folder outside the repository. It will hold facility names and audit numbers, so it must not be copied into a public folder.

```
# 1. Audit reports: export the bundles listed under [DIR], unzip each into its own folder, convert and parse.
#    Add the 232 reports of the earlier sample (../README.md): they hold the New York prisons, and scripts 05 and 07
#    search all 436 reports
python3 -I scripts/00_convert.py WORK/pdf/IL_Prison WORK/txt IL_Prison      # repeat for GA, SC, PA and each earlier group
python3 -I ../scripts/04_parse_reports.py WORK/txt WORK/parsed.jsonl

# 2. Agency tables: download the yearly reports and convert them with pdftotext -layout to
#    WORK/IL/ar_2022.txt, WORK/GA/ar_2022.txt and so on (New York: WORK/NY/ar_2019_2023.txt)
python3 -I scripts/01_agency_tables.py WORK WORK/agency.json

# 3. Link, compare, test the explanations (WORK/csv holds the directory's CSV export by state)
python3 -I scripts/02_build_pairs.py WORK/parsed.jsonl WORK/agency.json WORK/crosswalk.csv WORK/pairs.json
python3 -I scripts/03_compare.py WORK/pairs.json WORK/out
python3 -I scripts/04_explanations.py scripts/03_compare.py WORK/pairs.json WORK/out/explanations.json WORK/csv
python3 -I scripts/05_repeated_tables.py WORK/parsed.jsonl WORK/csv WORK/out/repeated_tables.json WORK/repeated_private.json
python3 -I scripts/06_agency_revisions.py WORK/NY/ar_2018_2022.txt WORK/NY/ar_2019_2023.txt WORK/out/ny_revisions.json
python3 -I scripts/07_questionnaire_figures.py WORK/pairs.json WORK/parsed.jsonl WORK/out/questionnaire.json WORK/txt
```

Two inputs are not in the repository because they hold facility names.

- **The crosswalk** (`WORK/crosswalk.csv`) has the columns state, audit_number, onsite_start, onsite_end, operator (`own` or `contract`), agency_keys and facility_name. To rebuild it, take the completed audits of type Prison from the directory's CSV export and match each facility name to its row in `WORK/agency.json`. Most match once words such as "Correctional Center" are dropped; a few dozen have to be matched by hand. Where one audit covers two agency rows, join them with `+`. Leave out audits that cover only part of an agency row.
- **The typed tables** for the five scanned reports go in `WORK/PA/ocr_YYYY_ii.txt`, `WORK/PA/ocr_YYYY_si.txt` and `WORK/SC/typed_YYYY_TYPE.txt`: a heading line, one line per prison (name, then the numbers), and the printed totals line last.

The directory and the agencies' pages change, so later counts may differ.

## Every pair, numbered

Rows carry no names and are shuffled within each state, operator and year. Percent bands follow the rules above.

### Sexual abuse allegations, 86 pairs (rows 1 to 60 and 72 to 86 are the 75 state-run pairs)

| Row | State | Run by | Agency year | Months shared | Audit | Agency | Difference | Band |
|---|---|---|---|---|---|---|---|---|
| 1 | IL | state | 2022 | 11 | 22 | 25 | -3 | within 25% |
| 2 | IL | state | 2022 | 10 | 7 | 5 | +2 | 25% to 50% |
| 3 | IL | state | 2022 | 10 | 7 | 7 | 0 | exact |
| 4 | IL | state | 2023 | 10 | 22 | 23 | -1 | within 10% |
| 5 | IL | state | 2023 | 9 | 11 | 4 | +7 | more than half |
| 6 | IL | state | 2023 | 10 | 34 | 37 | -3 | within 10% |
| 7 | IL | state | 2023 | 9 | 3 | 7 | -4 | more than half |
| 8 | IL | state | 2023 | 9 | 3 | 4 | -1 | within 25% |
| 9 | IL | state | 2023 | 10 | 4 | 6 | -2 | 25% to 50% |
| 10 | IL | state | 2023 | 11 | 9 | 8 | +1 | within 25% |
| 11 | IL | state | 2023 | 9 | 2 | 1 | +1 | more than half |
| 12 | IL | state | 2023 | 9 | 0 | 0 | 0 | exact |
| 13 | IL | state | 2024 | 9 | 1 | 0 | +1 | more than half |
| 14 | IL | state | 2024 | 11 | 0 | 0 | 0 | exact |
| 15 | IL | state | 2024 | 9 | 37 | 47 | -10 | within 25% |
| 16 | IL | state | 2024 | 11 | 3 | 3 | 0 | exact |
| 17 | IL | state | 2024 | 11 | 8 | 9 | -1 | within 25% |
| 18 | IL | state | 2024 | 9 | 3 | 0 | +3 | more than half |
| 19 | IL | state | 2025 | 9 | 4 | 2 | +2 | more than half |
| 20 | IL | state | 2025 | 11 | 10 | 11 | -1 | within 10% |
| 21 | IL | state | 2025 | 10 | 10 | 11 | -1 | within 10% |
| 22 | IL | state | 2025 | 11 | 14 | 12 | +2 | within 25% |
| 23 | IL | state | 2025 | 10 | 1 | 2 | -1 | 25% to 50% |
| 24 | IL | state | 2025 | 9 | 3 | 1 | +2 | more than half |
| 25 | IL | state | 2025 | 9 | 5 | 9 | -4 | 25% to 50% |
| 26 | IL | state | 2025 | 9 | 9 | 8 | +1 | within 25% |
| 27 | GA | state | 2022 | 11 | 16 | 15 | +1 | within 10% |
| 28 | GA | state | 2022 | 9 | 2 | 3 | -1 | 25% to 50% |
| 29 | GA | state | 2022 | 9 | 0 | 0 | 0 | exact |
| 30 | GA | state | 2022 | 11 | 42 | 42 | 0 | exact |
| 31 | GA | state | 2022 | 9 | 23 | 24 | -1 | within 10% |
| 32 | GA | state | 2022 | 10 | 49 | 55 | -6 | within 25% |
| 33 | GA | state | 2022 | 9 | 4 | 3 | +1 | 25% to 50% |
| 34 | GA | state | 2022 | 9 | 4 | 2 | +2 | more than half |
| 35 | GA | state | 2022 | 10 | 1 | 1 | 0 | exact |
| 36 | GA | state | 2022 | 10 | 4 | 3 | +1 | 25% to 50% |
| 37 | GA | state | 2022 | 11 | 1 | 1 | 0 | exact |
| 38 | GA | state | 2023 | 11 | 1 | 1 | 0 | exact |
| 39 | GA | state | 2023 | 9 | 2 | 2 | 0 | exact |
| 40 | GA | state | 2023 | 11 | 13 | 13 | 0 | exact |
| 41 | GA | state | 2023 | 9 | 3 | 4 | -1 | within 25% |
| 42 | GA | state | 2023 | 10 | 25 | 23 | +2 | within 10% |
| 43 | GA | state | 2023 | 10 | 19 | 21 | -2 | within 10% |
| 44 | GA | state | 2023 | 9 | 10 | 12 | -2 | within 25% |
| 45 | GA | state | 2023 | 9 | 26 | 27 | -1 | within 10% |
| 46 | GA | state | 2023 | 9 | 0 | 0 | 0 | exact |
| 47 | GA | state | 2023 | 11 | 8 | 6 | +2 | 25% to 50% |
| 48 | GA | state | 2024 | 11 | 0 | 0 | 0 | exact |
| 49 | GA | state | 2024 | 9 | 9 | 9 | 0 | exact |
| 50 | GA | state | 2024 | 11 | 30 | 24 | +6 | within 25% |
| 51 | GA | state | 2024 | 10 | 4 | 6 | -2 | 25% to 50% |
| 52 | GA | state | 2024 | 9 | 0 | 1 | -1 | more than half |
| 53 | GA | state | 2024 | 10 | 4 | 3 | +1 | 25% to 50% |
| 54 | GA | state | 2024 | 11 | 4 | 5 | -1 | within 25% |
| 55 | GA | state | 2024 | 9 | 11 | 16 | -5 | 25% to 50% |
| 56 | GA | state | 2024 | 11 | 21 | 21 | 0 | exact |
| 57 | GA | state | 2024 | 9 | 1 | 1 | 0 | exact |
| 58 | GA | state | 2024 | 11 | 6 | 7 | -1 | within 25% |
| 59 | GA | state | 2024 | 10 | 0 | 0 | 0 | exact |
| 60 | GA | state | 2024 | 10 | 27 | 37 | -10 | 25% to 50% |
| 61 | GA | private or county | 2022 | 10 | 9 | 12 | -3 | within 25% |
| 62 | GA | private or county | 2023 | 9 | 7 | 3 | +4 | more than half |
| 63 | GA | private or county | 2023 | 9 | 1 | 1 | 0 | exact |
| 64 | GA | private or county | 2024 | 10 | 1 | 1 | 0 | exact |
| 65 | GA | private or county | 2024 | 10 | 0 | 0 | 0 | exact |
| 66 | GA | private or county | 2024 | 9 | 0 | 0 | 0 | exact |
| 67 | GA | private or county | 2024 | 10 | 0 | 0 | 0 | exact |
| 68 | GA | private or county | 2024 | 11 | 0 | 1 | -1 | more than half |
| 69 | GA | private or county | 2024 | 10 | 0 | 1 | -1 | more than half |
| 70 | GA | private or county | 2024 | 9 | 21 | 27 | -6 | within 25% |
| 71 | GA | private or county | 2024 | 10 | 1 | 0 | +1 | more than half |
| 72 | SC | state | 2023 | 10 | 5 | 6 | -1 | within 25% |
| 73 | SC | state | 2023 | 10 | 7 | 9 | -2 | within 25% |
| 74 | SC | state | 2023 | 11 | 23 | 21 | +2 | within 10% |
| 75 | SC | state | 2023 | 11 | 6 | 13 | -7 | more than half |
| 76 | SC | state | 2023 | 9 | 2 | 3 | -1 | 25% to 50% |
| 77 | SC | state | 2024 | 9 | 10 | 8 | +2 | within 25% |
| 78 | SC | state | 2024 | 10 | 7 | 13 | -6 | 25% to 50% |
| 79 | SC | state | 2024 | 11 | 19 | 26 | -7 | 25% to 50% |
| 80 | SC | state | 2024 | 10 | 3 | 3 | 0 | exact |
| 81 | SC | state | 2024 | 11 | 4 | 3 | +1 | 25% to 50% |
| 82 | SC | state | 2025 | 11 | 1 | 1 | 0 | exact |
| 83 | SC | state | 2025 | 10 | 4 | 4 | 0 | exact |
| 84 | SC | state | 2025 | 10 | 5 | 3 | +2 | more than half |
| 85 | SC | state | 2025 | 9 | 8 | 4 | +4 | more than half |
| 86 | SC | state | 2025 | 11 | 4 | 2 | +2 | more than half |

### Abuse and harassment together, 19 pairs

| Row | State | Agency year | Months shared | Audit | Agency | Difference | Band |
|---|---|---|---|---|---|---|---|
| 87 | PA | 2022 | 9 | 17 | 28 | -11 | 25% to 50% |
| 88 | PA | 2022 | 10 | 173 | 179 | -6 | within 10% |
| 89 | PA | 2023 | 9 | 102 | 113 | -11 | within 10% |
| 90 | PA | 2023 | 10 | 7 | 3 | +4 | more than half |
| 91 | PA | 2023 | 10 | 143 | 170 | -27 | within 25% |
| 92 | PA | 2023 | 9 | 235 | 284 | -49 | within 25% |
| 93 | PA | 2023 | 9 | 59 | 52 | +7 | within 25% |
| 94 | PA | 2024 | 10 | 57 | 75 | -18 | within 25% |
| 95 | PA | 2024 | 10 | 205 | 45 | +160 | more than half |
| 96 | PA | 2024 | 10 | 159 | 101 | +58 | more than half |
| 97 | PA | 2024 | 9 | 249 | 189 | +60 | 25% to 50% |
| 98 | PA | 2025 | 9 | 181 | 248 | -67 | 25% to 50% |
| 99 | PA | 2025 | 10 | 201 | 234 | -33 | within 25% |
| 100 | PA | 2025 | 9 | 98 | 99 | -1 | within 10% |
| 101 | PA | 2025 | 9 | 22 | 20 | +2 | within 10% |
| 102 | NY | 2023 | 9 | 3 | 3 | 0 | exact |
| 103 | NY | 2023 | 11 | 3 | 7 | -4 | more than half |
| 104 | NY | 2023 | 9 | 1 | 1 | 0 | exact |
| 105 | NY | 2023 | 9 | 6 | 4 | +2 | 25% to 50% |

### Audits that straddle two years, 52

Rows from Illinois, Georgia and South Carolina are sexual abuse; Pennsylvania is abuse and harassment together; New York is all closed cases.

| Row | State | Run by | Audit | Agency, earlier year | Agency, later year | Result |
|---|---|---|---|---|---|---|
| 1 | IL | state | 6 | 5 | 6 | between |
| 2 | IL | state | 2 | 1 | 2 | between |
| 3 | IL | state | 9 | 2 | 3 | above both |
| 4 | IL | state | 7 | 14 | 22 | below both |
| 5 | IL | state | 3 | 3 | 4 | between |
| 6 | IL | state | 20 | 22 | 12 | between |
| 7 | IL | state | 18 | 18 | 18 | between |
| 8 | IL | state | 12 | 10 | 15 | between |
| 9 | IL | state | 25 | 21 | 25 | between |
| 10 | IL | state | 4 | 3 | 3 | above both |
| 11 | IL | state | 26 | 43 | 48 | below both |
| 12 | IL | state | 3 | 2 | 1 | above both |
| 13 | GA | state | 0 | 1 | 1 | below both |
| 14 | GA | state | 0 | 0 | 0 | between |
| 15 | GA | state | 32 | 33 | 40 | below both |
| 16 | GA | state | 16 | 12 | 7 | above both |
| 17 | GA | state | 24 | 19 | 20 | above both |
| 18 | GA | state | 16 | 22 | 23 | below both |
| 19 | GA | state | 3 | 1 | 4 | between |
| 20 | GA | state | 1 | 0 | 2 | between |
| 21 | GA | state | 0 | 0 | 2 | between |
| 22 | GA | private or county | 5 | 5 | 4 | between |
| 23 | GA | private or county | 0 | 0 | 0 | between |
| 24 | GA | private or county | 0 | 0 | 0 | between |
| 25 | SC | state | 15 | 13 | 13 | above both |
| 26 | SC | state | 8 | 9 | 19 | below both |
| 27 | SC | state | 0 | 3 | 3 | below both |
| 28 | SC | state | 6 | 9 | 10 | below both |
| 29 | SC | state | 6 | 23 | 29 | below both |
| 30 | PA | state | 98 | 92 | 89 | above both |
| 31 | PA | state | 28 | 37 | 34 | below both |
| 32 | PA | state | 85 | 82 | 103 | between |
| 33 | PA | state | 66 | 117 | 78 | below both |
| 34 | PA | state | 41 | 43 | 60 | below both |
| 35 | PA | state | 205 | 149 | 194 | above both |
| 36 | PA | state | 181 | 234 | 199 | below both |
| 37 | PA | state | 39 | 44 | 43 | below both |
| 38 | PA | state | 27 | 26 | 33 | between |
| 39 | PA | state | 155 | 156 | 176 | below both |
| 40 | NY | state | 5 | 3 | 7 | between |
| 41 | NY | state | 6 | 7 | 13 | below both |
| 42 | NY | state | 20 | 21 | 30 | below both |
| 43 | NY | state | 12 | 9 | 19 | between |
| 44 | NY | state | 18 | 46 | 28 | below both |
| 45 | NY | state | 12 | 6 | 12 | between |
| 46 | NY | state | 14 | 15 | 32 | below both |
| 47 | NY | state | 10 | 12 | 12 | below both |
| 48 | NY | state | 18 | 15 | 28 | between |
| 49 | NY | state | 4 | 4 | 10 | between |
| 50 | NY | state | 3 | 1 | 3 | between |
| 51 | NY | state | 5 | 3 | 6 | between |
| 52 | NY | state | 9 | 5 | 9 | between |
