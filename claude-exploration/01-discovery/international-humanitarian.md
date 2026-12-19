# Discovery notes: International affairs and humanitarian crises

Scout territory: international affairs and humanitarian crises where U.S.-based institutions, researchers, newsrooms or nonprofits are the working professionals. Date: 2026-12-18.

**What I found.** The two best-known "lost data" stories in this territory are largely over: the Demographic and Health Surveys programme is running again and FEWS NET is publishing. The live, documented problems have moved from "the data vanished" to "the U.S. government's own record of what it is doing abroad is incomplete, late or contradictory": international agreements signed but not published (GAO audit June 2026, a lawsuit that survived a motion to dismiss in August 2026), a State Department grants database in which the status of thousands of awards conflicts (GAO, September 2026), and arms-sale notifications that moved publication venue twice and are tracked publicly by one volunteer-maintained spreadsheet. Seven problems are reported; four are my own discoveries. Only the first scores above 3 on gap, and that score carries medium confidence.

**How I searched, and a limit the coordinator must know about.** The shared web-search budget was exhausted for most of this session: 5 of 14 search calls ran. I therefore worked mainly by opening primary sources directly (GAO product pages, State OIG, State's treaty pages, CGD, KFF, Publish What You Fund, HDX, Human Rights First, CRS via EveryCRSReport, Lawfare, CREW, High Country News), by calling public APIs (USAspending, Federal Register, SEC EDGAR full-text search, OCHA FTS, OONI, GitHub repository search) and by scraping pages that block plain fetches. The consequence: **incumbent checks are thinner than they should be**, especially for D16-03 and D16-04. Every gap score below should be treated as provisional until the kill stage runs proper searches. Exact figures marked VERIFIED were read on the source page; where I also confirmed the string by a second method (curl or scrape plus text extraction) I say "confirmed by scrape".

Labels: VERIFIED = I opened a source that states it. INFERENCE = my reasoning from verified facts. SPECULATION = plausible, untested.

## Problems

### D16-01. International agreements are signed faster than they are published, and nobody keeps a cross-domain ledger of announced versus published deals

- **Origin:** own discovery (surfaced while checking the third-country removals and health-compact leads)
- **Problem in plain terms:** Federal law (the Case-Zablocki Act, strengthened by 2023 amendments) requires the State Department to report binding international agreements and "qualifying non-binding instruments" to Congress and to post their texts and legal authority online within 120 days. GAO found State missed the deadline about half the time before 2025, and outside groups say compliance has since worsened sharply. Meanwhile the number of consequential deals has grown: third-country removal agreements with more than 30 countries, bilateral "America First" health compacts with more than 30 countries, minerals, defense-sales and investment arrangements. Congressional staff, litigators, reporters and researchers cannot easily answer a basic question: which announced deals have a published text, and which are overdue?
- **Concrete example:** VERIFIED: a Human Rights First and Refugees International release (May 2026) lists seven removal agreements it says were not yet disclosed (Cameroon, Central African Republic, DRC, Equatorial Guinea, Moldova, Poland, Sierra Leone). VERIFIED: the CREW and Lawfare complaint names missing texts including detention agreements with Costa Rica, El Salvador and Panama, May 2025 defense and investment agreements with Saudi Arabia and Qatar, and the May 2025 Ukraine minerals fund agreement. These are the plaintiffs' and advocates' allegations, not findings of a court on the merits.
- **Who has acknowledged it:**
  - GAO, "International Commitments: State Should Improve Timeliness and Completeness of Reporting to Congress", GAO-26-108186, 2026-06-23. State reported 311 agreements and instruments from October 2023 to March 2025; nearly one-third were reported late; State missed the 120-day publication deadline about half the time; information is split across four webpages with no search by country, agency or subject; seven recommendations, all open, two not concurred with. https://www.gao.gov/products/gao-26-108186 [OPENED; figures confirmed by scrape]
  - Duncan Hollis (Temple Law, former State treaty office), Lawfare, 2026-07-14: 88 of the 311 were non-binding; State still uses an old internal "Treaty Information Management System"; says conditions worsened after the audit period. https://www.lawfaremedia.org/article/gao-goes-after-state-(again)-for-treaty-practice [OPENED; figures confirmed by curl]
  - CREW and Lawfare v. Department of State, filed 2026-03-06; CREW's page reports that by 2026-08-31 the court had largely rejected the government's motion to dismiss. https://www.citizensforethics.org/legal-action/lawsuits/crew-lawfare-sue-the-department-of-state-for-violating-the-case-act/ [OPENED]
  - Human Rights First and Refugees International, 2026-05-05: agreements with more than 30 countries, many undisclosed. https://humanrightsfirst.org/library/human-rights-first-and-refugees-international-third-country-deportation-watch-details-scope-secrecy-and-human-toll-of-third-country-transfer-agreements/ [OPENED]
  - CRS Insight IN12762, "Third-Country Immigration Removal Agreements: Selected Issues for Congress", 2026-12-10: over 30 countries; about 29,000 people transferred January 2025 to 3 December 2026 according to non-governmental data; CRS itself relies on NGO trackers, news reports and USAspending; neither government has published the U.S.-Mexico arrangement. https://www.everycrsreport.com/reports/IN12762.html [OPENED]
  - Center for Global Development (Kenny and Swift), 2026-12-15: State has signed health compacts with more than 30 countries but has not formally disclosed them; the post links a Public Citizen lawsuit on that point. https://www.cgdev.org/blog/day-one-executive-order-management-us-foreign-assistance [OPENED; confirmed by scrape. The Public Citizen page itself was not opened.]
  - Senate Foreign Relations Committee minority report, "At What Cost: Inside the Trump Administration's Secret Deportation Deals", February 2026; Castro-Keating bill (May 2026) to require transmission of third-country agreements. [SEARCH-RESULT ONLY]
- **Still unresolved as of late 2026?** Yes. VERIFIED: all seven GAO recommendations show as open; the lawsuit is live; CRS wrote on 2026-12-10 that key arrangements remain unpublished. I did not open the docket, so the exact scope of the August 2026 ruling is unverified.
- **How professionals handle it today:** VERIFIED (GAO, Lawfare): they read State's postings, which are spread over four pages without cross-search. VERIFIED (CRS): even CRS assembles the removal-agreement picture from NGO trackers, press reports and spending records. INFERENCE: each policy community tracks only its own deals (removals; health compacts; arms), by hand, from press releases, foreign-government statements and leaks.
- **Why it remains unresolved:** VERIFIED (GAO): State does not track agencies' submission timeliness, has no written publishing procedure, and does not ask agencies to confirm completeness. VERIFIED (Hollis): weak incentives to report. INFERENCE: for the newest deals, non-publication appears to be a choice being litigated, which software cannot change.
- **Can software from an outsider help?** Partly. It cannot force publication. It can make the gap measurable: a dated ledger of announced deals matched to State's postings, with the statutory clock running, and with texts recovered from counterpart governments (official gazettes, parliaments, ministry sites, often not in English) where the U.S. side has published nothing.
- **Public data and access:**
  - State "Agreement Texts" (TIAS) index and yearly lists, https://www.state.gov/tias/ and https://www.state.gov/2026-tias/ ; HTML, entries of the form "Country (26-415) – title"; blocks plain fetch (HTTP 403) but a headless scrape works; lists are paginated ten per page; RSS feed advertised. [CHECKED: scraped; saw 2026 entries including a Belize agreement on examining protection requests and "Specimen Sharing" agreements with Cameroon, DRC and Cote d'Ivoire]
  - Federal Register API, https://www.federalregister.gov/api/v1/ ; JSON, no key. [CHECKED: responds]
  - CRS reports mirror, https://www.everycrsreport.com/ ; HTML/PDF. [CHECKED]
  - CourtListener/RECAP docket for the CREW-Lawfare case. [NOT CHECKED]
  - Foreign official gazettes and parliamentary records for counterpart countries. [NOT CHECKED; coverage and languages vary widely]
  - USAspending, https://api.usaspending.gov/ ; payments to foreign governments linked to deals (CRS uses it this way). [CHECKED: API responds]
- **Existing solutions found (first pass):**
  - Third Country Deportation Watch (Human Rights First, Refugees International), https://www.thirdcountrydeportationwatch.org/ ; per-country pages for removal deals; headline "at least 36 countries", 29,000+ people, $81 million+. Covers removals only; I could not confirm whether agreement texts or downloads are offered. [OPENED, partly]
  - KFF tracker of America First health MOUs, https://www.kff.org/global-health-policy/kff-tracker-america-first-mou-bilateral-global-health-agreements/ (dated 2026-12-10). Health only. [listing OPENED; tracker page not opened]
  - CGD "G2G Monitor" (government-to-government aid), referenced on CGD pages. [NOT OPENED]
  - Hathaway, Bradley and Goldsmith's academic datasets on executive and non-binding agreements (historical, FOIA-based), cited by Lawfare. Not a live tracker. [named in OPENED source]
  - GAO's audit: periodic, sample-based, ends March 2025.
  - GitHub search for Case Act or international-agreement trackers returned nothing relevant. [CHECKED]
- **Gap hypothesis:** INFERENCE: single-topic trackers exist, and the litigants have lists, but I found no cross-domain, continuously updated, text-level ledger that (a) mirrors and makes searchable everything State does post, (b) records announced-but-unposted deals with evidence and a deadline clock, and (c) attaches counterpart-government texts. Medium confidence because my search was constrained.
- **Possible product angle:** An open "agreements ledger": nightly mirror and full-text index of State's four pages; an evidence-backed register of announced deals from official statements in both countries; multilingual retrieval of counterpart texts; per-item status (posted on time, posted late, not posted after N days) with careful wording that separates "not found on State's site" from "legally overdue" (which depends on entry into force and on whether the instrument qualifies).
- **Who would use it:** Lawfare and CREW litigators and editors; House Foreign Affairs and Senate Foreign Relations staff; CRS analysts; reporters covering removals, health compacts and minerals deals; Human Rights First, Refugees International, KFF and CGD researchers; international-law scholars.
- **News hook:** A measurable count of deals the United States has announced but not published, updated daily, while a court case on exactly that question is pending.
- **Biggest kill risk:** (1) A court order or policy change makes State publish, shrinking the gap. (2) Lawfare or CREW already maintain an internal list and could publish it. (3) Deciding whether an unpublished deal is legally covered requires legal judgement; a tool that overstates this would be making an unsubstantiated accusation.
- **Scores (1-5):** impact 4 (congressional oversight and the legal position of people removed to third countries) / gap 4 (only single-topic trackers found; search constrained) / recognition 4 (secret-deals framing, active litigation) / adoption 4 (users need no permission) / sophistication 3 (multilingual retrieval, document matching, deadline logic) / feasibility 4 (U.S. side is scrape-able; counterpart texts are the hard part).

### D16-02. Nobody can reliably say which U.S. foreign-assistance awards are alive; State's own grants database contradicts itself

- **Origin:** own discovery
- **Problem in plain terms:** After USAID stopped administering awards on 2025-07-01, the State Department inherited what remained. GAO found State lacks complete and accurate data on its awards, and that its grants system shows conflicting statuses. Outside analysts reconstruct the picture from USAspending obligations, which lag and do not show whether an award is active, terminated or reinstated, or whether money was actually disbursed.
- **Concrete example:** VERIFIED: GAO reports USAID terminated about 6,780 of 7,510 awards between January 2025 and March 2026 (obligations of $79.1 billion), with about $52.1 billion in active awards remaining under State. VERIFIED: CGD, citing GAO, says more than 4,000 of about 10,000 awards in State's grant management system show as both active and terminated.
- **Who has acknowledged it:**
  - GAO, "Foreign Assistance: Agencies Made Broad Changes, but State Lacked Guidance for Decisions", GAO-26-108607, 2026-09-30; recommendation that the status of grants and agreements in the MyGrants database be made consistent and accurate; all three recommendations open. https://www.gao.gov/products/gao-26-108607 [OPENED; confirmed by scrape]
  - CGD (Kenny and Swift), 2026-12-15: describes a "collapse in public reporting and transparency"; legally mandated reporting formerly on the USAID site is no longer available; State is not providing PEPFAR monitoring data. https://www.cgdev.org/blog/day-one-executive-order-management-us-foreign-assistance [OPENED; confirmed by scrape]
  - CGD (Estes and Kenny), 2026-12-08: analysis built on USAspending alone; notes lags; 3,476 new awards in the last Biden year versus 310 in the first Trump year and 412 worth about $11.07 billion from 20 January to 30 September 2026; 75% of new-award value to international organizations. https://www.cgdev.org/blog/us-foreign-assistance-awards-back-larger-fewer [OPENED]
  - State OIG, FY 2026 management challenges (OIG-27-01, November 2026): restructuring and staffing, and stewardship, are top challenges; its own work was reduced by the 43-day shutdown. https://www.stateoig.gov/report/oig-27-01 [OPENED by scrape]
  - Publish What You Fund, 2026 year in review: the United States became less transparent in the 2026 Aid Transparency Index. https://www.publishwhatyoufund.org/2026/12/2026-year-in-review/ [OPENED]
  - GAO-26-107822 (2026-06-17): for about 470 counter-China projects worth nearly $1.2 billion, time frames were missing for 129. https://www.gao.gov/products/gao-26-107822 [OPENED]
- **Still unresolved as of late 2026?** Yes. GAO recommendations open (VERIFIED); CGD wrote in December 2026 that systems are in disarray (VERIFIED).
- **How professionals handle it today:** VERIFIED: CGD re-downloads USAspending account-level data and publishes periodic blog analyses. INFERENCE: implementers, reporters and Hill staff also rely on the March 2025 termination list sent to Congress, court filings, DOGE's published list and ForeignAssistance.gov.
- **Why it remains unresolved:** VERIFIED (GAO): no documented guidance; data problems inside State. VERIFIED (CGD): State authorized 838 positions to absorb work from an agency that lost about 13,000 staff. INFERENCE: the authoritative status field lives in a non-public system.
- **Can software from an outsider help?** Partly. An outsider can reconcile public sources into an award-level history and flag contradictions. An outsider cannot see MyGrants or disbursement holds, so "alive" can only be inferred from transactions.
- **Public data and access:**
  - USAspending API, https://api.usaspending.gov/ ; JSON, no key, bulk download. [CHECKED: FY2026 search for awarding agency USAID returned 421 contracts, 249 grants, 52 IDVs, 68 other]
  - ForeignAssistance.gov, https://foreignassistance.gov/ ; data download, query tool, IATI files; plain fetch blocked (403), scrape works. [CHECKED: banner says data last updated 12/2/2026; FY2025 dashboard shows $48B obligations and 10k activities]
  - DOGE "Wall of Receipts" API, https://api.doge.gov/docs [NOT CHECKED; described in the repository below]
  - March 2025 USAID termination list sent to Congress. [NOT CHECKED directly]
- **Existing solutions found (first pass):**
  - CGD blog series and Flourish charts: aggregates, not an award-level ledger.
  - `show-the-receipts/federal-cuts` on GitHub (pushed 2026-12-10): open analysis combining OPM, USAspending and DOGE data, with a USAID section (5,339 of 6,237 awards marked terminated in the March 2025 list; notes DOGE withholds contract numbers for 3,506 USAID contracts). https://github.com/show-the-receipts/federal-cuts [README OPENED]. A direct partial incumbent.
  - ForeignAssistance.gov and USAspending themselves.
  - KFF global-health budget and award trackers. https://www.kff.org/global-health-policy/ [listing OPENED]
  - Devex funding coverage (paywalled). [NOT CHECKED]
- **Gap hypothesis:** INFERENCE: aggregates exist; what is missing is a per-award timeline (obligation, de-obligation, termination notice, court-ordered reinstatement, new State award replacing it) with a confidence-rated status, plus sub-award visibility. Partial incumbents make this a wedge, not an empty field.
- **Possible product angle:** Award-history reconstruction from USAspending transaction streams joined to the termination lists and ForeignAssistance.gov activities; anomaly flags for awards whose public records conflict; country and sector roll-ups that state their uncertainty.
- **Who would use it:** CGD, KFF and Publish What You Fund analysts; Devex and wire reporters; appropriations and foreign-affairs committee staff; implementing NGOs checking peers' status.
- **News hook:** GAO says the department cannot produce an accurate list; an outside reconstruction that quantifies the contradictions.
- **Biggest kill risk:** CGD and the open repository above already do much of this; the decisive field is not public; USAspending lags could make "status" claims wrong.
- **Scores (1-5):** impact 4 / gap 3 (credible partial incumbents) / recognition 3 / adoption 4 / sophistication 3 / feasibility 4.

### D16-03. Arms-sale notifications to Congress: more emergency declarations, a shifting publication venue, and public tracking that rests on a hand-maintained spreadsheet

- **Origin:** own discovery
- **Problem in plain terms:** The public record of proposed major U.S. arms sales is scattered across State and Defense web pages, the Federal Register and the Congressional Record. In 2025-2026 the publishing office and the web addresses changed, and large sales moved under emergency declarations that shorten or bypass the congressional review window. The main public tracker is a nonprofit's web page and Google spreadsheet.
- **Concrete example:** VERIFIED (Forum on the Arms Trade tracker): 2026 entries include amounts "via emergency declaration" for Kuwait ($10.5 billion), UAE ($8,611.6 million), Qatar ($5,002.4 million) and Israel ($1,144.2 million); a 2025 Pakistan notification of $686 million is flagged as absent from the DSCA online database, with the tracker saying it is unclear why; State took over posting notifications on 2026-02-26; addresses changed in April 2025 and again in 2026, breaking links.
- **Who has acknowledged it:**
  - Forum on the Arms Trade, Major Arms Sales Notifications Tracker, spreadsheet "Last updated Dec. 8, 2026". https://www.forumarmstrade.org/major-arms-sales-notifications-tracker.html [OPENED; strings confirmed by curl]
  - Center for International Policy, Security Assistance Monitor: says the State publication behind its foreign military training data "is delayed". https://internationalpolicy.org/programs/sam/ [OPENED]
  - GAO-27-107900 (2026-11-06), on a neighbouring notification stream: 36 of 37 State notifications reviewed omitted at least one required element; State disagreed with both recommendations. https://www.gao.gov/products/gao-27-107900 [OPENED]. This concerns democracy-assistance notifications, not arms sales; cited only as evidence of the general state of notifications.
  - I did not find, in this session, a GAO, IG or congressional document specifically on arms-sale notification transparency in 2025-2026. That is a weakness of this entry.
- **Still unresolved as of late 2026?** Partly/unclear. The tracker was updated ten days ago, so the public record exists; the fragility (manual upkeep, venue changes, a missing item) is VERIFIED; whether professionals feel acute pain is INFERENCE.
- **How professionals handle it today:** VERIFIED: the Forum's manual tracker; SAM's databases of deliveries, authorizations and notifications. INFERENCE: reporters read State/DSCA releases one at a time.
- **Why it remains unresolved:** INFERENCE: small nonprofits, manual work, and an official record split across agencies with no stable identifiers on the web.
- **Can software from an outsider help?** Yes for the record-keeping part: the Federal Register publishes each notification as a structured document.
- **Public data and access:**
  - Federal Register API. [CHECKED: 309 documents titled "Arms Sales Notification" published in 2026, latest 2026-11-20; JSON, no key]
  - State and DSCA notification pages. [NOT CHECKED directly]
  - Congressional Record (executive communications, including commercial sales notifications) via govinfo. [NOT CHECKED]
  - Forum spreadsheet (Google Sheets). [seen linked, not downloaded]
- **Existing solutions found (first pass):**
  - Forum on the Arms Trade tracker: current, by country and year back to 2020, manual.
  - Security Assistance Monitor (CIP): databases with filters; update dates not shown.
  - SIPRI Arms Transfers Database (deliveries, annual). [not opened this session]
  - Arms Control Association annual factsheets (linked from the Forum page).
  - GitHub search for arms-sales notification parsers: none. [CHECKED]
- **Gap hypothesis:** INFERENCE: incumbents cover the headline list. The wedge is an automated, lossless record: every transmittal parsed from the Federal Register, reconciled against State's page and the Congressional Record, with emergency-declaration and missing-item flags, line-item weapons data and stable links.
- **Possible product angle:** Parser and reconciliation pipeline for transmittals (country, items, quantities, value, contractor, offsets, emergency flag, dates), with discrepancy reports and an archive immune to address changes.
- **Who would use it:** Forum on the Arms Trade, CIP, Stimson and Arms Control Association analysts; SFRC and HFAC staff; defense reporters.
- **News hook:** Share of 2026 arms-sale value that went through emergency declarations, computed from primary documents.
- **Biggest kill risk:** Existing trackers may already satisfy the small user base; the Federal Register lags the notification itself; this is closer to solid data engineering than to a hard analytical problem.
- **Scores (1-5):** impact 3 / gap 3 / recognition 3 / adoption 4 / sophistication 2 / feasibility 5.

### D16-04. Conflict-minerals disclosures: about a thousand filings a year, audited through a 100-filing sample, with the rule itself now under pressure to be waived

- **Origin:** own discovery
- **Problem in plain terms:** Since 2014, public companies have filed annual SEC Form SD reports on tin, tungsten, tantalum and gold from the DRC region. GAO reviews them each year using a sample and keeps finding that most companies cannot determine the source. In June 2026 House Financial Services leaders asked the President to terminate, revise or waive the requirement, citing the 2025 DRC-Rwanda accords and a U.S.-DRC minerals partnership. The debate over whether the disclosures contain usable information is being held without an open, structured dataset of what twelve years of filings actually say.
- **Concrete example:** VERIFIED (GAO-25-107018): of companies that performed due diligence in 2023, an estimated 62 percent reported being unable to determine the minerals' source; GAO analyzed a generalizable sample of 100 filings. VERIFIED (letter text): the June 2026 letter says companies spent an estimated $709 million and six million staff hours and that the disclosures have not produced reliable information.
- **Who has acknowledged it:**
  - GAO, "Conflict Minerals: Peace and Security in Democratic Republic of the Congo Have Not Improved with SEC Disclosure Rule", GAO-25-107018, 2024-10-07. https://www.gao.gov/products/GAO-25-107018 [OPENED]
  - House Financial Services Committee letter to the President, 2026-06-02. https://financialservices.house.gov/UploadedFiles/2026-06-02_-_FSC_Letter_-_POTUS_on_Conflict_Minerals.pdf [OPENED; PDF text extracted locally. I read pages 1-2 and did not capture the signature block.]
  - Law-firm and trade coverage that 2026 filings were due 2026-06-01 and that Apple filed. [SEARCH-RESULT ONLY]
  - A secondary summary of GAO's 2023 report says some companies may not file because they see little enforcement risk. [SEARCH-RESULT ONLY; not checked against GAO text]
- **Still unresolved as of late 2026?** Unclear. Filings continued in 2026 (VERIFIED via EDGAR). I did not find a GAO report on this topic newer than October 2024, and I do not know whether the President acted on the June 2026 request.
- **How professionals handle it today:** VERIFIED: GAO samples 100 filings. INFERENCE: NGO researchers and reporters read individual companies' reports; industry relies on Responsible Minerals Initiative smelter lists, which I did not check.
- **Why it remains unresolved:** INFERENCE: disclosures are free-form HTML or PDF exhibits; smelter lists are unstandardized tables; SEC enforcement has been limited since 2017 (not verified this session).
- **Can software from an outsider help?** Partly. Software can turn the filings into a structured, longitudinal dataset (who files, who stopped, which smelters are named, how language changes). It cannot establish what is true on the ground in eastern DRC.
- **Public data and access:**
  - SEC EDGAR full-text search and filing archives, https://efts.sec.gov/LATEST/search-index ; JSON; requires a descriptive User-Agent; rate limit applies. [CHECKED: 1,141 Form SD document hits for 2026-01-01 to 2026-12-18; 1,816 hits for the phrase "conflict minerals" in SD filings, which counts exhibits separately]
  - ACLED or UCDP conflict events for context. [NOT CHECKED; ACLED terms not confirmed]
  - OFAC, EU and UK sanctions lists for refiners. [NOT CHECKED]
- **Existing solutions found (first pass):**
  - GAO's annual sample-based review (latest found: October 2024).
  - Responsible Minerals Initiative smelter audit lists (industry; partly member-only). [NOT CHECKED]
  - Commercial supply-chain compliance vendors. [NOT CHECKED]
  - Earlier NGO benchmarking of filings (Responsible Sourcing Network; Development International), which I believe ended around 2019. [from memory, NOT CHECKED]
  - GitHub: 28 repositories match "conflict minerals"; the recent ones are academic conflict-and-minerals analyses, none parse Form SD. [CHECKED]
- **Gap hypothesis:** SPECULATION leaning INFERENCE: no open structured corpus of all Form SD filings and smelter lists exists today. My incumbent check here is the weakest in this file.
- **Possible product angle:** Full-population extraction of Form SD and Conflict Minerals Report exhibits for 2014-2026: filer entry and exit, due-diligence outcomes, smelter and refiner tables resolved to canonical entities, overlap with sanctioned refiners, boilerplate detection across years.
- **Who would use it:** GAO's international affairs team; SEC staff; House Financial Services and Senate Banking staff on both sides of the waiver debate; Global Witness, The Sentry and IPIS researchers; supply-chain reporters.
- **News hook:** First complete accounting of what the rule produced, timed to the decision on whether to end it.
- **Biggest kill risk:** The requirement is waived or terminated and current-year relevance drops; the filings may be so boilerplate that the dataset shows little; a commercial or industry dataset may already exist.
- **Scores (1-5):** impact 3 / gap 3 (unverified; could be lower) / recognition 3 / adoption 3 / sophistication 3 / feasibility 4.

### D16-05. Country-conditions evidence for asylum cases after the State Department's human rights reports were restructured and shortened

- **Origin:** seed lead
- **Problem in plain terms:** Asylum lawyers, immigration judges and asylum officers lean on the State Department's annual Country Reports on Human Rights Practices. The 2024 edition (released August 2025) was reorganized and cut heavily, so material that practitioners cited for years is no longer in the current official report.
- **Concrete example:** VERIFIED (Human Rights First Innovation Lab repository output): the report outline went from 30 headings in 2023 to 17 in 2024 with 2 shared; sections such as corruption in government, discrimination and societal abuses, freedom of assembly and conflict-related abuses appear only in 2023; the README says length fell by roughly two-thirds.
- **Who has acknowledged it:**
  - Human Rights First Innovation Lab, `country-reports-archive` (created 2026-09-21). https://github.com/Human-Rights-First-Innovation-Lab/country-reports-archive [README and comparison file OPENED via GitHub API]
  - Asylum Research Centre (UK) published comparative analyses of these reports in 2020 and 2021 for five countries; nothing newer is listed. https://asylumresearchcentre.org/publications/ [OPENED]
  - Press coverage of the August 2025 release. [NOT OPENED: the NPR page timed out; State's own page returned 403]
- **Still unresolved as of late 2026?** Partly. The structural change is VERIFIED. I could not confirm whether a 2025 edition has been released or how adjudicators are treating the thinner reports.
- **How professionals handle it today:** INFERENCE: lawyers assemble evidence packets from ecoi.net, UNHCR Refworld, NGO reports, expert declarations and older State reports.
- **Why it remains unresolved:** The official source changed by policy choice; replacements are scattered across many publishers.
- **Can software from an outsider help?** Partly, but the obvious tools exist.
- **Public data and access:**
  - State report PDFs (public domain), archived and converted to text in the repository above. [CHECKED: repository lists per-country and per-edition corpora and CSV outputs]
  - ecoi.net, https://www.ecoi.net/ ; run by the Austrian Red Cross (ACCORD); EU and Austrian funding; document search; no API described. [OPENED]
- **Existing solutions found (first pass):**
  - ecoi.net and UNHCR Refworld: large curated country-of-origin libraries.
  - Human Rights First's archive and year-over-year comparison: covers the "what changed" question directly.
  - ecoi.net lists an "ACUTE Project on AI" for country-of-origin work.
  - Commercial AI tools for immigration lawyers. [NOT CHECKED]
- **Gap hypothesis:** INFERENCE: weak. A possible wedge is mapping each removed topic, country by country, to the best replacement sources with pinpoint citations, but that is close to what ecoi.net plus the new archive already allow.
- **Possible product angle:** "Replacement evidence map" keyed to the pre-2024 report outline, with citations an attorney can paste into a filing.
- **Who would use it:** Asylum clinics, CGRS, legal-aid organizations, pro bono coordinators.
- **News hook:** Modest; the cuts themselves were covered in 2025.
- **Biggest kill risk:** Incumbents (already found); risk of being a thin retrieval wrapper; legal-reliability burden.
- **Scores (1-5):** impact 4 / gap 2 / recognition 3 / adoption 3 / sophistication 2 / feasibility 4.

### D16-06. Missing migrants: the main family-report database for the Arizona borderlands has gone dark, and identifications that depend on it have stalled

- **Origin:** seed lead
- **Problem in plain terms:** Identifying remains found along the border requires matching them to reports and DNA from families, many of whom live abroad and will not go to police. For a decade one nonprofit, the Colibrí Center for Human Rights, held that bridge data for Arizona. It has collapsed, and partners have been locked out.
- **Concrete example:** VERIFIED (High Country News with The Border Chronicle, 2026-03-31): partners lost access to Colibrí's database within a week of its director's resignation in October 2024; Arizona moved to administratively dissolve the organization on 2025-12-31; a board member said the database may already be destroyed; forensic scientists wrote in October 2025 asking for the data to be transferred and got no response; family DNA samples at a private lab cannot be matched without de-anonymization keys.
- **Who has acknowledged it:**
  - High Country News, 2026-03-31. https://www.hcn.org/?p=342390 [OPENED]
  - IOM Missing Migrants Project: more than 2,980 deaths recorded on the U.S.-Mexico border since 2014; says all figures are undercounts. https://missingmigrants.iom.int/region/americas [OPENED]
  - GAO-26-108818 (2026-07-14): CBP's FY2025 report to Congress under the Missing Persons and Unidentified Remains Act omitted required rescue-beacon information; one new recommendation, open; Border Patrol changed tracking systems in March 2026. https://files.gao.gov/reports/GAO-26-108818/index.html [OPENED]
  - GAO-22-105053 (2022): Border Patrol had not recorded all migrant deaths; all three recommendations since closed as implemented. https://www.gao.gov/products/gao-22-105053 [OPENED]
  - NamUs June 2026 statistics: 15,513 unidentified unresolved cases nationally (not border-specific). [SEARCH-RESULT ONLY]
  - DOJ Missing and Unidentified Human Remains grant programme: FY2026 notice of about $3.08 million. [SEARCH-RESULT ONLY]
- **Still unresolved as of late 2026?** Yes as of March 2026 (VERIFIED); I found nothing later.
- **How professionals handle it today:** VERIFIED (HCN): medical examiners and forensic anthropologists hold remains and case files and wait. INFERENCE: other groups (Texas State's Operation Identification, Argentine Forensic Anthropology Team border project, Humane Borders mapping) continue with their own separate records.
- **Why it remains unresolved:** Governance and consent, not technology: the data belong to a defunct nonprofit, families consented to that organization, and transfer needs board or court action. Also VERIFIED context: cross-agency counts differ and are acknowledged undercounts.
- **Can software from an outsider help?** No for the core problem; partly at the edges (public-record matching aids). Any real system handles genetic and family data and needs institutional custody.
- **Public data and access:**
  - IOM Missing Migrants incident data, CSV and XLSX at https://missingmigrants.iom.int/downloads [CHECKED: download links present]
  - Humane Borders / Pima County migrant-death map, https://humaneborders.info/app/map.asp [CHECKED: responds 200]
  - NamUs, https://namus.nij.ojp.gov/ ; public case search; bulk export limited. [CHECKED: responds 200; export terms not checked]
- **Existing solutions found (first pass):** IOM Missing Migrants Project (counts); Humane Borders map (Arizona recoveries); NamUs (national case system); Operation Identification (Texas); CBP Missing Alien Program. None replaces a family-side intake database with DNA linkage.
- **Gap hypothesis:** INFERENCE: the gap is real and painful, and it is an institutional custody gap.
- **Possible product angle:** Only with a partner: a consent-preserving, escrowed intake and matching system designed so that the data survive the host organization. Without a partner there is no responsible product.
- **Who would use it:** Pima County Office of the Medical Examiner, Texas State forensic anthropologists, consulates, family-search collectives.
- **News hook:** Strong human story, already reported.
- **Biggest kill risk:** Requires partnership and sensitive data, which the mission rules out.
- **Scores (1-5):** impact 4 / gap 3 / recognition 4 / adoption 1 / sophistication 3 / feasibility 1.

### D16-07. Aid and humanitarian funding flows are published but hard to interpret: double counting, incomplete reporting and slipping coverage

- **Origin:** seed lead (reliability of humanitarian funding tracking)
- **Problem in plain terms:** With budgets cut, who is funding what matters more, yet the open records (IATI activity files, OCHA's Financial Tracking Service) are voluntary, uneven and easy to misread. Money appears once when a donor reports it and again when a UN agency or NGO passes it on.
- **Concrete example:** VERIFIED (Publish What You Fund, December 2026): in its tests AI agents retrieved raw IATI data well but were weak at interpreting it, for example at spotting incomplete reporting or double counting; of 20 large UN agencies 18 publish to IATI but inconsistently; none of 47 non-DAC providers publish; the U.S., Germany and the UK all became less transparent. VERIFIED (HDX): the share of crisis data judged available and up to date across 22 operations fell from 74 to 68 percent.
- **Who has acknowledged it:**
  - Publish What You Fund, "2026 year in review", 2026-12-15. https://www.publishwhatyoufund.org/2026/12/2026-year-in-review/ [OPENED]
  - OCHA Centre for Humanitarian Data, "The State of Open Humanitarian Data 2026". https://centre.humdata.org/the-state-of-open-humanitarian-data-2026/ [OPENED]
  - CGD, 2026-12-08: UN OCHA alone received 26.8% of new U.S. award value, which pushes more money through intermediaries. https://www.cgdev.org/blog/us-foreign-assistance-awards-back-larger-fewer [OPENED]
  - I could not open FTS's own methodology page (HTTP 444) or The New Humanitarian's 2025 piece on data losses (403).
- **Still unresolved as of late 2026?** Yes, per the two December 2026 sources.
- **How professionals handle it today:** INFERENCE: analysts at ALNAP, Development Initiatives' successors, PWYF and donor agencies clean and reconcile by hand; journalists quote FTS totals.
- **Why it remains unresolved:** Voluntary reporting; no shared transaction identifiers down the chain; few staff (PWYF says it has fewer than ten).
- **Can software from an outsider help?** Partly: a validated de-duplication and traceability layer is an engineering problem on public data. Missing reports cannot be conjured.
- **Public data and access:**
  - OCHA FTS API, https://api.hpc.tools/v1/public/fts/flow?year=2026 ; JSON, no key. [CHECKED: 18,003 incoming flows, $25.40 billion funding for 2026, with parent/child flow fields]
  - IATI Datastore and registry. [NOT CHECKED this session]
  - HDX, https://data.humdata.org/ [NOT CHECKED directly]
  - USAspending and ForeignAssistance.gov (see D16-02). [CHECKED]
- **Existing solutions found (first pass):** FTS itself; d-portal and other IATI browsers (PWYF case studies); PWYF's own analyses and AI-agent experiments; HDX Data Grids. [first two not opened this session]
- **Gap hypothesis:** INFERENCE: tools display the data; few quantify how much of a total is double-counted or untraceable, per crisis, with a method others can audit. PWYF is already experimenting, so the wedge may close.
- **Possible product angle:** Flow-graph reconstruction across FTS, IATI and USAspending with probabilistic record linkage, yielding per-crisis "net new money" and "untraceable share" estimates with stated error.
- **Who would use it:** PWYF, ALNAP, CGD, OCHA FTS team, The New Humanitarian and Devex reporters.
- **News hook:** Low to moderate: "how much of the headline humanitarian total is counted twice".
- **Biggest kill risk:** Specialist audience; PWYF, OCHA or IATI tooling may already cover it; ground truth for validation is scarce.
- **Scores (1-5):** impact 3 / gap 2 / recognition 2 / adoption 3 / sophistication 4 / feasibility 3.

## Leads checked and dropped

- **DHS Program data loss (seed).** Resolved. VERIFIED: the DHS Program site announces its "continuation and revitalization", lists 12 ongoing surveys and recent dataset releases (Ethiopia 2024-25, Kenya 2025, Nigeria 2025, Rwanda 2025), and offers an official AI assistant over its API. https://www.dhsprogram.com/ [OPENED by scrape]
- **FEWS NET interruption (seed).** Resolved as a data-availability problem. VERIFIED: fews.net shows December 2026 products and a full country list. https://fews.net/ [OPENED]. I did not assess whether coverage or quality is lower than before 2025.
- **Deportation flights tracking (seed).** Saturated. VERIFIED: Human Rights First's ICE Flight Monitor inherited Tom Cartwright's method in August 2025, publishes monthly (latest listed: October 2026) and has a dashboard. https://humanrightsfirst.org/ice-flight-monitor/ [OPENED]. An older UW Center for Human Rights repository also exists. Raw-data availability was not confirmed.
- **Third-country removals tracking (seed).** Covered by Third Country Deportation Watch (see D16-01). The unpublished-agreements angle survives inside D16-01.
- **Satellite and open-source conflict or famine monitoring (seed).** Not a gap an outsider fills. VERIFIED: Yale Humanitarian Research Lab is active with 2026 Sudan and Ukraine reports. https://ysph.yale.edu/hrl/ [OPENED]. I did not check other labs (CIR, Bellingcat, UNOSAT, Conflict Ecology) this session; from prior knowledge the method space (fire detection, radar damage mapping) is well populated. Not re-verified.
- **Aid-cut impact measurement (seed).** Incumbents present: Impact Counter (model-based counters), KFF funding series (for example donor family-planning funding fell 43% in 2025), CGD estimates. https://www.impactcounter.com/ and https://www.kff.org/global-health-policy/ [OPENED]. Observed-outcome data are the missing ingredient, and software does not create them.
- **PEPFAR and health-compact data (seed, related).** Real but not software-solvable: VERIFIED that CGD says State is not providing the PEPFAR data needed to monitor delivery and has not formally disclosed health compacts; KFF runs an MOU tracker and a PEPFAR targets dashboard; data.pepfar.gov responds (freshness not checked). The disclosure angle is folded into D16-01.
- **Internet shutdowns (seed).** Saturated. VERIFIED: OONI's public API returns current measurements (117,544 web-connectivity measurements for Iran, 1-10 December 2026). IODA, Cloudflare Radar and Access Now's tracker also exist (not re-checked).
- **Sanctions, shadow fleet and arms-transfer monitoring (seed).** Sanctions and shadow-fleet tracking not re-checked this session; from prior knowledge it is commercially saturated. The arms-notification slice became D16-03.
- **Global health surveillance after WHO withdrawal (seed).** Not researched here because of the search limit; overlaps the public-health scout. No finding.
- **Atrocity documentation and verification of user-generated footage (seed).** Not researched beyond Yale HRL. No finding.
- **Remittances; election observation (seeds).** Not researched because of the search limit. No finding.
- **Democracy-assistance and counter-China programme data (own, from GAO-26-108754, GAO-26-107822, GAO-27-107900).** Real internal data problems, but the records are internal or sensitive; nothing for an outsider to build.
- **ACLED access terms (own).** Could not determine current terms from the home page; unresolved, no finding.

## Observations

- **The story has shifted from lost data to an unreliable official record.** DHS and FEWS NET returned. What GAO, CGD, Lawfare and CRS now document is that State's own records of agreements, awards and notifications are late, incomplete or internally inconsistent, and that even CRS leans on NGO trackers.
- **Topic-specific watchdog trackers appeared quickly in 2025-2026** (ICE Flight Monitor, Third Country Deportation Watch, KFF MOU tracker, CGD G2G Monitor, the Human Rights First reports archive, an open federal-cuts repository). Any idea in this territory should assume a nonprofit tracker already exists and look for the cross-cutting or primary-document layer underneath them.
- **Several pages that matter block plain HTTP clients** (state.gov, gao.gov, cgdev.org, foreignassistance.gov, stateoig.gov returned 403 to curl or the fetch tool) but can be read with a headless scraper. A product depending on them needs polite, robust collection and should check terms of use.
- **Accusation risk is concentrated in D16-01.** "Not posted on State's site" is checkable; "illegally withheld" is a legal conclusion that depends on entry-into-force dates and on whether an instrument qualifies. Wording has to keep those apart.
- **Humanitarian problems with the highest human stakes (missing migrants, mortality in Sudan or Gaza, aid-cut deaths) are the least tractable for a solo outsider**: the binding constraints are custody of sensitive data, field access and funding.
- **Search-budget caveat.** Because most searches could not run, absence of an incumbent in these notes is weak evidence. D16-03 and D16-04 most need a proper incumbent search; D16-01 needs a check for any existing Lawfare, CREW or academic tracker and the docket status.

## Sources consulted

Opened (fetch, scrape or API):
- https://www.dhsprogram.com/
- https://fews.net/
- https://www.gao.gov/products/gao-26-108607
- https://www.gao.gov/products/gao-26-108186
- https://www.gao.gov/products/GAO-25-107018
- https://www.gao.gov/products/gao-26-108754
- https://www.gao.gov/products/gao-26-108945
- https://www.gao.gov/products/gao-26-107939
- https://www.gao.gov/products/gao-27-107900
- https://www.gao.gov/products/gao-26-107822
- https://www.gao.gov/products/gao-22-105053
- https://files.gao.gov/reports/GAO-26-108818/index.html
- https://www.stateoig.gov/management-challenges
- https://www.stateoig.gov/report/oig-27-01
- https://www.state.gov/bureaus-offices/secretary-of-state/office-of-the-legal-adviser/office-of-treaty-affairs/
- https://www.state.gov/tias/
- https://www.state.gov/2026-tias/
- https://foreignassistance.gov/
- https://www.cgdev.org/topics/us-development-policy
- https://www.cgdev.org/blog/us-foreign-assistance-awards-back-larger-fewer
- https://www.cgdev.org/blog/day-one-executive-order-management-us-foreign-assistance
- https://www.publishwhatyoufund.org/
- https://www.publishwhatyoufund.org/the-index/2026/
- https://www.publishwhatyoufund.org/2026/12/2026-year-in-review/
- https://centre.humdata.org/the-state-of-open-humanitarian-data-2026/
- https://www.lawfaremedia.org/article/gao-goes-after-state-(again)-for-treaty-practice
- https://www.citizensforethics.org/legal-action/lawsuits/crew-lawfare-sue-the-department-of-state-for-violating-the-case-act/
- https://humanrightsfirst.org/library/human-rights-first-and-refugees-international-third-country-deportation-watch-details-scope-secrecy-and-human-toll-of-third-country-transfer-agreements/
- https://humanrightsfirst.org/ice-flight-monitor/
- https://www.thirdcountrydeportationwatch.org/
- https://www.everycrsreport.com/reports/IN12762.html
- https://financialservices.house.gov/UploadedFiles/2026-06-02_-_FSC_Letter_-_POTUS_on_Conflict_Minerals.pdf
- https://www.forumarmstrade.org/major-arms-sales-notifications-tracker.html
- https://internationalpolicy.org/programs/sam/
- https://www.kff.org/global-health-policy/
- https://www.impactcounter.com/
- https://ysph.yale.edu/hrl/
- https://www.hcn.org/?p=342390
- https://missingmigrants.iom.int/region/americas
- https://missingmigrants.iom.int/downloads
- https://asylumresearchcentre.org/publications/
- https://www.ecoi.net/en/countries/
- https://acleddata.com/
- https://github.com/Human-Rights-First-Innovation-Lab/country-reports-archive (via GitHub API)
- https://github.com/show-the-receipts/federal-cuts (via GitHub API)
- APIs: api.usaspending.gov; www.federalregister.gov/api/v1; efts.sec.gov/LATEST/search-index; api.hpc.tools/v1/public/fts; api.ooni.io; api.github.com/search/repositories

Tried and not readable: State human rights reports index (403); stateoig.gov/reports via fetch (403, later scraped); The New Humanitarian article (403); FTS FAQ (444); NPR article (timeout); colibricenter.org (domain did not resolve); Texas State Operation Identification page (404); gao.gov/international-affairs (404).
