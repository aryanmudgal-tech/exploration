# Adversarial Red-Team Audit 04: SF-12, SF-13, SF-14

**Scope:** Full 7-category competitive analysis (Gov, Commercial, OSS, Academic, Indie, Nonprofit, Non-US/Multilingual) + hard legal, data, and methodological kill-tests.

| ID | Candidate | Verdict | Primary Kill / Survival Reason |
| :--- | :--- | :---: | :--- |
| **SF-12** | White-Label OEM Evasion: FCC Change-in-ID ↔ E-Rate / Procurement | **KILL** | Triple collapse: (1) USAC E-Rate legally excludes security cameras & IoT; (2) wired PoE surveillance cameras use Part 15 SDoC and **have no FCC ID at all**; (3) FCC EAS has no bulk grant/exhibit dump (throttled ColdFusion) while USAspending/NASPO lack public SKU-level open data; plus `IPVM`, `NDAAz.com`, `FCC Insights`, `Exiger/Sayari/Altana` cover every viable wedge. |
| **SF-13** | Open SBIR/STTR Research-Security & Foreign-Affiliation Graph Auditor | **KILL** | Dead on both axes: (1) **Public watchdog** is ethically/legally suicidal (`SBIR.gov` lacks ORCIDs, East Asian surname lumping causes catastrophic *libel per se* false positives, and agency disclosures aren't public); (2) **Private SMB self-audit** is obliterated by NSF's **$67M taxpayer-funded `ARGUS` platform** (`secure-analytics.org`, rolled out 2025–2026 explicitly serving SMBs) + `IPTalons`, `Dimensions Research Security`, `Strider`, `Kharon`. |
| **SF-14** | FCC RMD "Phoenix Carrier" Shell Graph & Filing-Mill Forensics | **SURVIVE (Narrowed/Conditional)** | Unauthenticated FCC RMD bulk CSV + public API docs (`fccprod.servicenowservices.com/rmd`), `DA-25-737` (1,203 purged FRNs), and `FCC 24-135` third-party deficient-filing tip portal create an active enforcement consumer. **Must abandon commodity status-checking** (crowded by `rmdlookup.com`, `rmdwatch.com`, `projektargo.com`, `datarabbit.com`) and focus strictly on **corpus-wide RMP PDF template/placeholder/metadata clustering + Removal-Order ↔ Active-RMD/Form-499 Phoenix Carrier graph resolution**. |

---

## SF-12: White-Label OEM Evasion (FCC Change-in-ID ↔ E-Rate / Procurement) — **KILLED**

### 7-Category Competitive Landscape
1. **Gov:** FCC EAS + `FCC 26-50` (eff. Oct 13, 2026); GSA Section 889 Representations Search (`889.smartpay.gsa.gov`); USAC E-Rate Open Data (`opendata.usac.org`) + PIA screening.
2. **Commercial:** **IPVM** (gold-standard paid Hikvision/Dahua OEM teardown directories); **Exiger, Govini, Sayari, Altana, Kharon, Interos** (multi-tier SCRM/BOM); **FCC Insights (`fccinsights.com`, $39–$99/mo + Enterprise Marketplace API)** ALREADY sells FCC Covered List + Change-in-ID JSON APIs; `fccidapi.com`, `fcc.report`; Axis/Hanwha/Bosch/Securitas NDAA portals.
3. **Indie:** **`ndaaz.com`** (NDAA 889 checklists, MAC OUI lookups, banned/OEM tracking); `cctvplanner.io`.
4. **OSS / GitHub:** Existing BOM/entity screening CLIs/GitHub Actions against Covered List / NDAA 889 / 1260H / UFLPA + `fccid.io` scripts.
5. **Academic / Think Tanks:** FDD (cellular module scrutiny), CEPA, Strand Consult.
6. **Nonprofits / Media:** IPVM, Big Brother Watch UK, The Record, Lawfare.
7. **Non-US / Multilingual:** UK Biometrics & Surveillance Camera Commissioner ("digital asbestos" audits); Australia Sen. James Paterson FOI audit (913–1,500+ devices); EU 5G Toolbox / NIS2; Lithuania NKSC; Japan procurement bans; Chinese compliance advisories (`海康威视 大华 贴牌 OEM NDAA` — `lantai.cn`, `ictally.com` noting MAC OUI / ISAPI / firmware are required, not FCC IDs).

### Fatal Technical & Legal Kill-Tests
- `[Verified Fact]` **E-Rate Excludes Security Cameras & IoT:** Category 2 strictly funds internal broadband distribution (switches, routers, APs, cabling, firewalls, UPS); security cameras/DVRs/NVRs are legally ineligible.
- `[Verified Fact]` **Part 15 SDoC Blind Spot:** Wired-only PoE surveillance cameras (the core of Hikvision/Dahua gov white-labeling) are unintentional radiators under 47 CFR Part 15 Subpart B and use SDoC — **they have NO FCC ID at all**.
- `[Verified Fact]` **Double Data Wall:** FCC EAS has no bulk grant/exhibit dump (throttled ColdFusion), Quectel/Fibocom are not on the FCC Covered List, and USAspending/NASPO lack public SKU-level open data.

---

## SF-13: Open SBIR/STTR Research-Security Graph Auditor (`GAO-27-108923`) — **KILLED**

### 7-Category Competitive Landscape
1. **Gov (Direct Kill-Shot):** **NSF SECURE Center & SECURE Analytics — `ARGUS` Platform ($67M CHIPS Act funding, UW + Texas A&M, `secure-analytics.org`)** rolled out Phase 1 (Fall 2025) & Phase 2 (Spring 2026) on NSF ACCESS **explicitly serving small and medium businesses (SMBs)** with free/subsidized ML bibliometric + open-web + country-of-origin assessments! DoD OUSD(R&E) FRE Common Decision Matrix; NIH `NOT-OD-27-017`.
2. **Commercial:** **Digital Science Dimensions Research Security (partnered with Kharon & Huron)**, **Strider Technologies**, **Clarivate** (`InCites`/`Research Horizon Navigator`), Elsevier, Sayari, Exiger, Altana, Dataminr, Palantir.
3. **Indie / Niche:** **`IPTalons` (`iptalons.com`)** explicitly targets **SBIR/STTR SMBs** (FIRS); ScienceDocs, GoForge, BWC Consulting.
4. **OSS / GitHub:** OpenSanctions (ingests Canada's Named Research Organizations), `georgetown-cset`, `misp-galaxy` (ASPI clusters), `cn-universities`, SBIR/PatentsView connectors.
5. **Academic / Think Tanks:** ASPI China Defence Universities Tracker; CSET Georgetown & Emerging Technology Observatory (`eto.tech` Map of Science); Hoover Institution (partnered directly with NSF SECURE Analytics).
6. **Nonprofits / Oversight:** House CCP Committee, Senate Small Business Committee; Brennan Center, ACLU, Committee of 100, APA Justice Task Force.
7. **Non-US / Multilingual:** Canada STRAC / Named Research Organizations (*Organisations de recherche nommées*); UK RCAT; Australia UFIT; Germany DAAD KIWi / BMBF / `forschungssicherheit.de`; Japan Cabinet Office / METI / MEXT.

### Fatal Technical, Legal & Ethical Kill-Tests
- `[Verified Fact]` **No ORCID on SBIR.gov + East Asian Name Lumping:** `SBIR.gov` exposes only raw `pi_name`/`pi_email`/`pi_phone`. ~87% of Han Chinese share the top 100 surnames and lose ideographs in Pinyin, creating severe false-positive lumping collisions in OpenAlex & PatentsView.
- `[Verified Fact]` **Non-Public Disclosures + *Libel Per Se* Hazard:** Agency foreign disclosures are non-public (cannot distinguish disclosed/mitigated ties from hidden ties). Publishing automated accusations risks devastating false smears (China Initiative precedent) and ruinous defamation suits.
- `[Verified Fact]` **Private SMB Self-Audit Preempted:** NSF's $67M federally subsidized `ARGUS` platform + `IPTalons` already solve SMB self-vetting.

---

## SF-14: FCC Robocall Mitigation Database (RMD) "Phoenix Carrier" & Filing-Mill Forensics — **SURVIVE (Narrowed/Conditional)**

### 7-Category Competitive Landscape
1. **Gov:** FCC RMD (`fccprod.servicenowservices.com/rmd`), Enforcement Bureau (`DA-25-737`, Aug 25, 2025 — 1,203 purged providers; `FCC 24-135` annual March 1 recertification, $10K base forfeitures, **third-party deficient-filing tip portal**); FTC & State AG Anti-Robocall Litigation Task Force.
2. **Commercial:** TransNexus (published early manual analyses of redacted/boilerplate RMP PDFs), Iconectiv, TNS, Somos, Numeracle, YouMail, Hiya, First Orion; CPaaS gatekeepers (Twilio, Bandwidth, Telnyx).
3. **Indie / Niche (Commodity Status-Checking Saturated!):** **`rmdlookup.com`** (REST API `$0–$299/mo`, daily snapshots, removal/cure cross-check, STI-PA matching); **`rmdwatch.com`** (free CSV recert checker + `$99/yr` monitoring + `$149–$349` kits); **`projektargo.com`** (*RMD Autopilot*); **`datarabbit.com`** (*RMD Ready*); `dialtonecompliance.com`; **`rraptor.org`** (audio voice honeypot); USTelecom Industry Traceback Group (ITG); CommLaw Group; TCPAWorld.
4. **OSS / GitHub:** Sparse (`stirshaken-gate` & small ANI scripts). **Zero open-source corpus-wide RMP PDF clustering or Phoenix Carrier entity-resolution graphs exist.**
5. **Academic:** NC State (Bradley Reaves / Sathvik Prasad — `robocall.science`, *Jäger*, *SnorCall*) focuses on audio honeypots & cryptographic traceback, not corporate RMD PDF filing-mill/phoenix forensics.
6. **Nonprofits:** NCLC & EPIC jointly petitioned FCC demanding surety bonds to stop "hollow shell companies" and "phoenixing" in RMD — natural users/allies, not competing tools.
7. **Non-US / Multilingual:** Canada CRTC STIR/SHAKEN; UK Ofcom CLI/DNO; France ARCEP **MAN**; Germany BNetzA *Maßnahmentabelle*; Spain *Orden TDF/149/2025* & CNMC *Registro de Alias*; Australia ACMA C661; Singapore IMDA. **None maintains an open public written-plan PDF database like the U.S. FCC RMD — uniquely fertile U.S. forensic wedge.**

### Kill-Test Results & Narrowed Survival Conditions
- `[Verified Fact]` **Passes Public CSV/API Check:** FCC RMD offers an unauthenticated bulk `.CSV` download + official Public Endpoint Documentation (`fcc.gov/files/robocall-mitigation-database-api-documentation`), and `DA-25-737` (Appendix A: 1,203 removed entities/FRNs) is text-searchable PDF.
- `[Verified Fact]` **Engineering Friction to Validate Early:** RMP PDFs live as ServiceNow `sys_attachment` objects (must validate polite unauthenticated bulk download rate); FCC Form 499 (`apps.fcc.gov/cgb/form499/`) has **no bulk CSV or REST API** (only targeted HTML lookup on `499detail.cfm?FilerNum=...` for flagged entities).
- `[Verified Fact]` **Law-Firm Template False-Positive Trap:** Legitimate compliance counsel (CommLaw Group, Dialtone Compliance, RMD Watch) reuse templates across legitimate small VoIP clients. **Must calibrate strictly** to (a) unedited placeholders (`[Company Name]`, wrong entity name inside PDF), (b) PDF metadata/template clusters statistically enriched for FCC-removed/ITG-cited FRNs, and (c) **Phoenix Carrier links** matching active RMD filers via exact addresses, officers, phones, email domains, or PDF hashes to FRNs formally purged in `DA-25-737` and prior Enforcement Bureau orders.
