# Cluster E Domain Discovery: National Security, Supply Chains, Humanitarian & Emerging Domains

**Researcher:** Cluster E Subagent  
**Domains Covered:** National Security/OSINT, Supply Chain Resilience, International Affairs/Humanitarian Crises, Emerging Consequential Domains (Power Grid/AI Load, Telecom Fraud, Foreign Farmland, Federal-State Benefits)  
**Candidate Problems Identified:** 7 active candidates (+ 4 preemptively rejected leads)

---

## E1. White-Label OEM Evasion of NDAA Section 889 & FCC Covered List in E-Rate & Federally Funded Local Infrastructure
- **Domain:** Supply Chain Resilience & National Security
- **Problem Statement & Concrete Example:** `[Verified Fact]` While ~90% of prime federal contractors attest to NDAA Section 889 compliance, white-labeled video surveillance, radio, and IoT gear physically manufactured by FCC Covered List entities (Hikvision, Dahua, Hytera, Huawei, ZTE, affiliates) continues flowing into school districts, libraries, transit authorities, and local police under Western-sounding reseller brands via FCC "Change in ID" (47 CFR § 2.933) re-authorizations or rebranded modular transmitters. Under 2 CFR § 200.216 and FCC E-Rate rules, deploying banned gear risks funding clawbacks. On July 22, 2026, FCC adopted Order **FCC 26-50** (effective Oct 13, 2026) moving to close component-part, modular-transmitter, Change-in-ID, and white-label loopholes.
- **Primary Evidence:**
  - FCC Third Report & Order **FCC 26-50** (ET Docket 21-232, adopted July 22, 2026; 91 FR 57798, Sept 11, 2026; effective Oct 13, 2026): https://docs.fcc.gov/public/attachments/FCC-26-50A1.pdf | https://www.federalregister.gov/documents/2026/09/11/2026-18535/protecting-against-national-security-threats-to-the-communications-supply-chain-through-the-equipment
  - FCC Covered List Hub: https://www.fcc.gov/supplychain/coveredlist
  - GAO Section 889 oversight (2025–2026) citing lower-tier affiliate opacity.
- **Bottleneck:** `[Verified Fact]` Compliance follows the *physical manufacturer and RF chipset/module*, not the reseller brand. The public paper trail sits inside unindexed FCC OET Change-in-ID filings, PDF test reports, and internal PCB teardown photos—disconnected from item-level USAC E-Rate Form 471 procurement line items.
- **Public Datasets / APIs:**
  - FCC OET Equipment Authorization Search (EAS): https://apps.fcc.gov/oetcf/eas/reports/GenericSearch.cfm *(Limitations: legacy UI, rate limits, PDF exhibits).*
  - FCC Covered List & ECFS: https://www.fcc.gov/supplychain/coveredlist and https://www.fcc.gov/ecfs
  - USAC E-Rate Open Data (Form 471): https://opendata.usac.org/ and https://data.usac.org/
  - USAspending API: https://api.usaspending.gov/
- **Preliminary Competitive Landscape:** Exiger/Govini/Sayari/Altana ($250K+ corporate equity trees, not FCC RF exhibit forensics or K-12 E-Rate); IPVM (paywalled manual editorial lists); FCCID.io (single-ID lookup wrapper, no transitive Change-in-ID/module graph or procurement cross-audit).
- **Software Concept & Media Hook:** Open FCC Equipment Authorization Lineage Graph & Public Procurement Auditor chaining Change-in-ID filings and VLM/OCR-extracted PCB/module IDs from FCC exhibits to unmask white-labeled Covered List hardware and audit USAC E-Rate Form 471 purchases.

---

## E2. Federal SBIR/STTR Foreign-Risk Due Diligence Blind Spots & Inter-Agency Enforcement Disparities
- **Domain:** National Security (Research Security & Tech Transfer)
- **Problem Statement & Concrete Example:** `[Verified Fact]` In November 2026, GAO (`GAO-27-108923`) revealed that across 28,000+ FY2024–FY2025 SBIR/STTR proposals vetted by Air Force, DOE, NASA, NIH, and NSF, reviewers flagged 1,712 proposals for potential foreign risks—yet enforcement diverged sharply: NIH denied 100% of flagged proposals, while Air Force and NASA approved flagged firms under ad-hoc mitigation plans. Small deep-tech startups face administrative disqualification if a founder/PI/consultant omits a historical foreign affiliation or patent assignee.
- **Primary Evidence:**
  - GAO-27-108923 (Nov 19, 2026): https://www.gao.gov/products/gao-27-108923
  - GAO-25-107431 (June 26, 2025): https://www.gao.gov/products/gao-25-107431
- **Bottleneck:** `[Verified Fact]` Vetting covered individuals requires disambiguating author/inventor names across OpenAlex bibliographic graphs, USPTO PatentsView foreign assignees, and BIS/1286/1260H/PLA-university watchlists. Agencies don't share vetting outcomes, and startups/non-R1 universities/journalists lack affordable tooling.
- **Public Datasets / APIs:**
  - SBIR.gov Public API (`https://api.www.sbir.gov/public/api/awards`, `.../firm`)
  - OpenAlex API (`https://api.openalex.org`)
  - USPTO PatentsView API (`https://search.patentsview.org/api/v1/patent`)
  - ITA/BIS Consolidated Screening List API (`https://data.trade.gov/consolidated_screening_list/v1/search`)
  - USAspending, NIH RePORTER, NSF Award Search, DoD 1286/1260H lists, ASPI China Defence Universities Tracker.
- **Preliminary Competitive Landscape:** Strider Technologies / Sayari / Kharon ($100K–$500K+/yr enterprise pricing locks out 5,000+ SBIR startups, smaller universities, and reporters); no open-source unified SBIR + OpenAlex + PatentsView + watchlist graph auditor.
- **Software Concept & Media Hook:** Open-source SBIR & Research-Security Open-Graph Auditor serving both as a free pre-submission disclosure self-checker for startups and a cross-agency public watchdog auditing awarded federal R&D grants.

---

## E3. The 2025–2026 Global Famine & Acute Food Insecurity Early-Warning Blackout (FEWS NET Shutdowns)
- **Domain:** International Affairs & Humanitarian Crises
- **Problem Statement & Concrete Example:** `[Verified Fact]` FEWS NET went completely offline Jan–June 2025 during aid freezes, paused reporting for Afghanistan, Somalia, and Yemen in mid-2026, and in late 2026 funding stalls forced contractor Chemonics to lay off >50% of field staff and skip December 2026 global updates for Sudan, South Sudan, Yemen, and Somalia. Concurrently, WFP shrank phone surveys and GAO (`GAO-26-108607`) and State OIG (`AUD-GEER-25-20`) documented USAID-to-State monitoring gaps.
- **Primary Evidence:**
  - GAO-26-108607 (2026): https://www.gao.gov/products/gao-26-108607
  - State OIG AUD-GEER-25-20 (2025): https://oig.state.gov/report/evaluation-department-states-approach-realigning-us-agency-international-development-functions
  - State OIG Follow-up: https://oig.state.gov/report/evaluation-department-state-administration-foreign-assistance-programs-transferred-us-agency
  - Devex (2025): https://www.devex.com/news/usaid-funded-famine-early-warning-system-goes-offline-due-to-aid-freeze-110006
- **Bottleneck:** `[Verified Fact]` Food crises are multi-causal convergences (drought + staple inflation + conflict blockades + displacement). When FEWS NET/WFP stall, NGOs lack a standardized, reproducible open pipeline fusing Admin-2 weather, prices, conflict, and displacement.
- **Public Datasets / APIs:** UN OCHA HDX HAPI (`https://hapi.humdata.org`), WFP VAM DataBridges (`https://databridges.vam.wfp.org`), IPC Public API (`https://api.ipcinfo.org`), CHIRPS/MODIS NDVI, ACLED (non-commercial research tier).
- **Preliminary Competitive Landscape:** FEWS NET (crippled/paused); WFP HungerMap LIVE (shrinking phone surveys, opaque nowcasting); JRC ASAP/GEOGLAM (crops/weather only, no conflict/prices); IPC (slow consensus body).
- **Software Concept & Media Hook:** Self-hostable, open-source Subnational Food-Shock Convergence Radar issuing reproducible monthly Pre-IPC Stress Alerts where FEWS NET/IPC updates are paused.

---

## E4. "Phantom" AI Data Center Load Forecasts & State PUC Ratepayer Cost-Shift Opacity
- **Domain:** Emerging Consequential / Critical Infrastructure (Power Grid & AI)
- **Problem Statement & Concrete Example:** `[Verified Fact]` Utility 5-year U.S. summer peak load growth forecasts jumped from 24 GW (2022) to 166 GW (late 2025), yet duplicate developer queue shopping created ~25 GW+ of "phantom load" while ~30% of planned capacity defects behind-the-meter (gas turbines). On June 18, 2026, FERC issued Section 206 Show Cause Orders to all 6 RTOs/ISOs (`RM26-4-000`) over large-load interconnection and ratepayer cost-shifting—if utilities build billions in grid assets for phantom projects, captive residential ratepayers pay for stranded infrastructure.
- **Primary Evidence:**
  - FERC Section 206 Action (June 18, 2026, RM26-4-000): https://www.ferc.gov/news-events/news/ferc-launches-aggressive-targeted-action-speed-large-load-integration
  - Grid Strategies Report (Late 2025): https://gridstrategiesllc.com/wp-content/uploads/Grid-Strategies-National-Load-Growth-Report-2025.pdf
  - GAO-25-107172 (April 2025): Generative AI environmental/energy opacity.
- **Bottleneck:** `[Verified Fact]` Large load requests lack a national registry, while ratepayer tariff guardrails (minimum-bill %, exit fees, collateral, IRP demand assumptions) sit trapped inside 50 incompatible state PUC PDF docket portals divorced from FERC Form 714 and physical air/water permits.
- **Public Datasets / APIs:** FERC Form 714, Catalyst Cooperative PUDL (`https://catalyst.coop/pudl/`), FERC eLibrary (`RM26-4-000` / `EL26` filings), EPA Envirofacts & targeted state DEQ Title V/minor-source air permits.
- **Preliminary Competitive Landscape:** Cleanview (`cleanview.co`) ALREADY tracks BTM gas-turbine air permits & stealth data centers for commercial developers; Gridstatus.io/LBNL track *generation* queues. Gap: open PUC large-load ratepayer-tariff guardrail comparison & IRP vs. permitted-buildout discrepancy auditing for consumer advocates.
- **Software Concept & Media Hook:** Open Large-Load Ratepayer Risk & PUC Tariff Auditor benchmarking utility IRP load claims against FERC 714 + physically permitted buildout and comparing binding state ratepayer-protection clauses.

---

## E5. FCC Robocall Mitigation Database (RMD) "Phoenix Carrier" Shell Networks & Deficient Filing Forensics
- **Domain:** Emerging Consequential / Telecom Public Safety & Fraud
- **Problem Statement & Concrete Example:** `[Verified Fact]` In Nov 2024, 47 State AGs petitioned the FCC warning the Robocall Mitigation Database was plagued by "egregiously deficient filings." FCC issued show-cause orders to 2,411 companies (`DA-24-1235`), permanently purged 1,203 providers (`DA-25-737`, Aug 2025), activated $10K/day continuing forfeitures (Feb 2026), and ran ongoing 2026 sweeps (`DA-26-282`, `DA-26-873`). Yet bad VoIP actors spin up "phoenix" shell LLCs and upload copy-pasted boilerplate or AI-generated RMP PDFs to re-enter U.S. voice routing—prompting the FCC to ask outsiders to submit manual deficiency tips.
- **Primary Evidence:**
  - FCC `DA-24-1235` (Dec 10, 2024): https://docs.fcc.gov/public/attachments/DA-24-1235A1.pdf
  - FCC `DA-25-737` (Aug 25, 2025, 1,203 removals): https://docs.fcc.gov/public/attachments/DA-25-737A1.pdf
  - FCC `DA-26-282` (Mar 24, 2026): https://docs.fcc.gov/public/attachments/DA-26-282A1.pdf and `DA-26-873` (Aug 27, 2026): https://docs.fcc.gov/public/attachments/DA-26-873A1.pdf
  - 47 State AGs Letter (WC Docket 24-213, Nov 2024).
- **Bottleneck:** `[Verified Fact]` FCC RMD hosts ~9,000+ unstructured PDF mitigation plans that are not programmatically cross-checked at intake against purged carriers, Form 499 officer/address graphs, statutory 47 CFR § 64.6305 checklists, or corpus-wide copy-paste "filing mill" duplication.
- **Public Datasets / APIs:**
  - FCC RMD Public CSV + Public Endpoint API + downloadable RMP PDFs: https://fccprod.servicenowservices.com/rmd and https://www.fcc.gov/robocall-mitigation-database
  - FCC Form 499 Filer Database: https://apps.fcc.gov/cgb/form499/499search.cfm
  - FCC Enforcement Bureau removal order PDFs (`docs.fcc.gov`).
- **Preliminary Competitive Landscape:** TransNexus/Somos/Numeracle (B2B carrier SaaS); `rmdwatch.com` (carrier CSV status/compliance kit); `rraptor.org` (audio robocall honeypot). Zero public forensic watchdog runs cross-corpus PDF plagiarism/filing-mill clustering + 47 CFR § 64.6305 rubric auditing + Form 499 phoenix-carrier linkage.
- **Software Concept & Media Hook:** Open RMD Forensic & Phoenix-Carrier Graph generating evidence packets for State AGs and FCC's deficient-filing tip portal by exposing copy-pasted filing mills and shell reincarnations of purged robocall carriers.

---

## E6. Foreign Ownership of U.S. Agricultural & Energy-Lease Land (USDA AFIDA) vs. Expanded CFIUS Part 802 Buffers
- **Domain:** National Security & Real Estate/Land Oversight
- **Problem Statement & Concrete Example:** `[Verified Fact]` GAO (`GAO-24-106337`, Jan 2024) exposed severe breakdowns in USDA AFIDA foreign farmland tracking (errors, weak penalties, annual summaries useless to CFIUS). Treasury finalized 31 CFR Part 802 expansion (effective Dec 9, 2024) adding 59 military installations across ~30 states to 1-mile and 99-mile covered buffers. Yet AFIDA still relies on self-reporting by domestic-sounding LLCs, lacks parcel geometry, and does not cross-check foreign-owned wind/solar leases (which drive massive foreign ag-land acreage).
- **Primary Evidence:**
  - GAO-24-106337 (Jan 18, 2024): https://www.gao.gov/products/gao-24-106337
  - Treasury CFIUS 31 CFR Part 802 Final Rule (Nov 7, 2024; effective Dec 9, 2024): https://www.federalregister.gov/documents/2024/11/07/2024-25773/definition-of-military-installation-and-the-list-of-military-installations-in-the-regulations-pertaining
- **Bottleneck:** `[Verified Fact]` USDA AFIDA spreadsheets, Treasury's single-address CFIUS Part 802 tool, and exact foreign-owned wind/solar coordinates (USGS USWTDB / EIA-860 / SEC EDGAR) are never reconciled or parent-resolved.
- **Public Datasets / APIs:** USDA FSA AFIDA bulk spreadsheets (`https://www.fsa.usda.gov/programs-and-services/economic-and-policy-analysis/afida/index`), CFIUS Part 802 Appendix A & Geo Tool, USGS USWTDB (`https://eerscmap.usgs.gov/uswtdb/data/`), PUDL/EIA-860, SEC EDGAR/GLEIF/OpenSanctions.
- **Preliminary Competitive Landscape:** `afidawatch.com` already maps raw county AFIDA snapshots (do NOT clone); USDA/CFIUS tools don't join each other or resolve shell parents.
- **Software Concept & Media Hook:** AFIDA-CFIUS Cross-Registry Discrepancy & Parent-Ownership Auditor resolving domestic AFIDA LLCs to ultimate parents and cross-checking foreign wind/solar coordinates inside newly added Part 802 military buffers against AFIDA filings.

---

## E7. State SNAP Payment Error Rate Crisis (H.R. 1 6% Penalty Cliff) & Medicaid CAP Oversight Failure
- **Domain:** Emerging Consequential / Domestic Governance & Administrative Burden
- **Problem Statement & Concrete Example:** `[Verified Fact]` H.R. 1 (July 2025) imposed a 6% SNAP Payment Error Rate (PER) cliff forcing states above 6%/8%/10% to pay 5%/10%/15% of statewide SNAP benefits out of state budgets starting FY2028. FY2025 national PER hit 10.62% (~$10.1B), exposing ~41 states/jurisdictions to massive penalties. Simultaneously, GAO (`GAO-26-108017`, Aug/Sept 2026) documented billions in Medicaid administrative eligibility errors and weak CMS Corrective Action Plan (CAP) oversight.
- **Primary Evidence:**
  - USDA FNS FY2025 SNAP PERs: https://www.fns.usda.gov/snap/fy-2025-state-payment-error-rates
  - GAO-26-108017 (Aug/Sept 2026): https://www.gao.gov/products/gao-26-108017
- **Bottleneck:** `[Verified Fact]` Headline PER tables lump agency math/IT bugs, shelter/utility deduction rules, and client reporting timing together inside cryptic household-level SNAP Quality Control (QC) microdata codebooks disconnected from state policy options and eligibility-IT vendor contracts.
- **Public Datasets / APIs:** USDA FNS SNAP QC Public-Use Microdata (`https://www.fns.usda.gov/snap/quality-control-data`), USDA SNAP State Options Reports, CMS Medicaid PERM reports.
- **Preliminary Competitive Landscape:** PolicyEngine SNAP Payment Error Simulator (`https://www.policyengine.org/us/snap-payment-error-simulator` — models *fiscal liability*, not root-cause error elements/policy options/IT vendors); Code for America/USDR qualitative playbooks; legacy SI consultants (Deloitte/Accenture/Maximus).
- **Software Concept & Media Hook:** Open State Benefits Error Forensics & Peer-Benchmarking Engine decomposing SNAP QC microdata by error-element code × agency-vs-client cause × state policy options × eligibility-IT vendor.

---

## Preemptively Rejected Cluster E Leads (Early Kill Log)
- **BIS Entity List / Affiliates Rule / Russia CHPL / UFLPA Transshipment** (`GAO-25-107431`, `DOC OIG-24-036-A`): Killed due to saturation by Sayari/Kharon/Altana/Exiger + open trackers (KSE Institute, C4ADS, Silverado, OpenSanctions).
- **Maritime Shadow Fleet / False Flags / Subsea Cable Dragging**: Killed due to data cliffs (`aisstream.io` shuts down Dec 31, 2026; TeleGeography GeoJSON paywalled; IMO GISIS public tier limited) + incumbents (Global Fishing Watch v5, SkyTruth, SeaLight, Windward).
- **Municipal Water Utility Cybersecurity / ICS Exposure** (`GAO-24-106744`, `GAO-26-109159`, `EPA OIG 25-N-0004`): Killed due to ethical/safety hazard (mapping exposed water PLCs publicly creates an attacker target list) + public-data drought.
- **California SGMA Groundwater Subsidence / Evapotranspiration**: Killed because CA DWR already integrated TRE ALTAMIRA InSAR + OpenET directly into its public SGMA Data Viewer.
