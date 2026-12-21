# K02 deep dive: open structured dataset of prison-rape (PREA) audit reports

Date: 2026-12-21. Labels: **[V-today]** opened or computed by this analyst on 2026-12-21; **[V-R]**, **[V-2]**, **[V-1]** opened or computed on 2026-12-18 by the replication analyst, the second reviewer or the first analyst; **[INF]** inference; **[SPEC]** speculation; **[FC]** re-opened or re-computed on 2026-12-21 by an independent fact-checker (details in the Fact-check log at the end). "Summary" after a label means the page was read through a summarising fetch tool. S-numbers resolve to URLs in the source key at the end. Nothing here says that any audit, auditor, agency or facility did anything wrong: the numbers describe what public documents state.

> **Summary**
>
> **What it is.** A one-time archive and an open, versioned dataset built from the roughly 3,400 final PREA audit reports (an estimate [INF]: 3,539 completed audits, of which about 95 percent had a downloadable report in the replication sample) that a DOJ-funded directory lets anyone download. It records what each report states (standards exceeded, met and not met; whether corrective action came first; population; interview counts; the 12-month allegation tables with data-quality flags), with a facility lookup and a method note. It ranks nobody.
>
> **Verdict.** Worth a 48-hour test first, and only as a short data release: access works and parsing works on a 232-report sample, but the headline findings are already public, the engineering is modest, and three sweeps found no professional asking for it.
>
> **Size.** About ten weeks of evenings to a validated first release, then a few hours a quarter. It is not a six-month build. If technical credibility is the main goal, pick another candidate.
>
> **Scores.** Impact 3, gap 4, recognition 3, adoption 3, sophistication 2, feasibility 5.
>
> **Since 2026-12-18.** Nothing material changed: directory live (3,539 completed audits, up 3), both comment deadlines unchanged, all GAO recommendations open (read through a summarising tool; the fact-check could confirm this only in the archived copy of 2026-10-25), no competing dataset found. New today: a rough probe suggests at least one in five "every standard met" final reports records corrective action in its narrative, and 10 of 40 sampled links in DOJ's own list of state audit reports return "not found" (both V-today; details in section 4).
>
> **Fact-check, 2026-12-21.** 78 claims were re-checked against their sources (59 confirmed, 6 corrected, 5 not supported, 2 unreachable, 6 unsourced) and the replication was re-run; it reproduced exactly. Corrections that matter: (1) GAO's May 2026 report already gives a corrective-action count for the federal prison system (4 of 101 audits in the latest cycle, as BOP officials told GAO), so the claim in section 9 that no source reports this for DOJ-regime audits is narrowed to state and local audits; (2) the ICE preprint says its data were "digitally extracted", not extracted by hand, so the "people do this by hand" evidence is thinner; (3) 803, not 800, facility keys have two or more completed audits today; (4) the second reviewer's own check on Oregon and California found a lower every-standard-met share and a much higher interim-report share than the eight strata, so "nearly every" and "one in five" are sample-specific; (5) the keyword probe behind "one in five" has no script in the repository and its exact counts could not be reproduced, though an independent probe on the same 226 reports gave a higher count (60 of 221). The verdict and the scores are unchanged; the differentiation in section 9 is narrower than first written.

## 1. The problem

Every confinement facility covered by the PREA standards must be audited at least once in each three-year cycle, and the agency must ensure the auditor's final report is published on its website if it has one, or otherwise made readily available to the public (28 CFR 115.401(a), 115.403(f)) [S17, V-today, FC]. Each report is a PDF of 98 to 285 pages [S18, V-R] stating how many standards were exceeded, met or not met, with a 12-month table of allegations. A directory operated for DOJ lets anyone download reports for audits started since 2022-06-30, but its export holds metadata only, no findings [S1, V-today]. So a claim about the audit record as a whole can be made by anyone and cannot be checked from outside DOJ without opening thousands of PDFs [INF].

**Example.** On 2025-08-21 the California Office of the Inspector General reported on 74 of 288 PREA allegations closed from March to August 2024 and found that investigators had not performed one or more investigative procedures in 67 of the 74 (91 percent). The corrections department's printed reply cited its "consistent record of full compliance in federal audits" [S9, V-today]. What that record consists of can be checked only report by report. In the replication sample, 47 of 50 California prison final reports (2022 to 2026) list zero standards not met, and 15 of the 50 were issued after an interim report and a corrective-action period [S18, V-R]. Both statements can be true; the second cannot be seen without reading or parsing the reports.

GAO made the national point on 2026-05-05: the 2022 final audit of one federal women's prison stated 100 percent compliance, and ten employees were later charged with abuse alleged between 2016 and 2022 [S2, V-today].

## 2. Evidence

| Who | What they acknowledged | Date | Source, label |
|---|---|---|---|
| GAO | Facilities passed audits despite ongoing abuse; BOP does not analyse facility-level data for trends. Seven recommendations, all "Open" in the archived product page of 2026-10-25; the live page returned 403 to a scripted request on 2026-12-21 | 2026-05-05 | S2 V-today, FC; S3 V-today (summary), FC (Internet Archive copy only) |
| DOJ Bureau of Justice Assistance, via GAO | A February 2024 memo reported a review of over 1,000 audit reports by 127 auditors (early 2022 to early 2023): 412 of those reports were by one contractor's auditors, who were three times more likely to spend an inadequate number of days onsite than other DOJ-certified auditors at non-BOP facilities | Published 2026-05 | S2 V-today, FC |
| Congress | 34 U.S.C. 30307(e)(2)(F): the Attorney General must put all final audit reports for state-run prisons on a website and update it yearly | 2016 | S6 V-today |
| California Inspector General | Example above | 2025-08-21 | S9 V-today |
| DOJ Inspector General | Early BOP audits showed inconsistencies between auditors | 2014-10 | S26 V-1 |
| ProPublica and The Marshall Project | Abuse continued while federal women's prisons kept passing audits; case-based, no bulk audit analysis | 2026-11-17 | S10 V-today |
| The Intercept and LOOKOUT | One audit's stated zero allegations set against records obtained separately | 2026-09-29 | S21 V-today |
| Prison Policy Initiative | Review of over 500 audit results in 21 states: 3 facilities failed in five years (the post does not say how the review was done) | 2017-11-08 | S19 V-1, V-2, FC |
| Brennan Center | Resource-center funding terminated April 2025, partly reinstated for auditing only; 253 certified auditors; a December 2025 DOJ memo told auditors to stop using some standards | 2026-01-26 | S11 V-today |
| Researchers | 230 ICE audits (118 facilities), data "digitally extracted" by five co-authors, method not described further: 70 percent had an initially deficient standard. Still a preprint today (status "Under Review") | 2026-11-25 | S20 V-today (Crossref record), FC (preprint page) |
| Just Detention International | Advocates' guide: many audits have fallen short | 2024 | S24 V-2 |

## 3. Existing workflow

1. A reporter, advocate or oversight analyst picks one facility and finds its audit in the directory or on the agency's website [S1, V-today].
2. They read the PDF for the summary counts and the allegation table.
3. To compare facilities they repeat this report by report: over 500 audit results reviewed at Prison Policy Initiative in 2017 [S19, V-1, FC]; 230 audits by the ICE preprint team, whose paper says the data were "digitally extracted" and does not say how [S20, FC]. GAO read the audit reports of the four facilities it visited, among other documents [S2, FC]. That any of these reviews was done by hand is an inference; no source says so.
4. For older state reports they use DOJ's "State PREA Submissions" spreadsheet, which links to agency websites [S5, V-today].
5. DOJ's PREA Management Office has reviewed audit reports in bulk at least once (over 1,000 reports, described in a February 2024 memo) [S2, V-today, FC], and the contractor that built the Online Audit System says the system was meant to track auditor performance indicators and implementation trends [S23, FC]. No published analysis from that data was found [INF].
6. Each agency publishes its own yearly aggregates in its own format (28 CFR 115.89) [S17, V-today]. BJS publishes national and state-system tables, latest 2021-2022, no new tables since October 2026 [S16, V-today]; its public file omits facility names [S14, V-today].

## 4. The bottleneck

The slow step is turning PDFs into comparable numbers. Observed causes:

- The export has 13 metadata columns and no findings [S1, V-today].
- Four report layouts; question numbers changed twice; 2.6 percent of sampled reports use an older Word form; selected radio buttons are drawings, not text [S18, V-R].
- Allegation tables are typed by hand: in 33 of 232 reports (14.2 percent) the Total row is not the sum of its rows, and allegations equal stated outcomes in only 117 of 228 [S18, V-R].
- The final summary has no field for what was found before corrective action. That sits in free text under each standard, worded differently by each auditor. Rough keyword probe today on the replication's 226 Online Audit System reports: of 221 finals with every standard met, at least 45 (20 percent) record corrective action in a standard's narrative, on up to 22 of about 43 standards; 17 of 182 reports with no interim-report date also do. Sixteen of 16 flagged passages read by eye were genuine; recall is unmeasured, so these are lower bounds [V-today, unvalidated; the probe script is not in the replication package, so the exact counts could not be reproduced]. An independent probe on the same 226 reports with a different keyword list gave 60 of 221 (27 percent), 29 of 182 with no interim-report date, and up to 19 standards in one report; 18 of 18 passages read were genuine, and some describe fixes made informally in the post-onsite phase, not in a formal corrective-action period [FC, unvalidated]. The two probes agree on direction, not on a number.
- DOJ's list of state reports decays: of 40 links sampled at random today, 15 returned a PDF, 10 returned 404, 7 refused a scripted request, 4 timed out, 2 redirected to a home or search page and 2 returned another page [S5, V-today]. An independent seeded sample of 40 of the 1,411 links gave 15 PDFs, 4 other web pages, 10 404s, 7 refusals (403) and 4 with no response [FC]. A 404 to a script does not prove the report has left the agency's site.
- The unfiltered export returns HTTP 500, so pulls go state by state [S18, V-R, FC].

## 5. Proposed product

**First public version (about week 10).**
- A visitor types a facility name and sees each audit since mid-2022: dates, template version, standards exceeded, met and not met, interim-report date, day-one population, interview counts, and the allegation tables exactly as typed, with a flag where a total does not add up. Every value links to the official directory entry and gives a page number.
- State and facility-type summaries with numerators, denominators and counts not parsed.
- Downloads: CSV and Parquet, codebook, validation report with per-field error rates, file-hash manifest, corrections log. Quarterly refresh.
- A method note that leads with what the data cannot show.

**Fields.** Audit number, facility key, agency, state, type, onsite and report dates, template version, standards counts, population, interview counts and the auditor's own answers on interview minimums, allegation and outcome cells as typed, three table flags, lead-auditor name as in the directory.

**After six months, only if section 14 is passed.** A validated "standards needing corrective action before the final report" field; a first-against-second-audit comparison for the 803 facility keys that already have two or more completed audits [S1, FC recount; 800 on 2026-12-18]; a full link check of the DOJ list; a pilot setting audit-stated counts beside three agencies' annual reports.

**It does not** rank auditors, contractors or facilities; score onsite days (the Handbook prescribes no minimum [S15, V-R]); compute abuse rates; publish narrative text, names, e-mail addresses or the experimental payer field; rehost PDFs; or say that any audit was wrong.

## 6. Target users

| User | What they would do |
|---|---|
| Investigative reporters on corrections (ProPublica, The Marshall Project, The Intercept, state outlets) | Pull every audit of a facility or operator in seconds, then verify against the PDF |
| State oversight bodies (California Office of the Inspector General; corrections ombuds offices, not checked) | Answer "full compliance" claims with the share reached after corrective action |
| Advocates (Just Detention International policy staff) | State summaries for comment letters and advocate training |
| Researchers (ICE-preprint authors; UCLA Law Behind Bars Data Project, whose custodial-mortality repository was last pushed 2026-01-05 [S28, V-today]) | Analysis-ready file with codebook and DOI |
| GAO justice team, Senate Judiciary staff | Outside replication of the unpublished 2022-23 review [SPEC] |

## 7. Available data

| Dataset | Size, format, freshness | Terms and limits | Verified |
|---|---|---|---|
| Directory of PREA Audits [S1] | Page shows 4,085 audits; 62 state CSV exports (under 1 MB) give 4,051 rows: 3,539 completed, 438 in progress, 63 cancelled, 11 completed without report; latest completed onsite end 2026-11-20 | No licence; footer says "All rights reserved"; robots.txt does not disallow /audit/ [S27]; the page itself offers the downloads; no API | V-today: all 62 exports pulled (all HTTP 200) and recounted |
| Final-report ZIP export [S1] | About 0.68 MB a report, about 2.3 GB in all [INF]; 95.1 percent of sampled completed rows had a report [V-R] | Filter by state and type; per-report links sit on a host whose robots.txt disallows crawlers and were not used | V-R: 13 ZIPs, 316 PDFs. V-today: one small ZIP (8 PDFs, 4.8 MB, 3 seconds) |
| BJA State PREA Submissions [S5] | XLSX dated 2026-10-07; 1,835 rows, 51 jurisdictions, 104 agencies, 1,480 facility names, audit years August 2020 to August 2024, 1,411 distinct links | Federal file; links go to agency sites | V-today: downloaded, parsed, 40 links tested |
| BJS adult tables 2021-2022 [S16]; ICPSR study 39545 [S14] | System-level counts; sample of jails | Facility names removed; ICPSR page returned 403 to a scripted request | V-R tables; V-today metadata |
| Agency annual reports under 115.89 | Scattered PDFs | Varies | Not collected |

Coverage caveats. The corpus holds audits that happened, not all facilities: 503 completed jail audits in four years [S1, V-today]. DOJ's paperwork notice estimates 13,000 respondents, one PREA coordinator per facility, once every three years [S7, V-today, FC]; the directory shows 2,736 facility keys with a completed audit [V-today]. The difference is unexplained. A BJA page has told auditors since late April 2025 to run paper audits outside the online system "until further notice" [S4, S29, V-today], yet monthly completed counts did not dip (106, 108, 103 in April to June 2025 against 96, 99, 98 a year earlier) [S1, V-today]. The December 2025 memo may break comparability of some per-standard fields [S11, V-today; INF].

## 8. Competitive analysis

| Actor | Covers | Leaves open |
|---|---|---|
| **Government.** PRC directory [S1] | Search, metadata export, report ZIPs | No findings |
| BJA State PREA Submissions [S5] | State reports back to 2020, by link | No findings; ends August 2024; a quarter of sampled links returned 404 |
| DOJ PREA Management Office and the Online Audit System built by a contractor [S2; S23, V-2, FC] | Holds structured answers and auditor indicators [S23]; ran the 1,000-report review [S2] | No published analysis found [INF] |
| Sources-sought notice "PREA Audit Function" [S13, V-today, aggregator page] | A future contractor would "collect and analyze audit data"; posted 2026-05-20, archived 2026-06-25, no award shown | No sign of public release; SAM.gov page not machine-readable |
| Paperwork notice, OMB 1105-0095 [S7, V-today, FC] | Seeks reinstatement of the information collection run through the Online Audit System; comments to 2027-01-08 | Says nothing about a data release |
| Proposed rule of 2026-12-03 [S8, V-today] | Amends definitions, searches, training, screening, incident review; comments to 2027-01-04 (1,457 so far) | Does not touch the audit sections |
| BJS [S16; S14]; GAO [S2]; California Inspector General [S9] | Aggregates; diagnosis; case-file review | No named-facility audit data |
| **Commercial.** Audit contractors, policy-management vendors | Sell audits and compliance | No public analytics found [V-1, V-2; thin] |
| **Open source.** Kids Over Profits repository [S22, V-today] | Parses summary counts from Florida youth-facility reports; pushed today | One state, three fields |
| Other repositories and data hosts | Nothing in 9 GitHub searches today and 24 earlier; nothing on Zenodo, Dataverse, Hugging Face, Hacker News [V-today, V-1, V-2] | |
| **Academic.** ICE-audit preprint [S20]; a 2019 student paper on nine audits [V-1, search result only, never opened]; a 2025 undergraduate thesis testing PREA audit evaluations against staff-misconduct allegations in private and federal prisons [FC, abstract only: https://scholarworks.uark.edu/plscuht/43]; an Urban Institute survey-based award ending 2026-12-31 [V-1; dates FC] | Method; separate DHS regime; small studies | No corpus-wide analysis of DOJ-regime audits and no dataset found |
| **Nonprofits and newsrooms.** Prison Policy Initiative 2017 [S19]; ProPublica and The Marshall Project [S10]; The Intercept [S21]; UCLA Behind Bars (deaths in custody) [S28] | One-off counts; case work; adjacent field | No audit dataset; no custody-data session in the partial NICAR 2027 schedule [S25, V-today] |
| **Non-U.S.** Academic analysis of HM Inspectorate of Prisons surveys [S31, V-2 title only] | An inspectorate's own data | No outsider-built corpus found in French, German or Spanish searches [V-1, V-2] |

Not checked because access was refused: DocumentCloud, MuckRock, The Marshall Project archive, ICPSR pages, SAM.gov attachments. Two web searches and one Firecrawl search today found no published share of audits needing corrective action and no records request for the audit-system data. Correction [FC]: one published figure exists for the federal system. GAO reports, from BOP officials, that of 101 audits of BOP facilities in the latest three-year cycle, four were deemed 100 percent compliant after a corrective action period, and one more facility was in such a period in August 2025 [S2, footnote 41]. The fact-check's own sweep (9 GitHub searches, Zenodo, Dataverse, Hugging Face, Hacker News, OpenAlex, DataCite, 3 web searches, 1 Firecrawl search) found no structured dataset of audit findings, no corrective-action share for state or local audits and no records request; its requests to the MuckRock and DocumentCloud public APIs returned 403, so those two remain unchecked.

## 9. Differentiation

- **Against the directory and DOJ's internal analytics:** findings and tables as open data with provenance per value and a published error rate, for 2022 to 2026 where the one published internal result covers a single year.
- **The field almost nobody has:** what auditors found before corrective action. The ICE preprint reports it for a separate regime (1,337 initially unmet standards, 177 still unmet) [S20, V-today]. For DOJ-regime audits the one published figure found is GAO's count for the federal system (4 of 101 audits compliant after a corrective action period) [S2, FC]; no source found reports it for state or local audits, or by standard.
- **Why others have not done it.** The directory dates from late 2022 [V-1]; the pass/fail result looks uninformative, so people stop there; DOJ has no duty to publish analysis; the natural users are lawyers and reporters [INF; the first is V-1, FC (first Internet Archive capture 2022-10-25), the rest is reasoning].
- **What would stop them next month.** Nothing. A funded newsroom could build this in weeks; DOJ could publish its export at any time. The dated archive and the validation are the only durable assets.

## 10. Technical feasibility

**Architecture.** Fetch (62 CSVs and about 200 state-by-type ZIPs, five seconds apart; 204 state-by-type combinations have a completed audit today [FC]) → private object store with SHA-256 manifest → `pdftotext -layout` and `pdftohtml -xml` → wording-anchored parser → JSON lines with page and anchor per value → validation tables → SQLite and Parquet → static site. No server. Compute is a laptop: 0.2 seconds a report [S18, V-R]. The replication scripts are the starting point.

**Hard parts.**
1. *Template drift.* Three numbering versions, a Word form, a second agency block, possible paper audits. Anchor on wording, keep fixtures per version, return "not extracted" instead of guessing.
2. *Choice fields drawn as graphics.* Text coordinates; agreed with 3 of 3 rendered pages [V-R]; needs 100 before release.
3. *Hand-typed tables.* Store as typed, flag, never repair.
4. *Facility identity.* 2,736 name-city-state keys, 803 with two or more audits [FC; 800 on 2026-12-18], drifting names, complexes audited as one [V-today]. Conservative matching with hand review.
5. *Corrective action in free text.* The only part that is not routine: about 150,000 standard sections, auditor-specific wording, boilerplate that says "no corrective action". Rules first, model-assisted labelling second, a hand-labelled test set, published precision and recall; ship the field only if both clear a stated bar.
6. *Privacy.* One of eight reports read today carries surnames in its narrative [V-today; the analyst's own observation, with no record of which reports, so not re-checked]. Publish no narrative text; strip e-mail addresses and phone numbers.

**Validation.** Stratified random sample of 150 reports (template by facility type), every scalar and table cell read by eye; per-field error rates with intervals; internal checks (summary counts against per-standard determination lines; totals against rows); regression fixtures; public corrections log. Baseline: 144 of 150 scalar fields confirmed, none wrong, 2 not extracted, 4 not checked, 60 of 60 tables correct in ten reports [S18, V-R].

**Timeline at 10 to 15 hours a week.**

| Weeks | Milestone |
|---|---|
| 1-2 | Full archive, manifest, DOJ-list snapshot and link check |
| 3-4 | Parser hardened on all layouts |
| 5-6 | 150-report validation written up |
| 7-8 | Facility keys, cycle links, codebook |
| 9-10 | Static site, method note, release 0.1 with DOI |
| 11-16 | Only after an adoption signal: corrective-action field, first refresh |

**Monthly cost** [INF, list prices not checked today]: domain about $1.50; static hosting $0; 5 GB object storage under $1; DOI deposit $0; CI $0. Budget $10, ceiling $20. Model-assisted labelling, if used, is a one-off under $50.

**Honest level.** Careful parsing, record linkage and validation, with one modest text-classification problem.

## 11. Adoption strategy

Plan only; nobody has been contacted.

1. **Method check: the ICE-preprint authors**, then the UCLA Behind Bars data team. Why now: their paper is under review (reviews received 2026-12-10 [V-2]) and a DOJ-regime file extends it. Artifact: codebook, validation report, one state file.
2. **Harm review: Just Detention International policy staff.** Why now: the proposed rule and the audit-system notice both close in early January 2027 [S8, S7, V-today]. Artifact: two-page neutral note and a state summary.
3. **Oversight: California Office of the Inspector General.** Why: its 2025 findings were answered with the audit record [S9, V-today]. Artifact: the California slice with the corrective-action share.
4. **Reporters: ProPublica and The Marshall Project, then The Intercept.** Why: active series [S10, S21, V-today]. Artifact: histories of the 123 completed Federal Bureau of Prisons audits in the directory [V-today], with page links, timed to NICAR on 2027-03-11 to 14 [S25, V-today].
5. **Trade and state press** only after one of the above has used it.

A route needing nobody's permission: a public comment on the audit-system notice by 2027-01-08, with evidence on table arithmetic and the missing interim-stage field.

## 12. Public demonstration

**Lookup.** One box: facility name → every audit, what it stated, the page.

**Launch finding, if it holds nationally.** In the eight strata, nearly every final report lists every standard met; at least one in five of those records corrective action on the way, and the summary does not show it. The second reviewer's rougher check on Oregon and California found 12 of 163 reports with a standard not met and 81 of 166 with an interim-report date [V-2, unvalidated], so both shares may move a good deal in a national parse. Supporting numbers: one in seven sampled reports has an allegation table whose Total does not add up; a quarter of sampled links in DOJ's list returned 404.

**Visual.** Share of reports stating zero abuse allegations by population band: 62 percent of facilities holding 1 to 50 people, 1.3 percent of those above 1,000 [S18, V-R].

**Caveats that must sit beside it.** Compliance is not safety. Corrective action before a final report is the system working as designed (28 CFR 115.404). Allegation counts are reports, not incidents or rates. Zero mostly reflects size. Today's numbers come from eight chosen strata and a keyword probe, not a validated national parse.

## 13. Impact measurement

| When | Leading | Lagging |
|---|---|---|
| 3 months | Archive holds at least 95 percent of available reports; numeric error at or below 2 percent; at least 2 of 8 approached professionals ask a specific question | One public comment filed with evidence |
| 6 months | At least 3 professionals have requested or reused data; two refreshes | At least 1 published use (article, oversight report, comment letter or paper) |
| 12 months | At least 1 newsroom or oversight body uses it unprompted | At least 3 published uses, 1 academic reuse by DOI; any official response such as a form change |

Page views and stars are not counted.

## 14. Failure conditions

- **By 2027-01-10:** the 48-hour test misses a technical threshold in section 17. Stop.
- **21 days after the sample is shared:** one or no substantive reply from eight people. Keep the private archive and stop.
- **Validation:** numeric error above 2 percent after two rounds of fixes, or any wrong standards count in 150 reports. No facility pages.
- **By 2027-03-31:** archive below 90 percent of completed audits with reports. Drop the "every report" claim.
- **Pre-emption:** DOJ, a newsroom or a university releases a structured audit dataset. Stop duplicating; offer the validation.
- **By 2027-06-30:** no published use and fewer than three professionals who used it. Freeze as a one-off release.
- **Any request from the site operator to stop, or a refusal from the export.** Comply.

## 15. Verified facts, reasonable inferences, speculation

**Verified.**
- Directory today: 4,085 results on the page; 4,051 exported rows; 3,539 completed; 167 lead-auditor names; ten names on 1,282 completed audits (36.2 percent) [S1, V-today; V-R had 3,536 and 1,281].
- 185 in-progress audits have onsite dates in January to May 2027 [S1, V-today].
- In 231 parsed reports from eight strata, 226 (97.8 percent) list zero standards not met; 44 of 232 had an interim report; all 5 with a failed standard were among those [S18, V-R].
- Interview-minimum check: 2 of 226 below the minimum once population is considered [S18, V-R].
- The resource-center agreement runs 2023-10-01 to 2027-03-31, $8,847,164 obligated, last modified 2026-07-23 [S12, V-today].
- Comment deadlines 2027-01-04 and 2027-01-08 are unchanged; no correction or extension is recorded [S8, S7, V-today, FC].
- Fact-check re-run on 2026-12-21: the eight report bundles were downloaded again (232 PDFs) and the replication scripts reproduced every value in `outputs/sample_results.json` (861 values, no differences). The directory recount matched the figures above; the one change is that 803, not 800, facility keys now have two or more completed audits [FC].

**Inferences.**
- The keyword probe understates corrective action, because 11 of 44 reports with an interim date had no hit (8 of 44 in the fact-check's independent probe).
- The every-standard-met and interim-report shares depend on the sample: 226 of 231 and 44 of 232 in the eight strata, against 151 of 163 and 81 of 166 in the second reviewer's unvalidated Oregon and California check.
- The paper-audit notice is stale, or paper audits were entered later, since volumes did not fall.
- State prison reports should stay public after March 2027 (statute); the bulk export may not.
- Reports are written by private auditors, and the site reserves rights, so publishing extracted facts with links is safer than rehosting PDFs.
- An official public structured dataset within 24 months is unlikely (second reviewer's estimate: 10 to 15 percent).

**Speculation.**
- That any named user will adopt it.
- That the one-in-five and one-in-seven results hold nationally.
- That a public comment would change the audit form.

## 16. Scores

- **Impact 3.** Context for reporters, oversight staff and researchers on a safety subject; the path to a decision is indirect.
- **Gap 4.** Four sweeps, and a fifth in the fact-check, found no public structured dataset; DOJ holds one privately and publishes two lists without findings. GAO has published one corrective-action count, for the federal system only.
- **Recognition 3.** Specialist and state press plausible; national coverage needs a newsroom partner because the main findings are known.
- **Adoption 3.** Usable without permission; nobody has asked; needs a champion.
- **Sophistication 2.** Template parsing, linkage and validation; the corrective-action field would move it towards 3.
- **Feasibility 5.** About ten weeks and under $20 a month; access re-verified today.

## 17. Most important unvalidated assumption and a 48-hour test

**Assumption.** At least one named professional will use a corpus-level audit dataset when shown one. Feasibility is shown for access and for parsing a 232-report sample; demand is inferred only from a few groups having compiled audit results themselves (how they did it is not stated in their publications).

**Test (48 hours elapsed, about 20 working hours).**

| Hours | Work | Output |
|---|---|---|
| 0-3 | Pull every state-by-type report ZIP and the 62 CSVs, five seconds apart; hash every file; stop at any refusal | Private archive and manifest |
| 3-7 | Run the replication parser on everything; fix only the largest failure classes | Parse rates by template |
| 7-12 | Read 40 seeded-random reports by eye: 15 scalar fields and 2 tables each | Error table with denominators |
| 12-15 | Hand-label 120 standard sections (60 flagged, 60 not) for corrective action | Precision and recall of the rule |
| 15-17 | Four national numbers: zero standards not met beside the interim share; all-met finals recording corrective action; tables that do not add up; zero allegations by population band | One results table |
| 17-20 | Two-page note, one state CSV with page references, three facility histories | The artifact |

**Whom the developer would approach** (after hour 20, one specific question each): the ICE-preprint corresponding author; the UCLA Behind Bars data team; policy staff at Just Detention International; the California Inspector General's public contact; one reporter each at ProPublica, The Marshall Project and The Intercept; research staff at Prison Policy Initiative.

**Pass.** Summary counts parsed in at least 95 percent of reports and tables in at least 90 percent; no wrong standards count and numeric error at or below 2 percent in the 40; at least one national number not already published that survives the size and corrective-action caveats; within 21 days at least 2 of 8 reply with a concrete question or request, one of them from a newsroom, oversight body or advocacy group.

**Fail.** Any refusal or template break leaving more than 10 percent unparsed; error above 2 percent after one fix; or one or no substantive reply. The corrective-action field is dropped, without failing the test, if precision is below 90 percent or recall below 70 percent. The archive still exists and cost one weekend.

## 18. Candidate launch headlines

| Headline | Must be true | Already verified |
|---|---|---|
| Nearly every prison-rape audit ends "fully compliant"; at least one in five got there after auditors required fixes the summary does not show | National shares on a validated classifier; wording that corrective action is the designed process | 45 of 221 in eight strata by keyword probe, 16 of 16 spot checks genuine [V-today, not reproducible]; 60 of 221 by an independent probe [FC]; 226 of 231 and 44 of 232 [V-R, FC]. GAO already reports 4 of 101 for the federal system |
| One in seven prison-rape audit reports contains an allegation table that does not add up | National share near 14 percent; definition limited to Total against its own rows | 33 of 232; 60 of 60 tables parsed correctly [V-R] |
| A quarter of the links in the government's list of state prison audit reports are dead | Full check of 1,411 links; refusals counted separately | 10 of 40 returned 404 (interval 14 to 40 percent) [V-today]; 10 of 40 again in an independent sample [FC] |
| Ten lead auditors signed more than a third of completed audits | Name strings are distinct people; lead auditor only | 1,282 of 3,539 [V-today, FC]. Weak: GAO already published that 412 of over 1,000 reviewed reports came from one contractor's auditors |
| Four years of prison-rape audit findings, available as structured data for the first time | Archive complete; error rate published; no earlier structured dataset exists (five sweeps found none, which cannot prove absence). The official directory already lets anyone search audits by facility, so "searchable for the first time" would be wrong | Access and parser [V-R, V-today, FC] |

None may say or imply that an audit was wrong.

## 19. Questions for the developer

1. Is modest engineering acceptable if the public-record value is real?
2. Will you approach reporters and advocates yourself? Without that this stops at the archive.
3. Are you comfortable with the subject, and with standards that are politically contested this month?
4. Should the lead-auditor name stay as a neutral field or be dropped?
5. Is a one-off archived release an acceptable end state if the upstream changes after 2027-03-31?
6. Would you file a FOIA request for the audit-system export and the February 2024 memo? It could replace or validate the parsing, slowly.
7. Can the first 20 hours happen before 2027-01-08, when the audit-system comment window closes?

## Source key

- S1 https://www.prearesourcecenter.org/audit/directory
- S2 https://files.gao.gov/reports/GAO-26-107343/index.html
- S3 https://www.gao.gov/products/gao-26-107343
- S4 https://bja.ojp.gov/program/prea/overview
- S5 https://bja.ojp.gov/sites/bja/files/media/document/State_PREA_Reports_20261007.xlsx
- S6 https://www.govinfo.gov/content/pkg/USCODE-2024-title34/html/USCODE-2024-title34-subtitleIII-chap303-sec30307.htm
- S7 https://www.federalregister.gov/documents/full_text/text/2026/11/09/2026-22816.txt
- S8 https://www.federalregister.gov/api/v1/documents/2026-24581.json and https://www.federalregister.gov/documents/full_text/text/2026/12/03/2026-24581.txt
- S9 https://www.oig.ca.gov/wp-content/uploads/2025/08/Special-Review-The-California-Department-of-Corrections-and-Rehabilitations-Response-to-Incarcerated-Person-on-Incarcerated-Person-Allegations-Under-the-Prison-Rape-Elimination-Act.pdf
- S10 https://www.propublica.org/article/federal-womens-prison-sexual-abuse-reform-dublin-bop
- S11 https://www.brennancenter.org/our-work/research-reports/federal-funding-cuts-target-efforts-reduce-sexual-abuse-prisons
- S12 https://api.usaspending.gov/api/v2/awards/ASST_NON_15PBJA23GK02262PREA_1550/
- S13 https://www.highergov.com/contract-opportunity/prison-rape-elimination-act-prea-audit-function-prea-services-r-cdf8e/
- S14 https://api.datacite.org/dois/10.3886/icpsr39545
- S15 https://bja.ojp.gov/doc/prea-auditor-handbook.pdf
- S16 https://bjs.ojp.gov/document/svraca2122st.pdf and https://bjs.ojp.gov/data-collection/survey-sexual-victimization-ssv
- S17 https://www.ecfr.gov/current/title-28/part-115
- S18 Replication package in this repository: `05-validation/K02-prea-audit-corpus/README.md`
- S19 https://www.prisonpolicy.org/blog/2017/11/08/transgender/
- S20 https://www.researchsquare.com/article/rs-11651196/v1 and https://api.crossref.org/works/10.21203/rs.3.rs-11651196/v1
- S21 https://theintercept.com/2026/09/29/ice-private-prison-mtc-marana-sexual-abuse-arizona/
- S22 https://github.com/kidsoverprofits/Kids-Over-Profits
- S23 https://www.abtglobal.com/projects/prea-audit-system-provides-tool-for-auditors-to-conduct-sexual-safety-audits
- S24 https://justdetention.org/wp-content/uploads/2024/08/Guide-Advocacy-and-the-PREA-Audit.pdf
- S25 https://schedules.ire.org/nicar-2027/nicar-2027-schedule.json
- S26 https://www.oversight.gov/sites/default/files/oig-reports/e151.pdf
- S27 https://www.prearesourcecenter.org/robots.txt
- S28 https://github.com/uclalawcovid19behindbars/custodial_mortality_project
- S29 https://web.archive.org/web/20250429031758/https://www.bja.ojp.gov/program/prea/overview
- S31 https://doi.org/10.1111/hojo.70048

## Fact-check log

Independent fact-check, 2026-12-21. Every source named below was opened on that date by the fact-checker with plain scripted requests, or recomputed from files downloaded that day. Classes: CONFIRMED; CORRECTED (the text above now carries the right value); NOT SUPPORTED BY SOURCE (the text was softened or relabelled); SOURCE UNREACHABLE (refusal recorded, not worked around); UNSOURCED (no source or script to check against). Totals: 78 claims checked; 59 confirmed, 6 corrected, 5 not supported, 2 unreachable, 6 unsourced. "Re-run" means the eight report bundles (232 PDFs) and the 62 directory exports were downloaded again and the scripts in `05-validation/K02-prea-audit-corpus/scripts` were executed; all 861 values in `outputs/sample_results.json` came out identical.

| # | Claim | Classification | Source used in the check |
|---|---|---|---|
| 1 | Each facility audited at least once per three-year cycle (28 CFR 115.401(a)) | CONFIRMED | eCFR versioner API, title 28 part 115, version 2026-06-01 (S17) |
| 2 | "The agency must publish the auditor's final report" (115.403(f)) | CORRECTED: published on the agency website if it has one, or otherwise made readily available | Same |
| 3 | Reports run 98 to 285 pages | CONFIRMED | Re-run (S18) |
| 4 | Directory covers audits initiated on or after 2022-06-30; export has 13 metadata columns and no findings | CONFIRMED | S1 page text; 62 CSV exports |
| 5 | California Inspector General, 2025-08-21: 74 of 288 allegations reviewed; 67 of 74 (91 percent) lacked one or more investigative procedures | CONFIRMED | S9 PDF text |
| 6 | Quotation "consistent record of full compliance in federal audits" in the department's printed reply | CONFIRMED | S9 PDF text |
| 7 | 47 of 50 California prison finals list zero standards not met; 15 of 50 followed an interim report | CONFIRMED | Re-run (S18) |
| 8 | GAO, 2026-05-05: one federal women's prison's 2022 final audit stated 100 percent compliance; ten employees later charged over 2016 to 2022 | CONFIRMED | S2 full text |
| 9 | GAO: BOP does not analyse facility-level data for trends; seven recommendations | CONFIRMED | S2 full text |
| 10 | All seven recommendations "Open" today | SOURCE UNREACHABLE for the live page (HTTP 403 to a scripted request; gao.gov robots.txt also 403). The Internet Archive copy of 2026-10-25 shows all seven "Open" | https://web.archive.org/web/20261025141833/https://www.gao.gov/products/gao-26-107343 |
| 11 | February 2024 memo: over 1,000 reports by 127 auditors, early 2022 to early 2023; one contractor's auditors three times more likely to spend inadequate days onsite | CONFIRMED; comparison group and the 412-report share added to the text | S2 full text |
| 12 | 34 U.S.C. 30307(e)(2)(F): final audit reports for state-run prisons on a website, updated yearly (2016) | CONFIRMED | S6 |
| 13 | DOJ Inspector General, October 2014: inconsistencies among auditors in early BOP audits | CONFIRMED | S26 PDF text |
| 14 | ProPublica and The Marshall Project, 2026-11-17: abuse continued while facilities passed audits | CONFIRMED | S10 page text |
| 15 | The Intercept and LOOKOUT, 2026-09-29: one audit's stated zero allegations set against other records | CONFIRMED | S21 page text |
| 16 | Prison Policy Initiative, 2017-11-08: over 500 audit results, 3 failures | CONFIRMED; the post limits this to 21 states and five years (added) | S19 page text |
| 17 | That the Prison Policy Initiative count was a "hand count" | NOT SUPPORTED BY SOURCE: the post says "reviewed" and gives no method | S19 |
| 18 | Brennan Center, 2026-01-26: funding terminated April 2025, partly reinstated for auditing only; 253 certified auditors; December 2025 memo | CONFIRMED | S11 page text |
| 19 | ICE preprint: 230 audits, 70 percent with an initially deficient standard, posted 2026-11-25, still a preprint | CONFIRMED | S20 Crossref record and preprint page |
| 20 | ICE audits "extracted by hand" | NOT SUPPORTED BY SOURCE: the methods say "digitally extracted"; five co-authors are credited with extraction; no further method | S20 preprint page |
| 21 | 1,337 initially unmet standards, 177 still unmet | CONFIRMED | S20 Crossref abstract |
| 22 | Reviews received at the journal on 2026-12-10 | CONFIRMED | S20 preprint page |
| 23 | Just Detention International guide: many audits have fallen short | CONFIRMED | S24 PDF text |
| 24 | GAO compared "four facilities" by hand | NOT SUPPORTED BY SOURCE as worded: GAO visited four BOP facilities and reviewed their audit reports among other documents | S2 full text |
| 25 | The PREA Management Office "analyses the structured data internally and publishes nothing" | NOT SUPPORTED BY SOURCE as a verified fact: GAO documents one bulk review and never names the Online Audit System; the contractor page states the system's purpose; "publishes nothing" is an inference from not finding anything | S2; S23 page text |
| 26 | 28 CFR 115.89: agencies publish aggregated data at least yearly | CONFIRMED | eCFR API (S17) |
| 27 | BJS latest adult tables cover 2021-2022, published October 2026 (revised 2026-11-19) | CONFIRMED | S16 PDF and page |
| 28 | ICPSR study 39545 omits facility names; jails are sampled | CONFIRMED | S14 DataCite record |
| 29 | Four layouts; 2.6 percent of sampled reports use the older Word form | CONFIRMED (6 of 232) | Re-run; `outputs/sample_extras.json` |
| 30 | Total row differs from its rows in 33 of 232 reports; allegations equal outcomes in 117 of 228 | CONFIRMED | Re-run (S18) |
| 31 | Keyword probe: 45 of 221; 17 of 182; up to 22 standards; 16 of 16 genuine | UNSOURCED: no script or output in the repository. An independent probe gave 60 of 221, 29 of 182, up to 19 standards, 18 of 18 genuine, so the direction holds and the exact numbers do not transfer | Fact-checker's probe on the re-downloaded reports |
| 32 | 40 sampled links in the DOJ list: 15 PDFs, 10 not found, 7 refusals, 4 timeouts, 4 other pages | CONFIRMED by an independent seeded sample (15 PDFs, 4 other pages, 10 404s, 7 403s, 4 no response) | S5; 40 scripted requests |
| 33 | Unfiltered export returns HTTP 500 | CONFIRMED | S1 export URL |
| 34 | Directory: 4,085 on the page; 4,051 exported rows; 3,539 completed, 438 in progress, 63 cancelled, 11 completed without report; latest completed onsite end 2026-11-20; all 62 exports HTTP 200 | CONFIRMED | S1 page; 62 CSV exports |
| 35 | Footer says "All rights reserved"; robots.txt does not disallow /audit/ | CONFIRMED | S1; S27 |
| 36 | About 0.68 MB a report; 95.1 percent of sampled completed rows had a report | CONFIRMED (232 PDFs for 244 completed rows; 147 MB zipped) | Re-run |
| 37 | "One small ZIP (8 PDFs, 4.8 MB, 3 seconds)" pulled today | UNSOURCED: the bundle is not identified | None |
| 38 | DOJ spreadsheet: 1,835 rows, 51 jurisdictions, 104 agencies, 1,480 facility names, August 2020 to August 2024, 1,411 distinct links | CONFIRMED | S5 parsed |
| 39 | 503 completed jail audits | CONFIRMED | 62 CSV exports |
| 40 | Paperwork notice assumes 13,000 respondents every three years | CONFIRMED (one PREA coordinator per facility, 8 hours each) | S7 full text |
| 41 | 2,736 facility keys with a completed audit | CONFIRMED | 62 CSV exports |
| 42 | BJA page tells auditors to run paper audits "until further notice", since late April 2025 | CONFIRMED (absent from the capture of 2025-04-25, present on 2025-04-29 and today) | S4; S29; Internet Archive CDX |
| 43 | Completed audits 106, 108, 103 in April to June 2025 against 96, 99, 98 a year earlier | CONFIRMED (by onsite end date) | 62 CSV exports |
| 44 | 800 facility keys with two or more completed audits (given as today's figure) | CORRECTED: 803 today; 800 was the 2026-12-18 figure | 62 CSV exports |
| 45 | Handbook prescribes no minimum time onsite | CONFIRMED | S15 PDF text |
| 46 | Sources-sought notice: contractor would "collect and analyze audit data"; posted 2026-05-20, archived 2026-06-25, no award shown | CONFIRMED on the aggregator page only | S13 |
| 47 | Paperwork notice: "audit system continues"; comments to 2027-01-08 | CORRECTED: the notice seeks reinstatement of a previously approved collection; the date is right | S7 full text and API record |
| 48 | Proposed rule of 2026-12-03 amends definitions, searches, training, screening, incident review; comments to 2027-01-04; 1,457 comments; audit sections untouched | CONFIRMED (the comment count is the Federal Register API's regulations.gov field; its sync time is not shown) | S8 |
| 49 | Kids Over Profits repository parses three summary counts from one state's reports; pushed today | CONFIRMED (pushed 2026-12-21; code search finds the count strings only in its Florida files and one shared library) | S22; GitHub API |
| 50 | No structured dataset of audit findings on GitHub, Zenodo, Dataverse, Hugging Face or Hacker News | CONFIRMED in the sense that fresh searches found none (9 GitHub searches, 2 Zenodo, 1 Dataverse, 2 Hugging Face, 3 Hacker News, 3 OpenAlex, 2 DataCite) | Public search APIs |
| 51 | "A 2019 student paper on nine audits" labelled V-1 | UNSOURCED at that strength: the first analyst recorded it as a search result whose PDF did not load; label weakened | 03-kill-screen note; one web search summary |
| 52 | Urban Institute award ends this month | CONFIRMED (2025-01-01 to 2026-12-31, $395,656) | USAspending API |
| 53 | NICAR 2027 runs 2027-03-11 to 14; no custody-data session in the partial schedule | CONFIRMED (135 sessions listed) | S25 |
| 54 | Academic analysis of HM Inspectorate of Prisons surveys exists | CONFIRMED (title, journal and date only) | Crossref record for S31 |
| 55 | "No published share of audits needing corrective action" and "no source found reports it for DOJ-regime audits" | CORRECTED: GAO footnote 41 reports, from BOP officials, 4 of 101 BOP audits compliant after a corrective action period, one more in such a period in August 2025. Nothing found for state or local audits | S2 full text; 3 web searches; 1 Firecrawl search; OpenAlex |
| 56 | The directory dates from late 2022 | CONFIRMED (first Internet Archive capture 2022-10-25) | Internet Archive CDX |
| 57 | "About 250 state-by-type ZIPs" | CORRECTED: 204 state-by-type combinations have a completed audit today (310 are possible) | 62 CSV exports |
| 58 | Parser baseline: 144 of 150 scalar fields confirmed, none wrong; 60 of 60 tables | CONFIRMED against the package file (the reading by eye cannot be re-run); 2 not extracted and 4 not checked added to the text | `outputs/manual_check.json` |
| 59 | 167 lead-auditor names; ten names on 1,282 of 3,539 completed audits (36.2 percent) | CONFIRMED | 62 CSV exports |
| 60 | 185 in-progress audits have onsite dates in January to May 2027 | CONFIRMED (by onsite start date) | 62 CSV exports |
| 61 | 226 of 231 list zero standards not met; 44 of 232 had an interim report; all 5 with a failed standard among those | CONFIRMED | Re-run (S18) |
| 62 | Interview-minimum check: 2 of 226 below the minimum once population is considered | CONFIRMED | Re-run (S18) |
| 63 | Resource-center agreement: 2023-10-01 to 2027-03-31; $8,847,164 obligated; last modified 2026-07-23 | CONFIRMED | S12 |
| 64 | No correction or extension recorded for either Federal Register document | CONFIRMED (corrections list empty; closing dates unchanged) | Federal Register API records for 2026-22816 and 2026-24581 |
| 65 | Zero abuse allegations stated by 62 percent of facilities holding 1 to 50 people and 1.3 percent of those above 1,000 | CONFIRMED (23 of 37; 1 of 75) | Re-run (S18) |
| 66 | 28 CFR 115.404: failure triggers a 180-day corrective action period | CONFIRMED | eCFR API (S17) |
| 67 | 123 completed Federal Bureau of Prisons audits in the directory | CONFIRMED | 62 CSV exports |
| 68 | UCLA custodial-mortality repository last pushed 2026-01-05 | CONFIRMED | S28; GitHub API |
| 69 | One of eight reports read carries surnames in its narrative | UNSOURCED: no record of which reports were read | None |
| 70 | "GAO already published contractor concentration" | CONFIRMED in substance (412 of over 1,000 reviewed reports by one contractor's auditors); wording tightened | S2 full text |
| 71 | Headline "searchable for the first time" | NOT SUPPORTED BY SOURCE: the official directory already offers search by facility, auditor, location and type; headline reworded | S1 page text |
| 72 | "One in seven allegation tables does not add up" (section 12) | CORRECTED: one in seven sampled reports (33 of 232) has at least one such table | Re-run (S18) |
| 73 | No professional has asked for such a dataset; no records request for the audit-system data | No counterexample found in 3 web searches, 1 Firecrawl search and the API searches above. SOURCE UNREACHABLE for MuckRock and DocumentCloud (public APIs returned 403), so request logs remain unchecked | Searches listed |
| 74 | "11 of 44 reports with an interim date had no hit" | UNSOURCED (derived from the unscripted probe); 8 of 44 in the independent probe | Fact-checker's probe |
| 75 | Monthly cost figures | UNSOURCED (the text already says list prices were not checked) | None |
| 76 | Second reviewer's estimate of an official dataset within 24 months: 10 to 15 percent | CONFIRMED as that reviewer's stated estimate, which is a judgement, not a measurement | 03-kill-screen second opinion |
| 77 | Roughly 3,400 reports and about 2.3 GB | CONFIRMED as arithmetic on verified inputs (3,539 x 95.1 percent; 0.68 MB each) | Re-run; 62 CSV exports |
| 78 | About 150,000 standard sections | CONFIRMED as arithmetic (about 3,400 reports x a median of 41 to 45 sections) | Re-run |

Searches for counterexamples to the "nobody does this" claims (all 2026-12-21):

- **No public structured dataset of audit findings.** GitHub repository searches for "PREA audit", "prison rape elimination act", "PREA audit reports dataset", "prearesourcecenter" and a scraper/parser/dataset query; GitHub code searches for "Auditor Overall Determination", "prea-audits.csv", "prearesourcecenter.org/audit" and "Number of standards exceeded" PREA. Only the advocacy repository already cited turned up. Zenodo, Harvard Dataverse, Hugging Face, Hacker News, OpenAlex and DataCite returned nothing relevant. One web search for newsroom bulk analyses returned the GAO report, the official directory and the 2019 student paper.
- **No published share of audits needing corrective action.** One web search and one Firecrawl search returned individual audit reports, the ICE preprint and GAO. Reading GAO's full text turned up footnote 41 (4 of 101 BOP audits), which is a counterexample for the federal system. An OpenAlex search also surfaced a 2025 undergraduate thesis on PREA audit evaluations in private and federal prisons (abstract only read).
- **No records request for the audit-system data, and nobody asking for a dataset.** One web search found none. The MuckRock and DocumentCloud APIs refused the request (403), so this is the weakest of the three absence claims.

Residual concerns:

1. The "at least one in five" finding rests on two unvalidated keyword probes that disagree on the count (45 and 60 of 221). Precision was spot-checked on 16 and 18 passages; recall is unknown. Some hits describe fixes made informally before any interim report, which is not the same thing as a formal corrective-action period.
2. All report-level shares come from eight chosen strata. The second reviewer's rough check on two other state samples gave visibly different levels (12 of 163 with a standard not met; 81 of 166 with an interim date). No national figure exists yet.
3. GAO's 4 of 101 for the federal system came from BOP officials, not from GAO's own count, and covers a different population from the eight strata; the two should not be compared directly.
4. The absence claims cannot be proven. DocumentCloud, MuckRock, The Marshall Project archive, ICPSR pages, SAM.gov attachments and agency records-request logs were not searched because access was refused or no public index exists.
5. The status of GAO's recommendations could be confirmed only as of 2026-10-25.
6. The link check counts a 404 returned to a script. The 7 refusals and 4 non-responses are unresolved, both samples are small (10 of 40; interval roughly 14 to 40 percent), and some agencies may have moved reports without removing them.
7. The paperwork notice describes a "reinstatement", and the BJA page still tells auditors to work outside the Online Audit System. What that means for the completeness and format of 2025 and 2026 reports in the directory is not established; steady monthly counts do not settle it.
8. Facility keys (2,736; 803 with two or more audits) are name-city-state strings, not validated identities.
9. Demand remains unevidenced. The correction to the ICE preprint ("digitally extracted", method unstated) removes one of the three examples of people doing this work by hand.
10. Two analyst observations dated today (the 8-PDF bundle and the surnames in one of eight reports) and the cost figures have no record that would let anyone re-check them.
