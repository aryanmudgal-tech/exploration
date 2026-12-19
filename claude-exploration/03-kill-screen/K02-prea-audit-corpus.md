# K02: Prison-rape (PREA) audit corpus: structured dataset and auditor-consistency analysis

**Verdict: WOUNDED, confidence medium.** Nobody publishes a structured, corpus-wide dataset of PREA audits and the data is openly downloadable and machine-readable, but the "auditor-consistency" framing is the weak and risky part: final determinations have almost no variance, auditor effects are confounded, and ranking named auditors invites unsupported accusation. A narrower wedge survives.

Research date: 2026-12-18. Labels: VERIFIED = opened today; INFERENCE; SPECULATION. Sources marked [OPENED] or [SEARCH-RESULT ONLY].

## 1. The idea as tested, and the surviving wedge

**As framed:** scrape every audit in the National PREA Resource Center (PRC) directory, extract per-standard findings from the final-report PDFs, and analyse consistency between auditors.

**Surviving wedge:** an open, versioned, archived dataset of every final audit report since mid-2022 (about 3,500), with the fields the reports already state in fixed positions: standards exceeded / met / not met, whether a corrective-action period occurred, onsite dates, facility population, interview and file-review sample sizes, the 12-month tables of sexual abuse and harassment allegations and investigation outcomes, and who paid for the audit. Two analyses only:
1. facility-level allegation and investigation-outcome tables, as stated in the reports (a public, facility-level series that otherwise does not exist outside restricted files);
2. objective checks of each audit against the Auditor Handbook's own numeric expectations (onsite days, minimum interview counts by population), reported in aggregate and by contractor type.

Auditor names stay as a neutral field copied from the official directory. No named ranking, no "rubber stamp" score, no text-reuse league table.

## 2. Sweep for existing solutions

### (a) Government systems

| Name | What it does | Last activity | Covers | Leaves open | Status |
|---|---|---|---|---|---|
| PRC Directory of PREA Audits, https://www.prearesourcecenter.org/audit/directory | Search, CSV/XLSX export, ZIP of final reports, audits initiated since 2022-06-30 | Records with onsite dates to 2026-11-20 (completed) | Metadata and PDFs: the raw material | No structured findings, no allegation data, no analysis | [OPENED] |
| PRC Auditor Search, /audit/auditor-search | Certification status, decertification date and reason | Decertifications dated 2026 present | Auditor status | Not linked to audits | [OPENED] |
| DOJ PREA Management Office Audit Oversight Program (Auditor Handbook v2.1, section VII, https://bja.ojp.gov/doc/prea-auditor-handbook.pdf) | Internal "data-driven" assessment of auditors, peer review, disciplinary review | Handbook Nov 2022 | DOJ does analyse audit data internally | Nothing published; outsiders cannot see it | [OPENED] |
| GAO-26-107343 (2026-05-05) | Federal prisons only; four site visits; seven recommendations | All 7 "Open" on the GAO page today | Diagnosis | No corpus analysis; no recommendation requires publishing audit analysis | [OPENED] |
| DOJ OIG progress report E&I 15-1 (Oct 2014), https://www.oversight.gov/sites/default/files/oig-reports/e151.pdf | Found "inconsistencies among different auditors' findings" in early BOP audits; BJA planned a quality-control programme | 2014 | Early evidence that auditor inconsistency is real | One-off | [OPENED] |
| BJS Survey of Sexual Victimization | Aggregate statistics; latest tables 2021-2022 (adult), 2019-2022 (juvenile) | Listed on BJS page | National aggregates | Not facility-level public data | [OPENED] |
| State agency PREA pages | Per-facility PDFs, pre-2022 audits | Ongoing | Older audits | Scattered, no structure | [SEARCH-RESULT ONLY] |

Announced or dated: DOJ proposed rule amending the PREA standards, published 2026-12-03, comments due 2027-01-04 (Federal Register 2026-24581) [OPENED via API]. It changes standards; it does not create audit analytics. A BJA "FY25 Invited to Apply - PREA Resource Center" notice was updated 2026-05-13 [SEARCH-RESULT ONLY].

### (b) Commercial products
None found that analyse audits. Third-party audit contractors and policy-management vendors sell audit and compliance services to facilities. INFERENCE: no commercial incentive to publish cross-auditor analysis. (Thin: no dedicated product search.)

### (c) Open-source projects
None. 13 GitHub searches (repositories and code, including the export file name, the directory URL and the report template strings "Auditor Overall Determination" and "PREA Facility Audit Report") returned no relevant project. Zenodo, Hugging Face, Harvard Dataverse: nothing. Internet Archive: only one state's (Missouri) yearly audit PDF bundles.

### (d) Academic

| Name | What | Date | Overlap | Status |
|---|---|---|---|---|
| "PREA Noncompliance and Sexual Assault Allegations in U.S. Immigration Detention Facilities, 2018-2026", Research Square preprint, doi 10.21203/rs.3.rs-11651196/v1 | 230 ICE audits, 118 facilities; 70% had at least one deficient standard; each extra unmet standard associated with 5% higher allegation rate | 2026-11-25 | Same method on the separate DHS audit regime. Shows the method publishes. Does not touch the DOJ directory. No dataset noted | Abstract [OPENED via OpenAlex] |
| "Auditing Audits" (UCLA capstone, eScholarship 8964x6t9) | Nine audits, three states | 2019 | Tiny | [SEARCH-RESULT ONLY; PDF fetch returned empty] |
| Urban Institute, OVW award 15JOVW24GG01525MUMU, $395,656, 2025-01-01 to 2026-12-31 | Secondary analysis of surveys/interviews incl. PREA auditors; objective 3 is how PREA compliance varies by facility size and type | Ends this month | Adjacent; data are surveys, not the audit corpus (INFERENCE from the award text). Outputs not located | USAspending [OPENED] |
| Schoenfeld et al., "Patchwork Protection", Law & Social Inquiry 2024 | Two case studies | 2024 | Context only | Abstract [OPENED] |

No peer-reviewed corpus-level analysis of DOJ-regime audits found in about 15 OpenAlex/Crossref queries.

### (e) Independent developers
None found (GitHub, Hacker News: zero relevant hits).

### (f) Nonprofits and journalism

| Name | What | Date | Overlap | Status |
|---|---|---|---|---|
| Prison Policy Initiative blog, https://www.prisonpolicy.org/blog/2017/11/08/transgender/ | Manually reviewed "over 500" audits in 21 states; "only 3 facilities" had failed | 2017-11-08 | The one prior bulk tabulation (pass/fail only). One-off; no dataset noted | [OPENED] |
| ProPublica with The Marshall Project, federal women's prisons | Case-based; quotes an auditor that a facility "may have widespread sexual abuse" and still meet compliance | 2026-11-17 | No aggregate audit analysis | [OPENED] |
| The Intercept with LOOKOUT, Marana prison | Compared one audit's stated zero allegations against records obtained separately | 2026-09-29 (follow-up 2026-11-10) | Exactly the per-facility cross-check the wedge would make fast | [OPENED] |
| The Intercept / New York Focus | "PREA audit failures are extremely rare" (no data) | 2022-11-03 | Assertion without numbers | [OPENED] |
| Prison Legal News on the GAO report | Summary | 2026-08-01 | None | [OPENED] |
| Brennan Center brief | Funding cuts; "only 253 certified auditors" | 2026-01-26 | Context | [OPENED] |
| Just Detention International | Statements; a 2019 piece on how an audit "can fail survivors" | 2019-2026 | Critique, no data work | Site search [OPENED] |
| The Marshall Project site search | HTTP 403 to WebFetch | - | Could not check directly; one 2024-10-09 article surfaced via search says audits are "often rushed and cursory" | [SEARCH-RESULT ONLY] |

### (g) Non-U.S.
Thin. HM Inspectorate of Prisons (England and Wales) reports page loads [OPENED, title only]; HUDOC-CPT (Council of Europe) database loads [OPENED, title only]; coe.int CPT page returned 403. Non-English searches: one French Firecrawl query (CGLPL visit reports, open data) and Spanish and German OpenAlex queries returned nothing relevant. INFERENCE: inspectorates abroad publish their own reports; I found no outsider-built structured corpus, and no analogue that changes the verdict.

## 3. Why has nobody done this?

- **Data only recently central.** Directory live since late 2022 (Wayback snapshots from 2022-10) [VERIFIED]. First full three-year cycle of data is only now complete.
- **Users are lawyers and reporters, not data engineers.** Supported: every press item found works one facility at a time.
- **Outcome looks uninformative.** Supported by my sample: 81 of 83 final reports list zero standards not met. Anyone who checks pass/fail stops there. The informative fields are elsewhere in the report.
- **DOJ already does it privately.** Supported (Handbook). No incentive to publish.
- **Legal caution about naming auditors.** Plausible; not tested.
- **Dead predecessor:** PPI 2017 (one-off). No abandoned repository found.
- **Too hard:** false. Reports are generated by the Online Audit System, not scanned.

## 4. Data reality (opened today)

| Item | Result |
|---|---|
| Directory page | HTTP 200; "4085 results" |
| robots.txt | 200; disallows /admin/, /search/, /dashboard/, coordinator directory; does not disallow /audit/ |
| Terms of use | None found (/terms-of-use is 404; footer has no terms link). Unclear licence; site run by a nonprofit under a DOJ cooperative agreement |
| Unfiltered CSV export | HTTP 500 (server error, not a refusal) |
| State-filtered CSV (`?d=XX&_format=csv`) | 56 requests, all 200; 4,051 rows, 4,051 unique audit numbers; 892 KB total. Three territories returned empty |
| Columns | audit number, type, auditor, completion status, city, state, facility type, onsite start/end, validation status, facility name, agency name, third-party contractor |
| ZIP of final reports (`_format=audit_zip`) | 5 small states, all 200, 4.8 to 13.6 MB each, 84 PDFs (about 0.6 MB each). INFERENCE: whole corpus about 2 GB. Large-state ZIPs not tested |
| PDF format | Producer "Prince 15.2"; full text layer; 138 to 190 pages; fixed numbered questions; 44 to 46 "Auditor Overall Determination" lines per report |
| Access limits | No key or login. No documented API. No rate limit stated |

**Query on real data (scripts in scratch, names withheld):**
- 3,536 completed, 441 in progress, 63 cancelled. Completed onsite end dates 2022-07-29 to 2026-11-20. Facility types: prison 1,568; juvenile 945; community confinement 841; jail 615; lockup 82.
- 167 auditors signed the completed audits. Top 5 = 20.1%, top 10 = 36.2%, top 25 = 63.0%. Highest individual count 151; up to 52 completed audits by one auditor in one calendar year. 2,733 distinct facilities, 875 agencies, 102 contractor names; 1,905 audits list no contractor.
- Onsite span: 1 day 376; 2 days 1,650; 3 days 1,227; 4+ days 283; 30 rows with impossible spans. One-day onsite at facilities typed "Prison": 35 of 1,338. Caveat: a one-day visit can be appropriate for a small facility.
- 84 final reports (DE, ME, NH, SD, VT): 81 of 83 parsed list zero standards not met; 44 list at least one standard exceeded, 11 list five or more; 33 of 84 show an interim-report date (INFERENCE: a corrective-action period occurred in about 39%). The allegation table parsed in 84 of 84: 472 sexual abuse allegations in the 12 months before the audits, 57 criminal and 400 administrative investigations; 20 reports state zero allegations; in 18 the stated allegations exceed stated investigations (rough regex, unvalidated).
- Text reuse (8-word shingles, per-standard narrative): median Jaccard 0.079 for same auditor and state, 0.033 for different auditor and state. INFERENCE: mostly agency policy text and template; weak signal.
- Decertified auditors list: 198 listing rows (every count is even, so INFERENCE about 99 people, each shown twice). Reasons: 136 rows failure to submit the certification agreement, 40 reporting requirements, 8 audit methodology, 6 code of conduct, 6 misapplication of standards, 2 oversight-programme requirements. By year: 2016-2017 = 178 rows; 2018-2026 = 20 rows.

## 5. Legal, terms-of-use and ethical risks

- **Terms:** no posted terms or licence. Reports must be public under 28 CFR 115.403(f). Low legal risk for redistribution of facts; attribute and link.
- **Named auditors:** about 167 private individuals in a DOJ-certified role, already named in the official directory. Risk arises from ranking or labelling. Auditor, agency, contractor, facility type and state are confounded (auditors work in clusters), so a per-auditor "leniency" estimate would be an inference presented as a finding. Mitigation: report what the documents state, with denominators; aggregate by contractor arrangement or payer; no individual rankings.
- **Survivors:** reports certify they contain no personal information of confined people. Small facilities with one or two allegations could still make an incident recognisable locally. Publish counts, not narrative excerpts about incidents.
- **Misuse:** agencies could cite "100% compliant" tables as proof of safety; high allegation counts could be misread as worse facilities when they may reflect better reporting. Needs a prominent method note.
- **Standards content:** the December 2026 proposed rule targets provisions on transgender people; per-standard data on those provisions is politically charged.

## 6. Demand reality and first five users

Stated need: GAO recommends DOJ find ways for audits to detect ongoing abuse and that BOP "routinely analyze facility-level PREA data" and publish uniform facility-level data (all open) [VERIFIED]. Reporters already do the cross-check by hand (The Intercept, 2026-09-29). I found **no** professional explicitly asking for a structured audit dataset, and no evidence either way on willingness to use an unaffiliated developer's tool. That is the main demand gap.

First five (roles, concretely): (1) investigative reporters on the corrections beat at ProPublica / The Marshall Project; (2) The Intercept and local partners covering private prisons; (3) policy staff at Just Detention International; (4) Prison Policy Initiative research staff (did this by hand in 2017); (5) academic teams such as the authors of the ICE-audit preprint, or state corrections ombuds offices. Today they read single PDFs.

## 7. Still unresolved in December 2026?

Yes. All seven GAO recommendations show "Open" today. PRC funding was terminated 2025-04-23 and partly reinstated for auditing operations only (Brennan Center, 2026-01-26); the directory still updates (November 2026 records). INFERENCE: the directory's continuity is not guaranteed, which makes an independent archive more valuable and a live pipeline more fragile.

## 8. Solo feasibility and cost

Extraction is regex over a fixed template: easy. Real work: template variants across four facility types, table parsing, validation sample, facility identity across cycles, linking to BJS or agency annual reports, careful method note. Estimate 2 to 3 months to a credible public version at 10 to 15 hours a week. Storage about 2 to 3 GB; static hosting; under $20 a month. Main technical risk: large-state ZIP exports timing out (unfiltered CSV already fails). Main product risk: the signal is thin once pass/fail is set aside.

## 9. Recognition and strongest substantiable headline

Coverage is current and national (ProPublica/Marshall Project 2026-11-17; Intercept 2026-09/11; GAO 2026-05). Strongest headline supportable now: **"Ten auditors conducted more than a third of the nation's 3,536 completed prison-rape audits since 2022; in a five-state sample, 81 of 83 final reports found every standard met."** A full-corpus version, plus the count of audits reporting zero allegations, is the launch finding. It must not claim that any audit was wrong.

## 10. Verdict and reasoning

Not KILLED: no maintained dataset does the core job; data is lawfully and practically available; no contract needed; buildable by one person; the responsible body has not shipped a public fix.

WOUNDED because, as framed, (1) "auditor consistency" rests on a final determination with near-zero variance and on confounded auditor effects, so named comparisons would be inference dressed as finding; (2) the engineering is modest, not the "document extraction" challenge the scouts scored; (3) scope is one audit cycle, post-2022 only; (4) demand is inferred from behaviour, not stated; (5) the upstream site has unstable funding. The wedge in section 1 avoids (1) and is honest about (2) to (5).

## 11. Re-scored rubric (wedge)

- impact 4: sexual abuse in custody, national; tool gives triage and accountability data, not detection.
- gap 4: directory, a 2017 hand count and an ICE-only preprint leave the core uncovered.
- recognition 4: active national coverage; a corpus-wide number is quotable, but the finding is "audits almost always pass", which is partly known.
- adoption 3: usable without permission; no one has asked for it; needs a reporter or advocate champion.
- sophistication 2: structured-PDF parsing plus descriptive statistics; fair comparison is the only hard part.
- feasibility 5: exports and reports verified; under $20 a month.

## 12. What was not checked

The Marshall Project's own archive (403); MuckRock (403); ICPSR/NACJD holdings; Urban Institute outputs from the OVW award; the UCLA paper's text; the 2022 Senate subcommittee report; large-state ZIP exports; XLSX export; agency-audit records (CSV showed facility audits only; 4,085 on page vs 4,051 exported); HMIP and CPT data in any depth; commercial products in any depth; no professional was contacted. The 84-report sample is five small states and not representative. Parsers are unvalidated.

## 13. Search log

- **WebSearch (7; 6 ok, 1 refused):** bulk analysis of PREA audit reports (extended); journalism investigations of audits; PRC funding termination and status; "rubber stamp"/JDI/decertified; auditor conflict of interest journalism; domain-restricted newsroom query (refused: four domains not accessible); same query with ten newsroom domains (ok).
- **Firecrawl (4):** PREA audit dataset analysis; aggregate audit data by likely builders; newsroom bulk analysis; French CGLPL open-data query (--country FR).
- **GitHub (13):** repos "PREA audit"; "prison rape elimination"; "PREA prison audit"; "PREA" prison rape; prison inspection reports scraper; HMIP prison inspectorate; org:themarshallproject PREA audit; code "prearesourcecenter.org/audit"; "prearesourcecenter.org" "prea-audits"; "prearesourcecenter" audit scrape; "Auditor Overall Determination"; "PREA Facility Audit Report"; "prea-audits.csv".
- **Hacker News (3):** PREA audit; prison rape elimination act; prison inspection reports data.
- **Scholarly (about 15):** OpenAlex "PREA audit"; PREA audits auditor (newest); audit compliance sexual victimization; content analysis; "PREA audits"; auditors "audit reports"; auditor independence; Urban Institute PREA evaluation; "Prison Rape Elimination Act" audit 2022+; private-prison paper; Spanish, German and English inspection-analysis queries; Crossref (1); Semantic Scholar (1, empty).
- **Other APIs:** USAspending (3), Federal Register (2 searches, 4 documents), Zenodo, Hugging Face (2), Dataverse, Internet Archive search, Wayback availability and CDX, DocumentCloud (no result), Wikipedia.
- **Refusals recorded:** gao.gov product page 403 to curl (readable via WebFetch); themarshallproject.org search 403; coe.int CPT database 403; muckrock.com API 403; eScholarship PDF 202 empty; PRC unfiltered CSV export 500.
