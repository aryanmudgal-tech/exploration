# K13: Device adverse-event reporting-quality scorecard (late, batched, misclassified reports) and recall ageing

**Verdict: WOUNDED, confidence medium.** No maintained tool, free or paid, publishes report lateness for FDA device adverse-event reports, and the data are public and sufficient. But a 2025 BMJ paper already delivered the headline and the named ranking with public code, the "scorecard of firms" and "misclassified deaths" parts carry real accuracy and accusation risk, and nobody has been found asking for a continuous tool. A narrower wedge (a receipt-month "old-report burst" monitor by device, linked to recalls) avoids these problems.

Research date: 2026-12-18. Evidence labels: VERIFIED = source opened today; INFERENCE = reasoned from verified facts; SPECULATION = guess. Sources marked [OPENED] or [SEARCH-RESULT ONLY].

## 1. The idea as tested (and the surviving wedge)

**As framed:** an open pipeline over all MAUDE reports that scores manufacturers and devices on reporting quality (share late against the 30-day rule, batch dumps, missing dates, deaths filed as injury or malfunction via a language-model classifier), plus a recall "ageing ledger" (time to classify, time to terminate).

**Surviving wedge:** a continuously updated, receipt-month monitor of *old reports arriving at FDA*: for each month and product code, how many manufacturer reports carried a manufacturer-awareness date more than 30 and more than 180 days before FDA receipt, with burst detection, the share with no awareness date, and a join to recall records (did a burst precede or coincide with a recall?). Unit of analysis is device type and reporting site, with firm context attached. No league table, no "violation" language, no language-model reclassification of deaths in the first version. Recall ageing stays as a small secondary module framed as an FDA-backlog measure, not a firm measure.

## 2. Sweep for existing solutions

### (a) Government systems

| Name / URL | What it does | Last activity | Covers | Leaves open | Opened? |
|---|---|---|---|---|---|
| openFDA device event API, https://api.fda.gov/device/event.json | Raw reports, count queries | last_updated 2026-12-09 | Raw material only | No lateness view | [OPENED] |
| FDA MDR data files, https://www.fda.gov/medical-devices/medical-device-reporting-mdr-how-report-medical-device-problems/mdr-data-files | Monthly bulk zips | "Content current as of 11/16/2026" | Raw material | Same | [OPENED] |
| FDA AEMS, https://www.fda.gov/safety/fda-adverse-event-monitoring-system-aems | Unified adverse-event system and public dashboard | Page current 2026-03-11 | Consolidation and faster publication | Page text says nothing about submitter timeliness; device data "will become available" in 2026 per the MDR files page | [OPENED]; dashboard itself not opened |
| FDA MAUDE search, accessdata.fda.gov | Report search | n/a | Search | Automated request refused (redirect to "abuse-detection-apology", HTTP 404): access limitation | Refused |
| GAO-26-107619, https://files.gao.gov/reports/GAO-26-107619/index.html | One-time recall analysis FY2020-24 | 2025-12-08 | Recall ageing statistics once | Not updated; mentions "incomplete and untimely reporting" only by reference to past work | [OPENED] |
| FDA warning letters | Case-by-case enforcement | A vendor blog reports a warning letter dated 2026-10-07 citing two late malfunction reports (124 and 249 days) | Individual cases | No aggregate view | Secondary source [OPENED]: https://www.atlas-compliance.ai/blog/fda-maude-database ; FDA letter itself not opened |

VERIFIED: nothing found that FDA has announced, funded or dated to publish late-reporter statistics. The BMJ authors wrote that FDA "has previously been reluctant to pursue strategies that involve singling out violative manufacturers" (PMC11898541 [OPENED]).

### (b) Commercial products

| Name / URL | What it does | Last activity | Covers | Leaves open | Opened? |
|---|---|---|---|---|---|
| Device Events, https://www.deviceevents.com/software-features/ | Paid MAUDE search, keyword metrics, trend charts, monthly email alerts | © 2026 | Search and alerts | Feature list has no lateness, awareness-date or batch analysis; login required, price not shown | [OPENED] |
| Basil Systems, https://www.basilsystems.com/ | Enterprise regulatory and safety intelligence | 2026 | Industry analytics | Demo-gated; no public lateness product visible | [OPENED] home page only |
| Atlas Compliance, https://www.atlas-compliance.ai/blog/fda-maude-database | Paid Form 483 and inspection database; says Part 803 is cited on 2,219 of 10,321 device 483s (2013 to July 2026) | 2026-11-06 | Inspection-found reporting failures by facility | Different lens (inspections, not report dates); paid | [OPENED] |
| ClearDocket, https://cleardocket.paran.app/ | 510(k), recalls and 12-month MAUDE count surges; free tier, $49/month Pro | Updated 2026-12-18 | Count surges, recall list | No lateness, no recall ageing | [OPENED] |
| Redica, Rimsys, ECRI, hospital recall-management services | Regulatory intelligence, recall alerts | n/a | Hospital and industry workflows | Not checked | Not opened (from coordinator leads, UNVERIFIED) |

### (c) Open-source projects

15 GitHub searches (log in section 13). VERIFIED: dozens of small MAUDE dashboards and classifiers, nearly all with zero stars, none computing lateness. Closest:

| Repo | What | Pushed | Relevance | Opened? |
|---|---|---|---|---|
| benedict-brunker/medical-device-recall | Recall prediction; computes a manufacturer-received lag feature | 2026-08-15 | Uses the lag as a model feature, no public view | README and one wiki page [OPENED] |
| abenison-crypto/maude-analyzer | Local DuckDB/Streamlit analyzer for spinal cord stimulators | 2026-02-08 | Local tool, single device family | README [OPENED] |
| DDavid0414/device-recall-disclosure | Links Class I recalls to SEC filings | 2026-09-12 | Adjacent (disclosure lag, not report lag) | README [OPENED] |
| ChazY11/medradar (460 stars) | Device intelligence site | 2026-12-19 | No lateness terms in README | README grep [OPENED] |
| HazyResearch/icij-maude | Weakly supervised MAUDE classification for ICIJ | 2019-11-25 | Dead predecessor for the classification part | Search result only |

Code search for `"date_manufacturer_received" timeliness` returned 0 results.

### (d) Academic work

| Work | What | Date | Covers | Leaves open | Opened? |
|---|---|---|---|---|---|
| Everhart et al., BMJ, doi 10.1136/bmj-2024-081518, https://pmc.ncbi.nlm.nih.gov/articles/PMC11898541/ | 4,432,548 initial manufacturer reports, Sept 2019 to Dec 2022: 71.0% on time, 4.5% 31-180 days, 9.1% over 180 days, 15.5% missing or invalid dates; names the ten manufacturers with most late reports; documents bunching | 2025-03-12 | The core analysis, once | Ends December 2022; not updated | [OPENED] |
| Its data and code, https://data.mendeley.com/datasets/mydr3vdzcr/1 | Stata do-files and datasets, CC BY 4.0 | 2025-02-03, version 1 | Replicable method | Static | [OPENED] |
| BMJ summary-report study, doi 10.1136/bmj-2026-100812 | 6,308 summary reports (July 2019 to June 2025); 55% past the 30-day deadline | 2026-10-14 | Summary reports | One-off | Press release [OPENED] |
| Lalani et al., JAMA Intern Med, doi 10.1001/jamainternmed.2021.3942 | Deaths reported in non-death categories | 2021 | Misclassification by manual review | One-off sample | Europe PMC record only |

VERIFIED via Europe PMC: 19 papers cite the BMJ study; all are device-specific MAUDE analyses or commentary, none is a tracker. The BMJ paper reports "Funding: None".

### (e) Independent developers

Two Show HN posts: "An AI pipeline to find anomalies in FDA medical device reports" (2025-12-27, 2 points; site did not respond today, one Wayback snapshot from 2025-12-27) and ClearDocket (2026-12-16, 1 point). Neither addresses lateness. INFERENCE: hobby interest in MAUDE is high and attention is low; another generic dashboard would be invisible.

### (f) Nonprofits and journalism

| Name | What | Date | Opened? |
|---|---|---|---|
| ProPublica / Pittsburgh Post-Gazette "With Every Breath", https://www.propublica.org/article/fda-defective-device-recalls-gao-report | Investigation of withheld complaints for one manufacturer's breathing machines; prompted the GAO request | 2023 to 2025-12 | [OPENED] |
| ICIJ International Medical Devices Database, https://medicaldevices.icij.org/ | 120,000+ recalls and safety notices; last data addition described is 2019-11-25 | 2019 | [OPENED] |
| AHCJ tip sheet on the BMJ study, https://healthjournalism.org/blog/2025/05/medical-device-manufacturers-often-delay-reporting-adverse-safety-events-study-says/ | Tells reporters the study exists; suggests story ideas | 2025-05 | [OPENED] |
| KFF Health News "hidden reports" series | Alternative summary reporting | 2019 | Not opened (from memory, UNVERIFIED) |

No newsroom or nonprofit tracker of late reports found.

### (g) Non-U.S.

- EU: the EUDAMED vigilance module is not yet mandatory; no Official Journal notice has been published for it (MedFortis explainer [OPENED], https://www.medfortis.org/blog/eudamed-vigilance-module; BfArM page says manufacturers will report via EUDAMED at a date still to be announced [SEARCH-RESULT ONLY]). INFERENCE: EU report-level vigilance data are not public, so no analogue can exist there yet.
- German search (Vorkommnismeldungen, Meldefrist, verspätet) and French search (matériovigilance, déclarations tardives): only regulator guidance and BfArM aggregate statistics; no timeliness scorecard.
- Health Canada medical device incidents landing page returned HTTP 200 (https://hpr-rps.hres.ca/mdi_landing.php [OPENED], fields not examined). TGA DAEN page timed out. An Israeli national reporting study (2026) appeared in Europe PMC [SEARCH-RESULT ONLY].

## 3. Why has nobody done this?

1. **The regulator will not rank firms.** VERIFIED from the BMJ discussion. Holds.
2. **Academics published and moved on.** VERIFIED: code is static since February 2025.
3. **Vendors sell search to industry and lawyers.** VERIFIED for Device Events' feature list.
4. **Context problem.** VERIFIED: one manufacturer told MedTech Dive that its late reports came from a retrospective review of 2 million service records after a 2020 inspection, "not delayed reports from customer complaints" (https://www.medtechdive.com/news/bmj-medical-device-adverse-events-late-reporting/742781/ [OPENED]). A raw lateness count cannot tell remediation from concealment. This is the strongest reason a naive scorecard should not be built.
5. **No evident buyer or user.** Nobody found requesting a continuous tool (section 6).
6. **Dead predecessors:** small GitHub projects from 2016 and 2019; none attempted lateness.

## 4. Data reality (opened today)

- **openFDA device event**: HTTP 200, JSON, 27,115,485 records, last_updated 2026-12-09, latest date_received 2026-11-30. Bulk export: 380 partitions, about 19,031 MB (download.json, export date 2026-12-18). Licence: CC0 unless marked; terms at https://open.fda.gov/terms/ [OPENED]. No key needed for light use; api.fda.gov has no robots.txt (404).
- **FDA MDR bulk zips**: page lists mdrfoithru2025.zip (about 700 MB compressed, 23,636,521 records) and current-year file (3,216,872 records). Not downloaded.
- **Date fields**: `date_manufacturer_received` (awareness) and `date_received` (FDA receipt) both present, so lateness is computable. VERIFIED.
- **Small real queries** (count endpoint; unvalidated API counts, manufacturer-supplied dates):
  - Manufacturer reports received 2026-01-01 to 2026-11-30: 3,287,803. With no awareness date: 431,929 (13.1%). With an awareness date on or before 2025-06-30, so at least six months old on arrival: 366,174 (11.1%), of which 356,363 malfunction, 9,262 injury, 353 death (3.0% of the 11,837 death reports from manufacturers in the period).
  - Bursts are visible: such old reports were 62,057 in January, 16,621 in October and 73,568 in September 2026 (18% of that month's manufacturer receipts).
  - Cohort view: of 99,684 initial manufacturer reports with awareness in January 2024, 23,043 (23.1%) reached FDA on or after 2024-03-15 and 22,071 on or after 2024-08-01; 3,997 of them arrived as late as September 2026.
  - Right-censoring trap: the January 2026 cohort shows only 5.8% late so far, which is not comparable because late reports keep arriving for years. INFERENCE: a live scorecard must be receipt-based, not cohort-based.
- **Name consistency is poor.** One device maker appears under at least 13 name strings in 2024 (the two largest with 39,381 and 11,512 reports). The seven-to-ten-digit prefix of `report_number` is a registration number in the sampled records, which gives a better grouping key. INFERENCE: entity resolution is required and is the main engineering task.
- **Summary flags**: only 590 of the 366,174 old reports carry summary_report_flag Y; `exemption_number` cannot be counted through the API. FDA's malfunction summary reporting programme (quarterly reporting for eligible product codes) was not verified today; its effect on "lateness" is an open methodological question.
- **openFDA device recall**: 60,043 product-level records, last_updated 2026-12-18. 14,906 are "Open, Classified"; 1,960 of those were initiated before 2022. `event_date_terminated` is present on terminated records (one example: initiated 2015-05-20, terminated 2026-11-03).
- **Platform risk**: FDA says MAUDE data "will become available" in AEMS in 2026; an industry note says FDA expected to replace MAUDE by 2026-07-20 (Emergo [OPENED]). VERIFIED that openFDA and the bulk page were still being updated in November to December 2026. Whether these feeds persist after migration is unresolved.

## 5. Legal, terms-of-use and ethical risks

- Terms: CC0 data; attribution requested; FDA disclaimer that results are unvalidated. No barrier.
- Personal data: narratives are FDA-redacted; the monitor does not need narratives. The API exposes manufacturer contact-person name fields, which must not be republished.
- **Accusation risk (main risk).** "Late" is a legal conclusion under 21 CFR 803; the public dates are self-reported and can be wrong; the paper notes MAUDE does not distinguish five-day from 30-day reports; retrospective reviews and permitted summary reporting produce old dates legitimately. A ranking of "worst late reporters" from a non-peer-reviewed side project would be hard to defend. Defensible framing exists: "reports FDA received more than N days after the awareness date the manufacturer supplied", by device type, with every firm's public explanation linked.
- Misclassified-death scoring: a narrative that mentions a death is not proof the report category is wrong. A language-model label attached to a firm name is an accusation without clinical adjudication. Drop from the first version.
- Misuse: litigation marketing and short-selling narratives. Mitigation: publish methods, caveats and denominators.

## 6. Demand reality and first five users

- VERIFIED: BMJ authors say FDA "or other government and non-government organizations could publish a similar list".
- VERIFIED: two senators' 2023 request to GAO followed reporting on untimely adverse-event reports (https://www.durbin.senate.gov/newsroom/press-releases/durbin-blumenthal-call-on-gao-to-review-fdas-oversight-of-medical-device-recalls [OPENED]); GAO's 2025 report covered recalls and did not quantify report timeliness.
- VERIFIED: an expert-witness interview on a vendor podcast treats late reporting as a litigation issue (Greenlight Guru [OPENED]).
- NOT FOUND: any hospital, agency, newsroom or advocacy group saying it would use a third-party lateness tool; any job ad or forum request.
- Plausible first five (INFERENCE, none confirmed): (1) the health-policy research groups behind the BMJ papers; (2) device reporters at trade and investigative outlets (MedTech Dive, STAT, KFF Health News, ProPublica); (3) Senate oversight staff who requested the GAO review; (4) plaintiffs' and defence litigation analysts; (5) patient-safety organisations. Today they run one-off scripts, read MAUDE by hand or buy search tools. Hospital value-analysis committees are unlikely users: no evidence that purchasing decisions turn on reporting lateness.

## 7. Still unresolved in December 2026?

- Late reporting: yes. Today's query shows 11.1% of 2026 manufacturer receipts carried awareness dates at least six months old.
- FDA publication of late-reporter lists: none found.
- AEMS: launched 2026-03-11 for other products; device migration status unclear; it targets faster publication, not submitter lateness.
- GAO-26-107619: both recommendations "Open" with HHS comments dated June 2026 (WebFetch summary of https://www.gao.gov/products/gao-26-107619; direct request returned 403).
- Enforcement: at least one 2026 warning letter cites late reports, per a secondary source.

## 8. Solo feasibility and cost

- Pipeline: bulk JSON or zips to Parquet with DuckDB on a laptop (about 19 GB raw), monthly refresh, static site. Under $30 a month.
- Risks: entity resolution of names and registration numbers; handling base-record changes (the monthly "change" file had 3,961,436 rows); denominators for permitted summary reporting; AEMS feed changes; burst statistics that are not fooled by ordinary month-end batching.
- Time: about 3 to 4 months to a credible first version of the wedge at 10 to 15 hours a week. Adding validated death reclassification would add months and clinical review.

## 9. Recognition and strongest substantiable headline

- Prior coverage: the BMJ paper was covered by MedTech Dive, RAPS, HealthDay, AHCJ and others (search results; MedTech Dive and AHCJ opened). ProPublica covered the GAO recall report.
- Strongest headline supportable today: "FDA received more than 366,000 device problem reports in the first 11 months of 2026 that manufacturers' own dates show they had known about for at least six months." Needs replication on bulk files and the caveats in section 5 before publication.
- INFERENCE: trade press is plausible at launch; national coverage would need a specific device where a burst preceded a recall.

## 10. Verdict and reasoning

Not KILLED: no existing tool covers the core job (sweep of seven categories), data are public under CC0 and the phenomenon is visible in minutes, a solo build is realistic, and FDA has shipped no fix.

Not SURVIVES as framed, for four reasons: (1) the peer-reviewed paper already published the ranking and the headline, so a scorecard is mostly an update; (2) a firm league table and language-model death reclassification risk unsubstantiated accusations, and one named firm has already given a public, plausible alternative explanation; (3) demand for a continuous tool is asserted by the paper's authors but not evidenced from any user; (4) cohort-based "live" lateness is statistically misleading because of right-censoring.

The wedge in section 1 avoids (2) and (4), adds something the paper does not have (currency, burst alerts, recall linkage) and keeps cost low. Problems (1) and (3) remain as adoption risk. Recall ageing alone is low novelty (GAO did it; hospitals have paid tools) and should stay a minor module.

## 11. Re-scored rubric (wedge)

- impact 3: transparency and triage for a professional niche; indirect path to decisions.
- gap 4: one-off paper and paid search tools leave continuous monitoring uncovered.
- recognition 3: trade press likely; national needs a device-specific finding.
- adoption 3: usable with no permission, but no user has asked; needs a champion.
- sophistication 3: entity resolution, change handling and burst statistics; solid data engineering.
- feasibility 4: 3 to 4 months, under $30 a month; AEMS feed risk.

## 12. What was not checked

- The AEMS public dashboard itself (whether device data and any lag fields are live).
- FDA's warning-letter database and the cited 2026 letter at source.
- The BMJ appendix and Stata code in detail; how follow-up reports alter the awareness date in base records.
- FDA's malfunction summary reporting programme rules and eligible product codes (guessed URL returned 404; not pursued).
- Device Events, Basil, Redica, Rimsys and ECRI behind their logins or demos.
- TGA DAEN and MHRA; Health Canada fields.
- Whether GAO has further work under way on adverse-event reporting timeliness.
- Bulk-file replication of the API counts.

## 13. Search log

**WebSearch (7 of 7, none refused):** (1) MAUDE late reports tracker/dashboard/scorecard 2026; (2) FDA response, enforcement, AEMS replacement; (3) AEMS medical devices MAUDE migration 2026; (4) late MDR ranking with Device Events, Basil, Redica; (5) senators or Congress letters on late reports; (6) recall termination backlog tracker; (7, extended) public tracker of late reporters, 2026 warning letters, post-BMJ newsroom analysis.

**Firecrawl (4 of 4):** (1) late reporting MAUDE tracker by manufacturer; (2) German: Vorkommnismeldungen Meldefrist verspätet Auswertung BfArM (country DE); (3) French: matériovigilance déclarations tardives fabricants ANSM (country FR); (4) EUDAMED vigilance module date, TGA DAEN, Health Canada timeliness.

**GitHub (15 of 15):** repositories: "MAUDE adverse event"; "MAUDE late reporting" (0 results); "openfda device event timeliness" (0); "medical device recall tracker"; "MAUDE dashboard"; "MDR late reports FDA manufacturer" (0); "maude in:name stars:>5"; "openfda device recall"; "MAUDE reporting delay OR lateness"; "FDA medical device adverse event reporting compliance scorecard" (0). Code: date_manufacturer_received + date_received + late (68); upper-case variant + days (16); date_manufacturer_received + timeliness (0); event_date_terminated + event_date_initiated + days (17); date_manufacturer_received + "30 days" + MAUDE (1).

**Hacker News (4):** MAUDE FDA; medical device adverse event; medical device recall; openFDA device.

**Scholarly:** OpenAlex 4 queries refused (shared daily budget exhausted); Europe PMC 3 searches, 1 citation list, 1 title lookup; NIH RePORTER 1 (0 results); Federal Register 1 (0 results).

**Direct data queries:** about 45 openFDA count requests (device event, recall, enforcement, download.json).

**Pages opened:** about 30 (listed above). Refusals recorded: accessdata.fda.gov MAUDE search (abuse-detection page), gao.gov product page via curl (403), morganlewis.com (403), fda.report (403), tga.gov.au (timeout).
