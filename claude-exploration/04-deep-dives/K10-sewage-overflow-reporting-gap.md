# K10 deep dive: sewage-overflow reporting-gap audit (state records against EPA's national file)

> **Correction, 2026-12-21.** The lead finding here, that Georgia's spills reach EPA's national file without their size, is withdrawn as worded. A later check ([decisive check](../05-validation/K10-sewage-overflow-reporting-gap/decisive-check/README.md)) found the amount in a different EPA download (ICIS-NPDES), in a comment field, for 1,020 of the 1,357 Georgia events (75%). The overflow file itself still shows no size for any of them. Two other figures are corrected: Arizona is 0 of 228 events with a size, not 0 of 33, and the combined count is 19 of 1,628, not 19 of 1,433.


Date: 2026-12-21. Labels: **[V-me]** VERIFIED today by this analyst (opened or computed); **[V-1]**, **[V-2]**, **[V-R]** VERIFIED on 2026-12-18 by the first analyst, the second reviewer or the replication analyst; **[INF]** INFERENCE; **[SPEC]** SPECULATION; **[SRO]** search result only. S-numbers resolve to URLs in the source key. Every count is a count of reports filed under one jurisdiction's own rules; nothing here says that a utility, a state or EPA broke a rule. **[FC]** marks a claim re-checked on 2026-12-21 by an independent fact-check; classifications and sources are in the Fact-check log at the end.

> **Summary**
>
> **What it is.** A time-boxed, reproducible audit of how the sewer-overflow records that states publish compare with EPA's national event file: a per-state status table (EPA-approved sharing deadline, events in EPA's file, what the state publishes), a record-level reconciliation where both records exist (today mainly Georgia), dated snapshots of state lists that roll over, and open parsers for seven state files. Not a national record, a map or a ranking.
>
> **Verdict.** Worth a 48-hour test first, and only as a short data release: the gap itself is a schedule EPA already publishes, no request from a professional was found in four rounds of searching (which is not proof that none exists), and the engineering is modest.
>
> **Size.** About 70 to 100 hours over six to eight weeks, then four hours a quarter. Not months of evenings, and a weak choice if technical credibility is the main goal.
>
> **Scores.** Impact 3, gap 3, recognition 3, adoption 2, sophistication 2, feasibility 5 (2.90 on the mission weights).
>
> **Checked today.** EPA's file was refreshed this morning: 6,093 current events, still 1,818 for 2025, still 4 of those in the seven portal states. EPA's deadline page, GAO's status and the Federal Register show no change since 2026-12-18. **New today:** events that reach EPA through a state-built system rarely carry a spill size: 19 of 1,433 have a volume or a rate, against 4,271 of 4,406 through EPA's own tool (4,250 a volume, 21 a rate only). That group is three jurisdictions and 95 percent Georgia (Georgia 0 of 1,357, Kentucky 19 of 43, Arizona 0 of 33), so it is a Georgia finding. A Georgia re-test matched 27 of 32 state permit-days.
>
> **Fact-check (2026-12-21).** 75 claims were re-checked against their sources; the EPA, Georgia, Maryland, Texas and North Carolina figures were recomputed and the replication package was re-run. The data figures reproduce. Seven claims were corrected, three softened as not supported by their source, three could not be opened and three had no source. Two conclusions changed. (1) The launch finding is narrowed from "state-run systems" to Georgia, because Kentucky's state-system events do carry volumes. (2) Georgia's earlier daily lists were still downloadable from the state's own site (five dated files tested, back to 2026-01-05), so the snapshot store and the nonprofit archive matter less than stated. The verdict and the scores are unchanged.

## 1. The problem

Sewer systems must report overflows and bypasses, but the reports go to roughly fifty state and federal systems that count different things [INF; no source gives the number]. EPA's electronic reporting rule set 21 December 2025 as the date for these reports to be filed electronically and shared nationally [S6, V-me]. EPA has approved 34 states to share the data as late as 21 December 2028; most of the approval memos are dated 6 November 2025, before the deadline [S4, V-me, FC], and its download page says the national file "is currently in development and does not represent all" events [S1, V-me]. At least seven states publish their own event files [S22, V-R]. No published measurement of how the two sets of records relate was found: how much of what a state publishes reaches the federal file, and whether a record arrives intact [searches only; see the Fact-check log].

**Example.** On 19 January 2026 the Potomac Interceptor, a 72-inch sewer main, breached in Montgomery County, Maryland. Three official records describe it [all V-me]:

| Record | Identifier | Volume |
|---|---|---|
| Maryland Department of the Environment web page [S9] | none | About 243 million gallons (estimate) |
| Maryland open-data portal [S10] | MDC521199, owner DC Water | 280,000,000 gallons |
| EPA national file [S2, S3] | DC0021199 | 242,000,000 gallons in the current version. Five report versions were received between 2026-01-20 and 2026-04-16; the superseded ones give no volume or 217 in the gallons field, and a start time five hours later; the versions without a volume carry a rate of 833,333.3 gallons per hour [FC] |

These are estimates made at different times. But this is a heavily covered spill [INF]: a script that merged the two files would count it twice, and one that read EPA's all-versions file would count it five times. For ordinary spills in New York or California there is no federal row at all, and Texas has 8 federal events (4 dated 2025) against thousands of rows in its own table [V-me, FC].

## 2. Evidence

| Who | What they state | Date | Source, label |
|---|---|---|---|
| GAO, GAO-23-105285 | EPA lacks consistent national data on combined sewer overflows; three recommendations open; EPA now expects full implementation by December 2028 | Report 2023-01-25; status as of February 2026 | S7, V-me (summarising fetch), V-1. A direct request on 2026-12-21 was refused (403), so the fact-check also read it only through a summarising fetch [FC] |
| EPA, download page | The "in development" caveat quoted above; more data to come as states start sharing | Page updated 2025-06-25 | S1, V-me |
| EPA, deadline page | 34 states approved to share all Phase 2 data by 2028-12-21 (Rhode Island for one report type); a separate memo signed 2025-11-09 gives more time for reports that use EPA's own tools (its new date is not in the page text and the memo does not extract as text [FC]); the rule allows no deadline beyond 2028-12-21 | Page updated 2026-12-01 | S4, V-me |
| Associated Press | About half of states do not publicly report overflows; deadline extended from 2025 to 2028 for most states. No dataset published | 2026-03-10 | S8, V-R, V-2 (syndicated copies). Not opened in the fact-check: the syndicating site's robots.txt names ClaudeBot. Search-result summaries on 2026-12-21 agree on the first two statements [SRO] |
| Texas CEQ | As of 19 December 2025 EPA's NeT Sewer tool was not ready to accept Texas data; utilities keep using the state form | Page modified 2026-05-06 | S12, V-me |
| Mississippi DEQ | Five-day overflow reports must go through EPA's tool from 2025-12-21. EPA's file holds no Mississippi events dated 2025 and 392 dated 2026 | Notice 2025-09-16 | S13, V-me, FC; counts recomputed on EPA's 2026-12-21 file [FC] |
| Practitioners | A Georgia riverkeeper group copies the state's 30-day list every business day; a Florida estuary programme parses state pollution notices; students push EPA's file to a sheet for a journalism-lab project | 2025 to 2026 | S16 (V-2 only; not opened in the fact-check, see access limits); S26, S27 (V-2; repository pages re-read, FC) |

Not found: an inspector-general report on Phase 2 (one search today), a new Federal Register notice on the rule (six API queries today), or any request for a cross-state file (about 30 web queries by three analysts). The fact-check added three web searches, one Firecrawl search, 13 GitHub searches, three OpenAlex queries, three Hacker News queries, three Federal Register queries and one GovInfo query on 2026-12-21 and found none either. A search that finds nothing does not prove that nothing exists.

## 3. Existing workflow

1. A utility reports a spill to its state under state rules, or through EPA's NeT-SewerOverflow tool where EPA runs the programme or the state has adopted it [S1, S13, V-me].
2. The state publishes in its own form, if at all: open-data tables (Texas, Maryland), a map layer (North Carolina), workbooks (New York, Connecticut), a portal (Massachusetts), a flat file (California), a rolling 30-day list (Georgia) [S22, V-R; S15, V-me].
3. Once its deadline arrives, a state with its own system must transfer each report to EPA within 40 days and answers for the quality of the transfer (40 CFR 127.21 to 127.23) [S6, V-me]. EPA's download page says the data are refreshed daily; the zips seen carried modification dates of 2026-12-17 and 2026-12-21 [S1, S2, FC].
4. A reporter, advocate or analyst opens one state's portal or files a records request. AP did one national review [S8]. Local groups run single-state collectors [S16, S26].
5. Anyone who wants to know whether the state and federal records agree compares them by hand. No published comparison was found [V-1, V-2, V-R, V-me, FC; searches only].

## 4. The bottleneck

Step 5 is the slow one, for specific reasons:

- **Identifiers differ.** The same pipe is MDC521199 in Maryland's file and DC0021199 in EPA's [V-me]. North Carolina's layer carries only state collection-system numbers; Texas mostly state permit strings [S22, V-R].
- **Units differ.** New York's 4,416 notification rows for 2025 are 2,714 incidents; Massachusetts' 3,410 rows are 1,897 permit-outfall-days [S22, V-R]. EPA's all-versions file has 7,110 rows for 6,093 current events [V-me].
- **Scope differs.** State rules take in smaller spills: median reported volume in 2025 was 300 gallons in Texas against 3,765 in EPA's file [S22, V-R; reproduced by re-running the package, FC]. The EPA figure depends on the filter: it is 3,150 if every non-blank EPA volume for 2025 is used [FC].
- **Sources stall or vanish.** Each Georgia list covers 30 days only [S15, V-me]. The state's dated daily files for 2026-01-05, 2026-06-01, 2026-11-02, 2026-12-17 and 2026-12-18 were still downloadable from its site on 2026-12-21, so the earlier lists tested had not vanished [FC]. The Texas table was last updated on 2026-09-24 [S11, V-me]. North Carolina's layer was rebuilt in November 2026 [S22, V-R].
- **It is nobody's job.** GAO's recommendations go to EPA; each state checks its own transfers; no outside body compares the two [INF].

The absence itself is not the bottleneck. Of 6,093 current events, 102 (1.7 percent) come from the 34 extension states, and 27 of those states have none [V-me]: EPA's published schedule, as the second reviewer found.

## 5. Proposed product

**First public version (week 8).** One page with four parts.

- **State status table.** One row per jurisdiction: EPA-approved sharing deadline; events in EPA's file by year and type; route (EPA tool or state system); share of those events with a volume, coordinates and end time; what the state publishes (unit, de-duplicated count, data-through date, link).
- **Reconciliation pages** where both records exist: Georgia first, then the small Massachusetts and Texas overlaps and the DC and Maryland border case. Two-way match rates at stated tolerances; every unmatched row listed with a reason or marked unexplained.
- **Snapshots.** Dated, hashed copies of sources that roll over. Georgia's daily list matters most, because it gives spill quantities that EPA's copy of the same events does not carry. Its earlier dated files were still on the state's site on 2026-12-21 (five tested), so a snapshot store is insurance and not the only copy [FC].
- **Parsers and a methods note.** Seven state parsers and the EPA baseline, each with its counting rule.

**Downloads.** CSV and Parquet per source: source record id, derived event key, permit ids, start and end time, type, volume as reported with a rate flag, reached-water flag, county, rounded coordinates, source rows collapsed, snapshots seen, match key and method. No names, no street addresses.

**Cadence and the version after six months.** Automated weekly pulls (Georgia daily) and a versioned release each quarter. By month six: two or three releases; an alert when a state's first events appear in EPA's file, followed within 30 days by that state's reconciliation; six months of Georgia snapshots; agency replies printed beside the findings they concern. A maintained multi-state file only if a named professional asks.

**Deliberately not.** No national total, state or utility ranking, all-events map, health or compliance claim, or real-time alert; nothing for states that publish nothing.

## 6. Target users

All inferred; no request was found.

- **Water data stewards** at Georgia EPD, in the 34 extension states and in EPA regions (the readers EPA's dashboard appears to address [INF]; the page is a script shell and its content was not read): see what arrives in EPA's file before 2028 and fix field mappings.
- **GAO Natural Resources and Environment analysts** tracking GAO-23-105285: an outside measure of state data reaching EPA.
- **Climate, water and data reporters** at AP and at Georgia, Texas and Maryland newsrooms: anniversary follow-ups with row-level links.
- **Staff who keep local spill records** at WWALS Watershed Coalition and at Potomac and Houston waterkeeper groups: check their state's record against the federal copy.
- **Water attorneys and analysts** at the Environmental Integrity Project and NRDC: state counts with definitions, for comments.
- **Epidemiologists** who use overflow events as an exposure measure (one-state studies today [S32, V-me, title only]): parsers and counting rules.

## 7. Available data

| Dataset | Size, format | Freshness | Terms | Verified |
|---|---|---|---|---|
| EPA current and all-versions zips [S2, S3] | 1.2 and 1.6 MB, CSV | Modified 2026-12-21 | Federal, no login | V-me downloaded, counted |
| EPA deadline page [S4] | HTML table | 2026-12-01 | Public | V-me 34 full extensions read |
| EPA Phase 2 dashboard [S5] | Visualisation app | Refreshed 2026-12-14 [V-2] | Public; needs a browser | V-me page text only; per-state tool choices not read. A plain fetch on 2026-12-21 returned a shell with no readable text [FC] |
| Texas SSO table [S11] | 56,545 rows, Socrata | Rows to 2026-08-29; updated 2026-09-24 | No licence field | V-me count; V-R contents |
| Maryland overflows [S10] | 3,701 rows, Socrata | 2026-12-21 | "Public Domain" | V-me count, January 2026 rows |
| North Carolina SSO layer [S17] | 3,436 features, ArcGIS REST | Live | None stated; name fields | V-me count; V-R contents |
| New York workbook [S18] | 11.7 MB XLSX, 28 sheets | Modified 2026-12-16 | None stated; street addresses | V-me header; V-R contents |
| Connecticut workbooks [S19] | 10 XLSX linked on 2026-12-21 (6 on 2026-12-18) | Through 2025 events | None stated | V-R; link count and 2025 rows re-run, FC |
| Massachusetts, via AMEND archive [S20] | 5.2 MB CSV | Modified 2026-12-21 | None stated; third party | V-me header; V-R contents |
| California spill flat file [S21] | 11.5 MB text | Modified 2026-12-21 | None stated | V-me header; V-R contents |
| Georgia 30-day list [S15] | 24 to 25 KB spreadsheet, 55 rows | Each business day; five earlier dated files tested were still served [FC] | None stated; spill-site addresses | V-me downloaded, matched |
| Georgia archive at WWALS [S16] | Daily files since 2026-01-02 [V-2] | Running | Ask permission | Not used: see below |

**Access limits.** The nonprofit archive's robots.txt names two Claude crawlers; its index was loaded once today in the same batch as robots.txt, and nothing was taken. The national map's robots.txt names AI crawlers; the site was not opened today. AP and WTOP name automated readers and were not opened [V-R]. The site that syndicates the AP story (S8) also names ClaudeBot in its robots.txt (read 2026-12-21), so the fact-check did not open it [FC]. GAO's page refused a direct request (403) and was read only through a summarising fetch [FC]. Georgia's earlier lists were fetched from five dated addresses of the same form as the one linked on the state's page; that pattern is not documented by the state [FC]. Tennessee's viewer and a Washington page return 403; California's map service shows a bot check [V-1]. EPA's extension memos do not extract as text [V-2]. None was worked around.

## 8. Competitive analysis

| Actor | Covers | Leaves open |
|---|---|---|
| EPA ECHO file and deadline page [S1, S4]. In progress: Texas is waiting on EPA's tool [S12]; Maryland and Connecticut were approved for it in October 2026 [S14, V-me] | The national schema; which states may wait | Counts per waiting state; any comparison with state records |
| National Sewer Spills, independent [S23] | Map of EPA's file only; says absent states report through their own programmes [V-R, one homepage load]. A search snippet on 2026-12-21 still gave data through 8 December [SRO; not re-checked in the fact-check] | State sources; comparison. Could add them quickly [SPEC] |
| State portals; Georgia's weekly story map [S15, V-me]; WWALS archive [S16, V-2] | One state each | Cross-source checks |
| Open source: SkyTruth and Tampa Bay Florida parsers [S25, S26]; enviolations [S24]; a student pipeline, cso-insight and a CBS News repository [S27, S28, S33, V-1] | Florida notices; 74 connectors, including North Carolina and Alabama overflow layers alongside EPA's ECHO [FC]; EPA's file to a sheet; Massachusetts quality checks; outfall locations. Last pushes to the first three: 2026-09-24, 2025-11-21, 2026-04-27 [V-me] | Overflow-specific cross-state work, EPA's overflow schema, any audit |
| AP review, March 2026 [S8] | The qualitative national story | Numbers, data |
| Academic work | Single-city or single-state studies; four OpenAlex queries today found no multi-state U.S. event dataset [V-me]; three more in the fact-check found none [FC] | The comparison |
| Commercial sensor vendors | Sold to utilities [V-1, not opened] | Public records |
| Britain: Top of the Poops, sewagemap.co.uk [S29, V-1, V-2] | National maps on mandated uniform monitor data; at least seven British repositories pushed since mid-November against no U.S. repository dedicated to cross-state overflow events; one general U.S. compliance aggregator (enviolations, above) ingests overflow layers from at least two states [V-me, FC, GitHub search] | Not transferable until U.S. data are uniform |
| Near-miss: Houston hackathon project, 2026-12-12 [S31, V-me, description only] | One city's promised sewer fixes | Everything else |

## 9. Differentiation

The federal-file map exists and the gap is disclosed, so neither is the contribution. Three things are different: (1) record-level reconciliation in both directions, with unmatched rows listed; (2) field completeness by reporting route, which today shows Georgia's events arriving without a size (Kentucky's partly carry one); (3) a versioned method that states its counting rule per source.

Why no one appears to have done it: local groups need one state; EPA does not audit states in public; national users know totals cannot be summed; until 2025 the federal file held almost nothing to compare [INF].

What stops others next month: nothing. The map's builder, a newsroom or EPA could do this in weeks [SPEC]. The value is in being first, careful and reproducible.

## 10. Technical feasibility

**Architecture.** One Python module per source with a declared contract (expected columns, row-count band, date range). Raw files stored with hash and retrieval time; normalised tables in Parquet, queried with DuckDB. A matcher that outputs candidate pairs and reasons. A static site built by a scheduled job; no server. The replication ran all seven state parsers in about ten seconds [S22, V-R].

**Hard parts.**

1. Event identity: collapsing versions, follow-up notices and duplicate reports into one event per source, with the rule published and raw counts kept.
2. Identifier crosswalk: state permit numbers to NPDES ids, using EPA's permit files and, where that fails, date, place and volume.
3. Matching under uncertainty: a one-day tolerance (EPA's Potomac versions differ by exactly five hours, consistent with a time-zone shift [V-me, INF]); a lag cut-off (Georgia events reach EPA a median of 4 days after they start, 27 at the 90th percentile [V-me]); manual review of the rest.
4. Silent upstream change: rebuilt layers, new header layouts, files named a year ahead of their contents [S22, V-R].

**Validation.** Reproduce totals that states publish themselves (Massachusetts and California annual reports, both [SRO]); hand-check every unmatched Georgia row in a test window and a sample of matched ones; sweep tolerances; re-run on a second snapshot; send the state and EPA the draft and print their replies.

**Today's test.** Georgia start dates 2026-11-18 to 2026-12-10, two state snapshots: 27 of 32 state permit-days appear in EPA's file within a day, and 29 of 44 EPA permit-days appear in the state's list. The unmatched EPA rows sit at seven permits and are not explained by type, receiving water or lag [V-me]. The counts reproduce with the state's files dated 2026-12-18 and 2026-12-21 [FC]. The second reviewer's 25 of 50 included the newest week, where EPA lags. Three weeks is a lead, not a finding.

**Timeline (10 to 15 hours a week).** Week 0: the 48-hour test. Weeks 1 to 2: five simple parsers, snapshot store, contract tests. Week 3: New York and Connecticut. Week 4: EPA baseline, completeness by route, status table. Week 5: matcher, Georgia review, small overlaps. Week 6: methods note, site, drafts to agencies. Weeks 7 to 8: replies, fixes, release.

**Monthly cost** (prices not checked; unsourced estimates): domain about $1.50; static hosting $0; scheduled jobs on a public repository $0; storage under 5 GB about $1; archive DOI $0; contingency $10. About $13.

## 11. Adoption strategy

A plan only; nobody has been contacted.

1. **WWALS Watershed Coalition, the staff who run the Georgia archive.** They keep a long history, and the federal copy lacks the quantities in the state's lists. Theirs is not the only copy: the state's own dated files were still downloadable on 2026-12-21 [FC]. Show the Georgia page; ask permission before using their archive.
2. **Georgia EPD watershed branch and EPA's Phase 2 dashboard contact, as data stewards.** Right of reply: is the absence of volumes expected? A reply is validation and impact at once. Show the completeness table.
3. **AP reporters on the March 2026 story, and Georgia data reporters.** The anniversary is 10 March 2027. Show the status table, the Potomac box and the Georgia finding with any agency reply.
4. **GAO analysts on GAO-23-105285.** Status updates came in December 2024 and February 2026 [V-2]. Show the methods note and code.
5. **Environmental Integrity Project or NRDC water staff, or the university lab's next cohort.** Show the per-state definitions and parsers.

A venue: NICAR 2027 (11 to 14 March, Denver) lists a session on public-interest data science for environmental journalism [S30, V-me].

## 12. Public demonstration

- **Launch finding (narrowed in the fact-check).** Georgia's spills reach EPA's national file without their size: none of 1,357 events carries a volume or a rate, while Georgia's own list gives a quantity for 47 of 61 rows [V-me, FC]. Across the three jurisdictions that send data through a state-run system the figure is 19 of 1,433, all 19 in Kentucky (19 of its 43; Arizona 0 of 33), against 4,271 of 4,406 through EPA's own tool [V-me, FC]. The earlier wording, about state-run systems in general, rested almost entirely on Georgia.
- **Visual.** "One spill, three records": the Potomac table.
- **Lookup.** Choose a state: what EPA holds, what the state publishes, its deadline, and whether the two agree.
- **Caveats on every view.** Reports, not measured spills. Absence from EPA's file is permitted until each state's deadline. EPA's data dictionary requires a rate when no volume is entered [S2, V-me], but that may bind only EPA's own tool [INF], and the blanks may be a mapping not yet built [SPEC]. No rankings.

## 13. Impact measurement

- **3 months after release.** Leading: two named professionals have used or corrected it; seven of seven collectors running. Lagging: one public citation or agency reply.
- **6 months.** Leading: each newly sharing state reconciled within 30 days. Lagging: three citations or reuses, or one data fix (Georgia volumes appear in EPA's file).
- **12 months.** Leading: five named users. Lagging: one request to keep it going, which is the trigger for a maintained file; otherwise sunset.

## 14. Failure conditions

- The 48-hour test fails (section 17), judged by 2027-02-15: publish the notebook and stop.
- The Georgia size finding proves to be an artefact of EPA's download and no other field-level difference is found: stop at the status table.
- Before release (target 2027-03-10), EPA, the existing map or a newsroom publishes a state-against-federal comparison with field completeness: publish what exists as a cross-check and stop. (Texas or California rows arriving in EPA's file would retire the third headline but feed the reconciliation.)
- More than two of seven collectors break within 60 days and need over six hours: freeze as a one-off release.
- No citation, reply or reuse by 2027-06-30: archive, keep the quarterly job only. No named user by 2027-12-21: stop.
- A finding is read as an accusation and wording cannot fix it: withdraw that table.

## 15. Verified facts, reasonable inferences, speculation

**Verified today.**
- EPA's file dated 2026-12-21: 7,110 rows, 6,093 current events, 710 permits, 24 jurisdictions; 1,818 events start in 2025 and 3,360 in 2026; five jurisdictions hold 79.7 percent; 27 more current events than on 2026-12-17 and no new jurisdiction [S2, S3].
- Seven portal states hold 4 of the 2025 events (all Texas) and 35 in all years [S2].
- Completeness by route, the Georgia match, the Potomac records and the state file checks, as given above.
- Added in the fact-check: the completeness split by jurisdiction (Georgia 0 of 1,357, Kentucky 19 of 43, Arizona 0 of 33) and the availability of five earlier Georgia daily files on the state's site [FC].
- 40 CFR part 127 lists discharge volume as a data element and sets the 40-day transfer and the 2028 cap [S6].
- A Federal Register notice of 2026-10-29 approves agencies including Maryland's and Connecticut's to receive NPDES reports through EPA's NeT tool [S14].

**Verified by the replication (2026-12-18).** About 12,800 de-duplicated state records for 2025 in seven states with 34.9 percent of U.S. population; a three-state ratio of 3.28 for 2025, 1.72 for January to August 2026 and 2.5 at 1,000 gallons or more; per-capita rates from 2.5 to 36.2 per 100,000 [S22].

**Inferences.**
- Maryland and Connecticut events may reach EPA's file before 2028; the October notice does not name the overflow report.
- Reconciliation gains value as states start sharing.
- Massachusetts is absent from the extension list because EPA runs its programme (background, not checked today).
- Demand is weak: no ask found; every hand-built overflow effort found is single-state.

**Speculation.**
- Other state-built systems will show the same missing fields when they start sharing. Kentucky's partial volumes cut against this [FC].
- An agency would reply to an outsider.
- A regional newsroom would cover the Georgia finding.

## 16. Scores

- **Impact 3.** A small professional niche; the path to a decision is a field-mapping fix, not a spill prevented.
- **Gap 3.** No reconciliation found, but EPA discloses the gap, its file is already mapped and local users serve themselves.
- **Recognition 3.** Regional or water-trade press on a state-specific finding; the national story has run.
- **Adoption 2.** Usable without permission, but no documented ask; needs a champion.
- **Sophistication 2.** Collection, schema mapping, simple record linkage.
- **Feasibility 5.** Six to eight weeks at about $13 a month; scored for the time-boxed audit, with long-term upkeep out of scope.

## 17. Most important unvalidated assumption and a 48-hour test

**Assumption.** That a named professional will act on a reconciliation made by an unaffiliated developer. The technical half is partly tested; demand is untested.

- **Hours 0 to 4.** Pull both EPA zips, Georgia's list and the Maryland table; re-run the replication scripts; record hashes.
- **Hours 4 to 10.** Georgia: match with a seven-day lag cut-off; review each unmatched row on both sides by hand (about 20); tabulate completeness by route; look for Georgia volumes in a second public EPA service to rule out a download artefact.
- **Hours 10 to 14.** Status table for the 34 extension states; the Potomac box.
- **Hours 14 to 16.** A two-page note with CSVs, method and caveats.
- **Then** the developer would write, one at a time, to the five roles in section 11.

**Pass**, 14 days after sending: at least two substantive replies (a correction, an explanation, a data request or stated intent to use), one from an agency or newsroom; and at least 90 percent of unmatched Georgia rows given a documented reason, or the missing volumes confirmed by an agency or a second EPA source.

**Fail.** One or no substantive reply; or the size finding is an artefact and nothing else is found; or more than a quarter of unmatched rows unexplained after six hours. The cost is one weekend.

## 18. Candidate launch headlines

| Headline | Must be true | Already verified |
|---|---|---|
| Georgia's sewage spills reach EPA's national file without their size (narrowed in the fact-check: the state-run group is 95 percent Georgia, and Kentucky's events partly carry volumes) | Still so at launch; not a download artefact; agencies given the chance to explain | Georgia 0 of 1,357; all state-run systems 19 of 1,433 against 4,271 of 4,406 through EPA's tool [V-me, FC] |
| One sewage spill, three official volumes, two permit numbers | Records unchanged; framed as estimates | 242, 243 and 280 million gallons [V-me] |
| Seven states that publish their own spill records account for 4 of the 1,818 events in EPA's 2025 file | Same sentence states that five of the seven have EPA-approved deadlines in 2028 | EPA side [V-me]; state side [V-R] |

None may say or imply under-reporting or non-compliance.

## 19. Questions for the developer

1. Is a short data release acceptable, or must the chosen project show hard engineering? If the latter, choose another candidate and treat this as an optional side release.
2. Will you write to agency staff, reporters and the Georgia nonprofit (for permission to use its archive) yourself, and offer a right of reply? Without that, this stops at the 48-hour test.
3. Are you comfortable publishing a descriptive finding about a named state agency's data?
4. Would you file public-records requests? That changes the scope and the timeline.
5. Can you give four hours a quarter until December 2028?
6. Can the first 16 hours happen in January, so a release can meet the 10 March 2027 anniversary?

## Source key and method note

Today's figures come from short Python scripts (standard library, `-I`) run on files downloaded today; they are not stored in this repository. Method: EPA events are current-version rows; jurisdiction is the permit prefix; route is `electronic_submission_type_code` (ES1 EPA tool, ES2 state system); completeness excludes anticipated-bypass notices and counts a volume or a rate as a size; Georgia matching uses permit and start date within one day.

- S1 https://echo.epa.gov/tools/data-downloads/sewer-overflow-download-summary
- S2 https://echo.epa.gov/files/echodownloads/current_sewer_overflow_and_collection_systems_tables.zip
- S3 https://echo.epa.gov/files/echodownloads/all_sewer_overflow_and_collection_systems_tables.zip
- S4 https://www.epa.gov/compliance/approved-alternate-phase-2-compliance-deadlines
- S5 https://edap.epa.gov/public/extensions/eRule_Phase2/eRule_Phase2.html
- S6 https://www.ecfr.gov/api/versioner/v1/full/2026-12-17/title-40.xml?part=127
- S7 https://www.gao.gov/products/gao-23-105285
- S8 https://www.clickondetroit.com/news/national/2026/03/10/beyond-the-potomac-river-sewage-spills-threaten-cities-with-old-infrastructure-and-little-funds/
- S9 https://mde.maryland.gov/programs/water/Compliance/Pages/Potomac-Interceptor-Sewer-Overflow.aspx
- S10 https://opendata.maryland.gov/d/stgj-u72u
- S11 https://data.texas.gov/d/8kc5-95uk
- S12 https://www.tceq.texas.gov/compliance/investigation/wq-noncompliance
- S13 https://www.mdeq.ms.gov/upcoming-change-for-reporting-sanitary-sewer-overflows-or-bypasses-in-mississippi-effective-december-21-2025/
- S14 https://www.federalregister.gov/documents/full_text/text/2026/10/29/2026-22066.txt
- S15 https://epd.georgia.gov/watershed-protection-branch/wastewater/sewage-spills-report
- S16 https://wwals.net/pictures/spills/
- S17 https://services2.arcgis.com/kCu40SDxsCGcuUWO/arcgis/rest/services/survey123_1766d0b5d5294b05a27751560c1f1f97_results/FeatureServer/0
- S18 https://www.dec.ny.gov/fs/data/SPRTK_Data.xlsx
- S19 https://portal.ct.gov/deep/municipal-wastewater/ct-sewage-right-to-know
- S20 https://openamend.org/data/EEADP_CSO.csv
- S21 https://www.waterboards.ca.gov/water_issues/programs/sso/docs/data_files/Cat1-2-3-Spills.txt
- S22 Replication package in this repository: `05-validation/K10-sewage-overflow-reporting-gap/README.md`
- S23 https://nationalsewerspills.com/
- S24 https://github.com/csheaff/enviolations
- S25 https://github.com/SkyTruth/monitor-jobs
- S26 https://github.com/tbep-tech/sso-reporting
- S27 https://github.com/Prathmesh-S/Harmful-Algae-Bloom
- S28 https://github.com/elementexlabs/cso-insight
- S29 https://top-of-the-poops.org/ and https://www.sewagemap.co.uk/
- S30 https://schedules.ire.org/nicar-2027/nicar-2027-schedule.json
- S31 https://github.com/Blindspot-Hackathon/Blindspot-Hackathon
- S32 https://doi.org/10.1289/ehp14213
- S33 https://github.com/cbs-news-data/combined-sewer-overflows
- Earlier reviews: `03-kill-screen/K10-sewage-overflow-record.md`, `03-kill-screen/K10-second-opinion.md`

## Fact-check log

Independent fact-check, 2026-12-21. Classes: CONFIRMED (source opened or figure recomputed on 2026-12-21); CORRECTED (right value given); NOT SUPPORTED BY SOURCE; SOURCE UNREACHABLE (reason given; no refusal was worked around); UNSOURCED. S-numbers are the source key above. Figures marked "recomputed" come from EPA's zips with server dates of 2026-12-21 (S2, S3), Georgia's daily files and the Socrata and ArcGIS services, read with short standard-library scripts that are not stored in this repository. "Re-run" means the replication package (S22) was fetched and run again on 2026-12-21; its 2025 comparison table came out identical. Totals: 75 claims; 59 confirmed, 7 corrected, 3 not supported, 3 unreachable, 3 unsourced.

| # | Claim | Classification | Source |
|---|---|---|---|
| 1 | The rule set 21 December 2025 for electronic sewer overflow and bypass event reports | CONFIRMED | S6, Table 1 to 40 CFR 127.16 |
| 2 | 34 states approved to share all Phase 2 data as late as 2028-12-21 | CONFIRMED (35 memos listed; Rhode Island's covers one report type) | S4 |
| 3 | EPA approved them "since" the deadline | CORRECTED: most memos are dated 2025-11-06, before the deadline; four are dated after it (Vermont, Texas, Michigan, Rhode Island) | S4 |
| 4 | Quotation "is currently in development and does not represent all" | CONFIRMED | S1 |
| 5 | Download summary page last updated 2025-06-25 | CONFIRMED | S1 |
| 6 | At least seven states publish their own event files | CONFIRMED (re-run); Georgia publishes as well, and S24 reads an Alabama layer that was not opened here | S22; S15; S24 |
| 7 | Potomac Interceptor: breach on 2026-01-19, 72-inch main, estimate of 243 million gallons | CONFIRMED | S9 |
| 8 | Maryland portal row: MDC521199, owner DC Water, 280,000,000 gallons, Montgomery County | CONFIRMED | S10 |
| 9 | EPA file: DC0021199, 242,000,000 gallons current; five versions received 2026-01-20 to 2026-04-16; superseded versions give no volume or 217, and a start five hours later | CONFIRMED (recomputed); the no-volume versions carry a rate | S3 |
| 10 | No federal row at all for ordinary spills in Texas, New York or California | CORRECTED: Texas has 8 current events (4 dated 2025); New York and California have none | S2 |
| 11 | GAO-23-105285: issued 2023-01-25; three recommendations open; status as of February 2026; full implementation expected by December 2028 | CONFIRMED through a summarising fetch only; a direct request returned 403 | S7 |
| 12 | Deadline page updated 2026-12-01; Rhode Island for one report type; no deadline beyond 2028-12-21 | CONFIRMED | S4; S6 (127.24) |
| 13 | EPA's own tools were given the same date | NOT SUPPORTED BY SOURCE: the page gives no date for that memo and the memo's text does not extract; softened | S4; https://www.epa.gov/system/files/documents/2025-11/npdesereportphase2compdeadlinestates.pdf |
| 14 | AP, 2026-03-10: about half of states do not publicly report; deadline moved from 2025 to 2028 for most states; no dataset | SOURCE UNREACHABLE: the syndicating site's robots.txt names ClaudeBot, so it was not opened. Search-result summaries agree on the first two points | S8 |
| 15 | Texas: NeT Sewer not ready for Texas data as of 2025-12-19; page modified 2026-05-06 | CONFIRMED | S12 |
| 16 | Mississippi notice posted 2025-09-16: five-day reports through EPA's tool from 2025-12-21 | CONFIRMED | S13 |
| 17 | EPA file: no Mississippi events dated 2025, 392 dated 2026 | CONFIRMED (recomputed) | S2 |
| 18 | A Georgia nonprofit copies the state list every business day; files since 2026-01-02 | SOURCE UNREACHABLE: its robots.txt names ClaudeBot and Claude-SearchBot; not opened. Rests on the second reviewer | S16 |
| 19 | A Florida estuary programme parses state pollution notices | CONFIRMED (repository description) | S26 |
| 20 | Students push EPA's file to a shared sheet | CONFIRMED (README); "media client" reworded | S27 |
| 21 | No inspector-general report on Phase 2 and no new Federal Register notice on the rule found | CONFIRMED as "none found": three Federal Register queries, one GovInfo query, and one search of the EPA OIG reports page that returned no matching text and is inconclusive | https://www.federalregister.gov/api/v1/documents.json ; https://www.epaoig.gov/reports |
| 22 | EPA republishes its file about weekly | CORRECTED: EPA's page says "refreshed daily"; modification dates seen were 2026-12-17 and 2026-12-21 | https://echo.epa.gov/tools/data-downloads ; S2 |
| 23 | 40 CFR 127.21 to 127.23: transfer within 40 days; the state answers for data quality | CONFIRMED | S6 |
| 24 | Same pipe is MDC521199 in Maryland's file and DC0021199 in EPA's | CONFIRMED | S10; S2 |
| 25 | North Carolina layer carries only state collection-system numbers | CONFIRMED (re-run: all 3,436 permit prefixes are WQCS) | S17 |
| 26 | New York 4,416 notification rows for 2025 are 2,714 incidents; Massachusetts 3,410 rows are 1,897 permit-outfall-days | CONFIRMED (re-run) | S18; S20; S22 |
| 27 | EPA all-versions file: 7,110 rows for 6,093 current events | CONFIRMED (recomputed) | S2; S3 |
| 28 | Median 2025 volume 300 gallons in Texas against 3,765 in EPA's file | CONFIRMED (re-run); 3,150 if every non-blank EPA volume is used | S22 |
| 29 | Georgia shows 30 days only (sources vanish) | CORRECTED: each list covers 30 days, but dated files for 2026-01-05, 2026-06-01, 2026-11-02, 2026-12-17 and 2026-12-18 were still served by the state | S15; https://epd.georgia.gov/document/document/sewagespillsreport20260105/download (and the same form for the other dates) |
| 30 | Texas table last updated 2026-09-24; rows to 2026-08-29 | CONFIRMED | S11 |
| 31 | North Carolina layer rebuilt in November 2026 | CONFIRMED (re-run: every feature created between 2026-11-01 and 2026-12-21) | S17 |
| 32 | 102 of 6,093 events (1.7 percent) come from the 34 extension states; 27 of those states have none | CONFIRMED (recomputed: Alaska 49, Washington 36, Texas 8, North Carolina 6, Idaho, Indiana and Minnesota 1 each) | S2; S4 |
| 33 | EPA zips 1.2 and 1.6 MB, modified 2026-12-21 | CONFIRMED | S2; S3 |
| 34 | Texas table 56,545 rows; no licence field | CONFIRMED | S11 |
| 35 | Maryland 3,701 rows; "Public Domain"; updated 2026-12-21 | CONFIRMED | S10 |
| 36 | North Carolina 3,436 features; name fields present; no terms stated | CONFIRMED | S17 |
| 37 | New York workbook 11.7 MB, 28 sheets, modified 2026-12-16 | CONFIRMED | S18 |
| 38 | Connecticut: 6 workbooks | CORRECTED: 10 annual workbooks linked on 2026-12-21; the 2025 rows are unchanged | S19 |
| 39 | Massachusetts archive file 5.2 MB, modified 2026-12-21 | CONFIRMED | S20 |
| 40 | California flat file 11.5 MB, modified 2026-12-21 | CONFIRMED | S21 |
| 41 | Georgia list: 25 KB, 55 rows, updated each business day, weekly story map | CONFIRMED (24.6 KB) | S15 |
| 42 | The two third-party sites' robots.txt files name Claude crawlers | CONFIRMED (robots.txt only; neither site opened) | https://wwals.net/robots.txt ; https://nationalsewerspills.com/robots.txt |
| 43 | EPA's extension memos do not extract as text | CONFIRMED (one memo tried) | as row 13 |
| 44 | Federal Register notice of 2026-10-29 approves agencies including Maryland's and Connecticut's for NPDES reporting through NeT; it does not name the overflow report | CONFIRMED | S14 |
| 45 | Last pushes 2026-09-24, 2025-11-21, 2026-04-27 | CONFIRMED | S25; S26; S24 |
| 46 | enviolations: 74 connectors including North Carolina overflows | CONFIRMED; it also reads Alabama's overflow layer | S24 |
| 47 | At least seven British repositories pushed since mid-November against no cross-state U.S. one | CORRECTED: the British count holds (more than ten found); enviolations ingests overflow layers from two states, so "none" became "none dedicated to overflow events" | GitHub repository and code search, 13 queries |
| 48 | cso-insight does Massachusetts quality checks; the CBS News repository holds outfall locations | CONFIRMED (READMEs) | S28; S33 |
| 49 | OpenAlex shows no multi-state U.S. event dataset | CONFIRMED as "none found" in three fresh queries | https://api.openalex.org/works |
| 50 | Houston hackathon project created 2026-12-12 | CONFIRMED | S31 |
| 51 | National Sewer Spills shows data through 8 December | SOURCE UNREACHABLE: robots.txt names this kind of reader; not opened; relabelled as a search result | S23 |
| 52 | EPA file: 710 permits, 24 jurisdictions, 1,818 events starting in 2025, 3,360 in 2026, five jurisdictions hold 79.7 percent, 27 more events than on 2026-12-17 | CONFIRMED (recomputed) | S2; S3 |
| 53 | Seven portal states hold 4 of the 2025 events (all Texas) and 35 in all years | CONFIRMED (recomputed) | S2 |
| 54 | Completeness by route: 19 of 1,433 against 4,271 of 4,406; Georgia 0 of 1,357 | CORRECTED in wording: 4,250 carry a volume and 4,271 a volume or a rate; the state-system group is Georgia 1,357, Kentucky 43 (19 with a volume) and Arizona 33 (none) | S2; S3 |
| 55 | Georgia test: 27 of 32 state permit-days in EPA's file; 29 of 44 EPA permit-days in the state list; unmatched rows at seven permits | CONFIRMED (recomputed with the state files dated 2026-12-18 and 2026-12-21) | S15; S3 |
| 56 | Georgia events reach EPA a median of 4 days after they start, 27 at the 90th percentile | CONFIRMED (recomputed) | S3 |
| 57 | EPA's Potomac versions differ by exactly five hours | CONFIRMED | S3 |
| 58 | Georgia's list gives a quantity for 47 of 61 rows | CONFIRMED (distinct rows of the two files in row 55) | S15 |
| 59 | EPA's data dictionary requires a rate when no volume is entered | CONFIRMED | S2 (column metadata file) |
| 60 | Part 127 lists discharge volume as a data element, sets the 40-day transfer and caps extensions at 2028 | CONFIRMED | S6 |
| 61 | About 12,800 de-duplicated state records for 2025 in seven states with 34.9 percent of population; ratios 3.28, 1.72 and 2.5; rates 2.5 to 36.2 per 100,000 | CONFIRMED (re-run) | S22 |
| 62 | NICAR 2027, 11 to 14 March, Denver, lists a panel on public-interest data science for environmental journalism | CONFIRMED | S30 |
| 63 | The exposure study is a one-state study | CONFIRMED (title: Massachusetts municipalities, 2014 to 2019) | S32; https://api.crossref.org/works/10.1289/ehp14213 |
| 64 | 2.90 on the mission weights | CONFIRMED (arithmetic on the weights in `00-mission/brief.md`) | repository |
| 65 | The nonprofit archive holds the only long history of Georgia's list | NOT SUPPORTED BY SOURCE: the state still served five earlier dated files, and the Internet Archive lists captures of some | as row 29; https://web.archive.org/cdx/search/cdx |
| 66 | Data stewards are "the role EPA's dashboard addresses" | NOT SUPPORTED BY SOURCE: the page fetched is a shell with no readable text; relabelled as inference | S5 |
| 67 | Reports go to "about fifty" systems | UNSOURCED; labelled as inference | none |
| 68 | "The most scrutinised spill of the year" | UNSOURCED; reworded | none |
| 69 | Monthly cost of about $13 | UNSOURCED (the document says prices were not checked) | none |
| 70 | Nobody has published a state-against-federal comparison | CONFIRMED as "none found": three web searches, one Firecrawl search, 13 GitHub searches, three OpenAlex queries, three Hacker News queries. Reworded from "nobody" | search channels named |
| 71 | No professional has asked for a cross-state file | CONFIRMED as "none found" in the same searches. Reworded | search channels named |
| 72 | The two British sites exist | CONFIRMED (both respond; content not read) | S29 |
| 73 | Massachusetts and Connecticut are not on the extension list; five of the seven portal states are | CONFIRMED | S4 |
| 74 | Maryland and Connecticut approved for EPA's tool in October 2026 | CONFIRMED (same notice as row 44) | S14 |
| 75 | Texas identifies permits mostly by state permit strings; 4 Texas events in EPA's 2025 file | CONFIRMED (re-run) | S11; S22 |

**Counterexample searches for the "nobody does this" claims (2026-12-21).**

- Web: three searches (state records against EPA's overflow file; the AP findings and any call for a national database; a national newspaper's sewage investigation). No comparison and no request found. Two items appeared in results and were not opened: a USA TODAY article on the Potomac spill, and a Climate Central resource on downpours and overflows whose address returned 404.
- Firecrawl: one search on state records against EPA's file and missing volumes. Only EPA, eCFR and Georgia pages came back.
- GitHub: ten repository and three code searches. The EPA file's table name appears in one repository (S27). The nearest counterexample is S24, which reads North Carolina and Alabama overflow layers and EPA's ECHO into one database, with no overflow-specific comparison.
- OpenAlex: three queries; single-city, single-state or English studies only.
- Hacker News: three queries; nothing relevant.
- Federal Register, GovInfo, EPA OIG reports page: no new notice or report on Phase 2 found.

**Residual concerns.**

- The Georgia size finding has not been tested against a second EPA service, so a download artefact is still possible. It is also one state: Kentucky's 19 of 43 shows that a state-run system can pass volumes.
- Whether blank volumes are expected for Georgia is unknown. EPA's dashboard, which would show how each state collects these reports, was not readable without a browser.
- Georgia's earlier files were found at dated addresses that the state does not document. Five dates were tested. The state could remove them.
- AP's article, the independent map and the nonprofit archive were not opened in the fact-check because their robots.txt files name this kind of reader. Statements about them rest on the earlier analysts or on search results. The deep dive records that its analyst loaded the archive's index once in the same batch as its robots.txt.
- GAO's page was read only through a summarising fetch, which can misstate details.
- The date in EPA's memo on its own tools was not confirmed.
- EPA's refresh cadence is unclear: the page says daily, and the files seen were four days apart.
- "None found" claims rest on searches. They do not show that no agency, newsroom or researcher has done or wants this work.
- Items from the earlier reviews that were not re-checked: the dashboard refresh date, the December 2024 GAO update, the 403 responses in Tennessee and Washington, the California bot check, commercial vendors, and the content of the British sites.
- Connecticut's page linked six workbooks on 2026-12-18 and ten on 2026-12-21. The sources change without notice.
- Demand is untested and the scores are judgement. No correction here raises either.
