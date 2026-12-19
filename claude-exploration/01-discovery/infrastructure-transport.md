# Discovery notes: Infrastructure and transportation safety

Scout territory: aviation, bridges, dams and levees, rail, trucking, pipelines, drinking-water and wastewater systems, ports, transit. Date of research: 2026-12-18.

**What I found and how I searched.** I worked acknowledgment-first: the DOT Inspector General's March 2026 testimony on DOT's FY2026 top management challenges and the OIG audit list for 2025-2026, the EPA Inspector General's FY2027 top management challenges and its December 2026 water-cybersecurity evaluation, NTSB material on the DCA midair collision and on bridge vessel-collision risk, one new GAO report, the Association of State Dam Safety Officials (ASDSO), the Pipeline Safety Trust, a pending House bill, and trade press on trucking. I then loaded the public data myself where I could (National Inventory of Dams, FRA blocked-crossing API, adsb.lol archives, NASA OPERA DISP-S1 catalogue, FMCSA census on data.transportation.gov, FAA airport-status feed, NTD safety datasets). Ten problems are written up: five from the seed list and five from my own source mining. The strongest combination of documented need, open data and engineering depth is in aviation close-proximity analysis and in dam screening (deformation and "hazard creep"); both already have at least one incumbent or announced academic effort, which I record.

**Important limitation.** The shared web-search budget for this run was exhausted after my first five searches (one more succeeded later; roughly a dozen were refused). Everything after that was done by opening known primary-source URLs directly. The incumbent checks are therefore thinner than intended, and several 2026 status questions could not be searched. Each place where this matters is marked "NOT SEARCHED" or "from scout background knowledge, not opened". The next stage should redo incumbent searches for every candidate before trusting any gap score.

Claim labels: VERIFIED (I opened a source that states it), INFERENCE (my reasoning from verified facts), SPECULATION (plausible, untested). Source labels: [OPENED], [OPENED-RAW] (I read raw text or data with curl/pdftotext), [OPENED-WF] (read only through the WebFetch summariser; exact wording not re-confirmed), [SEARCH-RESULT ONLY], [NOT OPENED].

## Problems

### D07-01. No public, objective record of aircraft close-proximity events around busy airports
- **Origin:** seed lead
- **Problem in plain terms:** Before the January 29, 2025 midair collision near Reagan National (DCA), several FAA data systems were recording frequent close encounters between helicopters and airliners, but nobody turned that into a risk finding and the operators involved were mostly not told. NTSB's final report asked FAA to define "close proximity encounter" objectively and to publish a public database of such encounters and their locations. As far as I could establish, no official public database exists yet.
- **Concrete example:** VERIFIED: NTSB testimony says that on helicopter Routes 1 and 4 at DCA from January 2018 to February 2025 there were 4,067 airplane-helicopter encounters with separation at or under 1,000 ft and 348 at or under 500 ft; FAA's ARIA tool generated 874 preliminary reports around DCA between June 2022 and May 2025 and the Air Traffic Organization classified none as near-midair collisions; of 523 flights analysed on the northern segment of Route 4, 260 (49%) exceeded the published route altitude at some point. [OPENED-RAW]
- **Who has acknowledged it:**
  - NTSB Chair, testimony "On The NTSB Final Report on the DCA Midair Collision", 12 Feb 2026: probable cause centres on FAA route placement and failure to review routes and available data; recommends an objective definition and a public database of close-proximity encounters; finds FAA has no process to tell parties they were involved in a near-midair collision or TCAS resolution advisory. https://www.ntsb.gov/news/Testimony/Pages/Homendy-20260212.aspx [OPENED-RAW for the figures and the public-database recommendation]
  - NTSB "DCA midair actions" page lists the public-database recommendation as A-26-37 with no status shown. https://ntsb.gov/DCAmidair-actions [OPENED-WF; the recommendation number is from the summariser, not re-confirmed]
  - Press coverage of the final report (Axios, Flying, AVweb and others), Feb 2026. [SEARCH-RESULT ONLY]
  - DOT OIG opened an audit of the FAA Air Traffic Organization's safety management system and culture on 1 Jul 2026 and an audit of FAA oversight of helicopter air tours on 3 Nov 2026. https://www.oig.dot.gov/audits [OPENED-WF]
- **Still unresolved as of late 2026?** Partly. VERIFIED: the recommendation dates from early 2026 and the NTSB actions page shows no completion status. NOT SEARCHED: FAA's formal response, any FAA public tool, and the status of legislation (the coordinator mentioned the ROTOR Act; the NTSB testimony text I read does not mention it). An independent tool now exists (see incumbents).
- **How professionals handle it today:** VERIFIED from NTSB testimony: FAA quality-assurance staff review ARIA preliminary reports mainly for regulatory compliance; PDARS and ARIA proximity data were not monitored by the ASIAS data-sharing programme and were not available to the airline involved; airlines learn of TCAS alerts from their own crews, sometimes months later. Journalists rely on NASA ASRS voluntary reports and FAA near-midair-collision reports (CBS, NPR and AP analyses appeared in my first search results). [SEARCH-RESULT ONLY for the journalism]
- **Why it remains unresolved:** Nobody's job inside FAA to look at aggregate proximity data as a risk signal; the best data (PDARS, ARIA, ASIAS) is not public; voluntary reports are subjective; no agreed definition of a reportable close encounter; towered-airport operations legitimately put aircraft close together (parallel runways, visual separation), so naive thresholds drown in false positives.
- **Can software from an outsider help?** Partly. Open crowdsourced ADS-B/MLAT data can reproduce a meaningful share of what FAA's internal tools saw, and an outsider can propose and test an objective definition. An outsider cannot see aircraft that do not broadcast (some military and government flights), cannot hear ATC intent, and cannot make FAA act.
- **Public data and access:**
  - adsb.lol daily archives: https://github.com/adsblol/globe_history_2026 (also 2023, 2024, 2025). readsb trace JSON in split tar files, Open Database License. [CHECKED: GitHub API shows a release for 2026-12-18 published 2026-12-19, about 3 GB for the main feed plus a separate 1 GB "mlatonly" release; the 2026 repository README states 2,277 GiB total.]
  - NASA ASRS narrative reports, https://asrs.arc.nasa.gov (free export; voluntary, de-identified). [NOT CHECKED this session]
  - FAA NMAC reports via FAA ASIAS public portal. [NOT CHECKED]
  - OpenSky Network and ADS-B Exchange: research or paid access terms. [NOT CHECKED]
- **Existing solutions found (first pass):**
  - Airborne Hotspots, https://airbornehotspots.org/ : built by a retired Google engineer and pilot from adsb.lol data; heat maps and replays of "loss of separation" events. The About page states 5,231 airports, 54,450 events, 3.0 billion points for 15 May to 5 Aug 2026, including the 100 busiest towered and untowered US airports; describes itself as experimental, with known false positives from formation flights, parallel runways and helicopters, and says towered-airport results may reflect normal ATC operations. A General Aviation News article (16 Apr 2026) gives its event rule as within 0.3 nm horizontally and 40 ft vertically. No code link seen. [OPENED-WF for the site; OPENED-RAW for the article via firecrawl]
  - FAA internal tools ARIA and PDARS, and ASIAS: not public. [VERIFIED via NTSB testimony]
  - 2022 General Aviation Joint Steering Committee study of simulated traffic conflicts at 50 busy airports using ASIAS data. [SEARCH-RESULT ONLY]
  - ADS-B Exchange has historically surfaced decoded TCAS resolution advisories; FAA said in 2025 it was using machine learning to look for mixed-traffic hotspots. [from scout background knowledge, not opened]
- **Gap hypothesis:** INFERENCE: the incumbent is general-aviation oriented, covers a rolling three-month window and does not try to separate normal controlled operations from risky ones. Nobody appears to publish (a) a multi-year history, (b) a definition tuned for airline-versus-helicopter and airline-versus-GA encounters at towered airports that filters parallel-approach and formation artefacts, (c) conformance of helicopter traffic to charted route altitudes (the 49% finding), or (d) linkage of events to ASRS narratives. This is exactly the content of NTSB's recommendation.
- **Possible product angle:** An open, reproducible "close-proximity encounter" index for the roughly 30 airports with charted helicopter routes or heavy mixed traffic: multi-year back-fill from adsb.lol, a published definition with a validation set (the NTSB's DCA numbers are a natural calibration target), route-altitude conformance statistics, and event replays.
- **Who would use it:** Aviation reporters; NTSB and congressional staff tracking the recommendation; pilot and controller unions' safety committees; airport authorities and helicopter operators reviewing routes; DOT OIG auditors.
- **News hook:** "FAA was told to publish close-call data after the DCA crash; here is what open data already shows at your airport."
- **Biggest kill risk:** Airborne Hotspots extends to towered-airport filtering and long history, or FAA publishes its own database. Secondary: coverage gaps for non-broadcasting military aircraft make the DCA-type scenario only partly observable, and false positives at a named airport could draw justified criticism.
- **Scores (1-5):** impact 5 (67 deaths; systemic finding) / gap 3 (credible independent incumbent, clear unmet wedge) / recognition 5 / adoption 4 (usable without permission) / sophistication 4 (terabyte-scale trajectory analytics, classification under noise) / feasibility 3 (data volume and validation effort are heavy for one person).

### D07-02. High-hazard dams in poor condition cannot all be inspected often enough; no public deformation screening exists yet
- **Origin:** seed lead
- **Problem in plain terms:** Thousands of dams whose failure would probably kill people are rated poor or unsatisfactory, state programs have about one inspector per 173 dams, and thousands more have no condition rating in the public inventory. Satellite radar (InSAR) can flag structures that are moving, but no public national screening product for US dams has launched.
- **Concrete example:** VERIFIED from the National Inventory of Dams file I downloaded (file header says data last updated 2026-12-17): 92,675 dams; 17,035 classified high hazard; among those, 2,278 "Poor" and 496 "Unsatisfactory" (2,774 together), 2,142 "Not Rated", 1,397 "Not Available". [OPENED-RAW]
- **Who has acknowledged it:**
  - ASDSO "Roadmap" page: as of 2025, 2,522 of about 16,746 high-hazard-potential dams were poor or unsatisfactory; a 2026 ASDSO report puts non-federal rehabilitation cost at $209.6 billion ($48 billion for the most critical); about 1,734 regulated dams and about 10 inspectors per state on average; 270 failures and 581 incidents reported January 2010 to April 2020. https://damsafety.org/Roadmap [OPENED-RAW for the first four figures; OPENED-WF for the failure counts]
  - Virginia Tech researchers (Khorrami, Shirzaei) presented Sentinel-1 InSAR results on US dams at AGU on 18 Dec 2025 and said they plan a public national interactive database; results were described as preliminary. Reported at https://watchers.news/epicenter/americas-hidden-dam-crisis-revealed-from-space/ (20 Dec 2025). [OPENED-WF; secondary outlet, not the abstract itself]
- **Still unresolved as of late 2026?** Yes for the condition backlog (NID figures above are current to this week). For the screening tool: the Virginia Tech database was a stated plan in December 2025; I could not search whether it launched (NOT SEARCHED).
- **How professionals handle it today:** State dam-safety engineers do periodic visual inspections, review owner-submitted instrumentation where it exists, and classify condition; federal owners (USACE, Reclamation, FERC licensees) have their own programs. InSAR is bought case by case from commercial vendors by large owners. [INFERENCE from ASDSO material and background knowledge]
- **Why it remains unresolved:** Funding and staffing; most dams are privately owned; processing InSAR over tens of thousands of small vegetated embankments is technically hard; a flag is not a diagnosis, so regulators worry about false alarms.
- **Can software from an outsider help?** Partly. NASA now publishes ready-made displacement time series, which removes the hardest processing step, and a ranked screening list is something an understaffed program could use to order site visits. It cannot replace inspection, and 30 m radar posting will miss or blur many small dams.
- **Public data and access:**
  - NID bulk CSV: https://nid.sec.usace.army.mil/api/nation/csv (85 columns including hazard class, condition assessment and date, last inspection date, EAP status, coordinates; no login). [CHECKED: 69.8 MB, loaded and tabulated. Note: the server ignored my byte-range request, so this exceeded the 50 MB guideline; the file was deleted after tabulation.]
  - NASA OPERA DISP-S1 (Sentinel-1 surface displacement, version 1, validated): CMR collection C3294057315-ASF, from 2016-07-01, HDF5, about 30 m posting per JPL product page. https://www.jpl.nasa.gov/go/opera/products/disp-product-suite/ [CHECKED: CMR reports 235,705 granules; newest granule covers 2026-12-11 to 2026-12-17 and was produced 2026-12-18; about 389 MB per granule; Earthdata login needed to download.]
  - National Levee Database (USACE). [NOT CHECKED]
- **Existing solutions found (first pass):**
  - Virginia Tech national dam InSAR effort (planned public database; status unknown). [OPENED-WF, secondary]
  - University of Bath / TU Delft NASA-sponsored work on prioritising long-span bridge inspection with InSAR, visualised by NASA on 29 Jun 2026 with a US bridge map, linked to a Nature Communications paper; the page does not describe a public tool. https://science.nasa.gov/svs/long-span-bridge-inspection-prioritization [OPENED-WF]
  - European Ground Motion Service (free continental InSAR viewer) as non-US precedent; commercial InSAR vendors selling dam and tailings monitoring. [from scout background knowledge, not opened]
- **Gap hypothesis:** INFERENCE: the raw ingredient (OPERA) became operational with roughly weekly updates, but nobody has joined it to the NID and published per-dam deformation indicators with honest quality flags. The academic group may get there first.
- **Possible product angle:** Per-dam displacement summaries for high-hazard dams (crest versus abutment versus surroundings, trend breaks, coherence-based confidence), joined to NID condition and inspection dates, with a "moving and not recently inspected" worklist per state.
- **Who would use it:** State dam-safety program engineers; FEMA National Dam Safety Program staff; local emergency managers; reporters covering dam failures after storms.
- **News hook:** Free satellite data shows which rated-poor dams are also moving.
- **Biggest kill risk:** 30 m OPERA resolution and vegetation decorrelation make results on small earthen dams too noisy to defend; Virginia Tech launches the same thing with academic credibility; a false alarm on a named dam.
- **Scores (1-5):** impact 4 / gap 3 (announced academic incumbent, commercial vendors) / recognition 4 / adoption 3 (free to consult, but regulators will want validation) / sophistication 5 / feasibility 3.

### D07-03. Bridges with unknown or above-threshold vessel-collision risk
- **Origin:** seed lead
- **Problem in plain terms:** After the Francis Scott Key Bridge collapse, NTSB found that owners of dozens of major bridges over waterways used by ocean-going ships had never calculated collapse risk from a ship strike using current traffic.
- **Concrete example:** VERIFIED: NTSB report MIR-25-10 identified 72 bridges in 19 states with 30 owners, of which 68 had no assessment based on recent vessel traffic; it found the Key Bridge's risk was almost 30 times the AASHTO threshold for critical bridges, and stated that being above threshold does not make collapse a certainty. [OPENED-RAW] NTSB's response summary page shows 14 bridges reported over the threshold, 22 under, and 32 with calculations still in progress. [OPENED-RAW; I counted the status strings on the page; the summariser read the page as last updated 25 Nov 2025]
- **Who has acknowledged it:**
  - NTSB, "Safeguarding Bridges from Vessel Strikes" (MIR-25-10), March 2025. https://www.ntsb.gov/investigations/AccidentReports/Reports/MIR2510.pdf [OPENED-RAW]
  - NTSB summary of owner responses to H-25-3 and H-25-4. https://www.ntsb.gov/Advocacy/SafetyIssues/Pages/Summary-of-Bridge-Owner-Responses-to-Safety-Recommendations-H-25-3-and-H-25-04.aspx [OPENED-RAW]
  - NTSB investigation page: investigation completed, board meeting 18 Nov 2025. https://www.ntsb.gov/investigations/Pages/DCA24MM031.aspx [OPENED-WF]
  - Johns Hopkins AIS-based study of bridge strike probability (2025). [NOT OPENED: the university page returned 403 and searches were refused; existence is from the coordinator's lead and my background knowledge]
- **Still unresolved as of late 2026?** Partly. As of the NTSB page's last update, 32 of 68 calculations were pending and all 14 over-threshold bridges had risk-reduction plans "in progress". No 2026 update was found (NOT SEARCHED).
- **How professionals handle it today:** Owners hire engineering firms to run the AASHTO Method II annual-frequency calculation using vessel traffic, channel geometry and pier capacity; FHWA, Coast Guard and USACE were asked to form an interdisciplinary support team.
- **Why it remains unresolved:** Pier capacity and protection details sit with owners; assessments cost money and take time; countermeasures (dolphins, fenders, traffic rules) cost far more.
- **Can software from an outsider help?** Partly, and mostly for transparency. Vessel traffic and aberrancy exposure can be estimated from public AIS; the structural half of the calculation cannot be done credibly from outside.
- **Public data and access:**
  - NOAA/BOEM MarineCadastre AIS archives (free, large annual files). [NOT CHECKED]
  - FHWA National Bridge Inventory (free annual files). [NOT CHECKED]
  - NTSB Appendix B bridge list in MIR-25-10. [CHECKED: read]
- **Existing solutions found (first pass):** NTSB's own list and tracking page; owners' consultants; the Johns Hopkins study (not opened). No public interactive tool found, but NOT SEARCHED properly.
- **Gap hypothesis:** INFERENCE: NTSB limited itself to bridges used by ocean-going vessels and not designed to the AASHTO guide; a traffic-exposure ranking for all navigable-waterway bridges (including inland tow traffic) and an independent tracker of the 32 pending assessments would be new. This is a thinner wedge than it first appears because the academic study probably covers the exposure ranking.
- **Possible product angle:** AIS-derived exposure metrics per bridge (large-vessel transits, passing distance to piers, speed, loss-of-control proxies) with a public status tracker of owner responses.
- **Who would use it:** Reporters in port cities; state DOT bridge offices as a cross-check; congressional staff.
- **News hook:** Which bridges near you still have not finished the calculation NTSB asked for.
- **Biggest kill risk:** The Johns Hopkins work already did the AIS analysis; without pier capacity the output is exposure, not risk, and engineers will say so.
- **Scores (1-5):** impact 4 / gap 2 / recognition 4 / adoption 2 / sophistication 4 / feasibility 3.

### D07-04. Chameleon carriers and unreliable federal carrier records after the Motus transition
- **Origin:** seed lead
- **Problem in plain terms:** Trucking companies shut down after violations and reappear under new DOT numbers. FMCSA replaced its registration systems with "Motus" in 2026 to stop this, but the transition itself has made public carrier records inconsistent, and nobody has a current public estimate of how many reincarnated carriers are operating.
- **Concrete example:** FreightWaves (8 Dec 2026) reports, attributing to named vetting firms: Motus, legacy sources and the public website do not always agree; one long-established carrier of about 10,000 trucks was wrongly shown as losing authority; one alleged chameleon carrier reported zero trucks while allegedly running more than 60; the article notes company observations were not independently verified. [OPENED-WF]
- **Who has acknowledged it:**
  - H.R. 7539 (introduced 12 Feb 2026) would require GAO to estimate the number of chameleon carriers and the harm they cause, updating a 2012 GAO report, and require FMCSA to build an automated flagging tool with human final decisions. https://www.govinfo.gov/content/pkg/BILLS-119hr7539ih/html/BILLS-119hr7539ih.htm [OPENED-WF]
  - A DOT memo of 12 Nov 2025, as reported by FreightWaves on 22 Nov 2025, proposes a data-driven risk score using shared addresses, rapid DOT-number turnover, duplicate contacts and equipment appearing under several DOT numbers. https://www.freightwaves.com/?p=568043 [OPENED-WF; I did not see the memo itself]
  - FreightWaves, "FMCSA data woes cloud picture of US trucking capacity", 8 Dec 2026. https://www.freightwaves.com/news/fmcsa-data-woes-cloud-picture-of-us-trucking-capacity [OPENED-WF]
  - DOT OIG audit of FMCSA oversight of state CDL testing, initiated 19 Sep 2025 and described as ongoing in the March 2026 testimony. [OPENED-RAW testimony]
  - Trade coverage of Motus launch (May 2026), FMCSA's claim that it blocked "thousands" of bad actors without a precise count, and proposed identity-verification rules. [SEARCH-RESULT ONLY]
- **Still unresolved as of late 2026?** Partly. Government action is heavy (Motus, proposed rules, DOJ referrals) but the December 2026 reporting shows persistent data problems and no public prevalence estimate; whether H.R. 7539 advanced is NOT SEARCHED.
- **How professionals handle it today:** Brokers and shippers pay vetting services that cross-reference federal data, insurance filings, telematics and roadside camera sightings (firms named in the FreightWaves piece: Carrier Details, GenLogs, Carrier Assure). FMCSA analysts review registration data for shared identifiers.
- **Why it remains unresolved:** Cheap re-registration, self-reported fleet data, sparse inspections (GenLogs is quoted as seeing more than 30,000 carriers with no inspection history), and legitimate shared addresses and leased equipment that make naive matching unfair.
- **Can software from an outsider help?** Partly. Entity resolution over public census, authority, insurance, inspection and crash files is feasible. The commercial market is crowded, and FMCSA is building its own scoring.
- **Public data and access:**
  - FMCSA company census on data.transportation.gov (Socrata API). [CHECKED: https://data.transportation.gov/resource/az4n-8mr2.json returned a carrier record with DOT number, addresses, fleet size, docket and status fields.]
  - FMCSA inspection, crash, authority-history and insurance files (same portal). [NOT CHECKED individually]
- **Existing solutions found (first pass):** Commercial vetting platforms (named above; others exist per background knowledge); FMCSA's own screening inside Motus; GAO's 2012 data-matching study. No open-source or academic public estimate found, but NOT SEARCHED properly.
- **Gap hypothesis:** INFERENCE: the unmet need is a public-interest one, not a commercial one: a transparent, reproducible estimate of chameleon prevalence and associated crashes (what the bill asks GAO to produce), plus a change log of the federal registry so data regressions are documented.
- **Possible product angle:** Open temporal entity-resolution graph of carriers (addresses, officers, phones, equipment, insurers) with successor-link scoring validated against FMCSA out-of-service orders, and published crash rates for linked successors.
- **Who would use it:** Investigative reporters, plaintiff and insurance researchers, congressional staff, GAO analysts, state patrol commercial-vehicle units.
- **News hook:** An independent count of reincarnated trucking companies and the crashes that followed.
- **Biggest kill risk:** Saturated commercial incumbents with better private data; defamation risk when a named carrier is flagged wrongly; Motus changes public data fields mid-project.
- **Scores (1-5):** impact 4 / gap 2 / recognition 4 / adoption 3 / sophistication 4 / feasibility 4.

### D07-05. Blocked rail crossings are measured only by citizen complaints
- **Origin:** seed lead
- **Problem in plain terms:** Stopped trains block road crossings for long periods, delaying ambulances and stranding pedestrians. The only national record is FRA's voluntary public reporting portal.
- **Concrete example:** VERIFIED from the portal's own API: 169,491 reports in total; 26,693 dated in 2024, 26,133 in 2025 and 34,256 so far in 2026; a report filed on 2026-12-19 from Valley, Nebraska names a stationary Union Pacific train and a 16-30 minute duration. [OPENED-RAW]
- **Who has acknowledged it:**
  - FRA operates the Blocked Crossing Incident Reporter. https://www.fra.dot.gov/blockedcrossings/ [OPENED-RAW: application and API]
  - FRA's explanatory page returned "Access Denied" to my requests. https://railroads.dot.gov/highway-rail-crossing-and-trespasser-programs/blocked-crossings [NOT OPENED]
  - From scout background knowledge, not opened this session: the 2021 infrastructure law required the portal and reports to Congress; there is no federal rule limiting how long a train may block a crossing and courts have struck down state limits as preempted; ProPublica published an investigation in 2023. These need verification.
- **Still unresolved as of late 2026?** Yes on the evidence of rising report counts in 2026 (which may partly reflect awareness rather than more blockages). Legal and regulatory status in 2026 NOT SEARCHED.
- **How professionals handle it today:** Local officials and first responders file portal reports or call the railroad; FRA reviews submissions; some cities buy trackside sensors.
- **Why it remains unresolved:** No federal authority to penalise, state law preempted (unverified here), railroads do not publish train-position data, and complaint data is biased toward places with motivated residents.
- **Can software from an outsider help?** Partly. An outsider can clean, de-bias and contextualise the complaint data (crossing inventory, nearby hospitals, fire stations and schools, alternative-route detour time). Objective detection of blockages needs sensors or probe data an individual does not have.
- **Public data and access:**
  - FRA portal API: https://www.fra.dot.gov/blockedcrossings/api/incidents (JSON, paged, filters for state, city, railroad, date range; no key). [CHECKED: fields include crossing ID, railroad, timestamp, duration band, coordinates, free-text impact.]
  - FRA grade-crossing inventory and accident files on data.transportation.gov. [NOT CHECKED]
- **Existing solutions found (first pass):** FRA portal itself; commercial trackside detection vendors and news investigations (background knowledge, not opened). NOT SEARCHED properly.
- **Gap hypothesis:** SPECULATION: nobody publishes a crossing-level severity index that weights reports by emergency-access consequences and corrects for reporting bias.
- **Possible product angle:** Crossing-level "isolation risk" scores: repeated long blockages at crossings whose closure cuts a neighbourhood off from the nearest hospital or fire station, computed with routing on OpenStreetMap.
- **Who would use it:** City councils, county emergency managers, state legislators, local reporters, FRA grant applicants for grade-separation funding.
- **News hook:** The crossings where a stopped train most often cuts a community off from its emergency room.
- **Biggest kill risk:** Complaint data too biased to defend rankings; an existing newsroom or FRA dashboard already does this (not checked).
- **Scores (1-5):** impact 3 / gap 3 (weakly evidenced) / recognition 3 / adoption 4 / sophistication 3 / feasibility 4.

### D07-06. Pipeline integrity data available to the public and to state regulators is shrinking
- **Origin:** own discovery (from Pipeline Safety Trust material)
- **Problem in plain terms:** PHMSA is removing data elements from operators' annual reports that state inspectors and safety advocates use to judge whether pipeline inspections are finding problems, and state-level transparency about inspections and enforcement is very uneven.
- **Concrete example:** Pipeline & Gas Journal (12 Nov 2026) reports a Federal Register notice sending revised annual-report forms to OMB that drop counts of anomalies excavated and repaired by assessment method for gas transmission, gathering, hazardous-liquid and CO2 lines, and drop transported gas volume; pipe-diameter data would come from the National Pipeline Mapping System instead. The state inspectors' association (NAPSR) and the Pipeline Safety Trust objected; INGAA and API supported the change; comments to OMB were due 14 Dec 2026. [OPENED-WF]
- **Who has acknowledged it:**
  - Pipeline & Gas Journal, "PHMSA moves to drop anomaly counts...", Nov 2026. https://pgjonline.com/news/2026/november/phmsa-moves-to-drop-anomaly-counts-from-gas-and-liquids-pipeline-annual-reports [OPENED-WF]
  - Pipeline Safety Trust, 2026 State Pipeline Safety Website Review: 16 metrics covering inspection records, incident, enforcement and excavation-damage data and maps; scores range widely by state. https://pstrust.org/trust-initiatives-programs/pipeline-safety-transparency/ [OPENED-WF]
  - Pipeline Safety Trust homepage posts (Nov-Dec 2026): federal rules set no deadline for repairing hazardous gas leaks; 2023-2024 was the deadliest two-year period in over a decade. https://pstrust.org/ [OPENED-WF; these are the Trust's statements]
  - DOT OIG opened an audit of FRA and PHMSA oversight of rail tank-car facilities on 17 Sep 2025. [OPENED-WF]
- **Still unresolved as of late 2026?** Yes; the form change was pending at OMB this month.
- **How professionals handle it today:** State inspectors use annual-report anomaly metrics to prioritise integrity-management inspections (per NAPSR as reported); the Trust manually reviews 50-plus state websites each year; reporters pull PHMSA incident files after an explosion.
- **Why it remains unresolved:** Paperwork-reduction policy, industry preference, restricted access to the mapping system, and state programs that publish little.
- **Can software from an outsider help?** Partly. Archiving and normalising what is public before it disappears, and automating the Trust's manual state review, are real but modest contributions. Software cannot restore data operators stop reporting.
- **Public data and access:**
  - PHMSA annual-report and incident bulk files. https://www.phmsa.dot.gov/data-and-statistics/pipeline/distribution-transmission-gathering-lng-and-liquid-accident-and-incident-data [CHECKED: returned HTTP 403 to a scripted request; browser access not tested]
  - State utility-commission dockets and leak reports (heterogeneous). [NOT CHECKED]
- **Existing solutions found (first pass):** Pipeline Safety Trust reviews and data summaries; PHMSA's own dashboards; state-specific gas-leak maps by advocacy groups (background knowledge). NOT SEARCHED properly.
- **Gap hypothesis:** INFERENCE: nobody maintains a versioned public archive of PHMSA operator-level annual-report data with the soon-to-be-removed anomaly fields, or operator scorecards that combine anomalies, leaks, incidents and enforcement over time.
- **Possible product angle:** Versioned operator-level integrity scorecards from 2010 onward, with change detection on PHMSA forms and a scraper-backed index of state inspection and enforcement records.
- **Who would use it:** Pipeline Safety Trust analysts, NAPSR state inspectors, local reporters after incidents, municipal officials negotiating with gas utilities.
- **News hook:** The safety data regulators stopped collecting, preserved and analysed.
- **Biggest kill risk:** Low sophistication (mostly data engineering); the Trust already covers the narrative; PHMSA blocks automated downloads.
- **Scores (1-5):** impact 3 / gap 3 / recognition 3 / adoption 4 / sophistication 2 / feasibility 4.

### D07-07. Federal water-infrastructure money is tracked in formats that cannot be analysed
- **Origin:** own discovery (EPA Inspector General FY2027 top management challenges)
- **Problem in plain terms:** EPA distributes billions through state revolving funds for drinking-water and wastewater projects and lead-pipe replacement. The Inspector General says some states submit revolving-fund data in unstructured, non-machine-readable formats, so oversight means manual review of individual records, and that EPA used flawed, unverified data to allot lead-service-line money.
- **Concrete example:** VERIFIED from the report text: the OIG questioned nearly $3 billion of lead-service-line allotments in 2024; EPA later reduced two states' capitalization grants by $314 million; EPA staffing fell nearly 23 percent, from 16,155 to 12,448. [OPENED-RAW]
- **Who has acknowledged it:**
  - EPA OIG, "The U.S. Environmental Protection Agency's Fiscal Year 2027 Top Management Challenges", report 27-N-0009, 8 Dec 2026. https://www.epa.gov/office-inspector-general/report-us-environmental-protection-agencys-fiscal-year-2027-top-management (PDF: https://www.epa.gov/system/files/documents/2026-12/_epaoig_20261208-27-n-0009_cert.pdf) [OPENED-RAW]
  - Cited inside it: OIG report 25-E-0002 (21 Oct 2024) on the flawed lead-service-line questionnaire. [cited in the opened report; not opened separately]
- **Still unresolved as of late 2026?** Partly. The OIG says EPA improved the lead-line allotment data, but the December 2026 report still lists unstructured revolving-fund data and reduced oversight staff as current challenges.
- **How professionals handle it today:** EPA and OIG staff read state Intended Use Plans, project priority lists and annual reports by hand; advocates build spreadsheets state by state.
- **Why it remains unresolved:** Fifty-one state programs with their own formats, no federal schema requirement, fewer federal staff, and legacy systems (the report mentions rebuilding the Safe Drinking Water Information System).
- **Can software from an outsider help?** Yes for the structuring step (document extraction and linking projects to water-system IDs), using only public state documents. Whether EPA or states adopt it is uncertain.
- **Public data and access:**
  - State revolving-fund Intended Use Plans and project priority lists on state agency sites (PDF and spreadsheets). [NOT CHECKED]
  - EPA ECHO drinking-water web services. https://echo.epa.gov/tools/web-services [CHECKED: endpoint responded but my test query was malformed and returned an error; needs a proper query]
  - USAspending for capitalization grants. [NOT CHECKED]
- **Existing solutions found (first pass):** From scout background knowledge, not opened: the Environmental Policy Innovation Center has published revolving-fund funding trackers, and BlueConduit, NRDC and EDF work on lead-line inventories. EPA's own lead-service-line inventory page returned 404 at the URL I tried. NOT SEARCHED properly; this incumbent check is the weakest in these notes.
- **Gap hypothesis:** SPECULATION: a continuously updated, project-level national dataset of revolving-fund awards linked to water-system identifiers, violations and community demographics does not exist in machine-readable form; existing trackers are periodic and analyst-built.
- **Possible product angle:** Extraction pipeline over all states' priority lists and annual reports producing a project-level table (system ID, project type, amount, principal forgiveness, status) with anomaly checks of the kind the OIG says it cannot run.
- **Who would use it:** EPA OIG and state auditors, GAO analysts, water-equity nonprofits, state-house reporters, municipal utilities benchmarking their applications.
- **News hook:** Where the lead-pipe and water money actually went, project by project.
- **Biggest kill risk:** An existing nonprofit tracker already covers it; document heterogeneity makes accuracy claims hard; modest public appeal.
- **Scores (1-5):** impact 4 / gap 3 (unverified) / recognition 3 / adoption 4 / sophistication 3 / feasibility 4.

### D07-08. "Hazard creep": dams whose hazard class, emergency plan or rating has not kept up with downstream development
- **Origin:** own discovery (ASDSO statements plus my tabulation of the dam inventory). Same asset class as the seed dam lead but a different mechanism.
- **Problem in plain terms:** The number of high-hazard dams grows mainly because homes are built downstream of existing dams, not because new dams are built. State regulators have no control over that development and limited staff to re-classify dams, and many high-hazard dams still lack an emergency action plan.
- **Concrete example:** VERIFIED from the NID file (updated 2026-12-17): 2,452 high-hazard dams list "EAP Prepared: No"; 4,063 dams have hazard class "Undetermined"; 60,234 are "Low" and 11,343 "Significant", classifications that depend on what lies downstream. [OPENED-RAW]
- **Who has acknowledged it:**
  - ASDSO Roadmap page: the increase in high-hazard-potential dams stems mainly from downstream development; regulators generally lack control over local zoning; the goal is an EAP for every high-hazard dam. https://damsafety.org/Roadmap [OPENED-WF for these statements; staffing figures on the same page OPENED-RAW]
- **Still unresolved as of late 2026?** Yes, on the inventory figures above.
- **How professionals handle it today:** Engineers re-evaluate hazard class during periodic inspections or when someone notices new construction; dam-break inundation studies are done dam by dam. A federally sponsored simplified dam-break tool is available to officials (background knowledge, not opened).
- **Why it remains unresolved:** Dam safety and land-use authority sit in different agencies; about 173 dams per inspector; inundation studies cost money owners do not want to spend.
- **Can software from an outsider help?** Partly. Screening is feasible with public elevation data and open building footprints: flag low- or significant-hazard dams with many buildings in a simplified downstream flood path, and high-hazard dams without plans ranked by population exposed. Official reclassification still needs engineering review.
- **Public data and access:**
  - NID bulk CSV (as in D07-02). [CHECKED]
  - USGS 3DEP elevation, open building-footprint layers, Census blocks. [NOT CHECKED this session]
- **Existing solutions found (first pass):** State programs' own reviews; the official simplified dam-break tool (not opened); academic studies. NOT SEARCHED.
- **Gap hypothesis:** SPECULATION: no public national screening of likely misclassified dams exists.
- **Possible product angle:** National screening run: simplified breach-flood routing for about 75,000 non-high-hazard dams, counting structures in the path and their growth over time, producing a per-state review list.
- **Who would use it:** State dam-safety officials, county planners and emergency managers, FEMA dam-safety staff, reporters.
- **News hook:** Thousands of dams rated low hazard now have neighbourhoods below them.
- **Biggest kill risk:** Simplified hydraulics produce too many false flags to be credible with engineers; an official tool or study already does this (not searched); security sensitivities about publishing inundation information.
- **Scores (1-5):** impact 4 / gap 3 (unverified) / recognition 4 / adoption 3 / sophistication 5 / feasibility 3.

### D07-09. Drone encounters near airports are counted from unverified reports
- **Origin:** own discovery (DOT Inspector General testimony)
- **Problem in plain terms:** Pilots increasingly report drones near airliners, but FAA's information is mostly unverified sighting notifications, and the Inspector General found FAA is not using comprehensive agency-wide data to inform drone rulemaking and that its data validation can introduce errors.
- **Concrete example:** VERIFIED from the testimony: FAA reported about 93 drone notifications in January 2026 alone, including cases where aircraft took evasive action; an OIG investigation led to charges against a person whose drone struck a firefighting aircraft over the Palisades fire. [OPENED-RAW]
- **Who has acknowledged it:**
  - DOT Inspector General testimony to House Appropriations subcommittee, 5 Mar 2026, citing OIG report AV2025034 (30 Jun 2025). https://docs.house.gov/meetings/AP/AP20/20260305/118998/HHRG-119-AP20-Wstate-BehmM-20260305.pdf [OPENED-RAW]
  - AP analysis of NASA ASRS finding drones in about half of reported near misses at major airports over a decade, and Embry-Riddle research on drone near-midair collisions. [SEARCH-RESULT ONLY]
- **Still unresolved as of late 2026?** Unclear; no source later than March 2026 was opened.
- **How professionals handle it today:** Controllers log pilot sighting reports; FAA publishes periodic sighting spreadsheets; airports buy detection systems; researchers hand-code narratives.
- **Why it remains unresolved:** Sightings are subjective, small drones are invisible to radar, and remote-identification broadcasts are short range.
- **Can software from an outsider help?** Partly. Structuring narratives (altitude, distance, evasive action) and geolocating encounters by matching the reporting flight's ADS-B track is feasible. It does not verify that a drone was there.
- **Public data and access:**
  - FAA UAS sightings reports. https://www.faa.gov/uas/resources/public_records/uas_sightings_report [CHECKED: HTTP 403 to automated fetch; content not seen]
  - NASA ASRS and adsb.lol (as in D07-01).
- **Existing solutions found (first pass):** AP and academic analyses (search results only); commercial drone-detection vendors (background knowledge). NOT SEARCHED properly.
- **Gap hypothesis:** SPECULATION: a maintained, geolocated encounter dataset with approach-corridor hotspots is not public.
- **Possible product angle:** A module of the D07-01 system rather than a separate project.
- **Who would use it:** Aviation reporters, airport operations and safety managers, pilot unions.
- **News hook:** Mapping where airliners keep meeting drones on final approach.
- **Biggest kill risk:** Unverifiable inputs; existing journalism already covers the headline; thin on its own.
- **Scores (1-5):** impact 3 / gap 2 / recognition 3 / adoption 3 / sophistication 3 / feasibility 4.

### D07-10. Aviation weather forecasters embedded with air traffic control have been cut and FAA has not acted
- **Origin:** own discovery (GAO report released the day before this research)
- **Problem in plain terms:** National Weather Service meteorologists who sit with FAA traffic managers have fallen significantly in number. GAO told FAA in August 2025 to identify and address the resulting safety risks; FAA has not, and is instead evaluating a model with some meteorologists working remotely, which NWS officials told GAO could raise safety concerns. GAO also found FAA has no goals or measures for its severe-weather planning process (PERTI).
- **Concrete example:** GAO-27-107761 summary. [OPENED-RAW via firecrawl]
- **Who has acknowledged it:**
  - GAO, "Air Traffic Management: FAA Has Yet to Address Safety and Efficiency Concerns Related to Severe Weather and Changing Conditions", GAO-27-107761, 17 Dec 2026. https://www.gao.gov/products/gao-27-107761 [OPENED-RAW]
- **Still unresolved as of late 2026?** Yes, per GAO this week.
- **How professionals handle it today:** Remaining meteorologists cover more positions; traffic managers rely on standard forecast products and daily planning calls.
- **Why it remains unresolved:** Staffing and an inter-agency disagreement between FAA and NWS.
- **Can software from an outsider help?** No. This is a staffing and governance problem inside two agencies; forecast decision-support for traffic managers is not something an outsider can place in an operations room. An outsider could at most measure weather-delay outcomes from public delay data, which GAO and FAA already do.
- **Public data and access:** FAA airport status feed https://nasstatus.faa.gov/api/airport-status-information [CHECKED: live XML with ground delay programs and reasons]; BTS on-time data. [NOT CHECKED]
- **Existing solutions found (first pass):** Not applicable.
- **Gap hypothesis:** None for software.
- **Possible product angle:** None recommended.
- **Who would use it:** Not applicable.
- **News hook:** Already a GAO story.
- **Biggest kill risk:** Not a software problem.
- **Scores (1-5):** impact 4 / gap 1 / recognition 3 / adoption 1 / sophistication 1 / feasibility 1.

## Leads checked and dropped
- **Air-traffic-control staffing and outages, public data (seed): parked, not dropped.** VERIFIED: OIG testimony describes April-May 2025 Newark communication failures and a $31.5 billion modernization plan with $12.5 billion appropriated; OIG report AV2027006 (17 Nov 2026) found the Newark airspace relocation lacked a staffing plan; OIG AV2026035 (16 Sep 2026) found 10,808 mission-critical FAA employees outside the mandated workforce plans (recommendations listed as closed 4 Dec 2026); OIG AV2026030 (24 Jun 2026) reviewed FAA delay data and made no new recommendations. Data reality: the Command Center advisory database keeps only 15 days (http://www.fly.faa.gov/adv/advADB, OPENED-WF) and the airport-status XML feed is live, so an archiver of staffing-attributed traffic restrictions is technically easy. Why parked: I could not search for existing trackers (newsrooms tallied staffing triggers during the 2025 shutdown, from background knowledge), and an archive plus counts is a thin product.
- **Water-utility cybersecurity (seed): real, poor fit for an outsider.** VERIFIED from EPA OIG report 27-E-0011 (10 Dec 2026): EPA implemented two of six infrastructure-law cyber provisions because the other four were never funded; a 2024 OIG scan of 1,062 large systems found 97 with critical or high vulnerabilities serving 26.6 million people; EPA has no cyber-incident reporting system of its own. An outsider could repeat passive exposure scans, but publishing findings about named utilities is hazardous, utilities cannot easily act on an unknown party's list, and security firms and CISA already offer scanning (background knowledge; NOT SEARCHED).
- **Lead service line inventories (seed): not adequately checked.** The EPA page I tried returned 404; incumbents exist from background knowledge. The money-tracking angle is covered in D07-07.
- **Railroad bridges (seed): not researched.** Condition records are held by railroads and no public dataset is known to me; with searches refused I found nothing to verify. Likely not solvable with public data, except as a subset of InSAR screening (D07-02).
- **CDL mills and cargo theft (seed): dropped.** Search results indicate FMCSA removed more than 10,000 training providers and OIG is auditing state CDL testing; commercial cargo-theft and identity-vetting products are numerous (background knowledge). No distinct outsider angle found beyond D07-04.
- **Transit safety (seed): dropped.** VERIFIED: OIG report ST2025039 (13 Aug 2025) recommended better data management in FTA's oversight of state safety agencies, and OIG found on 17 Dec 2025 that FTA did not verify asset-management targets before awarding grants. NTD safety-event datasets are public and current (updated 2026-12-04). I found no documented need an outside tool would meet.
- **Rail safety oversight: dropped.** VERIFIED: OIG says human-factor train accidents and the accident rate have risen overall since 2016 and that FRA lacked written procedures for hours-of-service oversight. This is an inspection-resourcing problem.
- **FAA maintenance oversight: dropped as not software-solvable from outside.** VERIFIED: OIG reports 33 percent inspector vacancies at FAA's United certificate office and difficulty obtaining airline safety-management records (AV2026014, 18 Feb 2026). The data is internal.
- **Ports: dropped.** Only finding was OIG's 2 Mar 2026 report that MARAD policies are insufficient to oversee port grants; grant-management issue.
- **Pipelines, PHMSA enforcement decline: not verified.** I found the data-removal issue (D07-06) but could not search enforcement statistics.

## Observations
- **Open data in this territory is better than expected.** The dam inventory, the blocked-crossing API, daily ADS-B archives, weekly NASA displacement granules, FMCSA census and NTD safety files all responded without keys. Several agency web pages (FAA, PHMSA, FRA's content site, GAO) reject scripted requests with 403 even though the data is public; plan for browser-based or mirrored access.
- **The best problems here share a shape:** an oversight body has said in writing that data existed and nobody analysed it (NTSB on DCA; EPA OIG on revolving funds; ASDSO on hazard creep), and comparable open data exists outside the agency.
- **Incumbents appear fast in this field.** A retired engineer shipped a national ADS-B close-call map within about a year of the DCA crash, and an academic group announced a national dam InSAR database. Any project here should assume a second mover's position and choose a wedge the incumbent is not built for.
- **Many high-profile problems are staffing or authority problems,** not information problems: controller and meteorologist shortages, inspector vacancies, unfunded water-cyber programs, no federal rule on blocked crossings. Software from outside can document these, not fix them.
- **Federal data is being reduced as well as reorganised** (PHMSA annual-report fields, Motus transition inconsistencies, 15-day advisory retention). Archiving and change-tracking of safety datasets is a recurring, unglamorous need.
- **Named-asset risk.** Flagging a specific dam, bridge, carrier or airport invites legitimate challenge. Every candidate needs a validation story against an authoritative benchmark (NTSB's DCA counts; NTSB's 14 over-threshold bridges; FMCSA out-of-service orders).
- **Process note.** One NID download was 69.8 MB because the server ignored a range request; it was tabulated and deleted. Search refusals mean 2026 status and incumbent findings should be re-run.

## Sources consulted
URLs actually opened (directly, through WebFetch, or through firecrawl):
- https://www.ntsb.gov/news/Testimony/Pages/Homendy-20260212.aspx
- https://ntsb.gov/DCAmidair-actions
- https://www.ntsb.gov/investigations/AccidentReports/Reports/MIR2510.pdf
- https://www.ntsb.gov/investigations/Pages/DCA24MM031.aspx
- https://www.ntsb.gov/Advocacy/SafetyIssues/Pages/Summary-of-Bridge-Owner-Responses-to-Safety-Recommendations-H-25-3-and-H-25-04.aspx
- https://docs.house.gov/meetings/AP/AP20/20260305/118998/HHRG-119-AP20-Wstate-BehmM-20260305.pdf
- https://www.oig.dot.gov/audits
- https://www.oig.dot.gov/library-item/47303
- https://www.oig.dot.gov/library-item/47346
- https://www.oig.dot.gov/library-item/47422
- https://www.oig.dot.gov/library-item/46912
- https://www.gao.gov/high-risk-list
- https://www.gao.gov/products/gao-27-107761
- https://www.gao.gov/reports-testimonies (listing page)
- https://www.epa.gov/office-inspector-general
- https://www.epa.gov/office-inspector-general/report-evaluation-epas-progress-fulfilling-infrastructure-investment-and
- https://www.epa.gov/system/files/documents/2026-12/_epaoig_20261210-27-e-0011_cert.pdf
- https://www.epa.gov/office-inspector-general/report-us-environmental-protection-agencys-fiscal-year-2027-top-management
- https://www.epa.gov/system/files/documents/2026-12/_epaoig_20261208-27-n-0009_cert.pdf
- https://generalaviationnews.com/2026/04/16/new-tool-maps-mid-air-hotspots/
- https://airbornehotspots.org/index.html and https://airbornehotspots.org/about.html
- https://api.github.com/orgs/adsblol/repos and https://api.github.com/repos/adsblol/globe_history_2026 (releases, readme)
- https://nid.sec.usace.army.mil/api/nation/csv
- https://damsafety.org/ and https://damsafety.org/Roadmap
- https://www.jpl.nasa.gov/go/opera/products/disp-product-suite/
- https://cmr.earthdata.nasa.gov/search/ (collections and granules for OPERA_L3_DISP-S1_V1)
- https://watchers.news/epicenter/americas-hidden-dam-crisis-revealed-from-space/
- https://science.nasa.gov/svs/long-span-bridge-inspection-prioritization
- https://www.freightwaves.com/news/fmcsa-data-woes-cloud-picture-of-us-trucking-capacity
- https://www.freightwaves.com/?p=568043
- https://www.govinfo.gov/content/pkg/BILLS-119hr7539ih/html/BILLS-119hr7539ih.htm
- https://data.transportation.gov/resource/az4n-8mr2.json and https://data.transportation.gov/api/catalog/v1
- https://www.fra.dot.gov/blockedcrossings/ and https://www.fra.dot.gov/blockedcrossings/api/incidents
- https://pstrust.org/ and https://pstrust.org/trust-initiatives-programs/pipeline-safety-transparency/
- https://pgjonline.com/news/2026/november/phmsa-moves-to-drop-anomaly-counts-from-gas-and-liquids-pipeline-annual-reports
- http://www.fly.faa.gov/adv/advADB
- https://nasstatus.faa.gov/api/airport-status-information

Tried and blocked or missing (not used as evidence): railroads.dot.gov blocked-crossings page (403), faa.gov UAS sightings page (403), phmsa.dot.gov data page (403), ccjdigital.com Motus article (403), hub.jhu.edu (403), damsafety.org/state-performance (404), an EPA lead-service-line inventory URL (404), echodata.epa.gov test query (error).
