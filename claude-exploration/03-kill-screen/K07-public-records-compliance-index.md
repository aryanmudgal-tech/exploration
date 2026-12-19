# K07: State and local public-records compliance index and cross-portal search

**Verdict: WOUNDED (confidence: medium).** The idea as framed (harvest every vendor portal, rank agencies on "compliance", search released documents across portals) runs into the vendor's terms of use, agency-controlled visibility of the underlying data, and an indefensible "compliance" label; a narrower observatory built only from officially published request logs and mandated state reports survives, with modest scores.

Research date: 2026-12-18. Labels: VERIFIED = source opened today; INFERENCE = reasoned from verified facts; SPECULATION = untested. [OPENED] / [SEARCH-RESULT ONLY] mark each source.

## 1. The idea as tested, and the surviving wedge

**As framed (D10-01 + D10-02):** harvest NextRequest portals (then GovQA, JustFOIA) through the unauthenticated JSON the portal front end uses, publish agency-level metrics (days to close, share overdue), a cross-portal document search, and an estimate of AI-written requests.

**Surviving wedge:** an open "request-log observatory" restricted to data that governments themselves publish as bulk files or statutory reports: NYC OpenRecords (674,855 rows), Vermont state agencies (33,037), New Orleans (10,419), Chicago per-department logs, Seattle, Pierce County, Texas OAG agency reports, Washington JLARC agency-level dataset (2018 to 2024), Wisconsin DOJ monthly reports. Deliverables: one normalised schema with requester names dropped at ingest; censoring-aware time-to-close and backlog-age statistics (never a "compliance" grade); a census of which governments publish a machine-readable request log at all; and a text-shift study (request length and duplication before and after 2023) that makes no per-request "AI-written" label. No vendor-portal harvesting, no cross-portal document search.

## 2. Sweep for existing solutions

### (a) Government systems

| Name / URL | What it does | Coverage | Last activity | Covers | Leaves open | Status |
|---|---|---|---|---|---|---|
| Washington JLARC public records reporting, https://leg.wa.gov/JLARC/reports/2025/PubRecordsData/default.html | RCW 40.14.026: 15 metrics per agency, Tableau dashboards, Excel (2.9 MB, last-modified 2025-11-05) | 236 agencies reported for 2024 out of 2,319 identified; 483,861 requests; average 24 days to close | 2025 | Agency-level index for one state | Self-reported, unverified, different agencies each year; one state | [OPENED] |
| NYC OpenRecords FOIL Requests, https://data.cityofnewyork.us/d/kegn-anvq | Request-level log: agency, submitted, due, closed, status | 78 agencies, 674,855 rows, weekly | 2026-12-18 | Raw data for the largest U.S. city | No analysis layer; no licence field | [OPENED, queried] |
| Vermont Public Records Requests, https://data.vermont.gov/d/476u-uxxa | State-entity request log with dates, action, exemption | 73 entities, 33,037 rows | 2026-12-15 | Raw data, one state | Exposes a requester column; no analysis | [OPENED, queried] |
| New Orleans Public Records Requests, https://data.nola.gov/d/jsrk-e98x | NextRequest export as open data (CC0) | 10,419 rows | 2026-12-18 | Raw data, one city | Requester-name column populated on nearly every row | [OPENED, queried] |
| Chicago "FOIA Request Log" datasets (about 40), data.cityofchicago.org | Per-department logs: received, due, description | Updates range 2011 to 2026-12 | mixed | Raw data | No closure date; requester name and organisation columns | [OPENED: one dataset] |
| Texas OAG "Open Records Requests", https://data.texas.gov/d/qg9j-uw8s | Agency-month counts by category, costs | 35,983 rows | 2025-09-02 | Volume and cost | No timeliness | [OPENED: metadata] |
| San Diego PRA Performance Dashboard (monthly PDF) | City's own NextRequest-derived closure-time bands: 80% closed within 24 days (7,572 of 9,408, past 12 months) | One city | 2026-01 | Self-benchmark | No comparison | [OPENED] |
| Wisconsin DOJ Office of Open Government monthly/mid-year reports | DOJ's own response times | One agency | 2026 | Self-report | Narrow | [SEARCH-RESULT ONLY] |
| FOIA.gov annual-report data | Federal only | Federal | current | Federal baseline | State and local | [not re-opened; scout checked] |

No national mandate, appropriation or dated plan for state/local statistics was found.

### (b) Commercial

| Name | What it does | Covers | Leaves open | Status |
|---|---|---|---|---|
| CivicPlus NextRequest | Portal software; "more than 1,100 agencies" (blog, 2026-05-28); publishes no benchmark dataset | Holds the data | No public statistics | [OPENED] https://www.civicplus.com/blog/rr/foia-requests-are-up-stay-resilient/ |
| Granicus GovQA "PiPRIndex" and annual Public Records Complexity Benchmark Reports (2021 to 2024) | Anonymised aggregate complexity index from about 500 customers | Aggregate trend | No agency-level or public data | [SEARCH-RESULT ONLY] |
| GovSpend/SmartProcure, Pursuit, Starbridge, NationGraph, PinPoint Analytics | Venture-backed firms that mass-file requests and resell procurement data; MIT Technology Review reports "upwards of $100 million" raised and up to about 10,000 requests a day claimed by one | Paid cross-jurisdiction document search for sales teams | Not free, not for accountability users, no timeliness metrics | [OPENED via article] https://www.technologyreview.com/2026/11/25/1149702/ai-is-straining-americas-open-records-systems/ |

### (c) Open source

| Repo | What | Last push | Covers | Status |
|---|---|---|---|---|
| danem/foiatool | Document downloader for NextRequest/GovQA; needs a portal login | 2024-09 | Tooling only | [OPENED] |
| biglocalnews/clean-scraper | Police files from portals (CLEAN project), 11 stars | 2026-05 | Police records, California | [OPENED: metadata] |
| Carceral-Ecologies/LA_Public_Records | R analysis of a 63,961-row export of the Los Angeles portal | 2026-07 | One city; documents the visibility problem (see section 3) | [OPENED] |
| pjfront/richmond-common, ericdf/berkeley-public-records, kennyjacoby/NextRequest-San-Diego, davidmhorowitz/Lede_Project-2 | Single-city scrapers or archives | 2017 to 2026 | One city each | [OPENED: metadata] |
| datamade/govqa-py | GovQA client library | 2023-07 | Tooling only | [seen in search] |

GitHub code search for the listing endpoint returned 9 and 7 files, all single-city or documentation uses. No multi-portal aggregator.

### (d) Academic

| Work | What | Status |
|---|---|---|
| Cuillier, state compliance from MuckRock requests (e.g. Alabama "10% compliance rate from 2010 to 2018") | State-level compliance rates from MuckRock-filed requests | [OPENED: Brechner post 2025-06-03]; 2019 paper PDF returned 403 |
| NBER w35248 (2026), "Electoral Incentives and Government Transparency" | Uses MuckRock requests filed to many agencies | [OPENED: abstract via OpenAlex] |
| "Agency Perspectives on Online Public Records Request Portals" (J. Civic Information, 2019) | Survey of 54 jurisdictions | [OPENED: abstract] |
| RequestAtlas (CSCW 2025); "Transparency's Trials" (Washington, 2026, 16 interviews) | Requester tooling; qualitative | [OPENED: abstracts] |
| Brechner AI-request analysis (2026-11-02): 223 Department of Education log entries, 130 testable, 39% flagged fully and 11% partly AI-written; "deeper research over the next several months" | The only measurement of D10-02, and its author is continuing | [OPENED] https://brechner.org/2026/11/02/scary-ai-crafted-requests-increasing-poorly-written/ |

No academic dataset of pooled portal logs found (OpenAlex, Zenodo, Harvard Dataverse, Hugging Face).

### (e) Independent developers

| Item | What | Status |
|---|---|---|
| Hugging Face `Writerslogic/onrecord-san-diego-nextrequest-index` (2026-10-29) | Metadata-only index of 701 San Diego requests and 9,790 documents for one investigation; names deliberately excluded | [OPENED] |
| docxology/CA_public_records (Zenodo 10.5281/zenodo.20789899) | Reference registry of California portals and statutes | [OPENED: abstract] |

### (f) Nonprofits and journalism

| Name | What | Covers | Leaves open | Status |
|---|---|---|---|---|
| MuckRock state and agency statistics, muckrock.com/place/ | Live average response days per state (e.g. CA 117, NY 149, VT 52), per-agency average, success rate, fee rate, overdue counts | A 50-state "index" already exists, for requests filed through MuckRock (California: 17,962 filed) | Requester-side sample only; means, not medians; API needs authentication and a contact-bearing user agent | [OPENED via Internet Archive 2026-11-16, 2026-07-13, 2026-08-06; live site returned 403] |
| MuckRock FOIA Log Explorer | 169,486 log entries from 21 agencies, mostly federal | Search of logs | Tiny state/local coverage | [OPENED via Internet Archive 2026-09-14] |
| Press Forward grant (MuckRock, NFOIC, RCFP, Brechner), $1.25M over three years | AI tools for requesters and legal support | Not measurement | No index or dataset named | [OPENED] https://www.nfoic.org/blogs/press-forward-grant/ |
| NFOIC "Portal to Compliance" (2019) | Qualitative review of portals in 50 metros | Context | No data | [SEARCH-RESULT ONLY] |
| Institute for Reforming Government "Agency Sunshine Report" with dashboard (Wisconsin, 2026-08-20) | Audit of state agencies' response times | One state | Local | [OPENED: excerpt, rest paywalled] |
| Washington Coalition for Open Government report; Cascadia Daily News survey of 13 jurisdictions (2026-09-06) | State and regional comparisons from JLARC data and surveys | One state | Local | [SEARCH-RESULT ONLY] |

### (g) Non-U.S. analogues

| Name | What it measures | Status |
|---|---|---|
| Brazil CGU "Painel Lei de Acesso à Informação" and LAI bulk downloads (buscalai.cgu.gov.br, HTTP 200) | Official per-agency average response time and rankings from the central request platform | [SEARCH-RESULT ONLY for the panel; download page OPENED] |
| Scottish Information Commissioner quarterly statistics, https://www.foi.scot/statistics | Every Scottish public authority submits FOI statistics each quarter; dashboard and downloads | [OPENED] |
| mySociety "Public information request monitor", https://research.mysociety.org/sites/foi-monitor/ | Harmonises Cabinet Office and Scottish statistics | [OPENED] |
| FragDenStaat API, https://fragdenstaat.de/api/v1/request/ | 293,459 requests, 42,256 public bodies, fields include due date, resolution date, refusal reason | [OPENED] |
| AsktheEU statistics page (Alaveteli built-in body statistics) | Per-body rankings from platform requests | [OPENED: HTTP 200] |
| WhatDoTheyKnow statistics; Mexico Plataforma Nacional de Transparencia open data | Both returned 403 to an automated request | [REFUSED] |

Non-English searches (Portuguese, German) surfaced only official panels and platform statistics. INFERENCE: abroad, comparable statistics come from mandated reporting or from a requesting platform's own exhaust. Nobody was found deriving an index by harvesting vendor-run agency portals.

## 3. Why has nobody done this?

1. **Vendor terms.** CivicPlus Terms of Use (version dated 2022-09-01, read through a summarising fetch; exact wording should be re-read by a human): bars any "automated system, including ... robots, spiders"; sets a threshold of more than 1,000 pages in 24 hours with stated liquidated damages of $0.25 per page; limits use to "non-commercial, personal purposes"; bars mirroring. VERIFIED (via WebFetch of https://www.civicplus.com/terms-of-use/; direct curl returned 403). The terms do not name NextRequest, so applicability to customer portals is an INFERENCE.
2. **The listing endpoint is undocumented.** Help-centre index (civicplus.help/llms.txt, 182 NextRequest entries) lists no public API article. The documented Requests Report export begins with "sign in". VERIFIED.
3. **Agencies control what is visible.** NextRequest documentation (updated 2026-12-04) describes six visibility levels set per organisation, department or request, plus an embargo that publishes only after closure. VERIFIED, https://www.civicplus.help/nextrequest/docs/request-visibility.md. A public GitHub analysis reports that publicly posted Los Angeles police requests fell from about 250 to 460 a month to single digits from April 2025 while other departments continued (Carceral-Ecologies README; not independently verified). INFERENCE: portal exhaust is a non-random, agency-selected sample; a published ranking gives a poorly ranked agency a one-click way to disappear, which would reduce transparency.
4. **Other vendors are closed.** seattle.govqa.us/robots.txt reads `User-agent: * Disallow: /`. VERIFIED.
5. **Portal discovery.** Certificate-transparency search (crt.sh) shows only 103 distinct nextrequest.com subdomains against 1,100 claimed customers; some portals sit on custom domains (Los Angeles now uses recordsrequest.lacity.org). VERIFIED.
6. **Dead or stalled predecessors.** MuckRock's 2019 state-data features were one-off articles; a Wisconsin state dashboard reportedly stopped updating in 2019 [SEARCH-RESULT ONLY]; NFOIC's 2019 portal study was not repeated.
7. **Funding.** The one large current grant funds requester tools, not measurement. VERIFIED.

## 4. Data reality (what was actually opened)

| Source | HTTP | Size / records | Latest | Terms | Limits |
|---|---|---|---|---|---|
| NYC `kegn-anvq` (Socrata API) | 200 | 674,855 rows | 2026-12-18 | No licence field; official | None met |
| Vermont `476u-uxxa` | 200 | 33,037 | 2026-12-15 | None stated | Requester column; one future-dated row |
| New Orleans `jsrk-e98x` | 200 | 10,419 | 2026-12-18 | CC0 | Requester-name column |
| Chicago `7avf-ek45` (Finance) | 200 | 17,504 | 2026-12-18 | None stated | No close date; names |
| Texas `qg9j-uw8s` | 200 | 35,983 | 2025-09-02 | Public domain | Counts only |
| JLARC Excel | 200 | 2,895,675 bytes | 2025-11-05 | Public | Self-reported |
| NextRequest portal pages (San Francisco, Los Angeles) | 200 | HTML shell only | n/a | robots.txt blocks named SEO bots only | Data loads from an undocumented JSON endpoint, which this review did not call |
| CivicPlus terms, nextrequest.com | 403 to curl | n/a | 2022-09-01 | See section 3 | Refused |
| MuckRock live site and API | 403 (Cloudflare) | n/a | n/a | robots.txt: `ai-train=no`; API needs token and identified user agent, 15 requests a minute | Refused; archive copies used |
| FragDenStaat API | 200 | 293,459 requests | current | Open API | None met |

**Small real-data queries (aggregates only, no names stored):**
- NYC status field: Closed 566,007; Overdue 81,354; In Progress 24,854; Due Soon 1,759; Open 881. Requests with no close date submitted before 2024-12-18: 34,152. Mean days to close for closed requests by submission year: 2019 144; 2021 142; 2023 130; 2024 86; 2025 91 (later years are right-censored, so they understate). Two agencies account for 74,121 of the Overdue rows. VERIFIED from the city's dataset; what "Overdue" means legally was not checked.
- Vermont: 4,000 to 4,900 requests a year, mean 4 to 6 days to close, 2019 to 2026.
- New Orleans: mean days to close ranges from 8 (2016) to 76 (2020); published rows fall from 1,913 (2018) to 221 (2025). INFERENCE: either volume fell or fewer requests are published; the data cannot say which.
- Text shift: share of Vermont request descriptions of 200 words or more was 0.9% to 1.3% in 2019 to 2024, 2.0% in 2025 and 4.5% in 2026; 90th-percentile length rose from 68 to 117 words. New Orleans shows no clear trend. The phenomenon in D10-02 is visible in one log without any AI detector. (Descriptions may be staff summaries; unverified.)

## 5. Legal, terms-of-use and ethical risks

- **Terms of use** (section 3, item 1): the framed idea requires sustained automated access that the vendor's terms prohibit. The wedge avoids it.
- **Hostile timing.** Indiana HB 1360 (signed 2026-03-04; in effect 2026-07-01) allows CAPTCHAs, residency questions and denial of suspected scraping [OPENED: Brechner summary]. California SB 1159 (signed 2026-09-30, effective 2027-01-01) excludes AI systems from "members of the public" and lets agencies use verification tools [OPENED: law-firm summary]. CivicPlus told MIT Technology Review it uses CAPTCHAs and counts more than 20 measures in play. INFERENCE: a public scraper of records portals launched now would be cited by proponents of restrictions.
- **Personal data.** Requester names are published in New Orleans, Vermont and Chicago logs. Drop at ingest; never publish request text verbatim (it can carry names, addresses, case details).
- **Accusation risk.** Days-to-close is not legal compliance (California requires a determination in 10 days, not closure; extensions and requester pauses exist). Any "AI-written" flag on an individual request is an accusation. Use descriptive statistics and aggregate text measures only.
- **Misuse.** Burden statistics can be used to argue for restricting requesters; present volume alongside outcomes.

## 6. Demand reality and first five users

Evidence of stated need: Brechner calls for research and says it plans more (2026-11-02); the Press Forward announcement asserts worsening response times without figures; Wisconsin and Washington groups built their own state dashboards in 2025 to 2026; a city (San Diego) publishes its own monthly performance PDF. No job ad, hearing or letter asking for a national portal-derived index was found. Evidence that these groups adopt an unaffiliated developer's tool: none found.

Plausible first users (INFERENCE): (1) the Brechner FOI Project director, for state comparisons beyond MuckRock data; (2) an NFOIC state-coalition director in Washington or New York; (3) a MuckRock data journalist; (4) a New York City metro data reporter covering FOIL backlogs; (5) legislative staff weighing bot-restriction bills. Today they use MuckRock averages, JLARC tables, hand audits and anecdotes.

## 7. Still unresolved in December 2026?

Yes for a cross-jurisdiction view. Changes since the scout's notes: the AI-request question is now mainstream (MIT Technology Review 2026-11-25; TechCrunch 2026-09-10 [SEARCH-RESULT ONLY]; a FOIA Advisory Committee subcommittee report dated 2026-06-08 [SEARCH-RESULT ONLY]) and the named expert is already extending his study, so a D10-02 product would be a contribution alongside his work, not a first.

## 8. Solo feasibility and cost

Wedge: 8 to 12 open sources through documented APIs; schema mapping; Kaplan-Meier time-to-close with censoring; static site. About 3 to 4 months at 10 to 15 hours a week; under $30 a month. Main risks: thin coverage (roughly ten jurisdictions), inconsistent status vocabularies, and that each source is already individually usable. Framed idea: technically feasible but depends on an undocumented endpoint, manual portal discovery and continued tolerance by the vendor.

## 9. Recognition and the strongest substantiable headline

Prior coverage of the problem: MIT Technology Review (2026-11-25), Poynter (2026-07-09, federal delays), Cascadia Daily News (2026-09-06), Willamette Week (2019, from MuckRock data) [last one SEARCH-RESULT ONLY]. Strongest honest headline from data opened today: "New York City's own open data lists about 81,000 public-records requests as overdue and 34,000 open for more than two years." Whether local outlets have already reported this was not checked.

## 10. Verdict and reasoning

Not KILLED: no maintained tool pools agencies' own request logs across jurisdictions; MuckRock covers only its users' requests; JLARC covers one state. Not SURVIVES: (1) the vendor's terms prohibit the automated access the framed idea depends on, and the endpoint is undocumented; (2) the published subset is chosen by the agency being measured, so a "compliance index" is statistically unsound and could push agencies to hide requests; (3) GovQA portals disallow all crawlers; (4) cross-portal document search is already a funded commercial category and would multiply the terms and privacy exposure; (5) the AI-request measurement is already under way at Brechner. The wedge in section 1 avoids (1) to (4) by using only officially published logs, and reframes (5) as a detector-free text-shift measure.

## 11. Re-scored rubric (wedge)

- impact 3: useful evidence for a professional niche; about ten jurisdictions.
- gap 3: sources are public and individually usable; the pooled, censoring-aware view is missing.
- recognition 3: local or trade press on a city-specific finding.
- adoption 3: usable without permission, but no one has asked for it by name.
- sophistication 2: normalisation plus survival analysis.
- feasibility 4: three to four months, under $30 a month.

## 12. What was not checked

The NextRequest JSON endpoint itself (undocumented; not called); the CivicPlus terms in full text (403; summary only); whether CivicPlus enforces its terms against researchers; whether the Requests Report export works without an account; GovQA and JustFOIA portals beyond one robots.txt; MuckRock's live site and API; Cuillier's papers in full (403); Granicus benchmark reports, IRG report body, WashCOG report (not opened); the texts of Indiana HB 1360 and California SB 1159 (summaries only); prior press on NYC FOIL backlog; state mandates other than Washington; Mexico and WhatDoTheyKnow data (403).

## 13. Search log

**WebSearch (7 run, 0 refused):** (1) state public records compliance ranking response times MuckRock data Cuillier states index 2025 OR 2026; (2) analysis of NextRequest OR GovQA public records portals across cities scraped request logs response times dataset study journalists; (3) AI-generated public records requests flood agencies 2026 study measured share of requests bots legislation CAPTCHA residency; (4) California Public Records Act 2026 bill signed September AI systems not "members of the public" "ordinary human volume" bill number; (5) newsroom analyzed city public records portal data requests "NextRequest" median days overdue investigation 2025 OR 2026; (6) states require agencies to report public records request statistics annually statute data collection ... Oregon Colorado Virginia New Jersey; (7) scorecard OR tracker OR dashboard comparing local governments public records request response times across cities scraped portal data launched 2026 transparency nonprofit.

**Firecrawl (4):** search engine across public records requests released by multiple cities NextRequest GovQA portals aggregated database; (pt, BR) painel Lei de Acesso à Informação tempo médio de resposta pedidos por órgão ranking estados municípios dados abertos; (de, DE) Informationsfreiheit Statistik Behörden Antwortzeiten Ranking FragDenStaat Transparenzranking Bundesländer Kommunen; NextRequest public portal "Run Report" export all requests CSV public users civicplus help.

**GitHub (9 searches; 2 refused by rate limit, 1 retried):** repositories: nextrequest; govqa (refused, then ok); public records requests response time foia state (refused); public records request portal scraper foia (0 results); foia response time; foia scorecard OR "records compliance" OR "foia-stats" state local; muckrock agency statistics response time (0). Code: "nextrequest.com/client/requests" (9 files); "client/requests?page_number" (7 files).

**Hacker News (4):** nextrequest; public records requests response times state; FOIA scraper portal; MuckRock response times states. Nothing relevant.

**Scholarly (OpenAlex, 6 searches plus DOI lookups):** public records request response time state agencies compliance; freedom of information compliance MuckRock data; NextRequest public records; public records requests local government portal request log analysis; AI-generated public records requests; public records requests cities portals requesters who files municipal.

**Dataset catalogues:** Socrata discovery API (public records requests; FOIA request log; open records requests); Hugging Face (public records requests; foia requests; nextrequest); Zenodo; Harvard Dataverse; data.gov CKAN (no usable response); crt.sh (%.nextrequest.com); Internet Archive availability for seven MuckRock and WhatDoTheyKnow URLs.

**Five searches most likely to overturn "no aggregator exists" (all run):** WebSearch 2, 5 and 7; GitHub code search for the listing endpoint; Hugging Face/Zenodo/Dataverse dataset search. None found a multi-portal aggregator.
