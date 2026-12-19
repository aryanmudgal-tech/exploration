# K22 second opinion: hazard-creep triage list for Low and Significant hazard dams

**Verdict: NARROWER, close to KILLED (confidence: medium-high).** The wedge as a product for state regulators does not hold. A commercial platform already screens 7,450 North Carolina dams for hazard creep, an open-source QGIS suite with a scheduled "hazard creep watch" shipped in the last ten weeks, and an 11-day-old open repository already publishes a building count for the river corridor below about 78,000 inventory dams. Using that public count, I ran the wedge's proposed backtest today: it has real but modest skill (AUC 0.71, about 3% precision in the top decile). What stands is a short, methods-first data note (a hazard-class change ledger plus an honest evaluation of open screens), not a six-month build.

Research date: 2026-12-18. Labels: VERIFIED (opened today, URL given), INFERENCE, SPECULATION, RECALLED (from memory, not opened). "First analyst" means `K22-dam-risk-screening.md`.

## 1. New existing or in-progress solutions (not in the first sweep)

| Name / URL | What it does | Last activity | Covers of the wedge | Leaves open | Opened? |
|---|---|---|---|---|---|
| Rezatec "Downstream Hazard" platform at NCDEQ, https://www.rezatec.com/case-study-statewide-downstream-hazard-screening-ncdeq/ | Statewide platform for North Carolina's dam safety program: as of mid-2026, more than 7,450 dams and about 1,600 inundation zones in 76 of 100 counties; finds buildings and addresses in inundation extents and buffers and points staff to dams whose downstream exposure may need closer review | Published 2026-09-22 | The regulator use case, in the first analyst's own example state; names hazard creep | Private and paid; the case study reports most value for high- and intermediate-hazard dams; no public list | Yes |
| Rezatec case study, unnamed U.S. state, https://www.rezatec.com/case-study-how-one-state-cut-downstream-hazard-assessment-from-weeks-to-hours/ | Automated workflow that detects year-on-year development change in inundation zones (from hydraulic models or terrain-based screening) and flags dams for follow-up review; states that it does not reclassify | Published 2026-05-22, modified 2026-09-22; product described since 2023-11-16 (https://www.rezatec.com/managing-dam-hazard-in-changing-urban-spaces/) | Same concept, with the same "screen, not a determination" framing | Vendor claims, not independently evaluated | Yes |
| DamIT and DamSafety QGIS plugins, https://github.com/nickdbendickson/damit and https://github.com/nickdbendickson/DWR_Plugins | Open plugins that take an inventory dam to a suggested hazard class: screening flood, LISFLOOD-FP breach run, 19 state or agency rule presets, batch runs; data from NID, NSI, 3DEP, building footprints, NLCD. The North Dakota line has a "Hazard creep watch" that re-classifies a folder of dams on fresh data on a schedule and writes a report of the dams that changed, for review | DamIT created 2026-11-09, v0.14.0 on 2026-12-09, commit 2026-12-17; 0 stars | The engine, with real 2D hydraulics instead of a simplified corridor; the creep-watch concept | An engineer must run it per dam folder; no published national list; no backtest | Yes (READMEs, reference doc, source headers) |
| Domino, https://github.com/debi910/domino-dams | Places every inventory dam on the NHDPlus river network and counts Overture building footprints within 300 m of the 10 km of river below 78,089 dams; flags dams rated below a dam their failure could reach; pre-registered checks; Apache-2.0 | Created 2026-12-07, pushed 2026-12-11; 0 stars | A national downstream-corridor structure count per dam, already public | Not elevation-aware; no ranking of Low or Significant dams; no growth; no reclassification backtest | Yes (README; per-state data files used in section 3) |
| SARRDI, George Mason University capstone, https://github.com/surajbharadwaj1/virginia-dam-triage-system | 0-100 triage score for 2,712 Virginia dams, with an inspection priority list and a "classification campaign list", for a nonprofit client | Spring 2026; 0 stars | A per-state triage list by students | Not downstream-exposure based | Yes (README) |
| State programs' own work | Oklahoma: a federally funded aerial assessment flagged about 600 low-hazard dams; mapping and site visits cut the number needing reclassification to about 30 (StateImpact Oklahoma, 2014-12-11, via https://web.archive.org/web/2020id_/https://stateimpact.npr.org/oklahoma/2014/12/11/state-water-regulator-works-to-reclassify-risks-of-decades-old-oklahoma-dams/). Massachusetts: owners must have an engineer review hazard class at least every ten years (notice dated 2024-02-14, https://www.mass.gov/doc/public-safety-notice-regarding-hazard-creep/download). Maryland: screening-level breach analysis defined in guidance dated 2026-10-05 (https://mde.maryland.gov/programs/water/DamSafety/Documents/2026-10-05,Breach%20Analysis%20Guidance%20v2.pdf) | 2014 to 2026 | The task itself, done in-house | Not national, not public | Yes |
| Kravits et al. 2021 screening model (first sweep had metadata only) | Abstract and code page opened: demonstrated on Massachusetts only; OSF project last modified 2021-10-25 (https://api.osf.io/v2/nodes/vyzh8/); Semantic Scholar shows 4 citations | 2021 | Academic precedent | No sign of adoption | Yes |
| Brazil ANA/LNEC simplified method; England | Brazil's water regulator trains staff in a simplified inundation footprint used only to classify dams by potential damage (snirh.gov.br course pages; SEARCH-RESULT ONLY). In England the Environment Agency itself decides which reservoirs are high risk (https://www.gov.uk/guidance/reservoirs-owner-and-operator-requirements, VERIFIED) | n/a | Official analogues: regulators run the screen themselves | n/a | Partly |

Also seen: consumer lookup sites on the same inventory (https://damlookup.com/, https://www.beforeregret.com/research/high-hazard-dams/, both opened); six more inventory hobby repositories created since June 2026, all with 0 stars; Purdue's NSF-funded I-GUIDE team scaling 2D breach modelling for high-hazard dams on a supercomputer (https://engineering.purdue.edu/CCE/Media/Impact/2026-Spring/aging-dams-rising-dangers, 2026-02-08). Nothing relevant in NSF awards since 2024, the Federal Register since 2025, USAspending (vendor name), arXiv or Hacker News. An ASDSO Dam Safety 2026 session on tracking hazard creep exists (search result); the abstract page returned HTTP 403 and was not worked around.

## 2. Is the headline already public?

Already public (VERIFIED): hazard creep as a national concern (ASDSO Roadmap); AP's 2022 analysis attributes part of the rise in deficient high-hazard dams to states reassessing old dams against new downstream development (https://opb.org/article/2022/05/06/more-than-2200-dams-are-in-poor-condition-posing-danger-to-communities); a regulator quoted by the vendor in 2023 says Colorado added about 80 high-hazard dams through hazard creep in ten years; ASCE's April 2026 advocacy piece repeats the point (https://www.asce.org/publications-and-news/civil-engineering-source/article/2026/04/07/asce-outlines-wrda-2026-water-infrastructure-priorities-with-a-focus-on-public-safety).

Not found: any published count of upgrades and downgrades between April 2024 and December 2026. I reproduced it exactly (598 and 275) from the two public files. It is a file comparison, and it is weaker than it looks: Washington (92 upgrades, 18.9% of its Low and Significant dams), New Mexico (35, 20.5%) and Maryland (25, 10.0%) supply a quarter of all upgrades from 1.3% of the dams, against 0.87% nationally (VERIFIED computation). INFERENCE: those are programme-wide re-evaluations or coding changes, not a development signal.

The "after building" headline is also nearly public. From Domino's published counts: 8,739 dams classed Low in April 2024 have 100 or more buildings within 300 m of the 10 km of river below them, 2,174 have 500 or more, 891 have 1,000 or more (VERIFIED computation on third-party data; a proximity count, not a flood path). Nobody has published that sentence, but anyone can now derive it in an hour. What would be new is only a height- and volume-aware corridor, a growth measure, and a published evaluation.

## 3. Demand, for and against

**Real-data test run today (scripts in the scratch folder, not the repository).** Label: upgraded between the 2024-04-17 and 2026-12-17 inventory files. Score: Domino's corridor building count. Population: 54,651 Low or Significant dams with a count (79% of 68,815), 478 upgrades.
- AUC 0.71 nationally, 0.64 within states. From Low: 0.73. From Significant: 0.53, which is close to no skill.
- Top 10% (5,465 dams) contains 143 upgrades: recall 30%, precision 2.6%, about three times the base rate. Top 1%: precision 2.9%.
- In states that reclassified most, the count barely separates upgraded from unchanged dams: Washington 0.55, New York 0.49, North Carolina 0.65.
- A second check with the National Structure Inventory in a 2.2 km box around 89 upgraded dams and 180 state-matched controls gave AUC 0.59; 22 of the 89 upgraded dams had fewer than 10 structures nearby.
- INFERENCE: (i) upgrades are driven largely by re-study specifics, not by how many buildings are nearby; (ii) the label is positive-unlabelled, so the backtest can measure recall but cannot show that the other 97% of flagged dams are false alarms or missed creep. Oklahoma's hand-checked ratio (about 30 of 600) is the only ground truth found, and it is 5%.

**For.** (a) Done by hand recently: NCDEQ re-checked five recent internal jurisdictional determinations against the platform and used it in 2026 pre-season hurricane exercises (vendor case study); states made 598 upgrades in 32 months; a practitioner-style open toolset for North Dakota rules was written in October to December 2026. (b) Stated need: ASDSO Roadmap; the then ASDSO president, quoted by the vendor in 2023, said there is no formal process for telling an owner or regulator that a house has been built downstream.

**Against.** (b) No testimony, audit recommendation, issue or job ad asking for an outside list was found. New York's Comptroller audited dam safety in February 2025 and followed up in October 2026 (https://www.osc.ny.gov/files/state-agencies/audits/pdf/sga-2027-26f9.pdf): the text has no hit for "hazard creep", "screen" or downstream development, and says nothing on reviewing the 4,369 Class A dams. (c) Natural users are being served by a vendor (North Carolina), by their own tools (North Dakota line), by their own periodic reviews, and by FEMA's agency-only DSS-WISE Lite (live today). An unaffiliated list with roughly 3% demonstrated precision would cost an understaffed program more review time than it saves. (d) Precedents: the 2021 academic screening model shows no uptake; every 2026 independent dam project opened has 0 stars. No dataset by an unaffiliated individual adopted by dam-safety professionals was found.

**First five users (INFERENCE; none contacted).**
1. Texas Commission on Environmental Quality, dam safety engineer: 5,780 Low or Significant dams in the matched files and 53 upgrades. Needs agreement with their own breach studies on dams they already reclassified.
2. Georgia Environmental Protection Division, Safe Dams Program engineer: 4,571 such dams, 23 upgrades, and AUC 0.75 in my test. Needs the hit rate on their own recent reclassifications and a way to mark dams already reviewed.
3. ASDSO staff who maintain the Roadmap statistics: a reclassification ledger is a citable number. Needs a conference paper or peer review.
4. A regional newsroom data reporter (The Nevada Independent audited inventory errors this month; WBUR covered Massachusetts dams in May 2026, search result only): a state subset and code. Needs regulator comment on each named dam before publication.
5. Maintainers of the open tools above: a prior for which dams to screen first and an evaluation harness. Needs a pull request, not a website.

## 4. Timing and durability

- Redundancy within 12 to 24 months is likely. The vendor's roadmap lists automatic refresh from the inventory and planning databases; DamIT reached v0.14.0 one month after its repository was created; Domino could add a Low-hazard ranking in one query. No funded federal national screen was found.
- Upstream data: inventory file dated 2026-12-17 and structure API both answered today (270 queries, 1 error). Only five archived national inventory files exist on the Internet Archive (2024-04, 2024-08, 2026-01, 2026-08, 2026-09; VERIFIED via CDX), so the backtest cannot be extended backwards. Inventory labels contain known state-level errors (first analyst, Nevada).
- Hooks: WRDA 2026 was in committee drafting in April 2026 (ASCE, VERIFIED; current status not checked); tenth anniversary of the Oroville spillway incident in February 2027 and National Dam Safety Awareness Day on 31 May (RECALLED); hurricane season from 1 June.

## 5. Risks to the developer

- **Cost and blame for named owners.** StateImpact reports that reclassification can cost a private owner hundreds of thousands of dollars; 232 of the 598 upgraded dams list a private primary owner (VERIFIED computation). A public dam-level list with about 3% demonstrated precision invites the charge of unsubstantiated claims. Reduce: publish state aggregates and method; share dam-level rows with regulators and newsroom partners first; no owner names; corrections channel.
- **Misreading by residents, buyers and insurers.** Consumer sites already market dam data to home buyers. Reduce: no address lookup, no map of homes "in the path".
- **Security sensitivity.** CISA runs a consequence-based screening method for the dams sector (https://www.cisa.gov/dams-sector-consequence-based-top-screen, search result only). Reduce: coarse bins, small dams only, already-public inputs.
- **Terms.** Inventory and structure data are federal; Overture footprints carry ODbL or CDLA terms; DamIT's licence shows as unspecified on GitHub, so do not copy its code without checking.
- **Political.** A ranked list reads as "the state missed these". Reduce: wording, and report each state's own upgrade rate alongside.

## 6. Pre-mortem

1. **Nobody relies on it (45%).** Regulators with capacity have a vendor or their own tools; those without cannot absorb thousands of low-precision flags. Early signal: no reply from five state programs within four weeks of sending a method note and their state's top 50.
2. **Validation does not convince (30%).** A height-aware corridor and land-cover growth fail to lift the result much above AUC 0.71 or top-decile recall 30%, and precision stays unknowable. Early signal: a two-state pilot in week four.
3. **Overtaken (15%).** The vendor signs more states, or an open tool or newsroom publishes the ranking first. Early signal: a third state case study; a Low-hazard query added to Domino.
Remaining 10%: inventory or structure API changes, coordinate errors.

## 7. Verdict, the version that stands, scores

**NARROWER.** Not killed, because no public national list with a published evaluation exists and the data are open. But the regulator-tool framing is covered, the national corridor count exists, and the backtest the wedge depends on shows modest skill on first contact.

**Version that stands (four to six weeks, then stop or hand over):** (1) a public hazard-class change ledger from archived inventory files, with state anomaly flags; (2) a reproducible evaluation of open downstream-exposure screens against those changes, stating lift, the positive-unlabelled limit and the Oklahoma ratio; (3) state aggregates in public, dam-level rows only to state programs and one newsroom partner, starting with states showing no screening platform; (4) contributed to the existing open tools rather than a new site. Stop rule: if a height- and volume-aware corridor does not clearly beat the 0.71 baseline, publish the negative result.

| Criterion | Score | Reason |
|---|---|---|
| Impact | 2 | Orders review work at about 3% demonstrated precision; decisions stay with state engineers who have other tools |
| Gap | 2 | Vendor platform in use, open engine with creep watch, public national corridor counts; only the public evaluated list is missing |
| Recognition | 3 | A state-level count could earn regional or trade coverage; AP covered the theme in 2019 and 2022 |
| Adoption | 2 | Reporters can use it freely; no evidence regulators would rely on it |
| Sophistication | 3 | Evaluation and data engineering; the harder hydraulics already exist in open tools |
| Feasibility | 4 | The narrowed version is weeks of work at negligible cost |

## 8. What was not checked

- ASDSO Dam Safety 2026 abstracts (HTTP 403) and members-only papers; a New York screening programme for low-hazard dams seen only as a search snippet.
- South Carolina's 2017 low-hazard assessment; Georgia, Texas, Kansas and Nebraska internal practice; why Washington, New Mexico and Maryland changed so many classes.
- Annual NLCD growth as a predictor; an elevation-based corridor; whether upgraded dams differ in storage or height.
- Vendor contract values and any further state customers; the author affiliation of the open plugins.
- Current status of WRDA 2026 and of National Dam Safety Program funding; Virginia Tech's AGU 2026 update (deformation, outside the wedge).
- Brazil's method documents (search results only); Spain and France (literature searches returned nothing relevant).

## 9. Search log

- **WebSearch (9 of 9; 2 extended):** statewide low-hazard screening and hazard creep; DSS-WISE Lite 2026 status; Kravits tool adoption in Colorado; exact title of the vendor case study; New York hazard-creep screening (two queries); hazard creep 2026 analyses (extended); AP analyses of reclassification; national automated screening of all inventory dams (extended).
- **Firecrawl (5 of 5):** ASDSO papers on statewide screening; 2025-2026 conference abstracts; Portuguese (Brazil) twice; exact phrase from the 2026 session (no results).
- **GitHub (9 searches):** downstream exposure and inundation; "hazard creep" (repositories and code); "hazard classification" pushed since mid-2025; "National Structure Inventory" dam; breach HAND NID; low-hazard dams and buildings; inventory repositories created since June 2026. Plus README and file reads for eight repositories.
- **Crossref (9):** hazard creep; screening tool; reclassification; portfolio risk; Portuguese, Spanish and French queries; three DOI lookups. **OpenAlex:** refused (shared daily budget). **Semantic Scholar (2), arXiv (2), NSF awards (7), Federal Register (1), USAspending (1), Zenodo (4), ArcGIS Online (3), Hacker News (3), OSF (1), Internet Archive CDX and availability (3).**
- **Read directly:** three vendor pages; DSS-WISE; ASDSO Roadmap; ASCE; Purdue; AP via OPB; StateImpact via the Internet Archive (live site timed out); Massachusetts, Maryland, New York Comptroller, Montana, ORNL and Columbia PDFs; gov.uk; two lookup sites.
- **Data:** two national inventory files (current and 2024-04 archive), 48 per-state files from the Domino repository, 270 structure-inventory queries.
