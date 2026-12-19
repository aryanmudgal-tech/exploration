# Finalist #5 (Ranked 5 of 5): Open Nursing Home Related-Party Tunneling (`HCRIS CMS-2540-10`) & Suspended Section 1124(c) Transparency Gap Auditor

**Domain:** Public Health & Healthcare Administration / Elder Protection  
**Source Candidate:** `SF-05` (`B2`) — Hardened by Red-Team Audit 02  
**Weighted Rubric Score:** **7.55 / 10**

---

## 1. The Problem
Over 1.2 million vulnerable older Americans live in ~15,000 U.S. Skilled Nursing Facilities (SNFs) heavily funded by Medicare and Medicaid. `[Verified Fact]` Private equity firms, REITs, and complex multi-facility corporate chains routinely obscure true nursing home profits via **"related-party tunneling"**: splitting real estate, management, staffing, therapy, and pharmacy operations into separate sister LLCs controlled by the same owners, then charging the operating nursing home inflated rent and management fees. On paper, the facility looks barely profitable—justifying low nurse staffing and poor resident care—while cash flows out to sister companies.

**Concrete Example:** `[Verified Fact]` In December 2024, **HHS OIG (`A-07-21-02836`)** audited sampled SNFs and caught facilities failing to properly disclose related-party relationships or cap related-party charges at Medicare-allowable actual costs, overstating millions in Medicare expenses. Meanwhile, economists **Ashvin Gandhi (UCLA) and Andrew Olenski (Lehigh)** (*Tunneling and Hidden Profits in Health Care*, NBER WP 32258) documented billions in hidden profits funneled through related-party real-estate and management entities nationwide—yet never released public code or data. Worse still, **Red-Team Audit 02 uncovered a major late-2025 regulatory breakdown**: after mandating enhanced Section 1124(c) ownership disclosures of Private Equity, REITs, and **Additional Disclosable Parties (ADPs)** (landlords, management firms), **CMS indefinitely suspended the Jan 1, 2026 off-cycle SNF revalidation deadline on December 11, 2025** (*MLN Connects*), leaving roughly **half of U.S. nursing homes without updated PE/REIT/ADP disclosures** even as billions continue flowing out on Medicare Cost Report Worksheet A-8-1.

## 2. Evidence
- `[Verified Fact]` **HHS OIG Report `A-07-21-02836` (Dec 2024):** *Some Selected Skilled Nursing Facilities Did Not Properly Comply With Medicare Requirements for Reporting Related-Party Costs* — https://oig.hhs.gov/reports/all/2024/some-selected-skilled-nursing-facilities-did-not-properly-comply-with-medicare-requirements-for-reporting-related-party-costs/
- `[Verified Fact]` **GAO-23-106163 (Sept 2023) & GAO-23-104813 (Jan 2023):** *Nursing Homes: Limitations of Using CMS Data to Identify Private Equity and Other Ownership* — https://www.gao.gov/products/gao-23-106163 and https://www.gao.gov/products/gao-23-104813
- `[Verified Fact]` **Ashvin Gandhi & Andrew Olenski (NBER WP 32258, 2024):** *Tunneling and Hidden Profits in Health Care* — https://www.nber.org/papers/w32258 (demonstrated massive related-party profit extraction via SNF Medicare cost reports; no public replication package released).
- `[Verified Fact]` **CMS December 11, 2025 *MLN Connects* Indefinite Suspension & U.S. Senate Inquiries:** Confirmed CMS indefinitely paused the Jan 1, 2026 Section 1124(c) off-cycle revalidation deadline, leaving barely over half of SNFs transitioned onto the enhanced CMS-855A SNF Attachment.

## 3. Existing Workflow
`[Verified Fact]` Today, state Medicaid auditors, elder-care advocates (LTCCC, PESP), union researchers, and investigative journalists face a steep paywall-or-mainframe barrier:
1. To inspect a facility's care quality and basic ownership, advocates use **ProPublica *Nursing Home Inspect*** or CMS Care Compare—neither of which parses **HCRIS Worksheet A-8-1** related-party dollar outflows.
2. To inspect related-party rent/management payments, healthcare investors and consultants pay commercial vendors (**`CostReportData.com`**, **`SNF-Insights.ai`**, **`LTC-Analytics.com`**, **HFS**, **Definitive Healthcare**).
3. Cash-strapped legal-aid attorneys, local newsrooms, and state legislative analysts attempting to parse CMS's raw HCRIS Form `CMS-2540-10` (and the new **`CMS-2540-24`** for FYs ending on/after Sept 30, 2025!) confront cryptic 3-table relational flat files (`RPT`, `NMRC`, `ALPHA`) using arcane worksheet/line/column coordinates with messy free-text LLC names—and zero open-source SNF parser exists on GitHub (existing HCRIS OSS repos target *hospitals* `CMS-2552-10`!).

## 4. The Bottleneck
`[Verified Fact]` Three concrete technical and regulatory barriers sustain the opacity:
1. **Archaic HCRIS schema & form transition:** Extracting related-party costs, allowable-cost adjustments, and sister-LLC identities from Worksheet A-8-1 (and mapping across the **Form `CMS-2540-10` → `CMS-2540-24`** schema transition effective Sept 30, 2025!) requires non-trivial coordinate mapping and entity normalization.
2. **No foreign key between HCRIS and PECOS:** Related-party vendors on Worksheet A-8-1 are entered as unstandardized free-text LLC names without EINs or PECOS Associate IDs, preventing automated joining to `Skilled Nursing Facility All Owners` and Care Compare Payroll-Based Journal (PBJ) nurse staffing.
3. **The suspended Section 1124(c) blackout:** Because CMS indefinitely suspended mandatory off-cycle revalidation on Dec 11, 2025, ~50% of SNFs have not filed updated ADP/PE/REIT attachments—yet nobody publicly tracks which high-extraction facilities are hiding behind that suspension.

## 5. The Proposed Product (Red-Team Hardened Design)
Build **TunnelLedger**, the first open-source, reproducible Python/DuckDB + web explorer joining **100% nationwide Medicare SNF Cost Reports (`CMS-2540-10` & `CMS-2540-24` Worksheet A-8-1)** + **CMS PECOS All Owners** + **CMS Payroll-Based Journal (PBJ) Staffing & Health Deficiencies**:
1. **Open-Source SNF HCRIS Parser (`snf-hcris` Python/DuckDB library):** Cleanly parses raw CMS/NBER HCRIS `RPT`/`NMRC`/`ALPHA` files for both `2540-10` and `2540-24`, outputting standardized Parquet tables of facility net income, total revenue, **Worksheet A-8-1 declared related-party dollar outflows**, Medicare allowable adjustments, and direct-care spending ratios.
2. **Cross-Dataset Ownership & Related-Party Graph:** Resolves free-text Worksheet A-8-1 related-party entity strings against CMS PECOS `Skilled Nursing Facility All Owners` (including the newly published partial Section 1124(c) ADP/PE/REIT disclosures) and shared corporate addresses/officers—reconstructing multi-state chain cash-extraction networks.
3. **Section 1124(c) Transparency Gap & Care-Correlation Scorecard:** Explicitly quantifies CMS's Dec 2025 suspension fallout by flagging facilities reporting **large Worksheet A-8-1 related-party outflows (>10–25% of revenue) while still missing Section 1124(c) ADP filings** AND benchmarking chain-wide related-party extraction directly against quarterly **PBJ direct-care RN/CNA hours per resident day** and severe health/abuse deficiencies.

## 6. Target Users
- **Elder-Care & Long-Term Care Advocacy Groups:** Long Term Care Community Coalition (LTCCC), Private Equity Stakeholder Project (PESP), National Consumer Voice for Quality Long-Term Care, AARP Public Policy Institute.
- **State Medicaid Auditors, State AG Medicaid Fraud Control Units (MFCUs) & Congressional Staff (Senate Finance / Senate Special Committee on Aging):** Zero-cost baseline analytics for oversight hearings on CMS's Dec 2025 Section 1124(c) suspension.
- **Healthcare Labor Unions & Local Investigative Journalists:** SEIU / 1199SEIU researchers, KFF Health News, ProPublica Local Reporting Network, local metro papers investigating regional chains.
- **Families & Elder-Law Attorneys:** Free public lookup complementing Care Compare's 5-star rating with transparent corporate financial-flow facts.

## 7. Available Data (Verified Canonical Links & Honest Limitations)
- **CMS HCRIS SNF Cost Reports (`CMS-2540-10` & `CMS-2540-24`):** https://www.cms.gov/data-research/statistics-trends-and-reports/cost-reports and NBER processed mirror https://data.nber.org/data/hcris/snf/. *Limitations:* 12–24 month filing lag; self-reported (facilities may under-disclose related parties as OIG `A-07-21-02836` found); schema transition from `2540-10` to `2540-24` requires dual-schema mapping.
- **CMS PECOS Skilled Nursing Facility All Owners API (`data.cms.gov`):** Dataset UUID `afe44b85-cc6d-40d7-b5df-00ae8910d1d2` (e.g., Nov 2026 version UUID `e910a8eb-3e63-49a3-9586-2c82ee51a2ab`) via https://data.cms.gov/. *Critical Limitation:* ~50% incomplete on Section 1124(c) ADP/PE/REIT fields due to CMS's Dec 11, 2025 indefinite suspension; self-reported PE/REIT flags systematically undercount true PE control.
- **CMS Provider Data Catalog (Care Compare PBJ Staffing, Health Deficiencies, Penalties):** https://data.cms.gov/provider-data/topics/nursing-homes. *Limitation:* Quarterly release cadence; PBJ reflects self-submitted payroll logs audited periodically by CMS.

## 8. Competitive Analysis (Full 7-Category Audit)
1. **Government:** CMS Care Compare & `data.cms.gov` — raw disconnected CSVs; zero HCRIS Worksheet A-8-1 parsing or financial-extraction visualization.
2. **Commercial (Paywalled):** **`CostReportData.com`**, **`SNF-Insights.ai`**, **`LTC-Analytics.com`**, **`SNFData.com`**, **Health Financial Systems (HFS)**, **Definitive Healthcare**, **LevinPro LTC / NIC** — already parse HCRIS `2540-10` A-8-1 and PECOS for paid B2B investors/operators, closed to public/journalists/families.
3. **OSS / GitHub:** `imccart/HCRIS`, `asacarny/hospital-cost-reports`, `klocey/HCRIS-databuilder` — **all focus on *hospital* `CMS-2552-10`**, leaving a clean open-source vacuum for **SNF `CMS-2540-10`/`2540-24` Worksheet A-8-1 + PECOS**.
4. **Academic:** **Gandhi & Olenski (NBER WP 32258)** — landmark paper, **zero public replication code or open dataset released**.
5. **Nonprofits / Media:** **ProPublica *Nursing Home Inspect*** (deficiencies & affiliated-entity ownership, NOT HCRIS A-8-1 related-party cash flows), LTCCC, PESP (periodic static policy PDFs).
6. **Indie:** `SNF-Insights.ai` and `LTC-Analytics.com` occupy the paid indie/boutique SaaS tier.
7. **Non-US / Multilingual:** UK CHPI (*Plugging the Leaks*) & CQC; France post-*Les Fossoyeurs*/Orpea CNSA analytical accounting; Germany *Transparenzregister* audits (Finanzwende Recherche); Canada CIHI; Australia My Aged Care quarterly financial transparency (shows U.S. lags Australia on public facility-level financial reporting!).

## 9. Differentiation
- **First MIT-licensed open-source SNF `2540-10`/`2540-24` A-8-1 + PECOS + PBJ pipeline:** Fills the exact public-code vacuum left by Gandhi & Olenski and paywalled commercial SaaS (`CostReportData.com`/`SNF-Insights.ai`).
- **Turns CMS's Dec 2025 suspension into an empirical audit:** Quantifies facility-by-facility which high-related-party-outflow chains still haven't filed Section 1124(c) ADP disclosures.
- **Zero defamation exposure:** Every single dollar figure and ownership edge comes verbatim from sworn corporate federal Medicare filings (zero speculative individual accusations).

## 10. Technical Feasibility
- **Architecture:**
  - *Data Pipeline (Python + DuckDB + dbt/Polars):* Ingests quarterly CMS/NBER HCRIS `2540-10` & `2540-24` ZIPs + monthly `data.cms.gov` PECOS All Owners API + PBJ Staffing/Deficiencies CSVs; executes deterministic coordinate extraction for Worksheet A-8-1 (`WKSHT_CD`, `LINE_NUM`, `CLMN_NUM`), fuzzy LLC normalization against PECOS owners/addresses, and exports static GeoParquet/DuckDB files.
  - *Frontend (Next.js + DuckDB-WASM / static JSON per CCN):* Instant lookup of all ~15,000 U.S. SNFs by facility name, chain, state, or ZIP—showing multi-year related-party outflows vs. RN/CNA staffing and 1124(c) disclosure status.
- **Solo Part-Time Timeline (~8–10 weeks, ~12 hrs/wk):**
  - Weeks 1–3: Dual-schema HCRIS `2540-10` & `2540-24` Worksheet A-8-1 parser + validation against published OIG/NBER aggregate totals.
  - Weeks 4–6: PECOS All Owners (`afe44b85...`) + PBJ Staffing + Care Compare join + LLC normalization + 1124(c) ADP-completeness detector.
  - Weeks 7–10: Interactive web lookup tool + open Parquet dataset release + launch data story.
- **Estimated Operating Costs:** **$5–$15/month** (static Cloudflare Pages + R2 hosting Parquet/JSON files for ~15,000 facilities; quarterly batch refresh runs on a single laptop or GitHub Action!).

## 11. Adoption Strategy (First 5 Professional Users)
1. **Long Term Care Community Coalition (LTCCC — Richard Mollot) & Private Equity Stakeholder Project (PESP):** Offer free clean multi-year A-8-1 + 1124(c) gap CSVs for their policy briefs and state advocacy chapters.
2. **ProPublica / KFF Health News / Local Reporting Network Health Reporters:** Provide instant state/county leaderboards of chains extracting the highest share of Medicare/Medicaid revenue to related parties while posting bottom-quartile PBJ staffing.
3. **Health Economics Academics (UCLA/Lehigh/Brown/Harvard nursing-home researchers):** Publish the first open, well-documented `snf-hcris` Python/Parquet package so graduate students don't spend months reinventing `2540-10` parsers.
4. **State AG Medicaid Fraud Control Units (MFCUs) & Senate Aging Committee Oversight Staff:** Deliver a concise briefing quantifying the Dec 2025 Section 1124(c) suspension gap using CMS's own numbers.

## 12. Public Demonstration
Publish an interactive national lookup & investigative data essay: **"Billions Flowing to Sister LLCs — While Half of U.S. Nursing Homes Skip Federal Ownership Disclosure"** — letting any family member or reporter type in a nursing home's name or ZIP code to see its sworn Worksheet A-8-1 related-party payments, corporate landlord/management ties, PBJ nurse-staffing trend, and whether it disclosed Section 1124(c) ADPs before CMS suspended the deadline.

## 13. Impact Measurement
- **Data Validation:** Exact dollar reconciliation against published CMS HCRIS PUF aggregates and HHS OIG `A-07-21-02836` sample methodologies; open-source library downloads/citations by health-policy researchers.
- **Policy & Media Impact:** Citations by LTCCC/PESP/local investigative newsrooms, congressional oversight queries pressing CMS to reinstate the Section 1124(c) revalidation deadline, and sustained monthly lookups by families/advocates.

## 14. Failure Conditions
1. **ProPublica integrates HCRIS Worksheet A-8-1 directly into *Nursing Home Inspect*:** If ProPublica adds full financial-tunneling metrics natively, standalone public traffic drops sharply (though the open-source `snf-hcris` Python library retains researcher value).
2. **CMS reinstates full 1124(c) enforcement and launches its own integrated financial dashboard:** Would eliminate the 1124(c) suspension news hook (though CMS historically rarely joins HCRIS A-8-1 to Care Compare publicly).
3. **Commercial SaaS (`SNF-Insights.ai`) crowds out institutional interest:** Paid platforms already serve operators/investors; adoption depends squarely on public-interest, journalistic, academic, and Medicaid-oversight audiences that cannot afford enterprise paywalls.
