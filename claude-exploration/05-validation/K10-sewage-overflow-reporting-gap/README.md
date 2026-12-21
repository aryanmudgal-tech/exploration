# K10 validation: state-portal sewage-overflow layer and reporting-gap audit

> **Correction, 2026-12-21.** The lead finding here, that Georgia's spills reach EPA's national file without their size, is withdrawn as worded. A later check ([decisive check](decisive-check/README.md)) found the amount in a different EPA download (ICIS-NPDES), in a comment field, for 1,020 of the 1,357 Georgia events (75%). The overflow file itself still shows no size for any of them. Two other figures are corrected: Arizona is 0 of 228 events with a size, not 0 of 33, and the combined count is 19 of 1,628, not 19 of 1,433.


Independent replication and stress test of the numbers behind idea K10. All data were fetched on 2026-12-18 (U.S. local time) from public bulk files and documented public APIs, and all figures below come from the scripts in `scripts/`. Nothing here was copied from the first analyst's code.

Evidence labels: **VERIFIED** (source opened or file computed on 2026-12-18, URL given), **INFERENCE** (reasoned from verified facts), **SPECULATION**.

Reading note: every count in this folder is a count of *reports that a utility or agency filed under that jurisdiction's own rules*. A higher count can mean more spills, stricter reporting rules, or more diligent reporting. Nothing here is a finding that any utility, state or agency broke a rule.

## 1. Bottom line

1. The headline counts reproduce, with one correction. EPA's file has **6,066 current events**, not 7,080; 7,080 is the row count of EPA's "all versions" transaction file, which includes 1,014 superseded report versions. (VERIFIED)
2. The 2025 comparison reproduces: EPA's file has **1,818** events starting in 2025; the Texas, Maryland and North Carolina portals list **5,971** rows (5,894 after removing repeated incident numbers and exact duplicates). Ratio 3.28 (3.24 de-duplicated). (VERIFIED)
3. The ratio is not stable. For 1 January to 29 August 2026 (the last date in the Texas file) it is **1.72**, because EPA's file roughly doubled in 2026. Restricted to reports of 1,000 gallons or more in 2025 it is **2.5**. (VERIFIED)
4. The durable fact is per-state absence, not the ratio. Seven states whose own public files I opened today (TX, MD, NC, NY, CT, MA, CA; 34.9 percent of the U.S. population) list about **12,800** de-duplicated sewer-discharge records starting in 2025. EPA's file lists **4** events for those seven states in 2025. (VERIFIED)
5. The main innocent explanation is documented and strong: EPA's own page lists **35 states** with approved alternate deadlines of 21 December 2028 for sharing this data, including TX, MD, NC, NY and CA, and EPA labels the file "in development". The gap is a published schedule, not a discovered failure. (VERIFIED)
6. Counts are not comparable across states. De-duplicated 2025 records per 100,000 residents range from 2.5 (California, Category 1 to 3 spills only) to 36.2 (Connecticut, which counts each combined-sewer outfall group and permitted plant bypasses). (VERIFIED)

## 2. Data sources (all accessed 2026-12-18)

| Source | URL | What it is | Size / records |
|---|---|---|---|
| EPA ECHO sewer overflow and bypass, all versions | https://echo.epa.gov/files/echodownloads/all_sewer_overflow_and_collection_systems_tables.zip | Transaction history; `current_report_form_flag` marks the live version | 1.63 MB zip; 7,080 event rows; server Last-Modified 2026-12-17 |
| EPA ECHO sewer overflow and bypass, current | https://echo.epa.gov/files/echodownloads/current_sewer_overflow_and_collection_systems_tables.zip | Latest version of each report | 1.20 MB zip; 6,066 event rows |
| EPA download summary and caveat | https://echo.epa.gov/tools/data-downloads/sewer-overflow-download-summary and https://echo.epa.gov/tools/data-downloads | Scope of the rule; "in development" caveat; "majority of data collection began in March 2025" | web pages |
| EPA approved alternate Phase 2 deadlines | https://www.epa.gov/compliance/approved-alternate-phase-2-compliance-deadlines | State-by-state extension memos (page last updated 2026-12-01) | web page |
| Texas TCEQ sanitary sewer overflows | https://data.texas.gov/d/8kc5-95uk | Socrata; incidents 2010-09-02 to 2026-08-29 | 28 MB CSV; 56,545 rows |
| Maryland MDE reported sewer overflows (2023 onward) | https://opendata.maryland.gov/d/stgj-u72u | Socrata; "Public Domain" | 1 MB CSV; 3,694 rows |
| North Carolina DWR sanitary sewer overflows | ArcGIS FeatureServer `survey123_1766d0b5d5294b05a27751560c1f1f97_results` on services2.arcgis.com/kCu40SDxsCGcuUWO (found through the public ArcGIS Online item search) | Layer behind the state's public SSO viewer | 3,431 features |
| New York DEC Sewage Pollution Right to Know | https://www.dec.ny.gov/fs/data/SPRTK_Data.xlsx (linked from https://dec.ny.gov/environmental-protection/water/water-quality/sewage-pollution-right-to-know) | Workbook, 28 sheets | 11.7 MB; 45,093 notification rows |
| Connecticut DEEP Sewage Right-to-Know | https://portal.ct.gov/deep/municipal-wastewater/ct-sewage-right-to-know | Annual CSO and SSO/bypass workbooks | 6 workbooks, 0.1 to 4.4 MB |
| Massachusetts sewage notifications | https://openamend.org/data/EEADP_CSO.csv (independent weekly archive of the state EEA data portal; archive page says last updated 2026-12-14) | Public notification and verified reports since mid-2022 | 5.2 MB; 19,135 rows |
| California Water Boards spill flat file | https://www.waterboards.ca.gov/water_issues/programs/sso/docs/data_files/Cat1-2-3-Spills.txt | Category 1 to 3 sanitary sewer spills since June 2023 | 11.5 MB; 3,867 rows |
| Census Bureau state population estimates, Vintage 2025 | https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/state/totals/NST-EST2025-ALLDATA.csv | Denominators | 54 KB |

Total download volume: about 96 MB. No raw data is stored in this folder.

## 3. Method

- **EPA events.** One row of `sewer_overflow_bypass_event.csv` with `current_report_form_flag = Y`. Year = first four characters of `sewer_overflow_bypass_start_datetime`. Jurisdiction = first two characters of `permit_identifier`. Checked against EPA's separate "current" zip: same 6,066 rows and same year distribution.
- **Texas.** Rows by `start_date` year; de-duplicated by `incident_number`.
- **Maryland.** Rows by `start_date` year; de-duplicated on permit, date, time and address.
- **North Carolina.** Features by `start_date` (epoch milliseconds, UTC; shifting by five hours changes no year total); de-duplicated by `incident_number`. Name fields for staff and reporters were never requested from the service.
- **New York.** Rows are notifications (New, Update, Close). The workbook has six header layouts. Sheets from April 2025 onward have no incident identifier, so an incident key was built from facility id, start timestamp and street. Where real incident ids exist (26,159 rows) the key gives 15,326 groups against 15,356 real ids (0.2 percent difference).
- **Connecticut.** A workbook named for year N holds calendar year N-1. Rows counted per utility sheet, total lines dropped.
- **Massachusetts.** Each discharge appears as a public notification and again as a verified data report. De-duplicated to distinct permit, outfall and day.
- **California.** Rows by estimated spill start date; de-duplicated by `SPILL_EVENT_ID`.
- **Overlap.** For jurisdictions present in both EPA's file and a state source: same permit and day (MA); permit string, date and volume (TX); distance under 1 km within one day (NC).
- **Population.** Census Vintage 2025 estimates for 1 July 2025; denominator is the 50 states plus DC.

## 4. Replication of the first analyst's claims

| Claim | Status | My number | Note |
|---|---|---|---|
| EPA file lists 7,080 events in total | PARTLY | 6,066 current events; 7,080 rows in the all-versions file | 1,014 rows are superseded versions of the same reports. 253 of the current events are anticipated-bypass notices (planned work). |
| EPA file lists 1,818 events for 2025 | REPRODUCED | 1,818 | Current versions, start date in 2025, 16 jurisdictions, 398 permits. 1,782 without anticipated-bypass notices. 102 of them were received in 2026. |
| TX + MD + NC list 5,971 events for 2025 | REPRODUCED (as rows) | 5,971 rows; 5,894 de-duplicated | 4,184 + 1,026 + 761. Texas has 4,110 distinct incident numbers. |
| Maryland 3,694 rows in total | REPRODUCED | 3,694 | Start dates 2023-01-04 to 2026-12-16. |
| Texas 56,545 rows to 2026-08-29 | REPRODUCED | 56,545 rows; 56,456 distinct incident numbers | Latest received date 2026-08-31; dataset last updated 2026-09-24. |
| North Carolina 3,431 features | REPRODUCED | 3,431; 3,427 distinct incident numbers | Every feature was created between 2026-11-01 and 2026-12-18, so the layer was rebuilt recently. |
| 24 jurisdictions, 708 permits in EPA file | REPRODUCED | 24; 708 | 19 states, DC, Puerto Rico, Guam, U.S. Virgin Islands and permit prefix NN (Navajo Nation, INFERENCE from EPA's permit numbering). |
| "about 3.3 times" | REPRODUCED for 2025 only | 3.28 | 1.72 for 2026-01-01 to 2026-08-29; 2.5 at 1,000 gallons or more. |

## 5. Extension results

### (a) What EPA's file covers (current events, by start year)

Full table: `outputs/echo_by_state_year.csv`. Five jurisdictions hold 79.6 percent of all current events: IL 1,788; GA 1,339; PR 992; MS 406; AZ 303. Ten permits hold 24 percent. By type: SSO 5,160; CSO 487; bypass 419. By start year: 2023: 201; 2024: 453; 2025: 1,818; 2026: 3,333; no start date: 135.

Reports arrive through EPA's own tool (3,586 current reports) or a state system that shares with EPA (1,638: GA, KY and most of AZ). Seven jurisdictions sent their first report in 2025 or later (GA, PR, KY, IN, NC, NM, UT) and account for 720 of the 1,818 events dated 2025. EPA's download page states that most data collection began in March 2025. (VERIFIED)

No current event exists for MD, NY, CT, CA, FL, NJ, PA, OH, MI, VT or TN.

### (b) State sources, 2025 start dates

Full table: `outputs/comparison_2025.csv`.

| State | Unit in the state file | Rows 2025 | De-duplicated 2025 | EPA current events 2025, same state | Per 100,000 residents (de-duplicated) |
|---|---|---|---|---|---|
| TX | SSO incident rows | 4,184 | 4,110 | 4 | 13.0 |
| MD | overflow rows (SSO, CSO, bypass, other) | 1,026 | 1,024 | 0 | 16.3 |
| NC | SSO incident features | 761 | 760 | 0 | 6.8 |
| NY | notification rows | 4,416 | 2,714 | 0 | 13.6 |
| CT | event rows (701 sewage bypass/SSO + 633 CSO outfall-group) | 1,334 | 1,334 | 0 | 36.2 |
| MA | report rows | 3,410 | 1,897 permit-outfall-days | 0 | 26.5 |
| CA | Category 1 to 3 spill rows | 1,044 | 1,003 | 0 | 2.5 |
| Seven states | mixed | 16,175 | 12,842 | 4 | |
| EPA file, all jurisdictions | events | 1,818 | 1,818 | | IL 6.0; GA 3.3; RI 6.1 |

The seven-state total is shown only to size the absence. It adds unlike units and should not be quoted as a count of spills.

Indiana, listed as a candidate, did not hold up: the file linked from the state page (`wastewater_bypass.zip`) contains spreadsheets for 2005 to 2013 and PDFs for 2014 to 2016, all dated 2021. (VERIFIED) Vermont, Florida, Georgia, Washington and Tennessee were not tested.

### (c) Event-level overlap where a state is in both sources

| State | EPA current events (permits) | Found in the state source | Reading |
|---|---|---|---|
| TX | 8 (5) | 2 by permit, date and volume; up to 5 by date and volume alone | Partial overlap. The Texas file identifies permits mostly by state permit number, so joining is unreliable. |
| NC | 6 (1) | 0 within 5 km and 3 days | The one EPA permit is a tribal system that reports to EPA, not to the state program. No double counting, and no overlap by design. (INFERENCE from permit name and identifier types) |
| MA | 21 (3) | 8 same permit and day; 13 within one day | In the other direction, the state file has 195 discharge days at those three permits and 6 of them are in EPA's file. Most state rows are wet-weather CSO activations, which the federal rule requires as event reports only in limited cases. |

Double counting between EPA's file and these state sources is therefore negligible (at most 4 events in 2025).

### (d) Definitional traps

| Trap | Evidence | Consequence |
|---|---|---|
| Report versions | EPA all-versions file 7,080 rows against 6,066 current | Use the current file or the flag. |
| Notices against incidents | NY: 4,416 notification rows against 2,714 incidents in 2025. MA: 3,410 rows against 1,897 permit-outfall-days | Never count rows. |
| Planned work | EPA file includes 253 anticipated-bypass notices | Exclude or show separately. |
| Type mix | TX and NC are SSO only. MA is about 97 percent CSO-permittee rows (40 SSO rows in 2025). CT adds permitted secondary-treatment bypasses. EPA covers SSO, CSO and bypass | Compare within type only. |
| Federal scope is narrower | EPA's page: bypasses, wet-weather CSOs that endanger health or the environment, dry-weather CSO discharges, SSOs reaching U.S. waters, SSOs from permit noncompliance | State totals include events the federal rule does not ask for. |
| Volume thresholds | CA file leaves out Category 4 spills. Median reported volume 2025: TX 300 gal, MD 408, CA 500, NC 1,000, EPA 3,765. Share under 1,000 gal: TX 66 percent, MD 59, NC 49, EPA 38 | Offer a like-for-like band, for example 1,000 gallons or more. |
| Volumes are estimates | NY: 1,219 of 2,714 incidents in 2025 give a rate (gallons per minute) rather than a total. Maryland's page says amounts may be estimated by best professional judgment | Do not sum volumes across sources. |
| Citywide rows | NY has 95 "city wide CSO" incidents in 2025 that each stand for many outfalls | A row is not always one location. |
| Coding inconsistency | In EPA's file code 4 is labelled "Anticipated bypass notice" and code 3 the wet-weather CSO category; the column metadata file gives the reverse numbering | Filter on the description, not the code. |
| Time coverage | TX ends 2026-08-29 (169 rows in August 2026 against 334 in July). NY has 8 incidents in December 2025; the sheet named "December 2025" holds November | State the data-through date per source. |

**Fair comparisons:** same state, same event type, same period, EPA current file against that state's de-duplicated incidents, reported as coverage. **Unfair:** cross-state rankings, a summed "national" count, volume totals across sources, or any wording that treats absence from EPA's file as non-reporting.

### (e) What is already published

- **nationalsewerspills.com** (VERIFIED, homepage opened once in a browser on 2026-12-18). The page says "EPA ECHO DATA, UPDATED WEEKLY", "Data through Dec 8, 2026", "5,848 events across 22 states/territories", with filters, a map and trend views. It states that absent states "report through their own programs, not EPA's national feed" and that "California reports through CIWQS", pointing to a sister site, californiasewerspills.com (not opened). It names its builder as a company presenting the site as a demonstration. It covers the federal file only; it does not ingest TX, MD, NC, NY, MA or CT, and it publishes no federal-against-state comparison. Access note: its robots.txt disallows a list of named AI crawlers (ClaudeBot, Claude-Web and anthropic-ai among them) under a heading about training-data collection, and allows all other agents with a 10-second crawl delay. The visit was limited to robots.txt, the homepage shell, a sitemap request (404) and one browser load of the homepage; nothing was stored beyond the figures quoted here, and no data endpoint was called directly. Readers who take a stricter view of that robots.txt should treat this bullet as search-result-level evidence.
- **Associated Press, 10 March 2026** (VERIFIED, read in a syndicated copy at https://www.clickondetroit.com/news/national/2026/03/10/beyond-the-potomac-river-sewage-spills-threaten-cities-with-old-infrastructure-and-little-funds/). AP reported: at least 18.7 million people served by roughly 1,000 utilities in serious violation of pollution limits and at least 2.7 million with a system that violated federal rules continually over three years (AP analysis of federal data); "about half of states" do not publicly report overflows (AP review of state reporting practices); EPA extended the electronic reporting deadline from 2025 to 2028 for a majority of states; "tens of thousands" of overflows a year. AP published no count of events in EPA's file against state files and no dataset. apnews.com and wtop.com name this kind of automated reader in robots.txt and were not opened; the syndicating site's robots.txt lists only training crawlers, and one article page was read.
- **GitHub** (3 searches): no cross-state harmonized dataset found.

### (f) Population in states with event-level data

| Set | Share of U.S. population (50 states + DC, 1 July 2025) |
|---|---|
| Seven state sources opened today (TX, MD, NC, NY, CT, MA, CA) | 34.9 percent |
| TX, MD, NC only | 14.4 percent |
| States with broad presence in EPA's file (100+ events and 20+ permits: AZ, GA, IL, MS, NE, NH, RI, SD) | 11.7 percent |
| Union of the two rows above | 46.7 percent |
| Any state with at least one EPA event | 36.5 percent |
| Union plus four untested candidates (WA, VT, FL, TN) | 58.2 percent (SPECULATION until tested) |

These are shares of people living in a state, not of people served by a sewer system that reports. They are an upper bound on coverage.

## 6. Objections tested

| # | Objection | Verdict | Evidence |
|---|---|---|---|
| 1 | "This is a schedule, not a gap." States that build their own systems are not yet required to share. | NEEDS_CAVEAT (fatal to any "failure" framing) | EPA's page lists 35 states with alternate deadlines of 2028-12-21, including TX, MD, NC, NY, CA. EPA's file carries an "in development" caveat. CT and MA are not on that list; their status under EPA's separate extension for its own tools was not determined. |
| 2 | "You are counting different things." | NEEDS_CAVEAT | Rows against incidents (NY 4,416 against 2,714; MA 3,410 against 1,897; EPA 7,080 against 6,066). Per-capita rates from 2.5 to 36.2 per 100,000. A cross-state sum has no meaning as a spill count. |
| 3 | "State rules sweep in small spills the federal rule does not ask for." | NEEDS_CAVEAT | Medians 300 to 1,000 gallons in state files against 3,765 in EPA's. At 1,000 gallons or more the three-state ratio falls from 3.28 to 2.5 but does not vanish (2,119 against 846). |
| 4 | "2025 was a ramp-up year and the file is filling in." | NEEDS_CAVEAT | Collection mostly began March 2025; 720 of 1,818 events come from jurisdictions first reporting in 2025 or later; ratio 1.72 for January to August 2026. But the growth is in other states: TX, MD and NC together have 4 events in 2025 and 9 in 2026. |
| 5 | "The state events are already in EPA's file under other identifiers." | FAILS | Overlap measured: TX 2 to 5 of 8, NC 0 of 6, MA 8 to 13 of 21. At most 4 EPA events in 2025 fall in the seven states. |
| 6 | "More reports means better reporting, not more sewage." | NEEDS_CAVEAT | One owner files 40 percent of Maryland's 2025 rows; five permittees file 74 percent of Massachusetts rows; three jurisdictions hold 79 percent of EPA's 2025 events. Any ranking would mostly rank diligence and rule strictness. |
| 7 | "This has been published." | NEEDS_CAVEAT | The qualitative gap is public (AP; EPA's own caveat; the independent map's coverage note). The measured state-against-federal comparison and a harmonized state layer were not found. |

## 7. Definitions a first public version would need

- **Event:** one discharge at one location with one start time, after collapsing report versions, follow-up notices and duplicate rows. Publish the rule per source and both raw and de-duplicated counts.
- **Federal baseline:** EPA's current file on a stated snapshot date, anticipated-bypass notices shown separately.
- **Period:** by event start date, with a stated data-through date per source and the trailing months of lagging sources excluded.
- **Type:** SSO, CSO and bypass kept apart; permitted wet-weather CSO activations flagged.
- **Volume:** as reported; rates not converted; a 1,000-gallon band and a reached-surface-water flag for like-for-like views.
- **Metric:** "share of a state's own published events, of a given type and period, that appear in EPA's file", shown beside that state's sharing deadline. Described as coverage, never as compliance.
- **Not published:** cross-state rankings, a national total, or utility league tables.

## 8. Strongest finding supported today

In EPA's file dated 2026-12-17, seven states that publish their own event-level files (TX, MD, NC, NY, CT, MA, CA; 34.9 percent of the U.S. population) account for 4 of the 1,818 events starting in 2025, while those states' own files list about 12,800 de-duplicated records for the same year. Caveat in one sentence: five of the seven have EPA-approved deadlines of December 2028 to share this data, the state files follow different and mostly broader reporting rules than the federal one, and the records are self-reported and not comparable across states.

## 9. Feasibility notes

- **Volumes:** about 96 MB for everything; the whole pipeline ran in about 10 seconds on a laptop with the Python standard library only.
- **Rate limits:** none met. Socrata served 56,545 rows in one unauthenticated request. ArcGIS pages at 1,000 records.
- **Hardest step:** New York. Six header layouts in one workbook, three date formats, no incident id after March 2025, a month missing, latitude and longitude headers swapped in some sheets. Expect it to change again.
- **What broke:** the Census API now asks for a key (the published CSV was used instead); Connecticut links carry revision tokens and file names are a year ahead of their contents; Indiana's file is ten years stale; EPA's extension memos are PDFs whose text does not extract; the North Carolina layer was rebuilt in November 2026, so identifiers may not be stable; Massachusetts was read from a third-party archive rather than the state portal.
- **Upkeep risk:** each source has its own way of failing silently. A monthly run needs row-count and date-range checks per source, and a person to fix New York and Connecticut by hand a few times a year.
- **Personal data:** the North Carolina service and the California file contain names of staff or certifying officials; New York rows contain street addresses. None of these fields are needed and none are written to `outputs/`.

## 10. How to re-run

```
sh scripts/fetch.sh /path/to/downloads          # about 96 MB, public URLs only
sh scripts/run_all.sh /path/to/downloads /path/to/outputs
```

Requires `curl`, `unzip` and Python 3 (tested with 3.14 only; standard library only; scripts are run with `python3 -I`). Results will differ from this snapshot because every source is updated daily or weekly.

## 11. Files

- `scripts/01_echo.py`: EPA file by jurisdiction, year, type, version.
- `scripts/02_states_md_tx_nc.py`: Texas, Maryland, North Carolina.
- `scripts/03_states_ny_ct.py`: New York, Connecticut (uses `xlsx_min.py`, a small standard-library workbook reader).
- `scripts/04_ma_and_overlap.py`: Massachusetts and event-level overlap.
- `scripts/05_objection_tests.py`: volume, onboarding, window and concentration tests.
- `scripts/06_ca_and_population.py`: California, comparison table, population shares.
- `outputs/`: nine small JSON and CSV files with aggregate counts only.

## 12. Not checked

- EPA's Phase 2 implementation dashboard (which states use EPA's tool for sewer overflow reports, and when).
- The legal status of Connecticut and Massachusetts under EPA's extension for its own tools.
- Vermont, Florida, Georgia, Washington and Tennessee data; the remaining states one by one.
- Whether state files are themselves complete. Texas, for example, depends on what utilities report to the state.
- californiasewerspills.com and the Massachusetts state portal itself.
