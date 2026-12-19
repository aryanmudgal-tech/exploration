# Cluster C Domain Discovery: Courts, Immigration, Missing Persons & Criminal Justice

**Researcher:** Cluster C Subagent  
**Domains Covered:** Judicial Systems & Court Backlogs, Immigration & Administrative Backlogs, Missing Persons & Victim Protection, Criminal Investigations & Organized Crime  
**Candidate Problems Identified:** 7 active candidates (+ 4 preemptively pruned leads)

---

## C1. Repeat Discredited Forensic & Technical Expert Witnesses Across U.S. Courts (Post-Rule 702 Blind Spot)
- **Domain:** Judicial Systems & Court Backlogs
- **Problem Statement & Concrete Example:** `[Verified Fact]` Following the Dec 1, 2023 amendment to Federal Rule of Evidence 702 (clarifying judges must affirmatively vet expert methodology by preponderance of the evidence and stop waving flaws away as "weight for the jury"), forensic disciplines (toolmark/firearms, probabilistic genotyping DNA, pattern matching) face renewed scrutiny. Yet when an expert is excluded under *Daubert*/*Frye* in one district or state court, there is **no free, cross-jurisdictional public index** tracking that individual expert's exclusion history. Cash-strapped public defenders, innocence projects, and local journalists have no practical way to spot a previously discredited prosecution or technical expert testifying again elsewhere.
- **Primary Evidence:**
  - Amended Federal Rule of Evidence 702 (effective Dec 1, 2023) & Advisory Committee Notes
  - Duke Law Wilson Center for Science and Justice (Prof. Brandon L. Garrett) *Judging Firearms Evidence* & Forensic Expert Evidence Database (FEED) methodology/limitations
  - ProPublica investigations into contested probabilistic genotyping DNA software and subjective pattern matching
  - NCSC / RAND / ABA Public Defense Workload Study
- **Bottleneck:** `[Verified Fact]` Expert names, methodologies, and exclusion outcomes ("admitted," "limited," "excluded") sit inside unstructured prose of district court orders, motions *in limine*, and appellate opinions—never structured court metadata.
- **Public Datasets / APIs:** CourtListener Bulk Data S3 (`https://com-courtlistener-storage.s3-us-west-2.amazonaws.com/list.html?prefix=bulk-data/`) & REST API (`https://www.courtlistener.com/help/api/bulk-data/`) covering millions of federal/state opinions + RECAP district-court *Daubert* orders. *(Limitation: misses unwritten oral state trial rulings and non-RECAP PACER filings).*
- **Preliminary Competitive Landscape:** Duke Law FEED (free, high-rigor, **only 3 pattern-matching disciplines**, mostly reported appellate opinions via Westlaw, not live individual-expert dossiers); Daubert Tracker (paid subscription/pay-per-doc); Lexis Context ($114–$793+/attorney/mo + add-ons); Trellis (quote-gated commercial SaaS). No open CourtListener-backed individual expert exclusion tracker exists.
- **Software Concept & Media Hook:** Open, continuously updated Rule 702 / *Daubert* Expert Exclusion Index over CourtListener opinions + RECAP orders using LLM extraction & entity resolution to map individual experts, methodologies, exclusion/limitation rates, and exact judicial quotes.

---

## C2. Federal Judicial Financial Conflict Blind Spots Across Corporate Subsidiaries & Unparsed FRCP Rule 7.1 Filings
- **Domain:** Judicial Systems & Court Backlogs
- **Problem Statement & Concrete Example:** `[Verified Fact]` After the *Wall Street Journal* exposed 130+ federal judges violating recusal law and Congress passed CETA (2022), two structural failures persist in 2024–2026: (1) AOUSC's internal conflict-screening software still misses corporate parent-subsidiary trees and alternate names; (2) FDO staffing/redaction backlogs delay CETA disclosures (tracked by Fix the Court), and records can be destroyed after 6 years. Mandatory FRCP Rule 7.1 (and appellate Rule 26.1) Corporate Disclosure Statements listing parent companies and 10%+ public shareholders sit as unparsed PDFs inside RECAP federal dockets.
- **Primary Evidence:**
  - WSJ Federal Judge Conflict Investigation & software failure documentation
  - Fix the Court 2024–2026 CETA backlog audits & state disclosure scorecard
  - Free Law Project documentation on 6-year statutory destruction rule & FRCP Rule 7.1 mandate
- **Bottleneck:** `[Verified Fact]` Catching indirect stock conflicts requires 3-way resolution: messy judicial financial disclosure OCR text ↔ SEC Exhibit 21 corporate parent-subsidiary trees ↔ unparsed FRCP Rule 7.1 PDF attachments on active dockets.
- **Public Datasets / APIs:** CourtListener Financial Disclosures API, Judge DB & RECAP Bulk Data (`https://www.courtlistener.com/help/api/bulk-data/`), SEC EDGAR 10-K Exhibit 21 subsidiary lists. *(Limitation: RECAP only captures crowdsourced PACER dockets; PTR/annual lag; PE/LLC indirect holdings outside SEC Exhibit 21).*
- **Preliminary Competitive Landscape:** Free Law Project/CourtListener ALREADY built the raw Financial Disclosures DB and integrated FollowTheMoney state donors (do NOT rebuild those!), **but has NOT built** a live Rule 7.1 PDF parser + SEC Exhibit 21 subsidiary conflict-alert engine. Fix the Court/Pre/Dicta/WSJ run periodic or proprietary audits.
- **Software Concept & Media Hook:** Open Live Federal Recusal Watchdog parsing newly uploaded RECAP FRCP Rule 7.1 PDFs, joining SEC Exhibit 21 subsidiary trees, and continuously flagging indirect stock conflicts against CourtListener disclosures & PTRs.

---

## C3. ICE Detention Oversight Collapse — Unstructured Inspection PDFs Disconnected from Private Contracts & "Two-Strikes" Rules
- **Domain:** Immigration & Administrative Backlogs
- **Problem Statement & Concrete Example:** `[Verified Fact]` As U.S. immigration detention surged to ~65,000–68,000 detainees in 2024–2026, POGO/IRW, GAO, and DHS OIG documented a glaring paradox: published ICE ODO inspection reports dropped >36% in 2025, logged deficiencies fell ~70% (FY22–FY25), and "Superior" ratings nearly tripled—even as unannounced DHS OIG inspections (`OIG-25-47`, `OIG-24-59`) and a Sept 2026 DHS OIG procurement audit (`OIG-26-37`) exposed severe contract-monitoring failures. Statutory "two-strikes" contract restrictions sit unenforced because repeat deficiencies live inside unindexed PDFs disconnected from federal contracts.
- **Primary Evidence:**
  - DHS OIG-26-37 (Sept 28, 2026), DHS OIG-25-47 (Sept 26, 2025), DHS OIG-24-59 (Sept 2024)
  - GAO-25-107580 (May 21, 2025) & GAO-27-109299 (Nov 5, 2026)
  - POGO & Investigative Reporting Workshop 2025–2026 investigations
- **Bottleneck:** `[Verified Fact]` ICE ODO and third-party inspection reports are individual unindexed PDFs with inconsistent PBNDS/NDS layouts, never joined to DHS OIG unannounced discrepancies, daily populations, or USAspending awards. *(Caveat: USAspending obscures county IGSAs, so dollar matching is cleanest for direct private contractors like GEO Group, CoreCivic, MTC).*
- **Public Datasets / APIs:** ICE Facility Inspections Portal (`https://www.ice.gov/detain/facility-inspections`), DHS OIG portal (`https://www.oig.dhs.gov/reports/audits-inspections-and-evaluations`), USAspending REST API (`https://api.usaspending.gov`), Vera Institute / Deportation Data Project open GitHub (`vera-institute/ice-detention-trends`).
- **Preliminary Competitive Landscape:** Vera/TRAC/Deportation Data Project focus on detained headcounts/transfers; NIJC archives static PDFs; POGO maintains internal journalistic spreadsheets. Zero open live deficiency-to-contract relational DB/API.
- **Software Concept & Media Hook:** Open ICE Detention Compliance & Contract Ledger continuously parsing ODO + DHS OIG PDFs into structured PBNDS deficiency citations and joining them to Vera populations and USAspending contract awards.

---

## C4. EOIR 3.5M+ Case Backlog Bulk Data Integrity, Vanishing Records & Erroneous Asylum EAD Clock Freezes
- **Domain:** Immigration & Administrative Backlogs
- **Problem Statement & Concrete Example:** `[Verified Fact]` Amid 3.5M–3.8M pending immigration cases, GAO (`GAO-25-106867`, Dec 19, 2024) found EOIR lacks hearing-appearance/waiver tracking fields and relies on error-prone proxies. TRAC Syracuse documented up to ~1 million historical rows and tens of thousands of asylum filings silently vanishing between monthly EOIR FOIA bulk dumps due to "scripting errors" or unexplained withholdings. Erroneous clerk adjournment codes silently freeze the 180-day Asylum EAD (work permit) Clock despite *Garcia Perez v. USCIS*.
- **Primary Evidence:**
  - GAO-25-106867 (Dec 19, 2024)
  - TRAC Syracuse & American Immigration Council disappearing-record reports
  - *Garcia Perez v. USCIS* settlement & NWIRP/NIJC Asylum Clock practice advisories
- **Bottleneck:** `[Verified Fact]` EOIR overwrites multi-GB monthly CSV/ZIP snapshots (`https://www.justice.gov/eoir/foia-library-0`) with zero changelogs or checksums. Existing open mirrors (`OpenImmigration.us`) overwrite prior snapshots, destroying mutation evidence.
- **Public Datasets / APIs:** DOJ EOIR FOIA Library Monthly Bulk Case Data (`https://www.justice.gov/eoir/foia-library-0`, anonymized `IDNCASE`/`IDNPROCEEDING` keys).
- **Preliminary Competitive Landscape:** TRAC (institutional paywall TRACFed for granular warehouse); `OpenImmigration.us` (free mirror of *latest* dump only); Passim AI (unpublished BIA PDFs); MigraConnect (single-case tracker). Zero version-controlled "Git-Diff for EOIR" monthly integrity & adjournment-code anomaly auditor.
- **Software Concept & Media Hook:** Open "Git-Diff for EOIR" archiving every monthly drop to expose vanished/retroactively altered records and flag outlier courts/judges freezing Asylum EAD clocks or spiking *in absentia* orders.

---

## C5. County "Unclaimed Dead" & Indigent-Burial Lists Disconnected from Active Missing Persons Databases
- **Domain:** Missing Persons & Victim Protection
- **Problem Statement & Concrete Example:** `[Verified Fact]` Thousands of *already-identified* decedents are classified by county medical examiners/coroners as "unclaimed" and cremated, buried in unmarked potter's fields, or leased to anatomical programs even while families have active missing-persons reports. NBC News' duPont-Columbia-winning *"Dealing the Dead"* (2024–2025) exposed Dallas/Tarrant counties supplying unclaimed bodies (including active missing persons) to UNTHSC for commercial part leasing (~$649/head), while *"Lost Rites"* exposed Dexter Wade buried in a Jackson, MS pauper's grave despite carrying state ID with his address. NamUs listed 21,088 active Unclaimed Persons and 25,623 active Missing Persons as of Sept 2025, yet resolved only 758 unclaimed cases in all of FY2024.
- **Primary Evidence:**
  - NBC News *"Dealing the Dead"* (2024–2025, duPont-Columbia & OJA Award) & *"Lost Rites"* / Dexter Wade (DOJ intervention)
  - NIJ / NamUs FY2024 Annual Report & Sept 2025 Monthly Case Statistics
- **Bottleneck:** `[Verified Fact]` NamUs reporting for unclaimed adults is voluntary; counties post isolated local PDFs/CSV tables never cross-checked against out-of-county/state missing-persons clearinghouses with fuzzy name/DOB/alias matching. *(Ethical constraint: hits MUST route to medical examiners/NamUs/vetted genealogists for verification, never raw alerts to grieving families).*
- **Public Datasets / APIs:** County unclaimed-decedent portals (e.g., Cook County Open Data `https://datacatalog.cookcountyil.gov/`, LA County Decedent Affairs PDFs, Maricopa County ME `https://unidentified.maricopa.gov/`), CA DOJ & state missing-persons clearinghouses, Charley Project, NamUs filtered CSV exports *(Limitation: NamUs has NO open public REST API and blocks aggressive scraping).*
- **Preliminary Competitive Landscape:** NamUs/ClaimUs (only matches records uploaded to NamUs); Unclaimed Persons (`unclaimed-persons.org` — manual genealogical sleuthing); Doe Network/Charley Project (unidentified Does / missing listings, not automated county named-unclaimed PDF cross-matching).
- **Software Concept & Media Hook:** Automated County Unclaimed-Dead vs. Missing-Persons Cross-Matcher OCRing public unclaimed rolls from 30–50 largest U.S. counties and routing high-confidence fuzzy hits to MEs/NamUs/genealogists before cremation/burial.

---

## C6. Post-NLEAD Shutdown Cross-Jurisdictional "Silent Brady" & Judicial Credibility Linker
- **Domain:** Criminal Investigations & Organized Crime (Prosecutorial Integrity)
- **Problem Statement & Concrete Example:** `[Verified Fact]` In Jan–Feb 2025 (EO 14148), DOJ deactivated and deleted the National Law Enforcement Accountability Database (NLEAD, ~150,000 federal officers). At the state/local level, Invisible Institute / *Chicago Reader* exposed 100+ Illinois officers with documented dishonesty missing from county *Brady*/*Giglio* lists because lateral moves across county lines sever records. Meanwhile, federal/appellate judges regularly publish adverse credibility findings, Fourth Amendment suppression orders, and § 1983 qualified-immunity denials naming dishonest officers—completely unlinked from police employment rosters.
- **Primary Evidence:**
  - DOJ Decommissioning/Deletion of NLEAD (early 2025, EO 14148) & FOIA lawsuits
  - Invisible Institute / *Chicago Reader* Brady investigation & HRDAG National Police Index documentation
- **Bottleneck:** `[Verified Fact]` Zero unique national officer ID across 17,500+ departments; connecting judicial findings in CourtListener/RECAP to lateral hires across 24-state NPI employment rosters requires strict probabilistic entity resolution (name + agency + county + employment date window) with high-precision safeguards against common-name defamation.
- **Public Datasets / APIs:** Invisible Institute National Police Index (`https://national.cpdp.co/`, 24 states), CourtListener Bulk Opinions & RECAP federal § 1983 dockets. *(Limitation: NPI covers only 24 states; misses confidential out-of-court settlements; high defamation/false-positive sensitivity).*
- **Preliminary Competitive Landscape:** Invisible Institute NPI (employment moves only, NOT court adverse credibility findings); IADLEST NDI (closed to public, formal decertifications only); `giglio-bradylist.com` / USA Today DB (sparse/historical).
- **Software Concept & Media Hook:** Open "Silent Brady" Court-to-Roster Linker extracting judicial adverse-credibility & Fourth Amendment suppression rulings from CourtListener and matching them with confidence bounds to 24-state NPI lateral employment histories.

---

## C7. "Chameleon" Motor Carriers, Double-Brokering & Cyber-Enabled Strategic Cargo Theft Cluster Graph
- **Domain:** Criminal Investigations & Organized Crime
- **Problem Statement & Concrete Example:** `[Verified Fact]` According to the April 2026 FBI IC3 PSA and Dec 2026 USDOT/DOJ/FBI/DHS/NICB Interagency Report, U.S./Canada cargo theft surged 60% YoY to ~$725M in 2025 ($273,990 avg theft), driven by cyber-enabled double-brokering, hijacked FMCSA profiles, and "chameleon carriers" reincarnating under fresh USDOT/MC shell LLCs. FinCEN's Aug 14, 2026 final rule permanently eliminated domestic CTA beneficial ownership reporting and purged existing U.S. BOI records, blinding investigators just as FMCSA enforcement dipped.
- **Primary Evidence:**
  - USDOT/DOJ/FBI/DHS/NICB Interagency Report (Dec 2026): *Trend Analysis and Strategies to Counter Cargo Theft in the United States*
  - FBI IC3 Public Service Announcement (April 2026)
  - FinCEN CTA Final Rule (Aug 14, 2026) & GAO-25-107508 (July 10, 2025) & ProPublica (June 2025)
  - FreightWaves / WFAA 2025–2026 reporting on FMCSA legacy ARCHI vetting failures
- **Bottleneck:** `[Verified Fact]` Shell carriers easily swap LLC names, virtual offices, and VoIP numbers—but **physical truck/trailer VINs** in FMCSA roadside inspections and sudden **MCS-150 contact mutations** leave durable trails across disconnected MCMIS flat files and state SOS dumps.
- **Public Datasets / APIs:** U.S. DOT Open Data Portal (`https://datahub.transportation.gov/` — FMCSA MCMIS Company Census + Vehicle Inspection File containing physical VINs & OOS orders + crashes/authority, monthly snapshots), Free Bulk State SOS Dumps (FL Sunbiz SFTP `sftp.floridados.gov`, CO `data.colorado.gov`, NY `data.ny.gov`). *(Limitation: monthly MCMIS lag; FAST Act hides property-carrier SMS percentiles though raw inspections/VINs stay public).*
- **Preliminary Competitive Landscape:** Commercial B2B gatekeepers (`Carrier411`, `Highway`, `CarrierAssure`, `FreightDataWatch`) — expensive closed SaaS; worse, Carrier411's crowdsourced *FreightGuard* blacklists have triggered **six-figure defamation judgments** (*Greenline Express*, *Silkroad Tranz*, *Out of Nowhere v. Nolan*). Zero open, strictly-public-record VIN-migration & MCS-150 hijack graph exists.
- **Software Concept & Media Hook:** Open, auditable Chameleon Carrier & Freight-Hijack Graph tracking physical VIN migrations from OOS/revoked USDOTs to fresh shells, sudden dormant-carrier MCS-150 contact hijacks, and bulk-state virtual-office LLC clusters.

---

## Preemptively Pruned Cluster C Leads (Early Kill Log)
1. **NamUs ↔ NCIC Missing Persons Bridge**: Hard data wall — NCIC is CJIS-restricted.
2. **MMIP / Savanna's Act Aggregation** (`DOJ OIG 26-076`, July 29, 2026): Deprioritized due to tribal data sovereignty sensitivities and existing community-led stewardship.
3. **50-State Civil Debt-Collection / Eviction Scraper**: Princeton Debt Collection Lab & LSC Civil Court Data Initiative already exist, and county portals have hostile CAPTCHAs/fragile CMSes unsustainable solo without clerk MOUs.
4. **Generic EOIR Backlog / BIA Search / State Judge Donors**: Already built by `OpenImmigration.us`, `Passim AI` (BIA Edge), and CourtListener's FollowTheMoney integration.
