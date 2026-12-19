# Adversarial Red-Team Audit 01: SF-01, SF-02, SF-03

**Scope:** Full 7-category competitive analysis (Gov, Commercial, OSS, Academic, Indie, Nonprofit, Non-US/Multilingual) + hard legal, data, and methodological kill-tests.

| ID | Candidate | Verdict | Primary Kill / Survival Reason |
| :--- | :--- | :---: | :--- |
| **SF-01** | Federal Grant Single Audit & Subaward Reconciliation | **KILL** | Directly preempted by `singleauditpipeline.com` (exact 3-way FAC↔USAspending↔990 pipeline) + HHS AERO + `datarepublican.com`; obligations-vs-expenditures & missing FSRS subawards mathematically break non-filer detection. |
| **SF-02** | SEC Form ADV ERA & Form D Forensics | **SURVIVE (Narrowed/Conditional)** | Naive "non-PCAOB = phantom" premise **KILLED** (ERAs exempt from Rule 206(4)-2; Oct 1, 2026 SEC proposal; CPAverify has no bulk API; Form AP excludes private-fund PCAOB firms). **Narrowed** to ERA template-clone rings, shared vacant/virtual addresses, explicit `PCAOB=Yes` ID contradictions (vs. RASR), and Form ADV↔Form D (`021-`) links: zero OSS rivals against live $167M+ 2026 SEC scam wave. |
| **SF-03** | AI Regulatory Astroturfing on Regulations.gov | **KILL** | Directly preempted by `ComtIQ`, OSS `judgelord/rulemaking`, `Docket Wrench`, and UK Gov OSS `i-dot-ai/consult`; GSA disabled the Regulations.gov POST API on Aug 8, 2025; text-only detection without IPs/email headers cannot separate astroturfing from legitimate NGO AI-assisted grassroots campaigns (severe defamation risk). |

---

## SF-01: Federal Grant Single Audit Reconciliation (`FAC` ↔ `USAspending` ↔ `IRS 990`) — **KILLED**

### 7-Category Competitive Landscape
1. **Government:** **HHS AERO** (Audit Enforcement & Risk Oversight) already deploys AI continuously across 5+ years of Single Audits in all 50 states; GSA built `api.fac.gov`, 18F/10x *Distiller*, and SAFR; PRAC & GAO run post-payment reconciliations.
2. **Commercial (Direct Kill-Shot):** **`singleauditpipeline.com`** (Michael Sobel) ALREADY ingests FAC bulk CSV + USAspending prime/subawards + IRS Form 990 TEOS XML + state registries, detects first-time $1M+ awardees lacking FAC filings, and published a free 50-state Form 990 Part XII Line 3a vs. FAC study (~10.8% discrepancy rate). Enterprise SaaS: AmpliFund, eCivis (Euna), Deltek, GrantVantage, CaseWorthy, Thompson Grants, Cause IQ.
3. **OSS:** `GSA-TTS/FAC`, `GSA-TTS/fac-api-examples`, `govwiki/SingleAuditRepo`, Urban Institute `nccsdata`.
4. **Academic:** Cuneo, Leder-Luis & Vannutelli (NBER WP 30975); *Yale Journal on Regulation*.
5. **Indie / DOGE-Era:** **`datarepublican.com`** (Jennica Pounds) already dominates public `990 ↔ USAspending` grant tracing.
6. **Nonprofit:** ProPublica Nonprofit Explorer, GivingTuesday 990 Data Lake, Urban Institute NCCS, Candid, OpenTheBooks, POGO.
7. **Non-US / Multilingual:** EU Financial Transparency System (FTS); UK 360Giving & GrantNav; Brazil Portal da Transparência/CGU; Spain BDNS; France *Cour des Comptes* / statutory *Commissaire aux comptes* (€153K trigger); Germany *Zuwendungsdatenbank* / *Förderdatenbank* / *Rechnungshöfe*.

### Fatal Technical / Legal Kill-Tests
- `[Verified Fact]` **Threshold & Accrual Mismatch:** Single Audits trigger on annual federal awards *expended* (SEFA accrual), NOT obligations; OMB raised the threshold from $750K to $1M for FYs beginning on/after Oct 1, 2024 (creating staggered audit windows across recipient FY calendars).
- `[Verified Fact]` **Broken Outlays & Missing Subawards:** USAspending `File C` outlays are frequently null/negative (deobligations) and cash-basis; pass-through subawards have zero outlays on USAspending and massive FSRS underreporting (GAO-25-107315, GAO-26-109034, GAO-27-108450).
- `[Verified Fact]` **IRS 990 Part VIII Line 1e** lumps federal + state + local grants together and excludes municipalities/counties/tribes/public universities.

---

## SF-02: SEC Exempt Reporting Advisers (Form ADV ERA) & Reg D Form D Forensics — **SURVIVE (Narrowed/Conditional)**

### 7-Category Competitive Landscape
1. **Government:** SEC IAPD (`https://adviserinfo.sec.gov/adv`), FINRA BrokerCheck, Investor.gov. Reactive post-loss enforcement only—evidenced by **Aug 2026** (38 fake CO ERAs), **Oct 2026** ($130M "BG Wealth Sharing"), and **Nov 2026** ($37M CO crypto ring, 8 entities using ERA Form ADV + Form D).
2. **Commercial (Enterprise Paywalled):** **DiligenceVault** (explicitly runs institutional ODD checks for shared phones, fake service providers, overlapping signatories), Dasseti, FINTRX, PitchBook, Preqin, BrightQuery, Smartria, Comply, Altss, `sec-api.io`. None is public/open for retail victims, journalists, or state regulators.
3. **OSS:** Raw parsers only (`jared1776/advisor_data_extractor`, `taransamarth/sec-form-adv`, `ethanfinkel/SEC_Form_D_Evidence`, `ruralinnovation/formd-interactive-map`, `dgunning/edgartools`). **Zero open-source ERA clone-ring or self-contradiction detectors.**
4. **Academic:** Colleen Honigsberg (Columbia/Stanford), Dimmock & Gerken (Form ADV fraud prediction), Bollen & Pool, Shivaram Rajgopal (static papers, no live tools).
5. **Indie & 6. Nonprofit:** WhaleWisdom / ADVratings (standard RIA/13F lookup, not ERA scam forensics); static investor alerts.
7. **Non-US / Multilingual:** UK FCA Warning List, EU ESMA Registers, Germany BaFin *Warnmeldungen*, France AMF *Listes Noires*, Spain CNMV *Chiringuitos Financieros* — all reactive post-facto blacklists, not proactive filing-graph forensics.

### Kill-Test Findings & Mandatory Scope Narrowing
- `[Verified Fact]` **Naive Phantom-Auditor Rule KILLED:** ERAs are legally exempt from Rule 206(4)-2 (Custody Rule); on Oct 1, 2026 the SEC proposed removing PCAOB mandates even from RIAs; NASBA's `CPAverify.org` has NO public API or bulk export; and PCAOB's `FirmFilings.zip` (Form AP) only lists public-issuer auditors (omitting legitimate private-fund PCAOB firms listed only in **RASR** at `rasr.pcaobus.org`).
- `[Verified Fact]` **Surviving High-Precision Scope:** Focus strictly on (1) **ERA template-clone rings** (identical boilerplate ownership/AUM/address/burst state filings across "unrelated" advisers), (2) **explicit self-contradictions** (filers checking `PCAOB-registered = Yes` while supplying invalid/nonexistent PCAOB IDs verified against full RASR/Inspection directories), and (3) **Form ADV ↔ Form D (`021-xxxxx`)** cross-filing & Related Person/address clustering.
- **Pre-Build Gate:** Must inspect live 2025–2026 `IA_FIRM_SEC_Feed` XML from `https://adviserinfo.sec.gov/adv` (legacy `sec.gov/foia/docs/invafoia.htm` ended pre-2025!) to confirm full Schedule D Section 7.B.(1) Question 23 fields are intact and un-truncated.

---

## SF-03: AI-Powered Regulatory Astroturfing & Semantic Campaign Forensics — **KILLED**

### 7-Category Competitive Landscape
1. **Government:** Congress H.R. 9643 (*Comment Integrity & Management Act*); ACUS Rec 2021-1; federal BigBird/SBERT semantic deduplication pilots; **GSA disabled the Regulations.gov POST API on Aug 8, 2025**.
2. **Commercial (Direct Kill-Shot):** **`ComtIQ` (`comtiq.com`)** ALREADY separates mass-form campaigns from substantive comments and unmasks organizational backers/coalitions on Regulations.gov. Also Statt, FiscalNote PolicyNote, Quorum Quincy, Polimorphic, CiviClick, Speak4.
3. **OSS:** **`judgelord/rulemaking`** (Devin Judge-Lord — mass-comment campaign & lobbying coalition pipeline!), `libgober/regdata`, `regulatorystudies/regulatory_data_repository` (OIRA EO 12866 XML), `Lobbying-DisclosuRe/lobbyr` (Senate LDA), Moravian `mirrulations`, **UK Gov `i-dot-ai/consult`** (open-source LLM public consultation analyzer!).
4. **Academic:** Devin Judge-Lord, Steve Balla (GW), Brian Feinstein (Wharton), Stanford RegLab (Daniel Ho/Max Kagan), Sarah Kreps & Douglas Kriner (Cornell), NYU Institute for Policy Integrity.
5. **Indie & 6. Nonprofit:** Sunlight Foundation / Cornell LII `Docket Wrench`, Brookings Reg Tracker, Public Citizen, Demand Progress.
7. **Non-US / Multilingual:** UK i.AI `Consult`; EU "Have Your Say" + LobbyFacts + Corporate Europe Observatory; Taiwan vTaiwan & Polis; France *Grand Débat National* NLP; Brazil *Participa + Brasil* / e-Democracia; Spain Decidim; Germany *Beteiligungsportale*.

### Fatal Technical / Legal Kill-Tests
- `[Verified Fact]` **POST API Shutdown (Aug 8, 2025):** Disrupted automated federal comment pipelines and pushed real-world AI astroturfing onto fragmented state/local air & utility boards (outside `s3://mirrulations`).
- `[Verified Fact]` **No Public Attribution Metadata (Fatal Defamation Hazard):** Regulations.gov strips IP addresses, emails, and User-Agents. Text-only clustering/AI detectors cannot reliably separate deceptive corporate astroturfing from legitimate grassroots NGO campaigns (Sierra Club, NRA, EFF) where real citizens use AI writing assistants—risking high-profile false accusations.
