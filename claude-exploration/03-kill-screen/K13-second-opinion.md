# K13 second opinion: monitor of late-arriving manufacturer reports of medical-device problems

**Verdict: NARROWER, confidence medium.** Nobody publishes how old device reports are when they reach FDA, so the wedge is not covered. But the "burst monitor" framing does not survive contact with the data: the bursts are few, very large, tied to a handful of named firms, and most of them are declared by the firms themselves, in the report narratives, as retrospective reviews. What stands is smaller and simpler: a sourced ledger of retrospective-filing waves plus an annual age-on-arrival series, launched as one reproducible finding rather than as a continuous monitoring tool.

Research date 2026-12-18. Labels: VERIFIED = opened today (URL given); INFERENCE = reasoned from verified facts; SPECULATION = guess. All openFDA figures are unvalidated API counts built on dates the manufacturers supplied.

## 1. New existing or in-progress solutions

| Name / URL | Category | What it does | Last activity | Covers of the wedge | Leaves open | Opened? |
|---|---|---|---|---|---|---|
| Zhou, Kinard, Tingley, Redberg, BMJ, doi 10.1136/bmj-2026-100812 (Europe PMC record 42875046) | Academic, with the founder of the paid search vendor Device Events as co-author | 6,308 summary reports, July 2019 to June 2025; 55% past the 30-day deadline | 2026-10-14 | Timeliness of summary reports, once | Individual reports; no recurring output | Abstract opened; full text refused (HTTP 403) |
| ICIJ Implant Files article on that study, https://www.icij.org/investigations/implant-files/medical-device-makers-have-gotten-worse-at-disclosing-when-their-products-harm-people-new-study-finds-the-fda-let-them/ | Newsroom | Reports the study; no own data analysis described | 2026-11-20 | Shows live newsroom interest | No tracker, no lateness figures of its own | Opened (WebFetch summary) |
| anton-schedel/maude-recall-risk, https://github.com/anton-schedel/maude-recall-risk | Academic (master thesis, TU Munich), in progress | Links MAUDE reports to later recalls with language-model judges; monthly recall-risk list | Created 2026-11-18, pushed 2026-12-17 | The recall-join module | No report-age measure | README opened |
| Mohanbabu82/aegis-md-recall-benchmark, https://github.com/Mohanbabu82/aegis-md-recall-benchmark | Open source | Benchmark linking MAUDE reports to later Class I recalls | Created 2026-11-23 | Recall join | No report-age measure | README opened |
| krishna6116/Medical-Device-Quality-Copilot, https://github.com/krishna6116/Medical-Device-Quality-Copilot | Independent developer | Poisson rule flags months with unusually many reports per product and company; recall context | Created 2026-11-21 | Count-burst detection | Counts only, five device types, no awareness dates | README opened |
| cjburgoyne/maude-lakehouse, https://github.com/cjburgoyne/maude-lakehouse | Open source | Change-detecting ingestion of the FDA bulk files | Created 2026-11-24 | Plumbing | No analysis layer yet | README opened |
| MAUDE-Atlas preprint, doi 10.21203/rs.3.rs-11789568/v1; PyMAUDE, doi 10.3998/mjm.12831 | Academic datasets and tooling | Deduplicated derivative of 25.7 million reports; Python library for local analysis | 2026-11-23; 2026-12-03 | Infrastructure a rival could build on | Abstract mentions no lateness measure | Crossref records opened |
| seal.run MAUDE explorer, https://seal.run/tools/fda-maude-explorer/manufacturer/dexcom-inc ; Aidan-Gersh/altdata-trackers (GitHub) | Commercial page; investor "alternative data" scripts | Per-firm report counts; a device-complaint signal for stock pitches | 2026-11-25; 2026-12-18 | Counts by firm | No lag, no retrospective flag | Page (WebFetch) and README opened |

VERIFIED negatives: GitHub repository searches for "MAUDE reporting lag", "medical device report awareness date", "adverse event reporting delay FDA device manufacturer", "FDA MDR 803 timeliness" returned 0; code search for `date_manufacturer_received` with "retrospective" returned 0. Federal Register search for "medical device reporting" with timeliness terms since 2025-06 returned 0 documents. NIH RePORTER returned one device-surveillance project (UTHealth, OT2OD038051, a multi-source "digital twin" framework), whose abstract does not address report timeliness. Spanish-language and Japanese-language searches found no analogue; no regulator outside the U.S. was found publishing both an awareness date and a receipt date per report.

Access limitations (recorded, not worked around): deviceevents.com now returns a CAPTCHA page, including its Internet Archive copy of 2026-08-22; bmj.com 403; gao.gov product page 403; the FDA bulk-file server at accessdata.fda.gov returned an "FDA Apology" abuse-detection page for mdrfoiadd.zip.

INFERENCE: the recall-linkage and count-surge parts of the wedge are now crowded with late-2026 student and hobby projects. The only part nobody has built is age on arrival.

## 2. What is already public about the headline finding

Already public (VERIFIED, NCBI E-utilities copy of PMC11898541): the 2025 BMJ paper reported the lateness distribution for 2019 to 2022, named the largest late reporters, and described bunching, including a glucose monitor whose late reports were nearly all released in March 2021, the month of a recall. It also says FDA has been reluctant to single out firms and that "other government and non-government organizations could publish a similar list". I found no use of the word "retrospective" in its body text (one hit, in a reference title).

Not found in public (two web searches restricted to trade and investigative outlets, one open search, one Firecrawl search): any report on the 2026 figures. What the data show today (VERIFIED, https://api.fda.gov/device/event.json):

- Of the 366,174 manufacturer reports received January to November 2026 with an awareness date on or before 2025-06-30, 270,939 (74%) sit in four product codes (QBJ, QLG, PZE glucose sensors; OSR pacemaker non-implanted components).
- 193,942 of the 366,174 (53%; 66% of those with any narrative text) contain the word "retrospective". Sampled narratives from one glucose-sensor maker say the complaint "has been reassessed as reportable upon retrospective review associated with a CAPA"; sampled narratives from a cardiac-device maker say the report is "submitted due to retrospective review". This is a keyword count, not a validated classification.
- For reports naming one glucose-sensor maker (Abbott Diabetes Care), monthly reports at least about six months old on arrival were 0 to 79 in every month from January 2024 to March 2026, then 23,928, 30,288, 33,354, 15,314, 66,734 and 62,587 in April to September 2026 (232,205 in total), then 22 in October. FDA's warning letter to that firm's Alameda site is dated 2026-01-23 and cites quality-system violations; it contains no medical-device-reporting citation (VERIFIED, https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/abbott-diabetes-care-inc-722046-01232026). I draw no conclusion about cause.
- The January 2026 burst is a second glucose-sensor maker (Dexcom): 55,838 reports in one month, almost all with 2025 awareness dates; the sampled manufacturer narratives read only "(B)(4)" and no "retrospective" wording was found.
- Same fixed-cut measure by receipt year: 2022: 234,236 (82% with "retrospective"); 2023: 71,532; 2024: 69,608; 2025: 91,066; 2026 through November: 366,174. Each year is dominated by two to five firms.

What would be new: the 2026 total, that it is the highest of the five years checked, the share that firms themselves label retrospective, and the dated sequence of enforcement action and filing wave. What is not new: that late reports arrive in batches around recalls and inspections.

INFERENCE: the first analyst's suggested headline ("366,000 reports manufacturers had known about for six months") would mislead if published without the retrospective-review share. Most of these were, by the firms' own account, complaints first judged not reportable and later reassessed.

## 3. Demand, for and against, and first five users

For:
- VERIFIED: the senators' letter to GAO of 2023-12-13 asks, as question 8, for "data, including the number of adverse events not submitted in a timely manner" (https://www.durbin.senate.gov/imo/media/doc/letter_to_gao_refdaoversightofmedicaldevicerecallsfinal.pdf). GAO-26-107619 states its scope as the recall process only and mentions untimely reporting in one footnote to past work (https://files.gao.gov/reports/GAO-26-107619/index.html). The requested number has not been supplied in that report.
- VERIFIED: people did this by hand in 2025 and 2026: the 2025 BMJ group (Stata, static), the 2026 BMJ summary-report group, and Hunterbrook Media, which scraped glucose-monitor reports for a September 2025 article (https://newsletter.hntrbrk.com/p/dexcoms-fatal-flaws).
- VERIFIED: patient and consumer stakeholders in FDA's user-fee consultations (October 2025 to March 2026 minutes, fda.gov/media/189750 and following) raised postmarket surveillance resources repeatedly.

Against:
- NOT FOUND: any request for a continuing tool, in issue trackers, forums, job ads, hearings or the user-fee minutes. Report timeliness is not mentioned in the draft MDUFA VI commitment letter (fda.gov/media/193465, text searched).
- VERIFIED: the founder of the paid incumbent co-authored the 2026 timeliness study. INFERENCE: reporters already have an expert with a proprietary tool, and that vendor could add an age-on-arrival view quickly.
- INFERENCE: the finding is reproducible with a dozen API calls, so a newsroom or the BMJ group can take the story without adopting anyone's tool. After the first story the monitor would show perhaps three to six events a year.
- Precedents. Adopted: Device Events (individual former FDA analyst, used by journalists; STAT 2023, search result only). Died or stalled: ICIJ's International Medical Devices Database (page still up, no update described since 2019); the 2025 Show HN anomaly pipeline (first analyst). Cautionary: OpenVAERS, a private re-presentation of a federal adverse-event database that Wikipedia describes as misrepresenting the data (Wikipedia search API).

First five users (INFERENCE; none contacted):
1. The WashU, Yale and UCSF authors of the 2025 BMJ paper: an update beyond December 2022 with narrative flags. They would need code that reproduces their published 2019 to 2022 figures.
2. ICIJ's Implant Files reporter (article of 2026-11-20): a follow-up on individual reports. Needs record-level links to FDA pages and firm responses.
3. Trade reporters who covered the January 2026 warning letter (MedTech Dive, Fierce Biotech): the filing wave that followed. Needs independent replication and company comment.
4. Staff of the Senate offices behind the 2023 GAO request: the number they asked for, ahead of the 2027 user-fee reauthorization. Needs a methods memo and the caveats.
5. The Association of Health Care Journalists (2025 tip sheet on the BMJ study): a dataset reporters can localize by device. Needs an academic or former regulator vouching for the method.

## 4. Timing and durability

- VERIFIED: the device user-fee authority expires 2027-09-30; FDA held its public meeting on the draft agreement on 2026-08-05 (https://www.federalregister.gov/documents/2026/07/08/2026-13778/medical-device-user-fee-amendments-public-meeting-request-for-comments). INFERENCE: congressional hearings in the first half of 2027 are the natural hook.
- VERIFIED: FDA's MDR data files page, current as of 2026-11-16, still says MAUDE data "will become available" in AEMS in 2026; the AEMS page (current 2026-03-11) describes limitations only for drugs and biologics. openFDA device events: last_updated 2026-12-09. An October 2026 third-party guide says device migration and export semantics were not verifiable (https://intuitionlabs.ai/articles/maude-to-aems-data-reconciliation-guide, WebFetch summary). Feed continuity after migration is unresolved.
- Redundancy within 12 to 24 months: FDA publishing late-reporter statistics, unlikely (INFERENCE from the BMJ quotation). An academic refresh or a vendor feature, plausible (SPECULATION, perhaps one in three).

## 5. Risks to the developer

- Naming is unavoidable. Two glucose-sensor product codes are essentially two firms; "device level, no league table" does not prevent readers from reading it as a firm ranking. Reduce by quoting each firm's own narrative wording, linking every count to FDA records, and never using "late", "violation" or "concealed" as the site's own words.
- Misreading. Retrospective filings can reflect remediation. Summary-reporting eligibility matters: VERIFIED that openFDA's classification endpoint carries a `summary_malfunction_reporting` flag (glucose sensors "Ineligible"; walkers, wheelchairs and blood-pressure monitors "Eligible"), so eligible codes can be shown separately.
- Market use. VERIFIED: an investor-affiliated newsroom disclosed a short position alongside its MAUDE analysis, and a public stock-pitch toolkit tracks device complaints. A burst feed will be used this way. Reduce with delayed, annotated releases rather than alerts.
- Data and terms. openFDA is CC0 with an "unvalidated" disclaimer; manufacturer contact-person fields must not be republished; FDA's bulk server refused automated download today, so the pipeline should use openFDA's own download partitions.
- Base records keep the initial awareness date and store follow-up dates separately (VERIFIED on four sampled records), which removes one method worry, on a small sample.

## 6. Pre-mortem

1. One story, then silence (about 40%). The finding is used once; nobody returns to a monitor with a few events a year. Early signal: no researcher or reporter engages with a two-page draft of the 2026 finding within a month.
2. Overtaken or cut off (about 25%). The BMJ group, the vendor or a newsroom publishes the same update, or the AEMS migration changes the date fields. Early signal: a new version of the Mendeley dataset, a vendor post, or an openFDA notice.
3. Credibility failure (about 20%). A firm disputes a figure, coverage calls the filings "violations", or API counts diverge from FDA's bulk files. Early signal: failure to reproduce the BMJ 2019 to 2022 numbers within a few percent.

## 7. Verdict, the version that stands, scores

**NARROWER.** Not killed: no existing or announced product measures age on arrival, the data are public, and there is an explicit congressional data request that remains unanswered in GAO's 2025 report. Not holding as framed: burst detection is unnecessary (bursts are obvious and few), the device-level framing does not avoid naming firms, the recall module is duplicated elsewhere, and the first analyst's headline omits that most old reports are declared retrospective reviews.

**Version that stands:** a "retrospective-filing ledger". For each large wave of old-on-arrival reports since 2019: reporting site (registration-number prefix), product code, receipt window, count, age distribution, share of narratives in which the firm states a retrospective review or corrective action, summary-reporting eligibility, and dated links to FDA warning letters and recalls for the same site or product. Plus one annual age-on-arrival series. Publish first as a reproducible report on 2026, checked by an academic or reporter before release; keep a quarterly refresh as a by-product. Drop recall ageing.

Scores: impact 3 (transparency for a niche; indirect route to decisions). Gap 3 (method and pattern are published with code through 2022; currency, narrative flags and enforcement linkage remain). Recognition 3 (trade and investigative-nonprofit press plausible on the 2026 finding; national coverage would need a newsroom to re-run it). Adoption 3 (usable without permission and matches a documented request, but as a one-off; continued reliance is unevidenced). Sophistication 2 (ingestion, keyword flags, grouping by registration number). Feasibility 4 (two to three months, under $30 a month; AEMS and bulk-access risk).

## 8. What was not checked

- Device Events, Basil, Redica, Rimsys and ECRI features (CAPTCHA or login); whether any already shows report age.
- The AEMS dashboard itself (interactive application, not opened); FDA's MAUDE web search (refuses automated requests).
- Full text of the 2026 BMJ paper; the 2025 paper's appendix and Stata code.
- Replication against FDA's bulk zip files (download refused today); every figure here is an openFDA API count.
- Precision of the "retrospective" keyword; narratives were sampled for three firms only. Years before 2022.
- Whether GAO has separate work under way on adverse-event reporting; 119th Congress bills (Congress.gov and GovInfo APIs rate-limited); investor research notes behind paywalls.
- Health Canada, TGA and MHRA data fields; OpenAlex and Semantic Scholar (rate-limited).

## 9. Search log

- **WebSearch (9 of 9; one refused on a domain filter):** FreeStyle Libre late reports and warning letter; newsroom analyses of late reports 2026; AEMS and openFDA device migration; Abbott 2026 warning letter or 483 on reporting; "retrospective" report surges with analysts; trade-press-restricted search on retrospective filings (twice, first refused); 2026 congressional letters, GAO and bills; Spanish-language tecnovigilancia timeliness.
- **Firecrawl (5 of 5):** Device Events and late-report analysis; glucose-monitor report spike 2026; January 2026 wave and investor notes; Health Canada timeliness (country CA); Japanese-language late malfunction reports (country JP).
- **GitHub (12 of 15):** nine repository searches (recent MAUDE projects, reporting lag, awareness date, reporting delay, burst or backfill, late reporting, 803 timeliness, recall linkage, watchdog or transparency) and three code searches; nine READMEs read.
- **Scholarly and official:** Europe PMC (2 searches, 2 record lookups), Crossref (3 searches, 3 records), arXiv (1), NCBI E-utilities (1 full text), NIH RePORTER (3 searches, 1 record), NSF awards (1), Federal Register (4), GovInfo (2, no results returned), Congress.gov (rate-limited), Hacker News (5), Wikipedia (1), Internet Archive (4), open.canada.ca (1).
- **Pages and files opened:** FDA MDR data files, AEMS, MDUFA VI page, draft commitment letter and six stakeholder-minute PDFs, the 2026-01-23 warning letter, GAO report, senators' letter, ICIJ article, Hunterbrook article, intuitionlabs guide, seal.run page, ICIJ database, Innolitics page.
- **openFDA:** about 130 small count or sample requests to device/event and device/classification.
