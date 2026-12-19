# Finalist #2 (Ranked 2 of 5): Open Meta-Analysis Fragility Recalculator & Deterministic INSPECT-SR Workbench ("Zombie Trials" Stress Tester)

**Domain:** Scientific Research & Reproducibility / Evidence-Based Medicine  
**Source Candidate:** `SF-07` (`B4`) — Hardened by Red-Team Audit 02  
**Weighted Rubric Score:** **8.68 / 10**

---

## 1. The Problem
When a randomized controlled trial (RCT) is retracted for fabrication, paper-mill fraud, or fatal statistical error, the retraction stops at the primary paper. `[Verified Fact]` Hundreds of published systematic reviews and meta-analyses—the pooled statistical studies that medical societies turn into national clinical practice guidelines—continue pooling those retracted or statistically impossible "zombie trials" for years without being recalculated. Even when a journal or guideline committee receives a citation alert, they cannot tell whether dropping a compromised trial is harmless noise or **completely reverses whether a medical treatment works**.

**Concrete Example:** `[Verified Fact]` During the COVID-19 pandemic, fabricated and severely flawed RCTs (such as the retracted Elgazzar et al. trial) drove early meta-analyses showing dramatic mortality reductions for ivermectin; once those untrustworthy trials were stripped out, the pooled benefit collapsed to null. Beyond headline drugs, the April 2025 **VITALITY Study I** in *The BMJ* audited **1,330 retracted RCTs** and traced them into **847 systematic reviews** and **157 clinical practice guidelines** across cardiology, oncology, obstetrics, anesthesiology, and critical care. When researchers manually removed the retracted trials and re-ran **3,902 meta-analyses**, **16.0% changed statistical significance**, **8.4% flipped direction of effect entirely**, and nearly **16% shifted effect magnitude by >50%**.

## 2. Evidence
- `[Verified Fact]` **VITALITY Study I (*The BMJ*, April 23, 2025):** Xu et al., *"Investigating the impact of trial retractions on the healthcare evidence ecosystem (VITALITY Study I),"* `BMJ 2025;389:e082068` — https://doi.org/10.1136/bmj-2024-082068 (quantified 1,330 retracted trials → 847 systematic reviews → 157 clinical guidelines; 16% significance flips, 8.4% direction reversals).
- `[Verified Fact]` **INSPECT-SR Tool (*The BMJ*, September 24, 2026):** Wilkinson, Bero, Kirkham et al. (Cochrane + University of Manchester + Univ. of Colorado, 150+ international experts via Delphi consensus), *"INSPECT-SR: a tool to assess the trustworthiness of randomised controlled trials in systematic reviews,"* `BMJ 2026;394:e100611` — https://doi.org/10.1136/bmj-2026-100611 | Live guidance site: https://inspect-sr.com (formalized 21 trustworthiness checks across 4 domains because standard Risk-of-Bias tools fail to catch fabricated trials).
- `[Verified Fact]` **2026 VITALITY Follow-Up on "Super-Retractors"** (PubMed/PMC) documenting how small clusters of prolific fraudulent authors poison entire clinical subfields.
- `[Verified Fact]` **Cochrane Trustworthiness Policy:** Cochrane explicitly updated policy requiring review teams to screen trials for trustworthiness rather than relying solely on standard Risk of Bias (RoB 2).

## 3. Existing Workflow
`[Verified Fact]` Today, systematic reviewers, Cochrane authors, medical-society guideline committees (AHA, ASCO, IDSA, WHO, NICE), and forensic metascientists perform integrity screening overwhelmingly **by hand**:
1. Run manual literature searches and check reference lists against Retraction Watch or Zotero plugins (which only emit a binary *"this citation is retracted"* warning).
2. Download each candidate RCT PDF, manually locate its ClinicalTrials.gov registration ID, open ClinicalTrials.gov in a browser tab, and visually compare historical protocol revisions against published primary outcomes, dates, and enrollment counts.
3. Manually transcribe baseline table means/SDs and sample sizes into standalone R scripts (`{scrutiny}`, `statcheck`, or custom spreadsheets) to check GRIM/GRIMMER arithmetic impossibilities or Carlisle randomization anomalies.
4. If a trial is retracted or excluded under INSPECT-SR, manually open RevMan or R (`metafor`), delete rows, re-run random-effects models, and manually inspect whether pooled confidence intervals cross null.

## 4. The Bottleneck
`[Verified Fact]` Three concrete technical gaps keep this workflow slow and reactive:
1. **Binary citation alerts stop short of clinical impact:** Existing tools (Retraction Watch, Zotero, IRIT's Problematic Paper Screener *Feet of Clay*) say *"Review X cites Retracted Paper Y"*—they never extract the pooled arm data or recalculate whether the clinical conclusion actually changes.
2. **Manual INSPECT-SR execution doesn't scale:** Running all 21 INSPECT-SR checks across a 30-trial systematic review takes days of specialist labor, yet roughly half of those checks (retraction/expression-of-concern status, PubPeer comments, ClinicalTrials.gov prospective-vs-retrospective registration & outcome switches, GRIM/GRIMMER/DEBIT arithmetic consistency, `statcheck` p-value recomputation, baseline randomization p-value uniformity) are **100% deterministic and automatable**.
3. **Paywall & raster-PNG extraction traps (uncovered in Red-Team Audit 02):** Only a small fraction of Cochrane Database of Systematic Reviews (Wiley) and top subscription journals (*NEJM*, *The Lancet*, *JAMA*) reside in the text-minable PubMed Central Open Access (PMC OA) XML subset, and Vision-LLMs hit only 30–60% exact-match accuracy on raster PNG forest plots.

## 5. The Proposed Product (Red-Team Hardened Design)
Build **FragilityLab**, an open-source web + CLI + Python/R **Meta-Analysis Fragility Recalculator & Deterministic INSPECT-SR Triage Workbench** with two tightly integrated modes:

1. **Mode A — Interactive Reviewer & Guideline Committee Workbench (Human-in-the-Loop, Unlocks Paywalled Reviews Legally):**
   - Reviewers, journal peer reviewers, or guideline panels upload a **RevMan `.rm5`/`.csv`**, standard structured effect-size table, or a list of study DOIs/PMIDs/NCT IDs.
   - The engine runs **strictly deterministic, zero-hallucination INSPECT-SR pre-screening** across every included RCT:
     - *Domain 1 (Post-publication notices):* Live Crossref `update-type:retraction` / `expression-of-concern`, Retraction Watch daily CSV, OpenAlex `is_retracted`, and PubPeer commentary flags.
     - *Domain 2 (Governance & Registration):* Automated **ClinicalTrials.gov API v2** historical version-diffing detecting retrospective registration (registered after enrollment start), primary outcome switching between initial registration and publication, and impossible recruitment timelines/sample-size shifts.
     - *Domain 4 (Deterministic Study Results):* Native Python/R execution of **GRIM / GRIMMER / DEBIT** integer-granularity checks (porting `{scrutiny}`), **`statcheck`** test-statistic vs. p-value consistency, and **Carlisle-Stouffer baseline randomization p-value uniformity tests**.
   - Outputs an interactive **Meta-Analysis Fragility Dashboard**: toggles compromised or flagged trials on/off and automatically recalculates **DerSimonian-Laird, REML, and Paule-Mandel random-effects pooled estimates**, $I^2$, prediction intervals, **Statistical Significance Flip**, **Effect-Direction Flip**, and **Fragility Index**—exporting a reproducible R/Python audit report mapped directly to the official INSPECT-SR 21-item form.
2. **Mode B — Continuous Public PMC OA Surveillance Index (Validated XML Tables Only):**
   - Continuously monitors all newly retracted RCTs (Crossref/Retraction Watch) + PubPeer flags, joins forward via OpenAlex citation graphs into **PMC Open Access JATS XML** systematic reviews, parses **only structured JATS XML numeric tables** (explicitly avoiding error-prone autonomous PNG forest-plot scraping!) with automated arithmetic checksum validation (verifying extracted arm totals match published pooled totals before publishing!), and publishes a live public feed of **"Flipped Open-Access Meta-Analyses."**

**Strict Epistemic & Anti-Defamation Guardrail:** `[Verified Fact]` Leading forensic metascientists (e.g., Lukas Jung, Jamie Cummins) warn against opaque "AI fraud detectors" accusing authors of misconduct. FragilityLab NEVER labels an unretracted paper "fraudulent"; it outputs strictly verifiable mathematical/registry discrepancies (`"Primary outcome changed 14 months after primary completion on NCT..."`, `"Reported mean 4.12 impossible for integer scale N=27"`) as human-review triage inputs aligned with INSPECT-SR.

## 6. Target Users
- **Systematic Review Teams & Evidence Synthesis Units:** Cochrane Review Groups, AHRQ Evidence-based Practice Centers (EPCs), university health-sciences librarians, and methodologists implementing INSPECT-SR (Sept 2026).
- **Clinical Practice Guideline Committees:** AHA/ACC, ASCO, IDSA, USPSTF, WHO, NICE, and IQWiG (Germany) technical evidence reviewers.
- **Biomedical Journal Editors & Research Integrity Officers (RIOs):** Integrity teams at *BMJ*, *PLOS*, *BMC*, *JAMA*, and U.S. academic medical centers triaging submissions and post-publication flags.
- **Science & Medical Investigative Journalists:** *Retraction Watch*, *STAT News*, *Nature* News, *Science* Insider, *BMJ* Investigations.

## 7. Available Data (Verified Canonical Links & Honest Limitations)
- **Crossref REST API & Retraction Watch Open Dataset:** https://api.crossref.org/works?filter=update-type:retraction and Retraction Watch GitLab daily CSV (`https://gitlab.com/crossref/retraction-watch-data`). *Limitation:* Small publishers delay registering retraction DOIs; many problematic RCTs stay unretracted for years despite severe flags.
- **OpenAlex REST API & Full Snapshot:** https://api.openalex.org (`is_retracted:true` + forward citation graphs). *Limitation:* Occasional citation-linking gaps on medical-society guideline PDFs lacking DOIs.
- **PubMed Central (PMC) Open Access Bulk XML (`JATS`):** https://ftp.ncbi.nlm.nih.gov/pub/pmc/oa_bulk/ and NCBI E-utilities (`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/`). *Limitation:* Covers only CC-licensed OA subset; excludes paywalled Wiley Cochrane reviews, *NEJM*, *Lancet*, and *JAMA* (solved legally in Mode A via reviewer RevMan/CSV upload!).
- **ClinicalTrials.gov REST API v2 (Full Version History):** https://clinicaltrials.gov/api/v2/studies/{NCT_ID} (including historical protocol change logs via `clinicaltrials.gov/study/{NCT_ID}?tab=history`). *Limitation:* Covers U.S./CT.gov-registered trials cleanly; non-U.S. registries (ISRCTN, EU CTIS, ChiCTR, IRCT) require WHO ICTRP fallback exports with sparser version diffs.
- **PubPeer API / Search:** https://pubpeer.com/ (community post-publication integrity comments). *Limitation:* Uneven field coverage; rate-limited.

## 8. Competitive Analysis (Full 7-Category Audit)
1. **Government / Consortia:** **Cochrane + Univ. of Manchester `INSPECT-SR`** (`https://inspect-sr.com`, Sept 2026) provides manual 21-item PDF/spreadsheet guidance—zero automated software recalculation.
2. **Commercial / Publisher SaaS:** **STM Integrity Hub** & **Clear Skies `Papermill Alarm`** are closed publisher-only B2B fraud filters; **Covidence**, **Rayyan**, **RevMan**, **Nested Knowledge**, **Scite**, and **Otto-SR** focus on review workflow. *(Key emerging threat: UCL EPPI-Centre & Laser AI are piloting `INSPECT-AI` text-screening modules—making speed to open-source release critical!)*
3. **OSS / GitHub:** Lukas Jung's R package **`{scrutiny}`** (`https://lhdjung.github.io/scrutiny/`) implements GRIM/GRIMMER/DEBIT; `statcheck` checks APA stats; `RobotReviewer` assesses RoB. **None** unifies deterministic INSPECT-SR triage + ClinicalTrials.gov history diffing + live meta-analysis leave-one-out fragility recalculation.
4. **Academic:** **VITALITY Study I (*BMJ*, Apr 2025)** was a one-off retrospective cohort study, not live software; Oxford's **RetractoBot** notifies citing authors without recalculating pooled clinical effects.
5. **Indie / Sleuth Tools:** IRIT Toulouse's **Problematic Paper Screener (`Feet of Clay`)** flags retracted citations and tortured phrases, but stops at binary flags without touching arm data or meta-analytic recalculation.
6. **Nonprofits:** Retraction Watch + Crossref, OpenAlex, PubPeer supply raw upstream feeds rather than meta-analytic recalculation.
7. **Non-US / Multilingual:** France IRIT PPS & CNRS Episciences; UK Manchester (`INSPECT-SR`), UCL (`INSPECT-AI`), Oxford (`RetractoBot`); Germany IQWiG/Cochrane Germany; China ChiCTR checks.

**What Remains Unsolved:** No open-source, reproducible workbench takes a systematic review's actual trial table (RevMan/CSV or validated PMC OA JATS XML), runs deterministic INSPECT-SR checks across all included trials, and immediately computes **whether removing retracted or mathematically inconsistent trials flips the clinical conclusion**.

## 9. Differentiation
- **From binary alerts to clinical consequence:** Moves beyond *"Review X cites Retracted Paper Y"* to *"Dropping Trial Y shifts the pooled odds ratio from 0.72 (p=0.01) to 0.94 (p=0.41) — recommendation flips to null."*
- **100% transparent, deterministic, audit-grade math:** Zero opaque LLM misconduct scoring; every flag links to a verifiable Crossref retraction DOI, ClinicalTrials.gov historical diff URL, or reproducible GRIM/GRIMMER/REML Python/R script.
- **Legally bridges the Cochrane/*Lancet*/*NEJM* paywall:** Reviewers drop in their own RevMan `.rm5` or CSV table locally/privately without scraping copyrighted publisher XML.

## 10. Technical Feasibility
- **Architecture:**
  - *Core Engine (Python + FastAPI + DuckDB / PostgreSQL):* Deterministic statistical forensics library (Python port of GRIM/GRIMMER/DEBIT + `scipy`/`statsmodels` DerSimonian-Laird & REML meta-analysis + Carlisle baseline uniformity + ClinicalTrials.gov v2 diff parser).
  - *Surveillance Pipeline (Nightly Batch):* Ingests Crossref/Retraction Watch daily CSV → queries OpenAlex forward citations for systematic reviews/meta-analyses → pulls PMC OA JATS XML where available → validates extracted numeric table checksums → stores verified fragility runs.
  - *Frontend (Next.js / React):* Interactive forest-plot sensitivity sandbox (toggle trials off/on live in-browser!), INSPECT-SR 21-item exportable report generator, and public "Flipped OA Meta-Analyses" leaderboard.
- **Solo Part-Time Timeline (~10–12 weeks, ~12–15 hrs/wk):**
  - Weeks 1–3: Deterministic forensics core (Crossref/RW + OpenAlex + CT.gov v2 outcome-switch differ + GRIM/GRIMMER/REML engine) + CLI.
  - Weeks 4–6: RevMan `.rm5`/CSV uploader + interactive sensitivity forest-plot web UI + INSPECT-SR JSON/PDF checklist export.
  - Weeks 7–9: Validated PMC OA JATS XML table extractor with strict arithmetic self-verification (only auto-publishing checksum-verified reviews).
  - Weeks 10–12: Calibration benchmark against VITALITY Study I published sample, documentation, and launch audit report.
- **Estimated Operating Costs:** **$15–$40/month** (Hetzner/Fly.io VPS ~$12–$20/mo + Cloudflare R2/Pages free tier + PostgreSQL/SQLite; zero expensive LLM API calls required in core deterministic loop!).

## 11. Adoption Strategy (First 5 Professional Users)
1. **Direct outreach to INSPECT-SR & VITALITY authors (Jack Wilkinson at Univ. of Manchester; Lisa Bero at Univ. of Colorado; VITALITY co-authors):** Offer an open-source reference automation companion directly citing their Sept 2026 *BMJ* paper and ask for methodological feedback on 2–3 real reviews.
2. **Forensic metascience community (Bluesky/X `#metascience`, Nick Brown, James Heathers, Lukas Jung, Ivan Oransky at Retraction Watch):** Share reproducible benchmark code matching VITALITY I's manual recalculations.
3. **Cochrane Evidence Synthesis Unit methodologists & AHRQ EPC librarians:** Pitch the zero-install RevMan `.rm5` drag-and-drop fragility checker for ongoing review updates.
4. **Journal Research Integrity Officers (*BMJ*, *PLOS*, *BMC*):** Provide a free CLI/web check editors can run on newly submitted systematic reviews in 60 seconds.

## 12. Public Demonstration
Publish an open, fully reproducible launch audit + interactive explorer: **"The Live Zombie-Trial Stress Test: Re-Running Open-Access Biomedical Meta-Analyses After Retractions"** — displaying side-by-side original vs. post-retraction interactive forest plots for 50–150 checksum-verified PMC OA systematic reviews where removing already-retracted RCTs shifts statistical significance or reverses treatment direction, plus a drag-and-drop RevMan `.rm5` tool anyone can run on any Cochrane review in 10 seconds. High probability of pickup by *Retraction Watch*, *STAT News*, *Nature* News, *BMJ*, and Hacker News front page.

## 13. Impact Measurement
- **Technical Accuracy:** Exact numerical concordance ($\ge 99\%$ match on pooled OR/SMD and p-values) against published manual recalculations in the VITALITY Study I (*BMJ* 2025) benchmark dataset.
- **Real-World Adoption:** Number of unique RevMan/CSV systematic reviews audited by external researchers, GitHub citations/stars in metascience repos, and formal corrections/Expressions of Concern or guideline updates citing FragilityLab sensitivity analyses.

## 14. Failure Conditions
1. **UCL/Cochrane releases an official free `INSPECT-AI` recalculation suite quickly:** If Cochrane embeds automated fragility recalculation natively into RevMan Web, standalone adoption shrinks. *(Mitigation: ship fast, stay strictly open-source/MIT so Cochrane/EPCs can adopt or integrate our engine rather than compete with it.)*
2. **Low checksum-verified yield on PMC OA XML tables:** If <15% of PMC OA meta-analyses store trial arm counts in parseable XML tables (vs. PNG forest plots), Mode B's public index could be small. *(Mitigation: validate yield in a 48-hour spike on 200 PMC OA reviews before investing in Mode B; Mode A's RevMan/CSV uploader remains valuable regardless.)*
3. **Metascience backlash from false positives:** Any sloppy p-value or GRIM bug on non-integer scales could erode researcher trust immediately. *(Mitigation: strict unit-test parity with `{scrutiny}`, explicit scale-type validation, zero "fraud" labels.)*
