# Discovery notes: Immigration and administrative backlogs

Scout territory: the immigration system (USCIS, EOIR immigration courts, ICE detention, CBP, consular processing) and administrative backlogs across agencies (SSA, VA, FOIA, MSPB/NLRB/EEOC, benefit-eligibility systems). Date of research: 2026-12-18.

**What I found, in one paragraph.** This territory has severe, well-documented, unresolved problems, and it is also one of the most heavily instrumented by outside organizations. On the immigration side, TRAC, the Deportation Data Project, Vera, the Marshall Project, ProPublica, Lawfare, Human Rights Watch, the American Immigration Council and Niskanen already publish trackers, datasets or tools for nearly every seed lead; I found an incumbent for each one within a few searches. The largest remaining openings are narrower than the seed leads suggest: (a) in absentia removal orders and hearing-notice failures, where the raw court data are public but the agency does not publish appearance data; (b) VA claims-quality errors during the automation push, where rich public data exist (Board decision text, a monthly regional-office error workbook) and I found only one newsroom investigation and one individual's dataset; (c) outcome and compliance coding of the roughly 105,000 immigration habeas cases, which incumbents count but still code partly by hand. Several high-impact problems (Medicaid work-requirement verification, SAVE citizenship checks, FOIA processing, federal-employee appeals) are real but are not fixable by an outsider without state or agency data. No candidate scores above 3 on gap.

**How I searched.** Acknowledgment sources first (GAO products, congressional letters, OGIS, CBPP, KFF, Brookings, investigative newsrooms), then current-status checks for late 2026, then data probes with curl (EOIR FOIA library, EOIR reading room, ProPublica CSV, VA workbooks and decision files, FOIA.gov API, SNAP QC site, ACIS, CourtListener API), then first-pass incumbent searches. About 75 tool calls. Labels: VERIFIED = I opened a source that states it; INFERENCE = my reasoning; SPECULATION = plausible, untested. [OPENED] = page content retrieved in this session; [SEARCH-RESULT ONLY] = seen only in a search summary, not opened.

---

## Problems

### D03-01. In absentia removal orders and hearing-notice failures in immigration court
- **Origin:** own discovery (surfaced from NPR and GAO material while checking the EOIR seed lead)
- **Problem in plain terms:** People are being ordered deported without being present at their hearing in far larger numbers than before. Attorneys report clients who say they never received a hearing notice, hearings that were moved, and courts that closed or reshuffled dockets. The court system does not publish data on who actually appears, so nobody outside can separate "chose not to come" from "was never told" or "was afraid of arrest at the courthouse".
- **Concrete example:** A person whose hearing is advanced or moved to another court after a docket reshuffle misses it, receives an in absentia order, and must then file a motion to reopen proving lack of notice. San Francisco's court (about 117,000 pending cases) was slated to close on 2026-09-14 per NPR [SEARCH-RESULT ONLY], which implies mass re-calendaring.
- **Who has acknowledged it:**
  - GAO: FY2016-2023 in absentia rate was 34 percent for non-detained removal cases; EOIR did not track or report hearing appearances. Recommendation 1 (record appearances) closed as implemented; recommendation 2 (periodically publish appearance data) still open, with GAO awaiting a status update as of April 2026. "Immigration Courts: Actions Needed to Track and Report Noncitizens' Hearing Appearances", GAO-25-106867, https://www.gao.gov/products/gao-25-106867, 2024-12-19 [OPENED] VERIFIED.
  - NPR: analysis found in absentia orders in FY2025 nearly tripled the prior year. https://npr.org/2025/12/22/nx-s1-5583971/trump-ice-immigration-arrests-deportation-no-shows, 2025-12-22 [SEARCH-RESULT ONLY; fetch timed out].
  - The New Republic, citing a university analysis: in absentia orders tripled nationally between February 2025 and June 2026; monthly counts above 48,000 as of October. https://newrepublic.com/article/217221/trump-denying-immigrants-due-process [SEARCH-RESULT ONLY].
  - BIA precedent (Matter of Laurent Castro, 2026) directing judges to enter in absentia orders rather than continue when notice was served [SEARCH-RESULT ONLY].
- **Still unresolved as of late 2026?** Yes. The GAO public-reporting recommendation is open (VERIFIED). EOIR's own framing is that the backlog is falling (a release cited in search results claims about 974,000 FY2026 completions and a 678,000 reduction since January 2025 [SEARCH-RESULT ONLY]); how much of that is in absentia orders is exactly what is contested.
- **How professionals handle it today:** Attorneys and legal-aid staff check hearing dates one A-number at a time on EOIR's Automated Case Information System (ACIS) web page or phone line; EOIR itself advises checking at least weekly [SEARCH-RESULT ONLY]. Journalists and researchers download the monthly EOIR CASE data dump or rely on TRAC's tools.
- **Why it remains unresolved:** Agency incentive (completions count as progress), no legal duty to publish appearance data, mailed paper notices, staff losses at courts, and a case-status site that blocks automation.
- **Can software from an outsider help?** Partly. Aggregate analysis is fully open to an outsider. Case-level alerts are not: ACIS embeds hCaptcha (VERIFIED: the string appears in the page I fetched), so an automated hearing-date monitor would have to defeat bot detection, which is a legal and ethical non-starter.
- **Public data and access:**
  - EOIR CASE data, https://www.justice.gov/eoir/foia-library-0 linking to https://fileshare.eoir.justice.gov/EOIR%20Case%20Data%202026-1201.zip. One ZIP, 4.64 GB, last modified 2026-12-02; no login. [CHECKED: HTTP 200, content-length 4,641,362,849; reading the ZIP's central directory by range request shows A_TblCase.csv, B_TblProceeding.csv, tbl_schedule.csv, tbl_Court_Motions.csv, tblAppeal.csv, and lookup tables including tblAdjournmentcodes.csv and tblLookupNOTICE.csv.]
  - ACIS, https://acis.eoir.justice.gov/en/. Per-A-number lookup, hCaptcha present. [CHECKED: page fetched, 3 hCaptcha references.]
- **Existing solutions found (first pass):**
  - TRAC (Syracuse): monthly immigration-court tools from a standing FOIA; methodology and code not open. Not opened this session.
  - NPR and the unnamed university analysis: one-off counts of in absentia orders.
  - Deportation Data Project: hosts immigration data and documentation (site returned a Cloudflare challenge to curl; not loaded).
  - Berkeley Law, "Exploratory Data Analysis of BIA Case" (August 2026) on the March 2026 release [SEARCH-RESULT ONLY]: appeals side, not hearings.
  - Apify actor "EOIR Case Status & Hearing Date Lookup" (https://apify.com/burbn/automated-case-information) [SEARCH-RESULT ONLY]: commercial scraper for law firms; presumably works around the captcha; not vetted.
  - Human Rights Watch Immigration Client Locator: monitors ICE's locator, not EOIR hearings (see D03-02).
- **Gap hypothesis:** INFERENCE. Nobody publishes an open, reproducible, monthly pipeline that links schedule changes (advanced, moved, re-calendared hearings; court closures; judge departures) to subsequent in absentia orders and motions to reopen, by court and judge. The GAO-requested appearance data remain unpublished, so the best available proxy has to be built from tbl_schedule and motions tables.
- **Possible product angle:** An open "in absentia observatory": monthly diff of the CASE dump, hearing-level event reconstruction, court/judge panels, and a methods note on what the data can and cannot show about notice. Deliver data extracts to reporters and legal-aid organizations.
- **Who would use it:** Immigration reporters (NPR, Marshall Project, local outlets), legal-aid litigation teams preparing motions to reopen and pattern evidence, AILA chapters, congressional oversight staff, academics.
- **News hook:** How many removal orders followed a hearing the court itself had moved.
- **Biggest kill risk:** TRAC or the academic group already publishes the same cut; and the CASE data may not record notice service well enough to support the central claim.
- **Scores (1-5):** impact 5 (deportation orders without a hearing) / gap 3 (analyses exist, no open monitor, agency data unpublished) / recognition 4 / adoption 3 (aggregate use is permissionless; case-level use blocked) / sophistication 3 (large relational data, event reconstruction) / feasibility 4 (one public file, no fees).

### D03-02. Families and attorneys cannot reliably locate people in ICE custody
- **Origin:** seed lead
- **Problem in plain terms:** ICE's Online Detainee Locator System (ODLS) is the only public way to find a detained person. Lawmakers and attorneys say entries appear late, show the wrong facility, or vanish, while transfers have become faster and more frequent.
- **Concrete example:** The lawmakers' letter describes people not added for days or weeks, some deported before their location appeared, and the locator pointing to facilities that deny holding the person (VERIFIED from the press release below).
- **Who has acknowledged it:**
  - Senators Warren and Luján, Representatives Escobar and Underwood and more than 30 colleagues asked the DHS Inspector General to evaluate ODLS gaps; they cite an ICE policy of updating within eight hours and more than 70,000 people in custody. Press release, https://www.warren.senate.gov/newsroom/press-releases/warren-lujan-escobar-underwood-lead-32-lawmakers-in-pressing-homeland-security-watchdog-to-investigate-detainee-locator-system-failures/, 2026-04-07 [OPENED] VERIFIED.
  - The Marshall Project, investigation of rapid repeated transfers, https://www.themarshallproject.org/2026/06/01/ice-transparency-immigrants-disappear-transfers, 2026-06-01 [SEARCH-RESULT ONLY; 403 on fetch].
  - American Immigration Council on people with final orders dropping out of the locator, https://www.americanimmigrationcouncil.org/blog/ice-electronically-disappears-detainee-locator/ [SEARCH-RESULT ONLY].
  - ICE's position, per search results: a spokesperson called claims that transfers are weaponized false and said people can be located easily [SEARCH-RESULT ONLY].
- **Still unresolved as of late 2026?** Unclear to yes. I found no DHS OIG report answering the April 2026 request. SPECULATION that it is pending.
- **How professionals handle it today:** Repeated manual ODLS searches by A-number or name permutations, phone calls to facilities and field offices, rapid-response hotlines, and, since early 2026, the HRW browser extension.
- **Why it remains unresolved:** The data are ICE's alone; there is no statutory update deadline (per commentary in search results); transfers outpace data entry; possible incentive problems alleged by lawmakers (attributed to the letter, not verified).
- **Can software from an outsider help?** Partly, and the obvious part is already built.
- **Public data and access:**
  - ODLS, https://locator.ice.gov/odls. Per-person lookup only. [NOT CHECKED]
  - Deportation Data Project individual-level ICE arrests, detention stints and removals from FOIA; releases through 2026-08-25 covering data to 2026-08-05; facility-level data joined April 2026 [SEARCH-RESULT ONLY; https://deportationdata.org returned a bot challenge to curl]. Anonymized, so it cannot locate a named person.
- **Existing solutions found (first pass):**
  - Human Rights Watch "Immigration Client Locator" Chrome extension: automates ODLS searches, notifies on changes, archives screenshots as an auditable history, tries name permutations, stores data locally. Documentation PDF dated 2026-03-12, https://hrw.org/sites/default/files/unmanaged/icl/en_immigration_client_locator_detailed_documentation.pdf [OPENED via pdftotext] VERIFIED.
  - ICE attorney transfer notifications announced for May 2025, per AILA [SEARCH-RESULT ONLY]; current status unknown.
  - Marshall Project, Vera "ICE Detention Trends", TRAC, Deportation Data Project for aggregate transfer analysis.
- **Gap hypothesis:** INFERENCE. The remaining gap is measurement of locator lag at scale, and that cannot be measured from public data: the FOIA records give book-in and book-out times, not when ODLS was updated. Pooling HRW-extension histories would measure it, but those are deliberately local and private.
- **Possible product angle:** Weak. Possibly an opt-in, privacy-preserving aggregation of lag observations from legal-aid organizations already using the HRW tool; that needs a partnership with HRW, not a solo build.
- **Who would use it:** Rapid-response networks, detained-docket legal-aid teams, congressional staff awaiting the OIG review.
- **News hook:** Independent measurement of how long people stay invisible after arrest or transfer.
- **Biggest kill risk:** HRW already ships the tool; any aggregation needs sensitive personal data and partners.
- **Scores (1-5):** impact 5 / gap 2 / recognition 4 / adoption 2 / sophistication 2 / feasibility 3.

### D03-03. Outcomes and court-order compliance in about 105,000 immigration habeas cases are still coded by hand
- **Origin:** seed lead (habeas surge)
- **Problem in plain terms:** Detained immigrants have filed an unprecedented number of federal habeas petitions. The filings are now well counted, but what happened in each case (granted, denied, mooted by transfer or removal, how long it took, whether the government complied) is not available as structured data.
- **Concrete example:** Lawfare's tracker lists cases where the government failed to comply with a court order, by district and violation type (for example failure to release on time, conditions imposed contrary to the order, transfer despite an order). Its methodology says it counts cases, not violations, and excludes many instances of judicial criticism (VERIFIED from the page). Search results add that Lawfare notes the courts' system has no code for violated orders [SEARCH-RESULT ONLY].
- **Who has acknowledged it:**
  - ProPublica habeas tracker: 105,205 habeas cases since January 2025, data as of 2026-12-15; filings peaked February 2026 and slowed from April 2026 but remain far above any earlier period; 8,054 cases in November 2026. https://projects.propublica.org/habeas-tracker/ [OPENED via scrape] VERIFIED.
  - Lawfare, "Tracking Government Non-Compliance in Habeas Corpus Cases", https://www.lawfaremedia.org/projects-series/trials-of-the-trump-administration/tracking-government-non-compliance-in-habeas-corpus-cases [OPENED via scrape] VERIFIED for methodology; the figure of at least 1,444 cases is [SEARCH-RESULT ONLY].
  - A federal chief judge in Minnesota listed 96 violated orders in 74 cases (reported by Reason, 2026-01-29) [SEARCH-RESULT ONLY].
  - Bloomberg Law on nine of eleven regional circuits rejecting no-bond detention, with Supreme Court review looming [SEARCH-RESULT ONLY].
- **Still unresolved as of late 2026?** Yes for volume (VERIFIED). Outcome data: partly; ProPublica published an analysis of slow-resolving districts but its downloadable file has no outcome fields.
- **How professionals handle it today:** Reporters and Lawfare staff read dockets and opinions, follow press coverage and citations between cases, and rely on judges' own lists. Attorneys share template petitions and local knowledge of judges.
- **Why it remains unresolved:** Scale; PACER fees; dockets are free text; SPECULATION (from memory, not verified this session) that remote public access to filings in immigration cases is restricted by federal rule, leaving mainly docket sheets and written opinions.
- **Can software from an outsider help?** Partly: opinion and docket-entry classification is a tractable NLP task, but strong newsrooms own the space.
- **Public data and access:**
  - ProPublica CSV, https://propublica.s3.us-east-1.amazonaws.com/projects/habeas-tracker/latest/2026-12-15/propublica_habeas_2026-12-15_all_cases_since_Jan2025.csv, about 30 MB. [CHECKED: header is state, court_id, court_name, pacer_case_id, docket_number, case_name, date_filed, month, year, date_terminated, nature_of_suit, ecf_url, presidential_term, courtlistener_url. No outcome columns.] Reuse terms not checked.
  - CourtListener / RECAP API, https://www.courtlistener.com/api/rest/v4/. [CHECKED: unauthenticated request returned "Authentication credentials were not provided"; a free account token is needed.]
- **Existing solutions found (first pass):**
  - ProPublica tracker (filings, time series, per-district downloads; sources PACER and Free Law Project).
  - Lawfare non-compliance tracker (hand-compiled, categorized).
  - "Habeas Dockets" tracker of active cases, cited by Law360 or Bloomberg [SEARCH-RESULT ONLY; not opened].
  - Reuters-style tallies of rulings finding detention unlawful (about 4,400 by February 2026, per a syndicated headline) [SEARCH-RESULT ONLY]; Bloomberg Law analyses.
- **Gap hypothesis:** INFERENCE. An open outcome-coding layer over the ProPublica case list (disposition, relief type, days to first order, re-detention, compliance flags) does not appear to be public. The wedge is real but thin, because any of these newsrooms could add it.
- **Possible product angle:** An open, validated classifier and dataset keyed to pacer_case_id, offered to the existing trackers rather than a competing site.
- **Who would use it:** ProPublica, Lawfare, Bloomberg Law reporters; habeas attorneys choosing venue arguments; federal defenders; court administrators studying workload.
- **News hook:** Grant rates and time-to-release by district and judge for the largest habeas wave on record.
- **Biggest kill risk:** Incumbents publish outcomes first; document costs and access limits make validation expensive.
- **Scores (1-5):** impact 5 / gap 2 / recognition 4 / adoption 3 / sophistication 4 / feasibility 3.

### D03-04. Rising evidence-collection errors in VA disability claims during the automation push, with no independent measurement
- **Origin:** own discovery (the seed lead was the VA backlog; the sources point to accuracy, not backlog, as the live problem)
- **Problem in plain terms:** VA says it is processing record numbers of claims and has cut its backlog. Reviewers inside VA are meanwhile sending back a growing share of decisions because the evidence was gathered wrongly. VA does not publish error rates for claims handled with its Automated Decision Support tool, so nobody outside can say whether automation, quotas or volume is responsible.
- **Concrete example:** The Beam (Howard Center, Arizona State University), republished by Military Times: evidence-collection errors rose from more than 66,000 in FY2021 to more than 329,000 in FY2026; the share of higher-level reviews returned for more evidence rose from about 23 percent to 35 percent; VA's press secretary said there is no evidence the tool causes errors and attributed the rise to a quadrupling of higher-level review filings. https://militarytimes.com/news/2026/11/05/as-the-va-leans-on-automation-errors-in-veterans-claims-soar/, 2026-11-05 [OPENED via scrape] VERIFIED.
- **Who has acknowledged it:**
  - GAO testimony: VA paid over $195 billion to over 6.9 million veterans and families in FY2025; long-standing gaps in oversight of contracted exam quality and processor training; AI use could make errors harder to detect. "VA Disability Benefits: Opportunities and Challenges to Modernizing Technology and Adopting AI", GAO-26-109137, https://www.gao.gov/assets/gao-26-109137-highlights.pdf, July 2026 [OPENED via pdftotext] VERIFIED.
  - VA OIG reports in 2026 on automated and rushed decisions (for example vaoig-25-00153-47, vaoig-25-01011-154) [SEARCH-RESULT ONLY].
  - NOTUS on mistakes tied to the race to shrink the backlog, including a union survey of Board attorneys about quotas, https://www.notus.org/agencies/veterans-affairs-backlog-benefits [SEARCH-RESULT ONLY].
  - Congressional letter on the claims backlog, 2026-03-09 (cohen.house.gov) [SEARCH-RESULT ONLY].
- **Still unresolved as of late 2026?** Yes. The Beam piece is from November 2026 and VA disputes the interpretation; VA does not separate tool errors from human errors (VERIFIED from the article).
- **How professionals handle it today:** Veterans service organizations and accredited attorneys see errors case by case. Oversight staff rely on OIG samples (dozens of claims) and VA's own accuracy rates. Reporters hand-assemble VA's monthly workbooks.
- **Why it remains unresolved:** VA controls the tagging of which claims used automation; quality review is internal; the public monthly workbooks are awkward Excel files; Board decisions are unstructured text.
- **Can software from an outsider help?** Yes for measurement and monitoring; no for attribution to the tool unless VA releases flags.
- **Public data and access:**
  - VBA Appeals Modernization Act monthly reports, https://www.benefits.va.gov/REPORTS/ama/. Excel, monthly; files found through 2026-08-31. [CHECKED: downloaded ama-08312026.xlsx, 327 KB, 13 sheets; includes duty-to-assist error counts by type (exams/medical opinions, federal records, other records, private medical records) identified by higher-level review and the Board, higher-level review outcomes (overturned, upheld, returned), and tables disaggregated by regional office.]
  - Board of Veterans' Appeals decisions, plain text, one file per decision, for example https://www.va.gov/vetapp26/Files1/A26000001.txt. [CHECKED: HTTP 200; a January 2026 decision with docket number and order text.] Volume is roughly 10,000 decisions a month per a secondary source [SEARCH-RESULT ONLY].
- **Existing solutions found (first pass):**
  - The Beam / Military Times investigation: one-time analysis of aggregate VA data.
  - Hugging Face community dataset of Board decisions 2019-present by an individual (forum post 2026-06-09): structured issue, condition, outcome, citations, reasoning; silver labels about 96 percent accurate; CC-BY-NC-4.0; a related sample covers 2,940 decisions. https://discuss.huggingface.co/t/welcome-questions-requests-and-feedback-board-of-veterans-appeals-decisions-2019-present/176644 [OPENED] VERIFIED.
  - Stanford RegLab BVA citation dataset: 324,309 single-issue decisions, 2009-2017 [SEARCH-RESULT ONLY]; predates the current system.
  - Commercial veteran-claim assistants and law-firm blogs: consumer-facing, not oversight tools (not individually checked).
- **Gap hypothesis:** INFERENCE. No public, continuously updated observatory combines (a) the monthly regional-office error series with (b) remand and grant reasons extracted from every Board decision, to show where, for which conditions, and since when evidence-gathering errors rose. The Hugging Face dataset shows the extraction is feasible but is non-commercial, individual-run and not aimed at oversight.
- **Possible product angle:** Parse the full run of monthly workbooks into tidy panels; classify remand reasons and exam-adequacy findings across the 2019-present decision corpus; publish regional-office and condition-level error trends with change-point analysis around documented automation rollouts, and state plainly that causation cannot be shown without VA's tool flags.
- **Who would use it:** DAV, VFW, American Legion and NOVA (attorney association) policy staff; House and Senate Veterans' Affairs Committee staff; Military Times, The Beam, NOTUS reporters; VA OIG analysts as a lead generator.
- **News hook:** Which regional offices and which medical conditions account for the fivefold rise in evidence errors.
- **Biggest kill risk:** Attribution: appealed cases are a selected sample and VA can keep arguing that more appeals simply surface more errors. Also the dataset author or a newsroom may already be extending in this direction.
- **Scores (1-5):** impact 4 (very large program; errors delay or deny benefits) / gap 3 (one investigation, one hobby dataset, no monitor) / recognition 4 (already national trade-press news) / adoption 4 (no permission needed) / sophistication 4 (large-corpus extraction plus panel inference) / feasibility 4 (both sources load today, free).

### D03-05. Social Security service metrics removed or interrupted
- **Origin:** seed lead
- **Problem in plain terms:** In summer 2025 SSA stopped publishing many monthly customer-service measures. Some came back; others did not. Congress and the public cannot check claims of improved service against consistent data.
- **Concrete example:** CBPP reports SSA no longer shares hold times or callback waits on the 800 number, appointment waits, or the processing-center backlog, and that in May 2026 SSA published no update at all to its monthly measures (VERIFIED from the CBPP post).
- **Who has acknowledged it:**
  - CBPP, "New Data Show Social Security Staff Cuts Harm Service Delivery in Every State": more than 8,000 workers gone in 15 months; 42 states and DC lost more than 10 percent of SSA staff between January 2025 and April 2026 (OPM data); more than 3,800 fewer customer-service staff. https://www.cbpp.org/blog/new-data-show-social-security-staff-cuts-harm-service-delivery-in-every-state [OPENED via scrape] VERIFIED.
  - Senator Warren's office: 48 benchmarks removed (press release 2025-09-05) [SEARCH-RESULT ONLY]. House Ways and Means Democrats' letter, 2025-07-14 [SEARCH-RESULT ONLY].
  - SSA's position: new metrics are more accurate and service is improving; FY2026 field-office wait just under 21 minutes; 911,000 initial disability claims pending and 191-day average processing at FY2026 year end [SEARCH-RESULT ONLY].
- **Still unresolved as of late 2026?** Partly. Some measures restored; key ones still absent per CBPP.
- **How professionals handle it today:** Analysts at CBPP and congressional offices compare archived pages, OPM staffing data and SSA budget documents; reporters use the Internet Archive.
- **Why it remains unresolved:** Agency choice; no statute fixes which service metrics must be public.
- **Can software from an outsider help?** Partly. Archiving and reconstruction are possible; unpublished measures cannot be recreated.
- **Public data and access:**
  - SSA performance pages, https://www.ssa.gov/ssa-performance. [CHECKED: curl received HTTP 403 "Access Denied" from the site's edge protection; pages are readable in a browser but resist scripted collection.]
  - SSA open-data pages (for example https://www.ssa.gov/open/data/FO-Answer-Busy-Rate.html) [SEARCH-RESULT ONLY]; freshness not checked.
  - OPM workforce data used by CBPP [NOT CHECKED].
- **Existing solutions found (first pass):** CBPP analyses; congressional staff reports; Internet Archive; dataindex.us Federal Data Terminations Tracker (28 terminated products as of July 2026, government-wide) [SEARCH-RESULT ONLY].
- **Gap hypothesis:** INFERENCE. No continuous, versioned record of every SSA service metric (what was published, when it changed definition, when it went missing). Value is modest because the missing numbers stay missing.
- **Possible product angle:** A versioned archive with definition-change detection; better treated as one module of D03-06 than as a product.
- **Who would use it:** CBPP and Urban analysts, Ways and Means and Finance Committee staff, disability-representative groups, beat reporters.
- **News hook:** A change log of what SSA stopped telling the public and when.
- **Biggest kill risk:** It is a dashboard of absences; SSA can restore or redefine metrics at will; the site blocks scripted access.
- **Scores (1-5):** impact 4 / gap 2 / recognition 3 / adoption 4 / sophistication 2 / feasibility 3.

### D03-06. Backlog-reduction claims across agencies cannot be independently audited
- **Origin:** own discovery (cross-cutting synthesis; the grouping is my INFERENCE, each component is sourced)
- **Problem in plain terms:** In 2026 several agencies announced falling backlogs while outside sources reported offsetting signals: errors, re-filings, missing data, or cases closed without a decision on the merits. There is no common, open accounting of where the cases went.
- **Concrete example:** VA reports a claims backlog under 100,000 while higher-level review filings quadrupled and returned decisions rose (D03-04, VERIFIED). EOIR reports a large backlog cut while in absentia orders tripled (D03-01). SSA reports a 30 percent disability backlog cut while key service metrics are unpublished (D03-05). USCIS's pending caseload reached a record of more than 12.8 million at the end of FY2026 Q3 despite fewer filings, per Niskanen [SEARCH-RESULT ONLY].
- **Who has acknowledged it:** Each piece separately: GAO (EOIR appearance data unpublished, VERIFIED); CBPP (SSA, VERIFIED); The Beam (VA, VERIFIED); Bloomberg Government, December 2026, on DHS data disclosures drying up [SEARCH-RESULT ONLY]; Marshall Project, July 2026, on ICE data [SEARCH-RESULT ONLY]; Niskanen and the American Immigration Council on lagging USCIS data [SEARCH-RESULT ONLY]. I found no source that frames it as one cross-agency problem.
- **Still unresolved as of late 2026?** Yes, by construction.
- **How professionals handle it today:** One specialist organization per agency (TRAC, Niskanen, AIC, CBPP), each with its own methods; reporters reconcile press releases against those.
- **Why it remains unresolved:** Nobody's job; agencies define "backlog" differently and can redefine it; microdata exist for some agencies (EOIR, VA appeals) and not others (SSA, USCIS).
- **Can software from an outsider help?** Partly: stock-and-flow decomposition is feasible where microdata or detailed monthly tables exist.
- **Public data and access:** EOIR CASE ZIP (CHECKED, D03-01); VA monthly workbooks and Board decisions (CHECKED, D03-04); USCIS quarterly form data [NOT CHECKED]; SSA pages (blocked to scripts, D03-05); FOIA.gov annual-report API, https://api.foia.gov/api/ [CHECKED: returns JSON:API agency components with the public demo key].
- **Existing solutions found (first pass):** TRAC (EOIR); AIC USCIS dashboard and Niskanen "Legal Immigration in Numbers"; CBPP (SSA); dataindex.us (data terminations, not backlog accounting); Partnership for Public Service report on federal data products [SEARCH-RESULT ONLY].
- **Gap hypothesis:** INFERENCE. A methods-first "backlog ledger" that decomposes each announced reduction into completions on the merits, dismissals or terminations, default orders, re-filings and reclassifications, with archived inputs, does not appear to exist. It risks being read as another dashboard unless the decomposition yields findings.
- **Possible product angle:** Start with the two agencies that have microdata (EOIR and VA appeals), publish the decomposition method, and extend only where data allow.
- **Who would use it:** Oversight committee staff, GAO and IG analysts looking for leads, data reporters, the specialist organizations above.
- **News hook:** What share of each celebrated backlog cut was a decision on the merits.
- **Biggest kill risk:** Redundancy with single-agency incumbents; breadth beyond one person's capacity; contested definitions invite charges of bias.
- **Scores (1-5):** impact 4 / gap 3 / recognition 3 / adoption 4 / sophistication 3 / feasibility 3.

### D03-07. SAVE citizenship checks of voter rolls flag U.S. citizens
- **Origin:** own discovery (probably overlaps an elections-focused scout)
- **Problem in plain terms:** States now bulk-check voter rolls against the federal SAVE system. A share of the people it flags as possible noncitizens are citizens, often naturalized or derivative citizens whose federal records are stale, and local election officials must sort it out.
- **Concrete example:** A Bipartisan Policy Center report (covered 2026-12-07/08) found SAVE flagged about 0.018 percent of voters checked, and 22 percent of flagged people turned out to be citizens, which the authors call likely an undercount. Democracy Docket summary, https://www.democracydocket.com/news-alerts/1-in-5-potential-noncitizens-flagged-by-dhs-database-are-citizens-report-finds/ [OPENED via scrape] VERIFIED for those two figures. Other coverage adds 54.5 million records in 13 states and 9,746 flags [SEARCH-RESULT ONLY].
- **Who has acknowledged it:** Bipartisan Policy Center (above); ProPublica and Texas Tribune reporting on mistakes [SEARCH-RESULT ONLY]; NPR, December 2025 [SEARCH-RESULT ONLY]; Brennan Center notes there is no accepted false-positive rate [SEARCH-RESULT ONLY]; USCIS says the system works as intended [SEARCH-RESULT ONLY].
- **Still unresolved as of late 2026?** Yes; the first systematic study appeared this month.
- **How professionals handle it today:** County clerks mail notices demanding proof of citizenship or cross-check motor-vehicle and passport records by hand; BPC recommends vetting flags against other records first.
- **Why it remains unresolved:** Stale SSA and immigration records, no feedback loop, legal pressure to act on flags, and data that only governments hold.
- **Can software from an outsider help?** No to partly. All person-level data are confidential; the users are government offices that need procurement and legal clearance.
- **Public data and access:** None at person level. Aggregate counts in the BPC report and state press releases [NOT CHECKED]. Naturalization counts by county from DHS statistics could support base-rate estimates [NOT CHECKED].
- **Existing solutions found (first pass):** BPC study and its proposal to rework the SSA-based HAVV system; Campaign Legal Center and Brennan Center explainers; newsroom investigations.
- **Gap hypothesis:** INFERENCE. A public base-rate model (expected false-flag rate by jurisdiction given naturalized and derivative-citizen populations) would be analytically new but would not change clerks' workflow.
- **Possible product angle:** An expected-error estimator for reporters and litigators, built only from public population data. Thin.
- **Who would use it:** Election reporters, voting-rights litigators, possibly state election directors' policy staff.
- **News hook:** How many citizens each state should expect to flag before it runs the check.
- **Biggest kill risk:** No access to ground truth; BPC and large newsrooms already lead; high defamation and misuse sensitivity.
- **Scores (1-5):** impact 4 / gap 3 / recognition 5 / adoption 1 / sophistication 3 / feasibility 2.

### D03-08. SNAP payment error rates now decide billions in state costs, and the measurement is noisy
- **Origin:** seed lead
- **Problem in plain terms:** From October 2027 states pay 0 to 15 percent of SNAP benefit costs depending on their payment error rate. The rate comes from small quality-control samples, so a state's bracket can turn on chance, and states are scrambling to cut errors without knowing which fixes move the number.
- **Concrete example:** Brookings (Bauer and Schanzenbach, 2026-08-25): average standard error about 1.1 points against 2-point brackets; federal review samples of 155 to 428 cases per state in FY2023; simulated odds near a coin flip for several states, and for California a possible obligation ranging from zero to more than $2 billion. https://www.brookings.edu/articles/the-snap-state-cost-shift-policy-leaves-the-programs-existence-to-chance/ [OPENED] VERIFIED. The article describes its simulation but, per my reading, does not release code.
- **Who has acknowledged it:** Brookings (above); NCSL statement on FY2025 error rates [SEARCH-RESULT ONLY]; CBPP, FRAC and No Kid Hungry on state budget exposure [SEARCH-RESULT ONLY]; AEI defends the cost share as blunt but needed [SEARCH-RESULT ONLY]; state and local government associations asked Congress in January 2026 to delay [SEARCH-RESULT ONLY].
- **Still unresolved as of late 2026?** Yes. USDA released FY2025 rates on 2026-06-24 (Ballotpedia) [SEARCH-RESULT ONLY]; 13 states moved down a bracket and 10 moved up; no repeal or delay found.
- **How professionals handle it today:** State agencies run their own QC reviews, hire consultants, tighten verification; advocates publish one-page exposure tables.
- **Why it remains unresolved:** Statute; small samples; eligibility-system and staffing limits in states; a perverse exemption for very high error rates noted by FRAC [SEARCH-RESULT ONLY].
- **Can software from an outsider help?** Partly: analysis yes; fixing state casework no.
- **Public data and access:** SNAP QC public-use microdata, https://snapqcdata.net/datafiles. [CHECKED: page loads; FY2024 files offered in CSV, SAS, SPSS, Stata and XPT.] Microdata lag the official rates by a year or more.
- **Existing solutions found (first pass):** Brookings simulation; advocacy calculators and one-pagers; AEI working paper on state incentives (Corinth 2026) [SEARCH-RESULT ONLY]; Mathematica produces the QC database for USDA.
- **Gap hypothesis:** INFERENCE. Open, reproducible code that bootstraps bracket probabilities from microdata and decomposes each state's error dollars by error element and household type is not evident. Brookings has already made the headline argument.
- **Possible product angle:** An open replication-plus-extension package and state briefs; value mainly to legislative fiscal offices.
- **Who would use it:** State legislative fiscal analysts, NCSL and APHSA staff, state budget reporters, advocacy researchers.
- **News hook:** Each state's odds of a nine-figure bill, and which error types drive it.
- **Biggest kill risk:** Brookings and think tanks already cover it; microdata lag; Congress may change the rule.
- **Scores (1-5):** impact 5 / gap 2 / recognition 3 / adoption 3 / sophistication 3 / feasibility 4.

### D03-09. Medicaid work-requirement verification systems
- **Origin:** seed lead
- **Problem in plain terms:** States must verify work, school or exemption status for millions of Medicaid expansion enrollees. Most lack the data connections to do it automatically, and early adopters are denying people mostly for paperwork.
- **Concrete example:** Stateline: CMS, in a 2026-11-13 letter, gave states a six-month hold-harmless period to 2027-06-30. Nebraska, enforcing since 2026-05-01, had denied 557 applicants by August 2026, 466 of them (83.7 percent) for not providing documentation. https://stateline.org/?p=19210 [OPENED via scrape] VERIFIED.
- **Who has acknowledged it:** KFF surveys (April 2026): more than half of states said they lack time to add data sources; most will use existing vendors; six plan some AI use [SEARCH-RESULT ONLY]. CBPP, "States Need More Time" and "Assessing the Medicaid Work Requirement Vendor Landscape" [SEARCH-RESULT ONLY]. Niskanen on a possible implementation meltdown [SEARCH-RESULT ONLY].
- **Still unresolved as of late 2026?** Yes; the deadline moved, the work did not.
- **How professionals handle it today:** Eligibility-system vendors modify existing systems; states add data matches (wage records, student clearinghouse, corrections) and plan document-upload portals and call centers.
- **Why it remains unresolved:** Time, cost, procurement cycles, late federal guidance, missing data on self-employment, caregiving and medical frailty.
- **Can software from an outsider help?** No to partly. Core work needs state contracts and confidential data. Civic-technology nonprofits with state partnerships are already active (SPECULATION from prior knowledge; not checked this session).
- **Public data and access:** State monthly reports such as Nebraska's advisory-committee data [SEARCH-RESULT ONLY]; KFF and Georgetown policy trackers [SEARCH-RESULT ONLY]; CMS enrollment data [NOT CHECKED].
- **Existing solutions found (first pass):** State vendors; KFF and Georgetown CCF trackers; CBPP implementation guide; early-state dashboards.
- **Gap hypothesis:** INFERENCE. The only permissionless angle is monitoring procedural denials across states, which KFF and Georgetown did during the 2023-24 unwinding and will likely repeat.
- **Possible product angle:** None that clears the "no contract" bar convincingly.
- **Who would use it:** Health-policy reporters and advocates, if a monitoring tool existed.
- **News hook:** Share of coverage losses caused by paperwork rather than ineligibility.
- **Biggest kill risk:** Incumbent trackers; no data until mid-2027; state-by-state reporting differences.
- **Scores (1-5):** impact 5 / gap 2 / recognition 4 / adoption 1 / sophistication 2 / feasibility 2.

### D03-10. Deaths in ICE custody and thinning oversight reporting
- **Origin:** own discovery
- **Problem in plain terms:** Deaths in immigration detention have risen sharply while the offices and reports that explained them have shrunk. Oversight bodies, families and reporters get short death notices with little cause-of-death detail.
- **Concrete example:** Human Rights Watch counted 52 deaths between 2025-01-20 and 2026-06-04 and reported the death rate rose 140 percent while the detained population rose 77 percent; NBC reported death reports cut to short summaries; Bloomberg found about half lacked a cause of death. All [SEARCH-RESULT ONLY]: https://www.hrw.org/report/2026/06/25/dying-in-detention/rising-deaths-in-an-expanding-us-immigration-detention-system and Bloomberg Government coverage of 2026-09-30.
- **Who has acknowledged it:** HRW (June 2026); NPR (March 2026, deadliest year since 2004); ACLU; Bloomberg Government on reduced funding for DHS civil-rights and detention-ombudsman offices; a DHS OIG spokesperson expecting more inspection capacity. All [SEARCH-RESULT ONLY].
- **Still unresolved as of late 2026?** Appears so; not verified against primary pages.
- **How professionals handle it today:** NGOs and reporters compile death notices, FOIA records, 911 logs and local medical-examiner reports by hand.
- **Why it remains unresolved:** Agency control of information, reduced oversight staffing, rapid expansion into new facility types.
- **Can software from an outsider help?** Partly: joining facility-level population data to deaths, inspections and contracts is feasible, but many organizations already do pieces.
- **Public data and access:** ICE death notices and inspection PDFs on ice.gov [NOT CHECKED]; Deportation Data Project facility-level data [SEARCH-RESULT ONLY]; Vera ICE Detention Trends [SEARCH-RESULT ONLY].
- **Existing solutions found (first pass):** HRW, ACLU, Vera, TRAC, Marshall Project, Deportation Data Project, AILA death lists.
- **Gap hypothesis:** SPECULATION. A facility-level risk view (deaths per person-day, crowding against contract capacity, inspection recency) may not exist in one place.
- **Possible product angle:** Facility-level mortality and oversight panel built from public releases; contribute to an incumbent rather than launch alone.
- **Who would use it:** Detention reporters, congressional oversight staff, state attorneys general, NGOs.
- **News hook:** Which facilities have the highest death rates per person-day and the oldest inspections.
- **Biggest kill risk:** Crowded; small numbers make facility-level rates unstable; sensitive claims about named operators.
- **Scores (1-5):** impact 5 / gap 2 / recognition 4 / adoption 3 / sophistication 3 / feasibility 3.

---

## Leads checked and dropped

- **USCIS processing-time transparency and trackers (seed):** Saturated. American Immigration Council dashboard and Niskanen quarterly updates cover backlog analytics; consumer case-status trackers are numerous. The problem is real (record 12.8 million pending per Niskanen, [SEARCH-RESULT ONLY]) but there is no unmet software wedge I could find.
- **EOIR backlog and data access in general (seed):** Raw data are open monthly (VERIFIED) and TRAC, Deportation Data Project, Vera and Berkeley Law work on them. I found no 2026 report of records vanishing from releases (the documented episode is 2019-2020). Narrowed to D03-01.
- **Searchable unpublished BIA decisions (own lead):** EOIR's reading room is live with FY26 in progress and daily posting (VERIFIED by curl), but a commercial incumbent exists: Passim (the address biaedge.onrender.com now serves Passim; VERIFIED by curl) at $29 a month, reported to index more than 286,000 unpublished BIA decisions [SEARCH-RESULT ONLY]. Saturated for a newcomer.
- **Automated hearing-date alerts from EOIR's case-status site (own lead):** The site uses hCaptcha (VERIFIED). A tool would need to circumvent bot detection. Dropped on legal and ethical grounds.
- **Federal FOIA backlog and processing technology (seed):** Real and worsening: OGIS reports backlogs up 27 percent and full-time FOIA staff down 16 percent across 25 large agencies from FY2024 to FY2025, with only 18.6 percent of agencies using AI or machine learning (VERIFIED, https://www.archives.gov/ogis/about-ogis/annual-reports/ogis-2026-annual-report-for-fy-2025). Requests reached about 1.71 million in FY2025 [SEARCH-RESULT ONLY]. Not outsider-solvable: processing tools need agency procurement and access to unreleased records. Requester-side space has MuckRock, including its FOIA Log Explorer [SEARCH-RESULT ONLY]. A 2026 OGIS assessment found a third of agencies do not publish complete FOIA logs [SEARCH-RESULT ONLY]; that is a data-availability problem.
- **MSPB / NLRB / EEOC quorum and backlogs (seed):** Mostly a legal and political problem. NLRB regained a quorum on 2026-01-07 and reports cutting pending Board cases from 591 to 292 [SEARCH-RESULT ONLY]; field understaffing persists. OPM final rules effective 2026-09-02 move reduction-in-force, probationary and suitability appeals from MSPB to OPM [SEARCH-RESULT ONLY]; whether OPM will publish decisions is unknown. EEOC 2026 status not established. No software wedge.
- **Deportation Data Project space and detention analytics (seed):** Crowded with capable users of the same data (Marshall Project, Vera, Prison Policy Initiative, Brookings, UCLA). Folded into D03-02 and D03-10.
- **Asylum country-conditions evidence after the State Department cut its human-rights reports (own lead):** Real (NPR and Freedom House, [SEARCH-RESULT ONLY]) but the likely product is a retrieval wrapper over existing country-information databases; incumbent check not completed. Dropped as low-distinctiveness, not as disproven.
- **Passports and consular processing (territory items):** Not researched in depth; nothing surfaced in acknowledgment sources during this pass. No finding either way.
- **SSA disability adjudication analytics (territory item):** Not pursued beyond D03-05; SSA reports falling pending counts and I did not find a fresh GAO or OIG finding in this pass.

## Observations

1. **Incumbent density is the defining feature of the immigration half of this territory.** Every seed lead had a credible nonprofit, academic or newsroom incumbent that I found in one or two searches. New entrants add most value by supplying a missing analytical layer to those incumbents, not by launching a parallel tracker.
2. **Bulk data are open; person-level services are closed.** EOIR's 4.6 GB dump, VA decision text and workbooks, SNAP microdata and the ProPublica habeas file all load without credentials. The systems that affect an individual (hearing lookup, detainee locator, SSA pages) are captcha- or edge-protected.
3. **The live question in 2026 shifted from "how big is the backlog" to "how was it reduced and at what error cost".** VA, EOIR and SSA all report shrinking queues; the contested facts are errors, default orders and unpublished measures.
4. **Agency rebuttals are part of the record.** VA, ICE, USCIS and SSA each dispute the critical readings cited here. Any product must present agency positions and avoid causal claims the data cannot support.
5. **Several of the highest-impact problems are not outsider-solvable.** Medicaid verification, SAVE, FOIA processing and employee appeals need government data or contracts.
6. **Access notes for whoever continues:** themarshallproject.org, cbpp.org, lawfaremedia.org, propublica.org and stateline.org refused the fetch tool but were readable with the firecrawl CLI; deportationdata.org and ssa.gov blocked curl; CourtListener's API needs a free token.
7. **Verification debt:** items marked [SEARCH-RESULT ONLY] should be opened before anyone relies on them, especially the in absentia counts (D03-01), the Lawfare total (D03-03) and all of D03-10.

## Sources consulted

Opened in this session (content retrieved):
- https://www.warren.senate.gov/newsroom/press-releases/warren-lujan-escobar-underwood-lead-32-lawmakers-in-pressing-homeland-security-watchdog-to-investigate-detainee-locator-system-failures/
- https://hrw.org/sites/default/files/unmanaged/icl/en_immigration_client_locator_detailed_documentation.pdf
- https://hrw.org/sites/default/files/unmanaged/icl/en_immigration_client_locator_1_pager.pdf (links and metadata only)
- https://foia.eoir.justice.gov/App/ReadingRoom.aspx
- https://www.justice.gov/eoir/foia-library-0
- https://fileshare.eoir.justice.gov/EOIR%20Case%20Data%202026-1201.zip (headers and final 200 KB only)
- https://acis.eoir.justice.gov/en/
- https://www.gao.gov/products/gao-25-106867
- https://www.gao.gov/assets/gao-26-109137-highlights.pdf
- https://projects.propublica.org/habeas-tracker/ and its CSV header
- https://www.lawfaremedia.org/projects-series/trials-of-the-trump-administration/tracking-government-non-compliance-in-habeas-corpus-cases
- https://www.cbpp.org/blog/new-data-show-social-security-staff-cuts-harm-service-delivery-in-every-state
- https://militarytimes.com/news/2026/11/05/as-the-va-leans-on-automation-errors-in-veterans-claims-soar/
- https://www.benefits.va.gov/REPORTS/ama/ and https://www.benefits.va.gov/REPORTS/AMA/ama-2026/ama-08312026.xlsx
- https://www.va.gov/vetapp26/Files1/A26000001.txt
- https://discuss.huggingface.co/t/welcome-questions-requests-and-feedback-board-of-veterans-appeals-decisions-2019-present/176644
- https://www.brookings.edu/articles/the-snap-state-cost-shift-policy-leaves-the-programs-existence-to-chance/
- https://snapqcdata.net/datafiles
- https://stateline.org/?p=19210
- https://www.democracydocket.com/news-alerts/1-in-5-potential-noncitizens-flagged-by-dhs-database-are-citizens-report-finds/
- https://www.archives.gov/ogis/about-ogis/annual-reports/ogis-2026-annual-report-for-fy-2025
- https://biaedge.onrender.com/ (now serves Passim)
- https://api.foia.gov/api/agency_components (API probe)
- https://www.courtlistener.com/api/rest/v4/search/ (API probe; authentication required)

Attempted, not retrieved: https://www.themarshallproject.org/2026/06/01/ice-transparency-immigrants-disappear-transfers (403); https://npr.org/2025/12/22/nx-s1-5583971/trump-ice-immigration-arrests-deportation-no-shows (timeout); https://deportationdata.org/data/ice.html (bot challenge); https://www.ssa.gov/ssa-performance (403); https://www.ssa.gov/disability/data/ssa-sa-mowl.htm (403).
