# Discovery notes: Public health data and surveillance

Scout territory: D05, public health data and surveillance (overdose, infectious disease, drug and device safety, drug supply, vital statistics, death investigation, local health-department capacity, effects of 2025-26 federal cuts). Date: 2026-12-18.

**What I found.** The territory is rich in documented, unresolved problems, but most of them are funding, staffing or legal-authority problems that software from an outsider cannot fix. The places where an independent developer has a real wedge share one pattern: a public, machine-readable feed already exists (open medical-examiner case data, openFDA device reports and recalls, the data.cdc.gov catalog, USAspending subawards), professionals have said in print that nobody is turning it into the accountability or early-warning product they need, and the existing tools are either manual one-off audits or narrow research pipelines. The strongest candidates are a reporting-integrity scorecard for FDA device adverse-event reports (D05-03) and a revision-aware overdose signal built from open medical-examiner data (D05-01). Several seed leads are saturated (outbreak tracking, drug-factory lookup) or not software-solvable (wastewater funding, forensic pathologist shortage).

**How I searched.** Acknowledgment sources first (GAO reports from December 2025 to July 2026, HHS OIG 2026 top challenges, a NIST workshop report, Senate testimony, peer-reviewed audits, professional associations), then current-status checks, then live checks of the datasets with small API calls, then a first-pass incumbent search. **Important limitation:** the shared web-search budget ran out about two thirds of the way through. After that I could only open known URLs and query APIs. Incumbent checks for D05-03, D05-04, D05-07 and D05-08 are therefore thinner than I wanted, and I could not develop as many own-discovery problems as the brief asked for (3 of 9 are own discovery, not half). Items affected are flagged.

**Labels.** VERIFIED = I opened a source that states it. Where the number or date was additionally confirmed by grep on the raw page or by a direct API call, I say "grep-confirmed" or "API-checked". "WebFetch reading" means a small model read the page for me and I did not independently confirm the exact figure. INFERENCE = my reasoning. SPECULATION = plausible, untested. [SEARCH-RESULT ONLY] = seen in a search summary, source not opened.

## Problems

### D05-01. No timely, public, cross-jurisdiction signal of overdose deaths
- **Origin:** seed lead
- **Problem in plain terms:** Official overdose death counts arrive about four months late nationally and are suppressed for small counties. Health departments, harm-reduction groups and reporters cannot see a local spike, or the arrival of a new drug in death records, until months afterwards. A handful of medical examiner and coroner (ME/C) offices publish case-level data daily, but nobody maintains a public product that harmonises them and corrects for the fact that recent cases are still pending.
- **Concrete example:** Cook County's public case archive showed deaths dated the same day I queried it (2026-12-18), with 59 to 80 opioid-flagged deaths a month for June to October 2026 and only 27 so far for November, because recent cases are still awaiting toxicology (API-checked). CDC's county-level provisional file was last updated 2026-10-14 (API-checked).
- **Who has acknowledged it:**
  - CDC/NCHS: provisional overdose counts lag because deaths need investigation; county counts may be incomplete. "Provisional County-Level Drug Overdose Death Counts", https://www.cdc.gov/nchs/nvss/vsrr/prov-county-drug-overdose.htm [SEARCH-RESULT ONLY]
  - A January 2026 analysis cited a lag of about four months in provisional files and about five in WONDER; trends could not be determined in nearly half of counties because counts of 1 to 9 are withheld. [SEARCH-RESULT ONLY, source page not identified]
  - Researchers at RTI and the University of Kentucky: built a pipeline over six open ME/C sources and urged more offices to release open data and policymakers to fund it. "Mapping the overdose crisis: 6 locations using open medical examiner data", JAMIA Open 2025, https://academic.oup.com/jamiaopen/article/doi/10.1093/jamiaopen/ooaf140/8307000 [OPENED, WebFetch reading]
  - Annals of Internal Medicine audit (January 2026): drug overdose death data were among 38 frequently updated CDC databases with unexplained pauses in 2025. Reported in Scientific American, 2026-02-03, https://www.scientificamerican.com/article/states-and-medical-societies-are-stepping-up-to-fill-the-cdcs-data-void/ [OPENED]; the Annals paper itself [SEARCH-RESULT ONLY]
  - NCHS describes its own weekly model-based early estimates as highly uncertain. https://catalog.data.gov/dataset/early-model-based-provisional-estimates-of-drug-overdose-suicide-and-transportation-relate-b35b2 [SEARCH-RESULT ONLY]
- **Still unresolved as of late 2026?** Yes. CDC launched an "Overdose Prevention Data Channel" on 2026-08-31, but it repackages SUDORS, DOSE and NVSS; the provisional figures it cited covered a period ending about five months earlier (VERIFIED, WebFetch reading, https://cdc.gov/media/releases/2026/cdc-launches-new-overdose-prevention-data-channel.html). SUDORS is closed out only twice a year [SEARCH-RESULT ONLY].
- **How professionals handle it today:** They read CDC's monthly provisional release, their own county dashboard if one exists (King County, Milwaukee County, Maricopa County publish them [SEARCH-RESULT ONLY]), and restricted ODMAP if they are a participating agency. Cross-county comparison is done by hand; Maricopa County explicitly warns against comparing its dashboard with other jurisdictions [SEARCH-RESULT ONLY].
- **Why it remains unresolved:** Death investigation takes weeks (toxicology); ME/C offices are county-run with different systems; ODMAP is restricted to agencies; nobody is funded to harmonise open ME/C feeds; open data exists in only a minority of jurisdictions.
- **Can software from an outsider help?** Partly. Software can harmonise the open feeds, model the pending-case backlog to nowcast, and detect new substances in cause-of-death text. It cannot create data where offices publish nothing, so coverage will be a set of sentinel jurisdictions, mostly urban.
- **Public data and access:**
  - Cook County Medical Examiner Case Archive, https://datacatalog.cookcountyil.gov/resource/cjeq-bs86.json, Socrata JSON/CSV, about 100,562 rows, updated daily, no login. [CHECKED: max death date 2026-12-18; opioid flag field present]
  - Santa Clara County Medical Examiner-Coroner full dataset, https://data.sccgov.org/resource/s3fb-yrjp.json, Socrata, daily, includes cause-of-death text, case status, coordinates; separate opioid, fentanyl, heat-related, unhoused and in-custody subsets. [CHECKED: latest case dated 2026-12-14, status "Open"]
  - San Diego County Medical Examiner Cases, https://data.sandiegocounty.gov/resource/jkvb-n4p7.json, Socrata, about 89,875 rows. [CHECKED: latest death date 2026-07-31, so months behind]
  - Connecticut accidental drug deaths, https://data.ct.gov/resource/rybz-nyjw.json, Socrata, annual. [CHECKED: latest date 2024-12-31]
  - Milwaukee County and Sacramento County publish through ArcGIS (per the JAMIA Open paper). [NOT CHECKED]
  - CDC VSRR provisional counts, https://data.cdc.gov/api/views/xkb8-kh2a.json (national/state, monthly) and https://data.cdc.gov/api/views/gb4e-yj24.json (county). [CHECKED: metadata loads; county file last updated 2026-10-14]
  - A Socrata catalog search for "medical examiner" returned 110 datasets, but almost all belong to Cook and Santa Clara counties. [CHECKED] INFERENCE: other offices use ArcGIS, Tableau or Power BI, so discovery needs per-portal work.
- **Existing solutions found (first pass):**
  - UK-IPOP/open-data-pipeline, https://github.com/UK-IPOP/open-data-pipeline: the JAMIA Open pipeline; six locations; weekly refresh; GPL-3.0; last push 2026-12-14; 3 stars. [CHECKED via GitHub API] It publishes processed data, not a nowcast or public-facing index; authors list near-real-time dashboards, lag modelling and more offices as future work.
  - CDC/NCHS weekly early model-based estimates: national/state, self-described as highly uncertain; excludes some states. [SEARCH-RESULT ONLY]
  - ODMAP (Washington/Baltimore HIDTA): near-real-time suspected overdose events, restricted to agencies. [SEARCH-RESULT ONLY]
  - Sumner et al., JAMA Network Open 2022: weekly national nowcast from five proxy sources for 2014-2019; a paper, not a running service. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9305381/ [SEARCH-RESULT ONLY]
  - County dashboards (King, Milwaukee, Maricopa, San Francisco OCME monthly reports): single-jurisdiction. [SEARCH-RESULT ONLY]
  - Non-U.S.: Canada's Health Infobase publishes national substance-harm surveillance, https://health-infobase.canada.ca/substance-related-harms/ [SEARCH-RESULT ONLY]; no direct analogue of an open ME-feed index found.
- **Gap hypothesis:** A research pipeline exists, but no maintained public "sentinel index" that (a) discovers and ingests more than six open ME/C feeds, (b) models each office's pending-to-final delay so that the last 8 to 12 weeks are nowcast with uncertainty, and (c) flags first appearances of substances (medetomidine, nitazenes) in cause-of-death text. It exists only partly because the academic group's incentive is a paper, and CDC cannot bless unofficial local data.
- **Possible product angle:** An open "sentinel overdose index": per-jurisdiction reporting-delay models, a weekly nowcast with intervals, backtests against later CDC finals, and a substance-emergence monitor over free-text causes of death. Contribute upstream to the UK-IPOP pipeline rather than compete with it.
- **Who would use it:** County and state overdose epidemiologists outside the covered counties (as a regional leading indicator), harm-reduction organisations, state opioid-settlement councils, data reporters at local and national outlets.
- **News hook:** "Independent index shows overdose trend four months before CDC"; particularly salient while CDC overdose data pipelines have had unexplained pauses.
- **Biggest kill risk:** Coverage. A dozen mostly urban counties are not a national index; if a backtest shows the sentinel set does not track national turning points, the product is a multi-county dashboard. Second risk: the UK-IPOP team or CDC ships the same thing.
- **Scores (1-5):** impact 4 (lives; delayed response) / gap 3 (research pipeline exists, clear wedge) / recognition 4 / adoption 4 (public web product, no permission needed) / sophistication 4 (right-truncation nowcasting, text extraction, heterogeneous ingestion) / feasibility 4.

### D05-02. Federal health datasets go stale or change without notice, and audits are manual
- **Origin:** seed lead
- **Problem in plain terms:** In 2025-26 many CDC datasets stopped updating, were removed, or changed variables with no announcement. Researchers, state epidemiologists and reporters find out by accident. The audits that documented this were done by hand, once.
- **Concrete example:** The data.cdc.gov catalog still lists vaccination-coverage datasets whose data were last updated between January and May 2025, for example "Weekly Cumulative RSV Vaccination Coverage and Intent" (2025-05) and "Vaccination Coverage among Pregnant Women" (2025-01) (API-checked 2026-12-18).
- **Who has acknowledged it:**
  - Researchers from Vanderbilt, UNC and Boston University School of Law, Annals of Internal Medicine, January 2026: manually reviewed 1,359 CDC databases; of 82 updated at least monthly, 38 (46%) had unexplained pauses as of 2025-10-28; 33 of the 38 were vaccination-related; only one had resumed by 2025-12-02. They called for status notices on every database. [SEARCH-RESULT ONLY for the paper; figures repeated in Scientific American, OPENED, https://www.scientificamerican.com/article/states-and-medical-societies-are-stepping-up-to-fill-the-cdcs-data-void/]
  - American Statistical Association, "The Nation's Data at Risk" 2025 report and 2026 update: NCHS lost about 10% of staff through September 2025 and about 110 more were laid off in October 2025; some data products delayed, suspended or cancelled. https://www.amstat.org/docs/default-source/amstat-documents/the-nations-data-at-risk-2025/The-Nations-Data-at-Risk-2025-Report.pdf [SEARCH-RESULT ONLY]
  - KFF, "Disappearing Federal Data: Implications for Addressing Health Disparities", https://www.kff.org/racial-equity-and-health-policy/disappearing-federal-data-implications-for-addressing-health-disparities/ [SEARCH-RESULT ONLY]
  - Michigan Advance, 2026-07-09: HIV incidence and prevalence estimates still not updated as of July 2026. https://michiganadvance.com/2026/07/09/gaps-in-cdcs-public-health-data-create-dangerous-blind-spots-for-disease-tracking-and-prevention/ [SEARCH-RESULT ONLY]
  - GAO-26-107610 (2026-07-30, grep-confirmed date): experts cited burdensome data requests on jurisdictions and lack of interoperability in federal surveillance. https://files.gao.gov/reports/GAO-26-107610/index.html [OPENED]
- **Still unresolved as of late 2026?** Yes, on my own check: of 1,103 datasets in the data.cdc.gov catalog, 116 were last updated in 2025 and several weekly or monthly vaccination series have not moved since spring 2025 (API-checked). Some paused series did resume (Scientific American).
- **How professionals handle it today:** They notice a familiar number has not changed, check the Wayback Machine, ask colleagues, or read DataIndex.us, STAT and trade newsletters. The Association of Health Care Journalists recommends DataIndex.us plus Klaxon page alerts (VERIFIED, https://healthjournalism.org/blog/2026/11/dataindex-us-government-data-tracker/).
- **Why it remains unresolved:** The agency does not publish status notices; no law requires them; the people who used to answer questions were laid off; monitoring thousands of datasets by hand is nobody's job.
- **Can software from an outsider help?** Yes for detection and documentation; no for restoring the data. Staleness is mechanically detectable: each dataset's metadata carries a declared update frequency (for example "R/P1M") and a last-rows-updated timestamp (API-checked on dataset xkb8-kh2a).
- **Public data and access:**
  - Socrata discovery API, https://api.us.socrata.com/api/catalog/v1?domains=data.cdc.gov, JSON, no key needed for light use. [CHECKED: 1,103 datasets, each with data_updated_at]
  - Per-dataset metadata, https://data.cdc.gov/api/views/{id}.json, includes rowsUpdatedAt and "Update Frequency". [CHECKED]
  - Federal Register and OMB Information Collection Requests (public). [NOT CHECKED]
  - Internet Archive snapshots for history. [NOT CHECKED]
- **Existing solutions found (first pass):**
  - DataIndex.us, https://dataindex.us/: monitors federal data availability and collection changes; products are Take Action (comment periods), Change Requests (ICRs), Data Checkup for selected collections, and a Terminations Tracker with 375 entries as of October 2026 (38 terminated products, 337 removed data elements). The home page does not describe automated staleness checks or tracking of revised values. [OPENED both pages, WebFetch reading]
  - STAT: has monitored and archived data.cdc.gov since 2025-01-31. https://www.statnews.com/2025/02/14/tracking-cdc-data-changes-trump-executive-order-targets-gender/ [SEARCH-RESULT ONLY]
  - Data Foundation monthly reports on federal data changes; Data Rescue Project and DataLumos (ICPSR) for archiving. [SEARCH-RESULT ONLY]
  - Klaxon, open-source page-change alerts. [VERIFIED via the AHCJ article]
  - The Annals audit: manual, one point in time.
- **Gap hypothesis:** Archiving and termination tracking are covered. What I did not find is a continuous, automated monitor that compares each dataset's declared cadence with its actual update history, diffs schemas and published values between releases (silent revisions, dropped categories), and exposes that as a public status page and alert feed. INFERENCE: it is missing because incumbents are small teams focused on archiving and on the survey-approval process, not on row-level diffing. I could not confirm what DataIndex.us "Data Checkup" does internally, so this gap may be narrower than it looks.
- **Possible product angle:** A "status page for federal health data": expected-versus-actual cadence, schema and value diffs, a change log citable by journalists, and an API. Offer it to DataIndex.us as a component rather than as a rival.
- **Who would use it:** Health data reporters (AHCJ members), state and local epidemiologists who depend on CDC feeds, academic researchers, the groups already tracking data loss.
- **News hook:** A live, reproducible version of the Annals audit; any newly detected silent revision is a story.
- **Biggest kill risk:** Incumbent overlap (DataIndex.us or STAT may already do most of this); also low engineering depth if it stops at staleness flags.
- **Scores (1-5):** impact 4 / gap 3 (partial incumbents; automated diffing wedge unconfirmed) / recognition 4 / adoption 5 / sophistication 3 / feasibility 5.

### D05-03. Device adverse-event reports reach the FDA late, in batches and misfiled, and nobody keeps score
- **Origin:** seed lead
- **Problem in plain terms:** Manufacturers must report device-related deaths, injuries and malfunctions to the FDA within 30 days. Studies show a large share arrive late, sometimes in bulk long after the event, and that some deaths are filed as injuries or malfunctions. The FDA's public database (MAUDE) is the raw material for clinicians, hospital safety officers and journalists, but it has no view of reporting quality by manufacturer or device.
- **Concrete example:** In one BMJ study, nearly all late reports for one glucose monitor were released in the month of its recall (VERIFIED, WebFetch reading of PMC11898541).
- **Who has acknowledged it:**
  - Researchers at Washington University in St Louis, Minnesota, UCSF and Yale, BMJ, 2025-03-12: of 4,432,548 initial manufacturer reports (September 2019 to December 2022), 71.0% were on time, 4.5% were 31 to 180 days late, 9.1% were more than 180 days late and 15.5% had missing or invalid dates; three manufacturers and 13 devices accounted for 54.8% of late reports (grep-confirmed). They suggest that government or non-government groups could publish lists of late reporters. https://pmc.ncbi.nlm.nih.gov/articles/PMC11898541 [OPENED]
  - Lalani et al., JAMA Internal Medicine 2021: about 23% of sampled reports describing a patient death were filed in another category; the FDA reviews all death reports but not all injury or malfunction reports. https://jamanetwork.com/journals/jamainternalmedicine/fullarticle/2782344 [SEARCH-RESULT ONLY]
  - A further BMJ study (data July 2019 to June 2025) of 6,308 summary reports found many with insufficient information and 55% past the 30-day deadline. https://bmjgroup.com/medical-device-adverse-event-reports-are-often-incomplete-inaccurate-and-delayed/ [SEARCH-RESULT ONLY]
  - HHS OIG, 2026 Top Management and Performance Challenges: lists ensuring safety of FDA-regulated products as a top challenge and says inspection capacity "remains under strain" (text extracted and read). https://www.oig.hhs.gov/documents/tmc/11981/2026_OIG_TMPCs.pdf [OPENED]
- **Still unresolved as of late 2026?** Likely yes. The FDA is moving to a consolidated Adverse Event Monitoring System intended to publish reports faster [SEARCH-RESULT ONLY]; faster publication does not address lateness or misfiling by the submitter. I found no FDA product that scores reporting timeliness. Not confirmed with a 2026 FDA source.
- **How professionals handle it today:** Hospital safety staff and reporters search MAUDE by device name, read narratives one by one, or pull openFDA. Academic groups write one-off scripts. Email alerts on new reports are available from a free third-party tool.
- **Why it remains unresolved:** The FDA frames MAUDE as a passive system not meant for rate comparisons; enforcement of the 30-day rule is rare; the agency lost staff in 2025; publishing a league table of late reporters is politically and legally uncomfortable for a regulator; academics publish a paper and move on.
- **Can software from an outsider help?** Yes for transparency and triage: the dates and narratives needed are public. It cannot fix under-reporting (events never reported) or prove causation.
- **Public data and access:**
  - openFDA device event API, https://api.fda.gov/device/event.json, JSON, 27,115,485 records, last updated 2026-12-09, no key for light use (rate limits apply). [CHECKED: fields include date_of_event, date_received, date_facility_aware, date_report, summary_report_flag, event_type, device, narrative text]
  - MAUDE bulk downloads from FDA (zip files). [NOT CHECKED]
  - openFDA device recall API (see D05-04) for linking late bursts to recalls. [CHECKED]
  - BMJ study code and data on Mendeley Data. [NOT CHECKED]
- **Existing solutions found (first pass; search budget ran out before I finished):**
  - Innolitics MAUDE Alerts, https://innolitics.com/portfolio/maude-alerts/: free email alerts and CSV export on new reports. No lateness or misclassification analysis. [SEARCH-RESULT ONLY]
  - openFDA itself and the FDA MAUDE search page.
  - Academic prototypes for interactive MAUDE visualisation (UTMB). [SEARCH-RESULT ONLY]
  - ICIJ's Implant Files and its international device database (2018-19). [SEARCH-RESULT ONLY]
  - Commercial device-safety analytics vendors exist (I recall Device Events and Basil Systems). [NOT CHECKED; from memory, UNVERIFIED]
  - The BMJ authors mention no existing public tracker of manufacturer lateness. [VERIFIED, WebFetch reading]
- **Gap hypothesis:** No public, continuously updated "reporting integrity" view of MAUDE exists: lateness distributions by manufacturer and device, detection of batch dumps, share of missing dates, and narrative-based reclassification of likely deaths filed as injury or malfunction. It is missing because the regulator will not rank firms, vendors sell to industry rather than to the public, and the academic work is episodic.
- **Possible product angle:** An open pipeline over all 27 million reports: lateness and burst detection, an evaluated language-model classifier for death and serious-injury mentions in narratives (validated against the published manual samples), a searchable public scorecard, and methods notes that respect the FDA's caveats. Careful wording: "reports filed late per the dates manufacturers supplied", not accusations.
- **Who would use it:** Hospital patient-safety and value-analysis committees, device-safety researchers, health reporters, congressional oversight staff, plaintiffs' and defence analysts.
- **News hook:** "A third of device injury reports arrive late; here is the live scoreboard"; the 2025-26 FDA staffing cuts and GAO's December 2025 recall report make device oversight topical.
- **Biggest kill risk:** A commercial or academic incumbent I could not check already does this; or the AEMS migration changes data structure. Also reputational and legal care needed when naming firms from self-reported dates.
- **Scores (1-5):** impact 4 / gap 4 (peer-reviewed authors say no such list exists; incumbent check incomplete) / recognition 4 / adoption 4 / sophistication 4 / feasibility 4.

### D05-04. Device recalls stay open for years and FDA cannot keep up with follow-through
- **Origin:** seed lead (the seed named device recalls; the specifics come from GAO)
- **Problem in plain terms:** After a device recall starts, the FDA is supposed to check that it worked and then close it. GAO found the agency lacks staff to do this, so most recalls stay open, and providers and patients cannot tell which recalls are still live risks.
- **Concrete example:** Class I recalls, the highest risk, averaged 263 business days from the manufacturer's completion to FDA termination, with a range of 11 to 882 days (grep-confirmed).
- **Who has acknowledged it:**
  - GAO, "Medical Device Recalls: HHS and FDA Should Address Limitations in Oversight of Recall Process", GAO-26-107619, letter dated 2025-12-08: 3,934 recalls in fiscal 2020-2024, all voluntary; 62 percent still ongoing; 74 percent exceeded FDA's termination goal; officials said termination is on the "back burner"; FDA has mandated a recall four times since 1990 (all grep-confirmed). Planned recall hires were stopped by the 2025 hiring freeze (WebFetch reading). https://files.gao.gov/reports/GAO-26-107619/index.html [OPENED]
  - Stakeholders told GAO that FDA does not explain classification decisions and that long-open recalls confuse patients and providers (WebFetch reading, same report).
  - Health Affairs Forefront, "Reforming the medical device recall process", https://www.healthaffairs.org/content/forefront/reforming-medical-device-recall-process-call-accountability [SEARCH-RESULT ONLY]
  - JAMA Internal Medicine study: complete unique device identifiers were available in only a minority of recall notices. https://jamanetwork.com/journals/jamainternalmedicine/article-abstract/2804635 [SEARCH-RESULT ONLY]
- **Still unresolved as of late 2026?** Probably. HHS concurred with the workforce-planning recommendation and said it would consider the authority recommendation (WebFetch reading). I found no evidence of implementation; not checked against GAO's recommendation-status page.
- **How professionals handle it today:** Hospitals rely on manufacturer letters, the FDA recall database and paid recall-management services (I recall ECRI, Inmar and oneSOURCE offering these [NOT CHECKED; from memory, UNVERIFIED]). Matching a notice to inventory is manual when identifiers are buried in free text.
- **Why it remains unresolved:** Staffing; no authority to force manufacturers to adopt FDA's recall-strategy changes; identifiers not structured in notices.
- **Can software from an outsider help?** Partly. Software can make the backlog and each firm's follow-through visible and can extract device identifiers from free text. It cannot perform audit checks or terminate recalls.
- **Public data and access:**
  - openFDA device recall API, https://api.fda.gov/device/recall.json, JSON, 60,043 records, updated 2026-12-18. [CHECKED: fields include recall_status, event_date_initiated, event_date_posted, k_numbers, product_code, root_cause_description, and UDI-DI values inside the free-text code_info field]
  - openFDA device enforcement, 510(k), PMA and UDI (GUDID) endpoints. [NOT CHECKED]
- **Existing solutions found (first pass; incomplete):**
  - FDA recall database and openFDA.
  - Commercial hospital recall-management products. [NOT CHECKED]
  - GAO's own one-time analysis.
- **Gap hypothesis:** No public tracker shows recall ageing, time-to-classify and time-to-terminate by firm and product type, or links each recall to the adverse-event history that preceded it and to the 510(k) lineage of the device. Hospitals are served commercially; the public-accountability view is not.
- **Possible product angle:** Best treated as a module of D05-03: a recall "ageing ledger" with identifier extraction, joined to MAUDE bursts before each recall and to predicate-device chains.
- **Who would use it:** Patient-safety organisations, health reporters, Senate and House oversight staff (the GAO report was requested by a senator), hospital supply-chain analysts without a paid service.
- **News hook:** GAO's finding that most recalls from five years remain open, updated live.
- **Biggest kill risk:** Low novelty if it is only a dashboard of GAO's statistics; hospital users already have paid tools.
- **Scores (1-5):** impact 4 / gap 3 / recognition 3 / adoption 3 / sophistication 3 / feasibility 4.

### D05-05. Detection of new street-drug adulterants is slowed by siloed, unstandardised lab data
- **Origin:** seed lead (evidence from GAO and NIST found during the search)
- **Problem in plain terms:** When a new substance such as medetomidine or a nitazene enters the drug supply, the first detections sit in different places: seized-drug crime labs, community drug-checking services, hospital toxicology, medical examiners. These groups use different names, formats and release schedules, and law-enforcement labs often do not share with public health. Each learns of the threat late.
- **Concrete example:** GAO reports that medical examiners depend on seized-drug chemists to identify a new drug before they can test for it, and that law enforcement may not share current information with medical examiners and hospitals (grep-confirmed sentence). A SUPPORT Act pilot to coordinate public-health and law-enforcement labs was authorised but not undertaken (grep-confirmed up to "was not unde[rtaken]"; reason given as lack of appropriations in the WebFetch reading).
- **Who has acknowledged it:**
  - GAO, "Street Drug Analysis: Factors Affecting the Detection and Identification of Emerging Substances", GAO-26-107763, 2026-02-03 (date grep-confirmed): reporting requirements and testing comprehensiveness vary among labs, which can lead to missed data (grep-confirmed, heading "Unstandardized reporting"). GAO made no recommendations. https://files.gao.gov/reports/GAO-26-107763/index.html [OPENED]
  - NIST, "Towards Increased Data Sharing and Standardization for Illicit Drug Analysis and Monitoring", SP 1500-40, published 2026-07-07, from a June 2025 workshop under the TRANQ Research Act: finds siloed storage, inconsistent terminology and administrative burden; proposes a data consortium, a standard drug ontology and, long term, real-time national dashboards (WebFetch reading). https://www.nist.gov/publications/towards-increased-data-sharing-and-standardization-illicit-drug-analysis-and-monitoring [OPENED]
  - CDC Health Alert Network advisory on medetomidine, 2026-04-02, https://www.cdc.gov/han/php/notices/han00527.html; reported detections rose from 2,616 in 2024 to 8,233 in 2025. [SEARCH-RESULT ONLY]
  - DEA public safety advisory on nitazenes, 2026-05-12, https://www.dea.gov/press-releases/2026/05/12/public-safety-advisory [SEARCH-RESULT ONLY]
- **Still unresolved as of late 2026?** Yes. The NIST report (July 2026) describes standards and dashboards as future work.
- **How professionals handle it today:** Personal contacts and state working groups; newsletters and bulletins (NDEWS weekly briefings, CFSRE NPS Discovery reports, NIST monthly newsletters, HIDTA bulletins); each drug-checking programme's own results page.
- **Why it remains unresolved:** No national reporting standard; law-enforcement sensitivity; unfunded coordination pilot; reference standards for new compounds take months; each source names compounds differently.
- **Can software from an outsider help?** Partly. An outsider can harmonise the public outputs (drug-checking results, public bulletins, cause-of-death text from open ME data) with a shared vocabulary and compute first-detection timelines. An outsider cannot obtain crime-lab data that agencies decline to share.
- **Public data and access:**
  - UNC Street Drug Analysis Lab, https://www.streetsafe.supply/ and https://results.streetsafe.supply/: states that all data are anonymous and publicly available; research use by contacting the lab; no documented API or licence. [CHECKED: both respond HTTP 200; bulk access terms not established]
  - NDEWS, https://ndews.org/: weekly briefings and sentinel-site reports; NIDA-funded. [CHECKED: site responds; funding outlook not established]
  - CFSRE NPS Discovery reports (PDF). [NOT CHECKED]
  - DEA NFLIS public reports; excludes private labs, ME offices and drug-checking sites (per GAO, WebFetch reading). [NOT CHECKED]
  - NYC health department drug-checking data page, https://www.nyc.gov/site/doh/health/health-topics/drug-checking-data.page [SEARCH-RESULT ONLY]
  - Open ME case data with cause-of-death text (see D05-01). [CHECKED]
- **Existing solutions found (first pass):**
  - NDEWS (University of Florida and partners, NIDA-funded): the closest thing to a national early-warning hub; narrative briefings rather than a harmonised open dataset. [site checked; characterisation is INFERENCE]
  - CFSRE NPS Discovery: authoritative on new compounds; reports, not an open cross-source feed. [SEARCH-RESULT ONLY]
  - StreetCheck (community drug-checking data platform; Vermont contributes to it). [SEARCH-RESULT ONLY]
  - UNC lab public results. [CHECKED]
  - Non-U.S.: the European TEDI network pools drug-checking results on a common form, published by the EU Drugs Agency. https://euda.europa.eu/data/repository/statistical-bulletin-2025-%E2%80%94%C2%A0drug-checking-data-tedi-network_en [SEARCH-RESULT ONLY]
- **Gap hypothesis:** The U.S. has several good single-source programmes and no open cross-source layer: a compound-name normaliser and ontology, plus a timeline of "first seen in drug checking / in seizures bulletins / in death records" by region. NIST names this as needed. It is missing because no one is funded to integrate across law enforcement and public health, and the federal standards process is slow.
- **Possible product angle:** An open drug-name ontology and entity-resolution service for novel substances, and a public emergence timeline built only from public sources, offered to NDEWS and drug-checking programmes as shared infrastructure.
- **Who would use it:** Drug-checking programmes, state overdose epidemiologists, ME/C toxicology leads deciding what to add to panels, harm-reduction organisations, NIST's proposed consortium.
- **News hook:** "How long did medetomidine circulate before it showed up in death records?"
- **Biggest kill risk:** Data-use terms of the drug-checking programmes; NDEWS, CFSRE or NIST may see this as their job and already have internal versions; small professional user base.
- **Scores (1-5):** impact 4 / gap 3 / recognition 3 / adoption 3 / sophistication 4 / feasibility 3.

### D05-06. School-level vaccination coverage is a patchwork that even some health departments cannot see
- **Origin:** own discovery (adjacent to the seed lead on vaccine data needs; the specific problem came from the sources below)
- **Problem in plain terms:** Measles spreads through under-vaccinated schools, but coverage is usually published only by county or state, which hides the pockets. Some states post school-level rates, some post stale ones, some do not collect them until an outbreak.
- **Concrete example:** In Texas, schools report only district-wide rates; Florida posts only county-level data; California's interactive school database stops at 2021-22 (VERIFIED, WebFetch reading, Chalkbeat/Healthbeat, 2026-09-09). During South Carolina's outbreak, exposures at 33 schools led 874 students to quarantine (same source).
- **Who has acknowledged it:**
  - Healthbeat/Chalkbeat, 2026-09-09: access to school-level data depends on the state; Clemson researchers say school-level rates let officials target interventions. https://www.chalkbeat.org/2026/09/09/school-vaccination-rates-reveal-measles-outbreak-risks/ [OPENED]
  - NBC News with Stanford (six-month investigation): compiled county-level kindergarten data via scores of records requests; documented states with no recent or no local data (for example Montana stopped collecting after 2019; Florida has no kindergarten exemption data after 2021-22) and incompatible definitions. https://www.nbcnews.com/news/amp/rcna229853 [OPENED, WebFetch reading]
  - CDC SchoolVaxView notes that collection methods differ by state. https://www.cdc.gov/schoolvaxview/data [SEARCH-RESULT ONLY]
  - CDC reported kindergarten exemptions at 4.2% for 2025-26 and MMR coverage at 92.4%. [SEARCH-RESULT ONLY, via Axios/CIDRAP/KFF summaries]
- **Still unresolved as of late 2026?** Yes, per the September 2026 reporting. 2026 measles cases exceeded the 2025 total [SEARCH-RESULT ONLY].
- **How professionals handle it today:** State health departments publish what they have in their own formats; newsrooms file records requests and hand-clean spreadsheets; academic groups (Clemson, Cornell) model risk for one state at a time.
- **Why it remains unresolved:** State law decides what is collected; privacy suppression for small schools; no federal school-level collection; formats range from dashboards to PDFs.
- **Can software from an outsider help?** Partly. Harmonising what is public is feasible; states that do not collect or release data stay dark without records requests or legislation.
- **Public data and access:**
  - State dashboards and files, for example Washington (https://doh.wa.gov/data-statistical-reports/washington-tracking-network-wtn/school-immunization), Minnesota, Pennsylvania (new 2026 tool), South Carolina. [SEARCH-RESULT ONLY / NOT CHECKED]
  - CDC SchoolVaxView (state level only). [NOT CHECKED]
- **Existing solutions found (first pass):**
  - NBC News/Stanford county-level database and lookup. [OPENED; download terms not stated]
  - CBS News: school-level data for 19 states, about 8,500 schools below 95% for measles. [SEARCH-RESULT ONLY]
  - Washington Post kindergarten-rate analysis. [SEARCH-RESULT ONLY]
  - Pittsburgh Post-Gazette database of more than 3,000 Pennsylvania schools. [SEARCH-RESULT ONLY]
  - Johns Hopkins measles tracker and IVAC analyses. [SEARCH-RESULT ONLY]
- **Gap hypothesis:** Several strong newsroom datasets exist but are snapshots; none is a maintained, open, all-available-states school-level dataset with yearly refresh and consistent definitions. The gap is maintenance, not discovery.
- **Possible product angle:** An open, versioned school-level immunisation dataset with scrapers per state, harmonised definitions, small-cell handling, and an outbreak-risk model joined to school enrolment data. Would need newsroom or academic partners for the records-request states.
- **Who would use it:** Local health departments in states with poor tooling, school nurses and district officials, reporters during outbreaks, modelling groups.
- **News hook:** Measles at a multi-decade high; "look up your school" tools have already drawn national coverage.
- **Biggest kill risk:** Saturation by well-resourced newsrooms; heavy manual data work with little engineering depth.
- **Scores (1-5):** impact 4 / gap 2 / recognition 4 / adoption 4 / sophistication 3 / feasibility 3.

### D05-07. Nobody counts deaths among people experiencing homelessness nationally
- **Origin:** own discovery
- **Problem in plain terms:** No federal agency collects deaths of homeless people. Counts come from a few dozen local reports with different definitions and time frames, so there is no reliable national number or trend at a time when homelessness policy is contested.
- **Concrete example:** Pierce County, Washington warns that its figures cover only deaths its medical examiner investigated, about 17% of county deaths [SEARCH-RESULT ONLY]. Multnomah County combines medical-examiner and vital records to find 372 deaths in 2024 [SEARCH-RESULT ONLY].
- **Who has acknowledged it:**
  - National Health Care for the Homeless Council (NHCHC), JPHMP Direct, May 2025: a review of 17 state and local reports found a national estimate infeasible because sources, definitions and time frames differ; federal data-modernisation efforts that might have helped are now uncertain. https://jphmpdirect.com/homeless-mortality-data-moving-forward-amid-changing-federal-priorities/amp/ [OPENED, WebFetch reading]
  - Health Affairs 2023 study: no federal agency collects nationwide homeless mortality data; authors assembled their own dataset from local records. https://www.healthaffairs.org/doi/pdf/10.1377/hlthaff.2023.01039 [SEARCH-RESULT ONLY; direct fetch returned HTTP 403]
  - NHCHC "Mortality and Homelessness" brief, 2024. https://nhchc.org/wp-content/uploads/2024/11/mortality-and-homelessness.pdf [SEARCH-RESULT ONLY]
- **Still unresolved as of late 2026?** Yes as far as I could establish; I found no national system launched in 2025-26 [search summary]. Local reports continue (Los Angeles County, March 2026; New York City 2026) [SEARCH-RESULT ONLY].
- **How professionals handle it today:** Local health departments and advocates produce annual PDF reports from ME/C records, sometimes linked to homeless-services data; NHCHC offers a toolkit and a working group.
- **Why it remains unresolved:** Death certificates have no housing-status field; identification depends on investigators noting it; no federal mandate; linking to homeless-services records needs data-sharing agreements.
- **Can software from an outsider help?** Partly. An outsider can harmonise published local counts and use the few open ME/C feeds that flag housing status. The core barrier (housing status is not recorded) is not a software problem.
- **Public data and access:**
  - Santa Clara County "Unhoused (Homeless) Deaths" dataset, https://data.sccgov.org/resource/kemd-3zbq.json, Socrata, 1,788 case-level rows with cause, manner, date and location. [CHECKED]
  - Annual reports from Los Angeles County, New York City, Multnomah County, Harris County and others (PDF). [SEARCH-RESULT ONLY]
  - Cook County publishes unclaimed and indigent-cremation datasets, not a homeless flag. [CHECKED in catalog listing]
- **Existing solutions found (first pass; incomplete):**
  - NHCHC Homeless Mortality Data Toolkit (2021) and working group. [VERIFIED via JPHMP Direct]
  - The Health Affairs authors' compiled dataset. [SEARCH-RESULT ONLY; availability not established]
  - I recall a volunteer "Homeless Deaths Count" project. [NOT CHECKED; from memory, UNVERIFIED]
- **Gap hypothesis:** A maintained, open compilation of every local homeless-mortality report with harmonised definitions, plus extraction from open ME/C feeds, does not appear to exist; it is nobody's funded job. Confidence is low because I could not complete the incumbent search.
- **Possible product angle:** A "homeless mortality observatory": document extraction from local reports, definition crosswalks, uncertainty-aware national estimate with explicit coverage maps, built with NHCHC's working group.
- **Who would use it:** NHCHC and member clinics, local health departments, housing reporters, legislative staff.
- **News hook:** First transparent national estimate of deaths among unhoused people, with a method anyone can inspect.
- **Biggest kill risk:** The data are too sparse and inconsistent for a defensible estimate; then the product is a document library. Also possible unseen incumbents.
- **Scores (1-5):** impact 4 / gap 3 / recognition 4 / adoption 3 / sophistication 3 / feasibility 3.

### D05-08. It is hard to see how much federal public-health money reaches each local health department, and what was cut
- **Origin:** own discovery
- **Problem in plain terms:** Most federal public-health money goes to states, which decide how much to pass to county and city health departments. When Washington cancelled grants in 2025, local officials, reporters and legislators could not readily see which local departments lost what.
- **Concrete example:** NACCHO describes three channels of loss after the 2025-03-24 terminations: direct funding, federal money passed through the state, and partner grants routed through NACCHO itself; news reports put the total at about $11 billion from CDC (VERIFIED, text extracted from the NACCHO document).
- **Who has acknowledged it:**
  - NACCHO, "Impact of Federal Funding Cuts" (2025): lists the cancelled awards and the three loss channels; says there was no advance communication. https://www.naccho.org/uploads/full-width-images/Impact-of-Federal-Funding-Cuts-FINAL.pdf [OPENED, text extracted]
  - A NACCHO-commissioned University of Minnesota report (March 2025): most federal funds go to state health departments and local departments rely on the state's pass-through decisions. https://www.naccho.org/uploads/downloadable-resources/Programs/Public-Health-Infrastructure/LHD-Funding-Experiences-UMN-V4-Mar-2025.pdf [SEARCH-RESULT ONLY]
  - HHS OIG 2026 challenges: HHS must ensure data systems "reflect operational realities on the ground" for state and local partners (text extracted). https://www.oig.hhs.gov/documents/tmc/11981/2026_OIG_TMPCs.pdf [OPENED]
  - AP and PBS reporting on local effects of the cuts, 2025. [SEARCH-RESULT ONLY]
- **Still unresolved as of late 2026?** Unclear. Courts temporarily blocked some rescissions [SEARCH-RESULT ONLY]; the FY2027 budget request proposes further reductions [SEARCH-RESULT ONLY]. I found no public tool tracing pass-through dollars, but my search was cut short.
- **How professionals handle it today:** NACCHO surveys its members; reporters call departments one by one; state budget documents; USAspending searched by hand.
- **Why it remains unresolved:** Pass-through decisions are made in 50 different state systems; subaward reporting is known to be incomplete and late (INFERENCE from general knowledge of subaward data; not verified here); nobody owns the cross-state view.
- **Can software from an outsider help?** Partly. Subaward records are public and queryable; completeness is the limit.
- **Public data and access:**
  - USAspending subaward search API, https://api.usaspending.gov/api/v2/search/spending_by_award/ (POST, JSON, no key). [CHECKED: returned fiscal-2026 CDC subawards, for example a state health department to a county, with amount and date]
  - Grant Witness, https://grantwitness.org/: tracks terminated and frozen grants at NIH, EPA, CDC, NSF, SAMHSA, AHRQ and NOAA, updated at least weekly; the home page does not say whether pass-through subawards are covered. [OPENED, WebFetch reading]
  - NACCHO Profile survey (periodic). [NOT CHECKED]
- **Existing solutions found (first pass; incomplete):**
  - Grant Witness (prime-award terminations, includes CDC). [OPENED]
  - Trust for America's Health annual funding report. [SEARCH-RESULT ONLY]
  - USAspending itself.
- **Gap hypothesis:** No one joins prime awards, terminations and subawards into a per-local-health-department ledger with entity resolution of recipient names and completeness estimates per state. Confidence low: the acknowledgment that this specific opacity hurts professionals is thinner than for other problems, and incumbents were not fully searched.
- **Possible product angle:** A "follow the public-health dollar" ledger: resolve subrecipients to the roughly 3,000 local health departments, show year-over-year federal pass-through, mark terminated prime awards, and score each state's subaward reporting completeness.
- **Who would use it:** NACCHO and state associations of county health officials, local health officers preparing budgets, statehouse reporters, appropriations staff.
- **News hook:** County-by-county map of what the 2025-26 federal public-health cuts actually removed.
- **Biggest kill risk:** Subaward data too incomplete to be trusted; Grant Witness extends to subawards; limited engineering depth beyond entity resolution.
- **Scores (1-5):** impact 4 / gap 3 / recognition 3 / adoption 4 / sophistication 3 / feasibility 4.

### D05-09. Where drugs and their ingredients are made is still largely hidden (strong incumbent exists)
- **Origin:** seed lead
- **Problem in plain terms:** Pharmacists, purchasers and patients cannot routinely find out which factory made a drug or where its active ingredient came from, which makes it hard to judge quality risk or anticipate shortages.
- **Concrete example:** ProPublica reports that the FDA withheld more than 6,000 facility addresses on confidentiality grounds and that its lawsuit continues [SEARCH-RESULT ONLY].
- **Who has acknowledged it:**
  - ASHP statement to the Senate Special Committee on Aging, 2026-01-29: manufacturing location can be disclosed voluntarily but is not required; ASHP tracks over 200 ongoing shortages and says purchasers need to know where ingredients and finished products are made (VERIFIED, text extracted). https://www.aging.senate.gov/imo/media/doc/95c4cb3c-f6e6-43a2-1e24-e4c93fb295da/Testimony_Ganio%2001.29.26.pdf [OPENED]
  - GAO-25-107110 (April 2025): recommended an HHS coordination mechanism for drug-shortage work. https://files.gao.gov/reports/GAO-25-107110/index.html [SEARCH-RESULT ONLY]
  - HHS OIG 2026 challenges: reliance on overseas manufacturing and complex supply chains (text extracted). [OPENED]
  - ASHP counted 227 active shortages in Q2 2026, a third straight quarterly rise. [SEARCH-RESULT ONLY, AJMC 2026-07-20]
- **Still unresolved as of late 2026?** Yes for mandatory disclosure and for active-ingredient sources.
- **How professionals handle it today:** ASHP/University of Utah shortage list (posted within 24 to 72 hours of confirmation, per the testimony), FDA shortage list, group-purchasing intelligence, USP Medicine Supply Map (subscription), and since 2025 ProPublica's Rx Inspector.
- **Why it remains unresolved:** Trade-secret claims; no statutory labelling requirement; FDA's volume and facility data are confidential.
- **Can software from an outsider help?** Partly, and mostly already done for finished generics.
- **Public data and access:** FDA NDC directory, DailyMed labels, drug establishment registrations, inspections dashboard, warning letters, import alerts (all public; listed in ProPublica's methodology). [NOT CHECKED individually]
- **Existing solutions found (first pass):**
  - ProPublica Rx Inspector, https://projects.propublica.org/rx-inspector/: links more than 39,250 of nearly 47,000 generic products to a facility and its inspection record; excludes brand-name and over-the-counter drugs; does not address active-ingredient makers. [methodology OPENED, WebFetch reading]
  - USP Medicine Supply Map: risk scores; flagged 100 vulnerable drugs in 2026. [SEARCH-RESULT ONLY]
  - Redica Systems (commercial inspection intelligence). [named in ProPublica's methodology]
  - Duke-Margolis ReVAMP framework (policy). [SEARCH-RESULT ONLY]
- **Gap hypothesis:** The remaining wedge is active-ingredient and key-starting-material provenance, brand and over-the-counter products, and linking facility risk to shortage onset. Those depend on data that is confidential or commercial, so the wedge is narrow for an outsider.
- **Possible product angle:** A shortage-risk model joining Rx Inspector's open facility links (licence permitting) with shortage histories; or contribute to ProPublica's dataset. Not recommended as a standalone project.
- **Who would use it:** Hospital pharmacy purchasers, ASHP, reporters.
- **News hook:** Weak; ProPublica has told this story.
- **Biggest kill risk:** Already saturated by a better-resourced incumbent.
- **Scores (1-5):** impact 5 / gap 2 / recognition 3 / adoption 3 / sophistication 4 / feasibility 2.

## Leads checked and dropped
- **Outbreak tracking gaps, measles (seed):** saturated. Johns Hopkins runs a U.S. measles tracker, CBS News and other newsrooms compile state counts, Yale's PopHIVE aggregates multiple streams, and CDC still posts weekly counts. The real problem (CDC counts lag states; Florida reports little) is not fixed by another tracker. [SEARCH-RESULT ONLY]
- **H5N1 (seed):** not researched in depth before the search budget ran out. GAO-26-107610 notes that animal-health and public-health agencies collect similar data differently and that farms hesitate to share identifiable data; that is an access problem, not a software one.
- **Wastewater-surveillance funding (seed):** real but not software-solvable. CDC's programme had no dedicated funding line and faced a gap after 2026-09-30; about 1,300 sites still reported as of June 2026; I did not establish the fiscal 2027 outcome. [SEARCH-RESULT ONLY]
- **Medical-examiner/coroner capacity (seed):** real and worsening in 2026 reporting (pathologist departures, autopsy delays), but it is a workforce and funding problem. A 2023 FAS article cites a census finding that only 43% of offices had a computerised case-management system (OPENED, https://fas.org/publication/lets-talk-about-death-the-state-of-medicolegal-death-investigations/). Offering software to roughly 2,000 small county offices needs procurement and trust that a solo developer lacks. The usable angle is the open data some offices publish (D05-01, D05-07).
- **FAERS usability (seed):** not pursued; FDA is consolidating adverse-event systems with faster publication, and many open tools already analyse drug adverse-event data. [SEARCH-RESULT ONLY; thin check]
- **FDA inspection data (seed):** covered for drugs by ProPublica Rx Inspector and commercial vendors; FDA's foreign-office inspection totals fell in fiscal 2026 while the unannounced share rose [SEARCH-RESULT ONLY]. No distinct wedge found.
- **Drug-shortage prediction (seed):** USP's Medicine Supply Map, the ASHP list and FDA's list cover monitoring; the inputs a better model needs (production volumes, ingredient sources) are confidential. Folded into D05-09.
- **Vaccine-policy divergence tracking (seed):** regional alliances, the AAP schedule and KFF trackers already document state-by-state differences. [Scientific American OPENED; KFF SEARCH-RESULT ONLY] The data wedge is D05-06.
- **Community water fluoridation tracking (own lead):** dropped; I could not verify that CDC's reporting system lapsed. A November 2026 Federal Register notice describes CDC still collecting fluoridation data through its reporting system, and CareQuest tracks state legislation. [SEARCH-RESULT ONLY]
- **Childhood blood-lead surveillance (own lead):** CDC's lead programme staff were cut in April 2025 [SEARCH-RESULT ONLY]; I could not establish the 2026 status or a data wedge. Not pursued.
- **FoodNet narrowed from eight pathogens to two (own lead):** a collection decision effective July 2025; software cannot replace active case finding. [SEARCH-RESULT ONLY]
- **Aggregating state and local health alerts (own lead):** CIDRAP now publishes a "Public Health Alerts" feed. [SEARCH-RESULT ONLY, from a result URL]
- **State reportable-disease rule differences (own lead):** a Pew report (December 2024) documents wide variation; public-health associations already maintain a rules system for electronic case reporting. [SEARCH-RESULT ONLY; incumbent from memory, UNVERIFIED]

## Observations
- **The binding constraint in this territory is collection, not analysis.** Most 2025-26 damage is to people and programmes that collect data (NCHS staff, FoodNet scope, lead programme, recall staff). Software helps only where a public feed still flows.
- **Open ME/C case data is an under-used common asset.** The same handful of feeds (Cook, Santa Clara, San Diego, Milwaukee, Sacramento, Connecticut) can serve overdose nowcasting, emerging-substance detection, homeless mortality, heat deaths and in-custody deaths. Santa Clara already publishes separate subsets for each. A single well-engineered "open death-investigation data" layer could support D05-01, D05-05 and D05-07 together. Coverage bias (few, mostly urban, mostly medical-examiner jurisdictions) is the honest limitation.
- **openFDA is the other under-used asset.** 27 million device reports and 60,000 recalls are free and current; the published critiques are episodic academic papers, and the BMJ authors explicitly invite outside groups to publish late-reporter lists. D05-03 and D05-04 combine naturally.
- **Incumbents arrived fast in 2025-26.** Data rescue and tracking (DataIndex.us, Grant Witness, STAT, Data Foundation), outbreak trackers (Johns Hopkins, PopHIVE) and ProPublica's Rx Inspector all appeared or grew in the last two years. Anything framed as "track what the administration changed" should assume an incumbent and look for a component to contribute.
- **GAO made no recommendations on street-drug analysis** because the problems sit with state and local labs; NIST's proposed consortium is the likely federal vehicle. A developer who builds the ontology and normaliser early could become a contributor rather than a competitor.
- **Accuracy of my own record.** One phrase that the page-reading tool attributed to GAO-26-107763 as a quotation could not be found in the report text; I replaced it with a paraphrase of the passage that is there. Figures marked "WebFetch reading" deserve a second check before they are published anywhere.
- **Search-budget effect.** Because searching stopped early, treat the gap scores for D05-03, D05-04, D05-07 and D05-08 as provisional until a dedicated incumbent search is run (commercial device-safety analytics vendors, hospital recall services, homeless-mortality compilations, public-health funding trackers).

## Sources consulted
URLs actually opened (page fetch, text extraction or API call):
- https://www.rti.org/publication/mapping-the-overdose-crisis-6-locations-using-open-medical-examin
- https://academic.oup.com/jamiaopen/article/doi/10.1093/jamiaopen/ooaf140/8307000
- https://api.github.com/repos/UK-IPOP/open-data-pipeline
- https://cdc.gov/media/releases/2026/cdc-launches-new-overdose-prevention-data-channel.html
- https://datacatalog.cookcountyil.gov/resource/cjeq-bs86.json
- https://data.sccgov.org/resource/s3fb-yrjp.json and https://data.sccgov.org/resource/kemd-3zbq.json
- https://data.sandiegocounty.gov/resource/jkvb-n4p7.json
- https://data.ct.gov/resource/rybz-nyjw.json
- https://api.us.socrata.com/api/catalog/v1 (queries for "medical examiner" and for domain data.cdc.gov)
- https://data.cdc.gov/api/views/xkb8-kh2a.json and https://data.cdc.gov/api/views/gb4e-yj24.json
- https://www.scientificamerican.com/article/states-and-medical-societies-are-stepping-up-to-fill-the-cdcs-data-void/
- https://healthjournalism.org/blog/2026/11/dataindex-us-government-data-tracker/
- https://dataindex.us/
- https://files.gao.gov/reports/GAO-26-107619/index.html
- https://files.gao.gov/reports/GAO-26-107763/index.html
- https://files.gao.gov/reports/GAO-26-107610/index.html
- https://www.nist.gov/publications/towards-increased-data-sharing-and-standardization-illicit-drug-analysis-and-monitoring
- https://www.oig.hhs.gov/documents/tmc/11981/2026_OIG_TMPCs.pdf
- https://pmc.ncbi.nlm.nih.gov/articles/PMC11898541
- https://api.fda.gov/device/event.json and https://api.fda.gov/device/recall.json
- https://www.streetsafe.supply/ and https://results.streetsafe.supply/
- https://ndews.org/
- https://www.chalkbeat.org/2026/09/09/school-vaccination-rates-reveal-measles-outbreak-risks/
- https://www.nbcnews.com/news/amp/rcna229853
- https://jphmpdirect.com/homeless-mortality-data-moving-forward-amid-changing-federal-priorities/amp/
- https://www.naccho.org/uploads/full-width-images/Impact-of-Federal-Funding-Cuts-FINAL.pdf
- https://grantwitness.org/
- https://api.usaspending.gov/api/v2/search/spending_by_award/
- https://propublica.org/article/rx-inspector-fda-generic-drug-tool-methodology
- https://www.aging.senate.gov/imo/media/doc/95c4cb3c-f6e6-43a2-1e24-e4c93fb295da/Testimony_Ganio%2001.29.26.pdf
- https://fas.org/publication/lets-talk-about-death-the-state-of-medicolegal-death-investigations/

Attempted but not retrieved: https://www.healthaffairs.org/doi/10.1377/hlthaff.2023.01039 (HTTP 403).
