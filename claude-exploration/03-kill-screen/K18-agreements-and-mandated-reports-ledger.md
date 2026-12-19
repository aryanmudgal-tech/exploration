# K18: Ledger of announced versus published U.S. international agreements; mandated reports to Congress

**Verdict: WOUNDED (confidence: medium).** The mandated-reports half is KILLED: an open project already parses the Clerk's list and reconciles it with GPO's collection. The agreements half is covered domain by domain by four well-resourced trackers and the State Department has resumed posting, so only a narrow cross-domain "posting clock and cross-walk" wedge is left.

Research date: 2026-12-18. Labels: VERIFIED = source opened today; INFERENCE = reasoned from verified facts; SPECULATION = guess. [OPENED] / [SEARCH-RESULT ONLY] mark each source.

## 1. The idea as tested (and the surviving wedge)

Two halves were tested separately.

- **Half A (D16-01):** a cross-domain ledger of international deals the United States has announced, matched against what the State Department has posted under the Case-Zablocki Act (1 U.S.C. 112b), with a 120-day clock and texts recovered from counterpart governments.
- **Half B (D10-07):** a ledger of congressionally mandated reports that never arrived, built by parsing the Clerk of the House list and matching it against GPO's Congressionally Mandated Reports (CMR) collection.

**Surviving wedge (Half A only):** a neutral *posting clock and cross-walk*. It would (1) date when each State Department Case Act file and TIAS entry first became publicly visible, using Internet Archive capture records and manual monthly downloads, and report the lag against entry-into-force dates; (2) cross-walk the instruments named in the existing domain trackers against State's lists; (3) link, not duplicate, the domain trackers and counterpart-government texts. It makes no claim that any item is "legally overdue".

## 2. Sweep for existing solutions

### (a) Government systems

| Name | URL | What it does / coverage | Last activity | Covers | Leaves open | Status |
|---|---|---|---|---|---|---|
| State "Case Act Reporting" hub | https://foia.state.gov/FOIALIBRARY/CaseAct2.aspx | Hub for four pages (TIAS texts, agreement legal-authority reports, non-binding instrument texts, their legal-authority reports). Now carries a search form for non-binding instruments (subject, signing date, reporting date, agency, country) and "Browse all 194 Qualifying non-binding Instruments" | "Last modified on: 12/09/2026" | Search across non-binding instruments, which GAO said was missing | No posting dates; no cross-search of binding texts; no list of unposted items | [OPENED] |
| State non-binding instrument texts | https://foia.state.gov/FOIALIBRARY/QNI2.aspx | Monthly zip files, October 2023 to November 2026 (38 files; page states none for November 2025 because of the shutdown) | "Last modified on: 12/04/2026" | Texts State chose to report | Same | [OPENED] |
| State TIAS yearly lists | https://www.state.gov/tias/ , /2026-tias/ | Binding agreement texts by year, 1981 to 2026 | Archive capture 2026-12-09 | Texts posted | Live site refused plain requests (403) | [OPENED via Internet Archive] |
| Federal Register | https://www.federalregister.gov/api/v1/ | DHS published five agreement texts as notices between 2025-07-08 and 2026-03-12 (Honduras, Guatemala, Uganda, Ecuador, Belize) | 2026-03-12 | A second U.S. publication channel for some removal agreements | Not a ledger | [OPENED: API query] |
| USTR agreements pages | https://ustr.gov/trade-topics/presidential-tariff-actions | Texts of reciprocal trade agreements | 2026 | Trade texts | Trade only | [OPENED: HTTP 200; content summarised from search result] |
| GAO-26-108186 | https://files.gao.gov/reports/GAO-26-108186/index.html | One-off audit, October 2023 to March 2025: 311 items, 90 reported late, four webpages, no cross-search; seven recommendations, State concurred with five | 2026-06-23 | Sample-based timeliness | Ends March 2025; not continuous | [OPENED] |
| CRS Legal Sidebar LSB11403 | https://www.everycrsreport.com/reports/LSB11403.html | Analysis of State's Case Act legal-authority reports; updated 2026-09-22; notes the lawsuit and GAO recommendations | 2026-09-22 | Legal analysis for Congress | Not a tracker | [OPENED] |
| GPO CMR collection (Half B) | https://www.govinfo.gov/help/cmr | Submitted reports plus a downloadable table; GPO says more than 1,000 reports from 90 agencies | 2026 | What was filed | What was not filed | [OPENED] |

### (b) Commercial

| Name | URL | Covers | Leaves open | Status |
|---|---|---|---|---|
| Wiley tariff tracker (law firm) | https://www.wiley.law/trump-administration-tariff-tracker | Trade arrangements and their status; page says updated 2026-11-25 per search result | Trade only | [OPENED] |
| Sandler Travis, Baker Botts, KPMG, EY trade-deal lists | various | Trade client alerts | Trade only | [SEARCH-RESULT ONLY] |
| HeinOnline U.S. Treaties and Agreements Library (KAV numbers) | home.heinonline.org | Subscription archive of agreement texts | Paywalled; guessed URL returned 404; coverage of 2025-26 unposted deals unknown | [NOT VERIFIED] |
| Tango / TandemGov (Half B author) | https://tandemgov.com | Company site: government-contracting data API | n/a | [OPENED] |

### (c) Open source

| Name | URL | Covers | Last activity | Status |
|---|---|---|---|---|
| **tandemgov/cmr** (Half B) | https://github.com/tandemgov/cmr | Deterministic extraction of H. Doc. 119-4 into 3,297 mandates; match to about 1,176 GPO packages; statutory-text resolution for 96.2% of citations; overdue list; scoped compliance; audit of 300 mandates | Pushed 2026-09-16; 32 commits; no licence file; 0 stars | [OPENED: README, runbook, commits] |
| globalgov/manytreaties | https://github.com/globalgov/manytreaties | Academic R data on international agreements generally | 2025-10 | Not about Case Act posting [SEARCH-RESULT ONLY] |
| GitHub code search for `FOIALIBRARY/CaseAct2`, `_docs/CaseAct`, `state.gov/tias` | n/a | 0, 0 and 3 irrelevant hits | n/a | INFERENCE: nobody on public GitHub scrapes State's Case Act pages |

### (d) Academic

| Name | URL | Covers | Leaves open | Status |
|---|---|---|---|---|
| Hathaway, Bradley, Goldsmith, "The Failed Transparency Regime for Executive Agreements" | https://www.lawfaremedia.org/article/failed-transparency-regime-executive-agreements | 5,689 Case Act cover memos, 1989 to 2017, obtained by FOIA litigation and hand-coded | Historical; not live | [OPENED] |
| Same authors, "The Rise of Nonbinding International Agreements" (2022) | doi:10.2139/ssrn.4023641 | Empirical study of non-binding instruments | Historical | [SEARCH-RESULT ONLY: Crossref] |
| UC Berkeley Human Rights Center, "The Reading Room" | https://humanrights.berkeley.edu/the-reading-room.html | Searchable, comparable full texts of third-country removal agreements 2025-2026, extracted from PDFs and hand-checked | Removals only | [OPENED] |

### (e) Independent developers

None found for Half A (GitHub repository and code searches, Hacker News searches: no relevant hits). Half B: tandemgov/cmr above is a small-firm project.

### (f) Nonprofits, advocacy and journalism

| Name | URL | What it does | Last activity | Leaves open | Status |
|---|---|---|---|---|---|
| Third Country Deportation Watch (Human Rights First, Refugees International) | https://www.thirdcountrydeportationwatch.org/ | Country pages for removal arrangements with at least 36 countries; links texts; states that texts for Bahamas, Jamaica, Mexico, Moldova, Saint Lucia and Uzbekistan "remain undisclosed" | "As of early December 2026" | Removals only; no clock | [OPENED] |
| **Public Citizen Global Trade Watch, map of critical-minerals instruments** | https://gtwaction.org/map-of-known-critical-minerals-related-instruments-since-2025/ | 27 deals (15 MOUs, 12 frameworks) with a four-level status: text released by U.S.; text public but not from U.S.; U.S. acknowledged, no text; announced only by partner or press, no text | "updated December 2026" | Minerals only | [OPENED] |
| Public Citizen, bilateral health agreement texts | https://www.citizen.org/article/u-s-bilateral-health-agreements-case-act-reporting/ | Table of health MOU texts by source (State Case Act page, FOIA, other); FOIA lawsuit | 2026 | Health only | [OPENED] |
| KFF tracker of America First health MOUs | https://www.kff.org/global-health-policy/kff-tracker-america-first-mou-bilateral-global-health-agreements/ | Per-country MOU data; notes where documents are not public | Updated 2026-12-10 | Health only | [OPENED] |
| CFR, "Tracking Trump's Trade Deals" | https://www.cfr.org/articles/tracking-trumps-trade-deals | Per deal: date announced and date text concluded or released; includes only deals with a written text | 2026 | Trade only | [OPENED] |
| Lawfare and CREW | https://www.lawfaremedia.org/article/why-we-re-suing-the-state-department-over-international-agreements | Plaintiffs in the Case Act suit; complaint names more than a dozen undisclosed items; article asks readers to report agreements they cannot find, via a form | 2026-09 | No public ledger found; Lawfare's project listing returned 403 | [OPENED] |
| Congressional Data Coalition (Half B) | https://congressionaldata.org/wp-content/uploads/2026/07/Evaluating-CMRA-Compliance.pdf | Hosts the TandemGov deck "Who is complying with the CMRA?" and an interview about it | 2026-07 | n/a | [OPENED] |
| IISD Trade and Climate Tracker; FDD foreign policy tracker; Just Security litigation tracker | various | Adjacent trackers | 2026 | Not this job | [SEARCH-RESULT ONLY] |

### (g) Non-U.S. solutions and analogues

| Name | URL | Relevance | Status |
|---|---|---|---|
| Netherlands Treaty Database | https://verdragenbank.overheid.nl/en | Government-run, searchable record of every treaty with dates, parties and text location: the model State lacks | [OPENED] |
| Swiss treaty database | eda.admin.ch (Datenbank Staatsverträge) | Same | [OPENED: HTTP 200 only] |
| UK Treaties Online; Japan MOFA treaty pages | treaties.fcdo.gov.uk; mofa.go.jp | Both returned 403 to a plain request | Access limitation recorded |
| Spanish search | acento.com.do; cnnespanol.cnn.com; dof.gob.mx | A Dominican outlet published the full memorandum on third-country transfers; CNN en Español reported U.S. publication of the Ecuador agreement; Mexico's official gazette surfaced | [SEARCH-RESULT ONLY] VERIFIED only that the route exists in search results |
| French search | legifrance and unrelated pages | Nothing relevant | [SEARCH-RESULT ONLY] |

INFERENCE: the counterpart-publication route is real, and Public Citizen already uses it (it says most public minerals MOUs are "public thanks to the partner country").

## 3. Why has nobody done this?

| Hypothesis | Test | Result |
|---|---|---|
| Somebody has | Sweep above | Half B: yes. Half A: yes per domain (four trackers), no cross-domain ledger found |
| No data | Opened State pages and archive | Data exists but automated access is restricted (section 4) |
| "Announced" cannot be defined neutrally | Read Public Citizen's legend | It can, per item, with four evidence levels. A cross-domain *total* stays definition-dependent |
| Legal judgement needed | CRS LSB11403 | VERIFIED: five categories are exempt from publication (classified, certain military matters, certain foreign-assistance terms, others); the clock runs from entry into force. "Overdue" cannot be asserted from outside |
| The litigants keep their own list | Lawfare article | VERIFIED: Lawfare is collecting reports through a form for the merits phase. SPECULATION: it may publish that list |
| Dead predecessor | Searches | None found |

## 4. Data reality (what was actually opened)

| Source | Result |
|---|---|
| https://www.state.gov/tias/ , /2026-tias/ , /robots.txt | **HTTP 403** to plain curl on every path. Not worked around. |
| https://foia.state.gov/robots.txt | HTTP 200: `User-agent: * / Disallow: /`. Two pages on this host were fetched once before the robots file was read; no further requests were made. **A nightly automated mirror would breach this robots rule.** |
| Internet Archive availability API and CDX | Works. `/2026-tias/` captured 19 times from 2026-06-21 to 2026-12-09; paginated sub-pages (`/page/2/` etc.) are **not** archived |
| Archived `/2026-tias/` | 10 entries per page, format "Country (26-415) – title". Total pages at 10 per page: 2 (2026-06-21), 4 (2026-09-14), 5 (2026-12-09). Archived `/2025-tias/` (2026-10-09): 6 pages. Archived `/2024-tias/` (2026-02-10): 11 pages |
| CDX query `foia.state.gov/_docs/CaseAct/*` | 90 distinct files with a 200 capture (monthly PDFs and zips, 2023-10 to 2026-09; zip sizes 0.3 to 122 MB) |
| GovInfo API with DEMO_KEY | `OVER_RATE_LIMIT` on three attempts; a free personal key would be needed |
| OpenAlex without key | Daily shared budget exhausted; refused |
| www.gao.gov product page; CourtListener docket page; Lawfare project listing | 403 each. Used files.gao.gov (200) and Clearinghouse (200) instead |
| Federal Register API | 200, no key |

Licence: U.S. government works are not subject to copyright in the United States (17 U.S.C. 105); NGO tracker content is copyrighted and should be linked, not copied.

**Small query on real data (script in scratch `scripts/`, input `cdx_caseact.json`).** For each State Case Act file, lag = first Internet Archive capture date minus the report date in the filename. The capture date is an upper bound on the posting date and depends on crawl frequency, so this is indicative only.

| File type | Reports dated before March 2025 | Reports dated March 2025 onward |
|---|---|---|
| Legal-authority reports, binding agreements | n=17, median 93 days, max 208 | n=11, median 209 days, max 313 |
| Legal-authority reports, non-binding instruments | n=17, median 94, max 208 | n=10, median 169.5, max 273 |
| Non-binding instrument text zips | n=17, median 93, max 208 | n=18, median 92, max 222 |

VERIFIED: the four binding-agreement reports dated 2025-03-31 to 2025-06-30 were first captured on 2026-02-07, 222 to 313 days after their report dates. This is consistent with the complaint's statement, quoted by Lawfare, that information was added belatedly in December 2025 and January 2026. INFERENCE: the phenomenon is visible in public data, and the lag for text zips has returned to roughly its earlier level.

## 5. Legal, terms-of-use and ethical risks

- **Access rules:** the robots exclusion on foia.state.gov and the 403 on www.state.gov rule out a scraper under this project's constraints. Lawful routes: manual monthly downloads by a person (about four files a month), Internet Archive records, the Federal Register API.
- **Accusation risk:** labelling an item "overdue" or "illegally withheld" requires knowing entry into force and exemption status. Safe wording is "not found on State's pages as of DATE", following Public Citizen's four evidence levels.
- **Copyright:** the NGO trackers' compilations are their work; link out.
- **Personal data:** none needed. Removal-agreement material touches vulnerable people; a ledger of instruments should not carry individual cases.
- **Misuse:** low. Counterpart-government leaks of texts a partner has not officially released should not be republished without checking provenance.

## 6. Demand reality and first five users

- VERIFIED demand statements: Lawfare asks readers to report agreements they cannot locate (article above). GAO: users "cannot confidently match" items across four pages. Public Citizen: "There is no publicly available central repository of minerals agreements." CRS told Congress it may wish to consider information about announced arrangements (LSB11403).
- Evidence they would use an unaffiliated developer's tool: none found. INFERENCE: each of these organisations already built or commissioned its own tracker, which suggests they prefer to own the list.
- First five users (INFERENCE): (1) Lawfare's general counsel and CREW litigators, for the merits record; (2) Public Citizen Global Trade Watch researchers; (3) Human Rights First / Refugees International tracker editors; (4) Senate Foreign Relations and House Foreign Affairs oversight staff; (5) GAO's International Affairs and Trade team for recommendation follow-up.
- What they do today: read State's pages by hand, file FOIA requests and lawsuits, and collect partner-government texts.
- Half B: the natural users (congressional-modernisation community) already have the TandemGov analysis through the Congressional Data Coalition.

## 7. Still unresolved in December 2026?

- Lawsuit: VERIFIED (Clearinghouse docket, updated 2026-11-16): motion to dismiss largely rejected 2026-08-31; answer filed 2026-09-28; joint proposed briefing schedule 2026-10-14. No merits ruling found.
- GAO recommendations: seven made in June 2026. Current status page not opened (403). INFERENCE: the new search form for non-binding instruments is a partial response to the searchability recommendation.
- State posting: VERIFIED resumed and growing (section 4), but the 2026 binding list held at most 50 entries on 2026-12-09 against 101 to 110 for 2024.
- Named gaps persist: six removal texts undisclosed (TCDW, December 2026); most minerals MOUs without U.S.-released text (Public Citizen, December 2026); two Public Citizen FOIA suits pending.
- Half B: unresolved in substance, but TandemGov's own finding is that "neither official record is ground truth", which undercuts a "missing reports" claim.

## 8. Solo feasibility and cost

Wedge only: about 3 months to a first public version at 10 to 15 hours a week. Stack: static site, a small database, monthly manual intake, Internet Archive CDX queries, PDF text extraction. Under $30 a month. Main risks: (1) access rules force manual intake; (2) TIAS sub-pages are not archived, so per-entry first-seen dates need manual visits; (3) matching instrument names across trackers and languages; (4) the gap may keep shrinking as State catches up or the court rules. The original full ledger (all domains, counterpart texts in many languages) is closer to 6 months plus continuous curation that four funded NGO teams already do.

## 9. Recognition and the strongest substantiable headline

Prior coverage: Bloomberg Government on the lawsuit [OPENED]; Mother Jones, August 2026, on minerals deals [OPENED]; Lawfare (several) [OPENED]; CNN en Español on the Ecuador agreement [SEARCH-RESULT ONLY].

Strongest honest headline for the wedge: "State Department legal-authority reports for agreements from spring 2025 did not appear in public web archives for seven to ten months." It is substantiable but incremental: GAO, Lawfare and Public Citizen have already told the larger story. INFERENCE: trade or legal press, not a national newsroom.

## 10. Verdict and reasoning

**Half B: KILLED (confidence medium-high).** tandemgov/cmr does the core job with more rigour than the scout proposed (deterministic parse to 3,297 mandates, statutory-text resolution, two-pass matching, audited precision), was active in September 2026, and has the target community's attention. Residual gap: no licence and no public browsable site. That is a contribution to their project, not a separate one.

**Half A: WOUNDED (confidence medium).** Kill tests:
- Existing tool doing most of the job: yes within each of the four domains the notes named; no across domains.
- Data availability: lawful, but automated collection from State is barred by robots rules and 403s.
- Accusation risk: avoidable with evidence-level wording.
- Responsible body fixing it: partly shipped (posting resumed, search form live); not a complete, dated fix.
- Would a professional change behaviour: weak evidence; the likely users each maintain their own list.

The coordinator's key question: no think tank publishes a cross-domain announced-versus-published ledger, but Public Citizen, HRF/RI, KFF and CFR together cover the named domains, and "announced" can be defined without editorialising only per item.

## 11. Re-scored rubric (wedge of Half A)

| Criterion | Score | Reason |
|---|---|---|
| Impact | 3 | Useful to an oversight and litigation niche; does not itself change publication |
| Gap | 3 | Domain trackers and State's own search cover most; continuous posting-lag measurement and a cross-walk remain |
| Recognition | 3 | Legal and trade press; the main story has been told |
| Adoption | 3 | Users need no permission, but each already runs its own tracker |
| Sophistication | 2 | Collection, archive-date inference, document matching |
| Feasibility | 4 | About 3 months, under $30 a month, with manual intake |

## 12. What was not checked

- The live State pages beyond one fetch each (robots and 403); the legal-authority report contents; whether those PDFs carry signing and entry-into-force dates.
- GAO's current recommendation status page; the court's August opinion text; the Castro-Keating bill; the Senate minority report.
- HeinOnline and other paid libraries; the Hathaway-Bradley-Goldsmith data files.
- Lawfare's site for an unpublished or newly published list (project listing returned 403).
- Counterpart gazettes themselves (only search results seen); languages other than Spanish and French.
- GovInfo CMR counts today (API rate-limited); GPO's timeliness table; any GAO or CRS review of CMRA compliance.
- Whether TandemGov plans a public site.

## 13. Search log

- **WebSearch (7 of 7, none refused):** (1) tracker unpublished agreements Case-Zablocki 2026; (2) CREW Lawfare v. State ruling; (3) congressionally mandated reports overdue tracker; (4) trade deal tracker with published text; (5) Lawfare v. State summary judgment or posting resumed; (6, extended) tracker of all bilateral deals, minerals, defense, investment, text not released; (7, extended) cross-subject tracker of undisclosed agreements by Lawfare, Brookings, Just Security, CREW.
- **Firecrawl (4 of 4, no scrape):** undisclosed-agreements tracker; Spanish (country MX) third-country agreement texts in official gazettes; French (country FR) same; Case Act scraper or dataset by independents.
- **GitHub (10 searches):** repositories: case-zablocki / case act; "congressionally mandated reports"; TIAS scraper; treaties executive agreements dataset; reports to congress tracker; third-country removal agreements. Code: "state.gov/tias"; "FOIALIBRARY/CaseAct2"; "_docs/CaseAct"; "CDOC-119hdoc4".
- **Hacker News (7):** Case-Zablocki; congressionally mandated reports; secret executive agreements tracker; unpublished State agreements; treaties database; third-country deportation agreements; reports to Congress overdue tracker. One marginal hit (GPO press release, 2024).
- **Scholarly:** OpenAlex x3 (all refused, shared daily budget exhausted); Crossref x1; Semantic Scholar x1; Wikipedia search x1.
- **Other APIs:** Internet Archive availability and CDX (about 12 requests); Federal Register (3); GovInfo (3, all rate-limited).
- **Pages opened:** about 35 (listed in the tables above).
