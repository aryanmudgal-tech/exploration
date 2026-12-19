# Discovery notes: Criminal investigations, missing persons and victim protection

Scout territory: criminal investigations and organized crime; missing persons and victim protection; forensic capacity; crime data; trafficking; public safety. Date: 2026-12-18.

**What I found.** Eight documented problems, four from the seed list and four from my own source mining. The strongest evidence sits around missing and unidentified persons: NamUs's own FY2024 annual report says its active caseload grew eightfold since 2009 while staffing stayed flat, that more than 70,000 NCIC records qualify for transfer into NamUs, and that the automatic transfer required by Billy's Law (P.L. 117-327) is still only being assessed. The second strong cluster is H-2A labor enforcement, where public federal data is unusually rich and GAO reports violations in 84 percent of investigations. Scams are the largest problem by dollars (FBI IC3: $20.877 billion reported lost in 2025) and all 16 GAO recommendations from April 2025 remain open, but an outsider cannot get the complaint-level data needed to fix the measurement problem. Several seed leads did not hold up: the homicide clearance decline has reversed, my own hypothesis that the Human Trafficking Institute had closed was wrong, and GAO's migrant-death recommendations were closed as implemented.

**How I searched, and an important limitation.** The shared WebSearch budget was exhausted for most of this session: 6 searches ran and 14 were refused. I therefore worked mainly by opening primary sources at known addresses (GAO product pages with recommendation status, NIJ/NamUs reports, FBI IC3, BJS, DOL, NBC News, VTDigger) and by checking live data endpoints with curl. I confirmed exact figures with pdftotext on the downloaded PDFs where noted. **Consequence: the incumbent checks here are weaker than the method calls for.** Where an incumbent is listed from my memory rather than from a page I opened, it is marked [NOT CHECKED]. The next stage should treat every "gap" score below as provisional. Several sites refused scripted access (HTTP 403 from dol.gov file and press-release pages, fbi.gov, transportation.gov, epi.org, goodjobsfirst.org, ccjdigital.com, business.wvu.edu), which is also a data-pipeline fact worth knowing.

Labels: VERIFIED = I opened a source that states it. INFERENCE = my reasoning from verified facts. SPECULATION = plausible, untested.

## Problems

### D11-01. Matching missing persons to unidentified remains still depends on a flat-staffed manual workflow
- **Origin:** seed lead
- **Problem in plain terms:** Tens of thousands of long-term missing-person records and more than 15,000 sets of unidentified remains sit in one federal system. The system compares cases automatically on basic fields, but the descriptive evidence (clothing, jewelry, tattoos, scars, circumstances, free text) is reviewed by a small staff and by volunteers. Candidate pairs that a person would recognise can wait years.
- **Concrete example:** VERIFIED: in FY2024 more than 50 NamUs cases were resolved because relatives recognised photographs or personal effects on public case pages, which shows that descriptive, non-DNA evidence still resolves cases when someone looks. Source: NamUs FY2024 Annual Report, https://www.ojp.gov/pdffiles1/nij/310356.pdf [OPENED, text extracted].
- **Who has acknowledged it:**
  - NIJ / NamUs, FY2024 Annual Report: active caseload up eightfold since 2009 while staff numbers stayed "virtually unchanged." https://www.ojp.gov/pdffiles1/nij/310356.pdf, covers Oct 2023 to Sep 2024 [OPENED]
  - NIJ / NamUs, Bi-Annual Report June 2026: 26,626 unresolved missing, 15,513 unidentified, 23,624 unclaimed cases published. https://namus.nij.ojp.gov/sites/namus/files/media/document/namusbiannualreportjune26.pdf [OPENED, text extracted]
  - BJA, FY2026 Missing and Unidentified Human Remains (MUHR) funding notice: funds jurisdictions to find the "scope and backlog" of their cases and enter them in NamUs/NCIC; up to $3,079,954 in total, 4 awards expected. https://www.ojp.gov/funding/docs/bja-2026-172716.pdf [OPENED, text extracted]
  - GAO-16-515 (June 2016): records are fragmented between NCIC and NamUs. https://www.gao.gov/products/gao-16-515 [OPENED]
  - RTI International programme page estimating up to 40,000 unidentified remains nationwide. https://www.rti.org/impact/namus-national-missing-unidentified-persons-system [SEARCH-RESULT ONLY]
- **Still unresolved as of late 2026?** Yes. VERIFIED: the June 2026 counts above; my test request on 2026-12-18 returned 26,734 missing, 15,535 unidentified and 24,356 unclaimed published cases. The seed claim about funding and service interruptions is real but dated: the 2020-2021 disruption (UNT dropping the programme, forensic services cut, move to a contract) is VERIFIED from a December 2020 Undark/Popular Science article, https://www.popsci.com/story/science/missing-persons-database-end/ [OPENED]. I found no evidence either way about new interruptions in 2025-2026 (search unavailable).
- **How professionals handle it today:** VERIFIED (FY2024 report): each state is served by regional system administrators who review and publish cases; an analytical team uses CLEAR, Ancestry, Intelius and Newspapers.com and processed 261 analytical requests in FY2024, including "potential comparisons" between cases. Forensic services in FY2024: 2,358 fingerprint requests (102 identifications), 451 odontology requests (8 identifications), 295 traditional DNA requests, 169 genetic-genealogy requests approved. VERIFIED: the missing and unidentified databases were connected for automatic case comparisons in 2009 (https://namus.nij.ojp.gov/about [OPENED]). The claim that automatic comparison uses dates, geography and core demographics comes from a NamUs page snippet [SEARCH-RESULT ONLY]. Volunteers (Doe Network, Websleuths, Reddit communities) also propose matches [NOT CHECKED this session].
- **Why it remains unresolved:** Staffing is flat against an eightfold caseload (VERIFIED). Many missing persons are not in NamUs at all, so no match can exist there (see D11-02). Confirmation needs DNA, dental or fingerprint comparison, which is the real bottleneck after a candidate is proposed (INFERENCE from the service volumes). A 2024 NIJ conference summary reportedly gives a 13 to 16 percent CODIS success rate for unidentified persons against about 50 percent for 200 genetic-genealogy cases [SEARCH-RESULT ONLY], which means DNA genealogy, not record matching, is where most new identifications are coming from.
- **Can software from an outsider help?** Partly. An outsider can rank candidate pairs from public case text and images and hand them to case owners. An outsider cannot confirm an identification, cannot see non-public fields, and cannot make an agency act on a lead.
- **Public data and access:**
  - NamUs public case search (JSON behind the web app), https://www.namus.gov : no login needed for published cases; case records include circumstances, physical description, clothing and accessories, images, investigating agency and modified date. [CHECKED: six small requests on 2026-12-18 returned HTTP 200 with the counts above and one full case record.]
  - **Access terms matter.** [CHECKED] https://www.namus.gov/robots.txt allows generic agents with content signals `search=yes, ai-train=yes, use=reference`, but disallows named AI-agent user-agents, including Claude-User, ChatGPT-User, Perplexity-User and FireCrawl. I stopped automated requests once I read it. There is no documented public API or bulk download; the FY2024 report says staff handled nine FOIA requests for NamUs data. Any product needs a clear position on this (FOIA request, written permission from NIJ, or modest scraping under the generic allowance).
  - NamUs monthly statistics PDFs, https://namus.nij.ojp.gov (for example namus-stats-all-june-2026.pdf) [SEARCH-RESULT ONLY for the monthly files; bi-annual report OPENED].
  - DNA Doe Project case pages, https://dnadoeproject.org : home page reports about 260 cases worked and more than 160 identifications in nine years [OPENED]. Whether pages carry NamUs numbers and identification dates was not confirmed.
- **Existing solutions found (first pass):**
  - NamUs built-in automatic comparison (since 2009): covers structured fields; does not appear to rank on free text or images (INFERENCE; algorithm is not documented publicly).
  - Marius-Knipp/NamUs-Matching, https://github.com/Marius-Knipp/NamUs-Matching [OPENED]: rule filters, numeric decay scores and an open LLM scoring clothing and feature text; evaluated on 50+50 hand-labelled pairs, no accuracy reported, one candidate pair reported to authorities, 2 stars, last pushed December 2024. A precedent, not a maintained tool.
  - spartanhaden/CaseConnect (semantic search over NamUs, 2023), meddulla/facematch (face matching with a cloud API, 2019), Prepager/namus-scraper (scraper, 2023), Harshath132001/Namus (scraper, 2026). Found through the GitHub repository search API [CHECKED: listing only, repos not opened].
  - Disaster-victim-identification software (Plass Data DVI System, Bonaparte, M-FISys), Interpol I-Familia, ICMP's identification data system [NOT CHECKED; from memory]. These serve agencies with DNA and ante-mortem files, not open case text.
  - arXiv: my API query for NamUs returned nothing. No peer-reviewed matching study surfaced in the one search that ran. This is absence of evidence from a thin search, not evidence of absence.
- **Gap hypothesis:** INFERENCE: nobody maintains a validated, open, explainable candidate-ranking system over the public descriptive evidence, with measured recall against known identifications. Hobby projects stop at a demo because validation data is hard to get: resolved cases are archived out of public view (VERIFIED in the FY2024 report).
- **Possible product angle:** A retrospective benchmark first, product second. Rebuild pre-identification case pairs from public identification announcements and archived case pages, measure how high a ranking model would have placed the true match using only what was public beforehand, and publish the method. Only then offer ranked, explained candidate lists to regional administrators and medical examiners.
- **Who would use it:** NamUs regional system administrators; medical examiner and coroner investigators; state missing-person clearinghouses; cold-case units; volunteer groups; BJA MUHR grantees who must inventory backlogs.
- **News hook:** A measured answer to "how many of these 15,000 could already be matched from information that is public today?"
- **Biggest kill risk:** The binding constraint may not be candidate generation. If most unmatched remains have no corresponding missing-person record in NamUs, or if genetic genealogy resolves them faster, better ranking yields few identifications. Second risk: data-access terms. Third: false leads that cost investigators time and hurt families.
- **Scores (1-5):** impact 4 (families and death investigations; not a large-dollar problem) / gap 3 (official auto-comparison plus hobby precedents; no validated tool) / recognition 5 / adoption 2 (leads need an official to act; access terms unclear) / sophistication 4 (multimodal record linkage with honest evaluation) / feasibility 3 (validation set is the hard part).

### D11-02. Most long-term missing-person records never reach NamUs, and the transfer Congress required is unbuilt
- **Origin:** own discovery (surfaced while checking the NamUs seed; the seed did not mention NCIC transfer or Billy's Law)
- **Problem in plain terms:** Police enter missing persons in NCIC, which only criminal-justice users can see. Medical examiners, families and the public work in NamUs. The two are not connected, so most long-term missing people are invisible to the people trying to name the dead.
- **Concrete example:** VERIFIED (GAO-16-515): in FY2015, 3,170 long-term missing cases were reported to NamUs while 84,401 NCIC missing-person records became long-term cases.
- **Who has acknowledged it:**
  - GAO-16-515, June 2016: no mechanism shares information between the systems; staff re-enter data by hand. https://www.gao.gov/products/gao-16-515 [OPENED]
  - NIJ / NamUs FY2024 Annual Report: estimates more than 70,000 NCIC cases qualify for transfer; says Billy's Law requires secure automatic transmission and that manual entry is neither compliant "nor realistic"; the architecture assessment was "still in process." https://www.ojp.gov/pdffiles1/nij/310356.pdf [OPENED]
  - GAO-22-104045 (Oct 2021), on missing or murdered Indigenous women: no comprehensive national data; recommendation that DOJ plan ongoing analyses is still "Open - Partially Addressed" with updates through September 2026. https://www.gao.gov/products/gao-22-104045 [OPENED]
- **Still unresolved as of late 2026?** Yes, on the evidence available. GAO closed its 2016 recommendation in 2019 after DOJ posted an information letter telling NCIC users they could also use NamUs, after DOJ rejected an automatic notifier as too burdensome for state systems (VERIFIED). The FY2024 report shows the Billy's Law transfer at assessment stage. I could not find a later status (search unavailable): unresolved is VERIFIED to September 2024 and INFERENCE after that.
- **How professionals handle it today:** Duplicate manual entry. The FY2024 report describes outreach to agencies to update biometric information and lists state laws (Arizona, Michigan, Texas, West Virginia and others) that require entry into NamUs as well as NCIC (VERIFIED).
- **Why it remains unresolved:** Legal barrier (NamUs does not qualify for NCIC access, per DOJ in GAO-16-515), coordination across about 50 state message-switch systems, and nobody funded to do it. Compliance with the state entry mandates is not publicly measured (INFERENCE: I found no measurement; the search was thin).
- **Can software from an outsider help?** Partly. The transfer itself is inside government. An outsider can measure the gap: compare published NamUs cases by agency and state with NCIC year-end active counts by state and with public state clearinghouse lists, then show which agencies in mandate states have few or no NamUs entries.
- **Public data and access:**
  - NamUs public case search (see D11-01 for access terms) [CHECKED].
  - FBI NCIC Missing Person and Unidentified Person Statistics, annual PDF with state tables [NOT CHECKED: fbi.gov returned HTTP 403 to the fetcher; existence is from memory and from GAO's reference to an annual report].
  - State missing-person clearinghouse websites (for example Texas, California, Florida) [NOT CHECKED].
  - State NamUs-mandate statutes summarised in the NamUs FY2024 report [OPENED].
- **Existing solutions found (first pass):**
  - NamUs "Data Imports" dashboard, linked from https://namus.nij.ojp.gov [OPENED, link only]: suggests bulk imports from some agencies; content not examined.
  - Investigative reporting on individual states' compliance [NOT CHECKED].
  - Sovereign Bodies Institute and Urban Indian Health Institute for Indigenous cases [NOT CHECKED; from memory]. They hold community trust that an outsider lacks.
- **Gap hypothesis:** INFERENCE: there is no public, agency-level measure of how much of the long-term missing population is visible in NamUs, or of compliance with state entry laws.
- **Possible product angle:** A reproducible coverage audit: per state and per agency, NamUs entries against NCIC active long-term counts and clearinghouse lists, with entity resolution across name, age and date variants to estimate the overlap that NamUs itself calls "undetermined."
- **Who would use it:** State legislators who passed entry mandates; state clearinghouse managers; reporters; family advocacy groups; NIJ programme staff arguing for transfer funding.
- **News hook:** "Your state requires police to post long-term missing people where coroners can see them. Here is which departments do."
- **Biggest kill risk:** NCIC is not public below state totals, so agency-level denominators must come from clearinghouse lists of uneven quality. If NIJ completes the automatic transfer, the audit becomes history. It also risks being a dashboard rather than a hard engineering problem.
- **Scores (1-5):** impact 4 / gap 3 (unverified; thin search) / recognition 4 / adoption 4 (reporters and legislators need no permission) / sophistication 2 (data assembly and record linkage) / feasibility 4.

### D11-03. Unclaimed decedents: relatives who could be found are not found
- **Origin:** seed lead
- **Problem in plain terms:** When someone dies with no one stepping forward, a county death investigator must find next of kin. Offices are stretched, searches are shallow, and bodies are cremated, buried or (until recently in Texas) used for research while reachable relatives are never told.
- **Concrete example:** VERIFIED (NBC News, 16 Sep 2024): Dallas and Tarrant counties sent more than 2,350 unclaimed bodies to a Fort Worth medical school from 2019; more than 830 were selected for dissection. Reporters identified 12 families who learned weeks to years later, five of them from the reporters. https://www.nbcnews.com/news/us-news/university-north-texas-unclaimed-bodies-investigation-takeaways-rcna171195 [OPENED]
- **Who has acknowledged it:**
  - NBC News "Dealing the Dead" series (2024): repeated failures to contact reachable relatives; no federal data on research use of unclaimed bodies; published a list of more than 1,800 names. https://www.nbcnews.com/dealing-the-dead [OPENED]
  - NIJ / NamUs: 23,624 unclaimed-person cases published as of June 2026, 8,020 of them in New York. Bi-annual report [OPENED]
  - NamUs FY2024 report: its analysts search for next of kin for death notifications on request. [OPENED]
- **Still unresolved as of late 2026?** Partly. In Texas the specific programme was suspended and lawmakers moved to restrict research use (VERIFIED from the NBC series page, undated follow-ups). The national next-of-kin problem is unchanged on the evidence I have: the NamUs unclaimed count was 24,356 on 2026-12-18.
- **How professionals handle it today:** County investigators use commercial people-search tools and phone calls; NamUs analysts help on request with CLEAR, Ancestry, Intelius and Newspapers.com (VERIFIED). Volunteer genealogists have assisted coroners for years [NOT CHECKED: unclaimedpersons.org timed out].
- **Why it remains unresolved:** Capacity and funding in county offices; no national standard for how hard to look; cost pressure to dispose of remains quickly (NBC reports each county saved about half a million dollars a year). Largely nobody's job beyond the county.
- **Can software from an outsider help?** Partly. Software can cross-check names, but notification is a human act by an official, and a tool that publishes names of the dead raises privacy and dignity questions.
- **Public data and access:**
  - NamUs Unclaimed Persons, https://www.namus.gov : public search endpoint responded with a count of 24,356 [CHECKED]; which fields are public (name, birth year) was not examined. Same access terms as D11-01.
  - County unclaimed-decedent lists (for example Los Angeles, Cook, Maricopa) [NOT CHECKED].
  - NBC's published list of names from county records [OPENED via series page; list itself not examined].
- **Existing solutions found (first pass):**
  - NamUs Unclaimed Persons database: national but voluntary; only 44 states and territories have entries.
  - Volunteer genealogist networks [NOT CHECKED].
  - Commercial skip-tracing products used by counties (CLEAR, Accurint) [NOT CHECKED beyond the NamUs report's mention of CLEAR].
- **Gap hypothesis:** SPECULATION: nobody systematically cross-matches named unclaimed decedents against open missing-person reports from other jurisdictions (a person reported missing in one state who died, identified but unclaimed, in another). Whether NamUs already does this internally is unknown.
- **Possible product angle:** A name, age and date record-linkage pass between unclaimed-decedent records and missing-person records, delivered privately to the case owners rather than published. Possibly a family-facing search across county lists.
- **Who would use it:** Medical examiner and coroner investigators; NamUs regional administrators; public administrators; families searching for a relative; reporters.
- **News hook:** People listed as missing who have in fact been dead, named and unclaimed in another county's records.
- **Biggest kill risk:** NamUs may already run this cross-check, in which case yield is near zero. Coverage of unclaimed records is patchy. The remaining problem (finding living relatives) is done by people-search vendors with data an outsider cannot license cheaply.
- **Scores (1-5):** impact 3 / gap 3 (unverified) / recognition 4 (NBC precedent) / adoption 2 (needs officials to act) / sophistication 2 / feasibility 3.

### D11-04. Nobody can say how much Americans lose to scams: no shared definition, no combined estimate, no strategy
- **Origin:** own discovery (adjacent to the seed on local capacity for transnational fraud; the documented problem is federal measurement and coordination, which is a different problem)
- **Problem in plain terms:** Scam complaints go to the FBI, FTC, CFPB and others, each with its own categories. The agencies cannot produce exact counts, there is no government-wide loss estimate, and there is no national strategy. Local police and state legislators work without a reliable picture.
- **Concrete example:** VERIFIED: the FBI estimated about 589,400 scam-related complaints and $10.55 billion in losses for 2023; the FTC cited $158.3 billion in total 2023 consumer fraud losses after adjusting for under-reporting. GAO notes these are not a single estimate. https://www.gao.gov/products/gao-25-107088 [OPENED]
- **Who has acknowledged it:**
  - GAO-25-107088, 8 April 2025: none of 13 agencies knew of a government-wide strategy; 16 recommendations to FBI, FTC and CFPB. [OPENED]
  - GAO-26-109023, testimony to the Joint Economic Committee, 25 March 2026: still no strategy, definition or estimate; FBI disagreed on the definition and the estimate. https://www.gao.gov/products/gao-26-109023 [OPENED]
  - FBI IC3 2025 annual report: 1,008,597 complaints and $20.877 billion in reported losses in 2025, up 26 percent; $11.37 billion involved cryptocurrency; people aged 60 and over reported $7.7 billion. https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf [OPENED, figures confirmed with pdftotext]
- **Still unresolved as of late 2026?** Yes. VERIFIED: all 16 recommendations were listed as open, with status notes through July 2026. The FBI said it paused strategy work to respond to a March 2026 executive order and that it will not develop an estimate on its own; GAO says the new IC3 report format does not supply the estimate.
- **How professionals handle it today:** Each agency publishes its own annual figures. State attorneys general, AARP and reporters quote whichever number suits. Local detectives receive individual complaints with little ability to trace funds [last point from the seed; NOT CHECKED].
- **Why it remains unresolved:** Differing statutory mandates (the agencies' stated reason, per GAO), no lead agency willing to own an estimate, complaint-level data not shared, and heavy under-reporting.
- **Can software from an outsider help?** Partly, and less than it first appears. A credible combined estimate needs complaint-level de-duplication across agencies, and that data is not public. An outsider can harmonise the published aggregates, be explicit about uncertainty, and measure the cryptocurrency share independently on-chain.
- **Public data and access:**
  - FBI IC3 annual and state reports, PDF, annual [CHECKED: 2025 report downloaded, 3.4 MB].
  - FTC Consumer Sentinel Network data book and public dashboards, annual and quarterly aggregates [NOT CHECKED this session]. Complaint-level Sentinel access is limited to law enforcement.
  - CFPB consumer complaint database, public API and CSV [NOT CHECKED]; not scam-specific.
  - Chainabuse, https://www.chainabuse.com : public crypto scam reports, powered by TRM Labs, API documented; eight listed categories total about 1.26 million reports [OPENED]. Terms and pricing not confirmed.
- **Existing solutions found (first pass):**
  - Agency dashboards (FTC, IC3): single-source.
  - Chainabuse (TRM Labs): crowd-sourced crypto reports, no loss estimate.
  - Commercial blockchain analytics (Chainalysis, TRM, Elliptic) and their annual scam-revenue estimates; BBB Scam Tracker; AARP Fraud Watch [NOT CHECKED; from memory].
- **Gap hypothesis:** INFERENCE: no independent, methodologically transparent national estimate reconciles the federal sources by scam type and state. The reason it does not exist is that the microdata is closed, which also limits what an outsider can do.
- **Possible product angle:** An open "scam loss estimate" with a published crosswalk between IC3, FTC and CFPB categories, state-level ranges rather than point values, and an on-chain module for the crypto component. SPECULATION: a narrower, harder and more original piece would be measuring what share of crypto-kiosk deposits flows to reported scam addresses.
- **Who would use it:** State attorney general consumer-protection units; legislative staff; AARP and consumer groups; reporters; GAO itself as a comparison point.
- **News hook:** GAO says the government cannot count scam losses; here is an independent count with error bars.
- **Biggest kill risk:** Without microdata the result is a careful re-presentation of published numbers, which reads as another dashboard. Commercial firms already publish crypto-scam estimates.
- **Scores (1-5):** impact 5 / gap 2 / recognition 4 / adoption 3 / sophistication 3 / feasibility 3.

### D11-05. H-2A farm labor: violations are the norm in investigations, and the public data that could expose repeat actors is unlinked
- **Origin:** seed lead
- **Problem in plain terms:** The Labor Department certifies employers and labor contractors to bring in seasonal farmworkers, and a different part of the same department investigates wage and housing violations. The certification data, enforcement data, debarment list and daily job-order feed are all public but separate. Debarred contractors are reported to return under new names.
- **Concrete example:** VERIFIED (GAO-25-106389): 84 percent of DOL's H-2A investigations in FY2018 to FY2023 found at least one violation, and H-2A violations made up 54 percent of back wages assessed to all agricultural employers. https://www.gao.gov/products/gao-25-106389 [OPENED]
- **Who has acknowledged it:**
  - GAO-25-106389 (publication date not captured from the page; covers FY2018 to FY2023): approved jobs and visas up more than 50 percent in six years; almost 310,000 visas in FY2023; DOL struggles to locate workers owed back wages. Recommendation to DOL still open as of April 2026. [OPENED]
  - DOL Wage and Hour Division, 2021 press release urging growers not to hire debarred contractors who may operate under another name or a new company. https://www.dol.gov/newsroom/releases/whd/whd20210316 [SEARCH-RESULT ONLY; the page returned 403 to the fetcher]
  - DOL OFLC debarment list with entries dated 2025 and January 2026. https://www.dol.gov/agencies/eta/foreign-labor/program-debarments [SEARCH-RESULT ONLY]
- **Still unresolved as of late 2026?** Yes on the enforcement side: the GAO recommendation on locating workers owed wages is open (VERIFIED). I could not check 2025-2026 changes in investigator staffing or programme rules (search unavailable); treat any claim about those as unverified.
- **How professionals handle it today:** Investigators work complaint by complaint. Advocates, legal-aid lawyers and reporters download spreadsheets and match employer names by hand [INFERENCE from the data formats].
- **Why it remains unresolved:** Incentives (certification is a processing function, enforcement is separate), funding, and no shared employer identifier across the datasets.
- **Can software from an outsider help?** Yes for transparency and targeting. It cannot add investigators.
- **Public data and access:**
  - OFLC disclosure data, https://www.dol.gov/agencies/eta/foreign-labor/performance : Excel files by fiscal year from FY2008, with H-2A worksite and housing addenda; latest listed is FY2026 Q4 [OPENED via WebFetch]. A scripted HEAD request to the file returned HTTP 403, so automated download needs care or a manual step [CHECKED].
  - SeasonalJobs.dol.gov data feeds, https://seasonaljobs.dol.gov/feeds : daily JSON for H-2A job orders and accepted applications from the previous 20 days, with data dictionaries; page showed "Last Updated 12/18/2026" [CHECKED].
  - Wage and Hour enforcement data: the old enforcedata.dol.gov address now redirects to https://data.dol.gov, a JavaScript portal [CHECKED: redirect and HTTP 200 only; dataset availability and API-key terms not confirmed].
  - Debarment list and foreign labor recruiter list, linked from the OFLC page [OPENED, links only].
- **Existing solutions found (first pass):**
  - Good Jobs First Violation Tracker [NOT CHECKED: 403]: from memory it includes Wage and Hour cases with parent-company matching, but not visa certifications.
  - Economic Policy Institute analyses of agricultural enforcement; Centro de los Derechos del Migrante's recruiter-review site; Polaris reports on trafficking on temporary visas; Investigate Midwest reporting [all NOT CHECKED; from memory].
  - No tool linking certifications to enforcement surfaced in the one H-2A search that ran (three more were refused). Thin search; do not treat as confirmed.
- **Gap hypothesis:** INFERENCE: nobody maintains an open, continuously updated link between who is being certified this week and who has been cited, debarred or sued, with detection of successor entities that share addresses, agents, phone numbers, housing sites or principals.
- **Possible product angle:** Entity resolution across certifications, the daily job-order feed, enforcement cases, debarments and state farm-labor-contractor licences, producing a graph of employers, agents, recruiters, worksites and housing. Alerts when a new applicant shares attributes with a debarred one.
- **Who would use it:** Legal-aid and farmworker advocacy lawyers; state labor agencies and attorneys general; reporters on agriculture and immigration beats; Wage and Hour district offices for targeting.
- **News hook:** Named-entity findings from public records, for example contractors certified for thousands of workers after serious violations. Each claim must be a documented record match, not an accusation.
- **Biggest kill risk:** An incumbent I could not check (Violation Tracker, EPI or an investigative outlet) may already do most of this. Name-based matching produces false positives about real businesses, so every published link needs evidence and careful wording.
- **Scores (1-5):** impact 4 / gap 3 (provisional) / recognition 4 / adoption 4 / sophistication 4 / feasibility 4.

### D11-06. Federal human-trafficking case data runs two to three years behind
- **Origin:** own discovery
- **Problem in plain terms:** The two regular sources on federal trafficking prosecutions both stop at 2023. Anyone asking what happened to trafficking enforcement in 2025 and 2026 has no case-level data.
- **Concrete example:** VERIFIED: the BJS report titled "Human Trafficking Data Collection Activities, 2025," published 26 January 2026, reports fiscal year 2023 figures (2,329 referrals, 1,213 prosecuted, 1,008 convicted). https://bjs.ojp.gov/library/publications/human-trafficking-data-collection-activities-2025 [OPENED]
- **Who has acknowledged it:**
  - BJS, by its own publication lag (above). The page states no limitations itself.
  - Human Trafficking Institute: its report page lists the 2023 Federal Human Trafficking Report as latest and its data site covers 2000 through 2023; data can be exported only as filtered PDF, no API. https://traffickinginstitute.org/federal-human-trafficking-report/ and https://data.traffickinginstitute.org/ [OPENED]
  - I did not find an oversight body stating this lag is a problem. The acknowledgment here is weak: it is my observation of the publication dates.
- **Still unresolved as of late 2026?** Unclear to yes. The institute is operating (site shows November 2026 posts), so a newer edition may exist that its report page does not show. My starting hypothesis that the institute had closed was wrong.
- **How professionals handle it today:** Researchers wait for the annual reports. The institute's staff read court dockets by hand (its site says the published report is a small part of its database).
- **Why it remains unresolved:** Hand coding from dockets is slow; nobody is funded to publish quickly.
- **Can software from an outsider help?** Partly. Docket monitoring and document extraction can be automated; victim counts, industry and recruitment details still need careful reading, and sealed material is out of reach.
- **Public data and access:**
  - CourtListener / RECAP API [CHECKED: an anonymous v4 search request returned no usable count, which suggests a token is needed; terms not read].
  - PACER: per-page fees.
  - DOJ press releases; U.S. Sentencing Commission individual datafiles [NOT CHECKED].
- **Existing solutions found (first pass):**
  - Human Trafficking Institute database and annual report [OPENED]: the incumbent; slow and not downloadable.
  - BJS annual report [OPENED]: aggregate, two-year lag.
  - TRAC at Syracuse, monthly prosecution counts by lead charge; Human Trafficking Legal Center civil-case database [NOT CHECKED; from memory].
- **Gap hypothesis:** INFERENCE: no timely (monthly or quarterly) open case-level series of federal trafficking filings exists. TRAC may already cover the counts, which would shrink the gap to case details.
- **Possible product angle:** An automated docket pipeline for trafficking and forced-labor statutes with extraction of case attributes, validated against the institute's 2000-2023 data.
- **Who would use it:** Trafficking researchers; anti-trafficking nonprofits; congressional staff; reporters covering enforcement priorities.
- **News hook:** A current count of federal trafficking prosecutions under the present administration, months before official statistics.
- **Biggest kill risk:** TRAC or a new institute edition already answers the headline question. Weak problem acknowledgment: no professional is on record saying the lag blocks their work.
- **Scores (1-5):** impact 3 / gap 3 / recognition 3 / adoption 4 / sophistication 3 / feasibility 3.

### D11-07. Automated victim notification sends wrong alerts or none, and nobody measures it independently
- **Origin:** seed lead
- **Problem in plain terms:** Most states rely on one vendor system (VINE) to tell crime victims when an offender is moved or released. When the data feed from jails, prisons or courts is wrong or late, victims get false alarms or no warning.
- **Concrete example:** VERIFIED (VTDigger, 6 Nov 2025): in Vermont, alerts sometimes went to the wrong people or did not go out; the article says some errors caused victims serious harm. The Corrections Department puts the system's cost at about $70,000 a year and says it lacks staff and funds for the IT work to connect it to prosecutors' data. https://vtdigger.org/2025/11/06/officials-continue-to-disagree-over-improving-alerts-to-crime-victims [OPENED]
- **Who has acknowledged it:**
  - Vermont legislature: created a victim notification task force by Act 64 of 2025; task force report dated 17 Nov 2025. https://legislature.vermont.gov (House Judiciary documents) [SEARCH-RESULT ONLY]
  - Vermont Public / VTDigger, March 2025 investigation of flawed alerts. https://www.vermontpublic.org/local-news/2025-03-27/alerts-to-crime-victims-in-vermont-are-full-of-flaws [SEARCH-RESULT ONLY]
  - Kentucky: reporting that the system was taken offline after false release alerts, and that court notifications stalled over cost. WDRB and other outlets [SEARCH-RESULT ONLY]
- **Still unresolved as of late 2026?** Yes in Vermont as of November 2025 (VERIFIED); the search summary says the state contract is up for renewal at the end of 2026 [SEARCH-RESULT ONLY]. I found no national audit.
- **How professionals handle it today:** Victim advocates phone victims directly when they distrust the system; corrections staff clean data by hand (VERIFIED for Vermont: one specialist position is being used mainly for VINE data work).
- **Why it remains unresolved:** Data quality upstream in jail and court systems, single-vendor dependence, small state budgets, split responsibility between corrections and prosecutors.
- **Can software from an outsider help?** Mostly no. The failure is in agency data feeds and a vendor contract. SPECULATION: an independent accuracy audit comparing public jail rosters with public custody-status lookups is conceivable, but terms of use, anti-automation controls and the safety stakes make it a poor solo project.
- **Public data and access:** Public jail rosters (county by county, no standard) and the vendor's public lookup site [NOT CHECKED].
- **Existing solutions found (first pass):** VINE (Appriss/Equifax) is the system in question; some states run their own notification systems [NOT CHECKED].
- **Gap hypothesis:** INFERENCE: no independent measurement of notification accuracy or latency exists. It does not exist because only the agencies and the vendor hold the ground truth.
- **Possible product angle:** None I would recommend to a solo outsider. At most, a state-specific audit done with a victim-advocacy partner.
- **Who would use it:** State victim-services directors, legislative task forces, victim advocates.
- **News hook:** Local, already covered by state outlets.
- **Biggest kill risk:** Needs insider data or a partnership, which the mission rules out.
- **Scores (1-5):** impact 4 / gap 4 / recognition 3 / adoption 1 / sophistication 3 / feasibility 1.

### D11-08. Deaths in jails, prisons and police custody: the federal count is incomplete and unpublished
- **Origin:** own discovery
- **Problem in plain terms:** A 2013 law requires states to report every death in custody to the Justice Department. GAO found the data missing hundreds of deaths and most records incomplete, and the department had no plan to publish it.
- **Concrete example:** VERIFIED (GAO-22-106033, 20 Sep 2022): comparing FY2021 state submissions with public sources, GAO found nearly 1,000 deaths that likely should have been reported and were not; about 70 percent of records lacked at least one required element. https://www.gao.gov/products/gao-22-106033 [OPENED]
- **Who has acknowledged it:** GAO (above). Its matter for Congress, to amend the law so the data is studied and published, was still open in February 2026, when GAO noted a pending House bill that would require a public report. [OPENED]
- **Still unresolved as of late 2026?** Yes as of February 2026 (VERIFIED). The recommendation that DOJ plan how to judge state compliance was closed as implemented in December 2023.
- **How professionals handle it today:** Reporters and academic projects compile deaths from records requests, lawsuits and news [NOT CHECKED this session].
- **Why it remains unresolved:** Weak incentives for states, no publication requirement, incomplete submissions.
- **Can software from an outsider help?** Partly: collection from news, court filings and state reports can be automated, but several groups already do this and the hard part is records access.
- **Public data and access:** State corrections mortality reports, medical-examiner records, news archives; no single federal file is public (VERIFIED for the federal file as of GAO's updates).
- **Existing solutions found (first pass):** UCLA Law Behind Bars Data Project, Reuters jail-death dataset, Mapping Police Violence, Incarceration Transparency, state-level projects [all NOT CHECKED; from memory]. A sibling scout covers deaths in ICE custody (D03-10).
- **Gap hypothesis:** INFERENCE: the gap is narrow. Coverage of local jails is the weakest part of existing datasets.
- **Possible product angle:** Automated extraction of jail deaths from local news and civil-rights complaints, contributed to an existing dataset rather than launched as a new one.
- **Who would use it:** Existing research projects, civil-rights lawyers, reporters, state oversight bodies.
- **News hook:** Strong topic, but well covered.
- **Biggest kill risk:** Saturated by established projects with years of records work.
- **Scores (1-5):** impact 4 / gap 2 / recognition 4 / adoption 4 / sophistication 3 / feasibility 2.

## Leads checked and dropped
- **Decline in homicide clearance; Murder Accountability Project as precedent:** trend reversed and incumbent is strong. VERIFIED (https://www.murderdata.org/ [OPENED]): the project estimates a 68.8 percent clearance rate for 2025, up from 61.4 percent in 2024, after a low of 52.3 percent in 2022; it offers case search, clearance tools and a cluster-detection algorithm, with FBI case data through 2024. The cold-case stock remains large (the project says more than 250,000 unsolved since 1980), but the open-data niche is occupied.
- **Under-use of ViCAP:** not software-solvable from outside. It is a restricted law-enforcement database (the BJA notice lists it among restricted systems, VERIFIED). Not researched further.
- **My hypothesis that the Human Trafficking Institute closed:** refuted; the site shows 2026 activity (VERIFIED). Residual data-lag problem kept as D11-06.
- **Migrant deaths undercounted by Border Patrol (GAO-22-105053):** resolved on paper. All three recommendations closed as implemented by 2024 (VERIFIED, https://www.gao.gov/products/gao-22-105053 [OPENED]). Whether the data is now good was not tested.
- **Cargo theft and freight identity fraud:** real and current but commercially saturated, and the fix is institutional. Search results describe a December 2026 DOT report to Congress proposing a national data clearinghouse, losses reported mainly from Verisk CargoNet data, and a new FMCSA registration platform (Motus) launched May 2026 [SEARCH-RESULT ONLY; transportation.gov and the trade article returned 403]. Carrier-vetting vendors (Highway, Carrier Assure, RMIS, MyCarrierPortal and others) are numerous [NOT CHECKED; from memory].
- **Organized retail crime data:** no public incident data exists for an outsider to work with [NOT CHECKED this session; from memory]. Not software-solvable.
- **Forensic backlogs (DNA, digital evidence, toxicology):** a capacity problem. The latest national census is stale: BJS reported about 710,900 backlogged requests at year-end 2020 across 326 labs and systems, published December 2023 (VERIFIED, https://bjs.ojp.gov/library/publications/publicly-funded-forensic-crime-laboratories-2020 [OPENED]). A current turnaround-time tracker built from state lab reports is conceivable, but I could not verify current evidence or incumbents (Project FORESIGHT page returned 403; search unavailable). Low confidence; not promoted to a problem.
- **Sexual-assault kit backlogs:** an established tracker exists (End the Backlog) [NOT CHECKED: the page rendered empty]. Saturated on my prior knowledge.
- **NIBRS reporting gaps:** not researched this session. The FBI crime data API responds with agency-level records (CHECKED: https://api.usa.gov/crime/fbi/cde with the demo key). The Murder Accountability Project states that only 81 percent of CDC-counted homicides were reported to DOJ in 2022 (VERIFIED on its site). Independent trackers exist [NOT CHECKED].
- **Crime-gun trace data limits:** a statutory barrier on releasing trace data; not software-solvable. Not researched this session [NOT CHECKED].
- **Illicit massage business networks; trafficking ad analytics (Marinus, Thorn, Heyrick):** not researched this session. From memory the space has established law-enforcement-facing vendors and depends on ethically difficult ad and review-site data [NOT CHECKED].
- **Technology-facilitated abuse (stalkerware, trackers) and protection-order data:** not researched this session for lack of search budget. No finding either way.
- **Local capacity to investigate transnational fraud:** folded into D11-04. I found federal acknowledgment of the measurement and coordination failure, not a source on local capacity.
- **DOJ OIG Top Management Challenges 2025 (released January 2026):** opened and scanned. Its six challenges (prisons, national security, public trust, law enforcement and individual rights, taxpayer funds, human capital) contain almost nothing on forensics, missing persons, crime data or victims, so it produced no leads for this territory. https://oig.justice.gov/sites/default/files/2026-01/TMPC-2025.pdf [OPENED, text extracted]
- **GAO-25-107508:** opened by mistake when looking for the scams report; it concerns organized fraud against federal programmes since COVID-19 and belongs to the spending territory.

## Observations
- **The binding constraint in this territory is rarely analysis.** In missing persons it is confirmation capacity and records that were never entered; in victim notification it is upstream agency data; in forensics it is staff. Projects that only add ranking or dashboards risk solving a step that was not the bottleneck. The exceptions are places where rich public data sits unlinked (D11-05) or where a gap can be measured from outside (D11-02).
- **NamUs is a real open-data opportunity with a real access question.** Published cases are reachable without login, and the site's robots file permits generic crawling and even AI training, but it blocks named AI agents and there is no documented API or bulk file. The FY2024 report shows NIJ answers FOIA requests for NamUs data. A FOIA request or a direct ask to NIJ is the clean path.
- **Validation is the differentiator for D11-01.** Existing hobby projects produce candidate lists and stop. Nobody has measured recall against known identifications, because resolved cases leave public view. Reconstructing that benchmark is the hard, publishable part.
- **Government sources are blocking scripted access more than before.** dol.gov, fbi.gov and transportation.gov returned 403 to plain requests in this session. Pipelines that depend on these need a manual or browser-based step and should cache files.
- **Official trafficking and forensic statistics lag by two to six years** (BJS trafficking data to 2023; forensic lab census to 2020). Timeliness alone is a contribution in some of these areas, though it needs a professional on record saying the lag hurts.
- **Search-budget caveat.** With only six working searches, I could not do non-English or foreign-analogue incumbent checks, and I could not verify 2025-2026 status changes for H-2A enforcement staffing, NamUs funding, or the Billy's Law transfer. These are the first things the kill stage should check.

## Sources consulted
URLs opened in this session (WebFetch, or curl with text extraction):
- https://namus.nij.ojp.gov/sites/namus/files/media/document/namusbiannualreportjune26.pdf
- https://www.ojp.gov/pdffiles1/nij/310356.pdf
- https://nij.ojp.gov/library/publications/namus-fiscal-year-2024-annual-report
- https://namus.nij.ojp.gov/about
- https://namus.nij.ojp.gov/namus-2-0-technology (redirected to the home page)
- https://www.namus.gov/robots.txt and six small requests to the public case-search endpoints under https://www.namus.gov/api/CaseSets/NamUs/
- https://www.ojp.gov/funding/docs/bja-2026-172716.pdf
- https://www.popsci.com/story/science/missing-persons-database-end/
- https://www.gao.gov/products/gao-16-515
- https://www.gao.gov/products/gao-22-104045
- https://www.gao.gov/products/gao-25-107088
- https://www.gao.gov/products/gao-26-109023
- https://www.gao.gov/products/gao-25-106389
- https://www.gao.gov/products/gao-22-105053
- https://www.gao.gov/products/gao-22-106033
- https://www.gao.gov/products/gao-25-107508
- https://oig.justice.gov/reports/top-management-and-performance-challenges-facing-department-justice-2025
- https://oig.justice.gov/sites/default/files/2026-01/TMPC-2025.pdf
- https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf
- https://www.murderdata.org/
- https://github.com/Marius-Knipp/NamUs-Matching
- https://api.github.com/search/repositories?q=namus (repository listing)
- https://export.arxiv.org/api/query (query for NamUs; no results)
- https://traffickinginstitute.org/
- https://traffickinginstitute.org/federal-human-trafficking-report/
- https://data.traffickinginstitute.org/
- https://bjs.ojp.gov/library/publications/human-trafficking-data-collection-activities-2025
- https://bjs.ojp.gov/library/publications/publicly-funded-forensic-crime-laboratories-2020
- https://www.nbcnews.com/dealing-the-dead
- https://www.nbcnews.com/news/us-news/university-north-texas-unclaimed-bodies-investigation-takeaways-rcna171195
- https://www.dol.gov/agencies/eta/foreign-labor/performance
- https://seasonaljobs.dol.gov/feeds
- https://data.dol.gov/ (reached by redirect from enforcedata.dol.gov)
- https://dnadoeproject.org/
- https://www.chainabuse.com/
- https://vtdigger.org/2025/11/06/officials-continue-to-disagree-over-improving-alerts-to-crime-victims
- https://api.usa.gov/crime/fbi/cde/agency/byStateAbbr/RI (demo key)
- https://www.courtlistener.com/api/rest/v4/search/ (anonymous request; no usable result)

Attempted and failed (not used as evidence): fbi.gov NCIC page (403), dol.gov press release and H-2A file (403), transportation.gov cargo theft report (403), ccjdigital.com (403), epi.org (403), violationtracker.goodjobsfirst.org (403), business.wvu.edu (403), unclaimedpersons.org (timeout), endthebacklog.org (empty render), dnadoeproject.org/case-status (404), and one guessed themarshallproject.org address (403).
