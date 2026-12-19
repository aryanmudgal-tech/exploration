# K26: Automated monitor of silent changes in federal statistical and health data releases

**Verdict: WOUNDED (confidence: medium), close to KILLED.** The broad idea is already being built by a funded, staffed team that also owns the audience (Harvard Library Innovation Lab's Public Data Project in a formal partnership with dataindex.us since October 2025, with the diff engine "Binoc" shipped as open source), and the "survey vital signs" leg was published by the American Statistical Association in November 2026; what is left is a narrow, low-sophistication wedge: a live, human-reviewed "declared cadence versus actual update" ledger for federal health open-data portals.

Research date: 2026-12-18. Labels: VERIFIED = opened today (URL given); INFERENCE = reasoned from verified facts; SPECULATION = guess. Sources marked [OPENED] or [SEARCH-RESULT ONLY].

## 1. The idea as tested (and the surviving wedge)

As framed (D13-01, D13-02, D05-02): (i) scheduled snapshots of several hundred federal release artifacts with structural and semantic diffing, published as a feed of detected losses; (ii) a cross-agency, machine-readable panel of survey response and imputation rates; (iii) a status page for federal health datasets comparing declared cadence with actual updates, plus schema and value diffs.

What happened to each leg:

- (i) Diff engine and feed: overtaken. Binoc does format-aware dataset diffing and changelog generation, is MIT-licensed, and its stated design objective is to detect and interpret changes to federal statistical datasets (section 2c). No hosted public feed exists yet, but the team building it is the natural owner.
- (ii) Response rates: overtaken for unit response rates. ASA publishes and says it will maintain an open spreadsheet covering 10 of 13 statistical agencies (section 2f). Item nonresponse and imputation rates are not in it.
- (iii) Health data status page: no live version found after seven web searches, including one extended search. This is the wedge.

**Surviving wedge (scored in section 11):** a continuously updated, reproducible version of the January 2026 Annals of Internal Medicine audit: for every dataset on data.cdc.gov (and sibling HHS portals) that declares an update frequency, keep a prospective archive of catalog metadata, record each observed update, flag datasets overdue against their own declared schedule, and attach a human-reviewed status ("program ended, metadata stale" versus "unexplained pause" versus "resumed"). Use Binoc for content changelogs rather than writing a diff engine. Publish as open data that dataindex.us, ASA and health reporters can cite. It is a collector, a review queue and a ledger, not hard engineering.

## 2. Sweep for existing solutions

### (a) Government systems

| Name | URL | What it does | Last activity | Covers | Leaves open | Status |
|---|---|---|---|---|---|---|
| BEA "Discontinued or Delayed Statistics: 2024-2026" | https://www.bea.gov/data/discontinued-or-delayed-statistics | Agency's own filterable inventory of discontinued, delayed and "no longer regularly produced" products and tables, with archive links | page live 2026-12-18 | BEA table-level losses are self-reported, so not silent | BEA only | [OPENED] |
| BLS response-rate and CPI imputation pages | https://www.bls.gov/osmr/response-rates/home.htm | BLS survey response rates; CPI imputation tables | per discovery notes, Dec 2026 | BLS only | Returned HTTP 403 to my scripted request today | [REFUSED 403] |
| BLS revised release dates after funding lapse | https://www.bls.gov/bls/2025-lapse-revised-release-dates.htm | Agency notice of rescheduled releases | 2026 | Delay notices | Not a ledger | [SEARCH-RESULT ONLY] |
| NCHS 2026 schedule of products | https://www.cdc.gov/nchs/pressroom/calendar/2026_schedule.htm | Dated release calendar | HTTP 200 today | Planned dates to compare against | No adherence record | [OPENED, status only] |
| data.cdc.gov catalog metadata | https://data.cdc.gov/api/views/{id}.json | Declared "Update Frequency" and rowsUpdatedAt per dataset; 18 datasets carry the label "No longer updated (dataset archived)" | live | Raw input; partial self-labelling | No status notices for pauses | [OPENED] |
| ALFRED (St. Louis Fed) | https://alfred.stlouisfed.org/ | Vintage values of economic series | HTTP 200 today | Value revisions for macro series | Not disappearance of detail | [OPENED, home page only] |
| data.gouv.fr "hydra" (France) | https://github.com/datagouv/hydra | Government-run crawler that checks catalog resources for changes | pushed 2026-12-18 | Non-U.S. proof that a portal operator can do this itself | France only | [OPENED via GitHub API] |

No U.S. mandate, funded programme or dated agency plan for a cross-agency change log was found. HHS's public response to the Annals audit, as quoted in press summaries, was that schedule changes reflect routine data-management decisions [SEARCH-RESULT ONLY].

### (b) Commercial products

| Name | URL | What it does | Status |
|---|---|---|---|
| Haver Analytics, Macrobond | https://www.haver.com/ , https://www.macrobond.com/ | Paid macro databases; by reputation they flag discontinued series for subscribers | Home pages return 200; product behaviour NOT verified [SPECULATION on features] |
| Socrata/Tyler platform | https://api.us.socrata.com/api/catalog/v1 | Exposes last-updated metadata for every hosted portal | [OPENED] raw input, not a monitor |

Empty for a public, affordable monitor of federal data changes.

### (c) Open-source projects

| Name | URL | What it does | Last activity | Covers | Leaves open | Status |
|---|---|---|---|---|---|---|
| Binoc (Harvard Library Innovation Lab) | https://github.com/harvard-lil/binoc | "The missing changelog for datasets": format-aware diff of dataset snapshots (CSV, JSON, archives, SQLite, Excel and statistical formats via plugins), machine-readable changeset plus human changelog, significance classification | v0.3.0 on 2026-11-06; pushed 2026-12-18; 13 stars; 293 commits by the lead author | The engineering core of leg (i) | It is a CLI and library, not a hosted feed; README says "collaborative design phase" | [OPENED] repo, docs, README |
| LIL skills-hub "Dataset Monitoring" group | https://github.com/harvard-lil/skills-hub | Draft agent skill that classifies Binoc diffs by severity; stated objective "Detect and interpret changes to federal statistical datasets" | pushed 2026-12-04 | The "semantic interpretation" layer of leg (i) | Draft | [OPENED] |
| EDGI web-monitoring | https://github.com/edgi-govdata-archiving/web-monitoring-db | Page-change tracking and analyst task sheets for federal environmental sites | pushed 2026-12-07 to 12-16 | Web pages | Not datasets; tracker page returned 403 to me | [OPENED via GitHub API] |
| Klaxon | recommended in the AHCJ article | Page-change alerts for reporters | n/a | Single pages | No dataset semantics | [SEEN in AHCJ article] |

### (d) Academic

| Work | URL | Finding | Status |
|---|---|---|---|
| "Unexplained Pauses in CDC Surveillance" (Annals of Internal Medicine, 2026-01-26) | https://doi.org/10.7326/annals-25-04022 | Manual audit; 38 of 82 frequently updated CDC databases paused; method = stated schedule plus 30-day grace period | Crossref record [OPENED]; figures from press summaries [SEARCH-RESULT ONLY] |
| "Data manipulation within the US Federal Government" (The Lancet, 2025-07-03) | https://doi.org/10.1016/S0140-6736(25)01249-8 | Per LIL's summary: 114 federal datasets edited Jan-Mar 2025, 106 swapping "gender" for "sex" | Crossref record [OPENED]; content via LIL docs [OPENED] |
| Binoc research note "Revision-prone datasets: a cross-field catalog" | https://harvard-lil.github.io/binoc/core-developers/research/revision-prone-datasets/ | About 110 datasets surveyed in June 2026, with the revision-versus-vintage distinction | [OPENED] |
| LIL "agentic assessment tool" | https://lil.law.harvard.edu/blog/2026/10/14/announcing-the-publication-of-an-agentic-assessment-tool/ | AI agents scored 47 datasets against dataindex.us ratings; best model matched 55% of categories; $0.17 to $2.33 per dataset | [OPENED] |
| Marcum, "Challenges with using the Federal Data Catalog in monitoring open government data" | title seen in a search snippet | Not located | [SEARCH-RESULT ONLY] |

### (e) Independent developers

| Name | URL | What it does | Last activity | Status |
|---|---|---|---|---|
| "Tracking Census Dataset Changes" | https://www.hrecht.com/census-api-datasets/ | Daily automated check of 1,808 Census API endpoints; reports 126 added and 25 removed since July 2025; posts to Bluesky | "Last checked: Dec 18, 2026"; repo pushed 2026-12-18, 16 stars | [OPENED] |
| portolan-mirrors/us-federal-data | https://github.com/portolan-mirrors/us-federal-data | Cloud-native mirrors of BLS, BEA, EIA, CDC and other datasets | pushed 2026-12-13 | [OPENED via GitHub API] |
| PopHIVE/Ingest, jtouley/health-data-registry and others | GitHub code search for rowsUpdatedAt | Pipelines that read CDC freshness metadata for their own ingestion | 2026 | [SEARCH-RESULT ONLY] |

### (f) Nonprofits and newsrooms

| Name | URL | What it does | Last activity | Covers | Leaves open | Status |
|---|---|---|---|---|---|---|
| dataindex.us (Federation of American Scientists) | https://dataindex.us/ | Terminations Tracker (375 entries, CSV download), Data Checkup (120 collections, six risk dimensions), ICR change requests, weekly newsletters | Tracker "Last updated: October 5, 2026"; checkups dated June to November 2026 | The curated ledger and the audience (Guardian, FedScoop, AHCJ coverage) | Hand-curated; no automated release diffs or cadence checks visible. Home page HTML contains a commented-out "New Data Releases" section about tracking releases and planned release dates | [OPENED] |
| LIL Public Data Project | https://lil.law.harvard.edu/our-work/public-data-project/ | "Producing open-source data monitoring tools that monitor changes and assess risks at scale"; funded by MacArthur Foundation and Rockefeller Brothers Fund; named staff of about six; advisory board includes EDGI, Data Rescue Project and Internet Archive people | blog posts 2026-06-02, 07-07, 10-14, 12-11 | The automated toolkit, in partnership with dataindex.us since October 2025 | No hosted monitor or date announced | [OPENED] |
| ASA "Nation's Data at Risk" monitoring | https://www.amstat.org/the-nations-data-at-risk-year-two-ongoing-monitoring | Volunteer and form-based monitoring of program and product changes | 2026 | Expert interpretation | Manual | [OPENED] |
| ASA Response Rates Online Resource | https://www.amstat.org/policy-and-advocacy/assessing-the-health-of-the-principal-federal-statistical-agencies (public Google Sheet linked there) | Open repository of unit response rates and sources; 10 of 13 agencies; ASA "intends to maintain and expand" it | report dated 2026-11-17; sheet export returned 200 today | Leg (ii) for unit response | Item nonresponse and imputation rates explicitly excluded | [OPENED] report PDF and sheet |
| STAT "real-time change tracker" for data.cdc.gov | https://www.statnews.com/2025/02/14/tracking-cdc-data-changes-trump-executive-order-targets-gender/ | Monitoring since 2025-01-31, full backup, counts of removals and row-level edits | "Last updated: April 9, 2026" | Removals and edits on data.cdc.gov | Not cadence adherence; eight months stale | [OPENED] |
| SHADAC federal health survey release landscape | https://www.shadac.org/news/federal-health-survey-data-releases-landscape-2025 | Annual article on which federal health survey releases arrived | 2025-26 | Health survey releases | Article, not a feed | [OPENED, title only] |
| Data Rescue Project tracker | https://www.datarescueproject.org/data-rescue-tracker/ | Catalog of who has backed up what | post dated 2025-02-12 | Backups | Not change detection | [OPENED] |

### (g) Non-U.S.

| Name | URL | What it does | Status |
|---|---|---|---|
| UK ONS "Survey sample and response tracker" | https://www.ons.gov.uk/economy/economicoutputandproductivity/output/articles/surveysampleandresponsetracker/latest | The statistical office itself publishes a recurring response tracker (edition 2026-05-20) | [OPENED] |
| UK Office for Statistics Regulation | https://osr.statisticsauthority.gov.uk/ | Independent regulator with compliance reviews and a "raise an issue" casework channel | [OPENED] |
| data.gouv.fr hydra (France) | see (a) | Portal-run change crawler | [OPENED via GitHub API] |
| French, German and Spanish searches | Firecrawl, FR/DE/MX | Returned portal home pages and policy documents; no independent change monitor surfaced | [SEARCH-RESULT ONLY] |

INFERENCE: abroad, this job is done by the statistical office or a statutory regulator, not by outsiders.

## 3. Why has nobody done this?

- "Nobody has" is false for most of it: see dataindex.us, Binoc, STAT, the Census API tracker and ASA's spreadsheet. The scouts' gap hypothesis did not survive.
- Too hard to automate meaningfully: VERIFIED. LIL's own catalog stresses that most changes are routine and that comparing "vintages" produces meaningless churn; the FAS methodology post explains why even counting terminations requires judgment (https://fas.org/publication/data-termination-tracker/ [OPENED]). The 337 "data elements removed" entries cite reginfo.gov 682 times: they come from reading form-change paperwork, not from diffing releases.
- Noisy metadata: VERIFIED by my own query (section 4).
- Access friction: VERIFIED. BLS returns 403 to scripted requests, including for robots.txt.
- Dead or stalled predecessors: STAT's tracker has not been updated since April 2026; the Annals audit was one-off.

## 4. Data reality (what I actually opened)

| Source | URL | Result |
|---|---|---|
| Socrata discovery API, data.cdc.gov | https://api.us.socrata.com/api/catalog/v1?domains=data.cdc.gov&only=datasets | 200; 13 MB JSON in two pages; 1,103 datasets; no key |
| Per-dataset metadata | https://data.cdc.gov/api/views/g57i-yx3r.json | 200; rowsUpdatedAt 2025-04-22; "Update Frequency: Weekly"; but "Temporal Applicability: 2019-2020, 2020-2021" |
| data.cdc.gov robots.txt | https://data.cdc.gov/robots.txt | 200; Crawl-delay 1; browse-filter paths disallowed; API paths not listed |
| Wayback CDX for that metadata URL | web.archive.org/cdx | Empty: no historical captures, so cadence history must be collected prospectively |
| healthdata.gov via the same Socrata API | same endpoint, domains=healthdata.gov | 404: not served there |
| BLS web and flat files | bls.gov, download.bls.gov | 403 on every page tried |
| BLS API v2 | https://api.bls.gov/publicAPI/v2/timeseries/data/CUUR0000SA0 | 200 without key; latest CPI-U observation November 2026 |
| Census API index | https://api.census.gov/data.json | 200; 5.3 MB; 1,808 datasets |
| Federal Register API | https://www.federalregister.gov/api/v1/documents.json | 200; 145 notices matched a discontinuation query |
| catalog.data.gov CKAN action API | /api/3/action/package_search | 404 |
| dataindex.us tracker CSV | https://dataindex.us/terminations-tracker/download.csv | 200; 375 rows; content CC BY-SA 4.0 per footer; robots.txt asks for crawl-delay 2 |

**Small query on real data (2026-12-18).** Of 1,103 data.cdc.gov datasets, 781 declare no update frequency. 112 declare a daily-to-monthly cadence. Of those, 64 are current and 48 are overdue by more than three cycles plus 14 days. But 37 of the 48 were last updated before 2025 (for example COVID-19 vaccination series frozen in May 2023), which looks like ended programmes with stale metadata. Only 11 stopped in 2025 or 2026, among them two wastewater datasets last updated 2026-08-07 and several vaccination-coverage series. INFERENCE: the phenomenon is visible, but a naive "overdue" count is mostly false alarms; the value is in the human-reviewed status, which is exactly what the Annals authors did by hand.

## 5. Legal, terms-of-use and ethical risks

- Data are federal public-domain works reached through documented APIs; low legal risk. BLS must not be scraped around its 403.
- No personal data.
- Accusation risk is real: "paused" or "silently changed" reads as an allegation of suppression. HHS has publicly characterised schedule changes as routine. Every flag needs neutral wording ("no update observed since X against a declared weekly schedule"), the evidence, and a reviewed status. An unreviewed automated feed would produce misleading claims at the rate shown in section 4.
- Misuse: inflated counts feeding partisan claims; the FAS post already warns against the "3,000 datasets" figure.

## 6. Demand reality and first five users

Evidence of need: AHCJ tells health reporters to combine dataindex.us with page alerts and manual checking (VERIFIED, https://healthjournalism.org/blog/2026/11/dataindex-us-government-data-tracker/ [OPENED]); the Annals authors called for status notices; ASA asks volunteers to report product changes through a form; LIL's project lead wrote that "Is data changing? ... How can we know?" came up in nearly every conversation (VERIFIED, LIL post of 2026-06-02).

Evidence an outsider's output would be used: Binoc's README invites plugin authors and contributors; dataindex.us publishes a removals inbox; ASA has a public report form. No evidence that any of them would adopt a separate site. INFERENCE: adoption runs through contributing to them, not competing.

First five users of the wedge: (1) dataindex.us Data Checkup curators, for the "Future Data Availability" dimension of health collections; (2) ASA FedStat Health project staff tracking NCHS products; (3) health data reporters (AHCJ members, the STAT data desk that ran the 2025 tracker); (4) the Vanderbilt, UNC and Boston University authors of the Annals audit, for follow-up; (5) state health-access analysts such as SHADAC. Today they check pages by hand or wait for someone to notice.

## 7. Still unresolved in December 2026?

- Automated product-level change feed: not shipped by anyone (VERIFIED absence on dataindex.us and LIL pages today), but under active funded development.
- Cross-agency response rates: largely resolved by ASA on 2026-11-17. Its recommendation that ICSP set posting standards is one month old; no response found (not searched in depth).
- CDC cadence transparency: unresolved. No status notices; my query still finds unexplained 2025-26 stoppages; press reports say some series resumed.

## 8. Solo feasibility and cost

Wedge: 2 to 3 months to a credible public version at 10 to 15 hours a week. Daily catalog snapshot (13 MB), a small database, a review queue for roughly 100 to 150 cadence-declaring datasets, static site. Under $30 a month. Main risks: review workload never ends; metadata semantics shift; BLS-style blocking if extended beyond Socrata portals; being made redundant by a dataindex.us or LIL release.

Original idea: several hundred heterogeneous artifacts with semantic interpretation is not maintainable by one part-time person, and would duplicate Binoc.

## 9. Recognition and the strongest substantiable headline

Prior coverage is heavy: NBC News, NPR, BMJ, 404 Media and others on the Annals audit; the Guardian (2026-08-18) on "nearly 400" datasets deleted or altered; STAT's tracker. The story has been told, by national outlets, using incumbents' data.

Strongest honest headline today: "Of 112 CDC datasets that declare a daily-to-monthly update schedule, 48 are overdue: 11 were last updated in 2025-26 and 37 have been frozen for longer, with no notice saying why." This count is unreviewed: at least one of the 11 (g57i-yx3r) describes itself as covering 2019-2021, so it may be a finished series with stale metadata rather than a pause. It is a follow-up to a published study, not a new story. Trade or health-beat press at best unless a fresh, significant pause is caught first.

## 10. Verdict and reasoning

WOUNDED, close to KILLED. No single kill rule is met cleanly: no hosted automated feed exists today, and the incumbents' fix is funded but not dated. But the idea as framed fails on duplication: the diff engine exists (Binoc), its builders are partnered with the audience owner (dataindex.us), the response-rate panel exists (ASA), Census endpoint tracking exists, BEA self-reports its discontinuations, and national newsrooms have already published the headline findings. The wedge that avoids all of this is real but thin, and its technical depth is low. It would be more useful as a contribution to dataindex.us or Binoc than as a standalone project, which undercuts the visibility goal.

## 11. Re-scored rubric (wedge)

| Criterion | Score | Reason |
|---|---|---|
| impact | 3 | Useful to health reporters and data monitors; does not restore data |
| gap | 3 | No live cadence ledger found, but curated and one-off versions exist and a funded toolkit is coming |
| recognition | 3 | Follow-up to a widely covered study; health trade press |
| adoption | 3 | Usable without permission, but uptake depends on dataindex.us or ASA championing it |
| sophistication | 2 | Collector, metadata archive and review queue; the hard diffing is someone else's tool |
| feasibility | 5 | Two to three months, under $30 a month |

## 12. What was not checked

Haver and Macrobond features (no access); EDGI tracker page and GAO-26-107538 (both 403); BLS pages (403); full text of the Annals and Lancet papers; the Marcum paper; Data Foundation and USAFacts; COPAFS beyond its home page; Eurostat and Statistics Canada; pending bills (GovInfo demo key rate-limited); OpenAlex citation trails (daily budget exhausted); any private roadmap of dataindex.us or LIL; whether healthdata.gov and data.cms.gov expose equivalent cadence metadata; the SSRS user survey.

## 13. Search log

- WebSearch (7 used, 0 refused; last one extended): automated tracker of federal dataset changes; Harvard LIL data.gov archive change tracking; cross-agency response-rate dashboard; CDC paused datasets tracker; Public Data Project toolkit and Binoc launch; BLS/BEA/Census discontinued tables and release delays with Haver, Macrobond, Data Foundation; live staleness monitor for data.cdc.gov and healthdata.gov.
- Firecrawl (4 used): open-source federal dataset change monitors; French (FR); German (DE); Spanish (MX).
- GitHub (15 searches): dataindex federal data; federal data monitor changes; data.cdc.gov monitor/tracker; data.gov archive changes tracker (0 results); socrata staleness monitor (0); git-scraping federal datasets; EDGI web-monitoring; cdc socrata snapshots (0); federal response rates (0); dataset changelog government (0); code: monitor/schedule in Binoc (0); code: rowsUpdatedAt with data.cdc.gov; code: "binoc diff" outside the repo; release schedule tracker (0); cdc datasets paused monitor. Plus direct repository reads of harvard-lil/binoc, skills-hub, hrecht/census-api-datasets, datagouv/hydra, portolan-mirrors, PopHIVE/Ingest.
- Hacker News (8 queries): one relevant hit each for dataindex.us (2026-08-21, 1 point) and the Guardian story (2026-08-18, 24 points).
- Scholarly: OpenAlex 5 queries, all refused (shared daily budget exhausted); Crossref 4; arXiv 1 (nothing); Semantic Scholar 1 (nothing relevant); GovInfo 2 (one empty, one rate-limited).
- Pages and files opened directly: about 35 (dataindex.us x9, LIL x6, Binoc docs x5, ASA x3 plus PDF and sheet, STAT, AHCJ, FAS, BEA, hrecht, Data Rescue Project, ONS, OSR, SHADAC, data-source probes).
