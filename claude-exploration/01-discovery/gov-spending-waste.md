# Discovery notes: Government efficiency, waste, procurement and spending

**Scout territory:** government efficiency and waste; federal and state procurement and spending; grants oversight; defense acquisition pricing; improper payments; audit follow-up.
**Date:** 2026-12-18.

**What I found and how I searched.** I started from acknowledgment sources (GAO products from fiscal 2024 to fiscal 2027 numbering, Inspector General reports on Oversight.gov, congressional hearing pages, CRS snippets) and worked outward to data checks and incumbent checks. The strongest material in this territory sits in grants oversight: GAO and SBA OIG published fresh reports in September to November 2026 that describe monitoring tasks nobody can currently do, and the underlying public data (Federal Audit Clearinghouse API, USAspending API) responded to live requests from an unauthenticated client. Defense pricing is important and newsworthy but hostile to outside automation: every DoD site I touched rejected scripted requests. Several seed leads turned out to be resolved or saturated (DOGE savings claims, revolving door, Oversight.gov outage). Ten problems are recorded below; five came from my own source-driven discovery and five from the seed list.

**Limits of this pass (read before relying on it).**
- The shared web-search budget ran out at roughly my 58th tool call. After that I could only open URLs I already knew. Incumbent checks for D01-04, D01-08, D01-09 and D01-10 are therefore thinner than I wanted, and the local-government fiscal distress lead could not be checked for incumbents at all. Each affected entry says so.
- WebFetch returns a small model's reading of a page. Figures I re-confirmed with curl, pdftotext or the firecrawl CLI are marked VERIFIED. Figures seen only in a search-result summary are marked [SEARCH-RESULT ONLY].
- Labels: VERIFIED (I opened a source that states it), INFERENCE (my reasoning from verified facts), SPECULATION (plausible, untested).

---

## Problems

### D01-01. Severe, repeated single-audit findings sit unused while the money keeps flowing
- **Origin:** seed lead
- **Problem in plain terms:** Every non-federal entity that spends more than the threshold in federal awards (now $1 million, formerly $750,000) must get a single audit and file it with the Federal Audit Clearinghouse (FAC). The findings are meant to tell federal agencies and pass-through entities (mostly states) which recipients are risky. In practice the findings are not analysed across agencies, repeat findings recur for years, and states do not reliably use subrecipients' audits when they assess risk.
- **Concrete example:** VERIFIED: GAO estimated that $1.17 trillion of $6.97 trillion in direct federal award spending in 2017 to 2021 was linked to findings that were both severe (modified opinion or material weakness) and persistent (repeated across years), and that 213 findings first reported in 2015 or earlier were still unresolved in 2021 (GAO-24-106173). VERIFIED by my own query on 2026-12-18: the FAC API returns 77,814 finding rows for audit year 2024, of which 26,892 carry is_repeat_finding = Y. Caution: rows are finding-by-award pairs, not unique findings, so the 35 percent share is indicative only.
- **Who has acknowledged it:**
  - GAO, "Single Audits: Improving Federal Audit Clearinghouse Information and Usability Could Strengthen Federal Award Oversight", GAO-24-106173, 2024-04-22. Says OMB has no strategy for government-wide analysis of FAC data to assess risk from unresolved findings. https://www.gao.gov/products/gao-24-106173 [OPENED; key passages re-confirmed with firecrawl]
  - GAO, "Grants Management: GAO's Fraud Risk Framework Could Provide Roadmap for Enhancing States' Subrecipient Oversight", GAO-27-108450, 2026-11-10. Sample of 96 single audits; the four most common state deficiencies were incomplete subrecipient risk assessment, weak monitoring (including not ensuring required audits happened), late management decisions on findings, and inaccurate or missing subaward reports. State officials asked for automation, standard forms and data sharing. https://www.gao.gov/products/gao-27-108450 [OPENED]
  - GAO, "Grants Management: Recent Guidance Could Enhance Subaward Oversight", GAO-25-107315, 2025-03-26. Of 3,680 single-audit findings (2022 to 2024) addressed to recipients that pass funds down, about 36 percent concerned incomplete subaward reporting, weak subrecipient monitoring (including not reviewing subrecipients' audit reports) or no eligibility vetting. https://www.gao.gov/products/gao-25-107315 [OPENED]
  - CRS In Focus IF13183, 2026-03-13, repeats the 36 percent figure. https://www.everycrsreport.com/files/2026-03-13_IF13183_aedb0a3dbf630d8364ea56e227a217ca642ea4de.pdf [SEARCH-RESULT ONLY]
- **Still unresolved as of late 2026?** Yes. VERIFIED on the GAO-24-106173 status table: OMB's recommendation to develop a strategy for using FAC data to identify government-wide risk is Open, with no information from OMB as of mid-February 2026. GSA's recommendation to fund and schedule prioritised FAC features is Open as of November 2026, with GSA citing workforce reductions. GSA did close two recommendations (data-reliability process, September 2025; user meetings, working groups and dashboards from January 2026). GAO-27-108450 shows the state-level problem persisting through audits filed in 2024.
- **How professionals handle it today:** INFERENCE from the GAO reports: state grant offices and federal grants managers look up one auditee at a time on fac.gov, read the PDF reporting package, and fill in a risk-assessment form or spreadsheet. GAO-27-108450 reports that these risk assessments are often incomplete and that management decisions on findings are late.
- **Why it remains unresolved:** Nobody's job at the government-wide level (OMB has not acted); capacity limits in state grant offices; the FAC records findings as flags plus free text, so "what was the finding about" requires reading; the FAC has known accuracy and consistency problems; findings are keyed to UEI and EIN while award data lives in a separate system.
- **Can software from an outsider help?** Yes. The data is public and machine-readable, the analysis GAO says is missing is an analysis problem, and users (state grant offices, IG auditors, reporters) do not need procurement to read a public site or download a risk file.
- **Public data and access:**
  - FAC API (PostgREST), https://api.fac.gov , JSON, key via api.data.gov. [CHECKED 2026-12-18 with DEMO_KEY: /general returns about 140,101 audit records with fy_end_date, submitted_date, fac_accepted_date, auditee_uei, auditee_ein, entity_type, total_amount_expended, is_going_concern_included, material-weakness flags, is_low_risk_auditee; /findings returns about 229,159 rows with is_repeat_finding, prior_finding_ref_numbers, is_material_weakness, is_questioned_costs, type_requirement; /findings_text returns narrative text. DEMO_KEY is limited to 10 requests per window; a registered key is needed for real work. Records migrated from the Census-era system carry placeholder values such as GSA_MIGRATION in some text fields.]
  - FAC bulk CSV download page is linked from fac.gov [NOT CHECKED].
  - FAC API terms, https://fac.gov/api/terms [OPENED]: tribes and tribal organisations may suppress findings text and corrective action plans; the page is silent on rate limits and licence.
  - USAspending API, https://api.usaspending.gov , no key. [CHECKED: award and subaward search endpoints respond.]
- **Existing solutions found (first pass):**
  - fac.gov search and (since 2026) GSA dashboards for federal users: covers lookup; GAO still lists the cross-government risk analysis as not done.
  - 18F "federal-grant-reporting" and "FAC-Distiller" (GitHub): prototypes from the Census-era FAC aimed at finding-resolution workflow; appear dormant. https://github.com/18F/FAC-Distiller [SEARCH-RESULT ONLY]
  - Apify actors and an MCP wrapper around the FAC API: thin pass-throughs for due-diligence lookups, no analysis. [SEARCH-RESULT ONLY]
  - ProPublica Nonprofit Explorer shows single audits for nonprofits (from memory, NOT VERIFIED in this pass); it would not cover governments, tribes or universities, or join to current awards.
  - Commercial grants-management suites and HHS's internal recipient-risk tooling exist (from memory, NOT VERIFIED); these are per-customer or federal-only.
- **Gap hypothesis:** INFERENCE: no public product joins FAC findings (classified by subject and severity, tracked across years by entity) to current award flows by UEI, so nobody outside GAO can answer "which entities with the same material weakness three years running received new awards this year, and from whom". The gap exists because the two datasets have different owners and the analysis is assigned to OMB, which has not done it.
- **Possible product angle:** An open "audit history by recipient" dataset and lookup: findings classified by an LLM into a stable taxonomy, repeat chains reconstructed from prior_finding_ref_numbers, joined to USAspending prime and subaward receipts, with a downloadable subrecipient risk sheet that mirrors the 2 CFR 200.332 risk-assessment factors.
- **Who would use it:** state single-audit coordinators and pass-through grant managers (state education, health and transportation agencies), state auditors, federal OIG audit planners, GAO analysts, investigative reporters covering local institutions, congressional oversight staff.
- **News hook:** "$1.17 trillion tied to severe, repeated audit findings" updated with current data and named programs (not named wrongdoing); post-Minnesota attention to fraud in federally funded, state-run programs (GAO-26-109100, 2026-07-23 [SEARCH-RESULT ONLY]).
- **Biggest kill risk:** GSA's own FAC dashboards (2026) may already give federal users most of this; a repeat finding is not evidence of misconduct, so a public ranking of named entities needs very careful framing; ProPublica coverage of nonprofits narrows the novelty.
- **Scores (1-5):** impact 4 (trillions in awards, GAO priority recs) / gap 3 (pieces exist, cross-join and classification do not) / recognition 4 / adoption 4 (public data, no permission needed) / sophistication 3 (text classification, entity resolution, longitudinal linking) / feasibility 5.

### D01-02. Nobody can tell which recipients owed a single audit and never filed one
- **Origin:** own discovery (surfaced while reading the GAO-24-106173 recommendation table)
- **Problem in plain terms:** The audit requirement is triggered by an entity's total federal spending across all agencies and all pass-through channels. No single agency sees that total, and the FAC only knows who filed. So an entity that crosses the threshold through several small awards and simply does not file is invisible.
- **Concrete example:** VERIFIED: GAO states that the FAC cannot identify recipients that should have submitted a single audit but did not, and recommended that OMB and GSA develop a method that uses combined funds received from multiple agencies (GAO-24-106173, recommendation 7). GAO-27-108450 separately lists "required single audits were not ensured" among the most common state monitoring failures.
- **Who has acknowledged it:**
  - GAO-24-106173 (2024-04-22), recommendations 5, 6 and 7 to OMB on non-filers. https://www.gao.gov/products/gao-24-106173 [OPENED; text re-confirmed with firecrawl]
  - GAO-27-108450 (2026-11-10). https://www.gao.gov/products/gao-27-108450 [OPENED]
- **Still unresolved as of late 2026?** Yes. VERIFIED on the GAO status table: recommendations 5 (report audit-year-2023 non-filers), 6 (annual non-filer guidance) and 7 (cross-agency method) are all Open, with no update from OMB as of mid-February 2026.
- **How professionals handle it today:** INFERENCE: each awarding agency or state checks its own grantee list against the FAC by hand, usually only for entities where its own award alone exceeds the threshold. Entities that cross the threshold only in aggregate are missed.
- **Why it remains unresolved:** Coordination (the aggregate view belongs to no agency); data (the threshold is on expenditures, while public data shows obligations, outlays and incomplete subawards); OMB inaction; the threshold rose from $750,000 to $1 million (GAO-27-108450 states the $1 million figure; a fiscal-2024 FAC record I pulled still shows dollar_threshold 750000; the effective date of fiscal years starting on or after 2024-10-01 is from memory, NOT VERIFIED), which complicates year-by-year logic.
- **Can software from an outsider help?** Partly to yes. An outsider can produce a ranked list of probable non-filers with explicit uncertainty, which is exactly the method GAO asked OMB to build. It cannot be definitive because expenditures are not public, and exemptions apply (for-profits, program-specific audits, entities under the threshold on an expenditure basis, tribal suppression).
- **Public data and access:**
  - FAC /general (filers, fiscal-year end, submitted date, total_amount_expended, UEI, EIN). [CHECKED 2026-12-18]
  - USAspending award, transaction and subaward data by recipient UEI; API and bulk download. https://api.usaspending.gov [CHECKED: endpoints respond; bulk archives NOT CHECKED in this pass]
  - Caveat VERIFIED in GAO-26-109034 (2026-03-18): subaward records include impossible amounts and likely duplicates, and 49 of 152 agencies in the consolidated financial statements did not report to USAspending in fiscal 2022. https://files.gao.gov/reports/GAO-26-109034/index.html [OPENED]
- **Existing solutions found (first pass):**
  - None found that estimate non-filers. The FAC itself does not; GAO says so.
  - State-level late-audit lists exist for local governments under state law (North Carolina Treasurer notices of non-compliance, Virginia Auditor of Public Accounts "delayed" list, Oregon Secretary of State annual report), but these concern state filing rules, not the federal single audit. [SEARCH-RESULT ONLY]
- **Gap hypothesis:** INFERENCE: the gap is real and explained: it needs a cross-agency join that only OMB is positioned to mandate and OMB has not acted for more than two years. An outsider with entity resolution and honest uncertainty handling can produce the first public estimate.
- **Possible product angle:** A probabilistic "expected filer" model: aggregate prime outlays and reported subawards per UEI per recipient fiscal year, model the chance that expenditures exceeded the threshold, subtract actual FAC filings (allowing for the filing deadline, which I recall as nine months after fiscal year end; NOT VERIFIED in this pass), and publish a ranked candidate list with reasons and confidence, plus a late-filer view from submitted_date minus fy_end_date. Validate against entities that later filed.
- **Who would use it:** federal OIG audit staff, state single-audit coordinators, cognizant-agency audit liaisons, GAO, reporters. A state grant office can check its own subrecipients in minutes.
- **News hook:** "Thousands of recipients of federal money may have skipped a legally required audit, and the government cannot say who" (number to be established, not assumed).
- **Biggest kill risk:** False positives. Obligations are not expenditures; a public list naming an entity as a "probable non-filer" when it is exempt is an unsubstantiated accusation. Needs conservative thresholds, "candidate for review" framing and possibly release to oversight users first. Second risk: OMB or GSA ships the method (no sign of this as of the latest status update).
- **Scores (1-5):** impact 4 / gap 4 (acknowledged, open, no incumbent found) / recognition 4 / adoption 4 / sophistication 4 (entity resolution, expenditure estimation under uncertainty, validation design) / feasibility 4.

### D01-03. Small-business set-aside "pass-through" cannot be monitored, and subaward data is too poor to trust
- **Origin:** seed lead (two seed leads merged: 8(a) pass-throughs and subaward data quality)
- **Problem in plain terms:** A small business that wins a set-aside contract may pay only a capped share to subcontractors that are not similarly situated (50 percent for services and supplies, 85 percent general construction, 75 percent specialty trades). Contracting officers rarely check. The public subaward data that could reveal the pattern is incomplete and contains junk.
- **Concrete example:** VERIFIED (SBA OIG Report 26-19, pages 1 to 6 of the PDF text): the OIG reviewed eight OIG reports from SBA, GSA, Energy, Interior and the Defense OIG from the past five years and found recurring inability to interpret, monitor and enforce the rule; subaward reports and performance assessments were often incomplete or not submitted; contracting staff assumed someone else was monitoring. The report cites a June 2026 False Claims Act settlement of $21.3 million involving set-aside construction work. Set-asides average more than $107 billion a year.
- **Who has acknowledged it:**
  - SBA OIG, "Consolidated OIG Findings on Subcontracting Limitation Concerns for Set-Aside Awards", Report 26-19, 2026-09-30. https://www.oversight.gov/sites/default/files/documents/reports/2026-09/SBA%20OIG%20Report%2026-19%20-%20Consolidated%20OIG%20Findings%20on%20Subcontracting%20Limitation%20Concerns%20for%20Set-Aside%20Awards.pdf [OPENED; PDF downloaded and text extracted]
  - GAO-26-109034 (2026-03-18): about 70 percent of SBIR/STTR Phase II awards have a subcontractor or consultant but only 10 percent of those GAO reviewed showed subaward data on USAspending; one subaward record carries an amount of $1 quintillion; five exceed U.S. GDP. https://files.gao.gov/reports/GAO-26-109034/index.html [OPENED]
  - GAO-24-106237 (November 2023): missing, impossible and duplicate grant subaward records. https://www.gao.gov/products/gao-24-106237 [SEARCH-RESULT ONLY]
  - SBA announced a full audit of the 8(a) program on 2025-06-27; Treasury announced a review of preference-based contracts; the Defense Department set a 2026-02-28 deadline to confirm limitation-on-subcontracting compliance on certain contracts (law-firm client alerts). [SEARCH-RESULT ONLY]
- **Still unresolved as of late 2026?** Yes. The SBA OIG report is dated 2026-09-30 and makes four new recommendations; SBA agreed or partly agreed, so corrective action is only planned. GAO said in March 2026 that it would report later in 2026 on subaward reporting; I did not find that report. The FAR overhaul is rewriting the relevant clauses now (VERIFIED in the SBA OIG report).
- **How professionals handle it today:** VERIFIED in SBA OIG 26-19: contracting officers rely on the contractor's stated intent to comply at award; post-award monitoring depends on subcontractor payment reports that are often absent from the file.
- **Why it remains unresolved:** Rule complexity (similarly-situated-entity exclusion, per-order versus per-contract measurement), unclear ownership between contracting officer, SBA and (since April 2025) GSA, missing data, no penalty for non-reporting of subawards in practice.
- **Can software from an outsider help?** Partly. A screen can be computed from public data, but it can only flag contracts for review. Reported subawards understate reality (first tier only, $30,000 floor, non-reporting), so a low ratio proves nothing and a high ratio needs the subcontractor's size and program status to interpret.
- **Public data and access:**
  - USAspending subaward search with set-aside filter. [CHECKED 2026-12-18: POST /api/v2/search/spending_by_award/ with subawards=true and set_aside_type_codes for 8(a) returned fiscal 2026 subaward rows with prime award ID, subawardee name, amount and date. Individual rows are not evidence of any violation and no firm is named here.]
  - SAM.gov entity data (size and socio-economic representations of subcontractors) [NOT CHECKED; public extract needs a free account and API key].
  - Subaward reporting moved from FSRS into SAM.gov in 2025; contract award search moved from FPDS to SAM.gov and now needs a free account; the FPDS ATOM feed is being retired in fiscal 2026. https://sam.gov/fpds [SEARCH-RESULT ONLY]
- **Existing solutions found (first pass):**
  - USAspending shows subawards per award but computes no ratios and, since March 2025, only adds a data-quality caveat. [SEARCH-RESULT ONLY for the caveat]
  - Commercial market-intelligence tools (HigherGov, GovTribe and similar) expose subaward data to vendors for teaming research, not compliance screening (INFERENCE from their positioning; not opened for this purpose).
  - No open tool found that computes limitation-on-subcontracting exposure.
- **Gap hypothesis:** INFERENCE: a transparent, caveated screen (reported first-tier subawards as a share of set-aside obligations, adjusted for subcontractor size and program status where SAM shows it) does not exist publicly. It does not exist because the data is known to be bad and nobody wants to publish a noisy accusation machine.
- **Possible product angle:** Two layers. (1) A cleaned subaward dataset with documented anomaly rules (impossible amounts, duplicates, date conflicts), which GAO has shown is needed. (2) On top of it, a review-priority list for set-aside contracts, with each flag showing its evidence and its limits.
- **Who would use it:** OIG auditors at SBA, GSA and Defense; SBA procurement center representatives; contracting officers doing responsibility checks; competitors considering a protest or qui tam counsel; reporters covering the 8(a) audits.
- **News hook:** The 2025 to 2026 government-wide 8(a) audits and the September 2026 SBA OIG report; "the data the government would need to catch pass-throughs does not work".
- **Biggest kill risk:** Under-reporting makes the signal too weak to be useful, and any named output invites defamation complaints. The data-cleaning layer alone may read as a redundant dataset unless oversight users adopt it.
- **Scores (1-5):** impact 4 ($107 billion a year in set-asides) / gap 3 / recognition 5 (live political story) / adoption 3 (auditors and reporters yes, contracting officers unlikely) / sophistication 3 / feasibility 4.

### D01-04. Tens of billions in Other Transaction Agreements are missing from the public spending record
- **Origin:** own discovery
- **Problem in plain terms:** Other Transaction Agreements (OTAs) are contract-like instruments outside the normal acquisition rules, used heavily for defense prototyping. They are not consistently reported to USAspending, and when a consortium manager holds the agreement the public record does not show which member firms actually do the work.
- **Concrete example:** VERIFIED (GAO-26-109034): GAO identified $77.5 billion in OTAs that the Defense Department reported in SAM.gov for fiscal 2021 to 2025 that were not reported to USAspending. VERIFIED (GAO-25-107546 product page): DoD OTA obligations grew from $1.8 billion in fiscal 2016 to more than $18 billion in fiscal 2024; DoD does not fully and accurately report which consortium members perform on individual agreements.
- **Who has acknowledged it:**
  - GAO, "Federal Information Transparency", GAO-26-109034, testimony to the Senate Small Business Committee, 2026-03-18. GAO suggested Congress amend the DATA Act to require OTA reporting. https://files.gao.gov/reports/GAO-26-109034/index.html [OPENED]
  - GAO, "Other Transaction Agreements: Improved Contracting Data Would Help DOD Assess Effectiveness", GAO-25-107546, 2025-09-03. https://www.gao.gov/products/gao-25-107546 [OPENED]
- **Still unresolved as of late 2026?** Yes. The consortium-member recommendation is Open; the WebFetch reading says DoD had not acted as of August 2026 (date not re-confirmed with a raw fetch). The Stop Secret Spending Act of 2025 had not been enacted as of March 2026 per GAO. The fiscal 2026 NDAA expanded commercial and non-FAR buying (law-firm summaries [SEARCH-RESULT ONLY]), so volume is likely to rise (INFERENCE).
- **How professionals handle it today:** INFERENCE: congressional staff, GAO and reporters pull OT records from the SAM.gov contract-awards data (formerly FPDS) separately and reconcile by hand; consortium membership is read from consortium websites and press releases.
- **Why it remains unresolved:** Legal (the DATA Act does not clearly require OTA reporting), technical (consortium sub-agreements are not captured), and resource constraints at DoD.
- **Can software from an outsider help?** Partly. The portion that exists in SAM.gov can be merged into a single public view alongside USAspending. The portion that is not collected (which consortium member got what) cannot be created by software, only approximated from press releases and consortium announcements.
- **Public data and access:**
  - SAM.gov Contract Awards API and Data Bank (includes OT records per GAO). Free account and API key required since the FPDS retirement on 2026-02-24. [NOT CHECKED: I did not create an account]
  - USAspending API. [CHECKED: responds; it has no OTA award-type code in /references/award_types/, consistent with GAO's finding. A keyword search for "other transaction" returned a few HHS records, so coverage is partial rather than zero.]
- **Existing solutions found (first pass):** None found, but this incumbent check is INCOMPLETE: the search budget ran out before I could search for OTA trackers. Commercial defense-market tools probably ingest FPDS OT records (SPECULATION).
- **Gap hypothesis:** INFERENCE: a public reconciliation of SAM.gov OT records against USAspending, by agency, year and recipient, would reproduce and keep current the $77.5 billion gap GAO measured once.
- **Possible product angle:** An "OTA ledger": merged, deduplicated OT records with a recipient-type view (consortium manager versus direct performer) and a best-effort, clearly labelled consortium-member layer built from public announcements.
- **Who would use it:** Hill appropriations and armed-services staff, GAO and DoD OIG analysts, defense reporters, watchdog groups, academics studying acquisition reform.
- **News hook:** "$77.5 billion in Pentagon deals absent from the government's own spending site", at a moment when Congress is expanding non-traditional contracting.
- **Biggest kill risk:** It may be a one-time join that GAO has already done; the truly missing data cannot be recovered; a commercial tool may already cover it.
- **Scores (1-5):** impact 4 / gap 3 (unverified) / recognition 3 / adoption 4 / sophistication 2 / feasibility 4.

### D01-05. No usable price history for sole-source military spare parts on the oversight side
- **Origin:** seed lead
- **Problem in plain terms:** Buyers of sole-source spare parts often cannot show a price is fair because they lack history and cost data. Auditors find the overpayments years later, part by part.
- **Concrete example:** VERIFIED (DoD OIG press release for report DODIG-2025-009, issued October 2024, fetched with firecrawl): the Air Force could not determine fair pricing for parts worth more than $22 million because it did not maintain historical cost data; it overpaid nearly $1 million on a dozen part types; one lavatory soap dispenser was bought at a 7,943 percent markup over a commercially similar item. The contract runs through 2031.
- **Who has acknowledged it:**
  - DoD OIG, "Audit of C-17 Spare Parts Pricing", DODIG-2025-009. https://www.dodig.mil/In-the-Spotlight/Article/3948604/press-release-audit-of-c-17-spare-parts-pricing-report-no-dodig-2025-009/ [OPENED via firecrawl; WebFetch got HTTP 403]
  - DoD OIG announced in January 2026 an audit of KC-46 initial spares pricing; no findings published yet. [SEARCH-RESULT ONLY]
  - Earlier DoD OIG audits (2019, 2021) of one sole-source supplier's parts reported excess profit on most sampled parts, per search summaries of the OIG reports and a 2019 House Oversight hearing. [SEARCH-RESULT ONLY]
- **Still unresolved as of late 2026?** Partly to yes. The KC-46 audit shows the issue is live. The threshold for certified cost or pricing data rose from $2.5 million to $10 million for contracts entered after 2026-06-30 (law-firm summaries [SEARCH-RESULT ONLY]), so more sole-source buys will rest on price analysis alone (INFERENCE). GAO's 2025 High-Risk update rated DoD contract management as improved [SEARCH-RESULT ONLY], which cuts the other way.
- **How professionals handle it today:** Contracting officers use internal procurement history, the Defense Contract Management Agency's commercial item group and requests for "other than certified" data; the C-17 audit shows these fail when no history was kept.
- **Why it remains unresolved:** Legal (commercial-item rules and thresholds limit cost data), incentives (sole-source leverage), data (history scattered across systems and performance-based contracts), and access (see below).
- **Can software from an outsider help?** Partly, and less than it first appears. An outsider cannot feed a contracting officer's system. An outside price-spike index for sole-source National Stock Numbers could serve auditors, Hill staff and reporters, but data collection is the obstacle.
- **Public data and access:**
  - DLA Internet Bid Board System (DIBBS) award records. [CHECKED 2026-12-18: a plain scripted GET to https://www.dibbs.bsm.dla.mil/ and to /robots.txt returned a web-application-firewall "Request Rejected" page. I did not find or read DIBBS terms of use; legal limits on automated access are UNRESOLVED and must be checked before any scraping.]
  - DLA publishes FLIS catalogue data (PUB LOG) for public use, and yearly FOIA award files that a vendor describes as incomplete. [SEARCH-RESULT ONLY]
  - USAspending and SAM.gov show DLA awards, but line-item NSN, quantity and unit price are not structured fields (INFERENCE; not tested).
- **Existing solutions found (first pass):**
  - HigherGov: historical DIBBS prices for about 100,000 NSNs and more than a million price points; published an NSN price-increase analysis in 2023. Vendor-facing subscription. https://www.highergov.com/reports/dla-nsn-sharp-price-increases/ [OPENED]
  - CLEATUS (cleat.ai): public NSN directory, claims more than 12 million priced DLA award lines; vendor-facing, no anomaly flagging described. https://www.cleat.ai/blog/nsn-lookup-approved-sources-prices-vendors [OPENED]
  - SAM Search and Haystack Gold offer procurement history tables. [SEARCH-RESULT ONLY]
  - POGO publishes investigative analyses on spare-parts pricing. [SEARCH-RESULT ONLY]
- **Gap hypothesis:** INFERENCE: the data has been assembled several times by vendors selling bid intelligence to suppliers. Nobody publishes an oversight view (sole-source items with unexplained real price growth, normalised for quantity and unit of issue). The gap is in orientation and openness, not in raw capability, and a vendor could close it quickly.
- **Possible product angle:** A public "sole-source price drift" index built from lawfully obtained award lines (FOIA files first), with quantity-adjusted comparisons and matched commercial equivalents for a small audited sample.
- **Who would use it:** DoD OIG and service audit agencies, armed-services committee staff, POGO and Taxpayers for Common Sense, defense reporters.
- **News hook:** The soap-dispenser class of story, made systematic; timing with the $10 million threshold change.
- **Biggest kill risk:** Lawful data access. DoD sites block automation and the terms were not verified. Also: award price is not proof of overpricing without cost data, and four or more commercial incumbents already hold the history.
- **Scores (1-5):** impact 4 / gap 2 / recognition 5 / adoption 2 / sophistication 4 / feasibility 2.

### D01-06. Bid-rigging screens for highway contracts exist only inside a vendor product; no open national bid dataset
- **Origin:** seed lead
- **Problem in plain terms:** State transportation departments publish bid tabulations for every letting, and collusion (complementary bids, rotation, market division) leaves statistical traces in them. Systematic screening is uneven, and outside researchers and auditors have no open national dataset or open screening toolkit.
- **Concrete example:** A vendor blog reports that FHWA issued guidance in March 2025, after a DOT OIG audit, asking for consistent multi-year monitoring of bidding patterns. https://www.infotechinc.com/blog/promoting-fair-competition-how-fhwas-new-guidance-strengthens-bidding-oversight [OPENED; this is a vendor's description]. I could not open the FHWA memo itself (the PDF timed out twice): https://www.fhwa.dot.gov/construction/cqit/Memo_to_Division_Offices_Response_to_OIG_Recommendation.pdf [NOT OPENED]. A vendor page also claims an OIG audit found about a third of analysed contracts potentially affected by complementary bidding; I could not confirm this against any OIG report and it should be treated as UNVERIFIED.
- **Who has acknowledged it:**
  - DOT OIG, "FHWA Lacks Adequate Oversight and Guidance for Engineer's Estimates", issued 2019-03-13 (date VERIFIED on Oversight.gov via firecrawl). https://www.oversight.gov/reports/audit/fhwa-lacks-adequate-oversight-and-guidance-engineers-estimates [OPENED]. This is older than the 2024 to 2026 window and concerns estimates, an input to bid review.
  - FHWA March 2025 guidance (see above) [vendor description only].
  - DOJ Procurement Collusion Strike Force: not researched in this pass (search budget). [NOT CHECKED]
  - Academic screening literature (University of Fribourg group; arXiv 2004.05629, 2105.00337, 2411.10811). [SEARCH-RESULT ONLY]
- **Still unresolved as of late 2026?** Unclear. I have one vendor-reported 2025 guidance document and no 2025 to 2026 government report that quantifies the gap. This is the weakest-evidenced problem in the file on the "acknowledged" criterion.
- **How professionals handle it today:** State DOTs that screen use AASHTOWare Project tools and Infotech's "AASHTOWare Data Analytics SaaS", which lists collusion detection among its functions; Ohio DOT describes multi-year market analysis (vendor interview). Older FHWA/DOJ guidance suggests a simple screen: five or fewer bidders and low bid near or above the engineer's estimate. [SEARCH-RESULT ONLY]
- **Why it remains unresolved:** Fragmentation (one format per state, often PDF), capacity inside DOTs, sensitivity (a false flag harms a contractor), and screens that fail when a cartel is partial.
- **Can software from an outsider help?** Partly. An open harmonised dataset and reproducible screens would help auditors, academics and reporters. DOTs themselves already have a vendor path. Enforcement requires evidence that statistics cannot supply.
- **Public data and access:**
  - State DOT bid-tab pages (a compiled list shows official pages for 45 states; formats vary; Texas publishes via data.texas.gov). [SEARCH-RESULT ONLY; not loaded]
  - Federal Lands Highway bid tabs are posted per project on SAM.gov since 2021-10-01. [SEARCH-RESULT ONLY]
- **Existing solutions found (first pass):**
  - BidTabs.us (run by DOTestimate): free viewer, 32 state DOTs, "98K+" bid tabs; no bulk download, API or collusion screening described. https://bidtabs.us/ [OPENED]
  - mellow-data: sample of 34,300+ itemised bid tabs with paid API (GitHub repo returned 404 when I tried to open it). [SEARCH-RESULT ONLY]
  - bidtabulation.com, ConstructionBids.ai (publishes single-bid rates for ten DOTs), CamberDesk: contractor-facing estimating tools. [SEARCH-RESULT ONLY]
  - Infotech AASHTOWare analytics: the incumbent inside DOTs. [OPENED vendor page]
- **Gap hypothesis:** INFERENCE: since 2024 several small firms have aggregated bid tabs for estimators. None offers all-bidder data in bulk with open collusion screens for oversight use. The gap is a public-interest layer, and it exists because the paying customers are contractors.
- **Possible product angle:** Open harmonised all-bidder dataset for a first set of states plus a screening library (variance and skewness screens, bid-gap tests, rotation and territory graphs, machine-learned flags validated on prosecuted cases), published as "markets worth a closer look", never as accusations.
- **Who would use it:** state auditors and DOT OIG staff, DOJ Antitrust Division economists, state attorneys general, industrial-organisation researchers, investigative reporters.
- **News hook:** Infrastructure-law money flowing through thin local markets; ConstructionBids.ai's reported 11.7 percent single-bid rate across ten DOTs suggests competition is a story in itself. [SEARCH-RESULT ONLY]
- **Biggest kill risk:** Defamation and false positives; weak fresh institutional acknowledgment; DOTs already buy the vendor product; aggregators may license rather than open their data.
- **Scores (1-5):** impact 4 / gap 3 / recognition 4 / adoption 3 / sophistication 5 / feasibility 3.

### D01-07. Agencies cannot reliably detect duplicate or overlapping SBIR/STTR awards across agencies
- **Origin:** own discovery
- **Problem in plain terms:** Eleven agencies fund small-business research under SBIR and STTR. A firm can receive money from several agencies for essentially the same work. Detecting this requires comparing awards across agencies, and the shared database has data-quality problems.
- **Concrete example:** VERIFIED (GAO-24-105470 product page via firecrawl): GAO's analytics found $445 million in awards that may have funded duplicative work and nearly 8 percent of reviewed awardees with four or more fraud, waste or abuse indicators; incomplete project summaries and duplicate firm records in SBIR.gov may impede agencies' use of analytics.
- **Who has acknowledged it:**
  - GAO, GAO-24-105470 (2024), eight recommendations, six to SBA. https://www.gao.gov/products/gao-24-105470 [OPENED via firecrawl]
  - GAO-26-109034 (2026-03-18): SBIR/STTR subaward visibility gap (see D01-03). [OPENED]
  - Related 2026 GAO work on foreign-risk due diligence (GAO-26-107972, GAO-27-108923) and on outcome data (GAO-26-108750). [SEARCH-RESULT ONLY]
- **Still unresolved as of late 2026?** Partly. VERIFIED: the GAO status table shows 6 recommendations Open and 2 Closed-Implemented; SBA reported in February 2026 a manual clean-up of duplicate firm and award records while it re-establishes the SBIR.gov link to SAM.gov. The programs lapsed for about six months and were reauthorised on 2026-04-13 through 2031 with reforms aimed at frequent awardees. [SEARCH-RESULT ONLY for the reauthorisation details]
- **How professionals handle it today:** Agency program offices and OIGs run their own checks within their own portfolios; cross-agency comparison depends on SBIR.gov, whose summaries are incomplete (GAO).
- **Why it remains unresolved:** Coordination across eleven agencies, data quality at SBA, and the genuine difficulty of telling duplication from legitimate complementary work.
- **Can software from an outsider help?** Partly. Abstract-level similarity across agencies is computable from public data and is a real ML problem. Whether similar abstracts mean duplicate funding requires proposals and deliverables that are not public.
- **Public data and access:**
  - SBIR.gov award data: full download with abstracts (290 MB) and without (65 MB), plus an award API. https://www.sbir.gov/data-resources [CHECKED 2026-12-18: page loads and states these sizes; I did not download the file. A guessed API URL returned "Forbidden", so the API route is UNVERIFIED.]
  - NIH RePORTER and NSF award APIs for cross-checks [NOT CHECKED].
- **Existing solutions found (first pass):** GAO's one-time analysis; agency-internal tools (not public). CSIS published an analysis questioning how much of a problem frequent awardees are. [SEARCH-RESULT ONLY]. I found no public duplicate-detection tool, but did not get to search code hosts.
- **Gap hypothesis:** INFERENCE: nobody maintains a public, continuously updated cross-agency similarity graph of SBIR/STTR awards. It may not exist because the people who need it (OIG investigators) work with non-public proposals and the public version can only say "similar text".
- **Possible product angle:** Cross-agency near-duplicate detection on abstracts with entity resolution of firms (name, address, principal investigator), surfacing clusters for review and measuring how much apparent overlap is explained by phase progression.
- **Who would use it:** SBA Office of Investment and Innovation, agency SBIR program managers, NSF/DoD/NASA OIG investigators, Senate and House Small Business Committee staff, innovation-policy researchers.
- **News hook:** The post-reauthorisation fight over "SBIR mills"; an independent measurement of duplication either way would be cited by both sides.
- **Biggest kill risk:** Similar abstracts are not duplicate funding; naming firms on text similarity alone would be an unsubstantiated accusation. The problem has moderate stakes compared with others here.
- **Scores (1-5):** impact 3 / gap 3 / recognition 3 / adoption 3 / sophistication 4 / feasibility 4.

### D01-08. Thousands of open GAO and IG recommendations with no cross-source view of age, value or repetition
- **Origin:** seed lead
- **Problem in plain terms:** GAO and the federal inspectors general (several dozen offices) each track recommendations that agencies have not implemented. The lists use different definitions, and the central IG site proved fragile in 2025.
- **Concrete example:** VERIFIED on 2026-12-18: GAO's database shows 5,544 open recommendations, 428 of them priority (firecrawl of the GAO recommendations page). Oversight.gov shows 11,966 open IG recommendations, roughly 3,000 open under a year, 6,000 open one to five years and 2,000 open more than five years (firecrawl; the site rounds these). SSA OIG reported 183 unimplemented recommendations worth about $4.9 billion as of 2026-01-29 [SEARCH-RESULT ONLY].
- **Who has acknowledged it:**
  - GAO recommendations database. https://www.gao.gov/reports-testimonies/recommendations-database [OPENED via firecrawl]
  - CIGIE Oversight.gov open recommendations. https://www.oversight.gov/reports/recommendations [OPENED via firecrawl]
  - Reporting on the October to November 2025 funding cut-off that took Oversight.gov offline for nearly seven weeks. https://www.govexec.com/oversight/2025/11/trump-administration-resumes-funding-inspectors-general-hub-after-previously-blocking-it/409615/ [SEARCH-RESULT ONLY]
- **Still unresolved as of late 2026?** Partly. The sites are online and populated today. Funding was reportedly apportioned only through 2026-01-30 at first, and a July 2026 House bill would move Oversight.gov's upkeep to other agencies (CBO estimate for H.R. 9725) [SEARCH-RESULT ONLY]; I could not establish the current funding position.
- **How professionals handle it today:** Hill staff and reporters search each database separately; agencies report status in their own formats; HHS OIG, EPA OIG and others publish their own trackers and compendia.
- **Why it remains unresolved:** Definitions differ by office ("open", "unimplemented", "resolved"); many recommendations carry no dollar value; nobody is charged with a cross-source view.
- **Can software from an outsider help?** Partly. Archiving and cross-linking are easy and useful as insurance. The substantive problem (agencies not implementing) is not a software problem.
- **Public data and access:** Both sites are public HTML with filters; I saw no bulk export on the Oversight.gov recommendations page. GAO blocks plain curl (HTTP 403) but renders in a browser-like fetch. [CHECKED]
- **Existing solutions found (first pass):** The two official databases; agency-specific trackers (HHS OIG tracker with a potential-savings field; EPA OIG compendium) [SEARCH-RESULT ONLY]; the unitedstates/inspectors-general scraper project on GitHub (from memory, NOT VERIFIED, possibly dormant). Third-party trackers were not searched (budget).
- **Gap hypothesis:** INFERENCE: a small wedge: an independent mirror with stable identifiers, semantic clustering of repeated recommendations across IGs and GAO, and survival analysis of time-to-closure by agency. The official sites cover basic lookup well.
- **Possible product angle:** "Recommendation half-life" analytics plus an independent archive, as a component of a larger oversight tool rather than a standalone product.
- **Who would use it:** congressional oversight staff, POGO and similar groups, reporters, IG offices benchmarking themselves.
- **News hook:** The 2025 outage and IG removals; "2,000 watchdog recommendations ignored for more than five years".
- **Biggest kill risk:** Redundant dashboard. The official databases already answer most questions.
- **Scores (1-5):** impact 3 / gap 2 / recognition 3 / adoption 4 / sophistication 2 / feasibility 5.

### D01-09. Fire departments and cities have no public price benchmark for fire apparatus in a consolidated market
- **Origin:** own discovery
- **Problem in plain terms:** Local governments buy fire trucks one at a time, often through cooperative contracts, with no shared view of what others paid or how long delivery took. Lawmakers of both parties say prices and lead times have risen sharply since the industry consolidated, but the evidence is anecdotal.
- **Concrete example:** VERIFIED (Senator Warren's office, 2026-07-21): a bipartisan, bicameral resolution would direct the FTC to investigate fire-truck manufacturer roll-ups; it cites prices roughly doubling in a decade (hearing testimony), lead times nearly tripling since 2019 (a newsletter) and delays of up to five years (a trade journal). The release names no public price dataset. These figures are the sponsors' citations, not independently verified here.
- **Who has acknowledged it:**
  - Senate Homeland Security and Governmental Affairs subcommittee hearing, "Sounding the Alarm: America's Fire Apparatus Crisis", 2025-09-10; witnesses included a fire chief and the firefighters' union president. https://www.hsgac.senate.gov/subcommittees/dmdcc/hearings/sounding-the-alarm-americas-fire-apparatus-crisis/ [OPENED via firecrawl]
  - Warren and Banks resolution press release, 2026-07-21. https://www.warren.senate.gov/newsroom/press-releases/warren-banks-file-bipartisan-bicameral-resolution-directing-the-ftc-to-investigate-corporate-roll-ups-of-firetruck-manufacturers/ [OPENED]
  - Senators Hawley and Kim letter to manufacturers, April 2025. [SEARCH-RESULT ONLY]
- **Still unresolved as of late 2026?** Yes, as far as I can tell: the July 2026 resolution asks for an investigation rather than reporting one. I did not check for FTC action or the status of private antitrust suits after July 2026.
- **How professionals handle it today:** INFERENCE: fire chiefs call peers, rely on dealer quotes and cooperative-contract price lists, and take a purchase to the council as a single-source item.
- **Why it remains unresolved:** Purchases are spread over thousands of jurisdictions; records sit in council agenda packets and purchase orders; trucks are customised, so prices are hard to compare; the only large purchase-order database is commercial.
- **Can software from an outsider help?** Partly. A public price-and-lead-time series extracted from council records is feasible for one commodity. It informs negotiation and policy; it does not fix market structure.
- **Public data and access:** City and county agenda packets and minutes (public, PDF, thousands of portals); state and city open-checkbook portals; cooperative contract documents. [NOT CHECKED: no dataset loaded in this pass]
- **Existing solutions found (first pass):**
  - GovSpend: subscription database of state and local purchase orders gathered from agencies; pricing not public. https://govspend.com/ [SEARCH-RESULT ONLY]
  - Federal prices-paid tools (GSA Procurement Co-Pilot, FAI Prices Paid Portal) are federal-only and access-controlled. [SEARCH-RESULT ONLY]
  - No open local price-paid dataset found. This check is INCOMPLETE (one search before the budget ran out).
- **Gap hypothesis:** INFERENCE: no open, citable series of prices paid and quoted delivery times by apparatus type, manufacturer and year exists; the Senate materials cite testimony and trade press instead. It does not exist because collection is tedious and no public body owns it.
- **Possible product angle:** Document-extraction pipeline over council agenda items approving apparatus purchases (price, builder, chassis and type, cooperative vehicle used, quoted delivery, price-escalation clauses), normalised into a public index. The same pipeline generalises to other consolidated local-government markets.
- **Who would use it:** fire chiefs and municipal purchasing officers, the firefighters' union and fire chiefs' associations, Senate and House staff, FTC and state attorney-general economists, local reporters.
- **News hook:** Bipartisan anger, a pending FTC resolution, and public-safety stakes; "the first open price index for fire trucks".
- **Biggest kill risk:** Comparability (custom specifications), collection scale for a solo developer, and GovSpend or an antitrust plaintiff already holding better data. The broader "all local purchases" version is not feasible solo.
- **Scores (1-5):** impact 4 / gap 3 (incumbent check incomplete) / recognition 4 / adoption 4 / sophistication 4 / feasibility 3.

### D01-10. Defense budget justification documents are hard to trace across years and appropriations (low confidence)
- **Origin:** own discovery
- **Problem in plain terms:** Congress reviews the defense budget through thousands of pages of justification exhibits. Seeing one program whole means pulling pieces from different appropriations and volumes, and following it across years is manual.
- **Concrete example:** The congressionally chartered Commission on Planning, Programming, Budgeting and Execution Reform (final report 2024-03-06) is summarised as finding that current justification materials make a holistic view of a program or portfolio difficult because programs are split across appropriations, and it recommended restructuring the justification books. [SEARCH-RESULT ONLY: the report PDF returned HTTP 403 to curl and an empty result to firecrawl]
- **Who has acknowledged it:**
  - PPBE Reform Commission final report. https://ppbereform.senate.gov/wp-content/uploads/2024/03/Commission-on-PPBE-Reform_Full-Report_6-March-2024_FINAL.pdf [NOT OPENED]
  - DoD PPBE Reform Implementation Plan (January 2025) lists enhancing justification books and standardising data sharing with Congress. https://media.defense.gov/2025/Jan/17/2003629812/-1/-1/1/DOD-PPBE-REFORM-IMPLEMENTATION-PLAN.PDF [SEARCH-RESULT ONLY]
- **Still unresolved as of late 2026?** Unclear. DoD published a fiscal 2026 PPBE reform activities document [SEARCH-RESULT ONLY]; I could not assess progress.
- **How professionals handle it today:** INFERENCE: committee staff and analysts read PDFs, keep spreadsheets, or buy commercial tools.
- **Why it remains unresolved:** The appropriation structure itself; DoD's internal data silos; reform is under way but slow.
- **Can software from an outsider help?** Partly, for outside analysts and reporters. Committee staff have commercial options and direct DoD channels.
- **Public data and access:** DoD Comptroller budget materials site. [CHECKED 2026-12-18: both comptroller.war.gov and comptroller.defense.gov returned HTTP 403 to a scripted request. Whether structured (XML) exhibit data is still posted is UNVERIFIED.]
- **Existing solutions found (first pass):** DACIS offers a commercial DoD budget module covering R-2 and P-40 exhibits [SEARCH-RESULT ONLY]. Other defense budget analytics firms exist (from memory, NOT VERIFIED). No open tool found, but the check was cut short.
- **Gap hypothesis:** SPECULATION: an open, longitudinal, program-level dataset of exhibits may not exist publicly; commercial coverage probably does.
- **Possible product angle:** Open parser and cross-year linker for RDT&E and procurement exhibits with change detection.
- **Who would use it:** think-tank budget analysts, defense reporters, smaller contractors, academic researchers.
- **News hook:** Weak on its own; useful as infrastructure behind stories about cost growth.
- **Biggest kill risk:** Commercial incumbents, blocked automated access to DoD sites, and thin evidence in this pass. Treat as a lead needing verification, not a finding.
- **Scores (1-5):** impact 3 / gap 2 / recognition 2 / adoption 3 / sophistication 4 / feasibility 2.

---

## Leads checked and dropped

- **Errors in publicly claimed "savings" (DOGE Wall of Receipts):** resolved and saturated. GAO-26-108615 (2026-08-06) found that some reported savings were incorrect or unsupported, that the method could not be verified for 96 percent of grant savings, and that 108 of 264 listed leases were already being terminated; one recommendation is Open and DOGE did not comment. https://www.gao.gov/products/gao-26-108615 [OPENED]. CBS, NPR and others documented errors through 2025 [SEARCH-RESULT ONLY]. Sources conflict on when the site was last updated. Nothing left for an outsider to add.
- **Contract-termination cost-avoidance verification:** real but not outsider-solvable. GAO-26-109096 (2026-09-03) found DHS's reported $10.5 billion potential cost avoidance from 438 terminations will not fully materialise; a USDA OIG report notes that contract systems do not distinguish full from partial terminations [both SEARCH-RESULT ONLY]. Settlement costs are not public; GAO has a series under way.
- **Revolving-door tracking for defense officials:** no fresh 2025 to 2026 acknowledgment found; POGO's database is the incumbent; DoD's own repository is not public; building it means collecting employment histories of named individuals. Dropped as saturated plus privacy-heavy.
- **Improper payments ($186 billion in fiscal 2025 per GAO-26-108694 [SEARCH-RESULT ONLY]):** detection needs claim-level and beneficiary-level data that is not public. Public data is limited to program-level estimates on PaymentAccuracy.gov (page loads and offers a data download [CHECKED]). Not software-solvable from outside.
- **Medicaid provider-level spending release (February 2026):** crowded within days by hobby anomaly dashboards; KFF and others caution that the file omits institutional and drug spending and that many top "providers" are government agencies; one host reportedly removed the file [all SEARCH-RESULT ONLY]. High risk of unsubstantiated accusations, and probably another scout's territory.
- **Oversight.gov disruption (October 2025):** resolved for now; funding restored in November 2025 after nearly seven weeks offline [SEARCH-RESULT ONLY]. The fragility point is folded into D01-08.
- **Local-government fiscal distress early warning and the Financial Data Transparency Act:** deferred, not dropped on the merits. The joint data-standards rule was published 2026-06-25 and took effect 2026-10-01; the SEC and MSRB rules that would apply it to municipal filings are still pending [SEARCH-RESULT ONLY]. Several states already run late-audit or fiscal-stress monitoring (North Carolina, Virginia, New York, Oregon) [SEARCH-RESULT ONLY]. I could not run the incumbent search (budget), and from memory this space has several nonprofit and commercial players. One concrete, checkable angle survives: FAC /general carries fy_end_date, submitted_date and going-concern flags for governments nationwide, so a national late-audit measure is a cheap extension of D01-02.
- **FPDS retirement and move to SAM.gov:** real friction (ezSearch retired 2026-02-24; public search now needs an account; ATOM feed being retired) [SEARCH-RESULT ONLY], but USAspending remains open and this is infrastructure churn, not a product gap.
- **DHS and ICE contracting surge:** heavily covered by GAO (GAO-26-108886, GAO-26-108663), DHS OIG and newsrooms in 2026 [SEARCH-RESULT ONLY]; not limited by software.
- **State and city audit-recommendation follow-up:** state and city auditors (Colorado, California, Portland, San Jose, Sacramento) already publish their own status reports [SEARCH-RESULT ONLY]; fragmented but low gap.

## Observations

1. **Grants oversight is the most tractable corner of this territory.** The acknowledgment is fresh (September to November 2026), the recommendations are formally Open, the data is public and answered live requests, and the users (state grant offices, OIG auditors, reporters) can adopt a public tool without procurement. D01-01 and D01-02 share one data spine (FAC joined to USAspending by UEI) and could be one project.
2. **Defense data is closed to scripts.** DIBBS, both DoD Comptroller hosts and dodig.mil rejected plain automated requests. Any defense-pricing idea needs a lawful, durable data path (FOIA files, SAM.gov API) settled before design.
3. **Every procurement dataset already has contractor-facing aggregators**, several of them new and AI-branded (HigherGov, CLEATUS, SAM Search, BidTabs.us, ConstructionBids.ai, GovSpend). The recurring gap is an open, oversight-oriented layer, because paying customers are vendors. That gap is real but fragile: an aggregator can add an "oversight" view quickly.
4. **Accusation risk is the common kill factor.** Almost every screen here (non-filers, pass-through ratios, bid patterns, price spikes, similar abstracts) produces leads, not findings. Designs should publish methods and uncertainty, prefer aggregate statistics, and treat named outputs as "candidates for review".
5. **Public subaward data is unreliable by GAO's own account** (impossible amounts, duplicates, non-reporting). Anything built on it must clean and caveat first; a documented cleaning layer has value in itself.
6. **2025 to 2026 changes that matter:** single-audit threshold now $1 million; certified cost-data threshold now $10 million (after 2026-06-30); FPDS search retired into SAM.gov with login; subaward reporting moved into SAM.gov; FAR overhaul in progress; 8(a) audits at SBA, Treasury and Defense; SBIR/STTR lapsed and was reauthorised in April 2026; GSA staffing cuts slowed FAC improvements.
7. **GAO report numbers beginning GAO-27 are fiscal 2027 products** (October 2026 onward) and are the freshest evidence available.

## Sources consulted
URLs actually opened (WebFetch, curl or firecrawl):
- https://www.gao.gov/products/gao-27-108450
- https://www.gao.gov/products/gao-25-107315
- https://www.gao.gov/products/gao-24-106173
- https://files.gao.gov/reports/GAO-26-109034/index.html
- https://www.gao.gov/products/gao-25-107546
- https://www.gao.gov/products/gao-24-105470
- https://www.gao.gov/products/gao-26-108615
- https://www.gao.gov/reports-testimonies/recommendations-database
- https://www.oversight.gov/sites/default/files/documents/reports/2026-09/SBA%20OIG%20Report%2026-19%20-%20Consolidated%20OIG%20Findings%20on%20Subcontracting%20Limitation%20Concerns%20for%20Set-Aside%20Awards.pdf
- https://www.oversight.gov/reports/recommendations
- https://www.oversight.gov/reports/audit/fhwa-lacks-adequate-oversight-and-guidance-engineers-estimates
- https://www.dodig.mil/In-the-Spotlight/Article/3948604/press-release-audit-of-c-17-spare-parts-pricing-report-no-dodig-2025-009/
- https://www.hsgac.senate.gov/subcommittees/dmdcc/hearings/sounding-the-alarm-americas-fire-apparatus-crisis/
- https://www.warren.senate.gov/newsroom/press-releases/warren-banks-file-bipartisan-bicameral-resolution-directing-the-ftc-to-investigate-corporate-roll-ups-of-firetruck-manufacturers/
- https://www.highergov.com/reports/dla-nsn-sharp-price-increases/
- https://www.cleat.ai/blog/nsn-lookup-approved-sources-prices-vendors
- https://www.infotechinc.com/blog/promoting-fair-competition-how-fhwas-new-guidance-strengthens-bidding-oversight
- https://bidtabs.us/
- https://fac.gov/api/terms
- https://www.sbir.gov/data-resources
- https://www.paymentaccuracy.gov/payment-accuracy-the-numbers/
- https://api.fac.gov/general , https://api.fac.gov/findings , https://api.fac.gov/findings_text (live API calls)
- https://api.usaspending.gov/api/v2/search/spending_by_award/ , https://api.usaspending.gov/api/v2/references/award_types/ (live API calls)

Attempted and failed (no content obtained): https://www.dibbs.bsm.dla.mil/ (WAF rejection), https://comptroller.war.gov/Budget-Materials/ and https://comptroller.defense.gov/Budget-Materials/ (HTTP 403), https://ppbereform.senate.gov/wp-content/uploads/2024/03/Commission-on-PPBE-Reform_Full-Report_6-March-2024_FINAL.pdf (HTTP 403), https://www.fhwa.dot.gov/construction/cqit/Memo_to_Division_Offices_Response_to_OIG_Recommendation.pdf (timeout), https://github.com/mellow-data/us-state-dot-bid-tabs-unit-prices-sample (HTTP 404), https://www.oversight.gov/reports/consolidated-oig-findings-subcontracting-limitation-concerns-set-aside-awards (HTTP 406; the PDF itself was obtained).
