# Discovery notes: Environmental monitoring and enforcement

Scout territory: environmental monitoring and enforcement (air, water, waste, chemicals, oil and gas, mining, remote sensing, environmental data availability, climate hazards). Date: 2026-12-18.

**What I found and how I searched.** I started from acknowledgment sources (EPA Inspector General top management challenges for FY2026 and FY2027, recent OIG audits, GAO recommendation-status pages, the Interior orphaned-wells report to Congress, Federal Register dockets) and then loaded the public datasets behind each candidate problem. Eight problems are written up: four from my own source-driven discovery (D08-02, D08-03, D08-07, D08-08) and four from the seed list (D08-01, D08-04, D08-05, D08-06). A ninth, methane super-emitters, was researched in full and then moved to dropped leads as saturated. The strongest finding is that the United States has no national record of sewage overflows: EPA's own dataset holds about 7,000 events from a handful of states, and GAO's status page says full reporting is now expected in December 2028. Two other own-discovery problems have fresh 2026 acknowledgment (hazardous-waste manifest data errors, OIG August 2026; unrecorded Superfund remedy concerns, OIG December 2026). Several seed leads turned out to be real problems with crowded incumbent fields (enforcement decline, methane, removed EPA tools).

**Important limitation.** The shared web-search budget was exhausted for most of this session; only about 12 searches ran. I compensated with direct fetches of primary sources, the Federal Register API, OpenAlex, the GitHub repository search API and direct dataset downloads. Incumbent checks are therefore thinner than intended, and every "no incumbent found" statement below should be read as "none found in a limited first pass". Labels: VERIFIED = I opened a source that states it; INFERENCE = my reasoning from verified facts; SPECULATION = plausible, untested; BACKGROUND = from my prior knowledge, not re-verified this session.

## Problems

### D08-01. No national record of sewage overflows (CSO, SSO and bypass events)
- **Origin:** seed lead (the seed list names "sewage-overflow data" without detail; the problem definition and evidence here come from GAO, ECHO and AP).
- **Problem in plain terms:** Nobody can say how many times U.S. sewer systems spilled raw or partly treated sewage last year, where, how much, or whether the trend is improving. Event reports sit in separate state systems in different formats, and many states publish nothing.
- **Concrete example:** In January 2026 a collapsed pipe sent about 244 million gallons of sewage into the Potomac River; AP's follow-up found about half of states do not publicly report overflows and gave no national count (VERIFIED, AP via WTOP, 2026-03-10).
- **Who has acknowledged it:**
  - GAO, "Clean Water Act: EPA Should Track Control of Combined Sewer Overflows and Water Quality Improvements", GAO-23-105285, https://www.gao.gov/products/gao-23-105285 (2023; status updated Feb 2026) [OPENED]: about 700 municipalities have combined sewers; EPA lacks consistent nationwide data and performance measures; all three recommendations remain open; EPA now expects full implementation by December 2028.
  - EPA ECHO, "NPDES Sewer Overflow and Bypass Event Download Summary", https://echo.epa.gov/tools/data-downloads/sewer-overflow-download-summary [OPENED]: the national dataset is still in development and does not cover all events the eRule requires; more will appear as states start sharing.
  - EPA, NPDES eReporting page, https://www.epa.gov/compliance/npdes-ereporting (last updated 2026-02-12) [OPENED]: sewer overflow/bypass event reports, CAFO annual reports, MS4 program reports and pretreatment reports are all Phase 2 reports; Phase 2 deadline listed as 2025-12-21 with state flexibility to request more time.
  - Associated Press, "Beyond the Potomac River, sewage spills threaten cities with old infrastructure and little funds", https://wtop.com/national/2026/03/beyond-the-potomac-river-sewage-spills-threaten-cities-with-old-infrastructure-and-little-funds/ (2026-03-10) [OPENED]: about half of states do not publicly report overflows; EPA extended the electronic reporting deadline for most states from 2025 to 2028; NRDC and Baltimore Harbor Waterkeeper staff quoted.
- **Still unresolved as of late 2026?** Yes (VERIFIED). I downloaded the ECHO file on 2026-12-18: 7,080 event rows in total. By permit prefix: IL 2,225; GA 1,339; PR 1,092; MS 623; RI 327; AZ 310; SD 284; NH 208; DC 193; NE 187; TX 9; no rows at all for CA, NY, NJ, PA, OH, MI or FL. 3,769 events are dated 2026, 2,220 dated 2025. AP reports "tens of thousands" of overflows per year nationally, so the federal file is a small fraction.
- **How professionals handle it today:** Waterkeepers, NRDC attorneys and reporters pull state by state: state portals where they exist (Washington launched a public spill list under its Sewage Spill Public Notice Law; California's Water Board has an SSO map; Massachusetts has notification reports), public-records requests elsewhere, and utility consent-decree reports. AP assembled its own one-off analysis. (WA page OPENED; CA and MA items SEARCH-RESULT ONLY.)
- **Why it remains unresolved:** Coordination and funding. Electronic reporting depends on each authorized state building or adopting a tool; the Phase 2 deadline slipped from 2020 to 2025 and now effectively to 2028; EPA has lost about 23 percent of staff since early 2025 (VERIFIED, OIG FY2027 TMC). Nobody outside government is responsible for a national roll-up.
- **Can software from an outsider help?** Yes, for the states that publish anything. An outsider can harmonize published state data and document, state by state, what is missing. It cannot create data in states that collect nothing; those need records requests.
- **Public data and access:**
  - ECHO sewer overflow tables, https://echo.epa.gov/files/echodownloads/all_sewer_overflow_and_collection_systems_tables.zip, CSV in 1.6 MB zip, refreshed 2026-12-17, no login [CHECKED: downloaded and profiled; includes lat/long, start/end time, volume, cause, receiving water].
  - ECHO CSO inventory, https://echo.epa.gov/files/echodownloads/ALL_CSO_downloads.zip, 0.3 MB, modified 2026-12-12 [CHECKED: header only]. EPA says about 90 percent of CSO outfalls are included (SEARCH-RESULT ONLY).
  - New York open data "Combined Sewer Overflows (CSOs): Beginning 2013", https://data.ny.gov/d/ephi-ffu6 [CHECKED via catalog API: last data update 2020-11-11, i.e. stale].
  - Washington Ecology sewage spills page, https://ecology.wa.gov/water-shorelines/water-quality/wastewater/sewage-spills [blog post OPENED; download format not confirmed].
  - California Water Boards SSO map and ArcGIS service, https://www.waterboards.ca.gov/water_issues/programs/sso/sso_map/sso_pub.html [NOT CHECKED].
  - ECHO DMR bulk files (context for volumes and violations), e.g. https://echo.epa.gov/files/echodownloads/npdes_dmrs_fy2026.zip, 636 MB, refreshed weekly [CHECKED: header only].
- **Existing solutions found (first pass):**
  - EPA ECHO sewer overflow dataset: national schema, tiny coverage.
  - State portals (WA, CA, MA and others): single-state, mixed formats.
  - WBUR real-time Massachusetts CSO map, https://www.wbur.org/news/combined-sewer-overflow-map [SEARCH-RESULT ONLY]: one state.
  - AP 2026 analysis and Pulitzer Center "Spillover" (Florida) [SEARCH-RESULT ONLY for Spillover]: one-off journalism, no maintained dataset found.
  - England analogues: https://www.sewagemap.co.uk/ and https://top-of-the-poops.org/ [CHECKED: both respond HTTP 200]. BACKGROUND: these rest on mandated event-duration monitors and open water-company data, which the U.S. lacks.
  - GitHub repository search for a U.S. sewage-overflow aggregator returned zero results [CHECKED; weak signal].
- **Gap hypothesis:** INFERENCE. No maintained, cross-state U.S. sewage-overflow dataset exists outside EPA's partial file, because the data are fragmented across about 50 regimes and the federal fix is two years away at best.
- **Possible product angle:** An open, versioned national sewage-overflow dataset and map: per-state ingestors, a common schema aligned with EPA's Phase 2 tables, de-duplication, rainfall linkage (wet versus dry weather), volume normalization, plus a public "reporting gap index" scoring each state's transparency.
- **Who would use it:** Waterkeeper Alliance member groups, NRDC and Surfrider water staff, state revolving-fund planners, local health departments, AP and regional newsroom data desks, GAO and OIG analysts.
- **News hook:** The Potomac spill (January 2026), AP's finding that half of states publish nothing, and the slipped 2028 federal deadline.
- **Biggest kill risk:** Too few states publish machine-readable event data for a credible national picture, so the product becomes a 15-state map plus a pile of records requests; or EPA's own file fills in faster than expected.
- **Scores (1-5):** impact 4 (public health exposure; core Clean Water Act function unmeasured) / gap 4 (no aggregator found; clear structural reason) / recognition 5 (AP already covered the gap) / adoption 4 (advocates and reporters need no permission) / sophistication 3 (hard data engineering, modest modeling) / feasibility 3 (dozens of state formats; credible v1 with 15 to 20 states).

### D08-02. Unpermitted on-site power at data centers: regulators and watchdogs find it by drone, one site at a time
- **Origin:** own discovery (surfaced from the EPA OIG FY2027 top management challenges, then confirmed in 2026 reporting).
- **Problem in plain terms:** Data centers are installing fleets of gas turbines and diesel generators faster than state and local air agencies can permit or even count them. Whether equipment is running without a Clean Air Act permit is being discovered case by case by nonprofits flying thermal drones and filing records requests.
- **Concrete example:** Floodlight's thermal drone imagery showed 15 turbines operating without permits at xAI's Southaven, Mississippi site, where 27 were parked; Mississippi regulators treated them as exempt mobile units while EPA's January 2026 rule says such turbines need permits, according to the article (VERIFIED as reported by Floodlight/Grist, 2026-02-21).
- **Who has acknowledged it:**
  - EPA OIG, "The U.S. Environmental Protection Agency's Fiscal Year 2027 Top Management Challenges", Report 27-N-0009, https://www.epa.gov/system/files/documents/2026-12/_epaoig_20261208-27-n-0009_cert.pdf (2026-12-08) [OPENED]: names Clean Air Act permitting of emission sources powering data centers as a factor that may worsen state program limitations.
  - Floodlight with The Guardian, republished by Grist, https://grist.org/accountability/a-different-set-of-rules-thermal-drone-footage-shows-musks-ai-power-plant-flouting-clean-air-regulations/ (2026-02-21) [OPENED]: regulators are struggling to keep pace with custom-built power; a former EPA enforcement chief is quoted on unused federal options.
  - Inside Climate News, https://insideclimatenews.org/news/22072026/texas-data-center-air-pollution-lawsuit/ (2026-07-22) [OPENED]: EIP, Sierra Club and Public Citizen sent a 60-day notice over two San Antonio data centers registered as minor sources; Floodlight reported Texas granted minor permits to dozens of data centers; an EIP report (early July 2026) says the strategy is used at multiple sites nationwide.
  - Other 2026 cases (Georgia stop-work order on a "pop-up" power plant; New Jersey generators; Colossus 2 in Tennessee) [SEARCH-RESULT ONLY].
  - Federal Register, "New Source Performance Standards Review for Stationary Combustion Turbines and Stationary Gas Turbines", https://www.federalregister.gov/documents/2026/01/15/2026-00677/new-source-performance-standards-review-for-stationary-combustion-turbines-and-stationary-gas (2026-01-15) [title CHECKED via API; text not read].
- **Still unresolved as of late 2026?** Yes. Litigation notices were filed through July 2026 and the OIG flagged the issue in December 2026. An S&P Global piece (2026-08-31) reports a pending EPA rule revision affecting public input on such permits [SEARCH-RESULT ONLY; page returned 403].
- **How professionals handle it today:** Law centers and newsrooms (SELC, Earthjustice, EIP, Floodlight) combine state permit-portal searches, public-records requests, and commissioned drone or aerial thermal imagery for individual sites. State agencies rely on applications and complaints.
- **Why it remains unresolved:** Speed of build-out versus permitting capacity; contested legal categories (portable versus stationary, minor versus major, aggregation of co-located sources); permits scattered across state and county systems; EPA deferring to states.
- **Can software from an outsider help?** Partly. Outsiders can inventory permits and flag mismatches between permitted and observed equipment. Proving operation from free satellite data is uncertain (see kill risk).
- **Public data and access:**
  - State and local air-permit portals (for example TCEQ, MDEQ, Shelby County Health Department) [NOT CHECKED].
  - Sentinel-2 and Landsat 8/9 imagery (free; 10 to 30 m optical/SWIR, 100 m thermal) and NAIP aerial imagery (free, roughly 0.6 m, multi-year revisit) [NOT CHECKED this session; BACKGROUND].
  - EIP "Inventory of Proposed Gas Power Plants in Texas", https://environmentalintegrity.org/get-data/inventory-of-proposed-gas-power-plants-in-texas/ [OPENED: page exists; contents not profiled].
- **Existing solutions found (first pass):**
  - Cleanview, https://cleanview.co/ [OPENED]: commercial tracker of U.S. data centers and behind-the-meter power plants "checked against satellite images". Covers projects and equipment; INFERENCE: not built as a compliance or permit-mismatch tool, and it is a paid product.
  - EIP Oil & Gas Watch, https://oilandgaswatch.org/ [site responds; content is JavaScript, not profiled] and EIP's Texas gas plant inventory: permit tracking by an advocacy group.
  - Floodlight, SELC, Earthjustice: site-specific investigations.
  - Global Energy Monitor gas plant tracker [NOT CHECKED; BACKGROUND].
- **Gap hypothesis:** INFERENCE. Project trackers exist; what is missing is a systematic, public permitted-versus-observed comparison across all U.S. data-center sites, updated as imagery arrives.
- **Possible product angle:** For each known data-center site: extract permitted combustion units from state permit documents, detect and count generator and turbine units in recent imagery, test for thermal or exhaust signatures of operation, and publish a ranked list of discrepancies with evidence packets.
- **Who would use it:** EIP, SELC, Earthjustice and Sierra Club attorneys; Floodlight, Inside Climate News and local reporters; state and county air-permit engineers; EPA regional enforcement staff.
- **News hook:** AI data-center power is a top national story; documented unpermitted turbine fleets in Mississippi, Tennessee, Georgia and Texas during 2026.
- **Biggest kill risk:** SPECULATION: free satellite sensors may be too coarse to show whether turbines are running, leaving only unit counts from infrequent aerial imagery; Cleanview or EIP may already hold most of the inventory. Any published "discrepancy" also risks reading as an accusation, so each flag needs careful evidence standards.
- **Scores (1-5):** impact 4 (air-quality and legal stakes at large new sources) / gap 3 (trackers exist; compliance wedge unfilled) / recognition 5 / adoption 4 (named nonprofits already do this by hand) / sophistication 4 (remote sensing plus permit-document extraction) / feasibility 3 (detection physics unproven; permit portals heterogeneous).

### D08-03. Hazardous-waste manifest data are riddled with transcription errors
- **Origin:** own discovery (EPA OIG evaluation, August 2026).
- **Problem in plain terms:** The national system that tracks where hazardous waste goes is 99 percent hand-transcribed from paper. Unit and decimal mistakes inflate tonnages by orders of magnitude and a large share of facility ID numbers are invalid, so regulators, researchers and reporters cannot trust totals drawn from it.
- **Concrete example:** OIG found the 100 largest volume errors turned about 8,900 tons actually shipped into almost 15 million tons in RCRAInfo (VERIFIED). For scale, the whole country shipped about 7.1 million tons in 2023.
- **Who has acknowledged it:**
  - EPA OIG, "Evaluation of the EPA's e-Manifest System", Report 26-E-0047, https://www.oversight.gov/sites/default/files/documents/reports/2026-08/_epaoig_20260811-26-e-0047_cert_2.pdf (2026-08-11) [OPENED, full text]: fewer than 0.5 percent of manifests were electronic each year 2019 to 2024; about 40 percent of distinct generator ID numbers and about 50 percent of TSDF ID numbers were invalid; shipments recorded above 1,000 tons, four near one million tons; errors hamper answering Congress and the public, enforcement and performance tracking, and undercut confidence in public RCRAInfo data.
  - EPA OIG FY2027 top management challenges (27-N-0009, 2026-12-08) [OPENED]: cites the e-Manifest finding as a recent example of data-integrity problems across EPA systems.
  - FedScoop coverage [SEARCH-RESULT ONLY]: paper transcription leads to widespread errors.
- **Still unresolved as of late 2026?** Partly. OIG recommendation 1 (maximum volumes per container type) is closed; recommendation 2 (flag or prevent volume errors in the system) is resolved with corrective action pending. EPA corrected many of the specific errors OIG found. As of May 2025 no state had been authorized to request corrections under the 2024 Third Rule. Paper manifests are still accepted (VERIFIED, EPA FAQ).
- **How professionals handle it today:** State hazardous-waste programs and EPA regions spot errors manually; biennial-report staff reconcile by hand; researchers filter outliers ad hoc.
- **Why it remains unresolved:** Incentives and legal design: receiving facilities key in paper forms; electronic adoption is voluntary in practice; correction authority sits only with EPA until states are authorized.
- **Can software from an outsider help?** Partly. A cleaned, error-flagged public derivative is feasible only if bulk public manifest data can be obtained; an outsider cannot change the source system.
- **Public data and access:**
  - EPA Hazardous Waste Information Platform (public RCRAInfo), https://rcrapublic.epa.gov/rcra-hwip/ [CHECKED: site responds but is a JavaScript application; I could not confirm a bulk manifest download or public API]. Manifest data become public 90 days after receipt; records involving certain DHS chemicals of interest are redacted (VERIFIED, EPA FAQ https://www.epa.gov/e-manifest/frequent-questions-about-e-manifest).
  - ECHO RCRA bulk download, https://echo.epa.gov/files/echodownloads/rcra_downloads.zip [link present on ECHO downloads page; contents not checked; INFERENCE: handler and compliance data, not manifests].
- **Existing solutions found (first pass):**
  - EPA's own corrections and planned system flags (pending).
  - Commercial manifest-filing software for generators [BACKGROUND; not checked]: serves filers, not data users.
  - GitHub search for e-Manifest data-quality projects returned zero [CHECKED; weak signal]. No independent cleaned dataset found, but search was limited.
- **Gap hypothesis:** INFERENCE. No public, error-corrected version of manifest data exists; EPA's fix targets future entries, leaving 2018 to 2026 history dirty.
- **Possible product angle:** A reproducible cleaning pipeline: infer unit and decimal errors from container type, waste code, generator history and receiving-facility capacity; repair invalid IDs by fuzzy matching against the handler registry; publish corrected flows with confidence scores and a waste-flow explorer (for example PFAS-bearing or incineration-bound waste by county).
- **Who would use it:** State RCRA program data staff, EPA regional RCRA analysts, academic waste-flow researchers, journalists tracing where toxic waste ends up, community groups near treatment and disposal facilities.
- **News hook:** OIG's August 2026 finding; "where does the hazardous waste actually go" stories.
- **Biggest kill risk:** Bulk public access to manifest-level data is unconfirmed; if it requires an industry or regulator login the project stalls. Recognition outside the waste field is modest.
- **Scores (1-5):** impact 3 / gap 4 (none found; limited search) / recognition 3 / adoption 3 / sophistication 3 (probabilistic error inference and entity resolution) / feasibility 3 (depends on data access).

### D08-04. Collapse of federal civil enforcement and uneven state enforcement, with unreliable data to measure either
- **Origin:** seed lead.
- **Problem in plain terms:** Federal judicial enforcement against polluters fell to historic lows in 2025, most enforcement is delegated to states whose effort varies widely, and the national databases used to measure all this are incomplete.
- **Concrete example:** EIP counted 16 civil complaints filed by DOJ in EPA-referred cases in the year after 2025-01-20, 76 percent fewer than the first year of the prior administration (VERIFIED as EIP's count from court records).
- **Who has acknowledged it:**
  - Environmental Integrity Project, "Declining Environmental Enforcement in Trump's Second Term", https://environmentalintegrity.org/wp-content/uploads/2026/02/EPA-Enforcement-Report-EMBARGOED-for-2.5.26.pdf (2026-02-05) [OPENED]: civil suits and settlements down sharply; administrative case counts up, driven by risk-plan paperwork and drinking-water cases; administrative penalties lower in real terms.
  - EDGI, "Making America Polluted Again: The Trump EPA's 2025 Enforcement Record", https://envirodatagov.org/?p=13067 [SEARCH-RESULT ONLY; site returned 403]: inspection declines of roughly 5 to 15 percent by program in 2025, from ECHO data.
  - EPA OIG FY2027 TMC (27-N-0009) [OPENED]: workforce cut from 16,155 to 12,448; states hold more than 96 percent of delegable authorities; of 38 states with a standard inspection plan, eight inspected fewer than 85 percent of large quantity generators over FY2020 to FY2024; staffing limits impede state Safe Drinking Water Act and Clean Water Act implementation.
  - EPA OIG, RCRA state-level enforcement trends evaluation, Report 26-E-0025 (2026-04-28), https://www.oversight.gov/sites/default/files/documents/reports/2026-04/_epaoig_20260428-26-e-0025_cert.pdf [SEARCH-RESULT ONLY for the 8 percent of inspections / 23 percent of formal actions figure].
  - GAO-21-290 (see D08-06) [OPENED]: state-entered compliance data unreliable for trend analysis.
- **Still unresolved as of late 2026?** Yes; OIG's December 2026 report restates the state-oversight challenge.
- **How professionals handle it today:** EIP reads federal court dockets; EDGI and its Environmental Enforcement Watch notebooks analyze ECHO downloads; reporters query ECHO by facility.
- **Why it remains unresolved:** Policy choice and capacity, not tooling. Measurement is weakened by incomplete state data entry.
- **Can software from an outsider help?** Partly, and only on measurement. Software cannot restore enforcement.
- **Public data and access:**
  - ECHO bulk downloads, https://echo.epa.gov/tools/data-downloads [CHECKED: page lists about 45 files; case_downloads.zip 82 MB modified 2026-12-12; ICIS-Air, RCRA, NPDES and SDWA files present].
  - ECHO web services, https://echodata.epa.gov/echo/cwa_rest_services.get_facilities [CHECKED: JSON returned for a Rhode Island query].
  - Federal court dockets (PACER fees; CourtListener/RECAP free where available) [NOT CHECKED].
- **Existing solutions found (first pass):**
  - EDGI Environmental Enforcement Watch, https://github.com/edgi-govdata-archiving/Environmental-Enforcement-Watch [CHECKED via GitHub API: active, last push 2026-07-08]: notebooks and report cards from ECHO.
  - EIP enforcement trend reports, "EPA Watch", "Trump EPA Pollution Pass Map" [menu items seen on EIP site].
  - EPA's own annual enforcement results and ECHO dashboards.
- **Gap hypothesis:** INFERENCE. National trend tracking is saturated. A narrower wedge may exist in state-level enforcement that never reaches ECHO (state consent orders and penalty dockets), which GAO has said is poorly captured.
- **Possible product angle:** A state-enforcement observatory that ingests state agency enforcement dockets directly and compares them with what ECHO shows, exposing both enforcement gaps and data-entry gaps.
- **Who would use it:** EIP and EDGI analysts, state legislators' staff, environmental law clinics, statehouse reporters.
- **News hook:** "Who is policing polluters now that federal enforcement has fallen."
- **Biggest kill risk:** EDGI and EIP already own the narrative and the data pipeline; a third dashboard adds little.
- **Scores (1-5):** impact 5 / gap 2 / recognition 4 / adoption 3 / sophistication 2 / feasibility 4.

### D08-05. Orphaned and undocumented oil and gas wells: no national inventory, contested estimates, detection still at county scale
- **Origin:** seed lead.
- **Problem in plain terms:** About 130,000 orphaned wells are documented, hundreds of thousands more are thought to exist with no records, and the people funding cleanup cannot agree on how many there are or where.
- **Concrete example:** Interior's FY2026 report to Congress says several organizations have estimates but none has built a comprehensive national inventory; meanwhile IOGCC publicly disputed a 2025 DOE-linked article's estimate that Oklahoma has three times more undocumented wells than the state's figure (VERIFIED).
- **Who has acknowledged it:**
  - DOI Orphaned Wells Program Office, FY2026 Annual Report to Congress, https://www.doi.gov/sites/default/files/documents/2026-11/owpo-annual-report-congress-202610092026.pdf (Nov 2026) [OPENED]: inconsistent state definitions prevent an accurate assessment; 12,658 wells plugged with state-program funds across 27 states; USGS method for wells "at risk" of orphaning to be published in 2027.
  - USGS, "United States Documented Orphaned Well Database 2026", https://www.usgs.gov/data/united-states-documented-orphaned-well-database-2026 (2026-09-30) [OPENED]: 130,121 unplugged wells in 28 states; only wells with documented locations are included; CC0.
  - IOGCC, "Lessons from a 2025 Article on Estimating Undocumented Orphan Wells", https://oklahoma.gov/content/dam/ok/en/iogcc/documents/abm/2026/UOW%20Paper.pdf (2026-05-19) [OPENED]: six states declined to give an estimate; corrections to the article pending.
  - National Academies report (record 29343) [SEARCH-RESULT ONLY; page blocked]: state programs have plugged a small fraction.
  - Peer-reviewed 2024 to 2026 detection studies, all at county or site scale [abstracts OPENED via OpenAlex]: Ciulla et al., ES&T 2024, https://doi.org/10.1021/acs.est.4c04413 (U-Net on historical topographic maps, four counties in California and Oklahoma); Iyer et al., ES&T 2026, https://doi.org/10.1021/acs.est.6c03981 (over 500 potential wells in Osage County); Boutot et al., ES&T 2026, https://doi.org/10.1021/acs.est.6c01930 (12 km2 drone magnetometry in Pennsylvania, 31 wells field-verified).
- **Still unresolved as of late 2026?** Yes. The documented inventory was refreshed in September 2026; undocumented-well work remains case studies.
- **How professionals handle it today:** State oil and gas agencies do records research and field inspection; national labs and universities run map-digitization, drone magnetometer and methane surveys under infrastructure-law funding; USGS compiles state records.
- **Why it remains unresolved:** Pre-regulation drilling left no records; verification needs boots on the ground; definitions differ by state; institutional friction between federal researchers and state regulators.
- **Can software from an outsider help?** Partly. Map and imagery screening can be scaled by anyone, but candidate wells are only useful if state agencies field-verify them, and the labs already have those relationships.
- **Public data and access:**
  - USGS DOWDB 2026, https://doi.org/10.5066/P13FHBYG, CC0 [landing page OPENED; file not downloaded].
  - USGS Historical Topographic Map Collection (free GeoTIFF/GeoPDF) [NOT CHECKED; BACKGROUND].
  - OWPO plugged-wells data, https://www.doi.gov/maps-data [NOT CHECKED].
  - State well databases (for example Oklahoma Corporation Commission, Pennsylvania DEP) [NOT CHECKED].
- **Existing solutions found (first pass):**
  - DOE national-lab consortium work (LBNL, LLNL, LANL, NETL) with EDF and state agencies as co-authors: methods exist, coverage is small.
  - USGS DOWDB: documented wells only.
  - A 2026 preprint "GRIDWELL Atlas" screens abandoned wells for geothermal reuse, https://doi.org/10.31223/x5xz4z [title only].
  - Commercial well-data vendors [BACKGROUND; not checked].
- **Gap hypothesis:** INFERENCE. Nobody has run the published map-symbol method nationwide and released an open candidate layer with calibrated confidence; whether the labs intend to is unknown (could not search).
- **Possible product angle:** Open national candidate layer of potential undocumented wells from all historical topographic quadrangles, de-duplicated against state records, with per-candidate confidence and a reviewer tool for state inspectors.
- **Who would use it:** State orphan-well program managers, tribal energy offices, OWPO and USGS analysts, EDF, carbon-storage and geothermal developers screening for legacy wells.
- **News hook:** Hundreds of thousands of unknown wells; a billion-dollar federal program without an inventory; a public dispute over the numbers.
- **Biggest kill risk:** National labs may already be scaling this with federal funding and state buy-in; unverified candidates from an outsider may be ignored or disputed (as IOGCC did with the 2025 article).
- **Scores (1-5):** impact 4 / gap 3 / recognition 4 / adoption 2 / sophistication 5 / feasibility 3.

### D08-06. Clean Water Act discharge data: thousands of permit exceedances, unreliable data, and few people left to act on them
- **Origin:** seed lead.
- **Problem in plain terms:** Facilities self-report pollutant discharges; many exceed limits; the national database is incomplete or wrong for a sizable share of facilities; and with federal lawsuits near zero, the remaining check is citizen suits by small groups who screen violations by hand.
- **Concrete example:** GAO reported EPA's estimate that nearly 11,000 facilities significantly exceeded permit limits in 2018, and that only two of 17 states met EPA's data accuracy and completeness expectations (VERIFIED, GAO-21-290).
- **Who has acknowledged it:**
  - GAO, "Clean Water Act: EPA Needs to Better Assess and Disclose Quality of Compliance and Enforcement Data", GAO-21-290, https://www.gao.gov/products/gao-21-290 (2021-07-12; status updated Feb 2026) [OPENED]: three of four recommendations still open, including a plan to determine accuracy and completeness of permit-limit and DMR data.
  - EIP enforcement report (2026-02-05) [OPENED]: 16 federal civil complaints in a year.
  - AP (2026-03-10) [OPENED]: roughly 1,000 utilities in serious violation of pollution limits serve at least 18.7 million people, per AP's analysis of federal data.
  - EPA OIG FY2027 TMC [OPENED]: state capacity limits in Clean Water Act programs.
- **Still unresolved as of late 2026?** Yes; GAO recommendations open as of February 2026.
- **How professionals handle it today:** Waterkeepers, Environment America affiliates and law clinics search ECHO facility by facility, check effluent charts, then check state files to see whether an agency is already "diligently prosecuting", then send 60-day notices.
- **Why it remains unresolved:** Data quality depends on state entry; enforcement discretion; citizen groups have few analysts.
- **Can software from an outsider help?** Yes for screening and triage; no for the underlying enforcement gap.
- **Public data and access:**
  - ECHO DMR files by fiscal year, https://echo.epa.gov/files/echodownloads/npdes_dmrs_fy2026.zip (636 MB zip, weekly refresh) [CHECKED: header]. Each year exceeds my 50 MB download limit, so contents were not profiled.
  - ECHO NPDES downloads (permits, violations, enforcement), https://echo.epa.gov/files/echodownloads/npdes_downloads.zip (361 MB) [CHECKED: header].
  - ECHO CWA web services [CHECKED: working].
- **Existing solutions found (first pass):** ECHO effluent charts, Water Pollutant Loading Tool, ECHO Notify, DMR non-receipt search, NPDES Data Accuracy Dashboard [menu items seen on ECHO; last item SEARCH-RESULT ONLY]; EDGI EEW notebooks; academic risk-prediction work with EPA [BACKGROUND; not re-verified]; periodic advocacy reports.
- **Gap hypothesis:** INFERENCE. Existing tools show violations per facility; none found that rank facilities by "serious, repeated, real (not a data artifact), and not already subject to formal action", which is the question a citizen-suit screener asks.
- **Possible product angle:** A violation-triage engine: separate true exceedances from reporting artifacts (unit errors, missing DMRs), score severity and recurrence, join enforcement history, and output candidate lists per watershed for legal review.
- **Who would use it:** Waterkeeper Alliance groups, Environment America/National Environmental Law Center, university environmental law clinics, state attorney general environmental units, data reporters.
- **News hook:** "Who enforces the Clean Water Act now": federal suits at record lows.
- **Biggest kill risk:** Looks like another ECHO dashboard unless the artifact-versus-real classification is demonstrably better; legal users may still insist on manual file review.
- **Scores (1-5):** impact 4 / gap 3 / recognition 4 / adoption 4 / sophistication 3 / feasibility 4.

### D08-07. Superfund remedy concerns buried in five-year review PDFs and never tracked
- **Origin:** own discovery (EPA OIG audit, December 2026).
- **Problem in plain terms:** Every five years EPA reviews whether cleanups at contaminated sites still protect people. Auditors found most engineering-control concerns written in those reports were never logged as issues that anyone tracks.
- **Concrete example:** OIG read 1,284 five-year review reports from FY2020 to FY2024: 235 engineering-control issues were formally recorded as affecting protectiveness, while 1,010 further concerns appeared in the text without being recorded as issues (VERIFIED from OIG summary page).
- **Who has acknowledged it:**
  - EPA OIG, "Audit of Engineering Control Issues at Superfund Sites", Report 27-P-0008, https://www.epa.gov/office-inspector-general/report-audit-engineering-control-issues-superfund-sites (2026-12-01) [OPENED: summary page only; full PDF, recommendations and EPA response not read].
  - EPA OIG FY2027 TMC [OPENED]: disaster impacts on contaminated sites listed among top challenges.
- **Still unresolved as of late 2026?** Unclear to yes: the audit is two weeks old; corrective-action status not read.
- **How professionals handle it today:** EPA remedial project managers write reviews; headquarters tracks only formally designated issues; communities and reporters read individual PDFs.
- **Why it remains unresolved:** Information is locked in long narrative PDFs; tracking depends on how a reviewer categorizes a concern; staff reductions.
- **Can software from an outsider help?** Partly. Extraction and tracking of concerns from public PDFs is feasible; fixing remedies is not.
- **Public data and access:**
  - EPA five-year review search, https://www.epa.gov/superfund/search-superfund-five-year-reviews [CHECKED: page responds]; documents hosted on semspub.epa.gov as PDFs [SEARCH-RESULT ONLY]. EPA reported 302 reviews in FY2025 [SEARCH-RESULT ONLY].
  - Superfund site data (SEMS) public exports [NOT CHECKED].
- **Existing solutions found (first pass):** EPA's own searchable table and annual report to Congress; no independent tracker surfaced in one web search or in GitHub search [limited].
- **Gap hypothesis:** INFERENCE. OIG did a one-time manual read; nobody maintains a structured, continuously updated dataset of concerns stated in these reviews.
- **Possible product angle:** Document pipeline over all five-year reviews: extract each stated concern, classify (cap erosion, pump failure, institutional-control breach, flood damage), link to site and hazard exposure, track whether the next review resolves it, and validate against OIG's 235 and 1,010 counts.
- **Who would use it:** Community advisory groups near sites, state Superfund programs, GAO and OIG analysts, environmental reporters, researchers studying flood exposure of contaminated sites.
- **News hook:** Inspector General finds four times more remedy concerns in the paperwork than EPA tracks.
- **Biggest kill risk:** Risks being a thin document-extraction wrapper; EPA may adopt OIG's recommendations and track these itself; audience is niche.
- **Scores (1-5):** impact 3 / gap 4 (limited search) / recognition 3 / adoption 3 / sophistication 3 / feasibility 4.

### D08-08. No validated public record of U.S. chemical incidents; access to facility risk plans narrowed
- **Origin:** own discovery (overlaps the seed lead on removed Risk Management Plan data, but the problem here is incident tracking rather than tool removal).
- **Problem in plain terms:** There is no authoritative, public, validated list of chemical fires, explosions and toxic releases. The federal hotline data are raw initial phone reports, the best public tracker is compiled from news stories, and facility risk plans (with five-year accident histories) are no longer online from EPA.
- **Concrete example:** EPA's page on accessing risk-plan data (updated 2026-04-10) directs the public to federal reading rooms, local emergency committees or FOIA; the Data Liberation Project's mirror runs through 2025-12-31 and is described as FOIA-dependent (both VERIFIED).
- **Who has acknowledged it:**
  - Coalition to Prevent Chemical Disasters, tracker methodology, https://preventchemicaldisasters.org/chemical-incident-tracker/methodology/ [OPENED]: since 2021 it compiles incidents from daily news monitoring because of the need to document their frequency.
  - U.S. Coast Guard National Response Center, https://nrc.uscg.mil/ [OPENED]: posted spreadsheets hold initial reports not validated or investigated by any response agency.
  - EPA, "Accessing RMP Data" page, https://www.epa.gov/rmp/accessing-rmp-data [OPENED].
  - Federal Register, proposed rule "Accidental Release Prevention Requirements: Risk Management Programs Under the Clean Air Act; Common Sense Approach to Chemical Accident Prevention", https://www.federalregister.gov/documents/2026/02/24/2026-03633/accidental-release-prevention-requirements-risk-management-programs-under-the-clean-air-act-common (2026-02-24) [title CHECKED via API]. EDGI's May 2026 comment says removal of the public data tool in April 2025 undermines access [SEARCH-RESULT ONLY].
  - EPA OIG FY2027 TMC [OPENED]: disaster preparedness and response is a top challenge.
- **Still unresolved as of late 2026?** Yes: EPA tool still offline per the access page; rule change pending.
- **How professionals handle it today:** Advocates monitor news; reporters download hotline spreadsheets and de-duplicate by hand; emergency planners request risk plans locally; researchers use the Data Liberation Project mirror.
- **Why it remains unresolved:** Fragmented legal reporting channels (hotline, risk plans, safety board reports, state systems), none designed as a public incident record; policy moving toward less disclosure.
- **Can software from an outsider help?** Partly: fusing and de-duplicating public sources is feasible; validation of what actually happened is not possible from a desk.
- **Public data and access:**
  - NRC yearly spreadsheets, https://nrc.uscg.mil/FOIAFiles/CY25.xlsx [CHECKED: HTTP 200, 18 MB, modified 2026-05-21]; files for 1990 onward listed.
  - Data Liberation Project RMP database, https://www.data-liberation-project.org/datasets/epa-risk-management-program-database/ [OPENED: updated 2026-01-22].
  - EDGI RMP mirror, https://resette.envirodatagov.org/db/risk_management_plans/homepage [SEARCH-RESULT ONLY].
  - Chemical Safety Board incident reports [NOT CHECKED].
- **Existing solutions found (first pass):** Coalition tracker (news-based ArcGIS map); Data Liberation Project and EDGI mirrors of risk plans; NRC raw files. BACKGROUND, not re-verified: SkyTruth previously offered alerts built on NRC reports.
- **Gap hypothesis:** INFERENCE. Pieces exist but nobody links hotline reports, risk-plan accident histories, news reports and enforcement records to the same facility and event.
- **Possible product angle:** Event-level entity resolution across NRC reports, risk-plan accident histories, ECHO facility IDs and news items, producing a de-duplicated incident record with provenance and a per-facility history.
- **Who would use it:** Coalition to Prevent Chemical Disasters and member groups, local emergency planning committees, fire-service planners, labor safety staff, reporters covering industrial accidents.
- **News hook:** Chemical-safety rollback and reduced public access to hazard data, against a steady drumbeat of plant fires and derailments.
- **Biggest kill risk:** Ends up a redundant map beside the Coalition's tracker; hotline data quality may be too poor to add validated value.
- **Scores (1-5):** impact 4 / gap 3 / recognition 4 / adoption 3 / sophistication 3 / feasibility 4.

## Leads checked and dropped
- **Removal of EPA tools (EJScreen, Risk Management Plan public data tool):** Real, but largely answered by existing actors. The RMP tool is still offline (EPA page updated 2026-04-10) while the Data Liberation Project and EDGI host the data; EJScreen was rebuilt by outside data scientists per Inside Climate News [SEARCH-RESULT ONLY]. Saturated; folded into D08-08 only where incident tracking is concerned.
- **Greenhouse Gas Reporting Program rollback:** Real and unresolved. The September 2025 proposal to end most reporting is not final; the reporting-year-2025 deadline was pushed to 2027-03-10 (Federal Register, 2026-10-14, checked via API), so no 2025 facility data exist yet. Dropped because substitution means estimating emissions, where Climate TRACE and state programs are obvious incumbents [BACKGROUND], and a solo developer cannot recreate reported data.
- **Drinking-water violations data (SDWIS), PFAS monitoring (UCMR 5), lead service lines:** Not adequately researched (search budget). What I verified: ECHO's SDWA bulk file exists (558 MB, modified 2026-10-14); OIG's FY2027 report describes SDWIS as a legacy system being rebuilt and cites the Jackson, Mississippi failure of state oversight. BACKGROUND: consumer-facing tools such as EWG's tap water database are established, and under-reporting originates at state primacy agencies, which software cannot fix. Dropped as unverified rather than refuted.
- **Coal ash:** Federal Register shows a wave of state coal-ash permit program approvals and proposals in 2026 (Louisiana, Virginia final; Arizona, Nebraska, Indiana, Wisconsin, Alabama proposed), so oversight is shifting to states. EIP's Ashtracker already covers groundwater data [site menu seen]. Saturated by a capable incumbent.
- **CAFO detection from imagery:** Not verified this session. BACKGROUND: academic groups have published satellite-based detection for years; CAFO annual reports are also Phase 2 eRule items delayed to 2028. Dropped for likely academic saturation; worth a targeted incumbent check if revived.
- **Industrial stormwater:** ECHO's multi-sector general permit dataset stopped at the permit's expiry on 2026-02-28 and EPA says no further datasets until the permit is reissued (VERIFIED on ECHO downloads page). Real data gap but only for EPA-administered states; not pursued.
- **Wildfire smoke, heat, FEMA flood maps:** Not researched this session. BACKGROUND: well-funded incumbents (AirNow fire and smoke map, First Street) make these poor targets. Dropped unverified.
- **Illegal dumping, tailings dams:** Not researched; no acknowledgment source found in the time available.
- **New 2025-26 satellite datasets not yet operationalized (for example hourly air-quality or radar missions):** Could not search. Unexplored rather than refuted; Tanager-1 methane data is clearly operationalized already (see the methane entry below).
- **Methane super-emitters after the federal program's suspension (seed lead; researched in full, then dropped as saturated).** Details retained for the record:
  - **Problem in plain terms:** Satellites and aircraft keep detecting large methane plumes at U.S. oil and gas sites, but the federal program that obliged operators to investigate third-party detections is on hold and proposed for elimination, and one flagship satellite is gone.
  - **Concrete example:** EPA's program page says implementation is extended until 2027-01-22 under the July 2025 interim final rule; the Carbon Mapper catalog meanwhile lists 41,094 methane plumes, including a Tanager-1 detection in west Texas dated 2026-11-18 (both VERIFIED; I did not confirm it is the most recent record).
  - **Who has acknowledged it:**
    - EPA, Methane Super Emitter Program page, https://www.epa.gov/compliance/methane-super-emitter-program (updated 2026-09-16) [OPENED].
    - Federal Register, oil and gas sector "Additional Reconsideration" proposed rule, https://www.federalregister.gov/documents/2026/10/29/2026-22082/additional-reconsideration-standards-of-performance-for-new-reconstructed-and-modified-sources-and (2026-10-29) [title CHECKED via API; matched the term "super emitter"]. CNN and the California governor's office describe the proposal as eliminating the program [SEARCH-RESULT ONLY].
    - MethaneSAT statement, https://www.methanesat.org/project-updates/methanesat-loses-contact-satellite (2025-07-01) [OPENED]: contact lost 2025-06-20; satellite likely not recoverable.
    - RMI [SEARCH-RESULT ONLY]: since 2025 Carbon Mapper delivered or supported more than 460 U.S. notifications, with 68 confirmed mitigations.
  - **Still unresolved as of late 2026?** Yes: program suspended, elimination proposed, not final.
  - **How professionals handle it today:** Carbon Mapper and partners send voluntary notifications to operators and states; California runs its own satellite-based leak program; EDF, RMI and others publish basin analyses.
  - **Why it remains unresolved:** Federal policy reversal; attribution of a plume to a responsible operator is labor-intensive; no obligation to respond.
  - **Can software from an outsider help?** Partly; detection is done by funded teams. Remaining work is attribution, persistence tracking and public follow-up.
  - **Public data and access:**
    - Carbon Mapper API, https://api.carbonmapper.org/api/v1/catalog/plumes/annotated [CHECKED: open JSON, no key needed for the query I ran; emission rate, uncertainty, coordinates, plume image links]. Terms of use not read.
    - EPA Super Emitter Data Explorer, https://echo.epa.gov/trends/methane-super-emitter-program/data-explorer [NOT CHECKED]: notifications received before the interim rule.
    - State well and facility registries for attribution [NOT CHECKED].
  - **Existing solutions found (first pass):** Carbon Mapper (detections, notifications); RMI; EDF; UNEP's MARS; California's program; commercial providers such as GHGSat and Kayrros [last two BACKGROUND]. A 2026 ES&T review of AI for methane mitigation exists, https://doi.org/10.1021/acs.est.6c02182 [title only].
  - **Gap hypothesis:** INFERENCE. Detection is saturated. A possible wedge is an independent public ledger of repeat emitters by operator with documented response or non-response, replacing the transparency the federal program would have provided. RMI and Carbon Mapper may already cover this.
  - **Possible product angle:** Plume-to-operator attribution and persistence scoring across state facility registries, with a public "unanswered detections" ledger.
  - **Who would use it:** State oil and gas and air regulators (New Mexico, Colorado, California), EDF and Clean Air Task Force analysts, energy reporters, investors screening operators.
  - **News hook:** Federal retreat from methane rules while satellites keep seeing leaks.
  - **Biggest kill risk:** Crowded field of well-funded organizations; naming operators requires high attribution accuracy.
  - **Why dropped:** detection, notification and basin analysis are covered by well-funded organizations; my gap estimate was 2 of 5.

## Observations
- **One delayed rule explains several data gaps.** NPDES eRule Phase 2 covers sewer overflow reports, CAFO annual reports, MS4 reports and pretreatment reports. Its effective slip to 2028 is the common root of D08-01 and part of the CAFO lead. Any project here should align its schema with EPA's Phase 2 tables so it complements rather than competes with the eventual federal data.
- **State fragmentation is the real frontier.** Federal datasets (ECHO, Carbon Mapper, USGS) are fresh and open; I confirmed weekly refreshes through mid-December 2026. The unmet needs sit where data live in 50 state systems (sewage events, air permits, enforcement dockets, well records).
- **EIP and EDGI are everywhere.** EIP maintains trackers for enforcement, coal ash, fenceline monitoring, gas plants, plastics plants and emissions inventories; EDGI maintains enforcement notebooks and data mirrors. Any idea in this territory needs an explicit check against both, and they are also the most plausible first users.
- **Capacity loss is documented.** OIG: EPA staff fell from 16,155 to 12,448 (about 23 percent) with reorganization effective 2025-11-16; states hold more than 96 percent of delegable authorities. This strengthens the case for tools aimed at state staff and outside watchdogs rather than at EPA headquarters.
- **Naming facilities carries risk.** D08-02 and D08-06 (and the dropped methane lead) involve flagging specific companies. Evidence standards and "discrepancy, not violation" language would be essential.
- **Access notes for later stages.** gao.gov and nationalacademies.org block curl (Akamai) but GAO pages load through WebFetch; envirodatagov.org and spglobal.com returned 403; federalregister.gov HTML redirects to an unblock page but its JSON API works; EPA's hazardous-waste public site is a JavaScript app whose bulk-download route I could not confirm.
- **Not explored but noticed:** EPA issued draft guidance on PFOA and PFOS in biosolids (Federal Register 2026-07-06), and ECHO publishes an 11 MB biosolids annual-report dataset; where sludge is land-applied at field level may be an untracked problem worth a separate look.

## Sources consulted
URLs actually opened or queried:
- https://www.epa.gov/system/files/documents/2026-05/_epaoig_20260506-26-n-0027_glance-epa-tmc.pdf
- https://www.epa.gov/office-inspector-general/report-us-environmental-protection-agencys-fiscal-year-2027-top-management
- https://www.epa.gov/system/files/documents/2026-12/_epaoig_20261208-27-n-0009_cert.pdf
- https://www.oversight.gov/sites/default/files/documents/reports/2026-08/_epaoig_20260811-26-e-0047_cert_2.pdf
- https://www.epa.gov/office-inspector-general/report-audit-engineering-control-issues-superfund-sites
- https://www.epaoig.gov/
- https://www.gao.gov/products/gao-23-105285
- https://www.gao.gov/products/gao-21-290
- https://environmentalintegrity.org/wp-content/uploads/2026/02/EPA-Enforcement-Report-EMBARGOED-for-2.5.26.pdf
- https://environmentalintegrity.org/reports/
- https://environmentalintegrity.org/get-data/inventory-of-proposed-gas-power-plants-in-texas/
- https://www.epa.gov/compliance/npdes-ereporting
- https://www.epa.gov/compliance/methane-super-emitter-program
- https://www.epa.gov/rmp/accessing-rmp-data
- https://www.epa.gov/e-manifest/frequent-questions-about-e-manifest
- https://www.epa.gov/superfund/search-superfund-five-year-reviews
- https://echo.epa.gov/tools/data-downloads
- https://echo.epa.gov/tools/data-downloads/sewer-overflow-download-summary
- https://echo.epa.gov/files/echodownloads/all_sewer_overflow_and_collection_systems_tables.zip
- https://echodata.epa.gov/echo/cwa_rest_services.get_facilities
- https://rcrapublic.epa.gov/rcra-hwip/
- https://www.doi.gov/sites/default/files/documents/2026-11/owpo-annual-report-congress-202610092026.pdf
- https://www.usgs.gov/data/united-states-documented-orphaned-well-database-2026
- https://oklahoma.gov/content/dam/ok/en/iogcc/documents/abm/2026/UOW%20Paper.pdf
- https://wtop.com/national/2026/03/beyond-the-potomac-river-sewage-spills-threaten-cities-with-old-infrastructure-and-little-funds/
- https://ecology.wa.gov/blog/july-2026/when-sewage-spills-happen-we-have-the-data
- https://grist.org/accountability/a-different-set-of-rules-thermal-drone-footage-shows-musks-ai-power-plant-flouting-clean-air-regulations/
- https://insideclimatenews.org/news/22072026/texas-data-center-air-pollution-lawsuit/
- https://cleanview.co/
- https://oilandgaswatch.org/
- https://preventchemicaldisasters.org/chemical-incident-tracker/methodology/
- https://nrc.uscg.mil/
- https://www.data-liberation-project.org/datasets/epa-risk-management-program-database/
- https://www.methanesat.org/project-updates/methanesat-loses-contact-satellite
- https://api.carbonmapper.org/api/v1/catalog/plumes/annotated
- https://www.sewagemap.co.uk/ and https://top-of-the-poops.org/ (status check only)
- https://data.ny.gov/api/catalog/v1 (catalog query)
- https://www.federalregister.gov/api/v1/documents.json (queries on greenhouse gas reporting, super emitter, risk management program, coal combustion residuals, biosolids, orphaned wells, data centers)
- https://api.openalex.org/ (works search and three DOIs listed in D08-05)
- https://api.github.com/search/repositories (five incumbent queries)
