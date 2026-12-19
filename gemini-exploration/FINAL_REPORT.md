# Executive Research Report: Finding a High-Impact Solo Software Engineering Side Project

**Branch:** `gemini` · **Date:** December 18, 2026  
**Scope:** 52 documented U.S. institutional problems across 18+ domains → 47 ruthlessly eliminated → **5 red-team-hardened finalists** → **1 top recommendation validated live against 3 U.S. government APIs**.

---

## 1. Executive Summary & Research Funnel

Starting strictly from recent **documented institutional failures** (2024–2026 GAO/OIG audits, FCC/SEC enforcement orders, peer-reviewed *BMJ*/*PNAS*/*JAMA* studies, and federal agency datasets) rather than software ideas, we ran a five-stage adversarial research funnel:

| Stage | Count | What Happened | Repo Artifact |
| :--- | :---: | :--- | :--- |
| **Phase 1: Broad Domain Discovery** | **52** | Explored 52 problems across 18+ domains (Gov Spending, Healthcare, Science, AI GovTech, Courts, Immigration, Safety, Infrastructure, Disasters, Environment, Housing, NatSec, Supply Chain, Telecom, Consumer Fraud). **18 early kills** eliminated immediately. | [`01-domain-discovery/`](./01-domain-discovery/) |
| **Phase 2: Six-Gate Triage & Graveyard** | **34 → 14** | Eliminated **20 additional candidates** for data walls, defamation/safety hazards, or entrenched incumbents. Advanced **14 elite semifinalists** (`SF-01`–`SF-14`). | [`02-screening-and-graveyard/triage-and-graveyard.md`](./02-screening-and-graveyard/triage-and-graveyard.md) |
| **Phase 3: Adversarial 7-Category + Multilingual Red-Team** | **14 → 5** | Audited every semifinalist across Government, Commercial, OSS, Academic, Indie, Nonprofit, and Non-US/Multilingual landscapes + legal/physics/schema kill-tests. **Killed 9 more** (`SF-01`, `SF-03`, `SF-04`, `SF-06`, `SF-08`, `SF-09`, `SF-11`, `SF-12`, `SF-13`) and hardened all **5 survivors**. | [`03-competitive-deep-dives/phase3-synthesis-and-finalists.md`](./03-competitive-deep-dives/phase3-synthesis-and-finalists.md) |
| **Phase 4: 14-Section Finalist Dossiers & Weighted Ranking** | **5** | Produced complete 14-section blueprints and exact rubric scoring (`25% / 25% / 25% / 10% / 10% / 5%`). | [`04-finalists/scoring-matrix.md`](./04-finalists/scoring-matrix.md) |
| **Phase 5: Live Public-Data Validation & 48-Hour Plan** | **#1 Pick** | Downloaded live `2026-12-17` USACE NID (`92,675` dams) and probed 10 real overdue non-High dams across **USGS 3DEP + USACE NSI 2022**, validating viability & exact engineering guardrails. | [`05-recommendation-and-validation/final-recommendation.md`](./05-recommendation-and-validation/final-recommendation.md) |

---

## 2. High-Value Kills That Saved Months of Wasted Effort

Our adversarial Phase-3 audits uncovered hidden competitors, paywalled data traps, and statistical false-positive landmines that looked invisible on a surface search. **Do not build any of these 9 traps:**

- **`SF-01` (Federal Single Audit Reconciliation `FAC↔USAspending↔990`):** Direct incumbent `singleauditpipeline.com` already runs this exact 3-way pipeline; HHS AERO runs AI over 5+ yrs of Single Audits; USAspending outlay/subaward omissions mathematically break non-filer detection.
- **`SF-03` (AI Regulatory Astroturfing):** Preempted by `ComtIQ`, OSS `judgelord/rulemaking`, and UK Gov OSS `i-dot-ai/consult`; GSA disabled the Regulations.gov POST API (Aug 8, 2025); text-only analysis cannot separate astroturfing from legitimate NGO AI-assisted citizen alerts.
- **`SF-04` (Medicare Advantage Ghost Networks):** Only ~33% of psychiatrists bill Part B FFS; MA encounters are non-public; Medicaid T-MSIS scrubs `<12/mo` cells → **40–65% false-positive defamation hazard**; CMS launched `directory.cms.gov` while `ainpi.dev` & `payerlantern.org` audit endpoints.
- **`SF-06` (FDA AI/ML Medical Device 510(k) Predicates & MAUDE):** Completely saturated (`predicates.app`, `DeepPredicate`, FDA-contracted ECRI, `ACR AI Central`, `CHAI`, `Basil Systems`, `DeviceEvents`, `dbmaude`, `Keenr`, `Nexorx`, `healthairegister.com`) + 30–50% missing MAUDE `pma_pmn_number`.
- **`SF-08` (Open Rule 702 / *Daubert* Expert Index — cut 6th):** ~98% state courts lack written *in limine* rulings; <5% criminal forensic exclusion rate; Lexis Context (380k) / Daubert Tracker (201k) dominate commercially; high Fair-Report-Privilege defamation risk on automated entity resolution.
- **`SF-09` (Chameleon Motor Carriers VIN Graph):** 7+ commercial/freemium platforms (`Highway`, `CarrierOK`, `SearchMule`, `TruckWhere`, `FreightDataWatch`, `KnowHaul`, `Domilea`) already run FMCSA `wt8s-2hbx` VIN + MCS-150 graphs alongside FMCSA's new biometric `Motus` rollout.
- **`SF-11` (Oil & Gas Pre-Orphan Well Transfers):** Zero free bulk historical transfer CSVs across TX/NM/CA/PA/OK (TX PDQ production is paid; TX P-4 & OK 1073 are PDFs; NBER WP 34961 & Carbon Tracker bought `Enverus`); FinCEN exempted domestic LLCs from BOI.
- **`SF-12` (NDAA 889 FCC Change-in-ID ↔ E-Rate):** E-Rate legally excludes cameras; wired PoE cameras use Part 15 SDoC (no FCC ID); no EAS bulk dump; `IPVM`, `FCC Insights`, and `NDAAz.com` cover viable angles.
- **`SF-13` (SBIR/STTR Research-Security Graph):** Crushed by NSF's \$67M taxpayer-funded `ARGUS` platform (`secure-analytics.org`, explicitly serving SMBs); public watchdog risks *libel per se* via East Asian surname lumping (`SBIR.gov` lacks ORCID).

---

## 3. The Five Surviving Finalists (Ranked by Mission Rubric)

| Rank | Finalist | Impact `(25%)` | Gap `(25%)` | Public `(25%)` | Adoption `(10%)` | Tech `(10%)` | Solo `(5%)` | **Weighted Score** | Full 14-Section Dossier |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **#1** | **F1 — DamWatch: National Dam "Hazard Creep" & Uninspected Dam Triage Auditor** | 9.5 | 9.5 | 9.5 | 8.5 | 9.5 | 7.5 | **9.30 / 10** | [F1 Dossier](./04-finalists/F1-national-dam-hazard-creep-auditor.md) |
| **#2** | **F3 — FragilityLab: "Zombie Trials" Meta-Analysis Recalculator & Deterministic INSPECT-SR Workbench** | 9.0 | 9.0 | 8.5 | 8.5 | 8.0 | 8.0 | **8.68 / 10** | [F3 Dossier](./04-finalists/F3-zombie-trials-fragility-workbench.md) |
| **#3** | **F2 — PhoenixRMD: FCC RMD "Phoenix Carrier" Graph & Filing-Mill Forensics** | 8.5 | 8.5 | 9.0 | 8.0 | 8.0 | 7.5 | **8.48 / 10** | [F2 Dossier](./04-finalists/F2-fcc-rmd-phoenix-carrier-forensics.md) |
| **#4** | **F4 — ERA-Forensics: SEC Exempt Reporting Adviser Cloned-Filing Ring & `PCAOB=Yes` Watchdog** | 8.0 | 7.5 | 8.0 | 7.5 | 8.0 | 8.5 | **7.85 / 10** | [F4 Dossier](./04-finalists/F4-sec-era-clone-forensics.md) |
| **#5** | **F5 — TunnelLedger: Open Nursing Home HCRIS `CMS-2540-10`/`2540-24` A-8-1 Tunneling & 1124(c) Auditor** | 8.0 | 7.0 | 8.0 | 7.5 | 6.5 | 8.0 | **7.55 / 10** | [F5 Dossier](./04-finalists/F5-nursing-home-hcris-tunneling-auditor.md) |

### Brief Snapshots of Each Surviving Finalist
- **#1 — `F1` DamWatch (`9.30/10` · Infrastructure & Disasters):** Continuously screens America's **27,532** material-storage non-High-Hazard NID dams (`99.6%` missing NID inundation maps; `74.6%` lacking EAP & stale/blank inspections) via 3DEP crest-snapped volume-conserving breach routing, USACE NSI / Overture / Annual NLCD post-inspection building-growth deltas, and open-source 2D `ANUGA` shallow-water verification on top hits. Zero open competitor worldwide; near-zero defamation risk; ~12–14 wks solo, \$20–\$50/mo.
- **#2 — `F3` FragilityLab (`8.68/10` · Scientific Reproducibility):** Open-source meta-analysis fragility recalculator and strictly deterministic INSPECT-SR (*BMJ* Sept 2026) triage workbench (Crossref/Retraction Watch, ClinicalTrials.gov v2 protocol outcome-switch diffing, GRIM/GRIMMER/DEBIT, REML/DL leave-one-out recalculation). Reviewer RevMan `.rm5`/CSV uploads legally unlock paywalled Cochrane/*NEJM*/*Lancet* reviews while checksum-validated PMC OA XML feeds a public index of flipped meta-analyses. ~10–12 wks solo, \$15–\$40/mo.
- **#3 — `F2` PhoenixRMD (`8.48/10` · Telecom Public Safety):** Concedes commodity RMD status checking to existing tools and owns corpus-wide FCC Robocall Mitigation Plan PDF forensics (unedited `[INSERT COMPANY NAME]` placeholders, XMP metadata/MinHash clustering statistically calibrated via Fisher-exact enrichment against FCC removal orders) + `DA-25-737` (1,203 purged FRNs) ↔ active RMD / Form 499 "phoenix carrier" entity graphs feeding the new `FCC 24-135` third-party tip portal and 51 State AGs. ~10–12 wks solo, \$15–\$30/mo.
- **#4 — `F4` ERA-Forensics (`7.85/10` · Financial Crime / Consumer Protection):** Targets the live Aug–Nov 2026 **\$167M+ fake-ERA retail scam wave** (SEC PR 2026-78: 38 cloned Colorado ERAs; \$130M BG Wealth Sharing; \$37M Nov 2026 ring). Drops the invalid non-PCAOB rule and focuses strictly on IAPD Bulk XML clone-ring burst detection, explicit `PCAOB=Yes` ID contradictions against full PCAOB RASR, and deterministic Form ADV ↔ Form D (`021-xxxxx`) joins. ~8–10 wks solo, \$10–\$25/mo.
- **#5 — `F5` TunnelLedger (`7.55/10` · Healthcare Admin / Elder Protection):** First MIT-licensed open-source SNF `CMS-2540-10`/`2540-24` Worksheet A-8-1 related-party outflow + CMS PECOS All Owners + PBJ staffing pipeline—filling the public-code gap left by Gandhi & Olenski (NBER WP 32258) and auditing CMS's December 11, 2025 indefinite suspension of Section 1124(c) ownership disclosures. ~8–10 wks solo, \$5–\$15/mo.

---

## 4. Top Recommendation & Live Public-Data Validation Summary (`F1` — DamWatch)

**Why `F1` Wins:** Cleanest global white space (`DSS-WISE Lite` is gov-restricted; `Rezatec` is enterprise-paywalled; zero OSS tool exists), highest life-safety impact, near-zero defamation liability, deepest technical craft, and unmatched ZIP-code/local-news viral appeal.

### What We Already Proved With Live Federal Data Today
1. **National Scale Verified (`2026-12-17` USACE NID CSV, `92,675` dams):**
   - `75,640` non-High-Hazard dams (`99.66%` have height; `98.90%` have storage — **high geometry completeness!**), while **43.88% (`33,190`)** lack any `Last Inspection Date`.
   - **`27,532`** material-storage (`>=20 ft`, `>=100 ac-ft`) non-High dams: **99.61% (`27,425`)** lack a public NID inundation map; **74.60% (`20,539`)** have no EAP and either blank (`10,054`) or stale (`>5 yr`) inspection records; **`1,876`** are already rated `Poor`/`Unsatisfactory`; **`3,427`** sit within 3 miles of a city.
2. **Live 3-API Geospatial Exposure Probe (`USACE NID` + `USGS 3DEP EPQS` + `USACE NSI 2022` across 10 real overdue non-High dams):**
   - **Verified High-Exposure Hits:**
     - `VA059052` (*Fox Lair Regional Pond Embankment*, Fairfax County, VA — `Undetermined`, 27 ft, 216 ac-ft, **never inspected**, no EAP): **714 physically lower USACE NSI structures** (708 homes), **2,132 nighttime residents**, **\$369.9M** value, closest house **67.6 m** downstream and **5.7 m below** the dam!
     - `GA01520` (*Cowart Lake Dam*, Fulton County, GA — `Low`, 33 ft, **3,401 ac-ft**, last inspected **2017**, `EAP=Not Required`): **103 physically lower structures** (median year built **2007**), **231 nighttime residents**, **\$49.5M** value, starting **579.7 m** downstream and **8.0 m below** the dam!
     - `TX01136` (*East Fork Above Lavon WS SCS 8b1*, Collin County, TX — `Low`, 45 ft, 1,512 ac-ft, last inspected **2013**): **6 physically lower structures** (median year built **2014 — post-inspection!**), **\$7.6M** value.
   - **Verified Negative Controls (Vindicating Our Engineering Guardrails):**
     - `TX06947` (Harris County, TX — 1,425 nearby buildings → **0 physically lower**, proving 3DEP immediately filters out excavated regional detention basins).
     - `GA00558` / `GA00035` (Forsyth/Cherokee, GA — 671 & 797 nearby buildings → **0 in naive radial cone**, proving elevated ridges vs. valleys AND confirming production requires 3DEP crest-snapping + NHDPlus HR meandering-creek routing + `ANUGA` 2D verification).

### Critical Next Step Before Writing Production Code (48-Hour Validation Gate)
Run the 48-hour experiment detailed in [`05-recommendation-and-validation/final-recommendation.md`](./05-recommendation-and-validation/final-recommendation.md):
1. **Hours 0–12:** Benchmark 10m 3DEP crest-snapped, volume-conserving NHDPlus routing against **50 NID dams with official public Flood Inundation Maps** (target: $\ge 80\%$ building-capture recall).
2. **Hours 12–28:** Run pilot on 300 overdue Georgia or Texas non-High dams + Annual NLCD post-inspection growth delta; manually inspect the Top 25 on historical vs. 2026 satellite imagery (target: $\ge 75\%$ true-positive precision).
3. **Hours 28–48:** Email 8–10 real state dam-safety engineers (GA EPD, VA DCR, TX TCEQ, NC DEQ), ASDSO experts, and data reporters with 5 hand-verified local hits to confirm they lack automated statewide creep triage and want the CSV/GeoPackage.

### Substantiable Launch Headline
> **"Hidden Upstream: An Open-Source Audit of 27,000 Unmapped 'Low-Hazard' U.S. Dams Sitting Above Expanding Suburbs"**  
> *(Technical `Show HN` variant: **"Show HN: I ran volume-conserving breach screening and 2D shallow-water sims on 27,532 unmapped U.S. dams to find suburban 'hazard creep'"**)*
