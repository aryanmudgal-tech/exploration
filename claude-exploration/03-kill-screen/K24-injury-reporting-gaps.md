# K24: Workplace-injury reporting gaps: probable non-filers and searchable case narratives

**Verdict: WOUNDED (confidence: medium).** A named list of "probable non-filers" cannot be substantiated from public data (no public establishment register with employment size exists, OSHA's establishment ID is not stable across years, and the measurable gap sits in small workplaces, not the large ones a headline needs), and the lookup-and-benchmark half is being commoditized in 2026; what survives is a narrower wedge: an entity-resolved filing-continuity panel, an aggregate reporting-coverage estimate that updates GAO's 2016-2018 figures, and narrative search with privacy guards.

All checks were made on 2026-12-18 unless another date is given. Labels: VERIFIED (source opened today), VERIFIED-WF (opened through a page-summarizing fetch tool, so figures may be imprecise), INFERENCE, SPECULATION. Sources are marked [OPENED] or [SEARCH-RESULT ONLY].

## 1. The idea as tested (and the surviving wedge)

**As framed:** link OSHA Injury Tracking Application (ITA) filings across years, cross-check against other public establishment lists, publish ranked probable non-filers by industry and area office, and add establishment injury profiles and search over the case narratives.

**What failed:** the "probable never-filer" list (no denominator at establishment level), the "named large establishments that went silent" news hook (section 4: large high-hazard establishments mostly do file), and "nobody uses the case files" (a dozen 2026 projects and papers do).

**Surviving wedge:** "ITA filing continuity and coverage".
1. An entity-resolved panel of ITA filers, 2016-2025, because OSHA's own key breaks across years (measured below).
2. Aggregate coverage ratios (filers divided by Census establishment counts) by industry, size class and state, replicating the method GAO used for 2016-2018, with the stated limits. No establishment is named as a non-filer.
3. For each company or establishment, plain file facts only: "filed for years X, Y; no matching record in OSHA's published file for year Z as of the file's cut-off date", with the known innocent explanations listed beside it.
4. Full-text search over the case narratives, with small establishments and exact dates suppressed.

## 2. Sweep for existing solutions

### (a) Government systems

| Name | URL | What it does / coverage | Last activity | Covers | Leaves open | Status |
|---|---|---|---|---|---|---|
| OSHA ITA public data | https://www.osha.gov/Establishment-Specific-Injury-and-Illness-Data | Bulk CSV/ZIP: Form 300A summaries 2016-2025, case detail (Forms 300/301) 2023-2025; 2023 and 2024 case files carry BLS auto-coded OIICS injury codes | 2025 files cover submissions to 2026-08-31 | The raw material, plus injury coding | No search, no cross-year linkage, no coverage estimate | [OPENED via fetch tool; direct curl refused, section 4] VERIFIED-WF |
| OSHA ITA Non-Responder Enforcement Program | https://www.osha.gov/memos/2026-03-23/injury-tracking-application-ita-non-responder-enforcement-program | Weekly match of open inspections against an internal list of possible Form 300A non-submitters; area offices verify size and industry; citation deadline 2026-09-02; says OSHA "will not create a list" for Forms 300/301 | 2026-03-23 | Official non-filer enforcement | Internal list, not public; only establishments already under inspection; 300A only | [OPENED] VERIFIED-WF |
| OSHA Data Initiative establishment search | https://www.osha.gov/ords/odi/establishment_search.html | Name search of establishment injury rates, 1996-2011 only; page says ODI data "was not collected after 2011" | Archived copy 2026-08-14 | Dead government predecessor of an establishment lookup | Nothing after 2011; no ITA data | [OPENED via Internet Archive; live page returned 405] VERIFIED |
| OSHA Severe Injury Report dashboard | govdelivery and AIHA notices, Sept 2024 | Search by establishment name over employer-reported hospitalizations, amputations, eye losses since 2015, federal OSHA states | Launched 2024-09 | Narrative-style search for a different dataset | Not the 300/301 logs | [SEARCH-RESULT ONLY] |
| OSHA Accident Investigation Search | https://www.osha.gov/help/accident-investigation | Abstracts of inspected accidents since 1984 | n/a | Different dataset | Not ITA | [SEARCH-RESULT ONLY] |
| BLS use of ITA in the SOII | https://www.bls.gov/iif/osha-ita-information.htm | Imports a respondent's 300A data into the BLS survey when IDs match; BLS cannot share its establishment frame with OSHA | Page last modified 2020-12-21 | Shows the confidential frame exists inside government | Frame is confidential; no public coverage figure | [OPENED] VERIFIED-WF |
| GAO-21-122 | https://www.gao.gov/products/gao-21-122 | Estimated covered vs reporting establishments from Census County Business Patterns and 300A data: 159,000 of 451,000 (2016), 189,000 of 454,000 (2017), 212,000 of 459,000 (2018). Recommendation closed as implemented | Jan 2021 | The coverage method | No update after 2018 | [OPENED] VERIFIED-WF |
| DOL OIG Top Management Challenges | https://www.oig.dol.gov/public/DOL-OIG%202026%20Top%20Management%20and%20Performance%20Challenges.pdf | States that a September 2023 audit found on average 59 percent of establishments failed to report in 2016-2020 and that OSHA could not identify whether an establishment met the criteria | Nov 2026 | Official acknowledgment | Still cites 2016-2020 figures | [OPENED, PDF text read] VERIFIED |

### (b) Commercial

| Name | URL | What it does | Last activity | Covers | Leaves open | Status |
|---|---|---|---|---|---|---|
| ModSignal | https://modsignaldata.com/lookup/ | Free, no-login workplace lookup over 318,981 2025 filings with 2023-2025 DART and TRIR, size-matched peer averages and percentiles; paid one-page briefs ($39, $49) for workers' compensation brokers and bidders; free benchmark CSVs under CC BY 4.0 | Sitemap dated 2026-12-12 to 12-17; first Internet Archive capture 2026-12-01 (INFERENCE: weeks old) | Establishment lookup and peer benchmark | No cross-year continuity flags, no coverage estimate, no narrative search | [OPENED] VERIFIED |
| Apify "OSHA Injury Data Scraper" | https://apify.com/scrapesage/osha-injury-data-scraper | Resells 300A rows with computed rates and a "lead score" at $5 per 1,000 records; 2 total users | n/a | Lead generation | Everything public-interest | [OPENED] VERIFIED-WF |
| SDS Manager "Serious Injury Share Report 2024" | Zenodo record, 2026-07-24 | Vendor report from ITA data | 2026-07 | One-off statistics | Tooling | [SEARCH-RESULT ONLY] |
| Workers' compensation prospecting tools named on ModSignal's comparison pages | not opened | Sales prospecting | n/a | Unknown | Unknown | [NOT OPENED] |

### (c) Open source

| Name | What it does | Last push | Covers | Status |
|---|---|---|---|---|
| priyatham9/ehs-osha-analysis | Pipeline and site over 2,801,064 300A filings 2016-2024: implausibility screens, peer percentiles, denominator audit | 2026-12-05 | Data-quality screening and benchmarks; no establishment continuity or non-filer analysis | [README and site OPENED] VERIFIED |
| Mbsobel/2025-osha-300a-dart-benchmarks | ModSignal's benchmark files | 2026-12-17 | Benchmarks | [OPENED] |
| billyrdavis1985-bot/WIPS-Preflight-OSHA-2024 | Risk classifier on 60,702 manufacturing records, uses 301 case detail | 2026-06-09 | Prediction, not publication | [OPENED] |
| ts2427/ThresholdDataSciences | Feasibility note linking severe-injury reports to 2023 ITA records by name and EIN; documents that large employers file under subsidiaries and several EINs | 2026-12-18 | Evidence that linkage is hard | [OPENED] |
| KofiGilbert/warehouse-safety-benchmark, opsarticaDev/naics-misclassification, ashvijain0506/Leading_Indicator, bde-labs/osha-300a-check, a96020183/same-injury | Benchmarks, NAICS validation, file checker, a hackathon record-linker | 2026 | Fragments | [SEARCH-RESULT ONLY except same-injury README] |

GitHub code search for `ITA_Case_Detail_Data` and `ITA_300A_Summary_Data` returned about 25 repositories, none a public search or continuity tool; no repository matched "non-filer" or "non-responder". All have 0 or 1 stars. VERIFIED

### (d) Academic

| Item | What it is | Status |
|---|---|---|
| Michaels and Wagner, "OSHA Injury Data: An Opportunity for Improving Work Injury Prevention", AJPH, April 2025, doi 10.2105/ajph.2024.307934 | Says researchers are now using the ITA data; frames it as an opportunity | [Crossref abstract OPENED] VERIFIED |
| Alahmad, Wagner and Michaels, JOEM, Dec 2025, doi 10.1097/jom.0000000000003648 | Temporal analysis of 738,828 case records from 2023 | [Abstract OPENED] VERIFIED |
| Friedman et al., Occup Environ Med, 2025, doi 10.1136/oemed-2025-110074 | Linked OSHA severe-injury reports to Illinois hospital data; reporting rate 39.7 percent for non-fatal injuries | [Abstract OPENED] VERIFIED |
| Colazo, two SSRN papers 2026 (doi 10.2139/ssrn.6826896, .7089891) | Plant fixed-effects models over 19,931 food-manufacturing establishments 2016-2024 (so a cross-year panel has been built privately) | [Abstracts OPENED] VERIFIED |
| Zenodo, "Markovian Protocol", 2026-12-10, doi 10.5281/zenodo.25052565 | Counts establishments whose 2025 summary was created after the 2 March deadline: per the record, 25,570 of 245,417 required establishments (10.4 percent); names two large retail chains as late; notes that never-submitters are absent from the file; CC BY 4.0 with script | [OPENED] VERIFIED |
| Other Zenodo records (ladder injuries, hearing loss by establishment size, firm-level risk index) | 2026 analyses of ITA data | [SEARCH-RESULT ONLY] |

OpenAlex refused all queries (shared free budget exhausted). Semantic Scholar and arXiv returned nothing.

### (e) Independent developers

Covered in (c). Hugging Face lists about ten 2026 OSHA datasets (severe-injury reports, citations, rates); none is an ITA search tool. Hacker News: no relevant stories. VERIFIED

### (f) Nonprofits, advocacy and newsrooms

| Name | What was found | Status |
|---|---|---|
| Strategic Organizing Center | Annual warehouse injury analyses built from employer data submitted to OSHA (AP story of 2023-04-13 on CBS News describes the 2022-data report). In-house analysis, no public tool found | [CBS/AP page OPENED] VERIFIED-WF; SOC's own report pages not opened |
| NELP | Published its own analysis of warehouse injury rates | [SEARCH-RESULT ONLY] |
| Good Jobs First Violation Tracker | Penalties, not injury logs (scout finding); site returned 403 today | [REFUSED] |
| National COSH | Site search shows no ITA tool. Its volunteer U.S. Worker Fatality Database page has Internet Archive captures from 2015; the 2019 capture lists it among resources | [OPENED; current state of that database not checked] |
| Investigate Midwest, Reveal, CPWR, Data Liberation Project | Site searches surfaced no ITA tool or database | [OPENED search pages; shallow] |
| AFL-CIO "Death on the Job" | Page returned 403 | [REFUSED] |

### (g) Non-U.S.

| Name | What it does | Relevance | Status |
|---|---|---|---|
| UK HSE RIDDOR Background Quality Report, Nov 2026 | States non-fatal injuries are "substantially under-reported", with employee reporting "estimated at around a half"; publishes aggregates only | Regulator estimates the gap statistically, never by naming employers | [OPENED, PDF text read] VERIFIED |
| France: INRS EPICEA; triennial under-declaration commission; data.ameli.fr | Anonymous database of more than 18,000 accident cases since 1990; official estimate of under-declaration cost (search snippet: 2 to 3.8 billion euros); sector-level statistics | Narrative database exists but anonymized | [INRS page OPENED; others SEARCH-RESULT ONLY] |
| Brazil SmartLab observatory (smartlab.mpt.mp.br/sst) | Municipality-level occupational safety observatory; microdata download "coming soon" behind a login | Closest analogue of a public observatory; aggregated by place | [Landing page OPENED] VERIFIED-WF |

Non-English searches run: Portuguese and French (Firecrawl). INFERENCE: the U.S. is unusual in publishing named establishment-level injury logs, so there is no foreign tool to copy, and foreign regulators treat under-reporting as an aggregate estimate.

## 3. Why has nobody done this?

| Hypothesis | Test | Result |
|---|---|---|
| No data | Opened four years of files | False for filers; true for the universe of who must file |
| No denominator | Census CBP is aggregated; Census API now redirects to a missing-key page; BLS frame is confidential (BLS page) | True. Establishment-level never-filers cannot be listed. Aggregate ratios can |
| Linkage is hard | Measured ID stability (section 4) | True. 40 percent of 2023 filers with 20 or more employees have no record with the same establishment ID in 2024 |
| Legal risk | OSHA's page warns against ranking establishments; naming a non-filer wrongly is an accusation | True for the list as framed |
| No users | Looked for requests | No public request for a non-filer list or narrative search found |
| Someone tried and it died | OSHA's own 1996-2011 search ended with the ODI program | One dead government predecessor |
| Too recent | Case data first published 2024; BLS codes added 2026 | Partly. 2026 shows a wave of small projects |

## 4. Data reality (what was actually opened)

| Source | Result |
|---|---|
| osha.gov data page, files and robots.txt by curl | HTTP 403 (CloudFront "Request blocked") on every request today. Access limitation: scripted downloads from this network were refused. The page opened through the fetch tool. Not worked around |
| Internet Archive copies of the 300A files | Downloaded: 2022 (22.3 MB zip, 316,537 rows), 2023 (26.0 MB zip, 394,234 rows), 2024 (25.1 MB zip, 398,620 rows), 2025 through 2026-08-31 (88,383,913-byte CSV, 400,288 rows, archived 2026-10-13). 31 to 34 columns; column names and order change by year |
| Case detail 2025 (first 3 MB of the archived file through 2026-03-15) | 39 columns; 5,041 rows from 769 establishments; five narrative fields 100 percent filled; the token REDACTED appears in 585 "what happened" fields; every row has an exact incident date and a job description; 1,494 rows come from establishments reporting fewer than 150 employees. Archive sizes: 2024 case zip 86.0 MB, 2023 OIICS zip 130.1 MB |
| Census CBP 2023 U.S. file | https://www2.census.gov/programs-surveys/cbp/datasets/2023/cbp23us.zip, HTTP 200, 750,265 bytes, modified 2025-06-26. The Census API returned 302 to missing_key.html (key needed). 2024 file: 404 |
| DOL enforcement data | enforcedata.dol.gov and enfxfr.dol.gov redirect (301) to data.dol.gov, a JavaScript application; dataset list and API terms could not be read without running it. NOT VERIFIED whether bulk OSHA inspection files remain available without a key |
| Licence | U.S. government works. OSHA's page states it does not validate counts and that ranking establishments as most or least dangerous from these rates "would be inappropriate" |

**Queries run on the real files (crude exact matching; my scripts, not in the repository):**

- Filers by reported size, 2025: under 20 employees 114,055; 20-99 183,641; 100-249 65,712; 250 or more 36,880. VERIFIED
- ID stability: the 2022 file shares no establishment IDs with 2023. From 2023 to 2024, of 303,414 filers reporting 20 or more employees, 40.3 percent have no record with the same establishment_id, 24.4 percent also have no record with the same EIN and ZIP, and 20.0 percent have no exact match on EIN, address or name within the ZIP. VERIFIED
- Large filers (250 or more): 5,171 of 36,718 (14.1 percent) from 2023 have no exact match in 2024; 4,524 of 36,274 (12.5 percent) from 2024 have none in 2025. Of the 5,171, 1,365 (26 percent) reappear in 2025. VERIFIED. INFERENCE: the unmatched group mixes closures, renames, address and EIN changes, new filing accounts, late filing after the file cut-off and real non-filing; the files alone cannot separate them.
- Company level: 243 of 1,791 EINs with 20 or more establishments in 2023 have no establishment under that EIN in 2024 (27,602 establishments); 57 return in 2025. For 2024 to 2025: 259 of 1,780 (20,847 establishments). VERIFIED. Same ambiguity.
- Coverage against Census CBP 2023 (ITA 2023 filers divided by CBP establishments, same NAICS prefix and size class):

| Industry | 20-49 | 50-99 | 100-249 | 250+ |
|---|---|---|---|---|
| Food manufacturing (311) | 39% | 66% | 88% | 100% |
| Specialty trade contractors (238) | 28% | 50% | 68% | 91% |
| Nursing and residential care (623) | 35% | 60% | 75% | 96% |
| Warehousing (493) | 79% | 100% | 125% | 105% |
| Hospitals (622) | 202% | 98% | 80% | 82% |

VERIFIED arithmetic; INFERENCE on meaning: where the rule applies, filing looks near-complete for large establishments and low for small ones. Ratios above 100 percent show the denominator is soft (self-reported industry and size, public-sector filers, different employment definitions). The phenomenon is visible, but it is a small-employer phenomenon.

## 5. Legal, terms-of-use and ethical risks

- **Accusation risk (decisive for the original framing).** "Probable non-filer" asserts a regulatory violation. The obligation depends on peak employment and industry lists that outsiders cannot observe, and OSHA's own program requires an inspector to confirm size and industry before acting (memo, VERIFIED-WF). Only file facts are defensible.
- **Worker privacy.** Narratives are redacted by OSHA, but each row carries an exact date, job title and establishment. In small workplaces a searchable record of an injury can identify the worker to colleagues. One row in 5,041 still showed an honorific-plus-name pattern. A search tool amplifies this; suppression rules are needed.
- **Misuse.** The same data already feeds sales lead scoring. A continuity flag could be used to market "compliance" services aggressively or to rank employers in ways OSHA says are inappropriate.
- **Access.** osha.gov refused scripted requests today; a pipeline must rely on manual downloads or archived copies.

## 6. Demand reality and first five users

Evidence found: the DOL Inspector General lists non-reporting as a current challenge (VERIFIED); the authors of a 2025 AJPH paper wrote that the data are an opportunity for injury prevention research (VERIFIED, abstract); unions already analyse the files in-house. **No named professional was found asking for a non-filer list, a continuity panel or narrative search, and no evidence that any would adopt an unaffiliated developer's tool.** That absence is a finding.

Plausible first users (INFERENCE): research analysts at the Strategic Organizing Center; labor reporters at trade and nonprofit newsrooms covering OSHA; health-and-safety staff at COSH groups; academic occupational-injury researchers who now build their own panels; auditors at the DOL OIG. What they do today: download the CSVs and analyse one employer or industry at a time.

## 7. Still unresolved in December 2026?

- Non-reporting: yes, per the November 2026 OIG report, though its numbers are from 2016-2020. No newer official estimate was found. INFERENCE from the counts above: filing has roughly doubled since 2018 (212,000 to about 400,000 records), so "most establishments fail to file" may no longer hold; this needs the proper CBP method.
- The reporting rule: in force. OSHA posted 2025 data in autumn 2026. Federal Register searches for 1904.41 and Form 300A since 2025 show only an unrelated withdrawal (2025-07-01) and an electronic-posting rule (2026-04-28); the current Unified Agenda list for OSHA has no recordkeeping-submission item. VERIFIED
- GAO recommendation: closed as implemented. VERIFIED-WF
- OSHA's non-responder list: still internal and 300A only. VERIFIED-WF

## 8. Solo feasibility and cost

Wedge: about 4 months at 10 to 15 hours a week. Month 1 schema harmonization across ten yearly layouts; months 2-3 entity resolution with a hand-labelled validation sample; month 4 coverage ratios, narrative index, suppression rules, static site. Data volume about 3 GB; DuckDB or SQLite full-text search; hosting under $30 a month. Main risks: entity-resolution precision for multi-establishment firms; soft denominators; osha.gov blocking automation; OSHA changing layouts each year.

## 9. Recognition and the strongest substantiable headline

Prior coverage exists for employer-specific injury rates (AP, CNBC, NPR on warehouse injuries, per search results). Coverage of non-filing itself is limited to GAO, the OIG and law-firm alerts.

Strongest honest headline today: "Large high-hazard workplaces almost all file federal injury summaries; among workplaces with 20 to 49 workers in construction trades, food plants and nursing homes, only about a third as many file as the Census counts." It is a trade-press story unless the full method produces a national figure that contradicts the IG's 59 percent.

## 10. Verdict and reasoning

WOUNDED. Kill tests against the idea as framed:
- Data not practically available: true for never-filers (no public establishment frame with size).
- Inherent unsubstantiated accusation: true for a named probable-non-filer list; the 26 percent reappearance rate and the ID breakage show how many flags would be wrong.
- Existing tool covers the core: partly. Lookup and benchmarks are free at ModSignal and in several repositories; injury coding is done by BLS. Nobody publishes continuity, coverage or narrative search.
- No identifiable professional would change behaviour: not proven either way; no stated demand found.

The wedge avoids the first two problems by publishing aggregates and file facts. It remains modest: a research dataset plus search, with unproven demand and a headline that is weaker than the scouts assumed.

## 11. Re-scored rubric (the wedge)

| Criterion | Score | Reason |
|---|---|---|
| Impact | 3 | Useful to a niche of researchers, reporters and auditors; no direct path to enforcement |
| Gap | 3 | Bulk files, BLS coding, a free lookup and many small analyses exist; continuity, coverage and narrative search remain |
| Recognition | 3 | Trade or local press on a coverage finding; national only if it overturns the official figure |
| Adoption | 3 | No permission needed, but no evidence anyone is asking |
| Sophistication | 3 | Real entity resolution and denominator estimation, but the outputs are ratios and search |
| Feasibility | 4 | About 4 months, under $30 a month; access friction at osha.gov |

## 12. What was not checked

- The September 2023 OIG audit itself and GAO's full method.
- OSHA's Federal Register preamble and public comments on the 2023 rule (a likely place for stated demand).
- Strategic Organizing Center, NELP, AFL-CIO and Good Jobs First pages directly (search results, refusals or shallow site searches only).
- Whether DOL inspection bulk files are still downloadable without a key.
- State-plan publication practices; state business registries as partial denominators.
- The full case-detail files (only a 3 MB sample was read).
- Whether OSHA's non-responder list is obtainable under FOIA.
- OpenAlex (refused), so the academic sweep rests on Crossref, Zenodo and DataCite.

## 13. Search log

- **WebSearch (7 of 7, none refused):** ITA searchable database lookup tool; free 300A lookup by company; non-filers "did not submit" 2026; newsroom or union analysis of case-level data (extended); SOC, NELP, COSH, Reveal reports 2025-2026; "searchable database" newsroom or nonprofit tool; 2026 regulatory agenda rescind 1904.41.
- **Firecrawl (4 of 4):** ITA data explorer tool; employer injury-rate lookup; Portuguese (BR) "subnotificação acidentes de trabalho CAT observatório SmartLab"; French (FR) "sous-déclaration accidents du travail par établissement données ouvertes".
- **GitHub (7 searches):** repositories "OSHA injury tracking application", "OSHA 300A", "OSHA injury narratives search" (0 hits), "OSHA ITA case detail" (0 hits), non-filer or non-responder; code "ITA_Case_Detail_Data", "ITA_300A_Summary_Data". Eight READMEs read.
- **Hacker News (4):** OSHA injury data; OSHA 300A; workplace injury database OSHA; OSHA injury tracking. Nothing relevant.
- **Scholarly:** OpenAlex 5 calls, all refused (rate limit); Crossref 6 queries and 5 DOI lookups; Semantic Scholar 1 (empty); arXiv 1 (empty); Zenodo 2; DataCite 1; Hugging Face 2.
- **Other APIs:** Federal Register 5 queries; reginfo.gov Unified Agenda 1; GDELT 3 (empty); data.gov catalog 1 (empty); Internet Archive CDX and availability 6; Census API 2 (key required).
- **Pages opened:** about 35 (OSHA data page, memo and comparison PDF; GAO; OIG PDF; BLS; HSE PDF; INRS; SmartLab; ModSignal pages and sitemap; Apify; ehs-osha-analysis site; Zenodo record; CBS/AP; SOC, Investigate Midwest, Reveal, COSH, CPWR, Data Liberation Project site pages; archived OSHA establishment search).
- **Refused or blocked:** osha.gov by curl (403, all paths); OSHA establishment search live (405); goodjobsfirst.org (403); aflcio.org (403); OpenAlex (budget); Census API (key).
