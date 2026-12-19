# K23: Linking H-2A/H-2B certifications to violations and debarments, including successor entities

**Verdict: WOUNDED (confidence: medium).** The certification-to-violation join has been published at least four times (2015, 2016, 2021, 2026), the successor-entity finding was published by a newsroom in 2023, and a free live site already covers the H-2B half; what remains is a thin wedge: a maintained, H-2A-only, evidence-linked screen for debarment evasion and repeat violators.

Research date: 2026-12-18. Labels: VERIFIED = source opened today; INFERENCE = reasoned from verified facts; SPECULATION = unverified. [OPENED] / [SEARCH-RESULT ONLY] mark each source.

## 1. The idea as tested (and the surviving wedge)

As framed: entity-resolve employers, agents and labor contractors across OFLC disclosure files, the daily job-order feed, Wage and Hour (WHD) cases and debarment lists; flag violators who keep getting certified and debarred entities that return under new names.

Surviving wedge: **an H-2A-only, quarterly refreshed "debarment and repeat-violator screen"** that (a) uses identifiers DOL itself publishes in the H-2A disclosure file (tax ID, phone, employer address, housing address, agent) to list documented record overlaps between debarred entities and later-certified filers, (b) attaches name-plus-ZIP-linked WHD history to current H-2A labor contractors, and (c) publishes every link with its source rows and neutral wording. H-2B is dropped (already served). The cheapest form of the wedge may be a contribution to an existing open-source project (Visa Employer Watch) rather than a new product.

## 2. Sweep for existing solutions

### (a) Government systems
| Name | URL | What it does | Last activity | Covers | Leaves open | Opened? |
|---|---|---|---|---|---|---|
| OFLC debarment list | https://www.dol.gov/sites/dolgov/files/ETA/oflc/pdfs/Debarment_List.pdf | PDF of debarred H-2A/H-2B/PERM entities: name, type, location, dates, reason | Last-Modified 2026-11-12 | The debarment facts | No tax ID, no address, not machine-readable | OPENED |
| OFLC internal debarment screening | https://files.gao.gov/reports/GAO-25-106389/index.html | VERIFIED: GAO says DOL "developed a standard operating procedure for cross-referencing debarments with DHS data"; GAO-15-154 recommendation to use all employer information on debarred employers to screen new applications is closed as implemented (https://www.gao.gov/products/gao-15-154) | GAO report 2024-11-14 | Internal screening exists | Not public; effectiveness not independently testable except from outside | OPENED |
| 2024 Farmworker Protection Rule (successor debarment procedures) | FR doc 2024-08333 | VERIFIED (GAO fn. 88): revised procedures for applying debarment to successors | Enjoined 2024-08-26 in 17 states (GAO); rescission proposed 2025-07-02 (FR doc 2025-12315) | Would have been the official fix | Not in force; see section 7 | OPENED (GAO, FR API) |
| WHD enforcement data | https://data.dol.gov (old enforcedata.dol.gov redirects) | Case-level data with H-2A/H-2B violation counts, back wages, penalties | Catalog entry "Enforcement", quarterly | Violation side | No tax ID; API key required | OPENED (catalog, user guide) |
| USCIS H-2A Employer Data Hub | https://www.uscis.gov/tools/reports-and-studies/h-2a-employer-data-hub | Petitioner-level approvals FY2015 to FY2026 Q4 | 2026 | Petition side | No violations | OPENED |
| WHD MSPA farm labor contractor lists | https://www.dol.gov/agencies/whd/agriculture/mspa/farm-labor-contractors | Registered and ineligible contractor lists | Page live (HTTP 200) | Contractor licensing | File links not located in page HTML | OPENED (page only) |
| State systems | n/a | State contractor licence lookups | n/a | n/a | NOT CHECKED | no |

### (b) Commercial products
| Name | Notes | Opened? |
|---|---|---|
| Good Jobs First Violation Tracker (free search, paid bulk) | Live site returned HTTP 403 to a plain request; archive copy did not parse. From memory: WHD cases above a penalty threshold with parent matching, no visa certifications. | NOT OPENED (access refused) |
| H-2A filing agents and compliance vendors | No product found that screens contractors against violations; no dedicated search was run (budget). | SPECULATION |

### (c) Open-source projects
| Name | URL | What it does | Last activity | Covers | Leaves open | Opened? |
|---|---|---|---|---|---|---|
| Visa Employer Watch | https://github.com/hartmanjd/visa-employers-watch ; live at https://catgat-h-program.hf.space | Searchable site: H-1B and H-2B filings joined to 370,964 WHD cases, OSHA inspections and all four DOL debarment lists; watchlist, agent rankings, CSV, JSON API, MCP server. README reports a tax-ID benchmark: 3 to 4 percent of name links wrong, about a quarter of true matches missed | Created 2026-10-15, last push 2026-10-20; 0 stars; site returned HTTP 200 today on free hosting | **Most of the H-2B half of K23** | No H-2A filings; no successor detection beyond "same tax ID"; maintenance beyond its first week unknown | OPENED (README, tree, live llms.txt) |
| UHQ-Actual/H2A | https://github.com/UHQ-Actual/H2A | H-2A disclosure flags (wage gaps, state mismatches) plus an H-2A violation-history table from WHD data; static HTML report | Single commit 2026-07-30; 0 stars | H-2A violation history by employer name | Not a certification join by identifier; no debarments; static | OPENED |
| sieger1010/h2a | https://github.com/sieger1010/h2a | Standardised H-2A disclosure data FY2008 to FY2025 Q3 with Tableau views | 2025-10-16 | Clean certification data | No enforcement | OPENED |
| BuzzFeedNews/H-2-certification-data | https://github.com/BuzzFeedNews/H-2-certification-data | Standardised H-2 certifications | 2022-12-08 | Historic data | Dead (inference: newsroom closed) | SEARCH-RESULT ONLY |

### (d) Academic projects
| Name | URL | What it does | Date | Leaves open | Opened? |
|---|---|---|---|---|---|
| Johnson et al., DOL Summer Data Challenge paper | https://www.dol.gov/sites/dolgov/files/OASP/evaluation/pdf/Dartmouth%20College%20-%20Final%20SDC%20Paper.pdf ; code https://github.com/rebeccajohnson88/qss20_s21_proj | Probabilistic match of H-2A certificates FY2014 to FY2021 to WHD cases and legal-aid intake; model predicting investigations. Recommends that DOL "establish a standardized employer ID" | Sept 2021; repo last push 2021-11-10 | One-off; no debarments or successors; no public tool | OPENED |
| Jafari et al., PLOS ONE, doi 10.1371/journal.pone.0302960 | Model of H-2A violation counts; NSF-funded per Crossref | 2024-05-17 | Aggregate modelling | Metadata only (PMC page showed a browser check) |
| EPI farm investigations report | https://www.epi.org/publication/record-low-farm-investigations/ | Aggregate WHD agriculture analysis | n/a | Not employer-level (from memory) | NOT OPENED (403) |

### (e) Independent developers
Covered in (c): Visa Employer Watch, UHQ-Actual/H2A, sieger1010/h2a. Hacker News: two H-2A stories, no tools.

### (f) Nonprofits and newsrooms
| Name | URL | What it does | Date | Leaves open | Opened? |
|---|---|---|---|---|---|
| **Investigate Midwest, "Employers banned from hiring H-2A workers can 'reinvent' themselves to hire again"** | https://investigatemidwest.org/2023/09/14/employers-banned-from-hiring-h-2a-workers-can-reinvent-themselves-to-hire-again/ | VERIFIED: reports that of 33 then-banned businesses, six shared addresses, phone numbers or owners with businesses approved during the bans, and one was approved with its name and location as written on the list. Sources listed: WHISARD and H-2A disclosure data FY2014 to FY2023, plus calls to the businesses | 2023-09-14 | **The successor-entity headline, done by hand once**; no maintained dataset | OPENED |
| BuzzFeed News, "The New American Slavery" and "The Pushovers" | https://github.com/BuzzFeedNews/2015-07-h2-visas-and-enforcement ; https://github.com/BuzzFeedNews/2016-05-H-2-debarments-and-violations | Certification, WHISARD (via FOIA) and debarment joins; e.g. violators certified again | 2015-07, 2016-05 | Dead predecessor | OPENED (READMEs) |
| Centro de los Derechos del Migrante, Contratados | https://contratados.org/ | Worker reviews of employers and recruiters, searchable | Live | Crowd reviews, not enforcement records | OPENED (home page) |
| Texas RioGrande Legal Aid job-postings database | via the Dartmouth course page https://rebeccajohnson88.github.io/qss20/docs/sip_finalproject.html | Scraped H-2A/H-2B postings for advocates; planned WHD/OSHA linkage for seven states | 2021 | Current status not verified | OPENED (course page only) |
| Data Liberation Project, WHISARD FOIA | https://www.data-liberation-project.org/requests/ | Request listed December 2024 | Status not stated | n/a | OPENED (listing) |
| ProPublica "The H-2A Visa Trap" | archived copy | Narrative on one trafficking case, no data tool | 2025-09 | n/a | OPENED (archive copy) |
| Polaris, Farmworker Justice, Cato | n/a | n/a | n/a | NOT CHECKED beyond search snippets (Cato blocked scripted requests) | no |

### (g) Non-U.S. analogues
| Name | URL | What it does | Opened? |
|---|---|---|---|
| Canada, employers found non-compliant | https://www.canada.ca/en/immigration-refugees-citizenship/services/work-canada/employers-non-compliant.html | VERIFIED: machine-readable JSON, 1,601 entries with legal and operating names, address, reason, penalty, eligibility status | OPENED |
| Australia, Prohibited Employer Register and sanctioned sponsors register | https://www.abf.gov.au/about-us/what-we-do/prohibited/prohibited-employer-register | Public ban lists | SEARCH-RESULT ONLY |
| UK seasonal worker scheme, PALM scheme | n/a | Nothing surfaced; palmscheme.gov.au and fairwork.gov.au did not respond | NOT CHECKED |

Non-English searches: Spanish (Mexico) surfaced Contratados, a CDM report and consular warnings, no linkage tool; French (Canada) returned nothing relevant.

## 3. Why has nobody done this?

- "No data": refuted. Everything needed is public (section 4).
- "Nobody tried": refuted. BuzzFeed News (2015 to 2016), a Dartmouth/legal-aid team (2021), Investigate Midwest (2023), and two 2026 hobby repositories all did versions of it. INFERENCE: each was a one-off because the join answers a story or a paper, and nobody funds upkeep.
- "No shared identifier": partly true. WHD records carry no tax ID (VERIFIED from the WHD column list and Visa Employer Watch README); the debarment list has only a name and a town.
- "Legal risk": real. Investigate Midwest phoned each business before publishing; an automated list cannot offer a right of reply.
- "Small universe": VERIFIED. GAO counts 121 H-2A debarments in FY2018 to FY2023; today's list has roughly 45 active H-2A rows. A successor screen yields single-digit leads a year (INFERENCE).

## 4. Data reality (what was actually opened)

| Source | Status and size | Notes |
|---|---|---|
| H-2A disclosure FY2026 Q4, https://www.dol.gov/media/H-2A_Disclosure_Data_FY2026_Q4.xlsx | HTTP 200, 83,790,384 bytes, Last-Modified 2026-11-12 | 24,259 applications, 156 columns, decisions 2025-10-31 to 2026-09-30. Includes employer tax ID (never blank), phone, address, contact-person fields, agent and law firm, housing and worksite addresses. No key. The earlier scout's 403 was not reproduced with a plain request |
| H-2A disclosure FY2025 Q4 | HTTP 200, 80,636,352 bytes | 24,526 applications |
| H-2B disclosure FY2026 Q4 | HTTP 200 (HEAD), 76,982,574 bytes | not downloaded |
| Debarment list PDF | HTTP 200, 232,537 bytes | 41 H-2A rows parsed with dates (about 45 by date count); no identifiers |
| WHD enforcement | enforcedata.dol.gov and the old bulk zip return 301 to data.dol.gov; `apiprod.dol.gov/v4/get/WHD/enforcement` returns **403 without a key** | User guide (dated 2024-08-05): registration and questionnaire required; 10,000 records or 5 MB per request; sharing keys is prohibited. No Internet Archive copy of the old bulk file. I did not register |
| SeasonalJobs feeds, https://seasonaljobs.dol.gov/feeds | HTTP 200 | JSON for job orders and accepted H-2A/H-2B applications, rolling 20 days; "Last Updated: 12/18/2026"; robots.txt allows all but /archive/ |
| dol.gov robots.txt | HTTP 200 | first 40 lines read; no rule against the data file paths |

Small query (scripts in the scratch folder; counts only; names deliberately withheld):
- FY2026: 23,710 certified applications, 435,980 certified positions, 15,453 distinct tax IDs; labor contractors hold 3,848 applications and 192,703 positions (44 percent).
- Noise level for shared-attribute matching: 548 phone numbers and 356 addresses are shared by two or more tax IDs; 207 tax IDs file under two or more names. INFERENCE: shared phone or address alone is weak evidence.
- Joining to a **partial third-party copy** of WHD data (45,383 cases, 1,670 with H-2A violations, from the UHQ-Actual repository): 898 FY2026-certified employers match, by exact cleaned name plus state, an earlier case with H-2A violations; they hold 94,816 certified positions; 133 of them (35,970 positions) had at least $25,000 in H-2A back wages plus penalties. Caveats: name matching errs both ways; a past violation does not make an employer ineligible.
- Debarment list against FY2026 by name: 4 names match. One matches three certified applications in three states other than the listed location (INFERENCE: namesakes, i.e. false positives). One matches certified applications in the same state with decision dates inside the listed debarment window (UNVERIFIED; could be a namesake or a timing artefact; needs manual checking and is not a finding).
- Successor test: only 4 of 41 debarred entities could be located by name plus state in FY2025 to FY2026 filings; for those, **zero** differently named employers certified after the debarment start shared a tax ID, phone, address or housing address. 18 of 41 are locatable in FY2020 to FY2025 by name plus state. The phenomenon was not visible in this cheap test; a fair test needs FY2018 to FY2024 files with full columns.

## 5. Legal, terms-of-use and ethical risks

- Accusation risk is the central problem. "Shares an address with a debarred entity" implies evasion. Investigate Midwest's own article quotes businesses saying they are separate operations at a family address. Defensible framing exists only as "DOL records show the same tax ID / address", with source rows, an explicit "not a finding" label, and a correction channel.
- Personal data: the disclosure files contain contact-person names, emails and phone numbers, and many filers are sole proprietors. A republishing tool should drop contact-person fields.
- WHD API terms prohibit sharing keys; redistribution terms for the data were not found in the guide.
- Misuse: growers could use a watchlist to blacklist contractors on false matches; workers are not identifiable in these files.

## 6. Demand reality and first five users

Stated need: the 2021 academic paper asks DOL for a shared employer ID (VERIFIED); a WHD release of 2021-03-16 warns growers about debarred contractors using "another name or newly-formed company names" (VERIFIED via archive copy); OIG in 2020 asked for data analytics in audit selection and in February 2025 found 33 audits against 29,203 certified applications, 0.1 percent (VERIFIED). No source was found in which anyone asks for an outside tool, and no evidence that these groups would adopt one from an unaffiliated developer.

Plausible first five: (1) Investigate Midwest data reporters; (2) Texas RioGrande Legal Aid analytics staff; (3) Centro de los Derechos del Migrante policy staff; (4) Farmworker Justice policy analysts; (5) Economic Policy Institute researchers. Today they download spreadsheets, match by hand, file records requests and make phone calls. INFERENCE: users 1 and 2 already have in-house versions.

## 7. Still unresolved in December 2026?

Yes, and official fixes are receding. VERIFIED: GAO recommendation 2 to DOL is open as of April 2026; the 2024 rule with successor-debarment procedures was enjoined in 17 states; a rescission was proposed on 2025-07-02; a final rule rescinding DOL's coordinated enforcement regulations was published 2026-08-31 (FR doc 2026-17726). SEARCH-RESULT ONLY: WHD suspended enforcement of the 2024 rule on 2025-06-20. INFERENCE: no final rescission of the 2024 rule appeared in a Federal Register API term search today. Nothing funded and dated will ship this.

## 8. Solo feasibility and cost

Main risks: WHD access now depends on a registered key and 10,000-row paging; spreadsheet schema drift across years; name matching quality; manual review burden before anything is published. Estimate: 3 to 4 months to a credible H-2A version at 10 to 15 hours a week; under $30 a month. Visa Employer Watch shows the H-2B equivalent reached a public site within about a week of commits.

## 9. Recognition and the strongest substantiable headline

Prior coverage: BuzzFeed News 2015 to 2016, Investigate Midwest 2023 to 2026, ProPublica 2025, GAO 2024. The strongest headline ("banned employers return under new names") has already run. What could be substantiated now is an update of it, or "employers with past H-2A violation cases were certified for about 95,000 positions this year", which describes lawful outcomes and is weak. Realistic ceiling: trade or regional press, or a data credit in a newsroom's follow-up.

## 10. Verdict and reasoning

Not KILLED: no maintained tool covers H-2A, the data are public, no contract is needed, and a neutral framing exists. Not SURVIVES: the join is repeatedly published prior art; the successor finding ran in 2023; a live free site covers H-2B and could add H-2A cheaply; DOL says it screens internally; the debarment universe is about 45 entities and the cheap successor test found nothing; accusation risk is highest exactly where the novelty is. WOUNDED, with a wedge that is real but thin.

## 11. Re-scored rubric (the wedge)

- impact 3: useful to a small set of reporters and legal-aid staff; path from tool to enforcement decision is indirect.
- gap 3: existing work covers most of it; a maintained H-2A screen is missing.
- recognition 3: the national headline has been used; an update is trade or regional news.
- adoption 3: usable without permission, but the likeliest users have their own versions and no stated demand was found.
- sophistication 3: solid data engineering and modest entity resolution on about 15,000 employers a year.
- feasibility 4: 3 to 4 months, low cost; WHD key and review burden are the drags.

## 12. What was not checked

Violation Tracker, EPI, Cato and PMC pages (refused or bot-checked); state contractor-licence systems; commercial compliance vendors; UK and PALM oversight; Polaris and Farmworker Justice data products; whether older H-2A files publish tax IDs; the full WHD dataset (key required); current status of the legal-aid postings database and of the December 2024 WHISARD records request; whether Visa Employer Watch will be maintained.

## 13. Search log

- WebSearch (7 of 7, none refused): certified-again analyses; debarred contractors under new names; 2024 rule status; violations tracker/lookup; "continued to" newsroom analyses; non-U.S. sanction lists; Investigate Midwest site search.
- Firecrawl (4 of 4): lookup tools by likely builders; Spanish (MX) employer/recruiter verification; French (CA) non-compliant employers; newsroom repeat-violator analyses.
- GitHub (10 searches): repositories "H-2A violations", "h2a visa data", "H-2A debarment", "h2a whd enforcement", BuzzFeedNews H-2 (two), one user listing, "H-2B OR guestworker OR farm labor contractor"; code `"H-2A_Disclosure_Data" whd`, `"h2a_violtn_cnt" debarment`.
- Hacker News (2): "H-2A visa"; "guest worker violations data".
- Scholarly (7): OpenAlex five queries (errors or empty), Crossref two.
- Federal Register API (2), DOL dataset catalog API (1), Internet Archive availability (5).
- Pages and files opened: about 40.
