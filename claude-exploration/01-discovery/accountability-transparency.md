# Discovery notes: Government accountability and transparency

Scout territory: FOIA and state public-records systems, ethics and financial disclosures, lobbying and influence, campaign finance and political advertising, preservation of public data, inspectors general, legislative transparency. Date of research: 2026-12-18.

**What I found.** The strongest material in this territory sits at the state and local level and in the places where a national institution has stopped working. Three findings are freshly verified and time-sensitive: (1) FollowTheMoney.org, the only 50-state campaign-finance database, displays a notice that it will cease operation on 2026-12-31, after OpenSecrets already ended its API in April 2025; (2) the FEC lists only two sitting commissioners, so it has lacked the four-vote quorum for enforcement through the whole 2026 midterm cycle; (3) the Brechner FOI Project reported in November 2026 that a large share of records requests at one federal agency look AI-written, while Indiana has already passed an anti-automation records law, and nobody has measured the phenomenon at scale. I also verified that NextRequest public-records portals expose request metadata, request text and closure timestamps through unauthenticated JSON, which makes state and local compliance statistics computable for the first time. Several seed leads turned out to be crowded (data rescue, apportionments, financial disclosures, local meetings, FCC political files).

**How I searched, and an important limitation.** The shared web-search budget for this run was exhausted before this scout issued its first query. Six initial searches and five later ones were refused; **exactly one general web search succeeded** (on the FollowTheMoney shutdown, late in the session). Everything else below comes from primary-source URLs opened directly (WebFetch or curl), from live checks of datasets and APIs, and from GitHub repository search used as an incumbent check. Consequences: (a) incumbent checks are weaker than a search-engine sweep and several known incumbents could not be opened because of bot protection (MuckRock, OpenSecrets data pages, POGO, Transparency USA, CalMatters Digital Democracy); (b) 2025-2026 news coverage could not be surveyed; (c) some background facts rest on the coordinator's lead list or general knowledge and are labelled as not opened. The kill stage should run the searches I could not.

Labels: VERIFIED = I opened a source that states it or ran the check myself; INFERENCE = my reasoning from verified facts; SPECULATION = plausible, untested. [OPENED] and [CHECKED] mean I loaded the page or endpoint on 2026-12-18.

---

## Problems

### D10-01. Nobody measures state and local public-records compliance
- **Origin:** seed lead
- **Problem in plain terms:** Federal agencies must publish annual FOIA statistics (requests, backlog, processing time). No equivalent exists for the roughly 50 state regimes and tens of thousands of local agencies. Advocates, legislators and courts argue about whether compliance is getting worse using anecdotes and small audits.
- **Concrete example:** A journalist-coalition grant announcement asserts that response times are getting longer, fees higher and rejections more frequent nationwide, but gives no figures or source for the trend (NFOIC post below). Meanwhile a single city portal (Oakland) holds 122,425 logged requests with dates that nobody has aggregated.
- **Who has acknowledged it:**
  - NFOIC, MuckRock, Reporters Committee and the Brechner FOI Project: a three-year, $1.25M Press Forward grant premised on weakening transparency laws and longer response times; no statistics offered. "MuckRock, NFOIC and other leading transparency groups receive $1.25M Press Forward grant", https://www.nfoic.org/blogs/press-forward-grant/ (undated on page) [OPENED]
  - Brechner FOI Project (University of Florida): runs a legislation tracker (Secrecy Tracker) and a research journal, but its FOI page lists no compliance index or response-time dataset. https://brechner.org/foi/ [OPENED]
  - GAO, on the federal side only, found many agencies reported inaccurate processing times; shows that even mandated statistics are unreliable. GAO-24-106535, https://www.gao.gov/products/gao-24-106535 (March 2024) [OPENED]
  - Peer-reviewed state-compliance studies by David Cuillier and A.Jay Wagner exist (from memory) but could not be opened; Journal of Civic Information returned HTTP 403. [NOT OPENED]
- **Still unresolved as of late 2026?** Yes (INFERENCE). On 2026-12-18 neither Brechner nor NFOIC pages point to any systematic state/local compliance dataset, and GitHub has no cross-portal aggregator.
- **How professionals handle it today:** Small field audits (send the same request to N agencies), surveys of requesters, MuckRock statistics that cover only requests filed through MuckRock, and one-off newsroom scrapes of a single portal.
- **Why it remains unresolved:** Nobody's job. No state requires uniform reporting; portals are sold agency by agency; each vendor has a different interface; nonprofits are funded for requester support, not measurement.
- **Can software from an outsider help?** Yes. The raw material is already public in vendor portals; the work is harvesting, normalising and analysing it responsibly.
- **Public data and access:**
  - NextRequest (CivicPlus) portals, `https://<agency>.nextrequest.com/client/requests?page_number=N`: unauthenticated JSON with `total_count`, request date, due date, state, departments, staff cost, full request text and a `requester_name` field. [CHECKED: San Francisco 16,818 requests; Los Angeles 68,452; Oakland 122,425; San Diego 46,182; New Orleans 10,375; BART 3,651. Seattle, Chicago and Miami-Dade subdomains did not return JSON, so not every city uses this vendor.]
  - NextRequest timeline endpoint `/client/requests/<id>/timeline`: event list with "Request Opened" and "Request Closed" and human-readable timestamps, so time-to-close is computable. [CHECKED on one SF request]
  - NextRequest documents endpoint `/client/documents?page_number=N`: released-document index. [CHECKED: San Francisco lists 651,981 public documents]
  - `robots.txt` on the SF portal blocks a few SEO crawlers but not general agents. [CHECKED] Vendor terms of service: [NOT CHECKED, CivicPlus page returned 403]
  - Privacy: `requester_name` was null on the first 100 rows for SF, LA, Oakland and San Diego, but populated on 100 of 100 rows for New Orleans and BART. [CHECKED] Any product must drop or hash names.
  - GovQA (Granicus) and JustFOIA portals: [NOT CHECKED]; GovQA usually requires a login (from memory).
  - Federal comparison baseline: FOIA.gov API, https://api.foia.gov (JSON:API, api.data.gov key; DEMO_KEY worked). [CHECKED]
- **Existing solutions found (first pass):**
  - MuckRock, https://www.muckrock.com: files and tracks requests, publishes per-agency statistics for its own requests only. [NOT OPENED: Cloudflare 403]
  - danem/foiatool, https://github.com/danem/foiatool: downloads documents from NextRequest portals by keyword; 5 stars, last push 2024-09; no statistics. [OPENED]
  - datamade/govqa-py, https://github.com/datamade/govqa-py: client library for GovQA; not an aggregator. [seen in GitHub search]
  - biglocalnews/clean-scraper, https://github.com/biglocalnews/clean-scraper: harvests police files from portals for the CLEAN project; 11 stars; police records only. [OPENED via API]
  - Secrecy Tracker, https://secrecytracker.org/: tracks legislation, not compliance. [cited on Brechner page, not opened]
- **Gap hypothesis:** No one has assembled the portal exhaust into comparable agency-level statistics (median days to close, share overdue, share closed with no records, fee incidence) or a cross-portal search of released documents. The reason is structural: it is a measurement job without an owner.
- **Possible product angle:** An open "state and local FOIA scorecard": a harvester for every discoverable NextRequest portal (then other vendors), a normalised open dataset with names removed, agency-level metrics with clear caveats, and a search across released documents. Depth comes from survival analysis of open requests, LLM classification of closure reasons, and honest treatment of selection bias.
- **Who would use it:** Brechner FOI Project researchers; NFOIC state coalitions; MuckRock and Reporters Committee staff; local investigative reporters; state legislators weighing records bills; records officers benchmarking themselves.
- **News hook:** First hard numbers on how long cities take to answer the public, city by city, during a wave of state bills restricting access.
- **Biggest kill risk:** Access friction and ethics rather than incumbents: vendor terms, CAPTCHAs (Indiana's 2026 law explicitly permits them), exposure of requester names, and coverage bias toward agencies that bought one vendor's portal. Second risk: the Press Forward coalition builds it first.
- **Scores (1-5):** impact 4 (core accountability function, argued without data) / gap 4 (no aggregator found; MuckRock not opened) / recognition 4 (clear national-local story) / adoption 4 (researchers can use open data immediately) / sophistication 3 (ETL plus survival analysis and classification) / feasibility 4 (endpoints verified, low cost).

### D10-02. AI-written and automated records requests, and laws passed against them without evidence
- **Origin:** own discovery
- **Problem in plain terms:** Records officers say they are being flooded by AI-generated and bulk automated requests. Legislatures are responding by letting agencies add CAPTCHAs, demand residency, or refuse commercial requesters. There is almost no measurement of how big the phenomenon is, who is behind it, or how much burden it adds.
- **Concrete example:** Brechner ran one month of U.S. Department of Education FOIA-log entries through an AI-text detector: of 130 testable requests, 39% were flagged fully AI-written and 11% partly; AI-flagged requests averaged about 270 words versus about 130. The same piece found that the best-known high-volume filers were rated human-written, so volume and AI use are different problems.
- **Who has acknowledged it:**
  - Brechner FOI Project: the analysis above, plus a statement that it plans deeper research. "Scary! AI-crafted requests increasing, poorly written", https://brechner.org/2026/11/02/scary-ai-crafted-requests-increasing-poorly-written/ (2026-11-02) [OPENED]
  - Indiana legislature: HB 1360, signed 2026-03-04, lets agencies use CAPTCHAs on portals, require requester address and residency, and flag suspected automated submissions. Brechner summary, https://brechner.org/2026/04/16/hoosier-request-from-indiana-passes-law-thwarting-automated-out-of-state-request-bots/ (2026-04-16) [OPENED]; bill page https://iga.in.gov/legislative/2026/bills/house/1360/details [loaded, HTTP 200, content not parsed]
  - New Jersey: a bill to bar commercial requesters, per Brechner's November post (link https://brechner.org/2026/10/05/new-jersey-bill-would-ban-all-commercial-requests/). [SEARCH-RESULT ONLY: cited, not opened]
  - Pennsylvania school districts: hundreds of near-identical anonymous requests routed through a bulk-request website; officials suspected AI but the article did not confirm it. GovTech reprint of The Sentinel, https://www.govtech.com/education/k-12/school-officials-suspect-ai-behind-burdensome-public-records-requests (2024-08-16) [OPENED]
  - DOJ OIP: federal requests hit a record 1,707,197 in FY2025 (see D10-05). [OPENED]
- **Still unresolved as of late 2026?** Yes. The only measurement found is one agency and one month, published six weeks ago; laws are moving faster than evidence.
- **How professionals handle it today:** Officers eyeball suspicious wording, deny anonymous requests on counsel's advice, or lobby for statutory limits. Researchers paste log entries into a commercial AI detector by hand.
- **Why it remains unresolved:** New phenomenon; logs are scattered across agency sites and portals; AI-text detection is contested; no one is funded to measure.
- **Can software from an outsider help?** Yes for measurement and evidence; partly for mitigation (tools that help requesters write narrower requests, or help clerks cluster duplicates, need agency adoption).
- **Public data and access:**
  - NextRequest request text and dates for hundreds of thousands of state and local requests (see D10-01). [CHECKED]
  - Federal agency FOIA logs, e.g. Department of Education, https://www.ed.gov/about/ed-overview/required-notices/freedom-of-information-act-foia/foia-logs (PDF or spreadsheet per agency, formats vary). [NOT CHECKED: cited by Brechner]
  - FOIA.gov annual-report API for volume by agency. [CHECKED]
- **Existing solutions found (first pass):**
  - Brechner's manual analysis with the Pangram detector (one agency, 223 requests). [OPENED]
  - MuckRock "FOIA Log Explorer" (from memory): searchable federal logs, no AI or automation analysis that I know of. [NOT OPENED: 403]
  - No GitHub project found for request-flood or AI-request measurement (searches: "nextrequest", "public records request response time").
- **Gap hypothesis:** A longitudinal, multi-jurisdiction estimate of AI-assisted and automated request share, with burden measures (length, number of record categories, duplication across agencies, outcome), does not exist. It needs engineering (corpus building, duplicate and template clustering, calibrated detection with pre-2023 text as a false-positive baseline) that FOI scholars lack.
- **Possible product angle:** A reproducible study and live dataset: "How much of the public-records queue is machine-written?" Cluster identical requests across agencies, estimate AI share with uncertainty against a pre-ChatGPT baseline, separate bulk commercial filers from AI-assisted individuals, and test whether AI-flagged requests actually take longer or get denied more.
- **Who would use it:** Brechner and NFOIC researchers; state legislators and press associations fighting or drafting bills like Indiana HB 1360; records officers' associations; reporters covering access restrictions.
- **News hook:** States are rewriting transparency law over "AI bots"; here is the first measurement of whether the bots are real.
- **Biggest kill risk:** Detector unreliability. A false "AI-written" label on a citizen's request is an accusation; results must be aggregate, calibrated and name-free. Findings could also be used to justify restrictions. Brechner may publish its own deeper study first (which could equally be a collaborator or citer).
- **Scores (1-5):** impact 3 (shapes access law, not life-or-death) / gap 4 (one small manual study found) / recognition 4 (AI plus transparency plus statehouse fights) / adoption 4 (named researchers already asking the question) / sophistication 4 (detection calibration, clustering, causal comparison) / feasibility 4 (data verified, modest compute).

### D10-03. The 50-state campaign-finance data layer is disappearing
- **Origin:** seed lead (verified with a new, dated fact)
- **Problem in plain terms:** State campaign-finance records live in 50 incompatible state systems. For two decades one nonprofit database standardised them. That database is shutting down, and the national API that complemented it is already gone.
- **Concrete example:** A reporter comparing a utility's donations to legislators in six states used to query one site. After 2026-12-31 the same job means six state portals with different formats, or a paid data request.
- **Who has acknowledged it:**
  - FollowTheMoney.org (now part of OpenSecrets): site-wide notice that it "will cease operation on December 31, 2026"; only top-level 50-state data stays free on OpenSecrets.org, other datasets by request. https://www.followthemoney.org/ [OPENED 2026-12-18]
  - OpenSecrets: API offerings discontinued as of 2025-04-15; custom data via a commercial contact. https://www.opensecrets.org/api [OPENED]
  - Stanford DIME (academic database, 1979-2024): its public itemized files exclude all records sourced from the CRP/NIMSP databases; those require separate academic-only permission. https://data.stanford.edu/dime [OPENED]
  - Daniel Schuman (American Governance Institute), writing in The Bulwark: OpenSecrets laid off about a third of its staff in November 2024; Sunlight Foundation, OMB Watch, OpenTheGovernment and most of the Center for Public Integrity are gone; he estimates open-government nonprofit funding at roughly a tenth of its peak. "Open-Government Nonprofits Are Dying Off Just When They're Needed Most", https://thebulwark.com/p/open-government-nonprofits-are-dying-off-just-when-needed-most (2024-12-16) [OPENED]
  - Coverage check: the one web search that succeeded (query on the shutdown date) returned no news report or OpenSecrets announcement about the 2026-12-31 closure. The notice is VERIFIED only on followthemoney.org itself. INFERENCE: the closure is under-reported, or announced in a channel the search did not reach.
- **Still unresolved as of late 2026?** Yes, and worsening on a fixed date 13 days after this note.
- **How professionals handle it today:** Statehouse reporters and researchers use FollowTheMoney, state portals one at a time, the Stanford DIME files (lagging, partly restricted), or commercial vendors.
- **Why it remains unresolved:** Cost and maintenance. Standardising 50 changing state feeds and coding donors by industry is labour-intensive; the nonprofit that did it could not sustain it. States have no shared schema and no incentive to adopt one.
- **Can software from an outsider help?** Partly. Modern scraping plus LLM-assisted schema mapping and entity resolution lowers the cost, but 50-state coverage with upkeep is more than one person can promise. A credible subset is feasible.
- **Public data and access:**
  - State bulk-data pages respond for California, Texas, Florida, Illinois, Minnesota and Michigan (HTML pages linking raw downloads or search exports). [CHECKED: HTTP 200 for each; file formats not inspected] New York's download page sits behind a bot challenge; Pennsylvania's timed out. [CHECKED]
  - FollowTheMoney API endpoint returned an empty body without a key. [CHECKED] Archive value before shutdown: SPECULATION that the data could be mirrored; its licence is CC BY-NC-SA 3.0 per the site footer [OPENED], and terms of data use were not read.
  - FEC API for federal comparison, https://api.open.fec.gov (DEMO_KEY works). [CHECKED]
- **Existing solutions found (first pass):**
  - OpenSecrets.org state pages: will keep "top-level" state data. Depth and API: none. [state pages NOT OPENED: 403]
  - Stanford DIME v4.0: through 2024, academic, partly restricted. [OPENED]
  - Transparency USA, https://www.transparencyusa.org/: covers a subset of states (from memory). [NOT OPENED: 403]
  - Single-state open-source scrapers: palewire CAL-ACCESS projects (pushed 2026-02), aachokey/SunScrape for Florida (pushed 2025-11). [seen in GitHub search]
  - Commercial: Plural (https://pluralpolicy.com/, site loads) focuses on legislation; state money data offerings not verified.
- **Gap hypothesis:** From January 2027 there may be no free, queryable, cross-state itemised contribution database with an API. The gap exists because the incumbent's cost structure was manual; an automation-first rebuild has not been attempted in the open.
- **Possible product angle:** An open, automation-first successor for a defined slice: start with 8 to 12 large states, publish a common schema, per-state adapters with freshness monitors, probabilistic donor/employer entity resolution, and bulk Parquet plus an API. Position it as infrastructure others can extend state by state.
- **Who would use it:** Statehouse reporters (States Newsroom outlets, CalMatters, Texas Tribune and similar), political scientists who relied on NIMSP data, state ethics watchdogs, ballot-measure researchers.
- **News hook:** The country's only 50-state money-in-politics database goes dark weeks after the 2026 midterms.
- **Biggest kill risk:** Maintenance is the reason the incumbent died; a side project that covers ten states and then rots helps no one. Also possible that OpenSecrets' retained data, a university, or a funded newsroom consortium fills the hole in 2027. Must be checked by search.
- **Scores (1-5):** impact 4 (core data for state-level accountability) / gap 4 (incumbent exiting; alternatives partial) / recognition 4 / adoption 4 (no procurement; users are already orphaned) / sophistication 4 (multi-source ETL, entity resolution, monitoring) / feasibility 2 (breadth and upkeep exceed a three-month solo build).

### D10-04. No federal campaign-finance enforcer with a quorum; scam PACs and recurring-donation traps go unpoliced
- **Origin:** own discovery
- **Problem in plain terms:** The FEC needs four commissioners to open investigations, issue penalties, write rules or give advisory opinions. It has two. The commission itself has told Congress it lacks authority over PACs that raise money on false promises and over pre-checked recurring-donation boxes. Detection therefore falls to reporters and watchdogs reading raw filings.
- **Concrete example:** The FEC describes committees where 90 percent or more of spending goes to vendors tied to the committee's own officers and 10 percent or less to any candidate support. Those patterns are visible in public filings but nobody scores all committees for them.
- **Who has acknowledged it:**
  - FEC commissioners page: two sitting commissioners (one "acting as Chair"); the others' terms ended January, February, April and October 2025. https://www.fec.gov/about/leadership-and-structure/commissioners/ [OPENED 2026-12-18]. The four-vote requirement is statutory (from memory; the FEC's own 2019 release on working without a quorum is listed at https://www.fec.gov/updates/?update_type=press-release&search=quorum [OPENED]).
  - FEC Legislative Recommendations 2024 (approved 2024-12-12, the last full commission): asks Congress to prohibit fraudulent PAC practices, notes an FBI warning of rising reports, asks for affirmative consent for recurring contributions, and makes conduit-report itemisation its top priority. https://www.fec.gov/documents/5614/legrec2024.pdf [OPENED, text extracted]
- **Still unresolved as of late 2026?** Yes for quorum (VERIFIED from the FEC page). Whether Congress acted on the recommendations: not checked; INFERENCE that it has not, since the agency could not even meet.
- **How professionals handle it today:** Reporters and groups such as Campaign Legal Center and OpenSecrets (from memory) pull filings for a suspect committee by hand and compute vendor shares in spreadsheets; complaints filed with the FEC cannot be voted on.
- **Why it remains unresolved:** Appointments are political; the statute lacks a scam-PAC prohibition; the FEC has no authority to act on recurring-donation consent; no one is tasked with systematic screening.
- **Can software from an outsider help?** Partly. Software cannot enforce, but it can screen every committee every quarter and hand reporters and prosecutors a ranked, documented list. It cannot establish intent.
- **Public data and access:**
  - OpenFEC API, https://api.open.fec.gov/v1/ (free key; DEMO_KEY works): committee totals with 93 fields including receipts, operating expenditures, candidate contributions, independent expenditures. [CHECKED: 3,298 non-qualified PACs with 2026-cycle totals; 17,317 non-qualified PAC registrations]
  - FEC bulk data (itemised receipts and disbursements, vendor names and purposes), https://www.fec.gov/data/browse-data/?tab=bulk-data [CHECKED: page loads; files not downloaded]
- **Existing solutions found (first pass):**
  - FEC website and OpenSecrets committee profiles: per-committee views, no fraud-pattern scoring (OpenSecrets pages not opened).
  - Journalistic one-offs on individual scam PACs (from memory; not searched).
  - GitHub: nothing relevant for "scam pac"; one small donor-matching tool for "fec donor entity resolution". [CHECKED]
  - I could not run a web search for an existing scam-PAC index; treat the gap as unconfirmed.
- **Gap hypothesis:** The FEC published the signature of the problem but no one has operationalised it across all committees with transparent metrics. Reasons: itemised disbursement data is messy (vendor names need entity resolution), and labelling a named committee is legally sensitive.
- **Possible product angle:** A "PAC spending-integrity screen": for every non-connected PAC, compute candidate-support share, fundraising-cost share, vendor concentration, officer-vendor links (shared addresses and names across filings), small-donor age proxies and refund rates, then publish metrics with filing links, not verdicts. Add detection of abnormal recurring-charge patterns per donor (aggregated, no donor names).
- **Who would use it:** Campaign-finance reporters (national desks, OpenSecrets News, local TV investigators), Campaign Legal Center and CREW analysts, state attorneys general consumer-protection units, U.S. Attorney offices, AARP fraud teams.
- **News hook:** With the federal election watchdog unable to meet for the entire 2026 cycle, an open screen shows which PACs spent almost nothing on candidates.
- **Biggest kill risk:** Defamation and fairness: metrics can flag legitimate start-up or direct-mail-heavy committees. Must present ratios and filings, never labels. Second: an incumbent index may exist that I could not search for.
- **Scores (1-5):** impact 4 (enforcement vacuum; elderly donors harmed per FEC) / gap 3 (unconfirmed without search) / recognition 5 / adoption 4 (public site, no permission needed) / sophistication 4 (vendor entity resolution, anomaly scoring, careful statistics) / feasibility 4 (data verified and free).

### D10-05. Federal FOIA: record demand, record backlog, fewer staff
- **Origin:** own discovery
- **Problem in plain terms:** Requests keep rising while the staff who answer them shrink, so the queue of overdue requests grows every year.
- **Concrete example:** FY2025: 1,707,197 requests received (a record, up 13.7%), 1,635,055 processed, 339,671 backlogged at year end (up 27% from 267,056), backlogged appeals 11,652 (more than double FY2024's 5,382), full-time FOIA staff 4,823 (down from 5,628), total cost $661M (down from $723M).
- **Who has acknowledged it:**
  - DOJ Office of Information Policy, "FY 2025 Annual FOIA Report Summary", https://www.justice.gov/oip/media/1450791/dl?inline, and FY2024 summary, https://www.justice.gov/oip/media/1398111/dl?inline [OPENED: PDFs downloaded and text extracted; all figures above VERIFIED]
  - GAO-24-106535 (March 2024): backlog rose across FY2013-2022; drivers were request complexity, staffing and litigation; none of 14 required backlog-reduction plans had timelines. All four recommendations are now closed as implemented (guidance and a template issued August 2025). https://www.gao.gov/products/gao-24-106535 [OPENED]
  - NARA FOIA Advisory Committee remains active with a 2026-2028 term and December 2026 meetings. https://www.archives.gov/ogis/foia-advisory-committee [OPENED]
- **Still unresolved as of late 2026?** Yes. GAO's recommendations are closed on paper while the backlog grew 27% in the following year.
- **How professionals handle it today:** Agency FOIA offices use commercial case-management and e-discovery review tools; requesters use FOIA.gov, MuckRock, and litigation.
- **Why it remains unresolved:** Funding and staffing, growth in first-party requests (five agencies receive 84% of volume), litigation diverting staff, and records systems not built for retrieval.
- **Can software from an outsider help?** Mostly no on the agency side (procurement, security authorisation, sensitive records). Partly on the outside: analysis of annual-report data, better request routing, or reuse of already-released records to avoid duplicate requests.
- **Public data and access:**
  - FOIA.gov annual-report data and API, https://www.foia.gov/data.html and https://api.foia.gov (JSON:API). [CHECKED: agency-component query returned data with DEMO_KEY]
  - DOJ OIP report summaries (PDF). [CHECKED]
  - Agency FOIA logs and reading rooms: scattered, per agency. [NOT CHECKED]
- **Existing solutions found (first pass):** FOIA.gov (government portal and data tool) [OPENED]; MuckRock [NOT OPENED]; FOIA Project at TRAC for litigation, https://www.foiaproject.org/ [connection failed]; commercial case-management vendors.
- **Gap hypothesis:** The measured problem is well served with dashboards; the unsolved part is inside agencies. I see no strong outsider wedge beyond what D10-01 and D10-02 already cover.
- **Possible product angle:** If pursued at all: a cross-agency index of FOIA logs and already-released records so requesters can find prior releases instead of filing again. Likely overlaps MuckRock.
- **Who would use it:** Requesters, FOIA public liaisons, OGIS staff.
- **News hook:** Record backlog with 14% fewer staff in one year (the numbers are the story; the tool is not).
- **Biggest kill risk:** Not software-solvable from outside; saturated on the measurement side.
- **Scores (1-5):** impact 4 / gap 2 / recognition 3 / adoption 2 / sophistication 3 / feasibility 2.

### D10-06. Inspector-general system: long vacancies and a measurable drop in published oversight
- **Origin:** seed lead
- **Problem in plain terms:** Many inspector-general posts have been empty for nearly two years or far longer, and the number of IG reports reaching the public has fallen. Congress and the public have no routine measure of what oversight has stopped happening.
- **Concrete example:** Oversight.gov's own vacancy table lists 26 vacant IG posts. Eight show exactly 690 days (Interior, State, HUD, EPA, Transportation, Energy, Education, OPM), consistent with late January 2025; ten are older, including 2,728 days at Treasury and 1,472 at NSA. Counting reports by issue date on the same site gives 2,930 for 2024, 2,262 for 2025 and 2,133 so far for 2026.
- **Who has acknowledged it:**
  - CIGIE via Oversight.gov: IG vacancy table with days vacant and nomination status. https://www.oversight.gov/about/inspectors-general-vacancies [OPENED]
  - CIGIE via Oversight.gov: 11,966 open recommendations (about 3K under one year, 6K one to five years, 2K over five years). https://www.oversight.gov/reports/recommendations [OPENED]
  - January 2025 removals of inspectors general and the October 2025 Oversight.gov funding lapse: coordinator lead and general knowledge. [NOT OPENED: no search available]
  - POGO maintains an IG vacancy tracker (from memory). [NOT OPENED: 403]
- **Still unresolved as of late 2026?** Yes for vacancies (VERIFIED). The site itself is back and now also hosts CIGIE (VERIFIED). The report-count decline is my own tally: 2022: 2,470; 2023: 2,709; 2024: 2,930; 2025: 2,262; 2026 to date: 2,133; January-November 2024: 2,697 versus 2,063 for the same months of both 2025 and 2026. The identical 2,063 is a genuine coincidence: I re-ran the queries and the sub-periods differ (January-June 2025: 1,233; January-June 2026: 1,081; December 2025: 199; December 2026 so far: 70). Caveats: these are posting counts, not a controlled measure; uploads lag; the 2025 shutdown may have delayed posting; I did not break the totals down by office.
- **How professionals handle it today:** Congressional staff and reporters read individual reports and semiannual reports; watchdog groups keep vacancy lists by hand.
- **Why it remains unresolved:** Appointments and removals are political; litigation over removals; no entity is charged with measuring oversight output; Oversight.gov has search filters but I found no export link or API on the reports page.
- **Can software from an outsider help?** Partly. Software cannot fill vacancies or restore independence. It can quantify output by office, topic and report type, compare published work against each office's announced work plan, and track ageing recommendations.
- **Public data and access:**
  - Oversight.gov federal reports search, https://www.oversight.gov/reports/federal: 36,818 reports, filterable by issue date, submitting OIG, agency reviewed and type through URL parameters; HTML only, 10 to 50 per page. [CHECKED]
  - Oversight.gov state and local reports: 1,114. [CHECKED]
  - Open recommendations listing. [CHECKED]
  - Individual OIG sites for work plans and semiannual reports. [NOT CHECKED]
- **Existing solutions found (first pass):** Oversight.gov itself (search and summary charts); POGO vacancy tracker [not opened]; trade-press coverage. No output-tracking tool found, but I could not search.
- **Gap hypothesis:** Vacancy lists exist; a rigorous, office-by-office measure of oversight output and of planned-versus-delivered work does not appear to. It is unbuilt because it is tedious extraction across 70-plus offices and nobody is assigned to do it.
- **Possible product angle:** An "oversight output monitor": scrape and structure all reports and recommendations, classify by topic and type with an LLM, detect per-office breaks after leadership changes with interrupted time-series methods, match published reports against announced work plans, and publish ageing of high-dollar recommendations.
- **Who would use it:** House and Senate oversight committee staff, POGO and CREW analysts, GAO-watchers in the trade press (Government Executive, Federal News Network), national reporters covering the IG removals.
- **News hook:** Hard numbers on how much federal watchdog work disappeared after the 2025 removals, office by office.
- **Biggest kill risk:** It is a dashboard unless the analysis is rigorous; counts are confounded by posting lags, shutdowns and normal variation. Attribution to the removals would be an inference that needs careful statistics.
- **Scores (1-5):** impact 5 (core institutional function) / gap 3 (vacancy trackers exist; output analysis not found) / recognition 4 / adoption 4 / sophistication 3 / feasibility 5.

### D10-07. Legally required reports to Congress: no public way to see which ones never arrived
- **Origin:** own discovery
- **Problem in plain terms:** Statutes require agencies to send Congress thousands of reports. A 2022 law tells agencies to deposit them with GPO for publication. The public portal shows what was submitted, but nothing lists what is missing.
- **Concrete example:** The House Clerk's January 2025 list of required reports runs 476 pages; a rough text parse finds on the order of 3,000 entries. GPO's Congressionally Mandated Reports collection holds 1,293 documents in total since the law took effect in December 2022, and recent additions are mostly routine annual financial reports.
- **Who has acknowledged it:**
  - Congress, by statute: the Access to Congressionally Mandated Reports Act (Pub. L. 117-263, sections 7241-7248) requires electronic submission to GPO and a public table of reports submitted on time and late. GovInfo help page, https://www.govinfo.gov/help/cmr [OPENED]
  - GovInfo also states that not all mandated reports are in scope of the Act. [OPENED]
  - Clerk of the House, "Reports to be Made to Congress", H. Doc. 119-4 (2025-01-03), https://www.govinfo.gov/content/pkg/CDOC-119hdoc4/pdf/CDOC-119hdoc4.pdf [OPENED: downloaded, 476 pages]
  - I found no GAO, CRS or committee statement on compliance levels because I could not search. Acknowledgment of a compliance problem is therefore INFERENCE from the two counts, not a cited finding.
- **Still unresolved as of late 2026?** Unclear. The portal is live and receiving documents today (VERIFIED: items modified 2026-12-18). Whether the low count reflects non-compliance, scope exclusions or one-time requirements is untested.
- **How professionals handle it today:** Committee staff track their own reporting requirements in spreadsheets and chase agencies by email; outside researchers file FOIA requests for reports.
- **Why it remains unresolved:** The Clerk's list is a typeset PDF without identifiers or due dates in machine-readable form; many requirements are conditional, expired or classified; nobody reconciles the two lists.
- **Can software from an outsider help?** Yes for reconciliation and monitoring; no for compelling submission.
- **Public data and access:**
  - GovInfo API, collection CMR, https://api.govinfo.gov (api.data.gov key; DEMO_KEY works): 1,293 packages with titles and metadata. [CHECKED]
  - GPO table of on-time and late submissions (CSV and JSON per the help page). [NOT CHECKED: download URL not located]
  - H. Doc. 119-4 PDF (1.9 MB) and earlier editions (118-4, 117-4). [CHECKED]
- **Existing solutions found (first pass):** GovInfo CMR collection and its timeliness table (submitted reports only). No tracker of missing reports found; not searched on the web.
- **Gap hypothesis:** Nobody has turned the Clerk's list into structured requirements (agency, statute, frequency, recipient) and matched it against what agencies actually filed. It needs careful legal-text parsing and fuzzy matching, and the answer may embarrass agencies of every administration.
- **Possible product angle:** A "missing reports" ledger: parse the Clerk's list into structured obligations with an LLM plus validation, infer recurrence and due dates, match against CMR submissions and agency websites, and publish per-agency compliance with confidence levels and the statutory citation for each gap.
- **Who would use it:** Committee oversight staff, CRS analysts, the congressional-modernisation community, beat reporters looking for overdue reports on their agencies.
- **News hook:** A ledger of reports that federal law required and Congress never received.
- **Biggest kill risk:** The premise may be weaker than the raw counts suggest (out-of-scope, expired or sunset requirements), and absence from GPO does not prove a report was not sent to a committee. Recognition is modest outside Washington.
- **Scores (1-5):** impact 3 / gap 4 / recognition 3 / adoption 4 / sophistication 3 / feasibility 4.

### D10-08. Lobbying disclosure: missing revolving-door disclosures and stalled enforcement referrals
- **Origin:** own discovery
- **Problem in plain terms:** Lobbyists must disclose earlier jobs in Congress or the executive branch. GAO's audit sample shows about one in five quarterly reports lists a lobbyist who did not fully do so, and most non-filing referrals to prosecutors sit unresolved.
- **Concrete example:** GAO estimated that 21% of quarterly reports listed lobbyists who did not fully disclose prior covered positions; of 3,566 referrals for failure to file from 2015 to 2024, about 63% were still pending as of December 2024.
- **Who has acknowledged it:**
  - GAO, "2024 Lobbying Disclosure: Observations on Compliance with Requirements", GAO-25-107523, https://www.gao.gov/products/gao-25-107523 (2025-04-01) [OPENED]
- **Still unresolved as of late 2026?** Probably (INFERENCE): this is a recurring annual finding. The 2025-cycle GAO report was not located.
- **How professionals handle it today:** GAO audits a small random sample each year; the Clerk and Secretary refer non-filers; reporters check individual lobbyists against commercial staff directories.
- **Why it remains unresolved:** Self-reporting with little verification; enforcement depends on one U.S. Attorney's office; no public system cross-checks filings against employment records.
- **Can software from an outsider help?** Partly. Record linkage between lobbyist names and public congressional payroll data can flag likely omissions at scale, but name matches are probabilistic and executive-branch staff rosters are thin.
- **Public data and access:**
  - LDA.gov REST API, https://lda.gov/api/v1/ (documented at https://lda.gov/api/redoc/v1/): filings with per-lobbyist `covered_position` text. [CHECKED: 84,751 filings for filing year 2026]
  - House Statement of Disbursements, quarterly CSV with staff names and titles, https://www.house.gov/the-house-explained/open-government/statement-of-disbursements [CHECKED: July-September 2026 CSV links present]
  - Senate staff pay: published in the Secretary's report as PDF (from memory). [NOT CHECKED]
- **Existing solutions found (first pass):** OpenSecrets Revolving Door database (from memory) [NOT OPENED]; LegiStorm, commercial staff-history data (from memory) [NOT OPENED]; LDA.gov search itself.
- **Gap hypothesis:** GAO measures the rate on a sample; nobody publishes filing-level flags. Possible reason: the commercial incumbents sell the underlying staff histories, and public flags invite disputes.
- **Possible product angle:** A linkage audit: match every registered lobbyist to House and Senate payroll histories, score match confidence, and list filings where a high-confidence prior covered position is absent from the disclosure, with evidence links and a correction channel.
- **Who would use it:** Influence reporters, the Clerk's and Secretary's LDA compliance staff, GAO's audit team, ethics nonprofits.
- **News hook:** GAO says one in five; here are the filings.
- **Biggest kill risk:** False matches on common names become accusations against named people; the definition of "covered position" depends on pay level and dates that public payroll data only approximates. Incumbents (OpenSecrets, LegiStorm) may already cover most of the value.
- **Scores (1-5):** impact 3 / gap 3 / recognition 3 / adoption 3 / sophistication 4 / feasibility 3.

### D10-09. Fake, mass and machine-written public comments on federal rules
- **Origin:** seed lead
- **Problem in plain terms:** Agencies must consider public comments on proposed rules but do not verify who sent them. Campaigns can submit comments under other people's names or generate them by machine, and agencies struggle to tell.
- **Concrete example:** GAO surveyed people whose email addresses were attached to comments at ten agencies: 5% to 30% said they had not submitted the comment.
- **Who has acknowledged it:**
  - GAO-21-103181, "Federal Rulemaking: Selected Agencies Should Fully Describe Public Comment Data and Their Limitations" (September 2021): finding above; all 10 recommendations now closed as implemented. https://www.gao.gov/products/gao-21-103181 [OPENED]
  - ACUS Recommendation 2021-1: defines mass, computer-generated and falsely attributed comments and notes agencies may be unable to distinguish machine-written from human comments; recommends flagging, separate storage and CAPTCHA-type tools. https://www.acus.gov/document/managing-mass-computer-generated-and-falsely-attributed-comments [OPENED]
  - GSA: the Regulations.gov API still has no bulk download and strict paging. https://open.gsa.gov/api/regulationsgov/ [OPENED]
- **Still unresolved as of late 2026?** Unclear. The GAO recommendations concerned disclosure of data limits and are closed. I could not search for 2025-2026 evidence on LLM-generated comment campaigns. INFERENCE: detection is harder now than when ACUS wrote, because LLM text is not duplicate text.
- **How professionals handle it today:** Agencies de-duplicate near-identical form letters with vendor tools and sample the rest; researchers analyse single dockets by hand.
- **Why it remains unresolved:** No identity verification by design (anonymous comment is permitted); detection of varied machine text is technically hard; agencies have little incentive to publicise manipulation.
- **Can software from an outsider help?** Partly. An outsider can measure and expose coordinated or synthetic campaigns across dockets; cannot change agency intake.
- **Public data and access:**
  - Mirrulations mirror on AWS Open Data: about 27 million items, extracted PDF text, hourly updates, public-domain mark, `s3://mirrulations` readable without an account. https://registry.opendata.aws/mirrulations/ [OPENED; bucket listing CHECKED: `raw-data/`, `derived-data/`, `inventory/`]
  - Regulations.gov v4 API (api.data.gov key; DEMO_KEY works). [CHECKED: comments posted since 2026-01-01 include 537,287 for the Forest Service and 224,532 for CMS]
- **Existing solutions found (first pass):** Mirrulations (data only; listed usage is a sentiment tutorial) [OPENED]; jayqi/mirrulations-cli and a Parquet conversion (2025) [GitHub]; several single-docket student analyses [GitHub]; commercial comment-analysis vendors serving agencies (from memory, not verified). No cross-docket authenticity monitor found.
- **Gap hypothesis:** Bulk data now exists but nobody runs continuous, cross-docket detection of templated, paraphrased or synthetic campaigns. It is hard (paraphrase clustering at tens of millions of documents, stylometric and timing signals, no ground truth).
- **Possible product angle:** A comment-authenticity observatory on top of Mirrulations: embedding-based campaign clustering, burst and submission-channel analysis, LLM-paraphrase detection with stated error rates, and docket-level reports ahead of final rules.
- **Who would use it:** Regulatory reporters, ACUS and academic administrative-law researchers (GW Regulatory Studies Center and similar), agency docket managers, litigators challenging or defending rules.
- **News hook:** Precedent exists: independent analyses of the 2017 net-neutrality docket drew national coverage (from memory). A 2026 equivalent would show how much of a major docket was machine-made.
- **Biggest kill risk:** No ground truth, so claims of "fake" are contestable; mass comments are legitimate participation and must not be conflated with fraud. Current salience is unverified.
- **Scores (1-5):** impact 3 / gap 3 / recognition 4 / adoption 3 / sophistication 5 / feasibility 4.

### D10-10. Broadcast political-ad contracts locked in PDFs (FCC public files)
- **Origin:** seed lead
- **Problem in plain terms:** TV stations upload political ad contracts and invoices to the FCC as PDFs in many layouts. The totals that would show who is buying airtime where are not available as data except from a commercial tracker.
- **Concrete example:** One independent project crawled about 1,000 stations for the 2026 cycle and ended with 195 GB of raw PDFs and a 415 MB database.
- **Who has acknowledged it:**
  - Two independent developers built extraction pipelines in 2026, which is itself evidence the data is not otherwise usable: r0shi/adfall, https://github.com/r0shi/adfall, and sh-patterson/fcc-opif-extractor, https://github.com/sh-patterson/fcc-opif-extractor [both OPENED]
  - FCC developer page offers APIs but documents no political-file data standard. https://publicfiles.fcc.gov/developer [OPENED]
  - FCC consent decrees with station groups over political-file lapses around 2020, and earlier ProPublica and Sunlight efforts (from memory). [NOT OPENED]
- **Still unresolved as of late 2026?** Partly. The FCC still takes PDFs (INFERENCE from the two projects' designs), but working open pipelines now exist.
- **How professionals handle it today:** Campaigns and newsrooms buy AdImpact data (from memory); reporters open individual station folders by hand.
- **Why it remains unresolved:** The FCC never mandated structured filing; station traffic systems export different layouts; scanned and handwritten forms.
- **Can software from an outsider help?** Yes, and outsiders already have.
- **Public data and access:**
  - FCC OPIF API, https://publicfiles.fcc.gov/api/ (free; facility search endpoint answered; a keyword-search endpoint demanded an entity id). [CHECKED]
  - Scale per adfall README: about 1,000 stations with political buys, 195 GB of PDFs for one cycle. [OPENED]
- **Existing solutions found (first pass):**
  - adfall: national 2026 crawl, map by signal contour, buyer roll-ups, ad-video matching; ran live through the midterms; mothballed 2026-12-10 with a handoff runbook. [OPENED]
  - fcc-opif-extractor: CLI with regex, OCR and LLM fallback; excludes radio, low-power TV and invoice reconciliation. [OPENED]
  - AdImpact: commercial, paid (from memory). [NOT OPENED]
  - Sunlight-era tools (2013-2014) are dead. [GitHub]
- **Gap hypothesis:** Small. Remaining wedges are radio and cable files, invoice-versus-order reconciliation, and a maintained public dataset between cycles.
- **Possible product angle:** Not recommended as a fresh build. If pursued, contribute to or revive the mothballed open project for 2028 rather than start over.
- **Who would use it:** Local political reporters, campaign-finance researchers, state party staff.
- **News hook:** Weak until the 2028 cycle.
- **Biggest kill risk:** Already built twice in the open this year, plus a commercial incumbent; next demand peak is 2028.
- **Scores (1-5):** impact 3 / gap 2 / recognition 4 / adoption 3 / sophistication 4 / feasibility 3.

---

## Leads checked and dropped

- **Federal dataset and web removals (rescue efforts):** saturated. Data Rescue Project is active (latest post 2026-12-15) with a discovery portal and university and ICPSR partners (https://www.datarescueproject.org/ [OPENED]); dataindex.us monitors federal data collections, information-collection change requests and terminations (https://dataindex.us/ [OPENED]); Harvard Library Innovation Lab runs a Data.gov archive (https://lil.law.harvard.edu/blog/2025/02/06/announcing-data-gov-archive/ [title loaded]). No unmet wedge identified without search.
- **Budget execution (apportionments, impoundments):** incumbent found. OpenOMB by Protect Democracy mirrors every public apportionment from FY2022, updated daily, with search (https://openomb.org/about [OPENED]). OMB's own site was reachable on 2026-12-18 (https://apportionment-public.max.gov/ returned HTTP 200, about 22 MB). Linking apportionments to actual obligations may still be open but belongs to the spending territory and was not examined.
- **Executive, congressional and judicial financial disclosures:** saturated on first pass. CourtListener hosts a judicial disclosures database (https://www.courtlistener.com/financial-disclosures/ [loaded]); Quiver Quantitative tracks congressional trades (page loaded); OGE and the House Clerk run official search sites (both loaded). Ethics-waiver tracking in 2025-2026 could not be researched without search.
- **Local-government meeting transparency:** saturated. Council Data Project, citymeetings.nyc and CivicSearch all load, and GitHub shows many recent single-city transcript projects (one pushed today).
- **FARA:** not established as an open problem. DOJ publishes daily bulk CSV and XML of registrants and document links (https://efile.fara.gov/ords/fara/f?p=API:BULKDATA [OPENED]); the substance stays in PDFs. Known incumbents (OpenSecrets Foreign Lobby Watch, a commercial newsletter) could not be opened, and I found no current acknowledgment source. Dropped for lack of evidence, not because it is solved.
- **State lobbying data:** folded into D10-03; FollowTheMoney's state lobbying tools disappear with the site. Not examined separately.
- **Inspector-general "Oversight.gov is down" angle:** resolved; the site is up and expanded. The surviving problem is D10-06.
- **State legislative hearing transparency (own idea):** not investigated; the obvious incumbent (CalMatters Digital Democracy) returned 403 and no acknowledgment source was opened.

## Observations

1. **The durable gaps are state and local.** Federal transparency data is heavily mirrored and monitored by funded nonprofits (apportionments, datasets, disclosures). State and local records, campaign finance and lobbying have fewer watchers and are losing one of the main ones on 2026-12-31.
2. **D10-01 and D10-02 share one corpus.** The same portal harvest supports both compliance statistics and the AI-request study. Together they form one project with two publishable outputs and a named academic audience that has said it wants this research.
3. **Vendor JSON is a quiet enabler and a fragility.** NextRequest's unauthenticated endpoints make the work possible today; Indiana's HB 1360 shows states moving toward CAPTCHAs and anti-scraping rules. A harvest done soon has archival value in itself.
4. **Name exposure is a live ethical issue.** Some portals publish requester names on every row. Any public dataset should strip them, and the inconsistency across cities is itself a finding.
5. **Accusation risk recurs.** D10-02 (AI-written), D10-04 (scam PAC), D10-08 (undisclosed positions) and D10-09 (fake comments) all produce labels about identifiable parties. Each needs to publish measurements and evidence, not verdicts.
6. **"Closed" GAO recommendations do not mean solved problems.** FOIA backlog guidance was issued and the backlog still rose 27%; comment-data disclosures were added and authenticity is still unverifiable.
7. **Indie developers are already active in this territory** (two FCC political-file pipelines in 2026). Late incumbent discovery is a real risk; GitHub search was a productive incumbent check.
8. **Search debt.** Because no web searches were possible, the kill stage should prioritise: an existing scam-PAC index; any announced successor to FollowTheMoney; MuckRock or Brechner work on portal-wide statistics; 2025-2026 reporting on AI-generated rulemaking comments; GAO or CRS work on mandated-report compliance.

## Sources consulted

Opened on 2026-12-18 (WebFetch or curl):
- https://www.followthemoney.org/ and /our-data/apis, /our-data/about-our-data, /our-data/whats-on-this-website/, /news/news-releases/
- https://www.opensecrets.org/api
- https://data.stanford.edu/dime
- https://www.fec.gov/about/leadership-and-structure/commissioners/
- https://www.fec.gov/documents/5614/legrec2024.pdf
- https://www.fec.gov/legal-resources/legislation/
- https://www.fec.gov/updates/?update_type=press-release&search=quorum
- https://api.open.fec.gov/v1/ (committees and totals endpoints)
- https://www.justice.gov/oip/reports-1
- https://www.justice.gov/oip/media/1450791/dl?inline (FY2025 summary PDF)
- https://www.justice.gov/oip/media/1398111/dl?inline (FY2024 summary PDF)
- https://www.gao.gov/products/gao-24-106535
- https://www.gao.gov/products/gao-21-103181
- https://www.gao.gov/products/gao-25-107523
- https://www.archives.gov/ogis/foia-advisory-committee
- https://www.foia.gov/data.html and https://api.foia.gov/api/agency_components
- https://brechner.org/foi/
- https://brechner.org/2026/11/02/scary-ai-crafted-requests-increasing-poorly-written/
- https://brechner.org/2026/04/16/hoosier-request-from-indiana-passes-law-thwarting-automated-out-of-state-request-bots/
- https://www.jou.ufl.edu/brechner/
- https://www.nfoic.org/ and https://www.nfoic.org/blogs/press-forward-grant/
- https://www.govtech.com/education/k-12/school-officials-suspect-ai-behind-burdensome-public-records-requests
- NextRequest portals: sanfrancisco, lacity, oaklandca, sandiego, nola, bart (`/client/requests`, `/client/requests/<id>`, `/client/requests/<id>/timeline`, `/client/documents`, `/robots.txt`)
- https://www.oversight.gov/ and /about/inspectors-general-vacancies, /about/oversightgov, /reports/federal (with date filters), /reports/recommendations, /reports/state-local
- https://www.govinfo.gov/help/cmr
- https://api.govinfo.gov/collections and /collections/CMR, /packages/CDOC-119hdoc4/summary (also 118hdoc4, 117hdoc4)
- https://www.govinfo.gov/content/pkg/CDOC-119hdoc4/pdf/CDOC-119hdoc4.pdf
- https://lda.gov/ and https://lda.gov/api/v1/filings/, https://lda.gov/api/redoc/v1/
- https://www.house.gov/the-house-explained/open-government/statement-of-disbursements
- https://efile.fara.gov/ords/fara/f?p=API:BULKDATA
- https://www.acus.gov/document/managing-mass-computer-generated-and-falsely-attributed-comments
- https://registry.opendata.aws/mirrulations/ and https://mirrulations.s3.amazonaws.com/ (bucket listing)
- https://open.gsa.gov/api/regulationsgov/ and https://api.regulations.gov/v4/comments
- https://publicfiles.fcc.gov/developer and https://publicfiles.fcc.gov/api/ (two endpoints)
- https://github.com/r0shi/adfall, https://github.com/sh-patterson/fcc-opif-extractor, https://github.com/danem/foiatool, https://github.com/biglocalnews/clean-scraper (READMEs or API metadata); GitHub repository search for 11 query strings
- https://openomb.org/about and https://apportionment-public.max.gov/
- https://www.datarescueproject.org/, https://dataindex.us/, https://lil.law.harvard.edu/blog/2025/02/06/announcing-data-gov-archive/
- https://thebulwark.com/p/open-government-nonprofits-are-dying-off-just-when-needed-most
- https://www.courtlistener.com/financial-disclosures/, https://www.quiverquant.com/congresstrading/, OGE disclosure search, https://disclosures-clerk.house.gov/FinancialDisclosure (load checks only)
- https://councildataproject.org/, https://citymeetings.nyc/, https://www.civicsearch.org/, https://pluralpolicy.com/ (load checks only)
- State campaign-finance pages for CA, TX, FL, IL, MN, MI (load checks only)

Attempted but blocked or failed (not used as evidence): muckrock.com, pogo.org, transparencyusa.org, calmatters.digitaldemocracy.org, opensecrets.org state and bulk-data pages, journals.flvc.org, gao.gov site search, foiaproject.org, civicplus.com terms page, publicreporting.elections.ny.gov.
