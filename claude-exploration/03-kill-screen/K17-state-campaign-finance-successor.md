# K17: Open successor to the 50-state campaign-finance database

**Verdict: KILLED (confidence: high).** The 50-state data layer is not disappearing: the owner is moving it to its main site and a $15-a-month product, a free university-hosted tool already offers itemised search for 48 states plus DC (35 current to 2026, updated the day before this note), and two better-resourced open rebuilds show the upkeep is beyond one part-time person.

All checks were made on 2026-12-18 (US time). Labels: VERIFIED = source opened today; INFERENCE = reasoned from verified facts; SPECULATION = unverified. [OPENED] / [SEARCH-RESULT ONLY] mark each source.

## 1. The idea as tested (and the surviving wedge, if any)

Tested as written in D10-03: an open, automation-first successor to FollowTheMoney.org (FTM), starting with 8 to 12 states, a common schema, per-state adapters, donor entity resolution, bulk Parquet and an API.

The scout's three facts hold, but the conclusion drawn from them does not.

- VERIFIED: FTM's site-wide notice says it "will cease operation on December 31, 2026", that top-level 50-state data stays free on OpenSecrets.org, and that select datasets are available by contacting the organisation. https://www.followthemoney.org/ [OPENED]
- VERIFIED: OpenSecrets API offerings were discontinued on 2025-04-15; custom data via a commercial address. https://www.opensecrets.org/api [OPENED]
- VERIFIED: Stanford DIME's public itemised files exclude 27,352,201 records sourced from CRP/NIMSP; those are by request for academic use. https://data.stanford.edu/dime and codebook v4.0 [OPENED]

No wedge is recommended. The nearest residual (section 10) is thin and is scored in section 11.

## 2. Sweep for existing solutions

### (a) Government systems

| Name | What it does | Last activity | Covers / leaves open | Status |
|---|---|---|---|---|
| 50 separate state disclosure portals | Each state publishes its own filings; no shared schema | Live | Raw source only. No cross-state layer | 12 portal URLs requested: 9 returned 200, FL and NY returned 403 to an automated request, MT did not connect [OPENED] |
| Washington PDC open data (Socrata) | Public-domain API and bulk, 6,438,291 contribution rows, refreshed 2026-12-19 UTC | Live | One state, excellent access | https://data.wa.gov/resource/kv7h-kjye.json [OPENED] |
| FEC | Federal only | Live | No state coverage | Not re-opened |
| Federal mandate or shared standard | None found. Federal Register search for a state campaign-finance data standard since 2023: 0 documents | n/a | Empty category | API queried |

### (b) Commercial

| Name | What it does | Last activity | Covers / leaves open | Status |
|---|---|---|---|---|
| OS Pro (OpenSecrets), https://www.ospro.org/ | "$15/mo or $120/yr". Federal and state contributions of $200 and up, search by donor, recipient, employer, occupation; export 500 records at a time. FAQ: federal data to 2026-07-17, "state candidates from 2000 to the end of 2024" | Live Dec 2026 | Covers cross-state donor lookup for reporters. Leaves open: API, bulk, state data after 2024 (as of today) | [OPENED] |
| OpenSecrets custom data / commercial licence | Paid data pulls | Live | Bulk by negotiation | Seen on API page [OPENED] |
| Quorum | Home page mentions PAC compliance and 50-state legislative tracking; no state contribution dataset stated | Live | Not a substitute on the evidence seen | Home page [OPENED] |
| FiscalNote, Bloomberg Government, Aristotle, L2, KnowWho, Grassroots Analytics | Not verified. Two web searches returned no vendor advertising a 50-state itemised feed | n/a | Unknown (sales-gated) | [SEARCH-RESULT ONLY / not found] |

### (c) Open source

| Name | What it does | Last activity | Covers / leaves open | Status |
|---|---|---|---|---|
| irworkshop/accountability_datacleaning | Per-state R cleaning scripts behind The Accountability Project; 52 state folders | Pushed 2026-10-30 | A documented recipe for nearly every state's source | GitHub API [OPENED] |
| dsi-rse/climate-cabinet-campaign-finance-tracker | University of Chicago Data Science Institute with Climate Cabinet: collect, standardize, normalize, clean, link (record linkage), classify; Parquet, DuckDB | Created 2023-09-25, pushed 2026-12-10 | This is the K17 design. After three years it "supports Arizona, Michigan, Minnesota, Pennsylvania, and Texas" | README [OPENED] |
| Single-state projects: caciviclab Open Disclosure California (2026-12-18), datamade New Mexico (2026-12-10), palewire CAL-ACCESS (2026-02), NickCrews Alaska (2026-12-16), SunScrape Florida (2025-11), Tennessee and Oregon tools (2026-12) | One state each | Active | Fragmented; no shared schema | GitHub search [SEARCH-RESULT ONLY] |

### (d) Academic

| Name | What it does | Last activity | Covers / leaves open | Status |
|---|---|---|---|---|
| Stanford DIME v4.0 | 850M+ contributions 1979 to 2024, donor IDs from entity resolution, ODC-BY | 2024 release | State records for recent cycles come from CRP/NIMSP and are withheld from public files. Depends on the same upstream | [OPENED] |
| Archived deposit of the institute's data (ICPSR, Dataverse, Zenodo) | None found in DataCite | n/a | Empty | DataCite API queried |

### (e) Independent developers

| Name | What it does | Last activity | Covers / leaves open | Status |
|---|---|---|---|---|
| Campaign Finance Explorer, https://state-campaign-finance.onconcourse.com/ | 51 jurisdictions, 225M records, common schema, name normalisation; methodology says it is built from Accountability Project CSVs, seven state bulk files and the FTM API | Live 2026-12-19 | Shows the "8 to 12 states, common schema" build already exists as a hobby project, by reusing others' cleaned data. Coverage mostly ends 2020 to 2024 | [OPENED] |
| cstillick/statefinance-mcp | Common-schema MCP server, "Oklahoma first" | One push, 2026-06-21 | One state, then silence | GitHub API [OPENED] |
| lincolnbrigade/downballot-campaign-finance-mcp | Report totals by address | 2026-11-14 | Totals only | [SEARCH-RESULT ONLY] |

### (f) Nonprofits and journalism

| Name | What it does | Last activity | Covers / leaves open | Status |
|---|---|---|---|---|
| The Accountability Project (TAP), https://publicaccountability.org/ | Free name and address search across public records. Home page: a project of UC Berkeley's School of Journalism, supported by the Logan Foundation. "Money in politics" collection: 2.1 billion records | Change log entries dated 12/17/26, 12/11/26, 12/03/26, 11/25/26, 11/20/26 | State contribution datasets for 48 states plus DC and Puerto Rico; 35 states run through 2026. Stale: AK, AZ, AR, CA (2019), CO, DE, GA, LA, MS, MO, NV, NJ (2015), ND. Missing: MT, SD. No API; downloads capped at 10,000 rows; non-commercial terms; no donor IDs or industry codes | [OPENED]; coverage parsed from the datasets page |
| OpenSecrets.org | States section: governors, legislatures "in all 50 states", judicial officeholders; donor lookup "at the federal and state levels" | Live; news dated Dec 2026 | Free top-level state data with industry coding | Live site returns 403 to curl; Internet Archive copies of 2026-09-10, 2026-12-06 and 2026-12-18 [OPENED] |
| Transparency USA | Free; 25 states, 137.64M transactions, 301,716 candidates and committees; 501(c)(3) | Archive copy 2026-11-19 | Candidate, donor and payee views per state. Half the country | Live site 403; archive copy [OPENED] |
| Ballotpedia | Partnership page with Transparency USA exists | n/a | Not read (403; archive copy empty) | [SEARCH-RESULT ONLY] |

### (g) Non-US analogues

| Name | What it does | Relevance | Status |
|---|---|---|---|
| Brazil, TSE open data portal | Electoral court publishes campaign receipts and spending for candidates, parties and committees at every level in one place (13 dataset groups) | Shows the durable fix is a central filing authority, which the US lacks | Portuguese search; portal [OPENED] |
| Germany, LobbyControl / Lobbypedia donations database | NGO database of large party donations since 2000 | NGO-maintained, national scope only | German search; article [OPENED] |
| Australia: democracyforsale.net, AEC Transparency Register | Cross-jurisdiction donation search; federal register | HTTP 200 only, content not read | [status checked only] |
| UK Electoral Commission search | 403 to automated request | Not read | [refused] |

## 3. Why has nobody done this?

They have, several times. The reasons the scout listed were tested as follows.

- "An automation-first rebuild has not been attempted in the open": false. VERIFIED: the Chicago and Climate Cabinet pipeline has exactly this design and covers five states after three years. TAP's open scripts cover nearly every state and still leave 13 states one to eleven years stale.
- "The incumbent died of cost": partly false. VERIFIED: the OpenSecrets 2025 annual report shows income of $4.4M and expenses of $3.5M, lists "collecting, aggregating and standardizing state and federal campaign contributions" as a core initiative, and describes "a new OpenSecrets platform, launching in 2026, that will bring federal and state data together". https://dkftve4js3etk.cloudfront.net/2025-annual-report/OpenSecrets-2025-Annual-Report.pdf [OPENED]. INFERENCE: the FTM closure is a site consolidation plus a move of detailed access behind a paid tier, not an exit from state data.
- Dead predecessors (from memory, not re-verified today): Sunlight Foundation's Influence Explorer, the Campaign Finance Institute's separate state work, and an Open Civic Data campaign-finance schema proposal. SPECULATION on details.
- Upkeep: VERIFIED examples seen today: Florida and New York portals refuse automated requests; Montana's did not connect; a search result reported Oklahoma's system offline during a vendor change; North Dakota launched a new system in January 2026.

## 4. Data reality (what was opened)

| Source | Result |
|---|---|
| followthemoney.org | 200. robots.txt: Crawl-delay 20; Disallow /show-me (the query pages), /database/, /da/. Terms of data use: "downloads of up to 1,000 records per year to all users"; expanded access only for approved academic, journalism and certain nonprofit accounts; CC BY-NC-SA 3.0; not for campaigns or solicitation. API needs an account; endpoint returns a 12-byte body without a key |
| opensecrets.org | /api 200. /states, /bulk-data, /state-data 403. robots.txt disallows named AI crawlers. Bulk data needs an approved account; state bulk data pointed to a myFollowTheMoney account |
| ospro.org | 200. Login and payment needed for use |
| publicaccountability.org | 200. robots.txt disallows search-request paths. Export cap 10,000 rows. A cleaned-file bucket is documented in TAP's public repository, but one HEAD request to the documented path returned 403; not pursued |
| data.wa.gov (Washington PDC) | 200, licence "Public Domain", no key needed |
| DIME | 200. Files on Dropbox; codebook downloaded (333 KB) |

Small live query (Washington PDC, Socrata API): 6,438,291 contribution rows. Election year 2024: 454,866 rows, $232.9M. 2025: 259,425 rows, $111.0M. 2026: 222,542 rows, $172.6M. The date field ranges from the year 0202 to 2041, a reminder that every state feed needs its own cleaning rules.

TAP coverage (parsed from its datasets page): 52 contribution datasets; record counts sum to 1,382,896,496, of which 1,126,717,777 are federal, leaving about 256 million state, DC and Puerto Rico contribution records.

INFERENCE: a "preserve the final FTM archive" wedge is not lawfully practical for an outsider. The terms cap downloads at 1,000 records a year, robots.txt disallows the query pages, and the licence is non-commercial share-alike. It would need the owner's permission.

## 5. Legal, terms-of-use and ethical risks

- Contributor records are personal data about private individuals: names, home addresses, employers, occupations. A cross-state donor identity layer makes it easier to profile or harass individual small donors. TAP limits search to names and addresses and bars commercial use; OpenSecrets states it does not provide street addresses or phone numbers.
- VERIFIED on the archived OpenSecrets donor lookup page: federal law prohibits using contributor information to solicit contributions. Many states have similar limits on reuse (from memory; not verified per state today).
- Entity resolution errors attach one person's donations to another. Any "top donors" or industry ranking built on probabilistic matching carries defamation risk unless every figure links to source filings.
- Reusing TAP or FTM data in an openly licensed product would conflict with their non-commercial terms.

## 6. Demand reality and first five users

- No public demand signal was found. Three web searches and five Hacker News queries returned no news story, blog post or thread about the FTM closure, and no user saying where they are moving. INFERENCE: either users have already been routed to OpenSecrets and OS Pro, or the closure is under-reported. Listservs and social media were not checked.
- OpenSecrets reports user interviews in which professionals "want better export tools and workflows"; it is building those into OS Pro itself.
- Stranded group with evidence: developers. GitHub code search for the FTM API host returned 62 files, including a court-data project that stores FTM IDs for judges and several small civic apps.
- Candidate first five users and what they do today: (1) statehouse data reporters: TAP, OS Pro, state portals; (2) political scientists: DIME plus by-request NIMSP records; (3) Climate Cabinet analysts: their own pipeline; (4) Ballotpedia editors: Transparency USA; (5) civic-app developers: FTM API until 2026-12-31, then nothing equivalent. Only group 5 clearly loses something, and it is the least professional.
- No evidence was found that any of these would adopt a dataset from an unaffiliated individual over a university or OpenSecrets source.

## 7. Still unresolved in December 2026?

- FTM closes 2026-12-31: VERIFIED, still scheduled.
- Owner's replacement: OS Pro launched in 2025, "Phase II in 2026", unified platform "launching in 2026" (annual report). VERIFIED as statements; delivery of the unified site not confirmed because the live site refused automated requests.
- Open question that matters: OS Pro lists state data only to the end of 2024. Whether 2025 to 2026 state filings are being collected at the old depth is unknown.
- No free API for cross-state itemised data exists from 2027-01-01. That part of the gap is real.

## 8. Solo feasibility and cost

- Reference points: a university team reached five states in three years; a staffed newsroom project keeps 35 of 50 current.
- A solo developer could stand up 8 to 12 bulk-download states in roughly 6 to 9 months at 10 to 15 hours a week, mostly by following TAP's published scripts. Keeping them current through portal redesigns, bot blocks and format changes is the part that fails.
- Running cost would be low ($30 to $100 a month for storage and a small server for about 100M to 250M rows). Time, not money, is the constraint.
- Industry coding and candidate matching, the features that made FTM distinctive, were done by research staff by hand.

## 9. Recognition and the strongest substantiable headline

- Prior coverage: The Bulwark (2024-12-16) on the decline of open-government nonprofits. No coverage of the 2026 closure found.
- The scout's hook ("the country's only 50-state database goes dark") cannot be substantiated: the owner says the data stays on OpenSecrets.org, and TAP is live.
- Strongest honest headline: "Free API and bulk access to 50-state campaign-finance data end on Dec. 31; detailed state records move to a $15-a-month product whose state data currently stops at 2024." It is a story about access terms, and it needs no new software to report.

## 10. Verdict and reasoning

KILLED. Four of the kill rules apply independently.

1. A maintained free tool already does most of the core job for the same users. The scout's own example (a reporter tracing one donor across six states) is a TAP name search today, free, on data updated this month for 35 states.
2. The responsible body is shipping its own fix, funded and dated: OS Pro plus a unified federal and state platform.
3. One person cannot build and maintain it part-time; better-resourced teams with the same design have not reached 50-state currency.
4. The "preserved archive" variant depends on permission from the data owner.

Residual wedge considered and not recommended: an openly licensed API and Parquet layer with cross-state donor IDs, limited to states that publish public-domain bulk feeds and refreshed from source. It avoids the terms problem and fills the one true gap (no API anywhere in 2027). It fails on adoption: reporters and academics already have routes, a hobby site already offers a common-schema snapshot, and the remaining audience is hobby developers.

## 11. Re-scored rubric (idea as it stands)

| Criterion | Score | Reason |
|---|---|---|
| impact | 3 | Useful to a niche; the decisions it informs are already served by TAP and OpenSecrets |
| gap | 2 | Saturated for search and lookup; only API and open bulk remain open |
| recognition | 2 | The "goes dark" story is not accurate; no press interest found |
| adoption | 2 | No named professional has asked; users have institutional alternatives |
| sophistication | 3 | Real entity resolution, but DIME and OpenSecrets already do it at larger scale |
| feasibility | 1 | 50-state upkeep is not realistic for one part-time person; a 10-state subset would be a 2 |

## 12. What was not checked

- Live OpenSecrets state pages, Transparency USA and Ballotpedia (all 403; archive copies used where available).
- Whether OpenSecrets is collecting 2025 to 2026 state filings, and what "top-level" will include after the transition.
- Sales-gated commercial products (FiscalNote, Bloomberg Government, Aristotle, L2, KnowWho, Grassroots Analytics).
- Journalism listservs and social media for reactions to the closure.
- OpenAlex (free daily budget exhausted); Semantic Scholar returned nothing; Crossref results were not relevant.
- Per-state legal limits on reuse of contributor data; New York, Florida and Montana portal contents.
- Whether TAP grants bulk files on request, and its funding horizon.
- The FTM search-result snippet saying its data is "current through the 2024 election year" could not be located on a page I opened.

## 13. Search log

- WebSearch (7 calls; 6 answered, 1 error):
  1. standard: FollowTheMoney "cease operation" December 31, 2026 OpenSecrets archive
  2. extended: OpenSecrets FollowTheMoney shutting down 2026 state data alternative
  3. standard: 50-state standardized database new launch 2026 successor National Institute on Money in Politics
  4. standard: state-level contributions data Quorum / FiscalNote / Vigilant / KnowWho / Grassroots Analytics / Aristotle
  5. standard: campaign finance data vendor state and federal API pricing
  6. extended: FollowTheMoney shutting down / discontinued, journalists, political scientists, replacement
  7. standard, restricted to opensecrets.org: refused (domain not accessible to the search tool)
- Firecrawl (4): FTM shutdown and replacement; 50-state commercial API provider; German "Parteispenden Datenbank Bundesländer" (DE); Portuguese "doações de campanha ... dados abertos TSE" (BR).
- GitHub (9 searches): state campaign finance scraper; campaign finance states (readme); topic:campaign-finance; "50 states" / multi-state; followthemoney api; "state campaign finance"; code "api.followthemoney.org" (62 hits); code in irworkshop repo; opencivicdata campaign finance schema (0 hits). Plus direct repository reads.
- Hacker News (5): followthemoney opensecrets; opensecrets (by date); state campaign finance data; "Accountability Project"; followthemoney.org.
- Scholarly and funder: OpenAlex x5 (rate-limit refusal); Crossref x2; Semantic Scholar x1 (empty); NSF awards x2 (no relevant result); DataCite x2; Federal Register x1 (0).
- Internet Archive availability API x7 and CDX x1.
- Pages and files opened directly: about 40 (FTM home, API, about-data, terms, tools, RAND page, robots; OpenSecrets API page, robots, annual report PDF, three archived pages; OS Pro; TAP home, change log, datasets, about, terms, search guide, robots; DIME page and codebook; Transparency USA archive copies; Campaign Finance Explorer home and methodology; Washington PDC API; 12 state portals; Quorum; LobbyControl; TSE portal).
