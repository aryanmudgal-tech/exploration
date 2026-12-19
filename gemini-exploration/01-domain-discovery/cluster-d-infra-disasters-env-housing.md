# Cluster D Domain Discovery: Infrastructure, Disasters, Environment & Housing

**Researcher:** Cluster D Subagent  
**Domains Covered:** Infrastructure & Transportation, Disaster Preparedness & Emergency Response, Environmental Monitoring, Housing & Affordability  
**Candidate Problems Identified:** 7 active candidates (+ 4 preemptively screened/excluded leads)

---

## D1. Automated Detection of Dam "Hazard Creep" & Uninspected Private/Watershed Dams
- **Domain:** Infrastructure & Transportation / Disaster Preparedness
- **Problem Statement & Concrete Example:** `[Verified Fact]` Across 92,000+ inventoried U.S. dams (average age ~65 years), ~75,000 are classified as Low, Significant, or Undetermined hazard potential, receiving far less inspection scrutiny and rarely requiring Emergency Action Plans (EAPs). As suburban development builds subdivisions, mobile home parks, schools, and roads downstream of legacy agricultural or private earthen dams, the true failure consequence shifts to life-threatening ("hazard creep") without state dam-safety offices knowing. GAO found 32% of significant- and high-hazard USDA/NRCS watershed dams were past required inspection due dates as of August 2024, and ASCE reported 2,522 (~15%) of nearly 17,000 high-hazard dams are in poor or unsatisfactory condition.
- **Primary Evidence:**
  - U.S. GAO, *Watershed Dams: Better Program Management Would Improve Safety* (GAO-25-107404, July 17, 2025): https://www.gao.gov/products/gao-25-107404
  - ASCE, *2025 Report Card for America's Infrastructure* (March 25, 2025): https://infrastructurereportcard.org/ and https://infrastructurereportcard.org/2025-release-event/
  - Association of State Dam Safety Officials (ASDSO) hazard-creep documentation.
- **Bottleneck:** `[Verified Fact]` Local zoning/permitting boards operate independently of state dam-safety regulators with no automated trigger when downstream development enters a breach path. The federal USACE/FEMA Dam Screening Tool (DST) is access-restricted to vetted government users and runs engineer-initiated one-off models rather than continuous national change detection.
- **Public Datasets / APIs:**
  - USACE National Inventory of Dams (NID): https://nid.sec.usace.army.mil/
  - USGS 3DEP DEM & NHDPlus HR Hydrography: https://apps.nationalmap.gov/ and https://www.usgs.gov/national-hydrography/access-national-hydrography-products
  - Microsoft Global ML Building Footprints / Overture Maps Buildings + Multi-year Sentinel-2 / NLCD Imperviousness
- **Preliminary Competitive Landscape:** USACE NID (static inventory, partial FIMs); USACE/FEMA DST (closed gov-only); First Street Foundation (general flood risk, explicitly lacks localized dam-breach/condition modeling); HEC-RAS engineering consultancies (paid one-offs).
- **Software Concept & Media Hook:** Automated national Dam Hazard-Creep Auditor generating fast terrain-based (DEM/HAND + empirical Froehlich peak-flow) breach envelopes for ~75,000 non-high-hazard dams, diffing multi-year building footprints since each dam's last inspection date, and ranking likely misclassified dams.

---

## D2. Bridge Vessel-Strike Exposure & Dynamic Maritime Traffic Drift Beyond NTSB's "68 Bridges"
- **Domain:** Infrastructure & Transportation
- **Problem Statement & Concrete Example:** `[Verified Fact]` Following the March 2024 Francis Scott Key Bridge collapse (~30x above AASHTO acceptable collapse-risk threshold), NTSB's March 2025 urgent report flagged 68 pre-1991 ocean-going-vessel bridges across 19 states (30 owners) lacking modern vessel-collision vulnerability assessments. Two blind spots remain: (1) thousands of inland river/intracoastal barge-corridor bridges are excluded (e.g., May 2024 Pelican Island Bridge strike in Galveston, $8.4M damage + 20,000-gallon oil spill); (2) commercial ship tonnage, beam, speed, and transit density drift upward every year, silently pushing older piers past legacy AASHTO thresholds without continuous public monitoring.
- **Primary Evidence:**
  - NTSB/MIR-25-10 (March 18, 2025): https://www.ntsb.gov/investigations/AccidentReports/Reports/MIR2510.pdf
  - NTSB/MIR-25-40 (November 18, 2025): https://www.ntsb.gov/investigations/AccidentReports/Reports/MIR2540.pdf
  - NTSB/MIR-26-14 (Pelican Island Bridge): https://www.ntsb.gov/investigations/AccidentReports/Reports/MIR2614.pdf
- **Bottleneck:** `[Reasonable Inference]` USCG/NOAA AIS telemetry and FHWA National Bridge Inventory (NBI) live in siloed federal agencies. State DOTs conduct static, consultant-heavy PDF studies rather than continuously computing kinetic-energy traffic drift across navigable spans.
- **Public Datasets / APIs:**
  - NOAA/BOEM MarineCadastre AIS: https://marinecadastre.gov/accessais/ and https://github.com/ocm-marinecadastre/ais-vessel-traffic
  - FHWA National Bridge Inventory (NBI): https://www.fhwa.dot.gov/bridge/nbi/ascii.cfm
  - USACE National Waterway Network & NOAA CO-OPS Tidal Currents
- **Preliminary Competitive Landscape:** NTSB 68-bridge owners initiated Method II studies in 2025–2026 (static list is stale); MarineTraffic/Spire/Windward/StreetLight do not openly join multi-year AIS kinetic energy to FHWA NBI bridge spans.
- **Software Concept & Media Hook:** Open U.S. Bridge Vessel-Strike Exposure & Traffic-Drift Index running virtual AIS tripwires beneath every navigable NBI bridge (coastal + inland barge) to quantify 5–10-year vessel tonnage/kinetic-energy surges against pre-1991 unassessed piers.

---

## D3. Intra-City Wildfire Egress Choke Points & NIST Temporary Fire Refuge Area (TFRA) Deficits
- **Domain:** Disaster Preparedness & Emergency Response
- **Problem Statement & Concrete Example:** `[Verified Fact]` A June 2026 *PNAS* study of 342 georeferenced wildfire deaths (2008–2024) found fatalities drop sharply up to ~6 exits, yet 17.7M Americans live below that threshold. Crucially, the January 2025 Pacific Palisades Fire proved intra-city canyon neighborhoods inside large metros (>50,000 pop.) suffer identical gridlock, prompting NIST ESCAPE guidance urging pre-planned Temporary Fire Refuge Areas (TFRAs).
- **Primary Evidence:**
  - Fong et al., *PNAS* (June 2026): https://www.pnas.org/doi/10.1073/pnas.2535081123
  - NIST ESCAPE & TFRA Guidance: https://escape.nist.gov/ and https://escape.nist.gov/tfra
- **Bottleneck:** `[Verified Fact]` The *PNAS* authors' `wildfireindex.org` stops at coarse town boundaries (<50,000 pop.), missing trapped metro WUI neighborhoods, households-per-lane clearance demand, trapped nursing homes/dialysis/mobile-home parks behind single graph cut-vertices, and TFRA open-space deficits.
- **Public Datasets / APIs:** OpenStreetMap Road Graph, Microsoft/Overture Building Footprints, USFS WHP, Sentinel-2/NLCD canopy cover, CMS Nursing Home/Dialysis datasets, HIFLD schools/mobile home parks.
- **Preliminary Competitive Landscape:** `wildfireindex.org` (town-level <50k only); First Street Foundation (burn probability only); Genasys Protect/Zonehaven (closed county SaaS).
- **Software Concept & Media Hook:** Open Sub-Municipal WUI Trap & TFRA Deficit Auditor using graph cut-vertex/min-cut and lane-capacity modeling across all WUI neighborhoods (including >50k metros), locating trapped care facilities and low-fuel TFRA deficits.

---

## D4. FEMA Floodplain "Fill" Loophole (LOMR-F) & Hazard Mitigation / Buyout Paralysis
- **Domain:** Disaster Preparedness & Emergency Response
- **Problem Statement & Concrete Example:** `[Verified Fact]` Developers use Letters of Map Revision Based on Fill (LOMR-F) to raise individual pads with dirt and remove parcels from Special Flood Hazard Areas (dropping mandatory flood insurance while displacing water onto neighbors). Meanwhile, GAO found repetitive-loss properties are ~2.5% of NFIP policies yet drive ~48% of payouts (GAO-26-109045), while billions in FEMA BRIC mitigation subgrants remain unawarded amid 7–9 month review lags (GAO-26-107774).
- **Primary Evidence:**
  - GAO-26-109045 (March 26, 2026): https://www.gao.gov/products/gao-26-109045
  - GAO-26-107774 (Sept 24, 2026): https://www.gao.gov/products/gao-26-107774
  - FEMA LOMR-F guidance: https://www.fema.gov/flood-maps/change-your-flood-zone/loma-lomr-f
- **Bottleneck:** `[Verified Fact]` FEMA evaluates LOMR-Fs parcel-by-parcel and publishes messy weekly ZIP archives on MSC disconnected from OpenFEMA NFIP claims and HMA/BRIC grant pipelines.
- **Public Datasets / APIs:** FEMA MSC weekly LOMC/LOMR-F batch files (`https://msc.fema.gov`), OpenFEMA API (`NfipClaims` v3, `HmaSubapplications` v2), USGS NHDPlus HUC-12 watersheds.
- **Preliminary Competitive Landscape:** First Street Foundation (physical flood risk, not FEMA administrative LOMR-F/BRIC behavior); static academic papers.
- **Software Concept & Media Hook:** Open FEMA Floodplain Fill & Mitigation Accountability Ledger aggregating cumulative LOMR-F fill density per HUC-12 watershed against neighboring NFIP claim surges and state/county BRIC buyout stalls.

---

## D5. Oil & Gas Marginal/Idle Well "Liability Shedding" Into Undercapitalized Shell LLCs
- **Domain:** Environmental Monitoring
- **Problem Statement & Concrete Example:** `[Verified Fact]` Major/mid-tier oil & gas operators systematically offload late-life ("stripper") and idle wells down a chain of undercapitalized shell LLCs covered by tiny state blanket bonds, knowing secondary buyers will default and dump plugging/remediation costs onto taxpayers. GAO found offshore BOEM holds just $3.5B in supplemental bonds vs $40B–$70B in liabilities; onshore faces 120,000+ documented orphan wells and millions more marginal wells. Carbon Tracker (2025) showed California AB 1167 collapsed speculative low-producing well transfers from >1,300 to near-zero—proving the loophole thrives in TX, NM, OK, PA, OH, WY.
- **Primary Evidence:**
  - GAO-24-106229 (Jan 25, 2024): https://www.gao.gov/products/gao-24-106229
  - DOI OIG (2026 audit on IIJA Orphaned Wells / Oklahoma): https://www.doioig.gov/reports/audit/orphaned-wells-program-office-and-state-oklahoma-should-improve-oversight-and
  - ProPublica / Capital & Main (2024–2025): https://www.propublica.org/article/oil-gas-wells-unplugged-cleanup-liability-taxpayers , https://www.propublica.org/article/new-mexico-lawsuit-oil-companies-abandoned-wells
  - Carbon Tracker Initiative (2025): https://carbontracker.org/reports/solving-the-oilfield-paradox/ and https://carbontracker.org/closing-the-oil-well-transfer-loophole/
- **Bottleneck:** `[Verified Fact]` Well transfers, monthly production declines, state bond caps, LLC filings, and bankruptcy dockets are fractured across 30+ incompatible state oil/gas commissions and SOS portals. Regulators notice shells only after bankruptcy/default.
- **Public Datasets / APIs:** Texas RRC bulk datasets (`https://www.rrc.texas.gov/resource-center/research/data-sets-available-for-download/`), CalGEM (`https://gis-cnra.hub.arcgis.com/pages/calgem-data-downloads`), NM OCD (`https://www.emnrd.nm.gov/ocd/ocd-data/`), USGS DOWDB (`https://www.sciencebase.gov/catalog/item/62cc3da3d34e06fba22a3000`), SOS LLC registries, CourtListener bankruptcy dockets.
- **Preliminary Competitive Landscape:** USGS DOWDB / EDF (already-orphaned wells); FracTracker (static maps); Carbon Mapper / Climate TRACE (orbital methane plumes); Carbon Tracker (periodic static reports). No live multi-state pre-orphan liability-shedding early warning system exists.
- **Software Concept & Media Hook:** Multi-state Pre-Orphan Well Liability-Shedding Tracker continuously tracing well transfers from major operators into undercapitalized shell LLCs, modeling plugging liability vs production cash flow & blanket bond caps *before* bankruptcy.

---

## D6. Upstream Source Screening for UCMR 5 PFAS Drinking Water Detections & Clean Water Act "Zombie Permits"
- **Domain:** Environmental Monitoring
- **Problem Statement & Concrete Example:** `[Verified Fact]` EPA's UCMR 5 (2023–2025; final datasets 2026) exposed 29 PFAS compounds across thousands of U.S. public water systems as enforceable MCLs force billions in treatment spending. Yet utilities and communities cannot easily trace *upstream* sources—and thousands of industrial Clean Water Act NPDES permits operate indefinitely in "administratively continued" ("zombie permit") status past 5-year legal limits (e.g., EIP Nov 2024 found 40% [28/70] of plastics plants on expired zombie permits) with zero PFAS monitoring.
- **Primary Evidence:**
  - EPA UCMR 5 Data: https://www.epa.gov/dwucmr/occurrence-data-unregulated-contaminant-monitoring-rule
  - Environmental Integrity Project (Nov 2024): https://environmentalintegrity.org/reports/plastics-plants-report/
  - EPA ECHO / ICIS-NPDES data documenting `Administratively Continued` permit backlogs.
- **Bottleneck:** `[Verified Fact]` SDWIS/UCMR 5, ICIS-NPDES/ECHO, TRI, and USGS NHDPlus river networks are never hydrologically joined by EPA for public receptor-to-source prioritization.
- **Public Datasets / APIs:** EPA UCMR 5 bulk files, EPA ECHO/ICIS-NPDES flat files & web services (`https://echo.epa.gov/tools/data-downloads`), USGS NHDPlus HR, EPA TRI, FAA airports/DoD sites.
- **Preliminary Competitive Landscape:** EWG PFAS Map & Northeastern PFAS Project Lab (spatial dot maps, no hydrological routing or zombie-permit ranking); EPA ECHO (filterable tables, no watershed tracing); EDGI (systemic oversight).
- **Software Concept & Media Hook:** Open PFAS Watershed & Zombie-Permit Tracer routing every UCMR 5 PFAS exceedance upstream via NHDPlus to rank expired industrial NPDES permits, TRI handlers, and AFFF sites by hydrological connectivity, permit staleness, NAICS PFAS risk, and chemical fingerprint similarity.

---

## D7. Piercing Shell-LLC Landlord Networks & Failing Physical Safety (NSPIRE/REAC) in HUD-Subsidized Rental Housing
- **Domain:** Housing & Affordability
- **Problem Statement & Concrete Example:** `[Verified Fact]` GAO documented federal policymakers cannot measure institutional landlord footprints because corporate landlords hide behind thousands of single-purpose LLCs across county tax rolls and state business registries (GAO-24-106643). Simultaneously, HUD lost 29% of its workforce in 2025 (8,800 to 6,300; GAO-26-108442), disrupting Section 8 and physical inspection oversight amid a troubled NSPIRE rollout audited by HUD OIG (OE-26-0016, Nov 2026). Multi-state corporate empires continue collecting Section 8/LIHTC subsidies across properties with failing life-safety scores.
- **Primary Evidence:**
  - GAO-24-106643 (May 22, 2024): https://www.gao.gov/products/gao-24-106643
  - GAO-26-108442 (Oct 14, 2026): https://www.gao.gov/products/gao-26-108442
  - HUD OIG OE-26-0016 (Nov 2026): https://www.hudoig.gov/reports-publications/work-plan/assessment-nspire-inspectors-data
- **Bottleneck:** `[Verified Fact]` HUD NSPIRE/REAC scores are published as static Excel/PDF tables keyed to property-level single-purpose LLCs, never resolved across state SOS registries or SEC Exhibit 21 subsidiaries.
- **Public Datasets / APIs:** HUD REAC/NSPIRE inspection scores (`https://www.hud.gov/program_offices/public_indian_housing/reac/products/projskor`), HUD LIHTC (`https://www.huduser.gov/lihtc/`), HUD Section 8 Contracts, open State SOS bulk registries (FL, TX, OH, GA, NC, NY, CA), SEC EDGAR Exhibit 21.
- **Preliminary Competitive Landscape:** JustFix *Who Owns What* (NYC-only); PESP Manufactured Housing Tracker (mobile home parks only); NHPD (subsidy expirations, >20% missing LIHTC ownership, no cross-state shell resolution); Eviction Lab (~1/3 county deserts); Reonomy/CoStar/CoreLogic (expensive enterprise paywalls).
- **Software Concept & Media Hook:** "National Who Owns What" for HUD-subsidized multifamily housing linking NSPIRE failures, Section 8 subsidies, and multi-state SOS LLC entity graphs to expose repeat-offender corporate empires.

---

## Preemptively Excluded Cluster D Leads (Early Kill Log)
- **FRA Blocked Railroad Grade Crossings** (GAO-25-107115): Killed due to lack of public freight-rail telemetry (crowdsourced complaint data has explicit FRA selection-bias warnings).
- **EPA Lead Service Line Material Prediction** (EPA OIG 25-E-0002): Killed due to mature commercial/civic incumbent (**BlueConduit**) and fragmented utility parcel disclosures.
- **Homeowners Insurance Non-Renewal Crisis** (Senate Budget Committee *Next to Fall*, Dec 2024): Killed as live software because dataset was a one-time subpoenaed snapshot without an ongoing national public non-renewal API.
- **Generic Zoning / Physical Flood / PFAS Dot Maps**: Killed due to National Zoning Atlas, First Street Foundation, EWG, Carbon Mapper, Climate TRACE, and `wildfireindex.org`.
