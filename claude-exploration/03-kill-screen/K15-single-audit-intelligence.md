# K15: Single-audit intelligence: repeat severe findings and never-filed audits

**Verdict: WOUNDED (confidence: medium; high that the idea as framed should not be built).** GSA already ships a free public repeat-findings tracker on fac.gov, HHS launched an internal AI review of five years of single audits (including non-filers) in May 2026, and "never filed" cannot be substantiated from public data; only a thin "lapsed and late filer" wedge built from FAC's own records remains.

Evidence labels: VERIFIED = opened today (2026-12-18) with URL; INFERENCE = reasoned from verified facts; SPECULATION = unverified. Sources are marked [OPENED] or [SEARCH-RESULT ONLY].

## 1. The idea as tested (and the surviving wedge)

As framed (from D01-01 and D01-02): (a) an open "audit history by recipient" product that reconstructs repeat-finding chains from Federal Audit Clearinghouse (FAC) data, classifies findings, and joins them to USAspending awards; (b) a probabilistic "expected filer" model that names probable single-audit non-filers by joining USAspending recipients to FAC submissions.

Result: (a) is already done, for free, by the system owner. (b) is not practically derivable from public data and is an accusation risk.

**Surviving wedge (thin):** a public "lapsed and late filer" tracker that uses only FAC's own records. It lists entities that filed for several consecutive years with reported federal expenditures well above the threshold and have no next audit on file N months after the nine-month deadline, plus chronic-lateness statistics, with a backtest of how many flagged entities later filed. Wording is limited to "no filing on record at the FAC as of date X". No USAspending-based inference of who "should" have filed.

## 2. Sweep for existing solutions

### (a) Government systems

| Name / URL | What it does | Last activity | Covers | Leaves open | Status |
|---|---|---|---|---|---|
| FAC Analytics, https://www.fac.gov/analytics/ and user guide https://www.fac.gov/analytics/user-guide/ | Public Metabase dashboards: Data Explorer, Data Crosswalk (UEI/EIN history), Findings, **Repeat Findings** (discovery view plus a "FAC Repeat Findings Tracker" that reconstructs finding chains across years by Report ID, UEI or EIN, with chain status and missing-prior-finding flag), Passthrough & Subrecipient Findings, Text Search (findings, corrective action plans), Oversight Summaries, Yearly Trends, State Graphs; CSV/Excel export | Dashboard issues closed June to August 2026 in GSA-TTS/FAC; repo pushed 2026-12-18 | Most of idea (a): chains, severity and questioned-cost filters, identifier crosswalk, export | Join to new awards; subject taxonomy; any non-filer view | [OPENED]; dashboard loaded in a browser with no sign-in |
| GSA draft "Late/Missing Filers" dashboard, GSA-TTS/FAC issues #5153 (2025-07-30) and #5139 | Draft list of prior submitters with no 2024 submission; #5139 says it "can't know for certain if we are expecting one" | Spike closed 2026-03-17; not among the public dashboards | The wedge, internally | Not public; not on the FY2027 roadmap image (https://www.fac.gov/updates/) | [OPENED] |
| HHS AERO (Audit Enforcement and Risk Oversight), https://www.hhs.gov/press-room/asfr-aero-audit-enforcement-risk-oversight-initiative.html | Department-wide initiative; AI tools review five years of single-audit data for all 50 states; letter to all governors and treasurers; HHS said hundreds of grantees had failed to submit required audits, some two years overdue; possible withholding of payments | Launched 2026-05-21 | Both halves, for HHS money, with enforcement power | Internal; no public list or method; HHS only | hhs.gov returned 403 to curl. Content VERIFIED via https://www.afslaw.com/perspectives/investigations-blog/hhs-using-ai-address-ongoing-audit-noncompliance and https://www.healthcaredive.com/news/hhs-ai-fraud-state-aero/820989/ [both OPENED] |
| OMB government-wide strategy and non-filer method (GAO-24-106173 recs) | Not built | Scout notes report the recommendations Open as of February 2026 | Nothing | Everything | gao.gov returned 403; NOT re-opened by me |
| HUD OIG quarterly single-audit oversight summaries, https://hudoig.gov/sites/default/files/2026-07/2026-sa-0001_508.pdf | Desk reviews; 23 of 51 reporting packages had quality, data or timeliness deficiencies | 2026-07-16 | Per-agency quality review | Not a tool | [OPENED] |
| California State Controller status report, https://www.sco.ca.gov/Files-AUD/03-16-2026_SA_FY25.pdf | Lists local governments with a missing single-audit reporting package, due date and delinquent flag | 2026-03-16 | The wedge, for one state's local governments | Other states | [OPENED] |
| Alaska delinquent audits list; HHS "Delinquent Audit Reports" page | State and agency delinquent lists | n/a | Same, narrower | n/a | [SEARCH-RESULT ONLY]; alaska.gov and hhs.gov returned 403 |

### (b) Commercial products

| Name / URL | What it does | Last activity | Covers | Leaves open | Status |
|---|---|---|---|---|---|
| FAC Explorer (ProcurementExpress), https://fac.procurementexpress.com/ | Free browse of audits, findings (filters: severity, repeat, 18 finding types, CFR section), corrective action plans, auditors, awards, debarment checks, organization pages; login-gated "Segments" and "Contacts"; states 185,637 audits, 78,541 organizations, 336,443 findings analysed | CFR analysis "Last updated: 2026-12-18"; blog to 2026-06-18 | Lookup, classification, repeat filter | Chains, non-filers | [OPENED] |
| RootLogic "Entity Risk Review", https://www.rootlogic.ai/use-cases/entity-risk-review | AI recipient and subrecipient risk review for federal grant-makers using audit, SAM.gov and other signals | Live page | Agency-side risk scoring | Sold to agencies; not public | [OPENED] |
| SARC, singleaudit.org program pages | AI summaries of findings per Assistance Listing "to help with your risk assessment" | n/a | Program-level summaries | Entity chains, non-filers | [SEARCH-RESULT ONLY]; 403 |
| HigherGov, https://www.highergov.com/ | Market intelligence on contracts and grants; no single-audit feature on the home page | Live | Little | n/a | [OPENED] home page only |
| GovSpend, Euna/eCivis, AmpliFund, Thompson Grants | Not checked | n/a | Unknown | n/a | NOT CHECKED |

### (c) Open-source and (e) independent developers

GitHub code search for "api.fac.gov" returned 120 hits. Repositories opened (READMEs), all with 0 or 1 stars:

| Repository | What it does | Last push |
|---|---|---|
| RichieSater/FederalGrantAssuranceLedger | Repeat chains (states 25,841 chains, 1,188 spanning five or more audit years), corrective action plans, later USAspending obligations; reports exact UEI matching resolved 1,140 of 2,967 recipients; treats absence from FAC as "a coverage result", not noncompliance | 2026-08-27 |
| chandlerbrown4/single-audit | Traces repeat findings; AI skill plus offline CLI | 2026-12-15 |
| fiscalpatriots/cap-repeat-findings | Links 45,019 corrective action plans to next-year audits; reports a 31.9 percent recorded repeat rate | 2026-10-24 |
| Excelsior-Argos/federal-grant-risk-screen | Virginia subrecipient risk screen: audit on file and on time, findings, fills state risk forms | 2026-11-04 |
| scottlabbe/fac-medicaid-findings | Rebuilds and extends GAO-23-105881 Medicaid single-audit figures | 2026-12-10 |
| yashgix/auditspan, swapnita1205/GrantShield, egeria-corporation/precedent, pipeworx-io/mcp-fac, AI4RA/mcp-servers, jadudm/fac-archive | Extraction checks, hackathon risk agent, award-history finder, MCP wrappers, archive | 2025 to 2026 |
| GSA-TTS/FAC, GSA-TTS/fac-api-examples | The FAC itself and official API examples | 2026-12-18, 2026-10-16 |

INFERENCE: at least six independent 2026 projects rebuild the repeat-finding half; none shows adoption. The dataset is a magnet for portfolio projects, so novelty is low.

### (d) Academic

| Item | Status |
|---|---|
| "Pandemic Relief Programs and Single Audit Findings ... 2020-2024" (SSRN, 2026, doi 10.2139/ssrn.7707658) | Crossref record [SEARCH-RESULT ONLY] |
| "Audit Committees and Internal Control Quality: Evidence from Nonprofit Hospitals Subject to the Single Audit Act" (2012, doi 10.1111/j.1099-1123.2012.00448.x) | Crossref record [SEARCH-RESULT ONLY] |
| Older accounting literature on nonprofit single-audit findings and timeliness | From memory, NOT VERIFIED; OpenAlex refused all queries (shared free budget exhausted) |

### (f) Nonprofits and journalism

| Item | Status |
|---|---|
| ProPublica Nonprofit Explorer: organization pages show FAC audits and flag findings such as a material weakness, for nonprofits, fiscal 2015 and later | [SEARCH-RESULT ONLY]; projects.propublica.org returned 403. Coverage of governments NOT VERIFIED |
| Big Local News "irenatfh/fac" (2019) | Dormant; README missing (404) |
| CBIZ trade analysis of FAC submission trends | [SEARCH-RESULT ONLY] |
| Investigative series built on FAC non-filer analysis | None found in two searches |

### (g) Non-U.S.

| Item | Status |
|---|---|
| Mexico ASF "Sistema Público de Consulta de Auditorías" (asfdatos.gob.mx, now redirecting to datos.asf.gob.mx): public statistics on audits, findings, actions and their status by audited entity; updated 2026-11-03 per search snippet | Redirect page [OPENED]; content [SEARCH-RESULT ONLY] (Spanish search) |
| Brazil CGU e-Aud and Central de Painéis; TCU open data | Central de Painéis [OPENED], needs JavaScript; no municipal repeat-finding tracker confirmed (Portuguese search) |
| UK local audit backlog: gov.uk publications to 2026-11-30 ("Overhauling the local audit system: from strategy to delivery") | gov.uk search API [OPENED]; documents not read |

## 3. Why has nobody done this?

- **Someone has.** The repeat-finding half was shipped by GSA in 2026 and credited by GAO: GAO-27-108450 (2026-11-10) says GSA "recently developed a dashboard" that lets users explore FAC data and download results (https://files.gao.gov/reports/GAO-27-108450/index.html [OPENED]).
- **No data for "never filed".** The trigger is expenditures across all direct and pass-through sources; no public dataset holds that. GSA's own team wrote that it cannot know whether a filing is expected (issue #5139).
- **Accusation risk.** The one project that touched it (FederalGrantAssuranceLedger) explicitly declined to treat absence as noncompliance.
- **No users for an outsider version.** Bodies that can act (HHS, OIGs, states) hold payment data an outsider lacks. INFERENCE.
- **Dead predecessors.** 18F FAC-Distiller (scout note, not re-opened) and the 2019 Big Local News repository are dormant.

## 4. Data reality (what I actually opened)

| Source | Result |
|---|---|
| https://www.fac.gov/data/ | 200. States the data is "free to use and in the public domain". Search covers 2016 to present; historic files 1998 to 2015 |
| https://www.fac.gov/robots.txt | 200; "Disallow:" empty (all allowed) |
| https://api.fac.gov (DEMO_KEY) | **429 OVER_RATE_LIMIT**, limit 10, retry-after 77,380 seconds. No live FAC query was possible today. A free api.data.gov key (email sign-up) is required for real work; I did not create one |
| https://www.fac.gov/api/terms/ | 200. Tribes and tribal organizations may suppress findings, SEFA notes and corrective action plans for fiscal periods ending 2019 or later |
| Bulk CSVs at app.fac.gov/dissemination/public-data/gsa/... | HEAD: full files return 302; audit-year file names I tried return 404. https://app.fac.gov/robots.txt is "Disallow: /", so I made no further requests there. Access limitation for automated bulk download |
| USAspending API, /api/v2/search/spending_by_category/recipient/ | 200, no key. Probe (10 requests): fiscal 2024 grant obligations (award types 02 to 05) reach $1,000,000 at about recipient row 17,800 |
| Third-party FAC extract, scottlabbe/fac-medicaid-findings CSV (355,684 bytes) | 1,663 Medicaid findings in statewide audits, 2019 to 2024, 270 reports, latest FAC acceptance 2026-09-18 |

Small tests:

1. **Repeat findings are visible.** In the Medicaid extract, audit year 2024 has 235 findings; 156 are marked repeat (66 percent), 54 are both repeat and material weakness, 112 repeated in two or more prior years; the longest chain runs nine consecutive audits. (Third-party derivation from FAC, computed by my script.)
2. **The non-filer join is weak.** About 17,800 recipient rows had at least $1 million in fiscal 2024 prime grant obligations, while FAC receives far more audits per year (FederalGrantAssuranceLedger states 47,668 submissions accepted in federal fiscal 2025; the FAC Yearly Trends chart shows roughly 37,000 to 41,000 per audit year, approximate reading). INFERENCE: more than half of actual filers are not visible as $1 million prime grantees in a given year (pass-through funds, loans, multi-year spending), so an obligation-based "expected filer" model sees mainly large prime grantees, which an awarding agency can already check itself.

Unresolved inconsistency: scout notes report about 140,101 rows in /general and FAC Explorer reports 185,637 audits; neither squares with 40,000-plus filings a year since 2016. I could not query the API to settle it.

## 5. Legal, terms-of-use and ethical risks

- Licence: public domain (VERIFIED, fac.gov/data). Tribal suppression must be respected.
- Personal data: FAC records include auditor and auditee contact names and emails (FAC Analytics lists "Auditor Email" as a result column). Do not republish contact fields. FAC Explorer's "Contacts" feature shows the lead-generation misuse.
- Accusation risk (high for "never filed"): obligations are not expenditures; for-profits are outside Subpart F; fiscal years differ; entities merge or change UEI; disaster extensions exist (FAC update 2025-03-25); the threshold rose to $1 million for fiscal years beginning on or after 2024-10-01 (VERIFIED, HUD OIG 2026-SA-0001), so many small filers legitimately stop filing from 2026.
- Misuse: HHS has said noncompliance may lead to withheld payments, suspension or debarment, and Healthcare Dive reports critics saying enforcement disproportionately targets Democratic-led states. A public ranking of named entities could feed that. A repeat finding is not evidence of misconduct.

## 6. Demand reality and first five users

- Stated need: state grant officials told GAO they want automation of risk assessment, data analytics and shared tools; "not ensuring subrecipients undergo required single audits" is a common state deficiency (GAO-27-108450, VERIFIED). GAO then points to the GSA dashboard as a response.
- Evidence that anyone would adopt an unaffiliated developer's tool: none found. Six-plus hobby tools have 0 stars and no visible users.
- First five users for the wedge (INFERENCE, none confirmed): a state single-audit coordinator in a state without a public delinquent list; a pass-through monitor at a state education or health agency; a cognizant-agency audit liaison (fac.gov publishes 2026 agency contacts); an OIG single-audit desk-review analyst; a local-government reporter.
- What they do today: FAC search or FAC Analytics one entity at a time; state lists (California, Alaska); HHS AERO internally.

## 7. Still unresolved in December 2026?

- Repeat-finding analysis: largely resolved as a tooling problem (FAC Analytics; HHS AERO). The OMB government-wide strategy remains a policy gap, not a software gap (status per scout notes; not re-opened).
- Non-filers: unresolved government-wide. GSA's FY2027 roadmap image (opened) lists resubmission, data-reliability indicators, award references, PDF versus SF-SAC difference flags, email notifications; nothing on non-filers. HHS acts on its own funds. No OMB, Treasury or COFFA plan found.

## 8. Solo feasibility and cost

- Wedge: 6 to 8 weeks at 10 to 15 hours a week; under $20 a month. Risks: identifier changes (GSA's Data Crosswalk already handles them), threshold change noise, tribal suppression, bulk access (API paging with a registered key).
- Idea as framed: 3 to 4 months, but it duplicates fac.gov.

## 9. Recognition and the strongest substantiable headline

- Prior coverage: HHS AERO was covered by Healthcare Dive, Becker's and law-firm alerts in May 2026; the national "hundreds have not filed" headline already belongs to HHS.
- Substantiable today: "Two-thirds of 2024 Medicaid single-audit findings against states were repeats" (already published by a hobby replication of GAO's method).
- For the wedge: "N entities that reported more than $X in federal spending three years running have no audit on file M months past the deadline". N not established; local or trade press at best.

## 10. Verdict and reasoning

WOUNDED. Kill conditions that hold for the idea as framed: (1) a maintained free tool from the responsible body does most of the core job for the same users (FAC Analytics Repeat Findings Tracker, Findings, Text Search, Passthrough); (2) the data needed to identify "never-filed" entities is not available to an outsider, and the output would be an accusation resting on obligations data; (3) HHS shipped an internal fix for both halves in May 2026. The lapsed-filer wedge avoids these: no public national version exists, it needs only public-domain FAC data, and its claims are factual statements about the record. It is weak: low sophistication, GSA has an unpublished draft of the same query, and the actors with enforcement power already have better data. I would not rank it above ideas with a real gap.

## 11. Re-scored rubric (the wedge)

| Criterion | Score | Reason |
|---|---|---|
| impact | 3 | Useful to state monitors and local reporters; enforcement bodies already have better data |
| gap | 3 | No public national list; state lists, HHS internal work and a GSA draft exist |
| recognition | 3 | Local and trade press; national angle taken by HHS |
| adoption | 3 | No permission needed, but no evidence of pull toward an outsider's tool |
| sophistication | 2 | Anti-join over filing history plus identifier resolution and a backtest |
| feasibility | 5 | Weeks, under $20 a month |

## 12. What was not checked

- Any live FAC API query (DEMO_KEY exhausted); wedge counts are unmeasured.
- GAO-24-106173 status table, hhs.gov, propublica.org, singleaudit.org, alaska.gov, pandemicoversight.gov, oversight.gov HTML pages, oig.ed.gov (all refused curl; not retried by other means). Internet Archive was offline.
- PRAC's 2026 status; Treasury OIG and GAO-25-106741 on tribal non-submitters (search result only).
- GovSpend, Euna/eCivis, AmpliFund, Thompson Grants, Candid, AICPA GAQC, Truth in Accounting.
- Whether FAC Analytics chains are accurate (I read the guide and loaded the dashboard; I did not run a chain query).
- OpenAlex and Semantic Scholar (refused or empty).

## 13. Search log

- **WebSearch (7 of 7, none refused):** (1) ProPublica Nonprofit Explorer single audits FAC findings governments; (2) single audit "did not submit" / "non-filers" / "delinquent" FAC OMB GSA method 2026; (3) OIG audit single audit recipients "did not submit" HHS OIG Treasury OIG; (4) HHS AERO launch date AI single audit governors; (5) analysis of FAC data late/overdue/missing audits newsroom, Reason, Truth in Accounting; (6) 2026 OMB/Treasury/COFFA plan non-filers, Do Not Pay, PRAC; (7) "single audit" overdue/delinquent list tracker dashboard state auditor newspaper 2026.
- **Firecrawl search (4 of 4):** HHS ASFR AERO initiative; subrecipient risk assessment software using FAC data; Portuguese (BR): "painel monitoramento recomendações auditoria CGU municípios achados recorrentes dados abertos transferências federais"; Spanish (MX): "ASF sistema público de consulta de auditorías observaciones recurrentes entidades fiscalizadas datos abiertos seguimiento".
- **GitHub (11 searches):** repositories: "federal audit clearinghouse", "single audit findings", "fac.gov api", "single audit FAC dashboard", non-filer/late audits query, "single audit" usaspending; code: "api.fac.gov"; issues in GSA-TTS/FAC: non-filer, dashboard, repeat/prior finding, late/delinquent.
- **Hacker News (2):** "Federal Audit Clearinghouse", "single audit findings": nothing relevant.
- **Scholarly:** OpenAlex 4 queries, all refused (rate limit); Crossref 3; Semantic Scholar 1 (empty).
- **Other APIs:** Federal Register (3 documents in 2026, including a 2026-01-15 FAC information-collection notice); gov.uk search; USAspending (10 probe requests).
- **Refusals recorded:** propublica.org 403; gao.gov 403; hhs.gov 403; oversight.gov and oig.ed.gov 406; polsinelli.com 403; singleaudit.org 403; alaska.gov 403; pandemicoversight.gov 403; api.fac.gov 429; app.fac.gov robots.txt Disallow: /; OpenAlex budget exhausted; Internet Archive offline.
