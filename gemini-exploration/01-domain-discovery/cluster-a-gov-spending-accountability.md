# Cluster A Domain Discovery: Gov Efficiency, Procurement, Financial Crime & Accountability

**Researcher:** Cluster A Subagent  
**Domains Covered:** Government Efficiency & Waste, Government Procurement & Spending, Financial Crime & Consumer Protection, Government Accountability & Transparency  
**Candidate Problems Identified:** 7 active candidates (+ 2 deprioritized/killed leads)

---

## A1. Federal Grant Single Audit & Subaward Accountability Black Hole (`USAspending` ↔ `FAC` ↔ `IRS 990`)
- **Domain:** Government Efficiency & Waste / Government Accountability
- **Problem Statement & Concrete Example:** `[Verified Fact]` The federal government distributes >$1.2T/yr in pass-through grants; improper payments hit $186B in FY2025. GAO found $1.17T of $6.97T in direct awards (2017–2021) went to entities with Single Audit findings that were both severe (material weaknesses/modified opinions) and repeated across years; GSA's Federal Audit Clearinghouse (FAC) cannot automatically cross-reference USAspending to catch mandatory-audit non-filers; and 36% of pass-through Single Audit findings (1,332 of 3,680 in 2022–2024) exposed subaward oversight failures (including >50% of 96 sampled subawards totaling >$130M never reported to FSRS). IRS Form 990s (Schedule I subgrants, Schedule L insider deals) are never programmatically reconciled against USAspending or FAC.
- **Primary Evidence:**
  - GAO-24-106173 (April 22, 2024): https://www.gao.gov/products/gao-24-106173
  - GAO-25-107315 (March 26, 2025): https://www.gao.gov/products/gao-25-107315
  - GAO-24-106237 (Nov 16, 2023): https://www.gao.gov/products/gao-24-106237
  - GAO High-Risk List (Feb 2025): https://www.gao.gov/high-risk-list
- **Bottleneck:** `[Verified Fact]` Broken foreign keys and mismatched calendars across USAspending (UEI, obligations), FAC (UEI/legacy DUNS, auditee FY, unstructured narrative findings/CAPs), and IRS Form 990 TEOS XML (EIN).
- **Public Datasets / APIs:** GSA FAC API (`https://api.fac.gov`), USAspending API (`https://api.usaspending.gov`), IRS Form 990 Bulk XML TEOS (`https://www.irs.gov/charities-non-profits/form-990-series-downloads`), GivingTuesday 990 Data Lake, ProPublica Nonprofit Explorer API.
- **Preliminary Competitive Landscape:** AmpliFund/Submittable/Deltek GovWin (paid enterprise GRC); GSA Distiller (PDF parser prototype); ProPublica Nonprofit Explorer / DataRepublican / Grantmakers.io (990-only). Zero open tool reconciles all three systems continuously.
- **Software Concept & Media Hook:** Continuous three-way grant reconciliation & NLP repeat-weakness tracker flagging likely audit non-filers, repeat-weakness grantees still winning awards, and 990 Schedule L insider/subgrant discrepancies.

---

## A2. Post-CTA-Rollback Beneficial Ownership Blind Spots & 8(a)/SDVOSB Pass-Through Shell Networks
- **Domain:** Government Procurement & Spending / Efficiency & Waste
- **Problem Statement & Concrete Example:** `[Verified Fact]` GAO (`GAO-25-107143`, June 2025) found federal OIGs cannot determine true beneficial owners of federal contractors across SAM.gov and state registries. On August 11, 2026, FinCEN permanently exempted *all domestic U.S. companies* from CTA beneficial ownership reporting and ordered deletion of collected domestic BOI data. Simultaneously, SBA suspended/terminated >1,000 8(a) firms and on Oct 21, 2026 GSA/SBA launched a sweeping fraud audit of 689 removed 8(a) contractors holding ~$5.5B in federal awards, alongside $21.3M DOJ FCA SDVOSB pass-through settlements.
- **Primary Evidence:**
  - GAO-25-107143 (June 9, 2025): https://www.gao.gov/products/gao-25-107143
  - FinCEN Final Rule Press Release (Aug 11, 2026): https://www.fincen.gov/news/news-releases/fincen-permanently-ends-beneficial-ownership-reporting-requirements-millions-small
  - GSA/SBA Press Release (Oct 21, 2026): https://www.gsa.gov/about-us/newsroom/news-releases/gsa-launches-sweeping-fraud-audit-of-nearly-700-federal-contractors-in-collaboration-with-small-business-administration-10212026
- **Bottleneck:** `[Verified Fact]` With domestic BOI deleted and SAM.gov lacking beneficial owners, catching shell clusters ("3-employee firm winning $40M routed to one large prime") requires joining bulk SAM extracts, USAspending prime/subaward pass-through flows, PPP headcount baselines, virtual-office CMRA addresses, and fragmented state SOS registries.
- **Public Datasets / APIs:** SAM.gov Bulk FOIA Monthly/Daily ZIPs (note: REST API limited to 10 req/day for unassociated users!), SAM.gov Exclusions, USAspending API, SBA PPP Bulk FOIA CSVs (`JobsReported`), open State SOS registries + USPS CMRA geocoding.
- **Preliminary Competitive Landscape:** Sayari/Exiger/Govini/Palantir ($100K–$1M+/yr enterprise); HigherGov/GovWin IQ (GovCon sales BD, not forensic shell clustering); OpenSanctions (sanctions/PEPs).
- **Software Concept & Media Hook:** Public federal-contractor affiliation & pass-through graph detecting virtual-office contractor clusters, extreme prime-to-sub pass-through ratios, tiny-headcount mega-winners, and debarred-vendor reincarnations.

---

## A3. Unvetted SEC Exempt Reporting Advisers (Form ADV ERAs), Phantom Auditors & Reg D Bad Actors
- **Domain:** Financial Crime & Consumer Protection
- **Problem Statement & Concrete Example:** `[Verified Fact]` Private fund advisers claiming Exempt Reporting Adviser (ERA) status file partial Form ADVs that auto-publish to SEC's public IAPD database without upfront SEC staff review. On August 27, 2026 (SEC Press Release 2026-78), the SEC sued 38 Colorado shell entities that filed fabricated Form ADVs in 2025–2026 to manufacture fake "SEC-registered" legitimacy—using vacant addresses, templated cloned AUM/ownership values, and *phantom accounting firms* nonexistent in any registry. Similarly, Reg D Form D filings operate on an honor system with no unified federal Rule 506(d) "Bad Actor" cross-check.
- **Primary Evidence:**
  - SEC Press Release 2026-78 (Aug 27, 2026): https://www.sec.gov/newsroom/press-releases/2026-78-sec-38-entities-feigned-legitimacy-us-advisers-through-false-filings-lure-retail-investors
  - NASAA Form D/ERA enforcement & oversight reports; SEC Investor Advisory Committee recommendations.
- **Bottleneck:** `[Verified Fact]` IAPD auto-publishes ERAs and EDGAR auto-accepts Form Ds without automated cross-registry validation against PCAOB/state CPA boards, cross-filing template clone clustering, virtual-office checks, or SEC/CFTC/FINRA disciplinary actions.
- **Public Datasets / APIs:** SEC IAPD/Form ADV Bulk XML (`https://www.sec.gov/foia/docs/invafoia.htm`), SEC EDGAR Form D Quarterly Datasets & daily XML (`https://www.sec.gov/dera/data/form-d-data-sets`), PCAOB Registered Firms/AuditorSearch bulk CSV/JSON (`https://pcaobus.org/`), SEC Litigation Releases RSS, OpenSanctions FINRA Disciplinary Actions bulk feed (note: direct FINRA BrokerCheck scraping is prohibited by ToS).
- **Preliminary Competitive Landscape:** Dasseti/DiligenceVault/Altss/ComplySci (expensive institutional LP DD SaaS); `sec-edgar-downloader` (low-level wrappers). Zero free public forensic watchdog scans live ERAs + Form Ds for phantom auditors, cloned shells, and bad-actor officers.
- **Software Concept & Media Hook:** Daily automated private-market anomaly scanner over SEC Form ADV (ERA) and Form D XML feeds flagging phantom auditors, cloned template rings, drop-box clusters, and disciplined officers.

---

## A4. Medicare Part B, DME & Hospice Shell-Provider Proliferation & CHOW Velocity Forensics
- **Domain:** Government Efficiency & Waste / Financial Crime
- **Problem Statement & Concrete Example:** `[Verified Fact]` Healthcare fraud drives the bulk of $186B in FY2025 improper payments, shifting to rapid micro-targeted billing explosions: HHS OIG (`OEI-BL-24-00420`, Sept 3, 2025) exposed Medicare Part B skin-substitute spending surging from ~$400M/quarter (late 2022) to nearly $3B/quarter (>$10B/yr) by late 2024; urinary catheter codes spiked from ~$153M to >$2.1B; and hospice fraud syndicates in CA/AZ/NV/TX spin up strip-mall shell clusters and execute rapid Changes of Ownership (CHOWs).
- **Primary Evidence:**
  - HHS OIG OEI-BL-24-00420 (Sept 3, 2025): https://oig.hhs.gov/documents/evaluation/10939/OEI-BL-24-00420.pdf
  - GAO High-Risk List (Feb 2025) & FY2025 Improper Payments ($186B).
- **Bottleneck:** `[Verified Fact]` Public Part B/DMEPOS utilization PUFs lag 12–24 months (major limitation!), so catching fast schemes requires real-time enrollment/ownership velocity graphs (weekly NPPES surges + quarterly CMS PECOS Hospice/SNF All Owners & CHOW tables + LEIE exclusions + address clustering) paired with annual HCPCS code-velocity alerts.
- **Public Datasets / APIs:** CMS PECOS Hospice/SNF All Owners & CHOW API (`data.cms.gov`), Weekly NPPES NPI V.2 Bulk CSVs, HHS OIG LEIE monthly CSV, CMS Utilization PUFs & Market Saturation Tool.
- **Preliminary Competitive Landscape:** CMS UPICs/DOJ Data Fusion Center (internal/non-public); OpenMedicare & toy GitHub ML demos (static single-table PUF scoring). No active open platform builds live multi-hop PECOS/NPPES/CHOW/address/LEIE ownership graphs.
- **Software Concept & Media Hook:** Open Medicare provider-network forensic engine tracking weekly NPPES shell farms, rapid PECOS CHOW flips, strip-mall address clusters, and longitudinal HCPCS spending-velocity spikes.

---

## A5. DoD Spare Parts Price Gouging & Unmonitored Sole-Source J&A / "Perpetual Urgency" Bridge Chains
- **Domain:** Government Procurement & Spending / Efficiency & Waste
- **Problem Statement & Concrete Example:** `[Verified Fact]` ~30% of federal contracting dollars are non-competitive, yet FAR lacks a uniform definition or tracking system for serial "bridge contracts." DoD OIG (`DODIG-2025-009`, Oct 29, 2024) caught Boeing charging the Air Force 7,943% over commercial prices for a C-17 soap dispenser and 10,319% on screws; for 54% of sampled parts (>$22M), DoD could not verify price reasonableness. Tens of thousands of sole-source Justifications & Approvals (J&As) sit as unstructured PDFs on SAM.gov unlinked from longitudinal award chains or DLA NSN unit-price histories.
- **Primary Evidence:**
  - DODIG-2025-009 (Oct 29, 2024): https://media.defense.gov/2024/Oct/29/2003572815/-1/-1/1/DODIG-2025-009.PDF
  - GAO Bridge Contract Oversight & GAO High-Risk List (Feb 2025).
- **Bottleneck:** `[Verified Fact]` J&A rationales live inside unstructured/scanned PDFs on SAM.gov never chained across years; DLA DIBBS NSN standalone awards sit in legacy fixed-width text files. *(Critical Caveat: Umbrella PBL sustainment contracts like Boeing's C-17 do NOT expose part-level sub-line prices publicly—only standalone DLA DIBBS NSN awards and SAM J&As do!)*
- **Public Datasets / APIs:** SAM.gov Opportunities API (`ptype=u` J&As + `ptype=a` awards), DLA DIBBS daily fixed-width feeds (`dibbs.bsm.dla.mil`), OpenFLIS/PUB LOG NSN management prices, USAspending/FPDS.
- **Preliminary Competitive Landscape:** Deltek GovWin IQ, HigherGov, BidLink, DIBBSFlow (crowded seller/bidder BD market; zero public watchdog NLP auditing of J&A serial urgency bridges or sole-source NSN price spikes).
- **Software Concept & Media Hook:** Automated J&A PDF OCR/LLM parser + FPDS bridge-chain linker + DLA DIBBS sole-source NSN unit-price spike detector.

---

## A6. Elder-Targeting "Scam PAC" & Self-Dealing Political Consulting LLC Networks
- **Domain:** Financial Crime & Consumer Protection / Government Accountability
- **Problem Statement & Concrete Example:** `[Verified Fact]` Predatory "scam PACs" raise tens of millions primarily from seniors via high-panic appeals and funnel 80–95% of receipts into consulting/list-rental/telemarketing LLCs tied to their own operators. In Dec 2024, SDNY sentenced Richard Zeitlin to 10 years and $8.9M forfeiture for pocketing up to 90% of donor funds. In 2025, Stanford's Adam Bonica cross-referenced FEC filings with Meta's Ad Library and proved spam/scam PACs target 70–85% of ad impressions at Americans aged 65+.
- **Primary Evidence:**
  - DOJ USAO-SDNY (Dec 10, 2024): https://www.justice.gov/usao-sdny/pr/owner-telemarketing-call-center-sentenced-121-months-prison-multi-year-scheme-defraud
  - Adam Bonica (Stanford, 2025) FEC × Meta Ad Library empirical study; ProPublica/NYT/CNN investigations.
- **Bottleneck:** `[Verified Fact]` FEC frequently deadlocks and FECA lacks overhead caps. Catching self-dealing early requires joining OpenFEC cash-burn/repeat-micro-donor velocity + Meta Ad Library `65+` targeting skew + state corporate filings linking vendor LLCs back to PAC treasurers.
- **Public Datasets / APIs:** OpenFEC API & bulk dumps (`https://api.open.fec.gov/`), Meta Ad Library API (`ads_archive` — requires verified developer account, caps age bucket at `65+`, coarse spend ranges), State SOS registries / OpenCorporates.
- **Preliminary Competitive Landscape:** OpenSecrets (raw lookup); periodic ProPublica/NYT stories; Bonica's static research. No live automated consumer-protection Scam PAC detector fusing all three signals.
- **Software Concept & Media Hook:** Live "Scam PAC Radar" scoring active PACs each FEC filing cycle on vendor-burn %, repeat-donor drain velocity, Meta `65+` ad skew, and insider vendor-LLC graph cycles.

---

## A7. AI-Powered Regulatory Astroturfing & Undisclosed Industry Funding in Public Rulemaking
- **Domain:** Government Accountability & Transparency
- **Problem Statement & Concrete Example:** `[Verified Fact]` Generative AI broke legacy exact-duplicate comment deduplication in regulatory rulemaking. In June 2025, California's South Coast AQMD voted 7–5 to kill clean-air furnace/water-heater rules after >20,000 comments flooded a board that usually receives single digits. A Feb 26, 2026 *LA Times* investigation revealed the flood was an AI-driven astroturf campaign via CiviClick tied to the natural gas industry, with sampled citizens confirming they never wrote or authorized the submissions (parallel *SF Chronicle* expose caught Speak4 at Bay Area Air District). Federally, Regulations.gov lacks identity verification or semantic-paraphrase astroturf detection, and front-group commenters rarely disclose links to closed-door White House OIRA EO 12866 meetings.
- **Primary Evidence:**
  - *Los Angeles Times* (Feb 26, 2026): https://www.latimes.com/environment/story/2026-02-26/southern-california-air-board-rejected-pollution-rules-after-flood-of-comments-from-ai-powered-platform
  - ACUS Recommendation 2021-1: https://www.acus.gov/recommendation/managing-mass-computer-generated-and-falsely-attributed-comments
- **Bottleneck:** `[Verified Fact]` Agency deduplicators rely on literal/MinHash string matching, failing against LLM-paraphrased personas sharing a single prompt skeleton. Regulations.gov v4 API throttles at ~1,000 req/hr, and organizational comments aren't linked to OIRA EO 12866 meetings, Senate LDA lobbying, or IRS 990 trade-group backers.
- **Public Datasets / APIs:** AWS Open Data **Mirrulations** (`s3://mirrulations`, https://registry.opendata.aws/mirrulations — tens of millions of Regulations.gov dockets/comments bypassing API throttles!), Regulations.gov v4 API (live closing dockets), RegInfo.gov OIRA EO 12866 XML meeting logs, Senate LDA Lobbying API, IRS Form 990 TEOS XML.
- **Preliminary Competitive Landscape:** Mirrulations (raw mirror only, no ML/astroturf forensics); CiviClick/Speak4/Quorum (offense side generating campaigns); static offline academic NLP papers on 2017 FCC Net Neutrality. Very low saturation on live AI astroturf forensics + OIRA/LDA backer mapping.
- **Software Concept & Media Hook:** Live Rulemaking Forensics Engine over `s3://mirrulations` + active Regulations.gov dockets using dense embeddings, semantic-paraphrase community detection, burst/stylometric timing fingerprints, and OIRA/LDA/990 front-group unmasking *before* comment periods close.

---

## Preemptively Deprioritized Cluster A Leads (Early Kill Log)
- **FAPIIS Contractor Responsibility Omissions** (`GAO-24-106911`, Sept 2024): Partially saturated by Good Jobs First's active *Violation Tracker* (narrow FPDS-vs-FAPIIS omission audit could be a sub-feature of A2 rather than standalone).
- **Post-Synapse BaaS Sponsor-Bank Custodial Deposit Risk**: BankRegData/Visbanking/Fintech Business Weekly heavily cover Call Reports, and public Call Reports do NOT expose omnibus FBO fintech sub-ledgers until post-collapse.
