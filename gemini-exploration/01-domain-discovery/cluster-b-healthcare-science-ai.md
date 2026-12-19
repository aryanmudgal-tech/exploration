# Cluster B Domain Discovery: Public Health, Healthcare, Science & AI GovTech

**Researcher:** Cluster B Subagent  
**Domains Covered:** Public Health & Healthcare Administration, Scientific Research & Reproducibility, AI Safety & Government Technology  
**Candidate Problems Identified:** 7 active candidates (note: B7 converges independently with A7; + 3 preemptively excluded leads)

---

## B1. Medicare Advantage & Medicaid "Ghost Networks" — Billing-Grounded Auditing of Payer FHIR Provider Directories
- **Domain:** Public Health & Healthcare Administration
- **Problem Statement & Concrete Example:** `[Verified Fact]` Medicare Advantage (MA) and Medicaid managed care plans publish provider directories stuffed with retired, relocated, non-accepting, or inactive clinicians. In October 2025, HHS OIG (`OEI-02-23-00540`) audited behavioral health directories and found **55% of listed providers in MA plans were completely inactive** (>60% in some plans), and **72% of those inactive providers should never have been listed at all**; average MA plans actually covered just 16% of a county's behavioral health workforce.
- **Primary Evidence:**
  - HHS OIG Report `OEI-02-23-00540` (Oct 2, 2025): *Many Medicare Advantage and Medicaid Managed Care Plans Have Limited Behavioral Health Provider Networks and Inactive Providers*
  - U.S. Senate Finance Committee secret-shopper ghost-network investigations
  - CMS-9115-F HL7 FHIR Da Vinci PDex Plan-Net unauthenticated API mandate & REAL Health Providers Act
- **Bottleneck:** `[Verified Fact]` Insurers face perverse incentives to keep bloated rosters to pass network-adequacy tests, while auditing relies on manual "secret shopper" phone calls every few years rather than programmatically reconciling payer FHIR Plan-Net APIs against actual Medicare Part B/D utilization, NPPES, PECOS, and OIG LEIE exclusions.
- **Public Datasets / APIs:** Unauthenticated Payer HL7 FHIR Provider Directory APIs (CMS-9115-F / Da Vinci PDex Plan-Net), CMS Medicare Physician & Other Practitioners utilization API (`data.cms.gov`, Part B FFS only, 1–2 yr lag, <11 beneficiary suppression), NPPES monthly bulk export, PECOS enrollment extracts, OIG LEIE monthly exclusion CSV.
- **Preliminary Competitive Landscape:** Quest Analytics, Ribbon Health, Ideon, Defacto Health (B2B payer SaaS); CMS preview National Provider Directory (NPD — clinician identity, not insurer network lies); `ainpi.dev` (open audit of *federal* NPPES/LEIE/SAM registries, not payer FHIR networks). Gap: public cross-insurer "Ghost Index" continuously auditing live payer FHIR directories against billing activity and exclusions.
- **Software Concept & Media Hook:** Automated FHIR Plan-Net crawler + probabilistic liveness scorer producing per-plan, per-county Ghost Index scores and API-uptime audits.

---

## B2. Nursing Home Related-Party Financial Tunneling & Layered Corporate Control Audits
- **Domain:** Public Health & Healthcare Administration
- **Problem Statement & Concrete Example:** `[Verified Fact]` Private equity firms, REITs, and multi-facility chains siphon operating cash from Medicare/Medicaid Skilled Nursing Facilities (SNFs) via inflated "related-party" rent, management, and consulting fees paid to sister LLCs, leaving facilities cash-poor while cutting nurse staffing. In Dec 2024, HHS OIG (`A-07-21-02836`) found sampled SNFs failing to disclose related-party relationships or cap costs at allowable actual costs. CMS just forced SNFs through Section 1124(c) off-cycle PECOS ownership revalidations (extending into early 2026) revealing PE/REIT owners and **Additional Disclosable Parties (ADPs)** (landlords, management companies)—yet nobody reconciles those brand-new ownership webs against HCRIS Cost Report Worksheet A-8-1 related-party transfers.
- **Primary Evidence:**
  - HHS OIG Report `A-07-21-02836` (Dec 2024): *Some Selected Skilled Nursing Facilities Did Not Properly Comply With Medicare Requirements for Reporting Related-Party Costs*
  - GAO-23-106163 (Sept 2023) & GAO-23-104813 (Jan 2023) on CMS SNF private-equity opacity
  - CMS Section 1124(c) Enhanced SNF Ownership & ADP Disclosures / Off-Cycle Revalidations (2024–2026)
- **Bottleneck:** `[Verified Fact]` HCRIS Form CMS-2540-10 Worksheet A-8-1 stores related-party vendors as messy unstandardized free-text LLC strings with no EIN foreign key linking to PECOS Form CMS-855A owners/ADPs.
- **Public Datasets / APIs:** CMS PECOS SNF All Owners & ADPs (`data.cms.gov`), CMS HCRIS SNF Cost Reports (Form CMS-2540-10 Worksheet A-8-1, 1–2 yr lag), CMS Care Compare Staffing & Health Deficiencies.
- **Preliminary Competitive Landscape:** ProPublica *Nursing Home Inspect* (tracks inspections & affiliated-entity ownership, NOT HCRIS Worksheet A-8-1 financial tunneling or PECOS-vs-HCRIS contradictions); LTCCC/PESP (static policy reports); `CostReportData.com` / `SNF-Insights.ai` (paywalled investor SaaS).
- **Software Concept & Media Hook:** Open entity-resolution & financial-flow graph reconciling 2025–2026 PECOS ADPs against HCRIS Worksheet A-8-1 to flag PE/REIT-owned SNFs declaring $0 related-party transactions and score chains by financial extraction vs. direct nurse staffing.

---

## B3. FDA-Cleared AI/ML Medical Devices — 510(k) Predicate Recall Contagion, Unvalidated Clearances & MAUDE Failure Blind Spots
- **Domain:** Public Health & Healthcare Administration / AI Safety
- **Problem Statement & Concrete Example:** `[Verified Fact]` ~97% of FDA-cleared AI/ML medical devices enter U.S. hospitals via the 510(k) pathway without prospective clinical trials, chaining back to legacy, non-AI, or recalled predicates. An Aug 2025 *JAMA Health Forum* study (Lee et al., DOI `10.1001/jamahealthforum.2025.3172`) of 950 AI devices found 60 suffered 182 recall events, **43.4% within the first 12 months** (double standard 510(k) rate), with publicly traded firms showing 5.9× higher recall odds and 96.9% of recalled small-public-firm devices lacking reported clinical validation. A Dec 2024 *npj Digital Medicine* study (Handley et al., DOI `10.1038/s41746-024-01357-5`) found 34.5% of MAUDE adverse events linked to AI devices lacked detail to determine if AI caused the harm, while FDA's PCCP framework allows silent post-market model retraining without fresh 510(k) clearances.
- **Primary Evidence:**
  - Lee et al., *JAMA Health Forum* 6(8):e253172 (Aug 22, 2025): `https://doi.org/10.1001/jamahealthforum.2025.3172`
  - Handley et al., *npj Digital Medicine* 7:351 (Dec 2024): `https://doi.org/10.1038/s41746-024-01357-5`
  - Muehlematter, Blüthgen & Vokinger, *The Lancet Digital Health* (510(k) AI predicate networks)
  - FDA Official AI-Enabled Medical Devices List & PCCP Guidance
- **Bottleneck:** `[Verified Fact]` FDA's public AI list is a barebones spreadsheet with zero validation metadata, predicate K-numbers, PCCP bounds, or recall/MAUDE links. Validation and predicate lineages are buried in unstructured 510(k) Summary PDFs, and MAUDE lacks K-number foreign keys or AI failure-mode taxonomies.
- **Public Datasets / APIs:** FDA AI-Enabled Medical Devices List (CSV/XML), openFDA Device APIs (`https://api.fda.gov/device/510k.json`, `event.json`, `recall.json`; 120K req/day with free key, `search_after` pagination), FDA 510(k) Summary PDFs, SEC EDGAR.
- **Preliminary Competitive Landscape:** Basil Systems, DeviceEvents.com, Redica Systems (expensive MedTech B2B/legal SaaS); *JAMA*/*Lancet* papers (frozen static snapshots); Stanford AIMI/HAI (policy/benchmarks). Zero open live surveillance graph tracks recursive predicate recall contagion + parsed validation/PCCP extraction + MAUDE AI failure clustering.
- **Software Concept & Media Hook:** Live open-source Clinical AI Surveillance Graph parsing every 510(k) Summary PDF, tracing recursive predicate-to-recall contagion, and semantically classifying live openFDA MAUDE failure narratives.

---

## B4. "Zombie Trials" — Automated Meta-Analysis Fragility & INSPECT-SR Contamination Engine
- **Domain:** Scientific Research & Reproducibility
- **Problem Statement & Concrete Example:** `[Verified Fact]` Fraudulent or fatally flawed RCTs ("zombie trials") stay embedded in systematic reviews and clinical practice guidelines years after retraction. The April 2025 **VITALITY Study I** (*The BMJ*, DOI `10.1136/bmj-2024-082068`) showed 1,330 retracted RCTs were pooled into **847 systematic reviews** cascading into **157 clinical practice guidelines**; removing retracted trials flipped pooled effect direction in 8.4% of meta-analyses and altered statistical significance in 16%. In Sept 2026, *The BMJ* published **INSPECT-SR** (DOI `10.1136/bmj-2026-100611`), a 21-check trustworthiness tool—yet executing it and recalculating contaminated meta-analyses remains overwhelmingly manual.
- **Primary Evidence:**
  - VITALITY Study I, *The BMJ* (April 23, 2025): `https://doi.org/10.1136/bmj-2024-082068`
  - INSPECT-SR Tool, Wilkinson et al., *The BMJ* (Sept 24, 2026): `https://doi.org/10.1136/bmj-2026-100611`
  - 2026 VITALITY Follow-Up on "Super-Retractors"
- **Bottleneck:** `[Verified Fact]` Retraction alerts only emit binary flags ("cites retracted paper"); no automated system extracts trial-level 2×2 counts/means/SDs from systematic review tables/forest plots, executes automated quantitative INSPECT-SR forensics (Carlisle baseline p-values, GRIM/GRIMMER, ClinicalTrials.gov date/outcome switches), and runs live leave-one-out meta-analytic recalculations to identify guidelines whose recommendations actually flip.
- **Public Datasets / APIs:** Crossref REST API (`update-type:retraction`) & Retraction Watch daily GitLab CSV, OpenAlex citation graph, PubMed Central (PMC) OA Bulk XML, PubPeer API, ClinicalTrials.gov API v2.
- **Preliminary Competitive Landscape:** Retraction Watch, Zotero retraction alerts, Problematic Paper Screener (`Feet of Clay` / `Annulled` — binary citation/papermill flags); Scite.ai / STM Integrity Hub / Clear Skies (commercial/publisher-closed). Gap: quantitative downstream meta-analytic *fragility recalculation* + automated INSPECT-SR pre-screening.
- **Software Concept & Media Hook:** Automated Meta-Analysis Fragility & INSPECT-SR Stress-Testing Engine showing which live biomedical meta-analyses and clinical guidelines flip conclusions when retracted or statistically impossible trials are dropped.

---

## B5. Undisclosed Financial Conflicts of Interest (COI) Across PubMed Trials, Guidelines & FDA Advisory Panels
- **Domain:** Scientific Research & Reproducibility / Healthcare Admin
- **Problem Statement & Concrete Example:** `[Verified Fact]` Journals, guideline panels, and FDA advisory committees rely on an unenforced disclosure honor system despite CMS Open Payments. In Nov 2025, Gesel et al. (*BMJ Open*, DOI `10.1136/bmjopen-2025-104955`) found $645,135 (14.2%) in undisclosed industry payments across *JAMA Psychiatry* (24.8%) and *AJP*, with **96.2% of undisclosed dollars going to RCT authors**. Cosgrove et al. (*BMJ*, Jan 2024, DOI `10.1136/bmj-2023-076902`) exposed extensive industry backing on *DSM-5-TR* panels, and NBC/KFF (April 2024) revealed 10 of 14 voting members on FDA's TriClip heart-valve panel had received ~$650K from Abbott without hearing disclosure. Crucially, **ProPublica discontinued *Dollars for Docs* in October 2019**.
- **Primary Evidence:**
  - Gesel et al., *BMJ Open* (Nov 12, 2025): `https://doi.org/10.1136/bmjopen-2025-104955`
  - Cosgrove et al., *The BMJ* (Jan 2024): `https://doi.org/10.1136/bmj-2023-076902`
  - NBC News / KFF Health News (April 2024) FDA Abbott TriClip AdComm investigation
- **Bottleneck:** `[Verified Fact]` PubMed authors lack NPIs; Open Payments has noisy manufacturer names/NPI errors and annual lag; verifying non-disclosure requires probabilistic author-to-NPI resolution, pharma parent-subsidiary mapping, free-text COI statement parsing, and 36-month ICMJE window checking.
- **Public Datasets / APIs:** CMS Open Payments Bulk PUFs & Datastore API (U.S. covered clinicians only), PubMed E-utilities & PMC OA Bulk XML, ORCID public data file, NPPES, FDA Advisory Committee public rosters/transcripts, ClinicalTrials.gov.
- **Preliminary Competitive Landscape:** ProPublica *Dollars for Docs* (DISCONTINUED 2019); CMS portal (manual single-doctor lookup); CoreStream/SAI360/Ntracts (internal hospital HR firewalls); one-off academic scripts. Zero public automated COI diffing engine over PubMed/FDA panels.
- **Software Concept & Media Hook:** Public COI Verification & Diffing Engine (successor to *Dollars for Docs* for research/FDA governance) auto-auditing FDA AdComm rosters, clinical guidelines, and PMC RCTs against CMS Open Payments.

---

## B6. Federal "Shadow AI" — Reconciling USAspending/SAM.gov AI Procurement Against OMB AI Use Case Inventories
- **Domain:** AI Safety & Government Technology
- **Problem Statement & Concrete Example:** `[Verified Fact]` Under OMB M-25-21 & M-25-22 (April 3, 2025), federal AI Use Case Inventories grew past 3,600 entries across 50+ agencies—yet omit vendor names, contract PIIDs, and spending. GAO (`GAO-26-107859`, April 13, 2026) found agencies more than doubled AI use while lacking evaluation expertise, cost visibility, and lessons-learned tracking. FOIA litigation (Just Futures Law/Mijente/Lawfare) proved ICE/CBP deploy undisclosed AI tools, while Tech Policy Press exposed DHS using a "principal basis" loophole to downgrade high-impact immigration/screening AI.
- **Primary Evidence:**
  - GAO-26-107859 (April 13, 2026) & GAO-24-105980 (Dec 2023) & GAO-25-107653/107933
  - OMB Memorandums M-25-21 & M-25-22 (April 3, 2025)
  - Tech Policy Press / Lawfare / EPIC / Stanford HAI & RegLab audits
- **Bottleneck:** `[Verified Fact]` OMB CSV schemas have no contract foreign key (PIID), AI contracts hide under generic IT NAICS/PSC codes, and agencies silently alter/delete/downgrade entries across annual static GitHub CSVs without public diffing.
- **Public Datasets / APIs:** OMB/GSA Consolidated Federal AI Use Case Inventory GitHub (`ombegov/2025-Federal-Agency-AI-Use-Case-Inventory`), USAspending API, SAM.gov Opportunities API, Agency Privacy Impact Assessments (PIAs) & Federal Register SORNs.
- **Preliminary Competitive Landscape:** AI.gov/GitHub (raw static CSVs, zero diffing or spend link); Stanford HAI/EPIC/Just Futures (static policy briefs); GovWin/HigherGov (paywalled contractor sales BD).
- **Software Concept & Media Hook:** Open Federal AI Ledger & Diff Engine matching USAspending/SAM AI contracts & PIAs against longitudinal 2023–2026 AI Inventories to expose "Shadow AI" contracts, silent deletions, and high-impact downgrades.

---

## B7. LLM-Generated Mass Comments ("Synthetic Astroturfing") on Federal Rulemaking *(Converges with A7)*
- **Domain:** AI Safety & Government Technology
- **Additional Primary Evidence Discovered Independently by Cluster B:**
  - **GAO-26-108115** (July 21, 2026): *Tax Regulations: Opportunities Exist to Improve Economic Analysis and Taxpayer Engagement* — explicitly flags IRS/Treasury struggling with **AI-generated slightly-varied comments** breaking duplicate screening!
  - **Comment Integrity and Management Act** (H.R. 7528 / S. Rept. 118-306 in 2024; reintroduced as **H.R. 9643** in 2026 with CBO score) mandating agencies cluster substantively identical comments!
  - **Georgetown Tech & Public Policy Study** (EPA, FDA, FMCSA dockets) & ACUS/Brookings analyses.
  - Confirmed Regulations.gov v4 API throttle: **50 req/min & 500 req/hr**, proving **AWS Open Data Mirrulations** (`s3://mirrulations`) is the decisive infrastructure wedge.
  - Confirmed commercial competitors: FiscalNote/PolicyNote, Quorum (campaign offense), ComtIQ, Statt (paywalled enterprise regulatory analytics); zero open-source public campaign-forensics + OIRA/lobbying backer unmasking tool.

---

## Preemptively Excluded Cluster B Leads (Early Kill Log)
1. **CMS-0057-F Public Prior Authorization Reports (March 2026 rollout)**: Despite explosive HHS OIG findings (`OEI-09-24-00331`, June 2026: 95% SNF appeal overturn rate!), the public reports only contain coarse plan-wide percentages (no CPT/specialty granularity), AND KFF + *The Prior Auth Index* (`thepriorauth.com`) already aggregate them.
2. **Public FEI-to-NDC Drug Shortage Prediction** (`GAO-25-107110`, April 2025): Confirmed hard data wall — DailyMed SPL XML redacts upstream CMO/API plants as Confidential Commercial Information (CCI), and USP Medicine Supply Map holds proprietary telemetry.
3. **Basic FDAAA 801 ClinicalTrials.gov Timeliness Tracking**: Saturated by Oxford's **FDAAA TrialsTracker** (`trialstracker.net`).
