# Discovery notes: Cross-cutting lens: precedents and what earns recognition

Scout territory: D18, precedent-and-recognition lens (not a subject domain). Date: 2026-12-18.

**What I found.** Roughly 45 independent or small-team public-interest data projects were reviewed. The ones that reached professional users almost always did one of five things: replaced a missing or late official number, turned public-but-unusable records into a searchable file, ran one test across every jurisdiction, gave non-experts an expert's lookup, or tracked a fast-moving government action during a political rupture. Applying those five patterns to domains the other scouts did not cover (education, elections, drinking-water notices, disability access, workplace injury) produced six candidate problems. The two with the best evidence are a national record of boil-water advisories (EPA's own 2024 report to Congress says states do not have to report them and EPA resorted to web searches) and an open census of state and local government web accessibility ahead of the delayed 2027 and 2028 federal deadlines (only vendor samples and a self-reported state survey exist).

**How I searched, and the main limitation.** The shared WebSearch budget for this workflow turn was exhausted for nearly the whole session: 5 of about 23 search attempts returned results (one each on web accessibility, polling places and vouchers, two on boil-water advisories). Almost everything below was verified by opening known URLs directly (project About pages, Wikipedia via its API, GAO, EPA, Federal Register API, OSHA, state agency pages, GitHub's repository API). The consequence: **incumbent checks are weaker than the brief asked for.** Each candidate says what was and was not checked. The later kill-screen stage should treat every gap score here as provisional.

**Evidence labels used in this file**
- VERIFIED: I retrieved the page or file with curl and read the relevant text myself.
- VERIFIED-WF: opened through WebFetch (a small model's reading of the page); figures not re-confirmed with curl.
- SEARCH-RESULT ONLY: seen in a search result, page not opened.
- RECALL: from my background knowledge, not re-checked this session. Treat as a lead, not a fact.
- INFERENCE / SPECULATION: my reasoning, as labelled.

---

## Part 1. Precedent table

Columns: who started it and team size; problem; public data used; the asset or insight; time to first major press; first professional users; how sustained; what went wrong. Empty cells mean I did not establish the fact.

### 1A. Projects with at least one source opened this session

| Project | Founder and team | Problem addressed | Data | Key asset or insight | Start to first major press | Sustained by | What went wrong | Evidence |
|---|---|---|---|---|---|---|---|---|
| COVID Tracking Project | Two Atlantic journalists plus a data scientist; grew to about 30 paid staff and 250 to 300 volunteers | No unified official U.S. testing data | State health department pages, compiled daily by hand | A national daily series before the government had one | 9 days (started 7 Mar 2020; Politico used the data 16 Mar 2020) | The Atlantic, donations | Ended on purpose 7 Mar 2021 once federal data improved | VERIFIED-WF https://en.wikipedia.org/wiki/The_COVID_Tracking_Project |
| Real-Time Crime Index | AH Datalytics (Jeff Asher's firm, RECALL) | FBI national crime data arrive many months late (RECALL) | Monthly counts from 560 agencies covering 118.4 million people; data through Oct 2026 | A sample large enough to track the national trend with little lag | not established | Funder not stated on site | none found | VERIFIED-WF https://crimeindex.org/ |
| Murder Accountability Project | Thomas Hargrove (ex-Scripps reporter); all volunteers; formed 2015 from a 2010 reporting project | Unreported and unsolved homicides | FBI homicide reports plus FOIA to agencies; FOIA suit against Illinois State Police | Clustering algorithm that flags low-clearance clusters; validated by a real serial-killer case in Gary, Indiana | 2010 project; New Yorker profile Nov 2017 | Volunteers | Agencies withholding data; had to sue | VERIFIED-WF https://en.wikipedia.org/wiki/Murder_Accountability_Project |
| TRAC (Syracuse) | University-based nonprofit | Federal enforcement data not published | Agency records obtained through FOIA | Record-level federal enforcement data nobody else has | long-running | University, subscriptions (RECALL) | Recurring FOIA fights (RECALL) | VERIFIED (intro) https://en.wikipedia.org/wiki/Transactional_Records_Access_Clearinghouse |
| Watch Duty | John Mills (tech founder) and David Merritt; 48 staff and about 250 volunteers by 2025 | Official wildfire updates came about once a day | Radio scanners, agency feeds, NOAA and NWS; later rain and river gauges | Trained human reporters turning scanner traffic into vetted alerts | Launched Aug 2021; earliest cited national piece Wired, Aug 2022 (about 12 months) | Nonprofit; free app; paid professional tier | none documented; depends on unencrypted radio (INFERENCE) | VERIFIED-WF https://en.wikipedia.org/wiki/Watch_Duty |
| DeFlock | Will Freeman, Colorado; solo start, Oct 2024 | Nobody could see where license-plate cameras are | Crowdsourced locations in OpenStreetMap | A map every local reporter and council member can check | About 3 months to a legal fight | Volunteers | Flock cease-and-desist letter Jan 2025 (trademark) | VERIFIED-WF https://en.wikipedia.org/wiki/DeFlock |
| Grant Witness (formerly Grant Watch, RECALL on the rename) | Researchers and data scientists; dataset citation lists Ross, Delaney, Scott, Shan, Mairson | No single source on terminated federal research grants | Agency lists, court filings, submissions; NIH, EPA, CDC, NSF, SAMHSA, AHRQ, NOAA | Record-level, citable list during a rupture | not established | Fiscal sponsor (Raft Foundation) | none found | VERIFIED-WF https://grantwitness.org/ |
| Court Watch | Seamus Hughes (researcher and research journalist) plus one reporter | Newsworthy federal filings go unnoticed | PACER | A repeatable PACER search method that finds new cases early | not established | Paid subscriptions; site says PACER fees run to thousands of dollars a quarter | Cost of PACER | VERIFIED-WF https://www.courtwatch.news/about |
| judyrecords | Anonymous operator | Court records scattered across thousands of portals | 776.6 million cases as of 2026-12-17 | Sheer coverage in one search box | little press | API sales (inferred from contact list) | Must process suppression and expungement removals | VERIFIED-WF https://www.judyrecords.com/info |
| citymeetings.nyc | Vikram Oberoi, solo; launched Feb 2024 | Council hearings are hours of unindexed video | Public meeting video | AI transcription with human review so one person can publish | not established | A 2025 contract with the Charter Revision Commission | Single city; funding thin | VERIFIED-WF https://citymeetings.nyc/about |
| OpioidSettlementTracker | Christine Minhee, attorney, solo, pro bono; since 2019 on a Soros Justice Fellowship | Nobody tracked where settlement money goes | Settlement documents, state reports | Legal reading turned into a 50-state table | not established; later cited by NYT, WaPo, Last Week Tonight | Fellowship, then advising | Solo upkeep burden (INFERENCE) | VERIFIED-WF https://www.opioidsettlementtracker.com/about |
| GPSJam | John Wiseman, solo; July 2022 | GPS interference not visible to the public | Aircraft navigation-accuracy reports from ADS-B Exchange and airplanes.live | Reusing an existing open signal as a sensor | not established | Hobby | Depends on volunteer receiver networks | VERIFIED-WF https://gpsjam.org/about |
| Layoffs.fyi | Roger Lee, solo; 2020 | No count of tech layoffs | Press reports and company announcements | One running number, cited by NYT and WSJ | weeks (RECALL) | Side project | none found | VERIFIED (intro) https://en.wikipedia.org/wiki/Layoffs.fyi |
| Have I Been Pwned | Troy Hunt, solo; 4 Dec 2013 | People could not check breach exposure | Breach dumps | An expert lookup for non-experts | not established | Donations, enterprise API (RECALL) | Sole-maintainer strain (RECALL) | VERIFIED (intro) https://en.wikipedia.org/wiki/Have_I_Been_Pwned%3F |
| Gun Violence Archive | Michael Klein and Mark Bryant (retired systems analyst) | No timely incident-level gun violence data | Media and police reports | Daily incident catalogue | not established | Private funding (RECALL) | Definition disputes over "mass shooting" (RECALL) | VERIFIED (intro) https://en.wikipedia.org/wiki/Gun_Violence_Archive |
| Eviction Lab | Princeton lab | No national eviction data | Court records | First national dataset; used by journalists and policymakers | n/a (institutional) | University, foundations | Coverage gaps (RECALL) | VERIFIED (intro) https://en.wikipedia.org/wiki/Eviction_Lab |
| Free Law Project / CourtListener / RECAP | Michael Lissner and Brian Carver; 2013 | Federal court records behind a paywall | PACER via crowdsourced RECAP, court sites | Its data let the Wall Street Journal find 138 judicial conflict cases (2021) | years | Nonprofit, data services | PACER cost | VERIFIED (intro) https://en.wikipedia.org/wiki/Free_Law_Project |
| OpenSanctions | Friedrich Lindenberg; 2015 | Sanctions and PEP lists scattered | Official lists | Open-source entity matching; used by ICIJ | years | Company in Berlin, data licences | none found | VERIFIED (intro) https://en.wikipedia.org/wiki/OpenSanctions |
| Operation Serenata de Amor (Brazil) | Volunteer group; crowdfunded since Sept 2016 | Misuse of congressional expense reimbursements | Published reimbursement data | Anomaly detection over every receipt | months (RECALL) | Recurring crowdfunding; 600-person chat group | Low response from the legislature (RECALL) | VERIFIED (intro) https://en.wikipedia.org/wiki/Operation_Serenata_de_Amor |
| Dave's Redistricting App | Dave Bradlee | Redistricting tools were closed and costly | Census and election data | Free expert-grade tool | years | Volunteers (RECALL) | none found | VERIFIED (intro) https://en.wikipedia.org/wiki/Dave%27s_Redistricting |
| GovTrack | Joshua Tauberer, as a student hobby | Congress data unusable | Congressional records | First usable bill tracker | years | Ads, small revenue (RECALL) | none found | VERIFIED (intro) https://en.wikipedia.org/wiki/GovTrack |
| TheyWorkForYou / FixMyStreet (UK) | mySociety | Parliament record hard to search; street faults hard to report | Hansard; user reports | Scrape-and-republish with permalinks; reusable open-source platform | n/a | Charity | n/a | VERIFIED (intro) https://en.wikipedia.org/wiki/TheyWorkForYou |
| OpenCorporates (UK) | Chris Taggart and Rob McKinnon; 2010 | Company registries fragmented | 140 registries | Standardised open company data | years | Company, licences | n/a | VERIFIED (intro) https://en.wikipedia.org/wiki/OpenCorporates |
| Ushahidi (Kenya) | Volunteers after the 2007 election | No map of election violence | Crowd reports | Reusable crowd-mapping platform | weeks | Nonprofit | Verification of crowd reports | VERIFIED (intro) https://en.wikipedia.org/wiki/Ushahidi |
| Global Fishing Watch | Google, Oceana, SkyTruth; 2016 | Fishing activity invisible | Vessel AIS signals | Open signal reused as a sensor | at launch | Nonprofit | n/a (not small-team) | VERIFIED (intro) https://en.wikipedia.org/wiki/Global_Fishing_Watch |
| Bellingcat | Eliot Higgins, a blogger; July 2014; expanded to the U.S. in 2025 | Open-source evidence unused | Public imagery and data | Published methods others can repeat | months | Grants, training | Legal and security threats (RECALL) | VERIFIED (intro) https://en.wikipedia.org/wiki/Bellingcat |
| Stop AAPI Hate | Coalition; 2020 | No count of anti-Asian incidents | Self-reports | A number during a news cycle | weeks (RECALL) | Nonprofit | Self-reported data cannot be audited (INFERENCE) | VERIFIED (intro) https://en.wikipedia.org/wiki/Stop_AAPI_Hate |
| CHQPR rural maternity tracker | Small nonprofit policy centre | Official obstetric-unit data years late | Cost reports and hospital announcements | Current counts by state (144 rural units closed since end of 2020; data current to Oct 2026) | n/a | Nonprofit | Aggregate only; no hospital list on the page | VERIFIED-WF https://ruralhospitals.chqpr.org/Maternity_Care.html |

### 1B. Attention without durable professional use, or projects that ended

| Project | What happened | Lesson | Evidence |
|---|---|---|---|
| ICEBlock | Solo developer; built from April 2025; third most popular free iPhone app in July 2025 with about 95,200 users; removed from the App Store in Oct 2025 after the Justice Department urged Apple to act | Fast attention, no professional user base, total dependence on one platform | VERIFIED (intro) https://en.wikipedia.org/wiki/ICEBlock |
| ElonJet | Jack Sweeney; Twitter account created June 2020, reached about 530,000 followers, then suspended | Open-signal projects that target one powerful person get press and takedowns | VERIFIED (intro) https://en.wikipedia.org/wiki/ElonJet |
| Center for Public Integrity polling-place data | CPI and Stateline built the only open national polling-place file from more than 1,000 records requests; CPI laid off nearly all staff in 2024 and ceased operations in March 2025; repository last pushed Dec 2021 | Record-request-driven datasets die with their host | VERIFIED (GitHub API, Wikipedia intro); SEARCH-RESULT ONLY for the 1,000-requests figure (Stateline, Dec 2021) |
| Sunlight Foundation | Open-government nonprofit, 2006 to Sept 2020 | Funding monoculture; tools orphaned | VERIFIED (intro) https://en.wikipedia.org/wiki/Sunlight_Foundation |
| EveryBlock | Hyperlocal data site launched 2007 on a $1.1 million Knight grant; later closed (RECALL on closure) | Aggregation without a professional workflow does not hold users | VERIFIED (intro) https://en.wikipedia.org/wiki/EveryBlock |
| Citizen app | Venture-backed scanner-alert app; over five million users reported in 2020 | Consumer attention is not professional trust; accuracy controversies (RECALL) | VERIFIED (intro) https://en.wikipedia.org/wiki/Citizen_(app) |
| Civic Tech Graveyard | Lists 1,073 defunct civic-tech projects, 111 with post-mortems; cited causes include tools that never gained users and reliance on a few funders; Zillow's climate risk scores were dropped in 2025 after users called them inaccurate | The denominator of failures is large | VERIFIED-WF https://civictech.guide/listing-category/graveyard |
| PEPFAR Impact Counter | Modelled projection of deaths from aid cuts; site says figures are projections frozen at a one-year horizon | Modelled counters get cited but invite method disputes | VERIFIED-WF https://www.impactcounter.com/ (founder identity RECALL: an academic health economist) |

### 1C. Named in the brief or relevant, not re-verified this session (RECALL only)

46brooklyn (two Ohio pharmacists and analysts using Medicaid drug-price files); JustFix Who Owns What (NYC property and registration records linked to expose landlord portfolios); TankerTrackers (two-person firm using satellite imagery and AIS); K-12 School Shooting Database (David Riedman, solo); Police Scorecard and Mapping Police Violence (Samuel Sinyangwe and Campaign Zero; Campaign Zero launch 21 Aug 2015 is VERIFIED via Wikipedia intro); Jail Data Initiative (NYU, daily jail roster scraping); Data Liberation Project (Jeremy Singer-Vine, FOIA for datasets); Big Local News (Stanford); PowerOutage.us (small team scraping utility outage maps; site returned HTTP 403 to my fetch); ICE Flight Monitor (a retired volunteer's flight tracking later housed at an NGO); TransitMatters (Boston volunteers using transit feeds); FDAAA TrialsTracker (automated audit of legally required trial reporting); Atlas of Surveillance (EFF and students); Violation Tracker (Good Jobs First); Crowd Counting Consortium; National Zoning Atlas; OpenElections.

---

## Part 2. Predictor checklist

Base rates are rough counts over the roughly 45 projects above. This is a convenience sample of mostly survivors, so every rate is an upper bound on what a new project should expect. INFERENCE throughout.

### "Professionals actually use it"

1. **It supplies a number or record the professional already needs to cite, and the official source is missing or late.** About two thirds of the adopted projects (COVID Tracking, Real-Time Crime Index, TRAC, Gun Violence Archive, Eviction Lab, Grant Witness, CHQPR, Watch Duty). The user's workflow already has a slot for it.
2. **Record-level, downloadable and citable, with a stable method and a named maintainer.** Grant Witness publishes a suggested citation; TRAC and Free Law Project are cited in court and press. Dashboards without downloads rarely show up in professional work.
3. **Domain credibility on the team.** About 60 percent of founders were insiders or journalists (crime analyst, reporter, attorney, pharmacists, extremism researcher). Pure engineers succeeded mainly where the asset was technical: a reused signal (GPSJam), a lookup (Have I Been Pwned), a map (DeFlock), a counter (Layoffs.fyi), transcription (citymeetings.nyc).
4. **No permission needed to start using it.** Browser, no login, no procurement. True of nearly every adopted project; the paid tier, where one exists, came later (Watch Duty).
5. **A large timeliness or coverage advantage, not a marginal one.** Days versus never (COVID Tracking), minutes versus daily (Watch Duty), one search box versus thousands of portals (judyrecords).
6. **Upkeep for years.** Professional adoption usually trails launch by one to three years outside a crisis. Projects that depended on one host or one funder ended with it (CPI, Sunlight).
7. **National or clearly bounded coverage.** Partial, anecdotal coverage is discounted by professionals; a defined sample with a stated method is accepted (Real-Time Crime Index).
8. **A hook into a formal process.** Litigation exhibits (Grant Witness), budget and council hearings (DeFlock, OpioidSettlementTracker), dispatch and evacuation (Watch Duty).

### "A journalist writes about it"

1. **One headline number that updates.** Layoffs count, grants terminated, cities ending contracts, units closed.
2. **It lands during a rupture or disaster.** About one third of the sample got major press within three months, and nearly all of those launched into a live crisis (COVID, the 2025 grant terminations, the January 2025 Los Angeles fires, immigration raids). Otherwise one to three years.
3. **A local lookup at national scale.** Every local reporter can pull their own city or county (Police Scorecard, DeFlock, CHQPR's state table). This multiplies coverage.
4. **A powerful party objects.** Flock's cease-and-desist, Musk and ElonJet, the Justice Department and ICEBlock. Roughly a quarter of the sample faced a legal threat, takedown or data cut-off. It brings press and existential risk together.
5. **The founder story.** One person or a few volunteers doing what an agency could not.
6. **Journalists are themselves users.** Court Watch, TRAC and COVID Tracking are covered by citation rather than by profile.
7. **A finding confirmed by a concrete case.** The Murder Accountability Project's Gary, Indiana cluster.

### What went wrong, by frequency in the sample

- Single host or funder ends (CPI, Sunlight, EveryBlock): the most common cause of death.
- Platform or data-source dependency (App Store, Twitter, PACER fees, radio encryption, volunteer receiver networks).
- Accuracy disputes, mainly for modelled or crowd-reported numbers (PEPFAR counter, Zillow risk scores, Citizen, self-report trackers).
- Legal pressure (cease-and-desist, removal requests for sealed records).
- Success: the official source catches up and the project ends (COVID Tracking). Rare.

---

## Part 3. Archetypes and where the white space is

| Archetype | Precedents | White space examined | Result |
|---|---|---|---|
| A. Independent current version of a missing or late official statistic | COVID Tracking, Real-Time Crime Index, Gun Violence Archive, CHQPR | Boil-water advisories; rural obstetric closures; traffic deaths; homelessness counts | Boil-water advisories: open (D18-02). Obstetric closures: served by CHQPR. Others not verified. |
| B. Structured data from public but unusable records | judyrecords, Court Watch, Who Owns What, Free Law Project | Polling-place lists; voucher payments by school; special-education hearing decisions; utility commission dockets | Polling places (D18-03), vouchers (D18-04), special education (D18-06). Utility dockets: commercial incumbents. |
| C. One test run across every jurisdiction | Police Scorecard, Serenata de Amor, FDAAA TrialsTracker | Web accessibility of every state and local government; employer injury reporting | D18-01 and D18-05 |
| D. Expert lookup for non-experts | Have I Been Pwned, Who Owns What, DeFlock | Employer injury lookup (part of D18-05); "has my water system had advisories" (part of D18-02) | folded into the above |
| E. Tracker of a government action stream during a rupture | Grant Witness, OpioidSettlementTracker, litigation trackers | Federal scholarship tax credit roll-out from January 2027 (part of D18-04) | Others in this archetype are crowded (grant, layoff, litigation and data-removal trackers) |
| F. Reuse of an open signal as a sensor | GPSJam, Watch Duty, Global Fishing Watch | Not pursued: the obvious U.S. public-sector uses (flights, drones, scanners) are covered by other scouts or by incumbents | none |

---

## Problems

### D18-01. No independent measure of whether state and local government websites meet the federal accessibility rule
- **Origin:** own discovery
- **Problem in plain terms:** A 2024 Justice Department rule requires state and local government websites and apps to meet the WCAG 2.1 AA accessibility standard. In April 2026 the Department pushed the deadlines back a year. Nobody publishes a complete, independent measure of how many governments comply, so officials, advocates and the Department itself are arguing about readiness without data.
- **Concrete example:** A blind resident trying to pay a water bill or apply for a permit on a small city's site. The only national figures available are a vendor's scan of 158 big-city sites and a survey in which states rate themselves.
- **Who has acknowledged it:**
  - Justice Department, interim final rule, 20 Apr 2026: extends compliance to 26 Apr 2027 (population 50,000 or more) and 26 Apr 2028 (smaller entities and special districts); asks the public for information on how many governments are affected and on costs; says it could not quantify the delay's effect on benefits. Federal Register 2026-07663, https://www.federalregister.gov/documents/2026/04/20/2026-07663/ [OPENED: API abstract and full text via curl] VERIFIED
  - SBA Office of Advocacy, as summarised in that rule: small governments lack staff with the technical expertise to comply. Same source. VERIFIED
  - NASCIO survey reported by Route Fifty, 31 Aug 2026: most states call themselves partially or mostly compliant; 69 percent lack staff or resources to fix everything; 53 percent cannot support their localities. https://www.route-fifty.com/digital-government/2026/08/states-are-mostly-compliant-website-accessibility-rule-report-finds/415723/ [OPENED] VERIFIED-WF
  - National Federation of the Blind sued over the delay, per the same article. VERIFIED-WF
- **Still unresolved as of late 2026?** Yes. Deadlines are ahead (April 2027 and April 2028). ADA.gov shows the new dates. https://www.ada.gov/resources/2024-03-08-web-rule/ VERIFIED-WF
- **How professionals handle it today:** Each government buys or borrows a scanner for its own site. State CIOs self-report. Advocates and reporters rely on vendor press releases.
- **Why it remains unresolved:** Nobody's job. The Department enforces by complaint, not by survey. Vendors measure only where it helps sales.
- **Can software from an outsider help?** Yes for measurement. Websites are public and can be tested without permission. Software cannot fix the sites, and automated tests find only a minority of real barriers (a developer post in search results put it at 30 to 40 percent; SEARCH-RESULT ONLY).
- **Public data and access:**
  - CISA .gov domain list, https://raw.githubusercontent.com/cisagov/dotgov-data/main/current-full.csv, CSV. [CHECKED: 17,277 domains; 9,805 city, 3,069 county, 1,179 special district, 80 school district] VERIFIED. Many local governments do not use .gov, so this is a floor.
  - Census of Governments unit list for the full universe and population thresholds. [NOT CHECKED]
  - WCAG 2.1 AA test engines (axe-core, pa11y) are open source. RECALL
- **Existing solutions found (first pass):**
  - AccessLumens (vendor): 158 city sites scanned July 2026, 42 percent with at least one critical barrier; reported via a Clym/Stacker story, 20 Nov 2026. https://www.thegardenisland.com/syndicated/many-big-city-websites-still-have-accessibility-barriers-as-2027-deadline-nears [OPENED] VERIFIED-WF. Covers big cities only; method partly disclosed.
  - Recite Me (vendor): audit of 50 state homepages. SEARCH-RESULT ONLY
  - Silktide (vendor) guide to common government failures. SEARCH-RESULT ONLY
  - Center for Democracy and Technology with the American Foundation for the Blind: 37 local election sites. SEARCH-RESULT ONLY
  - WebAIM Million: annual scan of the top million homepages, not government-specific. VERIFIED-WF (cited in the Stacker story)
  - GitHub: two very recent zero-star efforts, sondeinc/daylight (free Section 508 audits) and krc-123/state-web-accessibility-title-ii (three program pages in 50 states). [CHECKED via GitHub API] VERIFIED
  - Federal sites have a government-run scanner (RECALL); it does not cover state and local sites.
- **Gap hypothesis:** No open-method, repeatable census covers counties, small cities, special districts and school districts, which are the entities the delay was justified by. Vendor samples are small, big-city and not reproducible.
- **Possible product angle:** A quarterly census: crawl each government's key task pages (pay, apply, contact, meeting agendas, PDFs), run automated checks plus scripted keyboard tests, hand-validate a random sample to estimate what automation misses, publish per-entity results and a national estimate with error bars.
- **Who would use it:** ADA coordinators and web managers in cities and counties; state CIO offices; disability-rights organisations and protection-and-advocacy agencies; Justice Department rule-writers reading comments; state and local government reporters.
- **News hook:** Deadlines in April 2027 and April 2028; a pending lawsuit; a number such as "share of U.S. counties whose payment page cannot be used by keyboard."
- **Biggest kill risk:** Vendors already feed the press with free scans; an automated score can be attacked as shallow; the rule could be weakened again; results could be used for mass demand letters, which governments would resent.
- **Scores (1-5):** impact 4 (access to public services for people with disabilities) / gap 3 (vendor samples exist, census does not) / recognition 4 (trade press already covers weaker versions) / adoption 5 (no permission needed) / sophistication 3 (scale crawling and a defensible estimator; not novel science) / feasibility 4.

### D18-02. Boil-water advisories: no national record, and many states do not track them
- **Origin:** own discovery
- **Problem in plain terms:** When tap water may be unsafe, the utility tells customers to boil it. There is no national list of these advisories. States are not required to report them to EPA, and some states keep no list at all.
- **Concrete example:** For its own report to Congress, EPA had to assemble 2021 advisories from 20 states' replies, state web pages, general Google searches and a list an outside group compiled from news stories. Of the advisories it found, 29.5 percent (1,190) appeared still open at the end of 2021 and the status of another 22.3 percent (899) could not be determined.
- **Who has acknowledged it:**
  - EPA, "National Occurrence and Causes of Boil Water Advisories in the United States: Report to Congress," EPA 810-R-24-003, May 2024 (required by the 2021 infrastructure law, section 50115): states are not required to report advisories to EPA; not all primacy agencies keep tracking databases, and those that exist are not always public. Copy at https://in.gov/idem/cleanwater/files/dw_report_bwa_congress.pdf [OPENED: PDF text extracted] VERIFIED
  - EPA Inspector General, report 19-P-0318, 25 Sep 2019: some state agencies do not track the need for or issuance of public notices; EPA lacks complete, nationally consistent information. https://www.epa.gov/office-inspector-general/report-epa-must-improve-oversight-notice-public-drinking-water-risks-better [OPENED: at-a-glance PDF] VERIFIED. Three of nine recommendations were unresolved at issuance.
- **Still unresolved as of late 2026?** Probably yes. The 2024 report was a one-time study and describes no ongoing collection. I found no later federal system. Not confirmed by search (budget exhausted).
- **How professionals handle it today:** State drinking-water staff keep their own lists or none. Researchers hand-code news articles (a GitHub repository documents coding 2015 advisories from a news database). Reporters cover advisories one at a time.
- **Why it remains unresolved:** No federal reporting requirement; advisories are often voluntary and precautionary; notices go out by press release, social media or door hangers; some states delete notices once lifted.
- **Can software from an outsider help?** Yes, partly. Collection, deduplication and linkage to water-system IDs are software problems. Completeness is not knowable, and small systems that post only on paper or social media will be missed.
- **Public data and access:**
  - State advisory pages, mixed formats. Mississippi lists current and released notices with dates and counties: https://msdh.ms.gov/page/23,0,148.html [CHECKED: live, entries dated Oct to Dec 2026] VERIFIED. Texas and Louisiana URLs I tried returned 404 and 403. [NOT CHECKED further]
  - EPA SDWIS for water-system IDs, population served and violations. RECALL; https://www.epa.gov/waterdata/safe-drinking-water-information-system SEARCH-RESULT ONLY
  - Local news and utility social media. No single access point.
- **Existing solutions found (first pass):**
  - Center for Accountability in Science: compiled a 2021 list from news articles, used by EPA. Named in the EPA report. VERIFIED. I did not establish whether it continues or who funds it.
  - GitHub: elidcook51/BoilWaterAdvisory (scraper, pushed Nov 2026, zero stars), plus single-city alert tools. [CHECKED via GitHub API] VERIFIED
  - TapWaterData (commercial site, operator not named): reads seven state advisory lists hourly (Alaska, Arkansas, Kansas, Maine, Missouri, Oregon, West Virginia) and shows current status; two of the seven feeds were failing or degraded when I looked; no history, system IDs, downloads or method described; funded by affiliate links, paid reports and data sales. https://www.tapwaterdata.com/boil-water-advisory [OPENED] VERIFIED-WF. This is the closest incumbent found: a consumer status page, not a record.
  - State map services exist in at least Alaska, Ohio and Oregon; Missouri's list excludes precautionary advisories. SEARCH-RESULT ONLY
  - One late search for a national tracker found no federal or nonprofit one. Still not checked: university groups, news-organisation trackers, Canadian or UK equivalents.
- **Gap hypothesis:** No maintained, open, national advisory record with start and end dates, cause and water-system ID. EPA's own difficulty is the evidence. A commercial consumer page covers live status for a handful of states.
- **Possible product angle:** Continuous collection from every state list that exists, plus news and utility posts for states without one; extraction of system, cause, dates and population; matching to SDWIS IDs; a repeat-offender and duration view; an open file researchers can cite.
- **Who would use it:** State drinking-water programs and their association; EPA Office of Water analysts; public-health researchers; infrastructure reporters; rural water associations; state revolving-fund staff ranking projects.
- **News hook:** "The government does not know how many Americans are told to boil their water each year." Long-running advisories lasting months or years in small systems.
- **Biggest kill risk:** Unknowable completeness; most advisories are precautionary main-break notices, so a raw count can mislead; an incumbent may exist that I could not search for.
- **Scores (1-5):** impact 4 (health; small systems; no national visibility) / gap 3 (EPA documents the absence of a record; one commercial live-status page exists; could be 4 after a fuller search) / recognition 4 / adoption 4 (open file, no permission) / sophistication 4 (heterogeneous sources, entity resolution, duration tracking) / feasibility 3 (many sources; phase by state).

### D18-03. Polling-place locations: the only open national file stops at 2020 and its publisher has closed
- **Origin:** own discovery
- **Problem in plain terms:** Where people vote changes between elections, and since 2013 many jurisdictions no longer need federal approval to move or close polling places. There is no national public file of polling-place addresses by election. The one open dataset ends with the 2020 general election.
- **Concrete example:** The Leadership Conference counted 1,688 closures between 2012 and 2018 across 757 formerly covered counties, and had to use public-records requests and local lists to do it.
- **Who has acknowledged it:**
  - Leadership Conference Education Fund, "Democracy Diverted" (2019): closure counts above; says precinct-level impact analysis takes significant time and resources. https://civilrights.org/democracy-diverted/ [OPENED] VERIFIED-WF
  - Stateline and Center for Public Integrity, Dec 2021: no national public database of past polling-place locations exists; their file needed more than 1,000 records requests. https://stateline.org/2021/12/13/new-data-tracks-polling-place-locations-for-37-states/ SEARCH-RESULT ONLY
- **Still unresolved as of late 2026?** Yes as far as I could check. github.com/PublicI/us-polling-places was last pushed 13 Dec 2021; the Georgia folder holds 2016, 2018 and 2020 only; 39 state folders. [CHECKED via GitHub API] VERIFIED. CPI ceased operations in March 2025. VERIFIED (Wikipedia intro). One search for a 2024 national file found none.
- **How professionals handle it today:** Litigators and researchers request lists county by county for the places they care about. Voter-facing lookup feeds exist near each election but are not archived as open history (RECALL).
- **Why it remains unresolved:** Locally controlled data in thousands of formats; the collecting newsroom closed; lookup providers are built for voters, not for history.
- **Can software from an outsider help?** Partly. Parsing, geocoding, matching sites across years and computing distance changes are software. Getting lists from jurisdictions that do not post them is records-request labour.
- **Public data and access:**
  - CPI/Stateline files, 2012 to 2020, CSV, open. [CHECKED] VERIFIED
  - Some counties and cities post their own files (examples in search results: Wake County, Baltimore). SEARCH-RESULT ONLY
  - 2022, 2024 and 2026 lists: state and county sites or records requests. [NOT CHECKED]
- **Existing solutions found (first pass):** CPI/Stateline (ended). EAC survey gives counts, not addresses (RECALL). Not checked: academic election labs, Democracy Works, commercial voter-file vendors, state-level advocacy trackers.
- **Gap hypothesis:** Nobody maintains the open historical file after 2020, across three federal elections that included large shifts to vote centres and consolidation.
- **Possible product angle:** Rebuild and extend the file for 2022 to 2026 starting with states that publish statewide lists; match sites across years; publish closures, moves and change in travel distance by block group; keep the pipeline ready for 2028.
- **Who would use it:** Voting-rights litigators and state advocacy groups; political scientists; election reporters; local election officials comparing themselves with peers.
- **News hook:** The 2028 cycle; any redistricting or consolidation fight. Weaker right now because the 2026 midterms have just passed.
- **Biggest kill risk:** Records-request workload for one person; an academic or commercial group may already hold 2022 to 2026 data; early voting and mail voting reduce how much election-day sites matter.
- **Scores (1-5):** impact 4 / gap 4 (verified orphaned; alternatives not fully searched) / recognition 3 (strong near elections, quiet now) / adoption 4 / sophistication 3 / feasibility 2 (data acquisition is the hard part).

### D18-04. Public money to private schools: no school-level national record as a federal tax-credit program starts in 2027
- **Origin:** own discovery
- **Problem in plain terms:** States pay for private schooling through vouchers, education savings accounts and tax-credit scholarships, and a federal tax credit for scholarship donations starts on 1 January 2027. There is no national record of which schools receive how much, and the federal survey that lists private schools is under strain.
- **Concrete example:** Wisconsin posts enrollment and payment history by program; other states publish annual PDFs or nothing at school level. A reporter comparing two states must rebuild the data by hand.
- **Who has acknowledged it:**
  - GAO-19-664, "Private School Choice: Accountability in State Tax Credit Scholarship Programs," Sept 2019: 22 programs in 17 states; over $1.1 billion donated and about 300,000 scholarships in 2017; only 4 programs required annual school audits; in Arizona and one Pennsylvania program, scholarship organisations confirm school compliance themselves. https://www.gao.gov/products/gao-19-664 [OPENED] VERIFIED-WF. Old; included because it is the federal baseline.
  - Treasury and IRS, temporary and proposed regulations, "Federal Scholarship Tax Credit," 2 Oct 2026: states elect in and certify scholarship organisations; organisations report donor information to the IRS; contributions may begin 1 Jan 2027. In the text I read, public reporting is limited to state lists of organisations; I found no requirement to publish school-level amounts (INFERENCE from keyword reading, not a full legal review). https://www.federalregister.gov/documents/2026/10/02/2026-20264/federal-scholarship-tax-credit and /2026-20277/ [OPENED: API abstracts and full text] VERIFIED
  - NCES Private School Universe Survey page: confidentiality assurances for the 2025-26 collection changed in May 2025 because of staffing changes at the Education Department. https://nces.ed.gov/surveys/pss/ [OPENED] VERIFIED. Latest public file is 2023-24.
  - Senate HELP Committee minority staff report (Ranking Member Sanders), "The Federal Privatization of K-12 Education," 27 Jan 2026. A partisan source; cited for what its staff had to do, not for its conclusions. Staff spent October 2025 to January 2026 hand-collecting data on 111 scholarship organisations and 1,604 partner private schools in 11 states from school websites and handbooks, and call it the first analysis of its kind. The report says a third of the sampled schools do not publicly list accreditation status, and that of 21 states with such programs, 10 require accreditation and 9 require student assessments. https://www.sanders.senate.gov/wp-content/uploads/01.26.26-Federal-Privatization-of-K12-Education-Report_final.pdf [OPENED: PDF text extracted] VERIFIED
  - Children's Equity Project at Arizona State University, "The Data and Policy Landscape of Education Vouchers," July 2026: a review of the data and research landscape; the landing page does not itemise data gaps. https://cep.asu.edu/resources/the-data-and-policy-landscape-of-education-vouchers [OPENED] VERIFIED-WF
- **Still unresolved as of late 2026?** Probably yes at school level. The federal rules are still being finalised (hearing notices on 12 Nov and 8 Dec 2026, VERIFIED via Federal Register API). One late search found state-level trackers and a single-state school-level database, but no national school-level file.
- **How professionals handle it today:** State-by-state requests and PDFs; advocacy dashboards at program level.
- **Why it remains unresolved:** Programs are state-run with different reporting laws; account-style programs pay families and vendors rather than schools; advocates on both sides publish selectively.
- **Can software from an outsider help?** Partly. Assembly and linkage are software; where a state publishes nothing at school level, only records requests help.
- **Public data and access:**
  - Wisconsin DPI enrollment and payment history pages for three programs: https://dpi.wi.gov/parental-education-options/choice-programs/data [CHECKED: pages live] VERIFIED; file contents not opened.
  - NCES PSS 2023-24 public-use file. [CHECKED: listed] VERIFIED
  - Arizona ESA page returned HTTP 403 to my fetch. [NOT CHECKED]
- **Existing solutions found (first pass):**
  - EdChoice "School Choice in America" dashboard: program-level. https://www.edchoice.org/school-choice-in-america-dashboard-scia/ [OPENED: page live] VERIFIED; advocacy source.
  - ProPublica private-school demographics database: exists (RECALL); returned HTTP 403, not opened.
  - Education Week "School Choice & Charters Tracker": state-level program coverage, and it is tracking state decisions on the federal credit. https://www.edweek.org/policy-politics/which-states-have-private-school-choice/2024/01 SEARCH-RESULT ONLY
  - Education Commission of the States 50-state comparison of private school choice rules (2024). https://www.ecs.org/50-state-comparison-private-school-choice-2024/ SEARCH-RESULT ONLY
  - A Florida school-by-school database, "Tracking the voucher revolution, school by school" (publisher not identified in the result). SEARCH-RESULT ONLY. Shows the idea works for one state.
  - The Senate staff dataset of 1,604 schools in 11 states (above): a one-off; I did not find it published as data.
  - Not checked: state auditors' compilations, think tanks, academic centres' internal datasets.
- **Gap hypothesis:** A linked national school-level file (dollars, enrollment, tuition over time, admissions conditions, accreditation, closures) does not appear to exist in open form; a Senate staff team had to build an 11-state version by hand in late 2025. Confidence is medium-low because the incumbent search was a single query.
- **Possible product angle:** Normalise every state's school-level payment data; link to the federal private-school list and to archived tuition pages; add the new federal program's state elections and certified organisations as they appear in 2027.
- **Who would use it:** Legislative fiscal analysts and state auditors; education reporters; researchers on school choice; advocates on both sides.
- **News hook:** First year of the federal credit; state opt-in decisions through 2027.
- **Biggest kill risk:** A newsroom or research centre already has it; the largest programs do not record dollars by school; the topic is polarised, so neutrality will be questioned.
- **Scores (1-5):** impact 4 / gap 3 (unverified) / recognition 5 / adoption 4 / sophistication 3 / feasibility 3.

### D18-05. Employer injury records: most required establishments once failed to file, and the new case-level data is barely used
- **Origin:** own discovery
- **Problem in plain terms:** Larger and higher-hazard workplaces must send injury summaries to OSHA each year, and since 2024 some must send details of each case. GAO found most covered establishments were not filing. The data OSHA does publish is detailed but sits as bulk downloads.
- **Concrete example:** GAO estimated that in 2018 about 212,000 of 459,000 covered establishments reported, so more than half did not.
- **Who has acknowledged it:**
  - GAO-21-122, "Workplace Safety and Health: Actions Needed to Improve Reporting of Summary Injury and Illness Data," Jan 2021: non-reporting of roughly 65, 58 and 54 percent in 2016 to 2018; OSHA cited 255 employers over about two years. Recommendation later closed as implemented; citations rose from 95 (2019) to 369 (2022). https://www.gao.gov/products/gao-21-122 [OPENED] VERIFIED-WF
  - OSHA's own data page warns of data-quality problems and notes many establishments must file summaries but not case details. https://www.osha.gov/Establishment-Specific-Injury-and-Illness-Data [OPENED] VERIFIED
- **Still unresolved as of late 2026?** Unclear. GAO's recommendation is closed, but 369 citations against a non-filing population in the hundreds of thousands suggests the gap persisted (INFERENCE). No post-2022 compliance estimate found. OSHA staffing and the status of the 2023 case-detail rule in 2026 were not checked.
- **How professionals handle it today:** Unions and labour researchers download the files and analyse one employer or industry at a time (RECALL). OSHA uses the data to target inspections (per GAO).
- **Why it remains unresolved:** Weak penalties; OSHA lacks a list of who should file; data-quality checks are limited.
- **Can software from an outsider help?** Yes for analysis and lookup; partly for non-filer detection, because the universe of covered establishments must be estimated and naming a "non-filer" wrongly would be an unfair accusation.
- **Public data and access:**
  - OSHA ITA summary data 2016 onward and case-detail data for 2023, 2024 and 2025 (2025 covers submissions 1 Jan to 31 Aug 2026), with injury-classification codes added. Free download. [CHECKED: page text] VERIFIED
- **Existing solutions found (first pass):**
  - OSHA's downloads and guides. VERIFIED
  - GitHub: three zero-star 2026 analyses (implausible-filing screen; warehouse benchmark across 34,750 establishments; industry-code validation over 1.46 million records). [CHECKED via GitHub API] VERIFIED
  - Not checked: union research groups, Good Jobs First, newsroom tools, commercial safety-benchmark vendors.
- **Gap hypothesis:** No public tool links establishments to parent companies, benchmarks each against peers, flags implausible filings and year-to-year disappearance, and makes the case narratives searchable.
- **Possible product angle:** Entity resolution to corporate parents; peer-adjusted rates with uncertainty; "stopped filing" and "implausibly low" flags stated as statistical signals, not accusations; search over case descriptions (heat, amputations, specific equipment).
- **Who would use it:** Labour reporters; union researchers and worker centres; state-plan OSHA analysts; plaintiff-side safety lawyers; procurement officers checking contractors.
- **News hook:** Heat, warehouses, meatpacking; any change to OSHA's reporting rule or staffing.
- **Biggest kill risk:** OSHA narrows or stops the release; an existing labour-research tool already does this; defamation risk if flags are worded as findings.
- **Scores (1-5):** impact 4 / gap 3 (unverified) / recognition 4 / adoption 4 / sophistication 4 (entity resolution, statistical flags, text) / feasibility 4.

### D18-06. Special-education hearing decisions are public but scattered state by state (low confidence)
- **Origin:** own discovery
- **Problem in plain terms:** Parents who dispute a school's special-education decision can go to a hearing. Decisions are published, with names removed, on each state's own site. Families and their advocates, who GAO found are outmatched by districts, have no free way to search across them.
- **Concrete example:** Texas and Pennsylvania each post decisions on separate agency pages with different layouts.
- **Who has acknowledged it:**
  - GAO-20-22, Nov 2019: 35,142 disputes filed in 2016-17; parents cited attorney and expert costs and feeling at a disadvantage against districts' knowledge and money; dispute activity was higher in wealthy districts. https://www.gao.gov/products/gao-20-22 [OPENED] VERIFIED-WF
- **Still unresolved as of late 2026?** Unclear. CADRE, the federally funded centre, now has a dashboard of counts through school year 2024-25 (https://www.cadreworks.org/national-data, VERIFIED), which covers numbers but not decision text. Federal special-education office staffing in 2026 was not checked.
- **How professionals handle it today:** Paid legal research services (RECALL: a commercial special-education law service is the standard); state-by-state browsing.
- **Why it remains unresolved:** Small market; fifty formats; privacy redaction varies.
- **Can software from an outsider help?** Yes for search and outcome statistics. It does not address the cost of representation.
- **Public data and access:** Texas Education Agency decisions page and Pennsylvania Office for Dispute Resolution decisions page. [CHECKED: both live] VERIFIED. Other states not checked.
- **Existing solutions found (first pass):** CADRE (counts). Commercial legal databases (RECALL). GitHub search found nothing. Free legal-research sites and law-school clinics not checked.
- **Gap hypothesis:** A free cross-state corpus with outcomes by issue, district and hearing officer may not exist.
- **Possible product angle:** Collect, classify by issue and outcome, and publish prevailing-party rates with careful caveats.
- **Who would use it:** Parent attorneys and lay advocates; parent training centres; researchers; education reporters.
- **News hook:** Changes to federal special-education oversight.
- **Biggest kill risk:** A commercial or clinic-run incumbent; small audience; re-identification risk in small districts.
- **Scores (1-5):** impact 3 / gap 3 (unverified) / recognition 2 / adoption 4 / sophistication 3 / feasibility 4.

---

## Leads checked and dropped

- **State utility commission dockets (rate cases, data-centre tariffs).** Saturated commercially. Halcyon searches millions of energy filings and sells a large-load tariff tracker (330 tariffs); HData is a second vendor; PowerLines, a nonprofit, runs a state utility tracker; an open-source consumer tool, Ratecall, was pushed to GitHub on 17 Dec 2026. A free public-interest layer is the only wedge. Sources: https://halcyon.io/ , https://powerlines.org/ (VERIFIED-WF), GitHub API (VERIFIED). The underlying problem is real: Harvard's Electricity Law Initiative reviewed nearly 50 proceedings by hand in March 2025 (VERIFIED-WF).
- **Rural obstetric-unit closures.** GAO-23-105515 (Oct 2022) used 2018 data, a four-year lag (VERIFIED-WF). But CHQPR publishes counts current to October 2026 (VERIFIED-WF). Incumbent adequate; the remaining wedge is a hospital-level open list.
- **Near-real-time traffic deaths.** Federal quarterly early estimates and a safety nonprofit's monthly estimates exist (RECALL; the nonprofit's page returned 403). Partial incumbents; not verified further.
- **County death-investigation quality scorecard (coroners and medical examiners).** BJS counted about 2,040 offices, 17 percent accredited, in its 2018 census published 2021 (VERIFIED-WF). I could not confirm data access (CDC's query tool returned 403 to my fetch) or search for incumbents. Parked, not rejected.
- **Early national homelessness count from local releases.** HUD pages would not load; no verification. Parked.
- **Tracker for the $50 billion rural health fund.** CMS page returned 403; no incumbent check possible. Parked.
- **Precinct-level election results.** Volunteer and academic incumbents exist (RECALL). Not pursued.
- **Local meeting transcription and search.** citymeetings.nyc shows the model; many similar products exist (RECALL). Saturated.
- **Tracking apps for enforcement activity.** ICEBlock's removal shows platform and legal exposure with no professional user base. Not suitable.

---

## Observations

1. **Search was the binding constraint.** With the shared search budget gone, I could verify problems from primary sources but could not sweep for incumbents. Gap scores of 3 on D18-04, D18-05 and D18-06 mean "unknown", not "partly served".
2. **The strongest evidence type for this lens is an agency admitting it had to improvise.** EPA using Google to count boil-water advisories, the Justice Department asking commenters how many governments its rule covers, and a newsroom filing a thousand records requests for polling places are the clearest signs of white space.
3. **Solo builders are already flooding these niches in late 2026.** In one afternoon of GitHub API queries I saw zero-star repositories pushed within the last few months for utility rate cases, government accessibility audits, OSHA injury data and boil-water scraping. Building a first version is no longer a differentiator. Completeness, a defensible method, upkeep and a domain partner are.
4. **Domains no other scout appears to cover:** education, elections administration, disability access, workplace safety, drinking-water notices. All six candidates sit there.
5. **Orphaned datasets are a recurring opening.** When a host dies (CPI, Sunlight), professional demand remains and the data stops. Checking recently closed newsrooms and centres for orphaned datasets would be a cheap follow-up.
6. **The archetype that most reliably gets both users and press is A (the missing official number), but it needs domain credibility.** Archetype C (one test across every jurisdiction) is the most accessible to an engineer without domain standing, because the method is the credential.
7. **Timing.** D18-01 and D18-04 have dated hooks in 2027. D18-03's hook is 2028. D18-02 has no date but a standing federal admission.

---

## Sources consulted (opened)

- https://en.wikipedia.org/wiki/DeFlock
- https://en.wikipedia.org/wiki/Watch_Duty
- https://en.wikipedia.org/wiki/The_COVID_Tracking_Project
- https://en.wikipedia.org/wiki/Murder_Accountability_Project
- Wikipedia API introductions for about 35 further project pages (titles listed in Part 1)
- https://www.courtwatch.news/about
- https://www.judyrecords.com/info
- https://citymeetings.nyc/about
- https://www.opioidsettlementtracker.com/about
- https://gpsjam.org/about
- https://crimeindex.org/
- https://grantwitness.org/
- https://www.impactcounter.com/dashboard
- https://civictech.guide/listing-category/graveyard
- https://eelp.law.harvard.edu/extracting-profits-from-the-public-how-utility-ratepayers-are-paying-for-big-techs-power/
- https://powerlines.org/
- https://halcyon.io/
- https://www.gao.gov/products/gao-19-664
- https://www.gao.gov/products/gao-20-22
- https://www.gao.gov/products/gao-21-122
- https://www.gao.gov/products/gao-23-105515
- https://ruralhospitals.chqpr.org/Maternity_Care.html
- https://civilrights.org/democracy-diverted/
- https://bjs.ojp.gov/library/publications/medical-examiner-and-coroner-offices-2018
- https://www.ada.gov/resources/2024-03-08-web-rule/
- https://www.federalregister.gov/api/v1/documents/2026-07663.json and full text
- https://www.federalregister.gov/api/v1/documents/2026-20264.json , 2026-20277.json , 2026-21477.json and full texts of the first two
- https://www.route-fifty.com/digital-government/2026/08/states-are-mostly-compliant-website-accessibility-rule-report-finds/415723/
- https://www.thegardenisland.com/syndicated/many-big-city-websites-still-have-accessibility-barriers-as-2027-deadline-nears
- https://raw.githubusercontent.com/cisagov/dotgov-data/main/current-full.csv
- https://nces.ed.gov/surveys/pss/
- https://www.epa.gov/office-inspector-general/report-epa-must-improve-oversight-notice-public-drinking-water-risks-better and its at-a-glance PDF
- https://in.gov/idem/cleanwater/files/dw_report_bwa_congress.pdf (EPA 810-R-24-003)
- https://msdh.ms.gov/page/23,0,148.html
- https://www.osha.gov/Establishment-Specific-Injury-and-Illness-Data
- https://www.edchoice.org/school-choice-in-america-dashboard-scia/
- https://dpi.wi.gov/parental-education-options/choice-programs/data
- https://www.cadreworks.org/national-data
- https://odr-pa.org/due-process/hearing-officer-decisions/
- https://tea.texas.gov/ (special education due process hearing decisions page)
- GitHub API: repository metadata for PublicI/us-polling-places and repository searches on eleven topic phrases
- https://raw.githubusercontent.com/lobojoel2003/Ratecall/main/README.md
- https://www.tapwaterdata.com/boil-water-advisory
- https://cep.asu.edu/resources/the-data-and-policy-landscape-of-education-vouchers
- https://www.sanders.senate.gov/wp-content/uploads/01.26.26-Federal-Privatization-of-K12-Education-Report_final.pdf

Pages that refused my fetch (not read): poweroutage.us/about, 46brooklyn.com/about, projects.propublica.org/private-school-demographics, injuryfacts.nsc.org, wonder.cdc.gov, cms.gov rural health page, huduser.gov AHAR page, azed.gov/esa, ldh.la.gov boil advisories.
