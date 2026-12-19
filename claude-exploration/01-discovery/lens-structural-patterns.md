# Discovery notes: Cross-cutting lens: structural patterns

Scout territory: a structural lens, not a subject domain. Four situations: (a) new public data that nobody has exploited, (b) records that are public by law but trapped, (c) official statistics that lag or were discontinued, (d) federal functions that were stopped or cut in 2025-2026. Date: 2026-12-18.

**What I found and how I searched.** I found eight candidate problems. Two are strong and were not in any other scout's notes when I checked: a national directory of prison-rape audits that is downloadable but apparently unanalysed (D17-01), and the FCC's 2026 decision to repeal machine-readable broadband price labels on the stated ground that nobody had used them (D17-02). Four are real but carry clear risks (D17-03 to D17-06). Two are weak and are recorded so that triage can see them (D17-07, D17-08). Method: I read the other scouts' headings first to avoid duplicates, then worked from official records I could load directly (Federal Register API, govinfo CFR text, GAO product pages, agency data portals) and tested each dataset with small requests. **Important limit:** the shared web-search budget was exhausted for most of this session. About ten searches ran, most of them late. Incumbent checks are therefore weaker than the method requires, and I say so per problem. Items marked BACKGROUND come from my own prior knowledge and were not opened in this session.

Labels: VERIFIED (I opened a source that states it), INFERENCE (my reasoning from verified facts), SPECULATION (plausible, untested), BACKGROUND (prior knowledge, not opened here). [OPENED] and [SEARCH-RESULT ONLY] mark sources.

## Problems

### D17-01. Prison-rape (PREA) audits: about 4,000 audit records are downloadable, and audits still pass facilities where abuse is widespread

- **Origin:** own discovery
- **Pattern:** (a) public data, unexploited; partly (b) for audits before mid-2022; partly (c) because official statistics lag.
- **Problem in plain terms:** Every prison, jail, juvenile facility and halfway house must be audited at least once every three years against the Prison Rape Elimination Act standards, and the final report must be published. GAO found in May 2026 that federal facilities passed these audits while sexual abuse was widespread, that the audits test paperwork compliance and are not designed to detect ongoing abuse, and that the Bureau of Prisons does not routinely analyse its own facility-level data. A public directory now lists thousands of audits with auditor, dates and reports, but I found no one analysing it at scale.
- **Concrete example:** In a three-state extract I downloaded (Alabama, Texas, California; 616 audits), 63 of 536 completed audits show an onsite visit of a single day, 73 auditors did all the work, and the five busiest auditors account for about 37 percent of audits. VERIFIED by my own computation on the directory's CSV export. Caveats: a one-day visit can be appropriate for a very small facility; a few rows have impossible date spans (31 to 338 days), so the data needs cleaning.
- **Who has acknowledged it:**
  - GAO, "Federal Prisons: Improvements Needed to Prevent, Detect, and Address Sexual Abuse", GAO-26-107343, 2026-05-05, https://www.gao.gov/products/gao-26-107343 [OPENED]. About 8,500 allegations in federal prisons from 2014 to 2022, the latest year with aggregate data. Some facilities passed audits despite widespread abuse. The audit contract conflicts with the Auditor Handbook on time spent. Seven recommendations, all open, including: find ways for audits to detect ongoing abuse, routinely analyse facility-level data, and publish uniform facility-level data.
  - 28 CFR 115.401 (each facility audited at least once every three years), 115.403(f) (final report must be published on the agency website or otherwise made available), 115.89(b) (aggregated sexual abuse data must be public at least annually). Text read from govinfo, CFR 2024 edition [OPENED].
  - UCLA capstone paper "Auditing Audits" (eScholarship, https://escholarship.org/uc/item/8964x6t9) examined nine audits and reported that earlier research found Alabama's audits inadequate [SEARCH-RESULT ONLY].
  - BACKGROUND, not opened: a 2022 Senate Permanent Subcommittee on Investigations report on sexual abuse of women in federal prisons, and reporting on FCI Dublin, made the same point about audits that found full compliance.
- **Still unresolved as of late 2026?** Yes. All seven GAO recommendations were open at publication in May 2026 [OPENED]. I did not find a later status update.
- **How professionals handle it today:** INFERENCE: reporters, oversight bodies and advocates read individual audit PDFs for the facility they care about. GAO visited four facilities and interviewed people. Nobody appears to compare auditors or facilities across the whole corpus.
- **Why it remains unresolved:** Audits are paid for by the audited agency. The standard measures compliance, not harm. Oversight of auditors sits in a small DOJ office. Analysis across reports is nobody's job outside DOJ.
- **Can software from an outsider help?** Yes, for measurement and triage, not for the underlying abuse. An outsider can structure the corpus and surface patterns (visit length against facility size, share of standards "exceeded", reused text, corrective-action rates, facilities with no audit in the three-year window, audits that preceded later prosecutions or findings). It cannot prove that any audit was wrong.
- **Public data and access:**
  - National PREA Resource Center, Directory of PREA Audits, https://www.prearesourcecenter.org/audit/directory . 4,085 audits initiated on or after 2022-06-30; filters for name, auditor, facility type, state, dates, status; exports in CSV and XLSX; a "Download Final Audit Reports" ZIP option. [CHECKED: page loaded; state-filtered CSV exports worked (parameter d=state); columns are audit number, audit type, auditor, completion status, city, state, facility type, onsite start and end dates, validation status, facility name, agency name, third-party contractor. The unfiltered export returned HTTP 500 or 502 to my scripted requests, so it must be pulled state by state. The report ZIP works: a narrow filter returned a 455 KB archive holding one final-report PDF.]
  - Agency websites for older audits and for annual aggregated data under 115.89 (for example California's corrections department publishes a PREA reports and audits page) [NOT CHECKED].
  - BJS Survey of Sexual Victimization, https://bjs.ojp.gov/data-collection/survey-sexual-victimization-ssv [CHECKED: page loads; I did not confirm the latest published data year; GAO says DOJ aggregate data end at 2022].
- **Existing solutions found (first pass):**
  - The Directory itself (above): search and download, no analysis.
  - GAO-26-107343: four site visits, federal prisons only.
  - The nine-audit student paper above.
  - GitHub repository search for "PREA audit": nothing relevant [CHECKED].
  - Research Square preprint "PREA Noncompliance and Sexual Assault Allegations in U.S. Immigration Detention Facilities, 2018-2026", https://www.researchsquare.com/article/rs-11651196/v1 [title OPENED; findings SEARCH-RESULT ONLY]: analyses audits of immigration detention facilities (a separate DHS audit regime) and reports that deficiencies were common and associated with allegations. It shows the method is workable and that one slice has been done. It does not cover the prisons, jails and juvenile facilities in the DOJ directory.
  - A second web search for a nationwide analysis by The Marshall Project, Prison Policy Initiative or Just Detention International returned only individual state audit PDFs [CHECKED, one search]. Academic criminology journals were not searched.
- **Gap hypothesis:** The corpus became centrally downloadable only for audits from mid-2022, the people who care are lawyers and reporters rather than data engineers, and the reports are long semi-structured PDFs. That combination explains why a cross-auditor, cross-facility analysis may not exist yet. Confidence: medium, because only one search ran.
- **Possible product angle:** An open, versioned dataset of every audit (metadata plus per-standard findings extracted from the reports), with defensible indicators and a method note, and a facility page that sets the audit result beside public allegation counts and later official findings.
- **Who would use it:** Investigative reporters covering corrections; state corrections ombuds and inspectors general; DOJ OIG and GAO analysts; the DOJ PREA Management Office; advocates such as Just Detention International; class-action counsel.
- **News hook:** GAO says audits pass prisons where abuse is rampant; this is the first look at every audit at once.
- **Biggest kill risk:** Someone already did this (not checked beyond one search and GitHub). Second: the reports are so formulaic that text signals carry little information. Third: auditors are named individuals, so any ranking needs careful statistics and wording to avoid unsupported accusations.
- **Scores (1-5):** impact 5 (sexual abuse of people in custody) / gap 4 (no analysis found; thin search) / recognition 5 (clear national story) / adoption 4 (no permission needed) / sophistication 4 (document extraction, text reuse, fair comparison of auditors) / feasibility 4 (export works by state; report ZIP untested).

### D17-02. Broadband price labels: the FCC is repealing the machine-readable and archive requirements because, it says, nobody used the data

- **Origin:** own discovery
- **Pattern:** (a) new public data, unexploited, now turning into (d) retreat.
- **Problem in plain terms:** Since 2024 every internet provider has had to publish a standard "Broadband Facts" label for each plan and also post all label contents as a spreadsheet at a dedicated URL. This is the closest thing the country has to an official broadband price dataset. In August 2026 the FCC adopted a rule that deletes the spreadsheet requirement and the two-year archive requirement. The stated reasons include provider burden and the absence of evidence that third parties had built anything with the files. The deletion is adopted but its effective date is "delayed indefinitely" pending a later notice, so the files exist now and may disappear.
- **Concrete example:** The rule says there is "no record evidence that any third parties have used machine-readable label content" for consumer tools (FCC, 2026). A hobby project started in June 2026 already pulls about 1,000 plans from 10 large providers' files.
- **Who has acknowledged it:**
  - FCC, final rule "Empowering Broadband Consumers Through Transparency", published 2026-08-13, document 2026-16503, https://www.federalregister.gov/documents/2026/08/13/2026-16503/empowering-broadband-consumers-through-transparency [OPENED; full text read]. Eliminates machine-readability and archiving; allows a link or icon in place of the label at point of sale; effective 2026-09-14 except the amendment that removes 47 CFR 8.1(a)(3), (5) and (7), which is delayed indefinitely. The text records that the earlier Commission expected the files to support comparison tools, compliance monitoring and market research, and that school and library groups (SHLB and CoSN) said labels help institutions evaluate bids.
  - FCC proposed rule, 2025-12-03, document 2025-21807 ("Delete, Delete, Delete" docket) [SEARCH-RESULT ONLY via Federal Register API listing].
  - Benton Institute, Kevin Taglang, "Adopted, Eliminated, Mandated, Readopted, and Now Revised: Fifteen Years of Consumer Broadband Labels", 2026-07-29, https://www.benton.org/blog/adopted-eliminated-mandated-readopted-and-now-revised-fifteen-years-consumer-broadband-labels [OPENED]. The order (FCC 26-48) was adopted 2026-07-22. Those who asked to keep the files included a comparison-tool business (BroadbandToolkit.com), AARP, The Utility Reform Network, an accessibility coalition, and academics at Carnegie Mellon and UC Irvine. Benton says researchers lose the ability to gather market data at scale and the FCC loses a compliance tool; the 2021 infrastructure law told the FCC to rely on label price information in its broadband data collection. The removal waits on Paperwork Reduction Act review, which explains the "delayed indefinitely" wording.
  - Broadband Breakfast report that The Utility Reform Network called machine-readable data essential for affordability research and oversight [SEARCH-RESULT ONLY].
  - BACKGROUND, not opened: researchers and advocates have long said there is no official U.S. broadband price dataset; the Affordable Connectivity Program ended in 2024; a 2022 investigation by The Markup scraped provider offers address by address.
- **Still unresolved as of late 2026?** Yes, and time-sensitive. VERIFIED: the removal is adopted but not yet effective. I could not check whether providers have already taken files down.
- **How professionals handle it today:** INFERENCE: state broadband offices, consumer advocates and researchers rely on commercial comparison sites, small surveys or manual collection. BACKGROUND: academic teams have built address-level scraping tools for plan offers.
- **Why it remains unresolved:** No central index of the label URLs was ever required, each provider chose its own file layout, and the agency that created the mandate now treats third-party use as outside the statute's purpose.
- **Can software from an outsider help?** Yes. Discovery, download, normalisation and archiving of the files are pure engineering. Linking plans to places is harder because labels are per plan, not per address.
- **Public data and access:**
  - Provider-hosted machine-readable label files (CSV), one or more per provider. [CHECKED indirectly: the repository below documents working downloads for AT&T, Spectrum, Cox, WOW!, Breezeline, Windstream, Metronet, Starlink, Brightspeed and Google Fiber; I did not download provider files myself.] Some files sit behind JavaScript or bot gates according to that repository.
  - FCC label page, https://www.fcc.gov/broadbandlabels [NOT CHECKED: HTTP 403 to my requests].
  - FCC Broadband Data Collection availability data for linking providers to locations [NOT CHECKED].
- **Existing solutions found (first pass):**
  - github.com/andrewmswensen-hue/broadbandfacts (created 2026-06-04, no stars): 10 providers, about 1,000 plans, weekly snapshot design not yet automated [OPENED README].
  - BroadbandNow label list (label images, not data), as described in that README [SEARCH-RESULT ONLY].
  - BroadbandToolkit.com, a comparison-tool business that told the FCC it wanted the files kept, per Benton [SEARCH-RESULT ONLY; site not opened]. This is a commercial user the FCC's "no evidence of use" finding did not credit; its coverage and openness are NOT CHECKED and it is the first incumbent a later stage should examine.
  - Other GitHub results are label generators for providers, not aggregators [CHECKED].
  - arXiv query for "broadband labels": no results [CHECKED]. Advocacy and academic use NOT CHECKED by web search.
- **Gap hypothesis:** The data was hard to find (no index), messy, and had no obvious paying customer, so nobody built on it during the two years it was required. The FCC then cited that absence. Confidence: medium.
- **Possible product angle:** A complete crawl and permanent archive of every provider's label file before the requirement lapses, a normalised open dataset, and a price index (true cost after promotional periods, fees, by technology and provider size). Filing the result in the FCC docket would directly answer the agency's "no evidence of use" finding.
- **Who would use it:** State broadband offices and public utility consumer advocates; digital-equity nonprofits; telecom economists; reporters covering affordability; the FCC advisory committee that the rule directs to assess label effectiveness within two years.
- **News hook:** The government said nobody used the broadband price data, so it is letting providers delete it; here is the archive and what it shows.
- **Biggest kill risk:** Weak demand: two years of non-use may mean few professionals want it. Second: the repeal takes effect and files vanish before a crawl is complete. Third: plan labels cannot be mapped to addresses without scraping provider sites.
- **Scores (1-5):** impact 3 (affordability and subsidy policy, not life or liberty) / gap 3 (agency records no users and I found one hobby repo, but a commercial comparison tool exists and was not examined) / recognition 4 (a clean "use it or lose it" story) / adoption 3 (users plausible but unproven) / sophistication 3 (discovery and normalisation across about a thousand providers; geography is the hard part) / feasibility 4.

### D17-03. Special-education hearing decisions: public by federal rule, scattered across state sites, while the federal oversight office was gutted

- **Origin:** own discovery
- **Pattern:** (b) mandated-public but trapped; (d) institutional retreat.
- **Problem in plain terms:** When parents and school districts dispute a disabled child's services, a hearing officer decides. Federal rules require each state to make those decisions public after removing personal details. In practice each state posts them its own way: yearly PDF lists, a searchable page, or an index by issue, and some remove older years. There is no free national collection. Parents usually face district lawyers who can pay for a commercial research service.
- **Concrete example:** One search returned separate decision pages for Texas, Virginia, Wisconsin, Kansas, Washington, Maryland, New Jersey, Ohio and Delaware; the Delaware result says decisions from 2021 and earlier are no longer online [SEARCH-RESULT ONLY]. I loaded New York's State Review Officer site, Pennsylvania's Office for Dispute Resolution decisions page and California's Office of Administrative Hearings search page; all three responded [OPENED, load check only].
- **Who has acknowledged it:**
  - 34 CFR 300.513(d): the public agency must make findings and decisions available to the public after deleting personally identifiable information. Text read from govinfo [OPENED].
  - GAO, "Special Education: IDEA Dispute Resolution Activity in Selected States Varied Based on School Districts' Characteristics", GAO-20-22, 2019-11-04, https://www.gao.gov/products/gao-20-22 [OPENED]. 35,142 disputes filed nationwide in 2016-17; parents cited the cost of attorneys and experts and felt disadvantaged against districts.
  - K-12 Dive, 2025-10-12, https://www.k12dive.com/news/special-education-OSEP-OSERS-federal-rifs-Government-shutdown/802662/ [OPENED]: 466 Education Department staff received layoff notices during the shutdown; state special-education directors' association said informal reports indicated only the two most senior staff remained in the Office of Special Education Programs.
  - NPR and others reported the same cuts; one result says a judge blocked the layoffs on 2025-10-28 [SEARCH-RESULT ONLY]. I did not establish the office's staffing as of late 2026.
- **Still unresolved as of late 2026?** Partly unclear. The scatter of state sites is current (search results dated 2026). The federal office's current capacity is not verified.
- **How professionals handle it today:** BACKGROUND, not opened: district counsel and larger firms use LRP's Special Ed Connection, a paid service; parent advocates rely on free law libraries, listservs and individual state sites; academics hand-code samples of decisions. CADRE, a federally funded centre, publishes counts by state (its site advertises 2024-25 data) but, as far as its home page shows, not decision texts [OPENED].
- **Why it remains unresolved:** The rule requires availability, not a format or a national index. The paying market is districts. The federal office that could coordinate has been cut.
- **Can software from an outsider help?** Yes for access and analysis: collection, text extraction, search, and structured fields (issues, outcome, remedy, hearing officer, time to decision). It cannot change the imbalance in legal resources.
- **Public data and access:**
  - State education agency or hearing office sites, one per state, mixed HTML and PDF [CHECKED: NY, PA, CA pages load; my guessed Texas URL returned 404 but a 2026 Texas page appears in search results].
  - CADRE national dashboard, https://www.cadreworks.org/ [CHECKED: home page; counts only].
  - Related but harder: 42 CFR 431.244(g) says the public must have access to all Medicaid fair-hearing decisions [OPENED on govinfo]. I did not check how many states post them; BACKGROUND suggests few do, which would make that extension dependent on records requests.
- **Existing solutions found (first pass):**
  - LRP Special Ed Connection, https://www.specialedconnection.com/ : commercial, subscription [page loaded; coverage not verified].
  - State sites (above).
  - No national open aggregator appeared in one web search or in GitHub repository search [CHECKED, thin].
  - NOT CHECKED: Wrightslaw, COPAA member resources, university clinics, newer AI tools for special-education advocacy.
- **Gap hypothesis:** A free, complete, searchable national corpus with outcome coding does not exist because the customers who pay are on one side of the dispute. Confidence: medium-low until a fuller incumbent search is done.
- **Possible product angle:** An open corpus and search tool across all states, with extracted issue and outcome fields, plus descriptive statistics by state and hearing officer that are carefully caveated.
- **Who would use it:** Parent attorneys and lay advocates; legal-aid and protection-and-advocacy organisations; state advisory panels; hearing-officer trainers; education reporters; researchers.
- **News hook:** With the federal special-education office hollowed out, hearings are the remaining safeguard, and nobody can see how they turn out across states.
- **Biggest kill risk:** A commercial or nonprofit corpus already serves the need at low cost. Second: redaction quality varies, so republishing decisions about children carries privacy risk even when the state has already posted them.
- **Scores (1-5):** impact 4 / gap 3 / recognition 3 / adoption 4 / sophistication 3 / feasibility 3 (about fifty heterogeneous sources).

### D17-04. Child-care inspection reports: federal rules require every state to post them, but there is no national, analysable record

- **Origin:** own discovery
- **Pattern:** (b) mandated-public but trapped.
- **Problem in plain terms:** States must post full monitoring and inspection reports for licensed and subsidised child-care providers on a consumer website, plus yearly counts of deaths, serious injuries and substantiated abuse. Each state built its own site. In 2026 child-care subsidy integrity became a national political issue, and federal rules were rewritten around fraud concerns, yet auditors, reporters and researchers still cannot compare providers or states without scraping dozens of portals.
- **Concrete example:** Texas publishes a structured open dataset of 131,058 non-compliance findings with inspector narratives and risk levels [CHECKED via data.texas.gov API]. BACKGROUND: many other states offer only a provider-by-provider lookup with PDFs.
- **Who has acknowledged it:**
  - 45 CFR 98.33(a)(4) and (a)(5): full monitoring and inspection reports must be posted in a timely manner; aggregate deaths and abuse data must be posted yearly; 98.33(e) asks states to link their databases to HHS for a national website. Text read from govinfo [OPENED].
  - HHS final rule "Restoring Flexibility in the Child Care and Development Fund", 2026-05-12, https://www.federalregister.gov/documents/2026/05/12/2026-09382/ [OPENED; text read]. Funding rose from $8.1 billion (FY2019) to $12.4 billion (FY2026); states raised concerns about fraudulent payments; single audits find weak internal controls every year; cites the March 2026 executive order creating a fraud task force.
  - GAO-20-227 (2020), https://www.gao.gov/products/gao-20-227 [OPENED]: the federal child-care office had limited information on state program-integrity results; nine recommendations, all closed as implemented.
- **Still unresolved as of late 2026?** Unclear. The posting mandate stands (the 2026 rule changed payment rules, not 98.33, as far as I read). One late search found a 2023 national snapshot (USAFacts, below) and no maintained national dataset.
- **How professionals handle it today:** INFERENCE: state auditors work within one state; reporters request records or scrape one portal; parents use the state lookup.
- **Why it remains unresolved:** The mandate is about consumer access one provider at a time. No rule requires bulk data, a common schema or a national file.
- **Can software from an outsider help?** Partly. Harvesting and normalising inspection findings is feasible. Subsidy payment data per provider is public in only some states, so "billing versus capacity" checks would be patchy. Any provider-level "fraud flag" would risk unfair accusation; inspection outcomes are safer ground.
- **Public data and access:**
  - State child-care search sites, reached through https://childcare.gov/ [CHECKED: home page loads].
  - Texas HHSC open data, https://data.texas.gov/resource/tqgd-mf4x.json [CHECKED: count and sample row].
  - Federal single-audit findings for the program via the Federal Audit Clearinghouse (covered by scout D01).
- **Existing solutions found (first pass):**
  - childcare.gov: links out to states, no data.
  - Child Care Aware of America research pages, https://www.childcareaware.org/our-issues/research/ [page loaded; holdings not verified].
  - GitHub repository search for child-care licensing inspection scrapers: nothing [CHECKED].
  - USAFacts, "Are states meeting their childcare inspection deadlines?", 2023-10-18, https://usafacts.org/data-projects/childcare-inspections [OPENED]. The closest incumbent: it collected records for more than 148,000 licensed facilities from 41 states' search tools and found about one in ten overdue for inspection. Nine states could not be covered (Hawaii publishes nothing; Illinois and West Virginia publish only non-compliant records; New Hampshire stopped at 2021; Florida, Kansas, Massachusetts, Nebraska and Pennsylvania blocked collection and records requests did not produce data). It is a one-time analysis of inspection dates; the page does not offer a download or promise updates, and it does not cover violation content.
  - HHS National Database of Child Care Licensing Regulations (rules, not inspection outcomes) [SEARCH-RESULT ONLY].
  - NOT CHECKED: commercial parent marketplaces that ingest licensing data, university early-childhood data centres, newsroom datasets.
- **Gap hypothesis:** A national snapshot was built once, in 2023, for inspection timing. A maintained, open dataset that includes violation content does not appear to exist. USAFacts' experience also shows the cost: several states block collection. Confidence: low-medium.
- **Possible product angle:** A national open dataset of inspection findings with a common taxonomy of violation types and severity, state comparison of inspection frequency against the federal yearly requirement, and text classification of narratives.
- **Who would use it:** State auditors and legislative oversight staff; HHS OIG; reporters; child-care researchers; resource-and-referral agencies.
- **News hook:** Washington is rewriting child-care rules around fraud claims while the mandated inspection record cannot be compared across states.
- **Biggest kill risk:** A commercial aggregator or research centre already has it. Second: the topic invites unsupported accusations against named small providers.
- **Scores (1-5):** impact 4 / gap 3 (unverified) / recognition 4 / adoption 3 / sophistication 3 / feasibility 3.

### D17-05. College admissions data by race, sex, test score and income (ACTS): a new, contested federal dataset that the weakened statistics agency must clean and release

- **Origin:** own discovery
- **Pattern:** (a) new public data in 2026.
- **Problem in plain terms:** A 2025 presidential memorandum led the Education Department to add a large new survey to its college data system. Four-year colleges must report applicants, admits and enrollees broken down by race and sex, test-score band, grades and family income, for the current year and six earlier years. The department says it will publish institution-level admission-rate metrics and release public files after disclosure review. A federal court found the rollout likely arbitrary and blocked it for public institutions in 17 states and about 178 other institutions. Whatever is released will be incomplete, suppressed in small cells and politically charged, and will be used in civil-rights enforcement and litigation.
- **Concrete example:** The October 2026 clearance notice proposes dropping variables that the disclosure-avoidance process showed would reduce the usefulness of the collection, and changing which institutions must report [OPENED].
- **Who has acknowledged it:**
  - Education Department notice, 2026-09-14, document 2026-18735, https://www.federalregister.gov/documents/2026/09/14/2026-18735/ [OPENED; text read]: the contractor produces provisional and final public files; nothing is released without Disclosure Review Board approval; the department concedes novel privacy risks from the level of detail.
  - Education Department notice, 2026-10-09, document 2026-20754 [OPENED abstract]: ACTS changes for 2026-27 to 2028-29.
  - Ogletree summary of the 2026-04-24 order in Commonwealth of Massachusetts v. U.S. Department of Education (D. Mass.), https://ogletree.com/insights-resources/blog-posts/acts-survey-blocked-for-hundreds-more-schools-but-thousands-still-must-comply [OPENED]: injunction extended to about 178 more institutions; the court's main concern was an expedited rollout while the statistics centre was being dismantled; more than 2,000 institutions still had to report.
  - Association for Institutional Research, NACAC, AACRAO and Chronicle coverage of burden (the department's own estimate is 200 hours per institution) [SEARCH-RESULT ONLY].
- **Still unresolved as of late 2026?** Unclear. I found no public ACTS file on the IPEDS "use the data" page [CHECKED: no mention]. Release timing is not stated in the sources I read.
- **How professionals handle it today:** BACKGROUND: reporters and researchers compile post-2023 enrollment changes by hand from college press releases and Common Data Set PDFs.
- **Why it remains unresolved:** The data is new, legally contested and sensitive; the agency that would normally document and analyse it has lost most of its staff.
- **Can software from an outsider help?** Partly, and only once files are public. Useful work: honest uncertainty for suppressed cells, coverage maps showing which institutions are missing and why, guards against misleading comparisons, and reproducible notebooks.
- **Public data and access:** IPEDS Use the Data, https://nces.ed.gov/ipeds/use-the-data [CHECKED: no ACTS files visible]. Supporting statements on reginfo.gov (ICR 202508-1850-001) [NOT CHECKED].
- **Existing solutions found (first pass):** None for ACTS itself because it is not out. BACKGROUND: think tanks and advocacy groups on both sides will analyse it immediately on release.
- **Gap hypothesis:** A neutral, technically careful reference analysis may be missing at release because the likely first movers have positions to defend. Confidence: low.
- **Possible product angle:** A release-day toolkit: loader, coverage audit, suppression-aware estimates with intervals, and plain explanations of what the numbers can and cannot show.
- **Who would use it:** Higher-education reporters; institutional research offices; civil-rights lawyers on both sides; congressional staff.
- **News hook:** The first federal admissions-by-race dataset after the 2023 Supreme Court decision, with a third of the country missing.
- **Biggest kill risk:** The data is never released publicly, or is released only as restricted-use files. Second: crowded field within days of release.
- **Scores (1-5):** impact 4 / gap 3 / recognition 5 / adoption 4 / sophistication 4 / feasibility 2 (blocked on release).

### D17-06. The federal hunger measure was ended; national replacements exist, local and timely ones do not

- **Origin:** own discovery
- **Pattern:** (c) discontinued official statistic.
- **Problem in plain terms:** USDA announced in September 2025 that it would stop producing the annual Household Food Security report, the benchmark measure of hunger since the 1990s. The report on 2024 was the last. Food banks, state agencies and researchers lose the yardstick at the moment that food-assistance rules are changing.
- **Concrete example:** The last report put household food insecurity at 13.7 percent in 2024, according to a CSIS analysis [SEARCH-RESULT ONLY; CSIS page returned 403].
- **Who has acknowledged it:**
  - USDA press release, 2025-09-20, "USDA Terminates Redundant Food Insecurity Survey" [NOT OPENED: usda.gov returned 403; title and date from search results and URL].
  - NPR, 2025-09-22, https://www.npr.org/2025/09/22/nx-s1-5549115/usda-food-insecurity-survey-hunger [SEARCH-RESULT ONLY; fetch timed out]: USDA called the report redundant, costly and politicised; a spokesman said the 2024 report would be released and the 2025 report discontinued.
  - Harvard T.H. Chan School and the Food Research & Action Center criticised the loss [SEARCH-RESULT ONLY].
  - ERS topic page, https://www.ers.usda.gov/topics/food-nutrition-assistance/food-security-in-the-us [OPENED]: the 2024 report is the latest listed; the page carries no termination notice and was updated 2026-07-28.
- **Still unresolved as of late 2026?** Partly. VERIFIED: Purdue's monthly Consumer Food Insights survey ran from January 2022 to March 2026, and from June 2026 its lead researcher partnered with Feeding America to keep fielding a monthly national survey, described as the only national monthly measure (https://ag.purdue.edu/cfdas/data-resources/consumer-food-insights/ [OPENED]). I did not verify whether the Census Bureau's December food-security supplement was fielded in 2025 or 2026 (the Census page I opened lists it only through 2020).
- **How professionals handle it today:** BACKGROUND: Feeding America's Map the Meal Gap gives county estimates yearly from a model that relied on the federal survey; states use administrative caseloads.
- **Why it remains unresolved:** The national benchmark needed a large federal survey. Private surveys can track the national rate but not states or counties.
- **Can software from an outsider help?** Partly. SPECULATION: a local, near-real-time hardship index could be built from proxy feeds (helpline requests, state benefit caseloads, search interest, food-bank distribution reports), calibrated against the final years of the federal series. Validation gets harder each year the benchmark is gone.
- **Public data and access:** ERS food-security data products for history [CHECKED: topic page]. Proxy feeds [NOT CHECKED].
- **Existing solutions found (first pass):** Purdue and Feeding America monthly national survey (data on request, not open) [OPENED]; Map the Meal Gap [NOT CHECKED].
- **Gap hypothesis:** National monitoring has been picked up; state and county timeliness has not. Confidence: low-medium.
- **Possible product angle:** An open county-level nowcast with published validation against the 2015-2024 federal series and clear uncertainty.
- **Who would use it:** Food banks and their networks; state human-services agencies; anti-hunger researchers; reporters.
- **News hook:** The government stopped counting hunger; an open index shows where it is rising.
- **Biggest kill risk:** Feeding America extends its own work to local, timely estimates. Second: proxies measure help-seeking, not hunger, and the index may not validate.
- **Scores (1-5):** impact 4 / gap 3 / recognition 4 / adoption 3 / sophistication 4 / feasibility 3.

### D17-07. Workforce demographic reports (EEO-1 to EEO-6) rescinded one week ago

- **Origin:** own discovery (surfaced by a Federal Register query for removed reporting requirements)
- **Pattern:** (d) institutional retreat; (c) discontinued statistic.
- **Problem in plain terms:** Since the 1960s large employers, unions, state and local governments, school districts and colleges have filed yearly counts of employees by job category, sex and race. On 2026-12-11 the EEOC published a final rule ending all six reports, effective 2027-02-09. The rule records that commenters said state fair-employment agencies, investors and researchers rely on the classifications and will have to find them elsewhere or go without.
- **Concrete example:** The agency states it never opened a collection for reporting year 2025, so 2024 is the last year of data [OPENED].
- **Who has acknowledged it:** EEOC final rule "Removal of Reporting Requirements", document 2026-25183, https://www.federalregister.gov/documents/2026/12/11/2026-25183/removal-of-reporting-requirements [OPENED; text read].
- **Still unresolved as of late 2026?** Yes; it has only just happened. Litigation is likely (INFERENCE).
- **How professionals handle it today:** BACKGROUND: researchers used restricted files; journalists used aggregate tables and reports that some companies publish voluntarily.
- **Why it remains unresolved:** The data existed only because filing was compulsory.
- **Can software from an outsider help?** Only at the margins. An outsider could preserve the historical public tables and collect voluntarily published reports (BACKGROUND: several trackers of voluntary corporate disclosures exist; not verified). Nothing public can replace compulsory coverage.
- **Public data and access:** EEOC public aggregate tables [NOT CHECKED]. SPECULATION: some states collect or publish similar employer data under their own laws.
- **Existing solutions found (first pass):** Not checked beyond background.
- **Gap hypothesis:** None that software closes. Recorded because it is a fresh, verified instance of the pattern and because archiving the public aggregates before the effective date is cheap.
- **Possible product angle:** Preservation of the historical public series and a register of voluntary disclosures.
- **Who would use it:** Labour economists, civil-rights lawyers, state fair-employment agencies, reporters.
- **News hook:** Sixty years of workforce demographic reporting ends in February 2027.
- **Biggest kill risk:** Not rebuildable from public inputs.
- **Scores (1-5):** impact 4 / gap 2 / recognition 4 / adoption 2 / sophistication 2 / feasibility 2.

### D17-08. Monthly federal workforce data (new in 2026): the official tool is good, so the open question is linkage to service outcomes

- **Origin:** own discovery
- **Pattern:** (a) new public data.
- **Problem in plain terms:** In January 2026 OPM replaced the quarterly FedScope cubes with a monthly Federal Workforce Data site covering employment, hires and separations, with bulk files and an open API. Many other scouts recorded claims that staff cuts degraded a service (weather forecasting, benefits processing, oversight offices), and each had trouble quantifying capacity. The raw material to measure staffing by office, occupation and month is now public. I did not find a documented professional struggle specific to this dataset.
- **Who has acknowledged it:** OPM site, https://data.opm.gov/ [OPENED]: latest data October 2026; November due 2027-01-13; some September 2026 defence data and the October agriculture payroll file are incomplete. Federal News Network and OPM's release describe the January launch and say journalists and researchers were consulted [SEARCH-RESULT ONLY]. One result says race, sex, ethnicity and disability fields are excluded [SEARCH-RESULT ONLY].
- **Still unresolved as of late 2026?** Not really a gap in access. The gap, if any, is analysis that joins staffing to outcomes.
- **How professionals handle it today:** They use OPM's own dashboards and table builder.
- **Can software from an outsider help?** Yes technically, but the need is weakly evidenced.
- **Public data and access:** API base https://data.opm.gov/api/v1/files ; Parquet downloads; employment files 26 to 75 MiB per month; no authentication [CHECKED: API documentation page; I did not download a file].
- **Existing solutions found (first pass):** OPM's dashboards (workforce changes, location, demographics that remain). GitHub search for related tools returned nothing usable [CHECKED]. Good-government groups' trackers NOT CHECKED.
- **Gap hypothesis:** A join between monthly staffing by office and occupation and public service metrics could support or refute "cuts caused delays" claims. Risk of being a redundant dashboard is high.
- **Possible product angle:** A reusable staffing panel by duty station and occupation that other accountability projects can join to outcome data.
- **Who would use it:** Reporters, GAO and inspector-general analysts, unions, researchers.
- **News hook:** Weak on its own.
- **Biggest kill risk:** Redundant with the official tool.
- **Scores (1-5):** impact 3 / gap 2 / recognition 2 / adoption 4 / sophistication 2 / feasibility 5.

## Leads checked and dropped

- **Consumer Product Safety Commission retreat (pattern d):** not supported by output data. VERIFIED: the agency's recall API returns 305 recalls dated 2024, 420 dated 2025 and 576 dated 2026 to date (https://www.saferproducts.gov/RestWebServices/Recall). Staffing and injury-surveillance changes were not checked.
- **Precinct-level election results trapped in county PDFs (pattern b):** active incumbent. VERIFIED: OpenElections repositories for several states were updated on 2026-12-16 to 2026-12-18 (GitHub API). Contribute there rather than compete.
- **State utility commission dockets and rate cases (pattern b):** incumbents exist. VERIFIED: Halcyon (commercial) says it searches millions of energy dockets and lists a rate case tracker (https://halcyon.io/); PowerLines (nonprofit) publishes a state utility dashboard (https://powerlines.org/). I found no acknowledgment source in the time available.
- **HUD homelessness count delay (pattern c):** belongs to the housing scout. VERIFIED: the 2025 report is posted on HUD User; that scout records it as dated May 2026.
- **OSHA case-level injury narratives (pattern a):** belongs to the housing and labor scout. VERIFIED: files through reporting year 2025 are posted.
- **Lead service line inventories (pattern a/b):** not checked; the EPA page I tried returned 404, as it did for two other scouts.
- **Medicaid and benefits fair-hearing decisions (pattern b):** VERIFIED rule only (42 CFR 431.244(g)). Posting practice and incumbents not checked; likely needs records requests, which weakens feasibility.
- **Education statistics from state feeds after NCES cuts (pattern c):** not researched; overlaps the science-integrity scout's D13-01 and D13-02.
- **International early-warning and survey programmes (pattern d):** another scout found both largely restored.
- **Not software-solvable:** federal chemical toxicity assessments and similar expert functions that were cut (BACKGROUND; no outsider path).
- **Rebuilt quickly by others (BACKGROUND, not verified this session):** the billion-dollar disaster list, environmental-justice screening tools, budget apportionment data, grant-termination lists, alternative jobs and price indices, police decertification indices, layoff-notice trackers. I did not spend calls confirming these because each has a well-known nonprofit or commercial successor; a later stage should confirm before relying on this.

## Observations

- **Unused transparency mandates get repealed.** The FCC's 2026 label rule cites the absence of third-party use as a reason to delete the machine-readable requirement. For pattern (a), speed matters: a credible public use of a new disclosure can become part of the record that keeps it alive. This is a general lesson for the coordinator, not only for broadband.
- **"Centralised but unanalysed" is a better starting point than "scattered".** The PREA directory needs no fifty-state scraping. The work is analysis, and the acknowledgment (GAO, May 2026) is fresh. Candidates of this shape are more feasible for one person than the classic thousand-portal problem.
- **The Federal Register API is a good discovery tool for patterns (c) and (d).** A query for removed reporting requirements surfaced the EEOC rescission a week after publication. A systematic sweep of 2025-2026 rules that delete reporting or publication duties would find more instances than I could in this session.
- **Retreat does not always show up in output counts.** The product-safety lead looked obvious and the recall data contradicted it. Check an output series before accepting a "they stopped doing X" story.
- **When a national statistic dies, a national replacement tends to appear within months; the local and timely version does not.** The hunger measure is the example. The same shape probably holds elsewhere.
- **Several candidates name individuals or small businesses (auditors, hearing officers, child-care providers).** The mission accepts controversy but not unsubstantiated accusation. For these, publish distributions and methods, and treat any single-entity ranking as a lead for reporters, not a finding.
- **Search budget.** About ten web searches ran. The incumbent checks for D17-01, D17-02 (BroadbandToolkit.com), D17-03 and D17-04 in particular need a proper pass (newsrooms, advocacy groups, academic work, commercial vendors) before any of them is advanced.
- **Late incumbent discoveries changed two scores.** For broadband labels, a trade retrospective names a comparison-tool business that wanted the files kept, so "nobody used it" is the FCC's finding, not an established fact. For child care, a 2023 national snapshot of inspection timing exists. Both were found only in the final searches, which supports the user's lesson that incumbents surface late.

## Sources consulted

Opened (page or API response read in this session):
- https://www.gao.gov/products/gao-26-107343
- https://www.gao.gov/products/gao-20-22
- https://www.gao.gov/products/gao-20-227
- https://www.prearesourcecenter.org/ and https://www.prearesourcecenter.org/audit/directory (plus state-filtered CSV exports for AL, TX, CA and one audit detail page)
- https://www.federalregister.gov/documents/2026/08/13/2026-16503/empowering-broadband-consumers-through-transparency (full text)
- https://www.federalregister.gov/documents/2026/09/14/2026-18735/ (full text)
- https://www.federalregister.gov/documents/2026/10/09/2026-20754/ (abstract and summary)
- https://www.federalregister.gov/documents/2026/05/12/2026-09382/ (full text)
- https://www.federalregister.gov/documents/2026/12/11/2026-25183/removal-of-reporting-requirements (full text)
- Federal Register API searches: https://www.federalregister.gov/api/v1/documents.json
- govinfo CFR 2024 text for 28 CFR 115.401, 115.403, 115.89; 34 CFR 300.513; 45 CFR 98.33; 42 CFR 431.244
- https://ogletree.com/insights-resources/blog-posts/acts-survey-blocked-for-hundreds-more-schools-but-thousands-still-must-comply
- https://www.k12dive.com/news/special-education-OSEP-OSERS-federal-rifs-Government-shutdown/802662/
- https://www.cadreworks.org/
- https://www.sro.nysed.gov/ ; https://odr-pa.org/due-process/hearing-officer-decisions/ ; California OAH special-education decisions search page (load checks)
- https://data.texas.gov/resource/tqgd-mf4x.json
- https://childcare.gov/ ; https://www.childcareaware.org/our-issues/research/ (load checks)
- https://www.ers.usda.gov/topics/food-nutrition-assistance/food-security-in-the-us
- https://ag.purdue.edu/cfdas/data-resources/consumer-food-insights/
- https://www.census.gov/programs-surveys/cps/about/supplemental-surveys.html
- https://data.opm.gov/ and https://data.opm.gov/get-data/api-access
- https://nces.ed.gov/ipeds/this-week-in-ipeds ; https://nces.ed.gov/ipeds/use-the-data
- https://www.huduser.gov/portal/datasets/ahar.html
- https://www.osha.gov/Establishment-Specific-Injury-and-Illness-Data
- https://www.saferproducts.gov/RestWebServices/Recall (yearly queries)
- https://halcyon.io/ ; https://powerlines.org/
- https://raw.githubusercontent.com/andrewmswensen-hue/broadbandfacts/HEAD/README.md ; GitHub repository search API; arXiv API
- https://bjs.ojp.gov/data-collection/survey-sexual-victimization-ssv
- https://usafacts.org/data-projects/childcare-inspections
- https://www.benton.org/blog/adopted-eliminated-mandated-readopted-and-now-revised-fifteen-years-consumer-broadband-labels
- https://www.researchsquare.com/article/rs-11651196/v1 (title only)
- PREA directory final-report ZIP export (one narrow filter)

Attempted but blocked or failed (not used as evidence): usda.gov press release (403), fcc.gov/broadbandlabels (403), chronicle.com (403), nasfaa.org (403), csis.org (403), npr.org (timeouts), coag.gov court order PDF (empty response), EPA lead service line page (404), unfiltered PREA directory export (500/502).
