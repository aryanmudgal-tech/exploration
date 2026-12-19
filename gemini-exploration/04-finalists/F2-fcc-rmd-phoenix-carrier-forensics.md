# Finalist #3 (Ranked 3 of 5): FCC Robocall Mitigation Database "Phoenix Carrier" Graph & Filing-Mill Forensics

**Domain:** Telecom Public Safety & Financial Crime / Consumer Protection  
**Source Candidate:** `SF-14` (`E5`) — Hardened by Red-Team Audit 04  
**Weighted Rubric Score:** **8.48 / 10**

---

## 1. The Problem
Every voice service provider (VSP), gateway provider, and intermediate carrier routing telephone calls into the U.S. public switched telephone network (PSTN) must file a certification and a written **Robocall Mitigation Plan (RMP) PDF** in the FCC's **Robocall Mitigation Database (RMD)** under 47 CFR § 64.6305. `[Verified Fact]` When the FCC removes a bad-actor carrier from the RMD, all U.S. telecom networks are legally required to block its traffic within two business days—making RMD removal the government's "kill switch" against scam robocallers. Yet predatory VoIP operators exploit minimal upfront identity vetting to **"phoenix"**—shutting down a purged entity and rapidly re-registering under a new shell LLC and fresh FRN while uploading boilerplate, AI-generated, or copy-pasted RMP PDFs containing unedited placeholders (`[Company Name]`) and fake compliance promises.

**Concrete Example:** `[Verified Fact]` After a bipartisan coalition of **47 State Attorneys General** petitioned the FCC (WC Docket No. 24-213, Nov 2024) warning that the RMD was "plagued by egregiously deficient filings," the FCC Enforcement Bureau issued show-cause orders to **2,411 companies** (`DA-24-1235`, Dec 2024), permanently purged **1,203 providers** (`DA-25-737`, Aug 25, 2025), enacted **$10,000/day base forfeitures** (`FCC 24-135`), and kept running purge tranches throughout 2026 (`DA-26-282` in March; `DA-26-873` in August). Because the FCC cannot manually read ~9,000+ uploaded PDF plans or link newly registered shell LLCs back to purged carriers across corporate/contact graphs, `FCC 24-135` explicitly ordered the Wireline Competition Bureau to build a **third-party deficient-filing tip portal** asking outside researchers and stakeholders to help find bad filings.

## 2. Evidence
- `[Verified Fact]` **FCC Enforcement Bureau Final Removal Order `DA-25-737` (Aug 25, 2025):** Permanently removed 1,203 voice providers from the RMD for deficient filings/plans — https://docs.fcc.gov/public/attachments/DA-25-737A1.pdf
- `[Verified Fact]` **FCC Show Cause Order `DA-24-1235` (Dec 10, 2024):** Ordered 2,411 providers to cure RMD deficiencies — https://docs.fcc.gov/public/attachments/DA-24-1235A1.pdf
- `[Verified Fact]` **Ongoing 2026 FCC Enforcement Orders:** `DA-26-282` (Mar 24, 2026: https://docs.fcc.gov/public/attachments/DA-26-282A1.pdf) and `DA-26-873` (Aug 27, 2026: https://docs.fcc.gov/public/attachments/DA-26-873A1.pdf).
- `[Verified Fact]` **FCC Report and Order `FCC 24-135` (WC Docket No. 24-213):** Mandated annual March 1 recertification (starting 2026), $10,000 false-data base forfeitures, 10-day CORES update rules, MFA, and a **dedicated third-party deficient-filing reporting/tip portal**.
- `[Verified Fact]` **47 State Attorneys General Bipartisan Coalition Letter** (Nov 2024, via NAAG) & **EPIC / National Consumer Law Center (NCLC)** joint FCC petitions explicitly warning of "hollow shell companies" and "phoenixing" in the RMD.

## 3. Existing Workflow
`[Verified Fact]` Today, enforcement is slow, piecemeal, and heavily manual:
1. USTelecom's Industry Traceback Group (ITG) traces individual scam calls backwards hop-by-hop to gateway VoIP carriers—a reactive process that starts *after* millions of scam calls hit consumers.
2. FCC Enforcement Bureau attorneys run periodic manual sweeps over basic RMD metadata (missing recertifications, missing PDF attachments) and issue batch show-cause orders months later.
3. State AG Anti-Robocall Litigation Task Force investigators manually open individual RMD web pages, download individual RMP PDFs, look up FCC Form 499 HTML pages one carrier at a time, and cross-check entity addresses/officers by hand in spreadsheets.
4. Commercial carriers and CPaaS platforms (Twilio, Bandwidth, Telnyx) check binary RMD active/removed status via CSV or tools like `rmdlookup.com` to satisfy bare legal blocking duties—they do not perform corpus-wide PDF plagiarism forensics or cross-order phoenix graph detection.

## 4. The Bottleneck
`[Verified Fact]` Three structural data silos prevent systematic enforcement:
1. **Unstructured PDF isolation:** ~9,000+ Robocall Mitigation Plans sit as individual ServiceNow `sys_attachment` PDF binaries never cross-compared corpus-wide for unedited copy-paste placeholders, identical PDF metadata/author fingerprints, or statutory 47 CFR § 64.6305 omissions.
2. **Broken historical enforcement linkage:** The 1,203+ purged carriers from `DA-25-737` and prior orders sit inside static PDF appendices (`Appendix A`) rather than a structured blacklist joined continuously against newly active RMD entries and FCC Form 499 officer/address/DC-agent profiles.
3. **The "Law-Firm Template" classification trap (uncovered in Red-Team Audit 04):** Legitimate telecom compliance law firms (CommLaw Group, Dialtone Compliance, RMD Watch) sell template-based RMPs to hundreds of honest small VoIP providers—meaning naive text-similarity clustering fails unless statistically calibrated against enforcement history and unedited-placeholder anomalies.

## 5. The Proposed Product (Red-Team Hardened Design)
Build **PhoenixRMD**, an open-source **FCC RMD Entity-Resolution Graph & Enforcement-Calibrated PDF Forensics Engine** that strictly avoids commodity RMD status checking (already crowded by `rmdlookup.com`, `rmdwatch.com`, `projektargo.com`, `datarabbit.com`) and owns two unoccupied forensic niches:

1. **Historical Purge ↔ Active RMD "Phoenix Carrier" Entity Graph:**
   - Parses every FCC Enforcement Bureau removal/show-cause/cease-and-desist order PDF (`DA-25-737`, `DA-24-1235`, `DA-26-282`, `DA-26-873`, plus historical orders) into a structured **Purged Carrier Blacklist** (FRN, entity name, DBA, order ID, date).
   - Continuously diffs daily/weekly public RMD CSV snapshots and performs targeted lookups against FCC Form 499 detail pages (`499detail.cfm`) and CORES/contact metadata for newly registered or suspicious carriers—linking active RMD filers to purged entities via exact shared physical/virtual-office addresses, contact emails/domains, phone numbers, corporate officers/DC agents, or SHA-256/fuzzy-hashed RMP PDF artifacts.
2. **Enforcement-Calibrated RMP PDF Forensics & Statutory Checklist Auditor:**
   - Extracts text + raw PDF XMP metadata (`Author`, `Creator`, `Producer`, `CreationDate`, fonts, embedded images) across the RMD PDF corpus.
   - Runs **MinHash/SimHash + dense embedding clustering** paired with **two precision filters** that avoid falsely flagging legitimate law-firm templates:
     - **Filter A (Objective Structural Defects):** Unedited template placeholders (`[INSERT COMPANY NAME]`, `[DATE]`, leftover third-party carrier name inside the PDF contradicting the filing FRN!), blank/corrupt/1-paragraph "stub" PDFs, or missing mandatory 47 CFR § 64.6305 elements (missing 24-hour traceback contact, missing KYC/know-your-upstream procedures, contradictory STIR/SHAKEN attestation claims).
     - **Filter B (Enforcement-Enrichment Calibration):** Computes each PDF template/metadata cluster's **historical FCC removal/warning enrichment ratio** (Fisher's exact test)—separating benign law-firm templates (low removal rate, properly customized per client) from **shell "filing mills"** heavily enriched for previously purged FRNs.
3. **One-Click Evidence Packets:** Exports objective, citation-backed structural evidence bundles formatted directly for the **FCC `FCC 24-135` third-party deficient-filing reporting portal**, State AG investigators, and Tier-1 carrier KYC teams.

## 6. Target Users
- **FCC Enforcement Bureau & Wireline Competition Bureau (`FCC 24-135` tip portal reviewers):** Immediate triage feed of objectively deficient plans and potential unauthorized re-filers (who legally require joint WCB + EB consent to re-enter after removal!).
- **State Attorneys General Anti-Robocall Litigation Task Force (51 AGs):** Consumer-protection investigators building civil enforcement cases against shell gateway providers.
- **Consumer Advocacy & Telecom Watchdogs:** National Consumer Law Center (NCLC), Electronic Privacy Information Center (EPIC), USTelecom Industry Traceback Group (ITG).
- **Tier-1 / CPaaS Carrier KYC & Trust/Safety Teams:** Upstream compliance teams at Twilio, Bandwidth, Sinch, Telnyx, Lumen vetting high-risk wholesale VoIP interconnect applicants.
- **Tech & Consumer-Fraud Journalists:** *KrebsOnSecurity*, *Ars Technica*, *Wired*, *WSJ*, *ProPublica*.

## 7. Available Data (Verified Canonical Links & Honest Limitations)
- **FCC Robocall Mitigation Database Portal & Public CSV:** https://fccprod.servicenowservices.com/rmd (Welcome/Download: `https://fccprod.servicenowservices.com/rmd?id=rmd_welcome`; Listings: `.../?id=rmd_listings`). *Limitation:* Runs on ServiceNow with WAF/session validation; no static permanent CSV URL (requires polite automated session fetch or documented API retrieval).
- **FCC RMD Official Public Endpoint Documentation & Instructions:** https://www.fcc.gov/files/robocall-mitigation-database-api-documentation and https://www.fcc.gov/sites/default/files/rmd-instructions.pdf. *Limitation:* RMP PDFs are stored as ServiceNow `sys_attachment` binaries; unthrottled scraping triggers drops/403s (must use polite cached incremental fetching); a minority of plans include confidentiality redactions.
- **FCC Enforcement Bureau Removal/Warning Orders (EDOCS):** https://docs.fcc.gov/public/attachments/DA-25-737A1.pdf (`DA-24-1235`, `DA-26-282`, `DA-26-873`, etc.). *Limitation:* Tabular PDF appendices requiring clean PDF table extraction.
- **FCC Form 499 Filer Database:** https://apps.fcc.gov/cgb/form499/499search.cfm (`499detail.cfm?FilerNum=XXXXXX`). *Limitation:* **No bulk CSV or REST API** — strictly targeted HTML lookups for flagged/new RMD filers only.

## 8. Competitive Analysis (Full 7-Category Audit)
1. **Government:** FCC RMD portal + `FCC 24-135` tip portal + State AG Task Force (reactive manual sweeps; no automated public phoenix graph or PDF plagiarism engine).
2. **Commercial:** **TransNexus** (published early analyses of redacted/boilerplate RMPs; enterprise SIP software), Iconectiv, TNS, Somos, Numeracle, YouMail, Hiya, First Orion.
3. **Indie / Niche (Commodity Status-Checking Saturated):** **`rmdlookup.com`** ($0–$299/mo JSON API + removal/STI-PA cross-check), **`rmdwatch.com`** (free CSV recert checker + $99/yr alerts), **`projektargo.com`** (*RMD Autopilot*), **`datarabbit.com`** (*RMD Ready*), `dialtonecompliance.com`, **`rraptor.org`** (audio voice honeypot). **None runs corpus-wide RMP PDF clustering + cross-order Phoenix Carrier entity resolution.**
4. **OSS / GitHub:** Only tiny STIR/SHAKEN validation utilities (`stirshaken-gate`); zero RMD PDF forensic or phoenix-graph repos.
5. **Academic:** NC State (Bradley Reaves / Sathvik Prasad — `robocall.science`, *Jäger*, *SnorCall*) focuses on audio honeypots & SIP cryptographic traceback rather than corporate/document filing-mill forensics.
6. **Nonprofits:** NCLC & EPIC file FCC rulemaking petitions warning of shell/phoenix providers—allies/users, not competing software.
7. **Non-US / Multilingual:** Canada CRTC STIR/SHAKEN, UK Ofcom CLI/DNO, France ARCEP MAN, Germany BNetzA *Maßnahmentabelle*, Spain *Orden TDF/149/2025* & CNMC *Registro de Alias*, Australia ACMA, Singapore IMDA. **No foreign regulator publishes a 9,000+ open corpus of written carrier mitigation PDFs like the U.S. FCC RMD.**

## 9. Differentiation
- **Not a carrier status widget:** Concedes basic "is FRN active?" checks to `rmdlookup.com`/`rmdwatch.com` and focuses 100% on **adversarial document forensics and shell-reincarnation graph resolution**.
- **Enforcement-calibrated precision:** Uses statistical enforcement-enrichment calibration + objective placeholder/mismatch detectors to avoid falsely attacking honest law-firm clients.
- **Direct institutional drop-in:** Produces structured, verifiable evidence packets tailored directly to the FCC's new `FCC 24-135` third-party tip mechanism.

## 10. Technical Feasibility
- **Architecture:**
  - *Ingestion Worker (Python + Playwright/httpx polite rate-limiter):* Weekly RMD CSV snapshot + incremental ServiceNow `sys_attachment` RMP PDF sync (cached in S3/R2 by content SHA-256) + EDOCS Enforcement Order PDF table parser + targeted `499detail.cfm` enrichment strictly on flagged/linked carriers.
  - *Forensics & Graph Engine (Python + PyMuPDF/pdfplumber + datasketch MinHash + sentence-transformers + DuckDB/Neo4j/SQLite):* Extracts text, XMP metadata, placeholder regex hits, statutory rubric coverage, MinHash/embedding clusters, Fisher exact enforcement-enrichment scores, and connected-component entity graphs (`FRN ↔ Address ↔ Email Domain ↔ Phone ↔ Form 499 Officer ↔ PDF Hash`).
  - *Web App (Next.js + Cytoscape/Sigma graph viewer):* Public forensic explorer + one-click FCC tip-packet PDF/JSON export.
- **Solo Part-Time Timeline (~10–12 weeks, ~12–15 hrs/wk):**
  - Weeks 1–2: **Go/No-Go Spike** verifying polite unauthenticated retrieval of RMD CSV + 100 sample RMP PDFs + `DA-25-737` PDF parser.
  - Weeks 3–5: Full corpus ingestion/caching + text/XMP extraction + MinHash/embedding clustering + placeholder & statutory-omission detectors.
  - Weeks 6–8: Historical removal-order parser (`DA-25-737` + prior orders) + targeted Form 499 enrichment + Phoenix entity-resolution graph.
  - Weeks 9–12: Calibration/precision QA (manual review of top 50 flagged clusters to confirm <5% false-positive rate), web UI, and public investigative report.
- **Estimated Operating Costs:** **$15–$30/month** (small VPS + Cloudflare R2 for ~10–15 GB cached PDFs; local/batch embedding compute via open models like `bge-small` costs near-$0).

## 11. Adoption Strategy (First 5 Professional Users)
1. **NCLC (Margot Saunders) & EPIC telecom fraud advocates:** Share verified findings on active shell clusters/phoenix reincarnations directly supporting their FCC WC Docket 24-213 petitions.
2. **State AG Anti-Robocall Litigation Task Force (e.g., NC, OH, IN, AZ, TX AG consumer-protection leads):** Send 5 crisp, verified evidence packets of active RMD filings sharing exact attributes with `DA-25-737` purged carriers.
3. **NC State `robocall.science` (Prof. Bradley Reaves) & ZipDX (`rraptor.org`):** Offer cross-linking between their live scam-call SIP traceback hits and PhoenixRMD's corporate/PDF clusters.
4. **FCC Enforcement Bureau / WCB (`FCC 24-135` tip portal) & Investigative Tech Reporters (Brian Krebs, Jon Brodkin at Ars Technica):** Submit verified placeholder/phoenix packets and publish methodology simultaneously.

## 12. Public Demonstration
Publish an interactive forensic report: **"Inside the FCC's Robocall Database: How Purged Carriers and Copy-Pasted `[Company Name]` PDFs Still Slip Through U.S. Phone Gatekeepers"** — showcasing anonymized/public verbatim examples of unedited placeholder PDFs, exact duplicate PDF-hash networks, and interactive anonymized/public entity graphs linking `DA-25-737` purged FRNs to active filings. Guaranteed Hacker News #1, Reddit `r/technology` / `r/netsec`, *KrebsOnSecurity*, and *Ars Technica* pickup.

## 13. Impact Measurement
- **Enforcement Outcomes:** Number of submitted `FCC 24-135` deficiency tips resulting in FCC show-cause letters, cures, or permanent RMD removals within 6–12 months.
- **Precision & Auditability:** Human-verified precision rate ($\ge 95\%$) on flagged placeholder defects and exact-identifier phoenix matches; zero retractions or false accusations against compliant law-firm templates.

## 14. Failure Conditions
1. **ServiceNow WAF blocks automated RMP PDF retrieval:** If FCC locks `sys_attachment` binaries behind interactive CAPTCHA/login, corpus-wide PDF clustering stalls. *(Must validate in a 2-hour Day-1 spike!)*
2. **FCC's 2026 annual March 1 recertification + deferred $100 fee cleans out the worst junk organically:** If the 2026–2027 purge wave eliminates most placeholder/mill filings, the problem shrinks faster than expected (good for society, reduces tool urgency).
3. **Law-firm template false positives spark legal pushback:** Flagging legitimate small VoIP providers using standard compliance-attorney templates would destroy credibility and invite cease-and-desist threats. *(Mitigated by strict Filter A/B calibration and strictly factual reporting of public FCC filings.)*
