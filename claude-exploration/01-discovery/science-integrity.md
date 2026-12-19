# Discovery notes: Scientific research, reproducibility and federal statistics

Scout territory: scientific research and reproducibility; research integrity; use of science and statistics in government; the federal statistical system. Date: 2026-12-18.

**What I found.** The best-documented, still-open problems in this territory are in the federal statistical system, not in research-integrity tooling. The American Statistical Association (ASA) project that monitors the 13 principal statistical agencies says in its own 2026 reports that it tracks product changes through volunteers who are emailed every four to five months, that it had to rely on media reports and departed staff for staffing numbers, and that there is no consistent, accessible database of survey response rates. Those are admissions of missing infrastructure by the people doing the work. On the research-integrity side, most seed leads are saturated (grant terminations, trial reporting, paper-mill detection, court hallucination tracking). The one seed lead that survives with a real wedge is a systematic citation audit of official U.S. government documents: checkers exist, but I found nobody running them across the federal corpus, and a small pilot I ran on the Federal Register worked in minutes (and found nothing alarming, which is itself a kill risk).

**How I searched, and an important limitation.** General web search succeeded on only 7 of 22 attempts because a shared search budget was exhausted for most of the session. I compensated by opening primary sources directly (ASA PDFs converted with pdftotext, BLS, NIH, Census, Federal Register, ORI, NSF OIG, arXiv, Retraction Watch, DataIndex, Grant Witness, TrialsTracker) and by loading public APIs with curl. **Incumbent checks are therefore weaker than intended.** Where an incumbent claim rests on my memory rather than a page I opened, it is marked [RECALL, NOT VERIFIED THIS SESSION]. The next stage should re-run incumbent searches for D13-03, D13-04 and D13-05 in particular.

Labels: VERIFIED (source opened, URL given), INFERENCE (my reasoning from verified facts), SPECULATION (plausible, untested). [OPENED] / [SEARCH-RESULT ONLY] mark how each source was seen.

---

## Problems

### D13-01. Silent degradation of federal statistical products is tracked by volunteers and hand curation, not by machines

- **Origin:** own discovery
- **Problem in plain terms:** Statistical agencies that lost between roughly 10 and 88 percent of staff (FY24 to FY26, per the ASA table) are still publishing on schedule, but with fewer tables, less geographic and subgroup detail, lower frequency and discontinued series. No one has an automated, product-level record of what changed. The monitors rely on people noticing.
- **Concrete example:** VERIFIED: BEA stopped regular production of four satellite accounts in February 2026 and removed a number of tables; BLS moved State JOLTS from monthly to annual; the NCES Condition of Education 2025 and 2026 carried fewer indicators than earlier years; of 74 NCES studies and tools ASA tracks, 25 are inactive and 9 reduced in scope. (ASA Midyear Update, pp. 18-19.)
- **Who has acknowledged it:**
  - ASA project team (Pierson, Bowen, Citro, Crosby, Potok, Seeskin): their Citizen Science project asks volunteers every four to five months whether products they follow changed; queries went out January and June 2026 and mostly returned the NCES report changes. They say their priority is more volunteers and broader product coverage. "2026 Midyear Update: Resources and Leadership Supporting Federal Statistics", https://www.amstat.org/docs/default-source/amstat-documents/FedStatHealth_MidYearUpdate.pdf?v=1 , July 28, 2026, amended Sept 10, 2026. [OPENED]
  - Same report, citing an SSRS survey of more than 500 federal data users in early 2026: 93% said changes in statistical programs affected their work (54% major); respondents called substitutes inadequate; nearly 80% worried more collections would be discontinued. [OPENED via ASA report; SSRS page https://ssrs.com/emerge-initiative/ not opened]
  - ASA monitoring page: lists "changes to data products" as a tracked area and offers a public report form, but no granular dated change log and no downloadable dataset. https://www.amstat.org/the-nations-data-at-risk-year-two-ongoing-monitoring [OPENED]
  - DataIndex (Federation of American Scientists branding): Terminations Tracker lists 375 entries (38 datasets terminated, 337 data elements removed) with hand-written caveats; last updated Oct 5, 2026. https://dataindex.us/terminations-tracker [OPENED]
- **Still unresolved as of late 2026?** Yes. VERIFIED: the ASA November 2026 and July 2026 reports still describe volunteer-based tracking; the DataIndex tracker was last updated more than two months before this note.
- **How professionals handle it today:** ASA volunteers and a web form; DataIndex staff curate a tracker and rate 120 collections on six risk dimensions ("Data Checkup", https://dataindex.us/collections/ [OPENED]); journalists and researchers discover losses when a table they need is missing. INFERENCE: curation appears manual; neither site states its method.
- **Why it remains unresolved:** Nobody's job inside government; hundreds of products in heterogeneous formats (HTML tables, XLSX, PDFs, APIs); changes are rarely announced; monitors are small nonprofit teams (DataIndex lists 7 core team members).
- **Can software from an outsider help?** Yes. Release files and APIs are public. Snapshotting them and diffing structure (tables, series IDs, geographies, suppression flags, cell counts, release lag against the published schedule) is a pure engineering task that needs no permission.
- **Public data and access:**
  - BLS, BEA, Census, EIA, NASS, NCHS release files and APIs. Census API https://api.census.gov now returns a "Missing Key" page without a free key [CHECKED: 200 with Missing Key HTML]. BLS pages returned HTTP 403 "Access Denied" to a scripted request with a browser user agent [CHECKED] - scraping BLS needs care (declared user agent, low rate, or official API).
  - OPM federal workforce data, monthly, launched January 2026: https://data.opm.gov/explore-data/data/data-downloads [CHECKED: 200]. ASA used it for staffing of five agencies.
  - Federal Register API for notices of survey changes: https://www.federalregister.gov/api/v1/ [CHECKED: JSON, no key].
  - OMB ICR data (reginfo.gov), aggregated by DataIndex at https://dataindex.us/icr/ [NOT CHECKED directly].
- **Existing solutions found (first pass):**
  - DataIndex Data Checkup, Terminations Tracker, ICR tracker (https://dataindex.us/). Covers policy-level risk and terminations for 120 collections. Does not appear to diff the contents of releases. Site footer says code is GPL v3; I did not find the repository.
  - ASA monitoring and NCES tracker (https://www.amstat.org/policy-and-advocacy/nces-study-and-project-tracker/4 [link seen in ASA PDF, not opened]). Manual.
  - Data Rescue Project, Harvard Library Innovation Lab data.gov archive, EDGI web monitoring, Internet Archive [RECALL, NOT VERIFIED THIS SESSION]: these preserve copies and track page changes; to my knowledge they do not produce table-level statistical diffs.
  - ALFRED (St. Louis Fed) and the Philadelphia Fed real-time dataset keep vintages of headline macro series [RECALL]: they cover values, not the disappearance of detail.
- **Gap hypothesis:** INFERENCE: there is no automated, public, product-level change log for federal statistical releases (what tables, series, geographies and breakdowns existed last release and do not exist now; which cells became suppressed; how late the release was). Existing monitors are curated and policy-level.
- **Possible product angle:** A "release diff" service: scheduled snapshots of several hundred release artifacts, structural and semantic diffing, a feed of detected losses with before/after evidence, and an API that ASA and DataIndex could ingest instead of waiting for volunteer emails.
- **Who would use it:** ASA's monitoring team; DataIndex/FAS; COPAFS and APDU members; data reporters (Reuters, Bloomberg, NPR, Marketplace); state data centers; congressional appropriations staff.
- **News hook:** "A machine-generated ledger of everything federal statistics quietly stopped telling us since January 2025."
- **Biggest kill risk:** DataIndex already owns the audience and may build this (or already has, behind the scenes); a diff feed without expert interpretation is noisy; scraping blocks at BLS.
- **Scores (1-5):** impact 4 (users report major disruption) / gap 3 (curated incumbents exist; automation wedge) / recognition 4 (federal data integrity is a national story) / adoption 4 (named monitors ask for help; no procurement) / sophistication 3 (heterogeneous ingestion, semantic diffing) / feasibility 4 (start with 3 agencies).

### D13-02. No consistent, machine-readable record of survey response, collection and imputation rates across agencies

- **Origin:** own discovery
- **Problem in plain terms:** The quality of headline statistics is eroding underneath unchanged-looking numbers: fewer respondents, more imputed values. The indicators that would show this are scattered across pages, annual PDFs and methodology reports, defined inconsistently, and sometimes available only by emailing agency staff.
- **Concrete example:** VERIFIED (ASA Topic Update): ACS imputation for educational attainment rose from about 4-5% (2006-2010) to about 12% (2021-2025); citizenship from about 2-3% to about 10-11%; Social Security income from about 7-9% to about 20%. The CPS response rate hit a record low of 64% in November 2025; NASS's March 2026 Prospective Plantings survey fell to 38% from 44% (ASA Midyear Update). CPI Commodities and Services "different-cell" imputation rose from 9% (Feb 2025) to 35% (June 2025) per the BLS table as quoted in search results [SEARCH-RESULT ONLY; BLS table page blocked my scripted request].
- **Who has acknowledged it:**
  - ASA project team: building a response-rate time series requires visiting multiple pages for NCHS and NASS; other agencies publish rates only in yearly or rarer publications; some rates are obtainable only through agency staff; definitions differ across surveys. They recommend that ICSP and FCSM set standards for accessible formats with permanent identifiers, for unit and item nonresponse. "Topic Update: Survey Response Rates and the Health of Federal Statistics", https://www.amstat.org/docs/default-source/amstat-documents/ResponseRates.pdf , Nov 17, 2026. [OPENED]
  - Same report, footnote 21: EIA staff compiled and posted response rates for two energy consumption surveys only after ASA asked. [OPENED]
  - Senate appropriations report language (2025) expressing concern about declining response rates and directing CPS modernization; House subcommittee report language (summer 2026) on NHANES response rates. Quoted in the ASA report. [OPENED via ASA report]
  - BLS: began a monthly publication of CPI response and collection rates in June 2026 after cutting collection in 2025. https://www.bls.gov/cpi/notices/2026/data-collection-update.htm (last modified Oct 22, 2026). [OPENED]
- **Still unresolved as of late 2026?** Yes for the cross-agency picture: the ASA recommendation is dated November 17, 2026. Partly improved at BLS (response-rate page https://www.bls.gov/osmr/response-rates/home.htm , last modified Dec 18, 2026 [OPENED]; CPI imputation tables https://www.bls.gov/cpi/tables/imputation.htm with XLSX back to January 2019, last modified Dec 10, 2026 [OPENED]).
- **How professionals handle it today:** ASA hand-compiled graphs for its report appendix; analysts at banks and newsrooms copy numbers from BLS pages each month; researchers email agencies.
- **Why it remains unresolved:** Coordination (13 agencies, no shared standard beyond Statistical Policy Directive No. 2), staffing losses, and no owner for a cross-agency archive.
- **Can software from an outsider help?** Yes for collection, harmonization and archiving of what is already public. No for rates that agencies do not publish.
- **Public data and access:**
  - BLS response rates (CPS, CES, JOLTS, CPI, ECI, PPI and others): https://www.bls.gov/osmr/response-rates/home.htm ; chart data behind "Show data" controls; scripted access returned 403 on a sibling page [CHECKED].
  - BLS CPI imputation: https://www.bls.gov/cpi/tables/imputation.htm (XLSX, 2019 to present) [OPENED page; file not downloaded].
  - BLS CPI variance estimates: https://www.bls.gov/cpi/tables/variance-estimates/home.htm (XLSX 2020-2025, PDF 2003-2019) [OPENED].
  - Census ACS sample size and data quality pages; NCHS NHANES response rates; NASS methodology and quality reports for 32 survey topics (named in the ASA report) [NOT CHECKED].
- **Existing solutions found (first pass):**
  - ASA report Appendix A: one-off graphs by agency. Not a maintained dataset.
  - BLS OSMR page: good, BLS only.
  - DataIndex Data Checkup rates "Data Quality" as a category per collection; not a time series of indicators.
  - I found no cross-agency response-rate database. [Search was limited; low-to-medium confidence.]
- **Gap hypothesis:** INFERENCE: a maintained, versioned, machine-readable panel of unit response, collection, item-imputation and variance indicators for the major federal surveys does not exist publicly, and the monitoring body has asked for exactly that.
- **Possible product angle:** An open "survey vital signs" dataset and API: scrape and parse the scattered sources (including PDF methodology reports), normalize definitions with explicit caveats, archive every vintage, and attach each indicator to the headline statistics it underlies (for example, CPI components by imputation share). Natural companion to D13-01.
- **Who would use it:** ASA project team; FCSM and ICSP staff; economic reporters; Fed and bank economists; survey methodologists (AAPOR); congressional appropriations staff.
- **News hook:** "How much of this month's inflation or jobs number was actually observed?" with a number that updates on release day.
- **Biggest kill risk:** ICSP/FCSM or ASA publish the database themselves; the dataset is useful but is "just" careful data plumbing, which limits the engineering-depth story unless paired with uncertainty modeling.
- **Scores (1-5):** impact 3 / gap 3 (explicitly requested; ASA and BLS have partial versions) / recognition 3 (rises to 4 around BLS controversies) / adoption 4 / sophistication 2 (3 with PDF extraction and uncertainty propagation) / feasibility 4.

### D13-03. Fabricated, unsupported and discredited references in official U.S. government documents: checkers exist, a systematic audit does not

- **Origin:** seed lead
- **Problem in plain terms:** Official reports and rules cite studies that do not exist, do not say what is claimed, or have been retracted or tied to paper mills. Each case so far was caught by reporters or volunteers checking by hand after publication.
- **Concrete example:** VERIFIED: NOTUS reported on May 29, 2025 that the MAHA report cited studies that do not exist; PolitiFact counted at least seven problematic citations (four non-existent titles, three mischaracterized) and confirmed one by hand through a dead DOI; the White House called them formatting issues and the report was edited. https://www.politifact.com/article/2025/may/30/MAHA-report-AI-fake-citations/ [OPENED]. GPTZero's later scan reported nine fabricated sources and 13 real-but-erroneous ones among 522 footnotes. https://gptzero.me/news/making-america-hallucinate-again-gptzero-detects-new-errors-in-major-government-report/ [OPENED]
- **Who has acknowledged it:**
  - Rachel A. George (Stanford; Carnegie): safeguards are reactive and patchwork; citation checking should be routine infrastructure with pre-publication audits for government and commissioned reports. "The Next National Security Challenge Is Research Integrity", Tech Policy Press, https://techpolicy.press/the-next-national-security-challenge-is-research-integrity , July 8, 2026. [OPENED]
  - Rest of World: catalogues South Africa's draft AI policy (at least 6 of 67 sources fabricated, withdrawn April 2026), ENISA reports (26 of 492 footnotes in one report, per researchers cited by Der Spiegel), Deloitte reports in Australia and Newfoundland, and the MAHA report; names no systematic tracker. https://restofworld.org/2026/government-ai-hallucinations-south-africa-deloitte/ [OPENED]
  - Chris Parsons, Southern Fried Science: describes finding several non-existent citations in an unnamed U.S. government report and recommends that NGOs sample and verify citations by hand and use FOIA and the Administrative Procedure Act. https://www.southernfriedscience.com/phantom-science-ai/ , March 30, 2026. [OPENED]
  - Zhao, Wang, Stuart, De Vaan, Ginsparg, Yin: audited 111 million references in 2.5 million papers; estimate at least 146,932 hallucinated citations in 2025; moderation and review catch only some. arXiv:2605.07723, https://arxiv.org/abs/2605.07723 , May 8, 2026. [OPENED abstract]
  - Digital Science (Silvi, McIntosh) via Retraction Watch: of 1,975 articles from a suspected paper-mill network, 480 were cited in patents, 57 in policy documents and 12 in clinical guidelines; outside experts said guidelines citing questionable studies should carry a notice. https://retractionwatch.com/?p=136043 , Sept 17, 2026. [OPENED]
  - "The Spread of Retracted Research into Policy Literature", Quantitative Science Studies, DOI 10.1162/qss_a_00243 [title and DOI confirmed through Crossref peer-review records; article page returned 403, so authors and findings were not re-read this session].
- **Still unresolved as of late 2026?** Yes, as far as I could determine. VERIFIED: sources from March to September 2026 describe no systematic scanning of government documents. A search for a watchdog project doing this returned only general-purpose checkers.
- **How professionals handle it today:** Reporters and fact-checkers paste titles into Google Scholar and click DOIs; NGOs spot-check during comment periods; GPTZero runs its checker on individual high-profile documents and publishes case studies.
- **Why it remains unresolved:** Nobody's job; agencies have no pre-publication citation check requirement that I could find; government citations are free-text footnotes in PDFs and Federal Register prose rather than structured reference lists; false positives carry reputational risk.
- **Can software from an outsider help?** Yes for detection and triage across public documents. It cannot make agencies correct anything, and every flag needs human confirmation before publication.
- **Public data and access:**
  - Federal Register API, full text, no key: https://www.federalregister.gov/api/v1/ . [CHECKED: full-text search for "doi.org" returns 1,122 documents since 2015 and 254 since 2025-01-01, including 84 rules and 113 proposed rules.]
  - Pilot I ran: took the 60 newest rules and proposed rules containing "doi.org", regex-extracted 501 unique DOI strings, resolved 386 against Crossref. Result: 0 retractions, 5 works with correction or erratum notices, and 12 to 14 non-resolving strings that were all line-wrap truncations, not fake references. [CHECKED; small sample; DOI-bearing documents are a minority, most references are free text.]
  - Crossref REST API (the API reported 82,785 records for the retraction update-type filter, 26,008 of them with an update date from 2026-01-01) https://api.crossref.org [CHECKED].
  - Retraction Watch database, open through Crossref: https://gitlab.com/crossref/retraction-watch-data , CSV about 69 MB, README says regenerated 2026-12-18 and updated every working day [CHECKED: headers and README; file not downloaded].
  - OpenAlex API: works, but unauthenticated use now shares a small daily budget; free key required for real use [CHECKED].
  - regulations.gov API (DEMO_KEY works; 11,793 documents match "retracted") https://api.regulations.gov/v4/ [CHECKED]. govinfo API for GAO, CRS-adjacent, congressional and agency publications [request returned nothing usable with DEMO_KEY this session; NOT CONFIRMED].
- **Existing solutions found (first pass):**
  - GPTZero Bibliography Scan / Citation Check (commercial): existence and claim-support checks; used on MAHA and Deloitte Australia reports. No public tracker of government documents.
  - Hallucinator (Boston University, open source): checks references against 13 sources; built for conference peer review; article says libraries and funders are interested. https://www.bu.edu/eng/2026/06/17/fictional-bibliographies/ [OPENED]
  - citegate, refcheck and similar GitHub projects: verify BibTeX against Crossref and OpenAlex [CHECKED via GitHub API listing]. Built for authors.
  - AI Hallucination Cases Database (Damien Charlotin): 2,441 court and tribunal decisions, 1,629 from the U.S., CSV download, updated Dec 17, 2026. https://www.damiencharlotin.com/hallucinations/ [OPENED]. Courts only. CiteProof targets legal briefs [SEARCH-RESULT ONLY].
  - Overton (commercial policy-citation index) and Dimensions (used by Digital Science for the paper-mill study): can link policy documents to papers; I could not confirm whether Overton flags retractions (its homepage returned no content to the fetcher).
  - RetractoBot, scite, Zotero retraction alerts [RECALL, NOT VERIFIED THIS SESSION]: alert authors and readers of scholarly papers, not readers of government documents.
- **Gap hypothesis:** INFERENCE: the tools verify one document at a time when someone thinks to run them. Nobody continuously scans the federal corpus (Federal Register, agency reports, advisory committee materials, comment-period dockets) and publishes a ledger of references that do not resolve, do not support the claim, or are retracted or flagged. Courts have such a ledger; agencies do not.
- **Possible product angle:** A continuous audit pipeline: reference extraction from free-text footnotes, resolution against Crossref, OpenAlex and PubMed with a calibrated "cannot be found" score, cross-check with Retraction Watch and expressions of concern, optional claim-support check, human review queue, and a public evidence page per flag. Timed to comment periods so that commenters can use it.
- **Who would use it:** Reporters at NOTUS, Washington Post, STAT, KFF Health News, Retraction Watch; NGO regulatory teams (EDF, UCS, Public Citizen, industry associations too); congressional oversight staff; agency scientific integrity officials.
- **News hook:** "We checked every scientific citation in a year of federal rules" - a national outlet covered the single-document version of this story within 24 hours.
- **Biggest kill risk:** Low base rate (my pilot found no fabricated or retracted references in 386 resolved DOIs), which would make the product a null result; GPTZero or a newsroom does the sweep first; a false flag against a named agency or author is costly.
- **Scores (1-5):** impact 4 / gap 3 (checkers exist; corpus-scale audit and ledger not found) / recognition 5 / adoption 4 / sophistication 4 (free-text reference parsing, entity resolution, calibrated absence detection) / feasibility 4.

### D13-04. Agencies invoke "Gold Standard Science", but nobody measures whether the data, models and code behind influential findings are actually public

- **Origin:** own discovery
- **Problem in plain terms:** Executive Order 14303 tells agencies to release the data, analyses, models and source code behind influential scientific information. Rules and reports now cite the standard, but there is no public accounting of whether the promised materials exist, and statisticians have documented at least one agency publication that lacks the replication documentation the agency's own standards require.
- **Concrete example:** VERIFIED: on Aug 18, 2026 the Census Bureau posted "Noncitizen Voting in the 2020 Election, A Beginning Analysis" with no listed authors and a single PDF; the landing page mentions no code, replication files or uncertainty measures. https://www.census.gov/library/publications/2026/dir/noncitizen-voting-in-the-2020-election.html [OPENED; PDF not read]. ASA's amended Midyear Update says the posting is contrary to the Bureau's mission, statutes, standards and practices, and points to Census Statistical Quality Standards requiring uncertainty measures and documentation needed to replicate. [OPENED]
- **Who has acknowledged it:**
  - Executive Order 14303, "Restoring Gold Standard Science", 90 FR (published May 29, 2025): defines the standard (reproducible, transparent, and so on) and directs agencies to make public the data, analyses, models and source code behind influential scientific information, to the extent practicable. https://www.federalregister.gov/documents/2025/05/29/2025-09802/restoring-gold-standard-science [OPENED raw text via API]
  - ASA project team and ASA executive director Ron Wasserstein (as quoted in the report): the Census posting breaches standards and threatens trust. ASA Midyear Update addendum, Sept 10, 2026. [OPENED]
  - Amy O'Hara, Georgetown Massive Data Institute: the report raises red flags on methods and research integrity. https://mdi.georgetown.edu/response-to-voter-record-analysis/ [OPENED]
  - Federal Register: 42 documents mention "Gold Standard Science", including EPA and Fish and Wildlife Service rules, an NRC proposed rule, a DOE proposed rule on analytic methods, and an August 2026 presidential document on childhood vaccine recommendations. [CHECKED via API]
- **Still unresolved as of late 2026?** Unclear. I verified the requirement and the examples; I could not verify whether OSTP, GAO or an outside group has published a compliance assessment (search budget exhausted). SPECULATION: none exists.
- **How professionals handle it today:** Case by case. Outside statisticians write critiques; commenters ask for underlying data in dockets; journalists FOIA.
- **Why it remains unresolved:** The order is qualified ("to the extent practicable"), agencies self-assess what counts as influential, and reporting goes to OSTP rather than the public.
- **Can software from an outsider help?** Partly. Software can find documents that invoke the standard or rest on new analysis, extract their cited data and model sources, and test whether those resolve to public artifacts. Judging "influential" and "adequate" needs human coding, and a tool cannot compel release.
- **Public data and access:** Federal Register API [CHECKED]; regulations.gov dockets and supporting documents (API key; DEMO_KEY works) [CHECKED]; agency scientific-integrity and Gold Standard Science implementation pages [NOT CHECKED]; data.gov catalog [NOT CHECKED].
- **Existing solutions found (first pass):**
  - Silencing Science Tracker (Columbia Sabin Center), Union of Concerned Scientists tracking, Institute for Policy Integrity, GW Regulatory Studies Center [all RECALL, NOT VERIFIED THIS SESSION]: track incidents or review rules qualitatively; I do not know of a reproducibility-artifact audit.
  - Academic reproducibility checkers (for papers), not for rules.
- **Gap hypothesis:** SPECULATION: nobody scores federal rules and agency reports against the order's own transparency test. Low confidence because incumbent search was limited.
- **Possible product angle:** A reproducibility ledger for rulemaking: for each significant rule or agency scientific report, list the datasets, models and code it relies on and whether each is retrievable; neutral scoring that applies the administration's stated standard to every agency.
- **Who would use it:** Regulatory reporters; OIRA watchers; NGO and industry commenters; congressional committee staff of both parties; scientific integrity officials.
- **News hook:** "Graded on its own standard": how many rules that cite Gold Standard Science ship their data and code.
- **Biggest kill risk:** Coding is subjective and labor-intensive, so the result can be dismissed as partisan; an incumbent I could not search for already does it; the legal qualifiers make "non-compliance" unprovable.
- **Scores (1-5):** impact 3 / gap 3 (unverified; could be 4) / recognition 4 / adoption 3 / sophistication 3 / feasibility 3.

### D13-05. Commerce's 2026 ban on noise infusion: data users cannot tell how much small-area data will be suppressed or coarsened

- **Origin:** own discovery
- **Problem in plain terms:** A Department of Commerce policy restricts Census and BEA to coarsening and suppression for confidentiality protection and prohibits noise infusion (which includes differential privacy). Users of small-area and small-population statistics do not know which products change or how much detail disappears.
- **Concrete example:** VERIFIED (DataIndex): Quarterly Workforce Indicators use noise infusion today; BEA announced in April 2026 that it would adopt noise infusion for economic survey products, which the policy would stop; the 2020 Census used it. The authors say the policy does not specify affected products, allowed methods, or expected suppression.
- **Who has acknowledged it:**
  - Marcum, Maury and Jarosz, DataIndex: fallback options are higher aggregation, cell suppression or withholding products; they ask Commerce to publish an implementation plan with expected suppression and a comment process. "A New Commerce Policy Could Mean Less Public Data, Not Better Public Data", https://dataindex.us/newsletter/article/5ed3272e-9a35-4f38-881b-c62ad45d6a56 , June 11, 2026. [OPENED]
  - ASA Midyear Update: the order permits coarsening and suppression, prohibits noise infusion, raises user concern about small-area statistics and public-use microdata, and appears to conflict with agency authority under the Evidence Act and the Trust Regulation. [OPENED]
  - Commerce policy page: https://www.commerce.gov/opog/disclosure-avoidance-statistical-products [returned 403 to the fetcher; NOT OPENED].
- **Still unresolved as of late 2026?** Unclear. Verified as open in June-September 2026. I could not check whether Commerce or Census has since published an implementation plan.
- **How professionals handle it today:** Waiting and writing letters. INFERENCE: demographers who analyzed the 2020 differential-privacy demonstration files could redo that style of analysis for a suppression regime, but no such product was named in the sources I opened.
- **Why it remains unresolved:** The policy is recent, unspecified, and issued above the statistical agencies; the affected agencies have lost staff.
- **Can software from an outsider help?** Partly. An outsider can simulate standard suppression rules (primary thresholds plus complementary suppression) on published tables to estimate what would vanish by geography and group. The real rules are unknown, so results would be scenarios, and confidential microdata are not available.
- **Public data and access:** Census API (free key now required) [CHECKED]; 2020 Census DHC and ACS 5-year tables; QWI and LODES downloads; BEA regional data API [NOT CHECKED]; Census 2010 demonstration data products from the 2020 disclosure-avoidance debate [RECALL, NOT CHECKED].
- **Existing solutions found (first pass):** IPUMS NHGIS analyses of 2020 demonstration data; academic papers on differential privacy accuracy; Urban Institute privacy work; OpenDP and Tumult open-source libraries [all RECALL, NOT VERIFIED THIS SESSION]. These address noise infusion. I did not find a public estimate of the suppression alternative.
- **Gap hypothesis:** SPECULATION: nobody has published a place-by-place estimate of which statistics disappear under a suppression-only regime. Low confidence.
- **Possible product angle:** A scenario simulator: choose threshold rules, run primary and complementary suppression on real published tables, and show each county, tract, tribal area or industry cell that would go dark, with a lookup by place.
- **Who would use it:** State data centers; redistricting and demography staff; tribal governments; local planners; DataIndex, ASA, Population Reference Bureau, APDU; local newsrooms.
- **News hook:** "Type in your county: here is what the Census could no longer tell you."
- **Biggest kill risk:** The policy is clarified, narrowed or reversed; Census publishes its own impact analysis; academic demography groups with deeper expertise do it first; scenario assumptions are attacked as speculative.
- **Scores (1-5):** impact 4 / gap 3 (low confidence) / recognition 3 / adoption 3 / sophistication 5 (complementary suppression is a hard optimization problem; reconstruction-risk analysis) / feasibility 2.

### D13-06. NIH's data-sharing mandate: no public accounting of whether funded projects shared what they promised

- **Origin:** seed lead
- **Problem in plain terms:** Since January 2023 most NIH awards carry a Data Management and Sharing plan. Whether the promised data were deposited is checked, if at all, inside annual progress reports that are not public. Funders, institutions and the public cannot see compliance.
- **Concrete example:** VERIFIED: NIH notice NOT-OD-26-100 (July 29, 2026) moves all awards to a new plan format in FY2027, ends prior approval for plan changes, and from Oct 1, 2026 makes the annual progress report (RPPR section C.5.c) the place to report sharing progress. The notice does not say compliance data will be published and names no consequences. https://grants.nih.gov/grants/guide/notice-files/NOT-OD-26-100.html [OPENED]. A companion notice (NOT-OD-26-046) describes the new form as aiding compliance monitoring [SEARCH-RESULT ONLY].
- **Who has acknowledged it:**
  - NIH, by redesigning the plan and monitoring mechanism three years in (notices above).
  - Meta-research: an assessment of data and code sharing in research funded by the Nathan Shock Centers 2017-2022 screened 507 full-text articles by hand to establish a baseline (Innovation in Aging, 2026, DOI 10.1093/geroni/igag090) [OPENED abstract via Europe PMC]. A 2026 survey at one academic medical center studied researcher readiness and perceived burden (JMLA, DOI 10.5195/jmla.2026.2361) [OPENED abstract].
  - Executive Order 14303 lists reproducibility and transparency first among its tenets. [OPENED]
- **Still unresolved as of late 2026?** Partly. NIH tightened internal reporting in October 2026; nothing public measures outcomes. I found no GAO or OIG audit of DMS compliance (search limited).
- **How professionals handle it today:** Program officers read progress reports; librarians and research offices help investigators comply; meta-researchers hand-code samples of papers.
- **Why it remains unresolved:** Plans are not public; grants, papers and datasets are linked weakly; data-availability statements are free text; incentives for enforcement are low.
- **Can software from an outsider help?** Partly. Public sources allow grant-to-paper-to-dataset linkage and classification of availability statements at scale. Plans and progress reports are not public, so "promised versus delivered" cannot be measured directly.
- **Public data and access:**
  - NIH RePORTER API v2 (POST, no key): https://api.reporter.nih.gov/v2/projects/search [CHECKED: 72,849 FY2026 project records].
  - Europe PMC REST API with full text and data-availability sections [CHECKED].
  - DataCite API: only 11,535 dataset DOIs carry an NIH funder name in metadata [CHECKED] - INFERENCE: funder linkage in repository metadata is too sparse to measure compliance directly, which is part of the problem.
  - PubMed/PMC grant links; GEO, SRA, dbGaP, Zenodo, Dryad, Figshare, OSF, Dataverse APIs [NOT CHECKED].
- **Existing solutions found (first pass):** DataSeer (commercial audits for funders and publishers), PLOS Open Science Indicators, ODDPub and rtransparent (open-source detectors of data and code statements), NIH's Generalist Repository Ecosystem Initiative, OA.Report for open-access compliance [all RECALL, NOT VERIFIED THIS SESSION].
- **Gap hypothesis:** INFERENCE: detectors exist, but there is no public, grant-level or institute-level scoreboard for the 2023 policy cohort, whose first papers are now appearing.
- **Possible product angle:** An open linkage graph (award to publication to dataset or code) with an availability-statement classifier and link checker ("available on request" versus resolvable deposit), reported by institute and institution rather than by named investigator.
- **Who would use it:** NIH Office of Science Policy and institute data officers; university research data librarians; meta-researchers; Retraction Watch, STAT and Science reporters; congressional science committee staff.
- **News hook:** "Three years into NIH's data-sharing rule, how much data can anyone actually download?"
- **Biggest kill risk:** DataSeer or NIH already has this internally; many awards legitimately have no data due yet (sharing is due at publication or end of award), so early numbers mislead; naming individuals invites error and harm.
- **Scores (1-5):** impact 3 / gap 3 / recognition 3 / adoption 3 / sophistication 4 / feasibility 3.

### D13-07. Federal research-misconduct oversight has thinned to near zero output

- **Origin:** seed lead (ORI capacity), extended by own discovery (NSF OIG)
- **Problem in plain terms:** The two federal offices that oversee research misconduct are producing very few findings, and one has reportedly stopped investigating in-house. Universities investigate themselves with less federal review.
- **Concrete example:** VERIFIED: ORI released two misconduct findings in 2025, the fewest since at least 2006, against a typical ten or so per year (Retraction Watch, Dec 18, 2025, republished by The Scientist: https://www.the-scientist.com/us-office-of-research-integrity-reported-just-two-misconduct-cases-in-2025-73926 [OPENED]). ORI's own summary of 2025: 446 allegations received, 147 oversight cases opened, 177 matters closed (https://ori.hhs.gov/blog/ori-continues-advance-research-integrity-through-oversight-education-and-partnership , Aug 4, 2026 [OPENED]).
- **Who has acknowledged it:**
  - House Science Investigations and Oversight Subcommittee hearing, June 24, 2026: a member cited reports that NSF OIG can no longer independently investigate misconduct after buyouts; the NSF OIG witness said the office pivoted after staffing losses on its research integrity teams. AIP FYI, https://www.aip.org/fyi/house-science-republicans-examine-grant-fraud , June 26, 2026. [OPENED]
  - CASRAI editorial summary citing NSF's FY2027 budget justification and Science reporting: about 22 OIG positions eliminated (roughly 24%) since January 2025; all investigative scientists left; cases referred to grantee institutions. https://casrai.org/news/nsf-oig-research-misconduct-capacity-2026 , July 30, 2026. [OPENED; secondary source, primary documents not opened]
  - NSF OIG Semiannual Report, Oct 2025-Mar 2026: reports one NSF research-misconduct finding in the period; case summaries describe university-run investigations. https://nsf-gov-resources.nsf.gov/files/Semiannual_Report_to_Congress_10-1-25%20to%203-31-26.pdf [OPENED]
- **Still unresolved as of late 2026?** Yes, on the evidence above. HHS told Retraction Watch that ORI's investigative division continues its work.
- **How professionals handle it today:** Institutional research integrity officers run inquiries; volunteer sleuths post on PubPeer; journals retract slowly; DOJ uses the False Claims Act in a few cases ($15 million of FY2025 recoveries tied to falsified research data and images, per the hearing summary).
- **Why it remains unresolved:** Staffing, leadership turnover, confidentiality rules, and institutional conflicts of interest.
- **Can software from an outsider help?** No for the core problem (investigative capacity and authority). Partly at the margin: detection tools and public case-tracking.
- **Public data and access:** ORI case summaries and annual reports (https://ori.hhs.gov); NSF OIG case closeout memoranda and "by the numbers" page (https://oig.nsf.gov/investigations/research-misconduct/by-the-numbers [SEARCH-RESULT ONLY]); Federal Register debarment notices [CHECKED API]; Retraction Watch database [CHECKED].
- **Existing solutions found (first pass):** Retraction Watch reporting and database; PubPeer; commercial image-integrity tools (Imagetwin, Proofig) and publisher systems (STM Integrity Hub, named in the Tech Policy Press piece); Problematic Paper Screener (https://dbrech.irit.fr/pls/apex/f?p=9999:1 [CHECKED: 200]).
- **Gap hypothesis:** INFERENCE: the gap is institutional, not technical. A longitudinal public dataset of federal findings, time-to-finding and sanctions would be a modest accountability aid; Retraction Watch already covers the news.
- **Possible product angle:** None that I would recommend as the single project. At most, a small open dataset joining ORI findings, NSF closeouts, debarments and retractions.
- **Who would use it:** Research integrity officers; science reporters; congressional staff.
- **News hook:** Already written by Retraction Watch and Science.
- **Biggest kill risk:** Software does not address the cause; incumbents own the beat.
- **Scores (1-5):** impact 4 / gap 2 / recognition 3 / adoption 2 / sophistication 2 / feasibility 3.

### D13-08. USDA crop statistics have lost respondent trust; markets and farmers lack a transparent independent check

- **Origin:** own discovery
- **Problem in plain terms:** NASS acreage and production reports move commodity markets and feed farm programs. Response to the underlying surveys has fallen to record lows, a large corn-acreage revision drew wide criticism, and the agency has lost about 40% of its staff while relocating.
- **Concrete example:** VERIFIED (ASA Midyear Update, citing Reuters of Feb 10, 2026 and AgWeb): NASS's final estimate of 2025 harvested corn acreage differed substantially from earlier estimates, prompting a USDA review; the March 2026 Prospective Plantings response rate fell to 38% from 44%; NASS plans a roughly 35% sample increase for the June acreage report, plain-language uncertainty discussion, and annual forecast-versus-final reviews, pending OMB approval. Staffing: 800 (FY24) to 484 (July 2026) per OPM data in the ASA table. [OPENED via ASA report; Reuters and AgWeb pages blocked the fetcher]
- **Who has acknowledged it:** NASS Administrator and the Agricultural Statistics Board chair (as reported in the ASA update); ASA; USDA said a NASS modernization plan would follow in summer 2026 (ASA update, citing a July 15 report). [OPENED via ASA report]
- **Still unresolved as of late 2026?** Partly. Remedies were announced; I did not verify whether the modernization plan was released or whether response recovered.
- **How professionals handle it today:** Traders and analysts buy private satellite and survey-based estimates; NASS publishes the Cropland Data Layer after the season; USDA's Farm Service Agency publishes certified acreage from August [RECALL, NOT VERIFIED THIS SESSION].
- **Why it remains unresolved:** Voluntary response is falling, staff were cut and relocated, and in-season estimation without farmer reports is technically hard.
- **Can software from an outsider help?** Partly. Open satellite imagery and historical CDL labels allow an independent in-season acreage estimate with stated uncertainty. It would be a check, not a replacement, and would compete with well-funded commercial products.
- **Public data and access:** CropScape / Cropland Data Layer https://nassgeodata.gmu.edu/CropScape/ [CHECKED: 200]; NASS Quick Stats API; FSA crop acreage data; Sentinel-2 and Landsat/HLS imagery [NOT CHECKED].
- **Existing solutions found (first pass):** Commercial crop-intelligence vendors; academic in-season crop mapping groups (for example NASA Harvest, George Mason's CropScape team) [RECALL, NOT VERIFIED THIS SESSION]. I could not search for an open, public, in-season national acreage estimate.
- **Gap hypothesis:** SPECULATION: an open, reproducible, uncertainty-quantified in-season acreage estimate published before NASS reports may not exist publicly. Likely crowded commercially.
- **Possible product angle:** Open in-season corn and soybean acreage nowcast with full code, published ahead of the June and final reports, scored against NASS afterwards.
- **Who would use it:** Farm economists at land-grant universities; ag reporters (Reuters, AgWeb, DTN); farmer cooperatives; NASS methodologists as an external benchmark.
- **News hook:** "An open-source second opinion on the numbers that move grain markets."
- **Biggest kill risk:** Commercial and academic incumbents are far ahead; compute and labeling cost; a wrong public forecast in a market-moving domain.
- **Scores (1-5):** impact 4 / gap 2 / recognition 3 / adoption 3 / sophistication 4 / feasibility 2.

---

## Leads checked and dropped

- **Grant terminations documentation:** saturated. Grant Witness (now https://grantwitness.org/, Raft Foundation project) covers NIH, NSF, EPA, CDC, SAMHSA, AHRQ and NOAA with weekly updates, CC0 data and Zenodo archives; weekly reports dated Dec 14, 2026. [OPENED]
- **Clinical-trial results reporting:** saturated. FDAAA TrialsTracker (Bennett Institute, Oxford) is live with data dated Dec 15, 2026 (its counters did not render for the fetcher). https://fdaaa.trialstracker.net/ [OPENED]
- **Open alternative inflation and jobs indicators:** not pursued as a product. BLS has itself published imputation tables, a monthly CPI response-rate series (from June 2026), variance estimates and Monthly Labor Review analyses of the October 2025 shutdown gap [search-result titles from bls.gov], and says it is rehiring field staff. Private and regional-Fed alternatives (PriceStats, Truflation, Revelio Labs, Chicago Fed) are well resourced [RECALL, NOT VERIFIED THIS SESSION]. The surviving wedge is transparency about data quality, captured in D13-02.
- **Paper mills, image manipulation, AI-generated papers (detection):** saturated by publisher and commercial tooling and by academic sleuths; a search summary cites one publisher tool flagging up to one in seven submissions [SEARCH-RESULT ONLY]. The downstream wedge (discredited papers cited by policy and guidelines) is folded into D13-03; Digital Science already does this commercially with Dimensions.
- **Hallucinated citations in court filings:** saturated. Charlotin database (2,441 decisions) and CiteProof.
- **Hallucinated citations in scholarly manuscripts:** saturated for authors and reviewers (Hallucinator, citegate, refcheck, GPTZero). Only the government-corpus application survives (D13-03).
- **Retracted research cited in court opinions and patents:** not checked this session (search budget). Belongs with the courts scout; technically an extension of D13-03 using CourtListener and patent citation data.
- **NIH/NSF peer-review and grant-review capacity:** could not verify current status (searches failed). The only related verified fact: NSF had issued about 1,600 grants by June 22, 2026 versus over 3,000 a year earlier (AIP, citing Grant Witness). Not software-solvable by an outsider.
- **NCES collapse:** real (12 staff as of July 1, 2026, from about 100; 25 of 74 studies inactive), already tracked by ASA; lost surveys cannot be rebuilt by software.
- **Census noncitizen-voting report as a standalone replication target:** inputs are confidential administrative records; folded into D13-04 as an example.
- **Statistical-agency staffing tracker:** ASA already assembled it from OPM's new monthly data; too small to stand alone, could be a module of D13-01.
- **GAO 2025 High-Risk List as a source for this territory:** checked; none of the 38 areas concerns the statistical system or research integrity directly (closest: EPA chemical assessments, improper-payment estimates). https://www.gao.gov/products/gao-25-107743 [OPENED]

## Observations

1. **The monitors are asking for help in writing.** ASA's reports describe volunteer emails, reliance on media reports for staffing data, and a missing response-rate database. That is rare: a named professional body stating its tooling gap. D13-01 and D13-02 could be one product ("vital signs and change log for federal statistics") with ASA and DataIndex as first users.
2. **DataIndex is the incumbent to respect.** It has the policy expertise, FAS backing, 120 rated collections and a terminations tracker. A solo project should feed it (automated evidence) rather than duplicate it. Its code is stated to be GPL v3; the repository should be located before any build decision.
3. **In research integrity, detection is crowded and enforcement is the bottleneck.** ORI and NSF OIG output fell for staffing reasons. New detectors do not change that.
4. **Citation audits have a base-rate problem.** The MAHA case made national news, but my 60-document Federal Register pilot found no fabricated or retracted DOI. A real audit must parse free-text footnotes (only 1,122 Federal Register documents since 2015 contain "doi.org") and should target report-style documents (commission reports, advisory committee slides, state agency reports, consultant deliverables), where the known cases occurred, not only rules.
5. **Access friction is growing.** BLS returned 403 to scripted requests; the Census API now requires a key; OpenAlex meters unauthenticated use. Budget engineering time for polite, keyed, cached ingestion.
6. **Dating note.** Several strong sources are very recent (ASA Nov 17, 2026; BLS pages modified Dec 10-18, 2026), so status claims here are current; D13-04 and D13-05 status after September 2026 is unverified.
7. **Search limitation.** Because general search was mostly unavailable, absence-of-incumbent statements in D13-03, D13-04, D13-05 and D13-08 are weaker than the wording of a normal first pass. Treat their gap scores as provisional.

## Sources consulted

Opened (page, PDF text or API response):
- https://www.amstat.org/policy-and-advocacy/the-nation's-data-at-risk-meeting-american's-information-needs-for-the-21st-century
- https://www.amstat.org/docs/default-source/amstat-documents/FedStatHealth_MidYearUpdate.pdf?v=1
- https://www.amstat.org/docs/default-source/amstat-documents/ResponseRates.pdf
- https://www.amstat.org/the-nations-data-at-risk-year-two-ongoing-monitoring
- https://dataindex.us/ ; https://dataindex.us/collections/ ; https://dataindex.us/terminations-tracker ; https://dataindex.us/about-us ; https://dataindex.us/newsletter/ ; https://dataindex.us/newsletter/article/5ed3272e-9a35-4f38-881b-c62ad45d6a56
- https://www.bls.gov/osmr/response-rates/home.htm ; https://www.bls.gov/cpi/tables/imputation.htm ; https://www.bls.gov/cpi/tables/variance-estimates/home.htm ; https://www.bls.gov/cpi/notices/2026/data-collection-update.htm
- https://www.census.gov/library/publications/2026/dir/noncitizen-voting-in-the-2020-election.html
- https://mdi.georgetown.edu/response-to-voter-record-analysis/
- https://www.federalregister.gov/documents/2025/05/29/2025-09802/restoring-gold-standard-science (raw text via API) ; https://www.federalregister.gov/api/v1/documents.json (several queries)
- https://www.gao.gov/products/gao-25-107743
- https://arxiv.org/abs/2605.07723 ; https://arxiv.org/abs/2602.14793
- https://restofworld.org/2026/government-ai-hallucinations-south-africa-deloitte/
- https://www.politifact.com/article/2025/may/30/MAHA-report-AI-fake-citations/
- https://gptzero.me/news/making-america-hallucinate-again-gptzero-detects-new-errors-in-major-government-report/
- https://www.southernfriedscience.com/phantom-science-ai/
- https://techpolicy.press/the-next-national-security-challenge-is-research-integrity
- https://www.bu.edu/eng/2026/06/17/fictional-bibliographies/
- https://www.damiencharlotin.com/hallucinations/
- https://retractionwatch.com/?p=136043
- https://www.the-scientist.com/us-office-of-research-integrity-reported-just-two-misconduct-cases-in-2025-73926
- https://ori.hhs.gov/blog/ori-continues-advance-research-integrity-through-oversight-education-and-partnership
- https://casrai.org/news/nsf-oig-research-misconduct-capacity-2026
- https://www.aip.org/fyi/house-science-republicans-examine-grant-fraud
- https://nsf-gov-resources.nsf.gov/files/Semiannual_Report_to_Congress_10-1-25%20to%203-31-26.pdf
- https://grants.nih.gov/grants/guide/notice-files/NOT-OD-26-100.html
- https://grantwitness.org/ ; https://fdaaa.trialstracker.net/
- APIs and data endpoints loaded: https://api.crossref.org ; https://api.openalex.org ; https://gitlab.com/crossref/retraction-watch-data ; https://api.reporter.nih.gov/v2/projects/search ; https://api.datacite.org ; https://www.ebi.ac.uk/europepmc/webservices/rest/search ; https://api.regulations.gov/v4/documents ; https://data.opm.gov/explore-data/data/data-downloads ; https://api.census.gov ; https://api.github.com/search/repositories ; https://nassgeodata.gmu.edu/CropScape/ ; https://dbrech.irit.fr/pls/apex/f?p=9999:1

Attempted, not retrievable (403 or blocked): https://www.commerce.gov/opog/disclosure-avoidance-statistical-products ; https://www.reuters.com/business/usdas-reputation-suffers-after-massive-revisions-us-corn-acres-2026-02-10/ ; https://www.agweb.com/news/crops/crop-production/usda-faces-record-low-acreage-survey-response-nass-seeks-rebuild-trust ; https://direct.mit.edu/qss/article/4/1/68/114155/The-spread-of-retracted-research-into-policy ; https://www.gao.gov/search ; https://www.overton.io/ (title only) ; ORI 2025 annual report PDF (served HTML) ; https://www.bls.gov/cpi/tables/imputation-cs-data.htm (403 to script).
