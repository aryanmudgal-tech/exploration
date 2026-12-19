# Discovery notes: Housing, local government and labor standards

Scout territory: housing and affordability; local-government capacity; labor standards. Date: 2026-12-18.

**What I found and how I searched.** I started from acknowledgment sources (the DOL Inspector General's November 2026 Top Management and Performance Challenges report, GAO product pages with live recommendation status, HUD USER, FinCEN, OSHA enforcement memos, EPI, NBER, New America) and then loaded the public datasets behind each candidate problem. Eight problems survived. The strongest, and the only one where I found a specific, officially documented analytical hole that public data can fill, is OSHA's injury-reporting blind spot (D15-01). Most seed leads in housing turned out to have active, competent incumbents (Landlord Mapper, LSC Civil Court Data Initiative, Eviction Lab, National Alliance to End Homelessness, Community Solutions, NHPD, National Zoning Atlas), so their gap scores are low.

**Important limitation.** The web-search budget shared by all scouts was exhausted for almost the whole session: 5 of roughly 25 search attempts ran. I worked mainly by opening primary URLs directly. The consequence is that the incumbent checks for D15-05, D15-06 and D15-08 are incomplete, several seed leads could not be checked at all (listed under "Leads checked and dropped"), and I could not open HUD OIG pages (HTTP 403 to every method tried). Gap scores for those items are provisional and should be attacked first by the next stage.

Labels: VERIFIED = I opened a source that states it. INFERENCE = my reasoning from verified facts. SPECULATION = plausible, untested. [FROM MEMORY, NOT OPENED] = recalled, not checked this session; treat as a pointer only.

## Problems

### D15-01. OSHA cannot see who is failing to report workplace injuries, and the new case-level injury files are barely exploited
- **Origin:** own discovery (DOL OIG report); overlaps the seed lead on OSHA case-level narratives
- **Problem in plain terms:** Employers in covered industries must send OSHA their injury and illness records every year. The Inspector General says most establishments did not, and that OSHA has no way to tell which establishments were obliged to report, so it can neither remind nor cite them. OSHA's own enforcement data are also miscoded often enough that the IG doubts they reflect case files. Meanwhile OSHA now publishes hundreds of megabytes of case-level injury narratives each year with establishment names.
- **Concrete example:** OSHA's March 2026 enforcement memo sets up a non-responder program that only matches establishments already under an open inspection against a list of possible Form 300A non-filers, and states that no non-responder list will be created for the case-level Forms 300 and 301. An establishment that stops reporting and is never inspected is invisible.
- **Who has acknowledged it:**
  - DOL Office of Inspector General: on average 59 percent of establishments failed to submit mandatory annual data in 2016-2020; OSHA could not identify whether an establishment met reporting criteria; non-reporting "continues to be a challenge". About 1,684 federal and state inspectors cover 11.8 million worksites (about 1 per 7,000). "Top Management and Performance Challenges", November 2026, https://www.oig.dol.gov/public/DOL-OIG%202026%20Top%20Management%20and%20Performance%20Challenges.pdf [OPENED; text extracted with pdftotext] VERIFIED
  - Same report: a September 2026 alert memo found OSHA may have conducted nearly 500 impermissible inspections of small low-risk employers in 14 months; OSHA attributed many to coding errors; the IG says controls over inspection data accuracy are insufficient. [OPENED] VERIFIED
  - OSHA, "Injury Tracking Application (ITA) Non-Responder Enforcement Program", 2026-03-23, https://www.osha.gov/memos/2026-03-23/injury-tracking-application-ita-non-responder-enforcement-program [OPENED via curl] VERIFIED: matching is limited to open inspections and to Form 300A.
  - The IG attributes the 59 percent figure to its own September 2023 audit; I did not open that audit itself. (A URL I tried, report 02-23-001-10-105, is a different March 2023 audit about OSHA complaint handling.)
- **Still unresolved as of late 2026?** Yes. The November 2026 IG report lists it as a current challenge and says OSHA still needs to improve inspection-data accuracy. The 2024 reporting rule is in force and OSHA is still publishing data (2025 files posted, last modified 2026-10-06). VERIFIED
- **How professionals handle it today:** OSHA's Office of Statistical Analysis runs a weekly scan of open inspections against suspected 300A non-filers and sends lists to area offices (VERIFIED, memo). OSHA says it does not generally notify establishments that they are required to report (search-result summary of OSHA FAQ) [SEARCH-RESULT ONLY]. BLS auto-codes the narratives into OIICS injury codes for the 2023 and 2024 files (VERIFIED, OSHA data page). How journalists, unions and COSH groups use the files today: not verified this session.
- **Why it remains unresolved:** No public or internal register of establishments with employment size and industry that defines who must report; very thin inspector capacity; a deregulatory posture; data quality controls that the IG calls insufficient.
- **Can software from an outsider help?** Yes, partly. An outsider cannot cite anyone, but can build what the IG says OSHA lacks: a probable-non-filer list (for example establishments that filed in prior years and then stopped, or that appear in inspection, EPA or contracting records at qualifying size but never file), plus establishment-level injury profiles from the narratives. INFERENCE
- **Public data and access:**
  - OSHA ITA establishment data, https://www.osha.gov/Establishment-Specific-Injury-and-Illness-Data . Form 300A summaries 2016-2025; case detail (Forms 300/301) 2023-2025; CSV/ZIP; free, no login. [CHECKED: 2025 case-detail CSV is 474,792,926 bytes, last-modified 2026-10-06; header includes establishment_name, ein, naics_code, annual_average_employees, SOC_code with probability, and five narrative fields; names inside narratives replaced by [REDACTED]; first rows read successfully.]
  - OSHA inspection and violation data, https://enforcedata.dol.gov/views/data_catalogs.php [NOT CHECKED: page is a JavaScript app; file list not confirmed this session.]
  - OSHA severe injury reports and fatality data [FROM MEMORY, NOT OPENED].
- **Existing solutions found (first pass):**
  - OSHA's own non-responder program (above): narrow by design.
  - BLS/OSHA auto-coder output in the published files: covers injury coding, so "NLP to code narratives" is NOT a gap.
  - Good Jobs First Violation Tracker, https://violationtracker.goodjobsfirst.org/ : penalties by company (700,000+ cases, 450+ agencies, VERIFIED via scrape); it tracks penalties, not injury logs or non-filing.
  - Strategic Organizing Center analyses of Amazon injury data, NELP and newsroom uses [FROM MEMORY, NOT OPENED]. Search for outside tools on the case-level files could not be run (budget).
- **Gap hypothesis:** Nobody outside OSHA maintains a longitudinal, establishment-resolved panel of ITA filers that flags drop-outs and probable never-filers, and OSHA's own program ignores uninspected establishments and the 300/301 obligation. INFERENCE, provisional.
- **Possible product angle:** "Missing injury logs": link ITA filings across years by EIN/name/address, cross-check against inspection records and other public establishment lists, publish ranked probable non-filers by industry and area office, with injury-narrative profiles (hazard clusters, repeat mechanisms) for filers.
- **Who would use it:** Labor and investigative reporters; union health-and-safety staff; state-plan OSHA programs; worker centers and COSH groups; the DOL OIG audit team; plaintiff and workers' compensation researchers.
- **News hook:** An IG finding that most employers ignore a federal injury-reporting mandate, made concrete with named large establishments that went silent.
- **Biggest kill risk:** False positives (closures, ownership changes, size below threshold) would name employers wrongly; without a reliable denominator the list must be framed as "previously filed, then stopped". Also unverified: an existing newsroom or union tool may already do this.
- **Scores (1-5):** impact 4 (worker deaths and injuries; core agency function) / gap 3 (official hole documented; incumbent search incomplete) / recognition 4 / adoption 4 (no permission needed) / sophistication 4 (record linkage, denominator estimation, text mining at 0.5 GB per year) / feasibility 4 (data loads today).

### D15-02. Landlord identity hidden behind LLCs, with the federal disclosure routes now closed
- **Origin:** seed lead
- **Problem in plain terms:** Tenants, code enforcers and researchers often cannot tell who really owns a rental building, or what else that owner holds, because title sits in single-purpose LLCs and trusts.
- **Concrete example:** New America's November 2026 piece notes that some states (it names Tennessee and Wisconsin) collect only a registered agent, which may be the incorporating attorney, so a tenant cannot even identify whom to serve.
- **Who has acknowledged it:**
  - GAO-24-106643, "Rental Housing: Information on Institutional Investment in Single-Family Homes", 2024-05-22, https://www.gao.gov/products/gao-24-106643 : data are limited and there is no consistent definition of institutional investor. [OPENED] VERIFIED
  - Kestelman, Diamond, Humphries, Pennington, van Dijk and Voorheis, NBER Working Paper 35258 (May 2026, revised June 2026), https://www.nber.org/papers/w35258 : ownership is frequently obscured by intermediary entities; mailing-address aggregation misstates portfolio size in both directions; method applied to 11 large metro areas using Census Business Register and IRS K-1 data. [OPENED via curl] VERIFIED
  - Dylan Pederson (Landlord Mapper founder), "Behind the curtain of landlord obscurity", New America, 2026-11-10, https://www.newamerica.org/insights/behind-the-curtain-of-landlord-obscurity/ [OPENED] VERIFIED
  - FinCEN, https://www.fincen.gov/rre : on 2026-03-19 a federal court in the Eastern District of Texas vacated the Residential Real Estate Rule; FinCEN has appealed; no reports are required meanwhile. [OPENED via curl] VERIFIED
- **Still unresolved as of late 2026?** Yes, and arguably worse: the one new federal reporting stream on non-financed entity purchases is vacated (and was never going to be public). The 2025 narrowing of Corporate Transparency Act reporting for domestic companies is [FROM MEMORY, NOT OPENED].
- **How professionals handle it today:** City-specific tools (Who Owns What in New York, Evictorbook in the Bay Area), manual Secretary of State lookups, OpenRefine clustering, purchased deed data, and, for academics with clearance, restricted Census/IRS data.
- **Why it remains unresolved:** Legal design (states do not require beneficial-owner disclosure); few rental registries; recorder-of-deeds data costly in bulk; the best linkage data (IRS K-1) is not public.
- **Can software from an outsider help?** Partly. Entity resolution over assessor and business-registry records works city by city, but it cannot pierce trusts or agent-only states, and somebody is already doing it.
- **Public data and access:**
  - County assessor rolls and state business registries: heterogeneous, per-jurisdiction; some free, many paid or scrape-hostile. [NOT CHECKED]
  - Landlord Mapper data: sign-up required ("Learn How to Access the Data"). [CHECKED: home page only]
- **Existing solutions found (first pass):**
  - Landlord Mapper, https://www.landlordmapper.org/ : self-described national landlord database initiative, multi-city, built on published owner-network methods. VERIFIED. This is the multi-city version of the seed idea and it already exists.
  - JustFix Who Owns What, https://whoownswhat.justfix.org/ (New York City); Evictorbook, https://evictorbook.com/ (named by Landlord Mapper). 
  - Commercial: LightBox "Corporate Owner" (launched March 2026) and ATTOM ownership linking [SEARCH-RESULT ONLY].
  - NBER team method designed to scale nationally, but on restricted data.
- **Gap hypothesis:** The national open tool is taken. A residual wedge is joining owner networks to outcomes (code violations, eviction filings, subsidy contracts) across cities, or an open benchmark for owner entity resolution. SPECULATION
- **Possible product angle:** Contribute to or build on Landlord Mapper rather than compete; for example an outcomes layer or an evaluation set that scores linkage methods against cities with rental registries.
- **Who would use it:** Tenant unions, legal aid housing attorneys, city code-enforcement and law departments, housing reporters.
- **News hook:** Federal transparency routes were shut in 2025-2026 just as corporate ownership of homes became a bipartisan talking point.
- **Biggest kill risk:** Incumbent already present with the same mission and a head start; deed data cost.
- **Scores (1-5):** impact 4 / gap 2 / recognition 4 / adoption 4 / sophistication 4 / feasibility 2.

### D15-03. Official homelessness counts arrive too late and too thin to steer policy
- **Origin:** seed lead
- **Problem in plain terms:** The national count of people experiencing homelessness is taken each January, but the federal report has slipped: the January 2025 count was published about sixteen months later, and local agencies sometimes hold their own results while waiting for federal review.
- **Concrete example:** NBC reported on 2026-01-28 that the 2026 count was about to start with no published 2025 national figure to compare against; HUD told NBC there is "no standard timeline" for the report. Los Angeles had still not published its 2026 results in July 2026 while awaiting HUD validation.
- **Who has acknowledged it:**
  - HUD USER AHAR page, https://www.huduser.gov/portal/datasets/ahar.html : 2025 AHAR Part 1 dated May 2026; 2024 Part 1 dated December 2024; 2023 Part 1 dated December 2023. [OPENED via curl] VERIFIED
  - NBC News, "Trump administration still hasn't released data from 2025's homelessness census", 2026-01-28, https://www.nbcnews.com/politics/trump-administration/trump-administration-2025-homelessness-data-hud-census-rcna256322 [OPENED] VERIFIED (the article attributes criticism to named advocates and a Harvard researcher).
  - LAist, 2026-07-10, https://laist.com/news/health/homeless-count-delay-lahsa-hud-data-release-results-review-lawsuit [OPENED] VERIFIED
  - Community Solutions, "2025 Homelessness Estimates" (April 2026), https://community.solutions/wp-content/uploads/2026/04/2025-homelessness-estimatesFINAL.pdf : as of March 2026 HUD had not released official data; they aggregated public results from 170 Continuums of Care and warn the sample skews large and urban. [OPENED; text extracted] VERIFIED
  - National Alliance to End Homelessness, "2026 national homelessness estimate", 2026-11-06, https://endhomelessness.org/resources/research-and-analysis/2026-national-homelessness-estimate/ : commissioned a USC researcher's estimate from CoC-reported data; says HUD issued a press release without a report or subpopulation data. [OPENED] VERIFIED
- **Still unresolved as of late 2026?** Partly. The 2025 report did come out (May 2026). For 2026, per the Alliance, only a press release existed as of November 2026. Funding rules for Continuums of Care are in active litigation [SEARCH-RESULT ONLY].
- **How professionals handle it today:** Advocacy groups hand-collect local press releases and PDFs from Continuums of Care and project a national figure; reporters do the same city by city.
- **Why it remains unresolved:** Release timing is at HUD's discretion; local counts are published in hundreds of formats; the count is once a year by design.
- **Can software from an outsider help?** Partly. An automated, source-linked ledger of local releases is feasible; it does not fix count quality, and two national nonprofits already produce the aggregate.
- **Public data and access:**
  - HUD Exchange PIT and HIC data since 2007, https://www.hudexchange.info/resource/3031/pit-and-hic-data-since-2007/ [CHECKED: page returns HTTP 200; file list not parsed]
  - Local CoC reports (PDF/web), for example San Francisco, Orange County, Fairfax County, Salt Lake County 2026 pages [SEARCH-RESULT ONLY]
- **Existing solutions found (first pass):**
  - Community Solutions 2025 estimate (170 CoCs) and Built for Zero monthly by-name data [latter FROM MEMORY].
  - NAEH/USC 2026 estimate and NAEH "2025 Homelessness Data Dashboards" (linked from its State of Homelessness page, VERIFIED).
- **Gap hypothesis:** Aggregation is done, but as one-off PDFs. No open, continuously updated, machine-readable dataset of CoC-level releases with provenance and a documented nowcast seems to exist. SPECULATION (not searched for directly).
- **Possible product angle:** Open "early PIT" dataset: scrape and parse CoC releases as they appear, keep source documents, publish CoC-level series and a transparent national nowcast with uncertainty and sample-bias correction.
- **Who would use it:** NAEH and Community Solutions researchers, housing reporters, state interagency councils, congressional staff.
- **News hook:** A federally mandated count that the public cannot see for over a year, during a major policy shift.
- **Biggest kill risk:** Incumbent nonprofits already own the audience and have direct CoC relationships; value collapses if HUD returns to December releases.
- **Scores (1-5):** impact 4 / gap 2 / recognition 4 / adoption 3 / sophistication 2 / feasibility 4.

### D15-04. Eviction data deserts
- **Origin:** seed lead
- **Problem in plain terms:** There is no national record of evictions. Court filings are the main source, but they differ by court, often omit outcomes, and miss informal evictions.
- **Concrete example:** GAO reports that the best national filing-rate estimate it could cite was for 2018, and the national survey estimate came from a 2017 survey with a small sample.
- **Who has acknowledged it:**
  - GAO-24-106637, "Evictions: National Data Are Limited and Challenging to Collect", 2024-02-28, https://www.gao.gov/products/gao-24-106637 [OPENED] VERIFIED. Options discussed: a national court-records database or stronger surveys; both need resources and a common definition.
- **Still unresolved as of late 2026?** Yes for national coverage. Legal Services Corporation covers 1,250 counties and municipalities in 30 states and territories (data updated 2026-10-12); Eviction Lab's tracker covers 11 states and 43 cities. VERIFIED from both sites.
- **How professionals handle it today:** LSC and Eviction Lab collect court records where courts allow; legal aid programs use LSC county series; elsewhere, local researchers request or scrape dockets.
- **Why it remains unresolved:** Court-record access (fees, anti-scraping terms, no bulk feeds), fragmented case management systems, sealing laws, nobody funded to build a national file.
- **Can software from an outsider help?** Partly. The binding constraint is access permission in the missing states, not engineering.
- **Public data and access:**
  - LSC Civil Court Data Initiative, https://civilcourtdata.lsc.gov/data/eviction : four CSV downloads (monthly and weekly, county and state); aggregate counts, not case-level. [CHECKED via WebFetch reading]
  - Eviction Lab Eviction Tracking System, https://evictionlab.org/eviction-tracking/ [CHECKED via curl: 11 states and 43 cities]
- **Existing solutions found (first pass):** LSC CCDI; Eviction Lab; state court dashboards [NOT CHECKED]. Case-level commercial tenant-screening data exists but is not open [FROM MEMORY].
- **Gap hypothesis:** The remaining gap is the roughly 20 states outside LSC coverage and case outcomes; both are access problems. A solo developer adds little unless they pick specific uncovered states with open dockets. INFERENCE
- **Possible product angle:** Targeted collectors for uncovered states, contributed to LSC or Eviction Lab; or outcome extraction (judgment, writ) where dockets expose it.
- **Who would use it:** LSC grantees, state housing agencies, housing reporters, Eviction Lab.
- **News hook:** Weak on its own; stronger tied to a specific state or to corporate filers.
- **Biggest kill risk:** Two funded incumbents; court terms of use; likely overlap with the courts scout.
- **Scores (1-5):** impact 4 / gap 2 / recognition 3 / adoption 3 / sophistication 3 / feasibility 2.

### D15-05. Nobody collects what Low-Income Housing Tax Credit projects cost
- **Origin:** own discovery (GAO recommendation-status page)
- **Problem in plain terms:** The main federal subsidy for building affordable rental housing has no federal dataset of development costs. State agencies hold the numbers in inconsistent formats, so costs cannot be compared or checked for padding.
- **Concrete example:** GAO found median per-unit costs for new construction ranging from about $126,000 in Texas to about $326,000 in California across 12 agencies, and within-agency spreads up to about $606,000 per unit.
- **Who has acknowledged it:**
  - GAO-18-637, "Low-Income Housing Tax Credit: Improved Data and Oversight Would Strengthen Cost Assessment and Fraud Risk Management", 2018-09-18, https://www.gao.gov/products/gao-18-637 [OPENED] VERIFIED. Status shown on the page: the matter for Congress (designate an agency to collect cost data) is open as of February 2026; three IRS recommendations (contractor cost certifications, standardized cost data, syndication expenses) are open as of August 2026, with IRS disagreeing.
  - HUD USER LIHTC database page, https://www.huduser.gov/portal/datasets/lihtc.html (revised 2026-05-28): property data cover size, unit mix and location; cost is not among the fields described. [OPENED via curl] VERIFIED
- **Still unresolved as of late 2026?** Yes, eight years on, per GAO's own status notes.
- **How professionals handle it today:** Researchers request cost certifications or application files from individual state housing finance agencies and hand-harmonize them; state-specific cost studies exist [FROM MEMORY, NOT OPENED: Terner Center work on California].
- **Why it remains unresolved:** Nobody's job (no designated federal collector); IRS disagrees with GAO; state formats differ; developers have little incentive to expose fees.
- **Can software from an outsider help?** Partly. Where states post applications, award lists or cost certifications, document extraction and schema harmonization can build the dataset GAO asked for. Coverage would be uneven and some states will need records requests.
- **Public data and access:**
  - State housing finance agency award lists and application PDFs/spreadsheets: per-state, uneven [NOT CHECKED: no state site was opened this session].
  - HUD LIHTC property database (no costs) [CHECKED].
  - National Housing Preservation Database, https://preservationdatabase.org/ : registration required; subsidy end dates; no cost data mentioned [CHECKED: home page].
- **Existing solutions found (first pass):** HUD LIHTC database (no costs); NHPD (preservation, not cost); GAO's one-time 12-agency dataset (2018). Industry sources such as Novogradac and NCSHA [FROM MEMORY, NOT OPENED]. I could not run a search for existing open cost databases, so this check is incomplete.
- **Gap hypothesis:** No public, cross-state, project-level LIHTC cost dataset exists, because no federal body collects it and harmonization is tedious. INFERENCE, provisional.
- **Possible product angle:** An open project-level cost and fee dataset built from state postings (start with five or six states that publish applications), with a documented schema, per-unit cost comparisons and outlier flags.
- **Who would use it:** GAO and congressional tax staff, state HFA analysts, housing economists, reporters covering cost-per-unit controversies.
- **News hook:** "Why does an affordable apartment cost this much?" is a recurring national story with no shared dataset.
- **Biggest kill risk:** State data availability is unverified; an academic or industry dataset may already exist; outlier flags could be read as accusations without context.
- **Scores (1-5):** impact 4 / gap 3 (provisional) / recognition 3 / adoption 3 / sophistication 4 / feasibility 2.

### D15-06. Local-government financial reports are PDFs, and the federal fix is still at step one
- **Origin:** own discovery
- **Problem in plain terms:** Cities, counties and districts publish audited financial statements as PDFs, months after year-end. Machine-readable reporting was mandated in principle by a 2022 law, but only the cross-agency ground rules exist so far.
- **Concrete example:** In the Federal Audit Clearinghouse a sample of fiscal-year-2023 local filers shows submissions 4 to 9 months after the June 30, 2023 year-end (for example a New York school district submitted 2024-02-14). This is an illustration from five records, not a statistic.
- **Who has acknowledged it:**
  - SEC fact sheet on the Financial Data Transparency Act joint data standards (Release 33-11420), https://www.sec.gov/files/33-11420-fact-sheet.pdf : the joint standards are the first step; agency-specific rules implementing them are a second, later step. [OPENED; text extracted] VERIFIED
  - Federal Register final joint rule, 2026-06-25, document 2026-12787; effective 2026-10-01; municipal impact comes only through later SEC/MSRB action [SEARCH-RESULT ONLY: the Federal Register page redirected to an unblock page].
  - I did not manage to open an authoritative source quantifying audit lateness or auditor shortages; that part of the problem statement is INFERENCE from general knowledge and should be verified.
- **Still unresolved as of late 2026?** Yes: no municipal-specific structured-data rule had been proposed in the material I could reach.
- **How professionals handle it today:** Analysts read PDFs by hand or buy vendor data; oversight bodies key figures into spreadsheets; the Census finance survey lags [FROM MEMORY].
- **Why it remains unresolved:** Cost and capacity objections from small governments, no standard taxonomy in production use, slow multi-agency rulemaking.
- **Can software from an outsider help?** Partly. Extracting structured statements from audit PDFs is a tractable document-AI problem; getting governments or regulators to rely on it is not.
- **Public data and access:**
  - Federal Audit Clearinghouse, https://www.fac.gov/ (GSA): search, bulk CSV, API at https://api.fac.gov [CHECKED: API returned records with auditee, auditor, fiscal year end and submission dates using the public DEMO_KEY; that key is limited to about 10 requests per hour and returned HTTP 429 on later calls, so a free api.data.gov key is needed.]
  - MSRB EMMA continuing disclosures [NOT CHECKED].
- **Existing solutions found (first pass):** Not searched (budget). Likely incumbents to check: Truth in Accounting, XBRL US pilots, Merritt Research, Reason Foundation, Lincoln Institute FiSC, OpenGov/ClearGov, Bloomberg and other muni-data vendors [ALL FROM MEMORY, NOT OPENED].
- **Gap hypothesis:** Unknown. My prior is that this space has several nonprofit and commercial players, so the unmet wedge, if any, is an open, audited-accuracy extraction pipeline tied to the FAC corpus. SPECULATION
- **Possible product angle:** Open benchmark and pipeline that converts single-audit PDFs into structured statements and findings, with measured accuracy, plus a timeliness and findings monitor per government.
- **Who would use it:** State auditors and comptrollers' local-government units, muni credit analysts, statehouse and local reporters, public finance academics.
- **News hook:** Modest; stronger if tied to a named fiscal-distress case or to federal grant oversight after staffing cuts.
- **Biggest kill risk:** Incumbents not yet checked; niche audience; accuracy bar for financial data is unforgiving.
- **Scores (1-5):** impact 3 / gap 2 (unverified) / recognition 2 / adoption 3 / sophistication 4 / feasibility 3.

### D15-07. No one can see wage-theft enforcement across the states, while federal investigators are at a historic low
- **Origin:** seed lead (staffing), extended by what EPI's method revealed (state data fragmentation)
- **Problem in plain terms:** Federal wage-and-hour staffing has fallen to its lowest level in decades, shifting the burden to states, but state enforcement results are not published in any consistent way. Researchers have to phone agencies one by one, and some states cannot say what they recovered.
- **Concrete example:** For its November 2026 report EPI contacted state labor departments and attorneys general by phone and email in summer 2026 and obtained data from 39 states and DC; the other 11 did not recover wages, did not respond, did not track the data or could not provide it.
- **Who has acknowledged it:**
  - EPI (Poydock, McNicholas, Sanders, Wich), "Nearly $1 billion in stolen wages was recovered for workers in 2025", 2026-11-10, https://www.epi.org/publication/nearly-1-billion-in-stolen-wages-was-recovered-for-workers-in-2025/ [OPENED via scrape] VERIFIED. EPI also estimates low-wage workers lose more than $50 billion a year (EPI's estimate).
  - Workplace Justice Lab at Rutgers and Northwestern, 2025-05-29, https://smlr.rutgers.edu/node/8469 : 611 Wage and Hour Division investigators as of 2025-05-14, about one per 278,000 workers. [OPENED] VERIFIED
  - Bloomberg Law headlines on a 52-year low in investigators and on fewer closed cases [SEARCH-RESULT ONLY].
- **Still unresolved as of late 2026?** Yes on both counts as far as I could verify; no 2026 investigator figure was found.
- **How professionals handle it today:** Annual manual surveys (EPI); public-records requests by reporters; federal WHD data downloads for the federal slice.
- **Why it remains unresolved:** No reporting mandate for states; agencies lack case systems that track recoveries; seven states do not recover wages at all (EPI table note).
- **Can software from an outsider help?** Partly. A standing public-records and scraping pipeline could replace the annual phone survey and add case-level detail where states publish it; it cannot create records states do not keep.
- **Public data and access:**
  - DOL enforcement data catalog (WHD compliance actions), https://enforcedata.dol.gov/views/data_catalogs.php [NOT CHECKED: JavaScript app; could not confirm files].
  - State agency reports and case lists: per-state [NOT CHECKED].
- **Existing solutions found (first pass):**
  - Good Jobs First Violation Tracker: includes federal cases plus state attorneys general and selected state and local regulators (VERIFIED from its home page); company-penalty oriented, not agency-performance oriented, and "selected" coverage.
  - EPI's annual table (39 states plus DC).
  - Documented's New York wage-theft database and a 2023 CBS News state-records investigation [FROM MEMORY, NOT OPENED].
- **Gap hypothesis:** There is no open, case-level, all-state wage-claim dataset with unpaid-judgment tracking; Violation Tracker and EPI each cover a slice. INFERENCE
- **Possible product angle:** Open state wage-claim ledger: automated records requests and parsers for each state, normalized employer names, repeat-offender and unpaid-award views, and an agency-capacity scorecard.
- **Who would use it:** EPI and the Workplace Justice Lab, state labor commissioners' strategic-enforcement units, worker centers, labor reporters.
- **News hook:** Federal enforcement at a multi-decade low while tens of billions go unrecovered.
- **Biggest kill risk:** Slow, uneven records responses make a three-month first version thin; Violation Tracker could extend coverage.
- **Scores (1-5):** impact 4 / gap 3 / recognition 3 / adoption 4 / sophistication 2 / feasibility 3.

### D15-08. Foreign labor certification runs on employer attestations that almost nobody audits
- **Origin:** own discovery (DOL OIG report)
- **Problem in plain terms:** Employers get approval to bring in temporary foreign workers (H-2A farm, H-2B seasonal, H-1B specialty, PERM permanent) largely by attesting that they will follow wage and working-condition rules. Post-approval audits touch a small share of H-2A certifications, H-1B applications must be certified within seven days unless obviously defective, and H-1B wage investigations generally need a complaint from workers who fear retaliation.
- **Concrete example:** The IG describes an ongoing case in which 25 people have pleaded guilty in a racketeering conspiracy that victimized H-2A farmworkers, including passport confiscation and degrading housing.
- **Who has acknowledged it:**
  - DOL OIG, "Top Management and Performance Challenges", November 2026 (URL above), challenge "Maintaining the Integrity of Foreign Labor Certification Programs": 595 investigative matters since 2013 (H-1B 41 percent, H-2B 17 percent, H-2A 15 percent); a February 2025 audit found H-2A post-adjudication audits covered a small portion of certifications and "still needs to be improved". [OPENED] VERIFIED
- **Still unresolved as of late 2026?** Yes, per the November 2026 report; an IG audit of H-2B processing times is under way.
- **How professionals handle it today:** DOL selects a limited number of certified applications for audit; Wage and Hour investigates mostly on complaint; reporters and advocates analyze disclosure spreadsheets case by case.
- **Why it remains unresolved:** Statutory limits (seven-day window, complaint requirement), small audit capacity, worker fear of retaliation.
- **Can software from an outsider help?** Partly. Risk-ranking employers and labor contractors from public filings is feasible and is the kind of targeting the IG says audits lack; it cannot substitute for investigative authority, and outputs must be framed as leads, not findings.
- **Public data and access:**
  - OFLC performance/disclosure data, https://www.dol.gov/agencies/eta/foreign-labor/performance : Excel files per program through FY2026 Q4, with record layouts; H-2A addenda include employment and housing sites; PII and long text excluded. [CHECKED: listing read via WebFetch; a direct curl HEAD on one .xlsx returned HTTP 403, so scripted download may need browser-like requests.]
  - SeasonalJobs job orders, https://seasonaljobs.dol.gov/ [CHECKED: HTTP 200 only].
  - WHD enforcement data [NOT CHECKED, see D15-07].
- **Existing solutions found (first pass):** Not searched (budget). To check: salary-lookup sites built on LCA data, EPI analyses of farm investigations, Centro de los Derechos del Migrante's recruiter reviews, Investigate Midwest reporting, Bloomberg's H-1B lottery work [ALL FROM MEMORY, NOT OPENED]. Possible overlap with the immigration scout.
- **Gap hypothesis:** Lookup tools exist for wages; an open risk model that joins certifications, job orders, housing sites and past violations to rank audit targets may not. SPECULATION
- **Possible product angle:** "Audit the attestations": entity-resolve employers, agents and farm-labor contractors across OFLC disclosures, job orders and WHD cases; flag patterns the IG lists (labor leasing, repeat violators re-certified, implausible wage or housing capacity).
- **Who would use it:** Farmworker legal services and migrant-worker groups, labor and immigration reporters, state workforce agencies that inspect housing, the DOL OIG.
- **News hook:** Guest-worker programs are expanding and politically central; fraud and trafficking cases keep surfacing.
- **Biggest kill risk:** Naming employers on statistical suspicion is an accusation risk; existing advocacy datasets may already cover the linkage.
- **Scores (1-5):** impact 4 / gap 3 (provisional) / recognition 4 / adoption 3 / sophistication 3 / feasibility 4.

## Leads checked and dropped
- **National, multi-city "Who Owns What":** already being built by Landlord Mapper, with commercial products (LightBox, ATTOM) and an NBER method alongside. Kept as D15-02 only to record the incumbents; not a gap.
- **FinCEN real-estate or beneficial-ownership reports as a data source:** dead end. Rule vacated 2026-03-19 (VERIFIED) and never public.
- **OSHA narratives "need NLP coding":** partly refuted. BLS already auto-codes injury type, body part, event and source in the published files (VERIFIED). The live gap is non-reporting and establishment-level analysis (D15-01).
- **Zoning data / National Zoning Atlas:** active nonprofit incumbent targeting more than 33,000 jurisdictions (VERIFIED from its About page). Current coverage share not verified. Dropped as incumbent-held.
- **Expiring affordable-housing restrictions:** National Housing Preservation Database (PAHRC and NLIHC) already offers subsidy-end-date search and risk mapping with free registration (VERIFIED home page). Saturated.
- **Property-tax regressivity:** University of Chicago Property Tax Project offers interactive reports, maps, code and replication material (VERIFIED); its newest listed news item is March 2024, and data vendor and refresh cycle are not stated. I could not check assessor-side or appeal-side tools. Dropped as partially served and under-verified; possible staleness wedge is SPECULATION.
- **Tax-sale abuse / home equity theft:** Pacific Legal Foundation's site reports 8,600 homes and more than $780 million lost (its own count) and tracks state law (VERIFIED; page footer dated 2022). Current state-by-state status after the 2023 Supreme Court ruling not verified; software angle unclear. Dropped as not verified and mainly a legal-reform problem.
- **Homelessness "aggregator" as a product:** two national nonprofits already hand-aggregate local counts (VERIFIED). Kept as D15-03 with gap 2.
- **Child labor enforcement:** the DOL OIG's November 2026 challenges report contains no mention of child labor (text search of the PDF). Not otherwise checked; dropped for lack of evidence gathered, not because it is resolved.
- **HUD inspection (NSPIRE) data, voucher discrimination, heirs' property, vacant property, permitting timelines, code-enforcement backlogs, 311 data:** NOT CHECKED. Search budget ran out and HUD OIG pages returned HTTP 403. These remain open hypotheses, not refuted ones.
- **Fiscal distress early warning:** folded into D15-06; no acknowledgment source opened.

## Observations
- Housing data problems in this territory mostly have funded nonprofit or university incumbents. The recurring unmet need is not "a tool" but access (courts, deeds, beneficial ownership), which software cannot grant.
- Labor-standards problems looked more open: the federal data are large, public and current (OSHA case files updated October 2026; OFLC disclosure through FY2026 Q4), federal capacity is shrinking, and the Inspector General has written down specific analytical gaps. The user's ML and record-linkage strengths fit D15-01 best.
- 2025-2026 changes that matter: the FinCEN real-estate rule was vacated (March 2026); HUD's homelessness report slipped by about five months and the 2026 figures arrived as a press release (per NAEH); FDTA joint standards were finalized (June 2026) but municipal rules are still to come; OSHA created a narrow non-responder program (March 2026).
- Any project that ranks employers, landlords or developers creates accusation risk. Framing as "public filings show X" with source links, and avoiding inferred wrongdoing, is essential.
- Dates: several pages are dated November 2026, so the picture is current, but the incumbent checks are the weak part of this file.

## Sources consulted
URLs actually opened (WebFetch, curl or firecrawl scrape):
- https://www.oig.dol.gov/topchallenges.htm
- https://www.oig.dol.gov/public/DOL-OIG%202026%20Top%20Management%20and%20Performance%20Challenges.pdf
- https://www.oig.dol.gov/public/reports/oa/2023/02-23-001-10-105.pdf (opened by mistake; different audit, on OSHA complaint handling)
- https://www.osha.gov/Establishment-Specific-Injury-and-Illness-Data
- https://www.osha.gov/sites/default/largefiles/ITA_Case_Detail_Data_2025_through_08-31-2026.csv (header and first rows only)
- https://www.osha.gov/memos/2026-03-23/injury-tracking-application-ita-non-responder-enforcement-program
- https://www.gao.gov/products/gao-24-106637
- https://www.gao.gov/products/gao-24-106643
- https://www.gao.gov/products/gao-18-637
- https://www.huduser.gov/portal/datasets/ahar.html
- https://www.huduser.gov/portal/datasets/lihtc.html
- https://www.hudexchange.info/resource/3031/pit-and-hic-data-since-2007/ (status only)
- https://www.fincen.gov/rre
- https://www.nber.org/papers/w35258
- https://www.newamerica.org/insights/behind-the-curtain-of-landlord-obscurity/
- https://www.landlordmapper.org/
- https://evictionlab.org/eviction-tracking/
- https://civilcourtdata.lsc.gov/ and https://civilcourtdata.lsc.gov/data/eviction
- https://www.nbcnews.com/politics/trump-administration/trump-administration-2025-homelessness-data-hud-census-rcna256322
- https://laist.com/news/health/homeless-count-delay-lahsa-hud-data-release-results-review-lawsuit
- https://community.solutions/wp-content/uploads/2026/04/2025-homelessness-estimatesFINAL.pdf
- https://endhomelessness.org/state-of-homelessness/
- https://endhomelessness.org/resources/research-and-analysis/2026-national-homelessness-estimate/
- https://www.epi.org/publication/nearly-1-billion-in-stolen-wages-was-recovered-for-workers-in-2025/
- https://smlr.rutgers.edu/node/8469
- https://violationtracker.goodjobsfirst.org/
- https://www.dol.gov/agencies/eta/foreign-labor/performance
- https://seasonaljobs.dol.gov/ (status only)
- https://www.sec.gov/files/33-11420-fact-sheet.pdf
- https://www.fac.gov/ , https://www.fac.gov/data/ , https://api.fac.gov/general (two successful queries)
- https://propertytaxproject.uchicago.edu/
- https://www.zoningatlas.org/about
- https://preservationdatabase.org/
- https://homeequitytheft.org/

Tried and failed (not counted as opened): hudoig.gov top-management-challenges pages (403/404), enforcedata.dol.gov catalog (JavaScript only), whoownswhat.justfix.org/en/about (JavaScript only), federalregister.gov document 2026-12787 (redirect to unblock page), xbrl.us state-and-local page (404).
