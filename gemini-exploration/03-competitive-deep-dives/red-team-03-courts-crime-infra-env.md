# Adversarial Red-Team Audit 03: SF-08, SF-09, SF-10, SF-11

**Scope:** Full 7-category competitive analysis (Gov, Commercial, OSS, Academic, Indie, Nonprofit, Non-US/Multilingual) + hard legal, data, and physical-modeling kill-tests.

| ID | Candidate | Verdict | Primary Kill / Survival Reason |
| :--- | :--- | :---: | :--- |
| **SF-08** | Open Rule 702 / *Daubert* Expert Witness Index | **SURVIVE (Narrowed/Conditional)** | "Public defender criminal forensic" pitch fails (~98% state courts miss unpublished *in limine* rulings; <5% criminal forensic exclusion rate), and Lexis Context (380k experts) / Daubert Tracker (201k cases) dominate commercially. **Survives** only if pivoted to a neutral, verbatim-citation **Open Federal Civil/Criminal + State-Appellate Rule 702 Gatekeeping Index** (zero OSS competitor) with strict Fair-Report-Privilege safeguards. |
| **SF-09** | Chameleon Motor Carriers & Cargo Theft VIN / MCS-150 Graph | **KILL** | Free public 17-char VINs exist in FMCSA `wt8s-2hbx`, **but space is completely saturated**: **Highway, CarrierOK, SearchMule, TruckWhere, FreightDataWatch, KnowHaul, Domilea, CarrierAssure, Carrier411, SaferWatch** ALREADY run VIN + MCS-150 chameleon graphs (several with free tiers). Compounded by no historical MCS-150 diff feed, paywalled OpenCorporates, Ryder/Penske VIN false positives, and FMCSA **Motus** biometric vetting. |
| **SF-10** | National Dam "Hazard Creep" & Uninspected Dam Auditor | **SURVIVE (Narrowed/Conditional)** | **Strongest genuine public-interest white space:** FEMA's superior 2D **DSS-WISE Lite** is government-restricted; **Rezatec** is enterprise-paywalled; AP 2019 was a static audit of already-High-Hazard dams; zero OSS tool exists. **Must kill naive infinite-volume HAND** and enforce volume-conserving breach attenuation + temporal building-growth deltas strictly on material-storage dams as an inspection-triage tool. |
| **SF-11** | Oil & Gas Pre-Orphan "Liability Shedding" Shell-LLC Tracker | **KILL (as pitched; near-kill even narrowed)** | **Free bulk data premise collapses across all 5 states:** TX RRC historical P-4 transfers are per-lease PDFs (scraping banned) and PDQ production is a **paid product**; OK Form 1073 is PDFs; NM C-145, PA transfers, CA WellSTAR transfer/bond have no free bulk CSVs (even NBER WP 34961 & Carbon Tracker bought **Enverus**); FinCEN BOI exempts domestic LLCs. Rescoping to forward-only 1-state diffs cannot compete with stronger finalists. |

---

## SF-08: Open Rule 702 / *Daubert* Gatekeeping Index — **SURVIVE (Narrowed/Conditional)**

### 7-Category Competitive Landscape
1. **Gov:** PACER (paywalled); 50 fragmented state trial-court portals; zero unified public exclusion registry.
2. **Commercial (Heavily Paywalled):** **Daubert Tracker** (201,000+ cases, 111,000+ experts; ~$495/yr + $7.50–$15/doc); **Lexis Context** (~380,000 experts; $115–$400+/mo or $382–$491/expert); **Westlaw Edge / Expert Witness Profiler**; **Trellis** ($80–$210/mo view-capped); **Expert Institute** ($2,500–$15,000+); JurisPro (paid self-marketing directory, no adverse exclusions); Gavelytics (shut down 2022, acquired by Pre/Dicta); Harvey/CoCounsel (internal firm drafting).
3. **OSS / GitHub:** **Genuine white space** — zero maintained open-source CourtListener/RECAP Rule 702 expert-extraction pipelines exist.
4. **Academic:** **Duke Law Wilson Center FEED** (free & rigorous, but only **~93 total cases** across 3 pattern disciplines: 38 firearms, 30 shoeprints, 25 fingerprints); National Registry of Exonerations; Innocence Project / NACDL.
5. **Indie / Nonprofits:** `daubertlegal.com` (expert-side retainer ledger, not exclusion index); Free Law Project / CourtListener (10M+ raw opinions + RECAP dockets, no structured Rule 702 expert index); LSC.
6. **Non-US / Multilingual:** UK Forensic Science Regulator; Canada CanLII (*R. v. Mohan*); France *Liste nationale des experts judiciaires* (positive accreditation + *radiation*); Germany IHK *Sachverständigenverzeichnis*; Australia *Expert Witness Code of Conduct*. None maintain a public exclusion-reasoning database.

### Kill-Test Findings & Mandatory Reframing
- `[Verified Fact]` **State Criminal Forensic Pitch Fails:** ~98% of U.S. court filings occur in state courts (mostly unwritten *in limine* rulings absent from CourtListener), and empirical studies show criminal prosecution forensic exclusion rates remain **<5%** (compared to 45–50% for civil financial experts).
- `[Verified Fact]` **Fair Report Privilege & Defamation Risk:** Calling an automated index a "**Discredited** Expert Blacklist" creates severe libel risk if entity resolution conflates two experts or misses an appellate reversal. Survives strictly as a neutral, verbatim-citation **Open Rule 702 / *Daubert* Gatekeeping Citation Index** (federal civil/criminal + state appellate) with disposition taxonomy (`Admitted / Excluded-in-Part / Excluded-in-Full`), strict disambiguation thresholds, and appellate-history linking.

---

## SF-09: Chameleon Motor Carriers & Strategic Cargo Theft VIN Graph — **KILLED**

### 7-Category Competitive Landscape (Completely Saturated)
1. **Gov:** FMCSA ARCHI, SAFER, SMS, MCMIS, **AND FMCSA Motus** (new U.S. DOT registration platform introducing **mandatory government-ID + facial biometrics + Login.gov** to close chameleon/MCS-150 hijack loopholes).
2. **Commercial (Direct Functional Clones):** **Highway** (Carrier Identity Graph + VIN/ELD + MCS-150 hijack alerts), **CarrierOK** (automated VIN/EIN/phone/officer chameleon graph + free tier), **SearchMule** (shared VIN/officer/plate/address chameleon graph across active & revoked carriers), **FreightDataWatch** (free baseline carrier identity graph), **CarrierAssure** (free SuspectCarrier reports, $149/mo premium), **Domilea**, **KnowHaul**, **TruckWhere** (17-char VIN FMCSA roadside inspection history lookups), Carrier411, Truckstop RMIS, DAT, SaferWatch, CargoNet, Overhaul.
3. **OSS / Academic / Nonprofits / Non-US:** Active `#fmcsa` GitHub wrappers; GAO-12-364 & DOT Volpe; ProPublica/WFAA/OOIDA; EU ERRU, Germany BALM VUDat, France DREAL, UK DVSA, Canada NSC, Mexico SICT.

### Technical Kill-Tests
- `[Verified Fact]` Public FMCSA `wt8s-2hbx` (`INSP_UNIT_VEHICLE_ID_NUMBER`) **does** contain unredacted 17-char VINs, **but**: (1) public Census `az4n-8mr2` has NO historical MCS-150 change log; (2) OpenCorporates blocked keyless free API access (HTTP 401; £2,250–£3,000+/yr commercial); (3) Ryder/Penske leasing pools, owner-operator lease-ons, and trailer interchanges cause massive legitimate VIN rotation noise; and (4) 7+ incumbents + FMCSA Motus leave zero defensible gap.

---

## SF-10: National Dam "Hazard Creep" & Uninspected Dam Auditor — **SURVIVE (Narrowed/Conditional)**

### 7-Category Competitive Landscape (Strongest Open White Space!)
1. **Gov:** USACE **NID** (`nid.sec.usace.army.mil` + public ArcGIS REST services) + NSI + HEC-LifeSim; **FEMA / NCCHE `DSS-WISE Lite`** (automated 2D unsteady shallow-water dam-break platform integrated with NID — **strictly restricted to vetted government officials** and run on-demand per dam, NOT continuous public screening); NOAA OWP/CIROH HAND-FIM.
2. **Commercial:** **Rezatec (`rezatec.com`)** explicitly sells satellite EO + AI building-footprint **hazard-creep detection**, **strictly enterprise-paywalled/confidential** to dam asset owners. Upstream Tech (*HydroForecast*) models reservoir inflow, not downstream encroachment. First Street, Jupiter, Floodbase do not run national dam hazard-creep audits.
3. **OSS / GitHub:** **Genuine white space** — zero GitHub repos join NID + 3DEP + building footprints for hazard creep (only low-level building blocks like `fema-ffrd/ffrd-3dep`, `fema-ffrd/rashdf`).
4. **Academic:** USACE ERDC/ORNL (`AutoRoute`/`FloodSpreader`), NSF I-GUIDE (Purdue/Utah State) — no public national hazard-creep dashboard.
5. **Indie / Media / Nonprofits:** AP Nov 2019 (*Legacy of Neglect*: 1,688 already-High-Hazard poor dams — static 2019 reporting, NOT Low/Significant hazard creep); ASDSO (`damsafety.org` — policy guidance only).
6. **Non-US / Multilingual:** Brazil **SNISB / ANA** (DPA maps) & ANM SIGBM; France **Géorisques** (*rupture de barrage*) & BARPI; Spain MITECO *Inventario de Presas*; Germany *Hochwassergefahrenkarten* / DTK; Australia ANCOLD; Canada CDA; Japan MLIT; China MWR. **None** operates an open automated suburban-encroachment detector.

### Hard Hydrologic Kill-Test & Mandatory Engineering Fixes
- `[Verified Fact]` **NID Data Gaps:** Of ~92,000+ NID dams (~65% Low, ~12% Significant, ~3–5% Undetermined, ~17% High), localized clusters of non-High-Hazard dams have missing `damHeight`, `nidStorage`, or stale `inspectionDate`.
- `[Verified Fact]` **Naive Infinite-Volume HAND + Froehlich FAILS Physics:** Static HAND treats every dam breach as an *infinite steady river* (flooding miles downstream of a tiny 10-acre farm pond!), ignores shallow-water wave attenuation/momentum and road culverts, and Froehlich empirical peak flow carries $\pm 0.3$–$0.5$ log-cycle (2×–3×+) uncertainty.
- **Surviving Engineering Architecture:** (1) Filter strictly to **material-storage non-High-Hazard dams** (e.g., `nidStorage >= 100–500 acre-ft`, `damHeight >= 25 ft`, valid attributes); (2) replace naive infinite-volume HAND with **volume-conserving cumulative floodplain-storage routing + distance-based flood-wave attenuation** (with optional open-source 2D shallow-water verification e.g., LISFLOOD-FP / HEC-RAS 2D / ANUGA on top-ranked flagged dams!); (3) score primarily by **temporal new-building delta** (post-inspection subdivisions/schools/mobile-home parks appearing inside the immediate low-relief downstream valley toe) × **inspection overdue age**; and (4) brand strictly as an **open inspection-prioritization triage screen**, never an official EAP inundation map.

---

## SF-11: Oil & Gas Pre-Orphan "Liability Shedding" Shell-LLC Tracker — **KILLED (Data Premise Collapsed)**

### 7-Category Competitive Landscape
1. **Gov:** DOI Orphaned Wells Program Office, USGS DOWDB (already-orphaned wells); CA CalGEM (**AB 1167 already slashed CA marginal transfers from >1,300 to 6!**); CO ECMC Form 9; TX RRC, NM OCD, PA DEP, OK OCC.
2. **Commercial (Unassailable Data Moat):** **Enverus** (used by BOTH Carbon Tracker AND NBER WP 34961!), **XI Technologies** (*AssetBook* + *ARO Manager* modeling AER LCA transfers), WellDatabase, ShaleXP, Rystad, S&P Global, Novi Labs, B3 Insight, Kayrros, Oseberg.
3. **Nonprofits / Academic / OSS:** Carbon Tracker Initiative, FracTracker Wells Portal, EDF Orphan Well Map, Commission Shift (TX), RFF, Earthworks, Well Done Foundation; Armitage/Boomhower/Hausman (NBER WP 34961); `clayton-aldern/abandoned-wells`, `rrh1441/texas-oil-gas-operator-data`, `EZRRC`.
4. **Non-US / Multilingual:** Canada Alberta AER Directive 088 LCA / OneStop & OWA; Saskatchewan IRIS / PNG025; UK NSTA & Australia NOPSEMA (statutory trailing liability); Mexico ASEA.

### Fatal Data Kill-Tests (Breaks Across All 5 Target States!)
- `[Verified Fact]` **Zero Free Bulk Historical Well-Transfer CSVs:**
  - **Texas RRC:** Historical Form P-4 transfers live in per-lease PDFs (automated scraping banned), AND monthly **PDQ production (`PDQ_DSV.zip`) is a PAID product**!
  - **NM OCD (C-145), CA CalGEM (WellSTAR transfer/bond), PA DEP (Form 8000-PM-OOGM0010), OK OCC (Form 1073 PDFs):** NONE provide free bulk historical operator-transfer CSVs!
- `[Verified Fact]` **Domestic LLC BOI Dead:** FinCEN exempted domestic U.S. LLCs and keeps BOI non-public; state SOS portals are fee-gated and hide Delaware/Wyoming beneficial owners.
- **Decision:** Even narrowed to a forward-only 1-state TX P-5 monthly snapshot diff, it is dramatically weaker than our 5 clean survivors (`SF-10`, `SF-14`, `SF-07`, `SF-02`, `SF-05`). **KILLED.**
