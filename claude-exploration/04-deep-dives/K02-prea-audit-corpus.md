# K02 deep dive: open structured dataset of prison-rape (PREA) audit reports

Date: 2026-12-18. Labels: **[V-me]** opened or computed by this analyst today; **[V-1]**, **[V-2]**, **[V-R]** opened or computed today by the first analyst, the second reviewer or the replication analyst; **[INF]** inference; **[SPEC]** speculation; **[SRO]** search result only, not opened. "Summary" after V-me means the page was read through a summarising fetch tool, so wording and figures are less certain. S-numbers resolve to URLs in the source key at the end. Nothing here says that any audit, auditor, agency or facility did anything wrong: the numbers describe what public documents state.

> **Summary**
>
> **What it is.** An open, versioned dataset built from the roughly 3,400 final PREA audit reports that a DOJ-funded directory lets anyone download, with a private archive and file hashes, a facility lookup and a method note. It records what each report states: standards exceeded, met and not met, whether a corrective-action period came first, population, interview counts, and the 12-month allegation tables with data-quality flags. It ranks nobody.
>
> **Verdict.** Worth a 48-hour test first, not a six-month commitment: the data and parser are proven, but the main findings are already public, the engineering is modest, and three sweeps found no professional asking for it.
>
> **Scores.** Impact 3, gap 4, recognition 3, adoption 3, sophistication 2, feasibility 5 (weighted 3.25 on the mission weights).
>
> **New today.** (1) DOJ already publishes a statutory list of 1,835 state audit reports with links, and 3 of 14 sampled links are dead. (2) A DOJ page still tells auditors to run paper audits outside the online system "until further notice". (3) The directory's footer reserves all rights. (4) The public BJS file removes facility names. (5) A 2025 California oversight dispute shows the audit record being cited as evidence.

## 1. The problem

Every confinement facility covered by the PREA standards must be audited at least once every three years by a DOJ-certified auditor, and the final report must be made public (28 CFR 115.401, 115.403) [S17, V-R]. Each report is a PDF of 138 to 190 pages [S1, V-1] that states how many standards the facility exceeded, met or failed and gives a 12-month table of sexual abuse allegations and investigation outcomes [S18, V-R]. The reports are published one at a time. Nobody outside DOJ can see the record as a whole, so claims about that record cannot be checked.

**Example.** On 21 August 2025 the California Office of the Inspector General reported on 74 of 288 PREA allegations between incarcerated people that were closed from March to August 2024. It found that investigators skipped one or more investigative steps in 67 of the 74 (91 percent). The corrections department's printed reply set its record of full compliance in federal PREA audits against those findings [S9, V-me]. Checking that record means opening each PDF. In the replication sample, 47 of 50 California prison final reports from 2022 to 2026 list zero standards not met, and 15 of the 50 were issued after an interim report and a corrective-action period [S18, V-R]. That context is two numbers, and today it takes a parser to get them.

GAO made the national version of the point in May 2026: the 2022 final audit of FCI Dublin stated 100 percent compliance, and ten employees were later charged with abuse alleged between 2016 and 2022 [S2, V-me].

## 2. Evidence

| Who | What they acknowledged | Date | Source, label |
|---|---|---|---|
| GAO | Audits test compliance and are not designed to detect ongoing abuse; BOP's audit contract conflicts with the Auditor Handbook on time; BOP should routinely analyse and publish facility-level data. Seven recommendations, all "Open" today | 2026-05-05 | S2 V-me; S3 V-me (summary) |
| DOJ Bureau of Justice Assistance | February 2024 memo: an internal review of over 1,000 audit reports by 127 auditors found one contractor's auditors three times more likely to spend an inadequate number of days onsite | 2024-02, published 2026-05 | S2 V-me |
| Congress | 34 U.S.C. 30307(e)(2)(F) orders the Attorney General to put all final audit reports for state-run prisons on a website and update it yearly | 2016 | S6 V-me |
| California Inspector General | 91 percent of sampled PREA investigations lacked a required step; the department cited its audit record in reply | 2025-08-21 | S9 V-me |
| DOJ Inspector General | Early BOP audits showed inconsistencies between auditors | 2014-10 | S30 V-1 |
| ProPublica and The Marshall Project | Abuse continued while federal women's prisons kept passing audits; an auditor is quoted saying a facility can have widespread abuse and still be compliant. The reporters compiled 172 cases by hand; no bulk audit analysis | 2026-11-17 | S10 V-me (summary) |
| The Intercept and LOOKOUT | One audit's stated zero allegations compared with records obtained separately | 2026-09-29 | S21 V-1 |
| Prison Policy Initiative | Hand count: over 500 audits, three failures | 2017-11-08 | S19 V-1, V-2 |
| Brennan Center | Resource-center funding terminated in April 2025, partly reinstated for auditing only; 253 certified auditors; a December 2025 DOJ memo told auditors to stop applying some standards | 2026-01-26 | S11 V-me (summary) |
| Researchers | 230 ICE audits extracted by hand; deficiencies associated with allegation rates | 2026-11-25 | S20 V-2 |
| Just Detention International | Advocates' guide says many audits have fallen short | 2024 | S24 V-2 |

## 3. Existing workflow

1. A reporter, advocate or oversight analyst picks one facility and finds its audit in the directory (audits initiated since 2022-06-30) or on the agency's website (older audits) [S1, V-me].
2. They download the PDF and read it for the summary counts and the allegation table.
3. To compare facilities they repeat step 2 by hand. Prison Policy Initiative did this for 500 audits in 2017 [S19]; the ICE preprint team did it for 230 with several extractors [S20, V-2]; GAO did it for four facilities [S2, V-me].
4. DOJ's PREA Management Office analyses the structured data internally and does not publish it [S2, V-me; S23, V-2].
5. Each agency publishes its own yearly aggregate data under 28 CFR 115.89, in its own format on its own site [S17, V-R].
6. BJS publishes national and system-level tables, latest 2021-2022 [S16, V-R]. Its public data file drops the names of individual facilities [S14, V-me].

## 4. The bottleneck

The slow step is turning PDFs into comparable numbers. Reasons, all observed:

- The directory exports metadata (auditor, dates, status, contractor) but no findings [S1, V-me].
- Four report layouts exist; question numbers changed twice; 2.6 percent of sampled reports use an older Word form; selected radio buttons are drawings, not text [S18, V-R].
- The allegation tables are typed by hand: in 33 of 232 reports (14.2 percent) the Total row is not the sum of its rows, and allegations equal stated outcomes in only 117 of 228 [S18, V-R].
- The official list of state reports points to agency websites. In a random sample of 14 links, 5 returned a PDF, 5 an HTML page, 3 a 404 and 1 a refusal [S5, V-me; small sample].
- The unfiltered export returns HTTP 500, and the Wayback Machine holds no capture of the report ZIP export [S18, V-R; S26, V-me].

## 5. Proposed product

**First public version (about week 10).**
- A visitor types a facility name and sees each audit: dates, template version, standards exceeded, met and not met, whether an interim report came first, day-one population, interview counts, and the allegation tables exactly as typed, with flags where a total does not add up. Every value links to the official audit page and gives a page number.
- State and facility-type summaries with numerators, denominators and the count of reports that could not be parsed.
- Downloads: CSV and Parquet, a codebook, a validation report with per-field error rates, a manifest of file hashes, and a corrections log.
- A method note that leads with what the data cannot show.

**Fields.** Audit number, facility key, agency, state, type, onsite dates, final and interim report dates, template version, the three standards counts per findings block, population, random and targeted interview counts, the auditor's own yes/no answers on interview minimums, abuse and harassment allegation totals and outcome cells as typed, flags (total differs from row sum, non-numeric cell, allegations differ from outcomes), payer category (experimental), lead-auditor name string as in the directory.

**After six months.** Quarterly refresh; a comparison of first and second audits for the 797 facilities that already have two completed audits in the directory [S1, V-me computation]; pre-2022 state reports reached through the BJA list for three states; a pilot that sets audit-stated counts beside three agencies' own annual reports, with periods labelled.

**Cadence.** Quarterly, each release versioned with a DOI.

**It does not** rank auditors, contractors or facilities; score onsite days (the Handbook sets no minimum [S15, V-R]); compute abuse rates; rehost the PDFs; publish narrative text about incidents or anyone's e-mail address; or say that any audit was wrong.

## 6. Target users

| User | What they would do |
|---|---|
| Investigative reporters on the corrections beat (ProPublica, The Marshall Project, The Intercept, state outlets) | Pull every audit of one facility or one operator in seconds; see how unusual a report is; then verify against the PDF |
| State oversight bodies (California Office of the Inspector General; corrections ombuds offices, not checked today) | Answer "full compliance" claims with the share of reports that followed corrective action |
| Advocates (Just Detention International policy staff) | State summaries for comment letters and training |
| Researchers (the ICE-audit preprint authors; UCLA Law Behind Bars Data Project, whose custodial-mortality repository was updated 2026-01-05 [S27, V-me]; University of Washington Center for Human Rights [S28, SRO]) | Analysis-ready file with codebook and DOI |
| GAO justice team, Senate Judiciary staff, DOJ PREA Management Office | Outside replication of an internal review [SPEC] |

## 7. Available data

| Dataset | Size, format, freshness | Terms and limits | Verified |
|---|---|---|---|
| Directory of PREA Audits [S1] | Page shows 4,085 audits; 62 state CSV exports give 4,051 rows (892 to 948 KB): 3,536 completed, 441 in progress, 63 cancelled, 11 completed without report; latest completed onsite end 2026-11-20 | No licence; footer says all rights reserved; robots.txt does not disallow /audit/ [S31]; the page itself offers "Download Results" and "Download Final Audit Reports"; unfiltered export fails | V-me: all 62 exports pulled today, counts recomputed. All exported rows are facility audits, so the 34 missing rows are probably agency audits [INF] |
| Final report ZIP export [S1] | About 0.68 MB a report; about 2.3 GB for about 3,400 reports [INF]; 95.1 percent of completed rows had a report | Filter by state and type; per-report links sit on a host that disallows crawlers and were not used | V-R: 13 ZIPs, 316 PDFs. V-2: California, 129 PDFs in 29 seconds |
| BJA State PREA Submissions [S5] | XLSX dated 2026-10-07; 1,835 rows, 51 jurisdictions, 104 agencies, 1,480 facility names, audit years August 2020 to August 2024, one report link per row (1,411 distinct) | Federal file; links go to agency sites and decay | V-me: downloaded and parsed |
| Auditor Handbook v2.1 [S15] | PDF, November 2022 | Federal document | V-R |
| BJS adult tables 2021-2022 [S16]; ICPSR study 39545 [S14] | System-level counts; sample of jails | Facility names removed from the public file; download terms not checked (ICPSR refused automated requests [V-R]) | V-R tables; V-me metadata |
| Agency annual reports under 115.89 | Scattered PDFs | Varies | Not collected |
| 28 CFR part 115 [S17]; 34 U.S.C. 30307 [S6] | Text | Public law | V-R; V-me |

Coverage caveats. The corpus holds audits that happened, not all facilities: 502 completed jail audits in four years [S18, V-R]. DOJ's own paperwork estimate assumes 13,000 facility respondents on a three-year cycle [S7, V-me], while the directory shows 2,736 distinct facility keys with a completed audit [V-me computation]. The difference is unexplained [INF]. The December 2025 memo may break comparability of some per-standard fields [S11].

## 8. Competitive analysis

| Actor | Covers | Leaves open |
|---|---|---|
| **Government.** PRC directory [S1] | Search, metadata export, report ZIPs | No findings, no analysis |
| BJA State PREA Submissions [S5, V-me] | Statutory list of state reports back to 2020, with links | No findings; state-run facilities only; ends August 2024; dead links |
| DOJ PREA Management Office and the Online Audit System built by a contractor [S2; S23, V-2] | Holds the structured answers and auditor indicators; ran the 1,000-report review | Nothing published |
| DOJ sources-sought notice "PREA Audit Function", posted 2026-05-20, responses due 2026-06-10 [S13, V-me summary of an aggregator page] | A future contractor would collect and analyse audit data | No sign of public release; no award or solicitation found in one search today [V-me] |
| OMB 1105-0095 reinstatement notice [S7, V-me] | Audit system continues; comments to 2027-01-08 | No data release |
| BOP Program Statement 1212.01, 2026-06-22 [S25, V-me] | Adds a PREA audit section and an internal practice audit before each real audit | Nothing on data analysis or publication |
| BJS Survey of Sexual Victimization [S16; S14] | National and system counts | No named facilities; stops at 2022 |
| GAO [S2]; California Inspector General [S9] | Diagnosis; case-file review | No corpus |
| **Commercial.** Audit contractors and policy-management vendors | Sell audits and compliance | No public analytics found [V-1, V-2; thin] |
| **Open source.** Kids Over Profits repository [S22, V-me] | Parses the three summary counts from Florida youth-facility PREA reports inside a wider inspection record; created 2026-10, last push 2026-12-10 | One state, youth facilities, three fields |
| Other GitHub, Zenodo, Dataverse, Hugging Face | Nothing in 9 further searches today, after 24 by earlier analysts [V-me, V-1, V-2] | |
| **Academic.** ICE-audit preprint [S20]; 2019 student paper on nine audits; an Urban Institute survey-based award ending this month [V-1] | Method; separate DHS regime | DOJ-regime corpus untouched; no dataset released |
| **Nonprofits and newsrooms.** Prison Policy Initiative 2017 [S19]; ProPublica and The Marshall Project [S10]; The Intercept [S21]; UCLA Behind Bars (deaths in custody) [S27] | One-off counts; case work; adjacent field | No audit dataset |
| **Non-U.S.** HM Inspectorate of Prisons survey analysis [S34, V-2 title only] | Academics analysing an inspectorate's own data | Not U.S.; no outsider-built corpus found in French, German or Spanish searches [V-1, V-2] |

Not checked because access was refused: DocumentCloud (403 today), The Marshall Project archive, MuckRock, GovInfo and Regulations.gov APIs (rate limits today), OpenAlex (daily budget).

## 9. Differentiation

- **Different in kind from the directory:** findings and tables as data, with provenance per value and a published error rate.
- **Different from DOJ's internal analytics:** open, reproducible, and covering 2022 to 2026 where the one published internal result covers one year.
- **Why others have not done it.** The directory became central only in late 2022 [V-1]; the pass/fail result looks uninformative, so people stop there; DOJ has no duty to publish analysis; the users are lawyers and reporters [INF].
- **What would stop them next month.** Nothing. A funded newsroom could build this in weeks, and DOJ could publish its export at any time. The durable assets are the archive, the validation and being careful first. That is a thin moat.

## 10. Technical feasibility

**Architecture.** Fetch (state CSVs and state-by-type ZIPs, a few hundred polite requests) → private object store with SHA-256 manifest → `pdftotext -layout` and `pdftohtml -xml` → wording-anchored parser → JSON lines with page and anchor per value → validation tables → SQLite and Parquet → static site built from the data. No server and no model calls. Compute is a laptop: 0.2 seconds a report [S18, V-R].

**Hard parts.**
1. *Template drift.* Three numbering versions, a Word form, a second agency block in some reports, and a paper process announced in April 2025 that is still posted [S4, V-me]. Anchor on question wording, keep fixtures per version, and return "not extracted" rather than guess.
2. *Choice fields drawn as graphics.* Use text coordinates. The payer heuristic agreed with 3 of 3 rendered pages [V-R]; it needs at least 100 before release.
3. *Hand-typed tables.* Store cells as typed, add flags, never repair.
4. *Facility identity.* 2,736 name-city-state keys, complexes audited as one, names that drift, and a join to the BJA list. Conservative matching with a manual review queue.
5. *Privacy.* Strip e-mail addresses and phone numbers; no narrative text.

**Validation.** A stratified random sample of 150 reports (template by facility type), every scalar field and every table cell read by eye; per-field error rates with intervals published; regression tests on fixtures; a public corrections log. Starting point: 144 of 150 scalar fields confirmed, none wrong, 60 of 60 tables correct in ten reports [S18, V-R].

**Timeline at 10 to 15 hours a week.**

| Weeks | Milestone |
|---|---|
| 1-2 | Full archive, manifest, BJA list snapshot |
| 3-4 | Parser hardened on all layouts; choice fields |
| 5-6 | 150-report validation; error rates written up |
| 7-8 | Facility keys, cycle links, codebook |
| 9-10 | Static site, method note, release 0.1 with DOI |
| 11-12 | Buffer and corrections |
| Months 4-6 | Refresh, two-cycle comparison, pre-2022 pilot, agency-report pilot |

**Monthly cost** [INF, typical list prices not checked today]: domain about $1.50; static hosting $0; 5 GB object storage under $1; DOI deposit $0; CI $0. Budget $10, ceiling $20.

**Sophistication, honestly:** careful template parsing, record linkage and a validation protocol. Solid, not hard.

## 11. Adoption strategy

Plan only; nobody has been contacted.

1. **Method check first: researchers.** The ICE-audit preprint authors and the UCLA Behind Bars team. Why this year: both work on custody data now. Artifact: codebook, validation report, one state file.
2. **Harm review: Just Detention International policy staff.** Why: the proposed rule (964 comments so far, closing 2027-01-04 [S8, V-me]) and the audit-system notice (closing 2027-01-08 [S7]). Artifact: two-page note in neutral wording and a state summary.
3. **Oversight: California Office of the Inspector General**, the unit behind the August 2025 review. Why: the audit record was cited against its findings. Artifact: the California slice with the interim-report share.
4. **Reporters: ProPublica and The Marshall Project, then The Intercept.** Why: active series. Artifact: audit histories for the federal facilities (123 completed BOP audits in the directory [V-me computation]) with page links. Time it to NICAR, 11 to 14 March 2027 [S29, V-2].
5. **Trade press and state outlets** after one of the above has used it.

A separate, cheap route to impact that needs nobody's permission: a public comment on the audit-system notice, with evidence on table arithmetic and the missing interim-stage field.

## 12. Public demonstration

**Lookup.** One box: facility name → every audit, what it stated, and the page.

**Launch finding, if it holds nationally.** About one in seven audit reports has an allegation table whose total does not match its own rows, and nearly all final reports list every standard met while about one in five reached that after corrective action.

**Visual.** Share of reports stating zero abuse allegations, by population band: 62 percent of facilities holding 1 to 50 people, 1.3 percent of those above 1,000 [S18, V-R].

**Caveats that must sit beside it.** Compliance is not safety. Allegation counts are reports, not incidents or rates. Zero mostly reflects size. A final report describes the position after up to 180 days of corrective action. Lead-auditor counts say nothing about quality. The sample behind today's numbers is eight chosen strata, not a random national sample.

## 13. Impact measurement

| When | Leading | Lagging |
|---|---|---|
| 3 months | Archive holds at least 95 percent of available reports; validation error at or below 2 percent; at least 2 of 8 approached professionals ask a specific question | One public comment filed with evidence |
| 6 months | At least 3 professionals have requested or reused data; corrections log in use; two refreshes | At least 1 published use (article, oversight report, comment letter or paper) |
| 12 months | At least 1 newsroom or oversight body uses it without prompting | At least 3 published uses, 1 academic reuse by DOI; any official response such as a form change or a DOJ data release |

Page views and stars are not counted.

## 14. Failure conditions

- **By 2027-01-10:** the 48-hour test misses a technical threshold in section 17. Stop.
- **21 days after the sample is sent:** one or no substantive reply from eight contacts. Stop; keep the private archive.
- **Validation:** numeric-field error above 2 percent after two rounds of fixes, or any wrong standards count in the 150-report sample. No facility pages.
- **By 2027-03-31:** archive below 90 percent of completed audits with reports. Drop the "every report" claim.
- **Pre-emption:** DOJ, a newsroom or a university releases a structured audit dataset. Stop duplicating; offer the validation.
- **By 2027-06-30:** no published use and fewer than three professionals who used it. Freeze as a one-off release.
- **Any credible objection to hosting.** Comply; keep to facts and links.

## 15. Verified facts, reasonable inferences, speculation

**Verified.**
- Directory live today with 4,085 results; 4,051 exported rows; 3,536 completed; 167 lead-auditor names; ten names on 1,281 completed audits (36.2 percent) [S1, V-me and V-R].
- Completed audits by month show no dip after April 2025: 106, 108 and 103 in April to June 2025 against 96, 99 and 98 a year earlier; 185 in-progress audits have onsite dates in January to May 2027 [S1, V-me].
- In 231 parsed reports from eight strata, 226 (97.8 percent) list zero standards not met; 44 of 232 had an interim report; all 5 with a failed standard were among those [S18, V-R].
- Interview-minimum check nearly empty: 2 of 226 below the minimum once population is considered. The Handbook does not prescribe onsite time [S15, S18, V-R].
- The BJA page's paper-audit notice first appeared between 25 and 29 April 2025 and is on the live page today [S4, S26, V-me].
- The resource-center agreement runs 2023-10-01 to 2027-03-31, $8.85 million obligated, last modified 2026-07-23 [S12, V-me].
- All seven GAO recommendations show "Open" [S3, V-me summary].

**Inferences.**
- The paper-audit notice is stale or paper audits were entered later, since volumes did not fall.
- Publication of state prison reports is statutory, so reports should stay public after March 2027; the exports are a convenience that can vanish.
- Reports are authored by auditors, not the federal government, so rehosting PDFs is riskier than publishing extracted facts.
- An official public structured dataset within 24 months is unlikely (second reviewer: 10 to 15 percent).

**Speculation.**
- That any of the named users will adopt it.
- That the one-in-seven table result holds nationally.
- That a public comment would change the audit form.

## 16. Scores

- **Impact 3.** Context for reporters, oversight staff and researchers on a life-and-safety subject; the path to a decision is indirect.
- **Gap 4.** Three sweeps found no public structured dataset; DOJ holds one privately and publishes two lists without findings.
- **Recognition 3.** Specialist and local press plausible; national coverage needs a newsroom partner because the main findings are known.
- **Adoption 3.** Usable without permission; nobody has asked; needs a champion.
- **Sophistication 2.** Template parsing, linkage and validation.
- **Feasibility 5.** About ten weeks and under $20 a month.

## 17. Most important unvalidated assumption and a 48-hour test

**Assumption.** At least one named professional will use a corpus-level audit dataset when shown one. Feasibility is proven and sample findings exist; demand is inferred only from people doing the work by hand.

**Test (48 hours elapsed, about 20 working hours).**

| Hours | Work | Output |
|---|---|---|
| 0-3 | Pull every state-by-type report ZIP and the 62 CSVs, five seconds apart; hash every file. Stop if any request is refused | Private archive and manifest |
| 3-8 | Run the replication parser on everything; fix only the largest failure classes | Parse rates by template |
| 8-13 | Read 40 seeded-random reports by eye: 15 scalar fields and 2 tables each | Error table with denominators |
| 13-16 | Compute four national numbers: zero standards not met beside the interim share; tables that do not add up; zero allegations by population band; share of outcomes marked ongoing | One results table |
| 16-20 | Write a two-page note, one state CSV with page references, three facility histories | The artifact |

**Whom the developer would approach** (after hour 20, by e-mail, one specific question each): the ICE-preprint corresponding author; the UCLA Behind Bars data lead; Just Detention International's policy director; the California Inspector General's public contact; one reporter each at ProPublica, The Marshall Project and The Intercept; Prison Policy Initiative's research director.

**Pass.** Summary counts parsed in at least 95 percent of reports and tables in at least 90 percent; no wrong standards count and numeric error at or below 2 percent in the 40; at least one national number that is not already published and survives the size and corrective-action caveats; within 21 days at least 2 of 8 reply with a concrete question or request, one of them from a newsroom, oversight body or advocacy group.

**Fail.** Any refusal or template break leaving more than 10 percent unparsed; error above 2 percent after one fix; or one or no substantive reply. On failure the archive still exists and cost one weekend.

## 18. Candidate launch headlines

| Headline | Must be true | Already verified |
|---|---|---|
| One in seven prison-rape audit reports contains an allegation table that does not add up | National share near 14 percent on a validated parse; definition limited to Total against its own rows | 33 of 232 in eight strata; 60 of 60 tables parsed correctly in the manual check [V-R] |
| Nearly every final PREA audit lists every standard met; one in five got there after corrective action | National shares; interim-report date read correctly | 226 of 231 and 44 of 232 [V-R]. Near-universal passing is already public [S19, S2] |
| Ten lead auditors signed more than a third of 3,536 completed audits | Name strings are distinct people; lead auditor only | 1,281 of 3,536 [V-me, V-R]. GAO already published contractor concentration |
| The government's own list of state prison audit reports is full of dead links | A full check of 1,411 links | 3 of 14 sampled returned 404 [V-me] |
| Four years of prison-rape audits, searchable for the first time | Archive complete; error rate published | Access and parser [V-R] |

None of these may say or imply that an audit was wrong.

## 19. Questions for the developer

1. Is modest engineering acceptable if the public-record value is real? If technical credibility matters most, choose another candidate.
2. Will you approach reporters and advocates yourself? Without a champion this stops at the 48-hour test.
3. Are you comfortable working on sexual abuse in custody and on standards that are politically contested this month?
4. Should the lead-auditor name stay as a neutral field or be dropped from the public file?
5. Facts and links only, or rehosted PDFs? The first is the cautious reading of the site's footer.
6. Would you file a FOIA request for the Online Audit System export and the February 2024 memo? It could replace or validate the parsing, slowly.
7. Is a one-off archived release an acceptable end state if the upstream changes after 2027-03-31?
8. Can the first 20 hours happen before 2027-01-08, when the comment window on the audit system closes?

## Source key

- S1 Directory of PREA Audits: https://www.prearesourcecenter.org/audit/directory
- S2 GAO-26-107343 full text: https://files.gao.gov/reports/GAO-26-107343/index.html
- S3 GAO product page with recommendation status: https://www.gao.gov/products/gao-26-107343
- S4 BJA PREA overview page: https://bja.ojp.gov/program/prea/overview
- S5 BJA State PREA Submissions file: https://bja.ojp.gov/sites/bja/files/media/document/State_PREA_Reports_20261007.xlsx
- S6 34 U.S.C. 30307: https://www.govinfo.gov/content/pkg/USCODE-2024-title34/html/USCODE-2024-title34-subtitleIII-chap303-sec30307.htm
- S7 Federal Register 2026-22816: https://www.federalregister.gov/documents/full_text/text/2026/11/09/2026-22816.txt
- S8 Federal Register 2026-24581 (API record with comment count): https://www.federalregister.gov/api/v1/documents/2026-24581.json
- S9 California Inspector General special review: https://www.oig.ca.gov/wp-content/uploads/2025/08/Special-Review-The-California-Department-of-Corrections-and-Rehabilitations-Response-to-Incarcerated-Person-on-Incarcerated-Person-Allegations-Under-the-Prison-Rape-Elimination-Act.pdf
- S10 ProPublica and The Marshall Project: https://www.propublica.org/article/federal-womens-prison-sexual-abuse-reform-dublin-bop
- S11 Brennan Center: https://www.brennancenter.org/our-work/research-reports/federal-funding-cuts-target-efforts-reduce-sexual-abuse-prisons
- S12 USAspending award record: https://api.usaspending.gov/api/v2/awards/ASST_NON_15PBJA23GK02262PREA_1550/
- S13 Sources-sought notice (aggregator): https://www.highergov.com/contract-opportunity/prison-rape-elimination-act-prea-audit-function-prea-services-r-cdf8e/
- S14 DataCite record for ICPSR 39545: https://api.datacite.org/dois/10.3886/icpsr39545
- S15 PREA Auditor Handbook v2.1: https://bja.ojp.gov/doc/prea-auditor-handbook.pdf
- S16 BJS adult tables 2021-2022: https://bjs.ojp.gov/document/svraca2122st.pdf
- S17 28 CFR part 115: https://www.ecfr.gov/current/title-28/part-115
- S18 Replication package in this repository: `05-validation/K02-prea-audit-corpus/README.md`
- S19 Prison Policy Initiative, 2017: https://www.prisonpolicy.org/blog/2017/11/08/transgender/
- S20 ICE-audit preprint: https://www.researchsquare.com/article/rs-11651196/v1
- S21 The Intercept: https://theintercept.com/2026/09/29/ice-private-prison-mtc-marana-sexual-abuse-arizona/
- S22 Kids Over Profits repository: https://github.com/kidsoverprofits/Kids-Over-Profits
- S23 Abt Global project page: https://www.abtglobal.com/projects/prea-audit-system-provides-tool-for-auditors-to-conduct-sexual-safety-audits
- S24 Just Detention International guide: https://justdetention.org/wp-content/uploads/2024/08/Guide-Advocacy-and-the-PREA-Audit.pdf
- S25 BOP Program Statement 1212.01: https://www.bop.gov/policy/progstat/1212_001.pdf
- S26 Wayback CDX queries: https://web.archive.org/cdx/search/cdx?url=prearesourcecenter.org/audit/directory/prea-audits.zip* and https://web.archive.org/cdx/search/cdx?url=bja.ojp.gov/program/prea/overview
- S27 UCLA Law Behind Bars Data Project repositories: https://github.com/uclalawcovid19behindbars
- S28 University of Washington Center for Human Rights: https://jsis.washington.edu/humanrights/2026/05/05/scrapping-the-standards/
- S29 NICAR schedule: https://schedules.ire.org/nicar-2026/nicar-2026-schedule.json
- S30 DOJ Inspector General, 2014: https://www.oversight.gov/sites/default/files/oig-reports/e151.pdf
- S31 robots.txt: https://www.prearesourcecenter.org/robots.txt
- S34 Howard Journal paper: https://doi.org/10.1111/hojo.70048
