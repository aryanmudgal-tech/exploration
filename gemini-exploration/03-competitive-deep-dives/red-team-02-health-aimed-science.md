# Adversarial Red-Team Audit 02: SF-04, SF-05, SF-06, SF-07

**Scope:** Full 7-category competitive analysis (Gov, Commercial, OSS, Academic, Indie, Nonprofit, Non-US/Multilingual) + hard legal, data, and methodological kill-tests.

| ID | Candidate | Verdict | Primary Kill / Survival Reason |
| :--- | :--- | :---: | :--- |
| **SF-04** | Medicare Advantage & Medicaid "Ghost Networks" (FHIR Plan-Net Billing Audit) | **KILL** | Catastrophic false-positive bias (40–65%+ for behavioral health: only ~33% of psychiatrists bill Part B FFS; zero public MA encounters; LPCs/LMFTs only joined Jan 2024 + 18-mo lag; Medicaid T-MSIS scrubs `<12/mo` claims/patients); defamation liability; CMS already launched `directory.cms.gov` (NPD) while `ainpi.dev` & `payerlantern.org` already audit endpoints. |
| **SF-05** | Nursing Home Financial Tunneling (`CMS 1124(c) ADPs` ↔ `HCRIS A-8-1`) | **SURVIVE (Narrowed/Conditional)** | **Core data premise broken:** CMS **indefinitely suspended** the Section 1124(c) off-cycle SNF revalidation deadline on Dec 11, 2025, leaving ADP/PE/REIT disclosures ~50% incomplete. **Survives** if pivoted to the first open-source SNF HCRIS `CMS-2540-10` Worksheet A-8-1 + PECOS + PBJ staffing pipeline (Gandhi & Olenski never released code; all HCRIS 2540-10 tools are paywalled), exposing the ~50% suspended ADP non-compliance gap itself as a finding. |
| **SF-06** | FDA-Cleared AI/ML Medical Devices (510(k) Predicates & MAUDE) | **KILL** | Total red ocean across every feature (`predicates.app` + `DeepPredicate` + FDA-contracted **ECRI** + `ACR AI Central` + `CHAI` + `Basil Systems` + `DeviceEvents.com` + `dbmaude.com` + `Keenr AI` + `Nexorx` + `healthai.directory` + `healthairegister.com`), plus 30–50%+ missing `pma_pmn_number` in MAUDE and zero usage denominators. |
| **SF-07** | "Zombie Trials" — Meta-Analysis Fragility Recalculator & INSPECT-SR Workbench | **SURVIVE (Narrowed/Conditional)** | Strong open-source whitespace (*BMJ* INSPECT-SR Sept 2026 is manual; VITALITY April 2025 was one-off; PPS *Feet of Clay* stops at binary citation flags without recalculating pooled effects). **Must drop** error-prone autonomous PNG forest-plot scraping (30–60% exact match) and pivot to validated PMC OA XML tables + reviewer RevMan/CSV uploads + strictly deterministic zero-hallucination INSPECT-SR triage flags. |

---

## SF-04: Medicare Advantage & Medicaid "Ghost Networks" — **KILLED**

### 7-Category Competitive Landscape
1. **Gov:** **CMS National Provider Directory (`directory.cms.gov`)** is LIVE with FHIR R4 APIs & `.ndjson.zst` bulk exports; CMS-4208-F2 Medicare Plan Finder milestones; ONC Lantern; HHS OIG & Senate Finance secret-shopper audits.
2. **Commercial:** Quest Analytics / BetterDoctor, Ribbon Health, Ideon, **Defacto Health (acquired by H1)** (monitors CMS-0057-F / Plan-Net API compliance), Availity, Turquoise Health.
3. **OSS / Indie:** HL7 Da Vinci Plan-Net RI; **`ainpi.dev`** (public audit of CMS NPD); **`payerlantern.org`** (payer FHIR API compliance telemetry).
4. **Academic:** Jane Zhu (OHSU), Susan Busch (Yale), Simon Haeder (Texas A&M).
5. **Nonprofits / Media:** ProPublica, NYT/WSJ, KFF, federal class-action suits (EmblemHealth, Centene/Ambetter).
6. **Non-US / Multilingual:** Germany KBV *Arztsuche* & *116117 Terminservicestelle* (*Geisterpraxen*); France ANS *Annuaire Santé FHIR R4*; UK NHS Service Search API.

### Fatal Technical / Methodological Kill-Tests
- `[Verified Fact]` **Catastrophic Behavioral-Health False-Positive Bias:** Only ~33% of active psychiatrists bill Traditional Medicare Part B FFS (8.1% formal opt-outs); LPCs/LMFTs only gained Medicare eligibility Jan 1, 2024 with 12–18 month PUF lag; MA encounters are non-public; Part D cannot see non-prescribing therapists.
- `[Verified Fact]` **Medicaid T-MSIS Suppression Kills Solo Therapists:** Public `Medicaid Provider Spending by HCPCS` suppresses every cell with `<12 claim lines` OR `<12 unique beneficiaries` per Billing NPI × Servicing NPI × HCPCS × Month — systematically erasing solo/rural therapists (absence ≠ zero utilization per KFF/Milliman).
- `[Verified Fact]` **Defamation Hazard:** Labeling living clinicians/plans as "ghosts" with 40–65%+ false-positive rates is scientifically invalid and legally indefensible.

---

## SF-05: Nursing Home Related-Party Financial Tunneling — **SURVIVE (Narrowed/Conditional)**

### 7-Category Competitive Landscape
1. **Gov:** CMS Care Compare, `data.cms.gov` (`Skilled Nursing Facility All Owners` + quarterly raw HCRIS `CMS-2540-10` flat files).
2. **Commercial:** `CostReportData.com`, Health Financial Systems (HFS), `LTC-Analytics.com`, `SNFData.com`, **`SNF-Insights.ai`** (PECOS + cost reports behind paywalls), Definitive Healthcare, LevinPro LTC / NIC.
3. **OSS / GitHub:** NBER HCRIS extracts; `imccart/HCRIS`, `asacarny/hospital-cost-reports`, `klocey/HCRIS-databuilder` — almost all target *hospital* `CMS-2552-10`, **not** SNF `CMS-2540-10` Worksheet A-8-1 + PECOS ownership graphs.
4. **Academic:** **Ashvin Gandhi (UCLA) & Andrew Olenski (Lehigh), *"Tunneling and Hidden Profits in Health Care"* (NBER WP 32258)** — **NO public GitHub replication code or open dataset released.**
5. **Nonprofits / Media:** ProPublica *Nursing Home Inspect* (deficiencies & affiliated-entity ownership, NOT HCRIS A-8-1 tunneling), LTCCC, PESP.
6. **Non-US / Multilingual:** UK CHPI (*Plugging the Leaks*) & CQC; France post-Orpea CNSA analytical accounting; Germany *Transparenzregister* gaps (Finanzwende Recherche); Canada CIHI; Australia My Aged Care financial transparency.

### Kill-Test Findings & Mandatory Reframing
- `[Verified Fact]` **CMS Indefinite Suspension (Dec 11, 2025):** CMS indefinitely suspended the Jan 1, 2026 Section 1124(c) off-cycle SNF revalidation deadline (*MLN Connects*), leaving ADP/PE/REIT fields ~50% incomplete and selection-biased (barely over half transitioned per Senate inquiries).
- `[Verified Fact]` **Viable Open-Source Reframing:** Do NOT assume complete 1124(c) ADP coverage. Build the first open-source, reproducible Python/DuckDB pipeline joining **100% nationwide HCRIS `CMS-2540-10` Worksheet A-8-1** (sworn related-party outflows & allowable-cost adjustments) + **legacy PECOS ownership** + **CMS PBJ staffing / Care Compare deficiencies**, and explicitly measure the **~50% Section 1124(c) non-disclosure gap** among high-related-party-outflow facilities as an empirical policy audit.

---

## SF-06: FDA-Cleared AI/ML Medical Devices — **KILLED**

### 7-Category Competitive Landscape (Total Red Ocean)
1. **Gov:** FDA AI/ML List, openFDA, PCCP guidance, **AND FDA CDRH awarded ECRI a major contract** to build a real-world post-market performance monitoring system + public dashboard for 1,600+ FDA-authorized AI medical devices across a U.S. hospital network.
2. **Commercial:** **Basil Systems**, **DeviceEvents.com**, **Redica Systems**, **Keenr AI** & **Nexorx** (vector-search 510(k) predicate finders + MAUDE/recall lineage), Complizen, Innolitics.
3. **OSS / GitHub:** Stanford `ericwu09/medical-ai-evaluation` (`ericwu09.github.io/medical-ai-evaluation`); multiple openFDA/510(k) NetworkX predicate scrapers.
4. **Academic (Direct Concept Clones!):** **`predicates.app` (Imperial College London)** ALREADY maps interactive recursive 510(k) predicate networks for thousands of AI/ML devices; **`DeepPredicate` (UMN + JHU)** ALREADY predicts recall contagion from predicate graphs; **ACR Data Science Institute `AI Central`** (`aicentral.acrdsi.org`, covering ~71–76% of all FDA AI devices + Transparent-AI + Assess-AI + ARCH-AI); Lee/Dai *JAMA Health Forum* 2025; Muehlematter/Vokinger *Lancet Digital Health*.
5. **Nonprofits / Indie:** **CHAI** (Applied Model Card Registry + HL7 FHIR AI Transparency IG); ECRI; **`dbmaude.com`** (LLM MAUDE search); `ClinStacks`; `fdatracker.ai`.
6. **Non-US / Multilingual:** **`healthai.directory`**, **`healthairegister.com`**, EU EUDAMED, UK MHRA AI Airlock, Germany BfArM DiGA, Japan PMDA AI SaMD & IDATEN, France HAS.

### Fatal Technical Kill-Tests
- `[Verified Fact]` 510(k) Statements (21 CFR 807.93) omit public summary PDFs entirely, and validation metrics are routinely missing from published summaries.
- `[Verified Fact]` openFDA MAUDE `pma_pmn_number` is blank/null in 30–50%+ of records, brand-name fuzzy matching fails on PACS/OEM white-labeling, and MAUDE lacks deployment denominators (making failure rates uncomputable).

---

## SF-07: "Zombie Trials" — Meta-Analysis Fragility Recalculator & INSPECT-SR Workbench — **SURVIVE (Narrowed/Conditional)**

### 7-Category Competitive Landscape
1. **Gov / HTA / Consortia:** **Cochrane + Univ. of Manchester `INSPECT-SR`** (*BMJ* Sept 2026, `BMJ 2026;394:e100611`, `inspect-sr.com`) — standardized **manual** 21-check trustworthiness framework (templates only, no automated recalculation).
2. **Commercial / Review SaaS:** STM Integrity Hub + Clear Skies `Papermill Alarm` (publisher-only B2B); Covidence, Rayyan, RevMan, Nested Knowledge, Scite, Otto-SR. *(Watch-out: UCL EPPI-Centre & Laser AI are piloting `INSPECT-AI` text-screening modules.)*
3. **OSS / GitHub:** `{scrutiny}` R package (`lhdjung/scrutiny` — GRIM/GRIMMER/DEBIT), `statcheck`, `RobotReviewer`. **Zero open-source end-to-end meta-analysis retraction recalculator + deterministic INSPECT-SR pre-screening workbench exists.**
4. **Academic:** **VITALITY Study I (*BMJ* April 2025)** was a one-off retrospective study (1,330 retracted trials → 847 reviews → 3,902 meta-analyses: 16.0% significance flips, 8.4% direction reversals, 157 clinical guidelines affected); Oxford **RetractoBot** notifies citing authors without recalculating pooled effects.
5. **Nonprofits / Indie:** Retraction Watch + Crossref, OpenAlex, PubPeer; IRIT Toulouse **Problematic Paper Screener (`Feet of Clay`)** stops at binary citation/tortured-phrase flagging without extracting trial arm data or recalculating meta-analyses.
6. **Non-US / Multilingual:** France IRIT PPS & CNRS Episciences; UK Manchester (`INSPECT-SR`), UCL (`INSPECT-AI`), Oxford (`RetractoBot`); Germany IQWiG / Cochrane Germany; China ChiCTR checks.

### Kill-Test Findings & Mandatory Reframing
- `[Verified Fact]` **Paywall & Raster-PNG Traps:** Only a small subset of Wiley's Cochrane Database of Systematic Reviews, *NEJM*, *Lancet*, *JAMA*, and *Annals* sit in the text-minable PMC OA Subset; and Vision-LLMs achieve only **30–60% exact-match numerical accuracy** on raster PNG forest plots (risking silent wrong clinical numbers!).
- `[Verified Fact]` **Metascience Backlash Against "Vibe-Coded Fraud AI":** Leading forensic metascientists (Lukas Jung, Jamie Cummins) warn against opaque AI misconduct classifiers accusing authors of fraud.
- **Surviving Narrowed Design:** Drop autonomous PNG scraping. Anchor on **(a) reviewer/committee-uploaded RevMan `.rm5` / CSV / structured extraction tables** (legally unlocking paywalled Cochrane/*Lancet*/*NEJM*/*JAMA* reviews!) + **(b) strictly validated PMC OA JATS XML numeric tables**, paired with **zero-hallucination deterministic INSPECT-SR triage checks** (Crossref/Retraction Watch/PubPeer/OpenAlex, ClinicalTrials.gov v2 enrollment/date/outcome-switch diffs, GRIM/GRIMMER/DEBIT/`statcheck`/Carlisle baseline p-value uniformity) + exact DerSimonian-Laird / REML leave-one-out meta-analytic fragility recalculation.
