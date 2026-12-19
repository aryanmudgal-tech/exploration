# K25: Linked public database of Medicaid managed-care plan performance

**Verdict: WOUNDED (confidence: medium-high).** The idea as framed (extract plan-level fields from scattered per-state PDFs into an open dataset) is dead: CMS has published the same data as analysis-ready CSV public use files with an API since 30 April 2026. Only a thinner linkage wedge survives.

Research date: 2026-12-18. Evidence labels: VERIFIED = source opened today; INFERENCE = reasoned from verified facts; SPECULATION = unverified.

## 1. The idea as tested (and the surviving wedge)

**As framed in D04-02:** Medicaid managed-care plan reports (MCPARs: appeals, grievances, sanctions, program integrity) "sit in scattered PDFs"; build an open, versioned plan-year dataset by extracting the template fields, add parent-company rollups and "not reported" flags.

**What changed:** the central premise is out of date. VERIFIED: MACPAC's own June 2026 chapter, endnote 7, says "On April 30, 2026, CMS published the first public use file (PUF) of MCPAR data for performance year 2024 ... the PUF does provide the MCPAR data in a publicly available format that enables analysis." (https://www.macpac.gov/wp-content/uploads/2026/06/Chapter-3-State-and-Federal-Tools-for-Ensuring-Accountability-of-Medicaid-Managed-Care-Plans.pdf [OPENED]). I downloaded both PUFs today (section 4). The scout's "PDF" description came from a February 2026 KFF brief that predates the PUF.

**Surviving wedge (scored below):** a linkage and reconciliation layer on top of CMS's files, not an extraction project:
1. a canonical plan identity table (state-entered plan names to stable plan IDs to parent organizations) joining the MCPAR PUFs across years, the MLR PUF, CMS enrollment-by-plan and other public plan-level sources;
2. reporting-quality diagnostics (which states and plans report N/A, non-reconciling totals, zero sanctions);
3. where states post their own sanction or compliance records, a reconciliation of those against what the state reported to CMS.

MACPAC recommendation 3.2 (June 2026) still asks CMS for a database that *links* the federally mandated reports; that part is not shipped and has no date.

## 2. Sweep for existing solutions

### (a) Government systems

| Name | URL | What it does / coverage | Last activity | Covers | Leaves open | Opened? |
|---|---|---|---|---|---|---|
| CMS MCPAR Public Use Files, PY2023 and PY2024 | https://data.medicaid.gov/dataset/66da70e7-228e-41aa-b041-6f9e433ff237 ; https://data.medicaid.gov/dataset/69374797-d755-4903-bbe2-b84408501feb | Long-format CSV, one row per state/program/plan/question; API; data dictionary; "how to use" page with worked examples; annual updates | Metadata modified 2026-05-21 (PY2024) and 2026-04-30 (PY2023) | The whole extraction job: appeals, grievances, fair hearings, sanctions, program integrity, overpayments, prior-authorization fields | No plan IDs (names as typed by states), no parent company, no join to other reports, no explorer beyond a filter UI | OPENED, downloaded |
| CMS MCPAR PDFs by performance year | https://www.medicaid.gov/medicaid/managed-care/guidance/medicaid-and-chip-managed-care-reporting/public-access-state-submitted-mcpars | Zip of PDFs for PY2023, PY2024, PY2025; posted every July and January | Zips last modified 2026-07-30 | Source documents; PY2025 exists only as PDF so far | Not structured | OPENED (page; zips HEAD only) |
| CMS MLR Summary Reports PUF | https://data.medicaid.gov/dataset/743f9f04-4473-41e2-9da2-9a89db65ee55 | Plan-level medical loss ratio, member months, remittances; 2,783 rows, 46 states | Modified 2026-06-26; latest report year in file is 2022 | Financial leg of the "linked" database | Four-year lag; separate file, no shared plan key | OPENED, downloaded |
| CMS MDCT Managed Care Reporting portal (internal) | https://github.com/Enterprise-CMCS/macpro-mdct-mcr | State submission system for MCPAR, MLR, NAAAR; MACPAC calls it a possible "chassis" for a public database | Repo pushed 2026-12-17 | Internal linked store | Not public; no announced public version | OPENED (repo metadata) |
| CMS internal appeals-and-grievances dashboard | https://www.gao.gov/products/gao-24-106627 | GAO: CMS planned an internal dashboard by June 2026; both GAO recommendations remain "Open, Partially Addressed" | GAO status text cites November 2025 | Oversight use inside CMS | Not public; launch not confirmed | OPENED (via WebFetch summary) |
| Medicaid and CHIP Quality Rating System | https://www.medicaid.gov/medicaid/quality-of-care/medicaid-managed-care-quality/quality-rating-system | State-run plan quality websites, mandatory by 2028-12-31 | Page live today | Future quality leg | State-by-state sites, not one database; two years out | OPENED |
| California Medi-Cal Managed Care Performance Dashboard | https://www.dhcs.ca.gov/services/pages/mngdcareperformdashboard.aspx | One state's plan dashboard incl. appeals and grievances | Unknown | Single state | Other states | SEARCH-RESULT ONLY (page returned a 212-byte body to curl) |

### (b) Commercial

| Name | URL | What it does | Covers | Opened? |
|---|---|---|---|---|
| HMA Information Services (HMAIS) | https://hmais.healthmanagement.com/ | Subscription: plan enrollment, market share, financials, RFP documents, procurement tracker (updated Oct 2026) | Plan-level market intelligence for plans and bidders; paywalled | Site reachable (200); content SEARCH-RESULT ONLY |
| Milliman, Medicaid managed care financial results for 2025 | https://www.milliman.com/en/insight/medicaid-managed-care-financial-results-2025 | Annual financial benchmarking report (29 June 2026) from statutory filings | Financial leg only | SEARCH-RESULT ONLY |
| DecisionPro (XenoDroid Inc.) | https://github.com/kg-modus-novus/DecisionPro | Prototype decision-support product for legislators (Kentucky, Florida) that already ingests the PY2024 MCPAR PUF into "plan-period accountability" records | Shows a commercial builder is already consuming the PUF; a wireframe, two states | OPENED (README and generated data file) |

### (c) Open source

| Name | URL | What it does | Last activity | Opened? |
|---|---|---|---|---|
| sanjaybasu/dark-health-data ("Hidden Health Data") | https://github.com/sanjaybasu/dark-health-data | LLM extraction pipeline publishing CC0 datasets on Zenodo: Medicaid EQR technical reports (quality measures, PIPs, compliance findings), managed-care contract requirements (7 states), Connecticut fair-hearing decisions. README says plan-level records are designed to link to other plan-level data | Pushed 2026-11-23; 5 stars | OPENED (README) |
| endomorphosis/institutional-lab | https://github.com/endomorphosis/institutional-lab | Independent analysis of PY2024 PUF appeal outcomes with reconciliation diagnostics | Pushed 2026-12-10 | OPENED (doc) |
| GitHub repo search "MCPAR" | n/a | No dedicated MCPAR dataset or explorer repository found | n/a | search run |

### (d) Academic

| Name | URL | What it does | Opened? |
|---|---|---|---|
| Ramakrishnan and Tran, "State sanctions may not affect Medicaid managed care", Am J Manag Care, May 2026 | https://doi.org/10.37765/ajmc.2026.89914 | Uses the 2023 reports; abstract: one-fourth of sanctions not remediated, wide state variation | OPENED (PubMed abstract) |
| PubMed title/abstract search for MCPAR | n/a | Zero other hits: the literature is one paper deep | search run |

### (e) Independent developers
DecisionPro and institutional-lab (above); betsyflickinger-max/files.healthcare_price-files-bot uses the MLR PUF for insurer profiles [SEARCH-RESULT ONLY, GitHub code search]. No public MCPAR explorer by an individual found.

### (f) Nonprofits, advocacy, journalism

| Name | URL | What it does | Leaves open | Opened? |
|---|---|---|---|---|
| KFF Medicaid Managed Care Tracker | https://www.kff.org/data-collections/medicaid-managed-care-tracker/ | Plan-level enrollment with a Parent Firm column (2024, 42 states plus DC), parent-firm financials | No performance data; parent firm only for firms in two or more states | OPENED (indicator page via WebFetch) |
| KFF MCPAR explainer (2026-02-18) | https://www.kff.org/medicaid/medicaid-managed-care-reporting-and-transparency-managed-care-program-annual-reports/ | Explains the reports and limits; says "Future KFF analysis will explore policy relevant metrics from the data" | No database; predates PUF | OPENED (WebFetch) |
| NHeLP (Daniel Young): Revisiting Managed Care Sanctions (2025-07-29); Lessons Learned from North Carolina's MCPAR Reports (2026-03-26) | https://healthlaw.org/resource/revisiting-managed-care-sanctions/ ; https://healthlaw.org/wp-content/uploads/2026/03/DanielYoung_NHeLP_Lessons-Learned-from-North-Carolinas-MCPAR_03262026.pdf | Hand analysis of sanctions and one state's MCPARs; PDF briefs | No dataset or tool released | OPENED |
| Georgetown CCF managed-care transparency series | https://ccf.georgetown.edu/2024/07/25/transparency-in-medicaid-managed-care-cms-posts-the-mcpars/ | Blog series on MCPAR and MLR posting; quarterly "Big Five" parent-company tracking; MLR guide (2026-11-13) | No post found on the PUF; no database | Titles via site search API; posts not read |
| MACPAC | (chapter above) | Hand analysis of 34 states' PY2023 MCPARs | Internal study data | OPENED |
| Journalism | n/a | Two web searches found no news analysis of the PUF | n/a | search run |

### (g) Non-U.S. analogues
- Germany (search in German): statutory health insurers publish transparency reports mostly voluntarily; trade press reports a coalition plan to mandate them and consumer groups asking for a neutral comparison portal. [SEARCH-RESULT ONLY; one article opened but paywalled: https://www.aerztezeitung.de/Politik/AOK-Bundesverband-fordert-buerokratiearme-Transparenzpflichten-453770.html]
- Colombia (search in Spanish): the health superintendent is reported to run "Radar 2.0", an online tool with complaints, debts and payments per insurer (EPS). [SEARCH-RESULT ONLY; my guessed URL returned 404]
- INFERENCE: regulators elsewhere publish insurer-level complaint dashboards themselves; no reusable non-U.S. tool applies to Medicaid data.

## 3. Why has nobody done this?

| Hypothesis | Test | Result |
|---|---|---|
| No structured data | Opened PUFs | False since 2026-04-30. Before that the data were PDFs first posted July 2024 (GAO status text). The window in which an outsider's PDF extraction added value was about 21 months and has closed. |
| Someone already merged it | GitHub, site searches, PubMed | Partly true. One journal paper, one independent analysis and one commercial prototype already use the PUF; KFF has announced analysis. No public linked database or parent rollup found. |
| Data too inconsistent to compare | Own query plus MACPAC | True and central. MACPAC: sanctions reporting "inconsistent and incomplete"; KFF: cross-state comparison is hard. My query: 247 of 676 PY2024 plan records give N/A for "appeals denied". |
| No users | MACPAC interviews | False: state officials and "national experts" asked for exactly this (section 6). |
| Legal risk | Licence | Low: public-domain label on the files. |
| Dead predecessors | Searches | None found. |

## 4. Data reality (what I actually opened)

| Source | URL | HTTP | Size / records | Latest | Format, licence, limits |
|---|---|---|---|---|---|
| MCPAR PUF PY2024 | https://download.medicaid.gov/data/mmcc-mcpar-puf-2024.csv | 200 | 26.9 MB; 177,973 rows; 46 states/territories; 124 programs; 238 question IDs | README: generated 2026-02-03; reporting periods ending up to 2025-03-31 | CSV; licence https://www.usa.gov/publicdomain/label/1.0/ ; no key |
| MCPAR PUF PY2023 | https://download.medicaid.gov/data/mmcc-mcpar-puf-2023.csv | 200 | 26.2 MB; 170,365 rows; 47 states/territories; 214 question IDs | File last-modified 2026-02-17 | Same |
| Datastore API | https://data.medicaid.gov/api/1/datastore/query/66da70e7-228e-41aa-b041-6f9e433ff237/0 | 200 | count = 177,973 (matches CSV) | n/a | Documented open API, no key |
| MLR PUF | https://download.medicaid.gov/data/mlr-public-use-file-updated06262026.csv | 200 | 0.47 MB; 2,783 rows; 46 states | Report years 2017 to 2022 only | CSV, public domain label |
| MCPAR PDFs | https://www.medicaid.gov/medicaid/downloads/mcpars-reports-by-performance-year2025.zip (and 2024, 2023) | 200 (HEAD) | size not returned | last-modified 2026-07-30 | Zip of PDFs; not downloaded |
| PUF data dictionary | https://www.medicaid.gov/medicaid/downloads/MCPAR_PUF_Data_Dictionary.xlsx | 200 (HEAD) | n/a | 2026-06-08 | XLSX |
| Medicaid.gov robots.txt | https://www.medicaid.gov/robots.txt | 200 | n/a | n/a | Crawl-delay 1; download paths not disallowed in the part read |

**Small query on real data (scripts in the scratch folder, not committed).** All figures are raw sums of state-entered fields with no cleaning; they describe the file, not plan conduct.
- PY2024: 694 plan-program records; 637 with a numeric count of resolved appeals, totalling 615,078 appeals. Outcome fields sum to 446,457 (140,733 in favour of the enrollee, 15,976 partly, 289,748 denied), so about 27% of resolved appeals have no reported outcome. Among plans with 100 or more resolved appeals (307), the favourable share ranges from 0 to 1.60; a share above 1 is arithmetically impossible, i.e. a reporting error.
- PY2023: outcome fields were essentially empty (2,086 "in favour" out of 668,330 resolved), consistent with the outcome questions being new.
- Sanctions PY2024: 1,554 records from 38 states/territories; four states (California 249, Texas 215, New York 147, Louisiana 130) account for 741, or 48%. Eight jurisdictions with at least one plan have no sanction record in the file (Colorado, Delaware, District of Columbia, Hawaii, Montana, Utah, Vermont, Wyoming). The dollar field sums to about $201 million (PY2023: about $76 million); unvalidated.
- Prior-authorization fields: populated for 2 plan records in PY2024 (required only from June 2026).
- Plan names: 591 distinct strings for PY2024; one appears twice differing only by an invisible zero-width character. Entity resolution is needed but the volume is small.
- INFERENCE: the phenomenon most visible in the data is variation in *state reporting*, not in plan performance.

**Not public or not structured:** NAAAR network adequacy reports (KFF: not posted on Medicaid.gov), EQR technical reports (state PDFs; partly extracted by the dark-health-data project), CMS-0057-F prior-authorization postings (plan websites; see D04-06).

## 5. Legal, terms-of-use and ethical risks
- Terms: CMS files carry a public-domain label (VERIFIED in dataset metadata). KFF tracker text says the information "may be reproduced with appropriate citation" [seen in search-result page text]. NCQA and HMAIS terms not checked; assume not redistributable.
- Personal data: none; plan and state level only. CMS states submitter contact fields exist in the reports; do not republish them.
- Accusation risk: real. A league table of named insurers built on fields that MACPAC, KFF and my own query show to be inconsistently reported would present state reporting habits as company conduct. Plans in states that report diligently would look worst. Defensible framing: publish state-reported values with completeness flags, never a composite score; attribute every number to the reporting state.
- Misuse: a bidder or competitor could cite raw counts against a rival in procurement; MACPAC notes plan representatives want public reporting "put into appropriate context".
- Harm to vulnerable people: none direct.

## 6. Demand reality and first five users
- VERIFIED demand statements (MACPAC chapter): "Several stakeholders mentioned challenges in accessing and using managed care performance data across states"; states "seek information on plan performance in other states" during procurement; national experts "suggested that a publicly available, comprehensive, up-to-date database would provide states a standardized way to access data on plans' prior performance, such as sanctions".
- Evidence they would use an outsider's tool: none found. The stakeholders asked CMS to build it. State procurement teams are unlikely to score bidders from an unaffiliated developer's rollup; analysts could use a crosswalk as a convenience.
- First five (INFERENCE): (1) MACPAC analysts on managed-care accountability; (2) NHeLP's managed-care attorney who authored the sanctions and North Carolina MCPAR briefs; (3) KFF's Medicaid managed-care analysts, who promised MCPAR analysis; (4) the University of Illinois Chicago authors of the AJMC sanctions paper; (5) a state Medicaid procurement or contract-compliance lead preparing an RFP.
- What they do today: download the PUF and pivot it (CMS publishes step-by-step instructions), keep private name-matching spreadsheets, read state sanction pages by hand. For most of them the wedge saves days, not months.

## 7. Still unresolved in December 2026?
- MACPAC March 2024 recommendation to post MCPARs "in a standard format that enables analysis": effectively met by the PUF (INFERENCE from endnote 7).
- MACPAC recommendation 3.2 (June 2026), linked public database: no CMS response or launch found (one web search; absence is weak evidence).
- GAO-24-106627: both recommendations "Open, Partially Addressed"; internal dashboard planned by June 2026 (VERIFIED via page summary).
- HHS OIG 2023 prior-authorization report: recommendations to collect prior-authorization data and issue guidance were closed as implemented on 2026-08-20; three remain open with updates expected 2027-03-11 (VERIFIED via page summary). OIG opened a new study, OEI-09-26-00340, "Prior Authorization Denials and Appeal Outcomes in Medicaid Managed Care", on 2026-07-15.
- Plan-level prior-authorization data in MCPARs: required from June 2026; first full PUF with them likely 2027 (INFERENCE from CMS due-date table).
- No 2026 Federal Register document changing 42 CFR 438.66 was found.
- INFERENCE: the trend is CMS closing this gap itself, piece by piece.

## 8. Solo feasibility and cost
- Wedge is small: download three CSVs, build a plan crosswalk (about 600 to 800 name strings per year), publish a static site and versioned files. Two to three months at 10 to 15 hours a week; under $20 a month.
- Main risks: (1) the crosswalk needs manual review to attribute plans to parents correctly, and a wrong attribution is a public error about a named company; (2) state-posted sanction records are heterogeneous web pages and PDFs, which is where the real work and the fragility are; (3) annual schema drift (question numbers change; CMS advises keying on Question_ID); (4) CMS may add plan IDs or a dashboard and absorb the wedge.

## 9. Recognition and the strongest substantiable headline
- Prior coverage: policy and trade outlets (KFF, Georgetown CCF, NHeLP, AJMC). No national news story on the PUF found.
- Strongest headline supportable today: "Four states account for nearly half of all sanctions against Medicaid plans reported to CMS for 2024; eight jurisdictions reported none, and about a quarter of resolved appeals have no reported outcome." This is a story about reporting quality that MACPAC has already told in a report to Congress. Trade press at best.
- A stronger story (state-posted sanctions versus what the state told CMS, at scale) needs the hard part of the wedge and is so far done only for single states by MACPAC and NHeLP.

## 10. Verdict and reasoning
**WOUNDED.** Kill criteria met by the idea as framed: a maintained, free, official dataset already does the core extraction job for the same users, and the responsible body shipped it (2026-04-30). The scouts' gap score rested on a source that predated the release. What survives is the linkage layer MACPAC still asks CMS for: plan identity and parent crosswalk, cross-file joins and reporting-quality diagnostics, ideally with a reconciliation against state-posted enforcement records. That wedge is real but modest: little engineering depth, early movers already present (a journal paper, an independent analysis, a commercial prototype, KFF's stated intent, an open EQR extraction project), a data-quality ceiling on what can be honestly claimed, and a live chance that CMS extends its own files. I would not rank it among the top candidates.

## 11. Re-scored rubric (the wedge)
| Criterion | Score | Reason |
|---|---|---|
| Impact | 3 | Convenience for a professional niche; decisions still rest on inconsistent state-reported data |
| Gap | 3 | CMS files cover most; linkage and parent rollup not published by anyone found |
| Recognition | 2 | Reporting-quality story already told by MACPAC; trade press at most |
| Adoption | 3 | Analysts could use it at once; procurement use needs trust in an outsider |
| Sophistication | 2 | Small-scale entity resolution and joins; harder only if state sanction pages are reconciled |
| Feasibility | 5 | Three public CSVs, static hosting, under $20 a month |

## 12. What was not checked
- OpenAlex and Semantic Scholar (both refused: shared rate limit exhausted); scholarly coverage rests on PubMed and Crossref.
- Site search at SHADAC, Commonwealth Fund, Urban Institute and Mathematica (HTTP 403 to the public search endpoint; not retried).
- HMAIS content (subscription), NCQA ratings and terms, Milliman report contents.
- Whether CMS's internal dashboard launched; any formal CMS reply to MACPAC; USAspending for related contracts.
- Contents of the MCPAR PDF zips; the PY2025 PUF release date; NAAAR and EQR availability by state; CMS-0057-F postings.
- State-posted sanction pages (needed to size the reconciliation wedge).
- Dutch, UK and other non-U.S. analogues beyond two searches; the Colombian tool was not opened.
- My parent-company grouping was a crude name pattern, so no per-company figures are reported here.

## 13. Search log
- WebSearch (7 of 7, none refused): (1) "MCPAR" "public use file" Medicaid managed care analysis appeals plans 2026; (2) Medicaid managed care plan performance dashboard OR database MCPAR appeals grievances sanctions by plan parent company interactive; (3) Georgetown CCF OR KFF OR NHeLP analysis "MCPAR" public use file plan-level appeals denials "parent"; (4) Medicaid managed care plans appeals overturned sanctions MCPAR investigation KFF Health News OR STAT OR ProPublica; (5) CMS public dashboard Medicaid managed care plan performance MCPAR OR MDCT OR "quality rating system" launch response MACPAC; (6) plan-level database subscription sanctions MLR enrollment parent company HMAIS etc.; (7) Medicaid managed care CMS "public use file" MCPAR news analysis journalists 2026.
- Firecrawl search (5 calls, one more than the budget of 4, no scraping): MCPAR public use file dashboard explorer; German: Krankenkassen Transparenz Kennzahlen Widersprüche Ablehnungsquoten Vergleich Portal (DE); Spanish: Supersalud ranking EPS quejas reclamos PQRD datos abiertos (CO); HMA Information Services HMAIS subscription; Medicaid MCO parent firm tracker KFF OR NCQA OR Milliman.
- GitHub (10 searches): repos "MCPAR"; code "mmcc-mcpar-puf"; code "plan_resolvedAppeals"; repos "medicaid managed care plan"; repos medicaid managed care appeals/sanctions/MCO; code "data.medicaid.gov" "MCPAR"; code "sanction_interventionType"; repos medicaid EQR; code "mlr-public-use-file"; repos MCO parent crosswalk. Plus metadata and README reads for five repositories.
- Hacker News (2): "medicaid managed care" (no hits returned); "MCPAR" (irrelevant fuzzy matches only).
- Scholarly: OpenAlex (3 attempts, refused: rate limit); Semantic Scholar (1, refused: 429); Crossref (1); PubMed E-utilities (4 searches, 1 abstract fetch).
- Federal Register API (3): "Managed Care Program Annual Report" since 2025-06 (3 documents: two information-collection notices, one unrelated proposed rule); managed care "quality rating system" rules 2026; "438.66" OR "438.602" OR "MAC QRS" 2026 (0).
- Public WordPress search endpoints (10 sites, query "MCPAR"; 4 returned 403); two follow-up queries at Georgetown CCF and KFF.
- data.medicaid.gov API (4): two dataset metadata reads, catalogue search "managed care" (22 datasets), datastore count.
- Internet Archive CDX (4 URLs): earliest capture of the CMS "how to use PUF" page is 2026-05-18.
- Pages and files opened directly: about 25, including MACPAC chapter (PDF), three Medicaid.gov pages, three CSV downloads, PUF README, NHeLP brief (PDF), KFF, GAO, two HHS OIG pages.
