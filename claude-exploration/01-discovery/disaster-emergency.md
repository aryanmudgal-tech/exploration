# Discovery notes: Disaster preparedness and emergency response

Scout territory: D06, disaster preparedness and emergency response (alerting, evacuation, FEMA assistance, reunification, weather-service capacity, 911, damage assessment, recovery). Date: 2026-12-18.

**What I found and how I searched.** I started from acknowledgment sources (GAO's 2025 High-Risk addition on disaster assistance and its 2025-26 follow-up reports, an open GAO recommendation to the FCC, FCC rulemakings, county after-action reviews, NACo, PolitiFact, AP/NPR/NBC investigations, peer-reviewed warning research) and then checked each problem against live public data with small curl requests. The territory is unusually data-rich: OpenFEMA exposes 41 keyless datasets that were refreshed this week, including a 4.9-million-record archive of every IPAWS alert with full CAP XML. The strongest finding is in public alerting: the people who reconstruct "who warned whom, when, and how well" after a deadly event still do it by hand, weeks later, although the raw record is public the next day, and I found no open tool or repository that does it. Several other well-known pain points (declaration delays, reimbursement backlogs, FEMA staffing, NWS balloon gaps) are real and nationally covered but are either being closed by government action, already owned by newsrooms, or not solvable by software. Limits of this pass: the shared web-search budget ran out after about 45 searches, so the incumbent checks for missing-person tooling, 911 and commercial alerting analytics are thinner than I wanted and are marked as such. Labels used below: VERIFIED (I opened a source or ran the request), INFERENCE (my reasoning), SPECULATION (untested), [OPENED], [SEARCH-RESULT ONLY], [CHECKED], [NOT CHECKED].

## Problems

### D06-01. Reconstructing alert timelines and auditing alert quality is manual, slow and done one disaster at a time
- **Origin:** seed lead
- **Problem in plain terms:** After a deadly fast-onset event, the first public question is whether people were warned: which agency sent what, through which channel, to which area, at what time, and whether the message told people what to do. The record needed to answer most of that (every alert routed through FEMA's IPAWS gateway, with text, polygon, sender and timestamps) is public, but nobody turns it into a timeline automatically. Reporters, congressional staff and after-action consultants rebuild it by hand each time, and message quality is studied only in occasional academic content analyses.
- **Concrete example:** In July 2025 NBC reported, citing FEMA records, that Kerr County sent no IPAWS wireless alert as the Guadalupe flood began, while the NWS sent a flash flood warning to phones at 1:14 a.m.; a county CodeRED message came later [SEARCH-RESULT ONLY: https://www.nbcnews.com/news/us-news/fema-records-show-kerr-county-didnt-alert-cell-phones-flooding-began-rcna218248]. VERIFIED by my own request: a single OpenFEMA query for 05:00-12:00 UTC on 2025-07-04 returned 26 alerts nationwide, with NWS flash flood warnings naming Kerr County stamped 06:14Z (1:14 a.m. CDT) and 08:35Z. The core of that news story is reproducible in one API call.
- **Who has acknowledged it:**
  - GAO: recommended in 2020 that the FCC set measurable goals and performance measures for WEA improvements; the recommendation is still Open, with a status note that the FCC adopted an NPRM on 2025-08-07 and as of January 2026 had no timeline. GAO-20-294, https://www.gao.gov/products/gao-20-294 [OPENED]
  - Olson, Sutton, Cain and Waugh (2023), Journal of Contingencies and Crisis Management: coded 6,080 WEAs from 2012-2022 and found only 8.5% contained all five recommended content elements; source and timing were most often missing. https://scholarsarchive.library.albany.edu/ehc_fac_scholar/12/ [OPENED, abstract]
  - Congressional report on the January 2025 Los Angeles erroneous alert (released by Rep. Robert Garcia, May 2025): attributed the countywide false evacuation alert to a failure in the vendor's alerting software and said clearer location and timing wording could have limited harm. Reported by CBS Los Angeles, https://www.cbsnews.com/losangeles/news/la-wildfires-emergency-alert-improvements-errors-congressional-report [SEARCH-RESULT ONLY]
  - McChrystal Group after-action review for Los Angeles County (2025-09-25): described county alert policies as outdated and contradictory and the emergency management office as under-resourced. County summary: https://file.lacounty.gov/SDSInter/lac/1192778_AAR_HighlightsandRecommendations.pdf [SEARCH-RESULT ONLY]
  - FCC: June 2026 Report and Order and Further Notice asks whether EAS and WEA are achieving their goals and whether they should change (FCC 26-38; FR 2026-15600). https://www.federalregister.gov/documents/2026/07/31/2026-15600/ [SEARCH-RESULT ONLY; the Federal Register blocked my fetch]
- **Still unresolved as of late 2026?** Yes. VERIFIED: the GAO recommendation remains open. AP reported in July 2026 that Kerr County did send alerts in a new flood, but its siren activation protocol and emergency plan were still described as a work in progress [SEARCH-RESULT ONLY: https://www.pbs.org/newshour/nation/texas-hill-country-floods-test-new-warning-systems-after-last-years-deadly-disaster]. I found no published official after-action report on the Kerr County alert timeline.
- **How professionals handle it today:** Reporters request or download FEMA records and combine them with dispatch audio, vendor logs and NWS product text; after-action contractors do the same months later; warning researchers hand-code samples of message text against the Warning Response Model. The Sutton group's FEMA-funded Message Design Dashboard helps originators write better messages at authoring time but does not audit what was actually sent [SEARCH-RESULT ONLY: https://hazards.colorado.edu/uploads/poster_session/Sutton_Cain_2024NHWPoster.pdf].
- **Why it remains unresolved:** Nobody's job. FEMA runs the gateway but does not grade originators; the FCC regulates carriers, not message content; local agencies have no incentive to publish their own performance; the archive is a raw CAP XML dump that needs parsing, geospatial work and domain knowledge to read.
- **Can software from an outsider help?** Yes. The data is public, keyless and next-day; the work is parsing, linking and scoring, which needs no permission.
- **Public data and access:**
  - OpenFEMA IpawsArchivedAlerts v1, https://www.fema.gov/api/open/v1/IpawsArchivedAlerts : JSON/CSV/Parquet via OData API, 4,889,030 records, refreshed 2026-12-19, newest alert sent 2026-12-17 (about one day of lag); fields include full CAP XML, sender, cogId, info blocks, searchGeometry. No key. [CHECKED: record count, latest record, field list, Kerr County window query]
  - NWS alerts API, https://api.weather.gov/alerts : JSON, live; needs a User-Agent header. [CHECKED: /alerts/active/count returned 635 active]
  - Iowa Environmental Mesonet warning archive and verification API ("Cow"), https://mesonet.agron.iastate.edu/api/1/cow.json : JSON, NWS storm-based warnings with verification statistics. [CHECKED: returned stats for WFO EWX flash flood warnings on 2025-07-04; I did not validate the numbers]
  - Census block population and NIFC fire perimeters for exposure estimates. [NOT CHECKED]
  - Not in the archive: opt-in vendor notifications (CodeRED, Everbridge and similar) that are not routed through IPAWS, sirens, door knocks, and whether a phone actually received an alert. INFERENCE from the Kerr County reporting, where the CodeRED message was separate from IPAWS.
- **Existing solutions found (first pass):**
  - GitHub search for "IPAWS archive", "IpawsArchivedAlerts", "openfema ipaws", "wireless emergency alerts analysis": one unrelated radio-station archive and one 2016 student repo; no analysis tool. [CHECKED 2026-12-18]
  - IEM (Iowa State): excellent for NWS warnings and verification; does not cover local-authority alerts or message-quality scoring. INFERENCE from the API I queried.
  - PBS WARN (warn.pbs.org): live map of WEAs relayed over public TV. [NOT CHECKED this session; recalled]
  - Sutton group (University at Albany): Warning Lexicon, Message Design Dashboard, periodic content analyses; authoring aid and research, not a continuous public audit. [SEARCH-RESULT ONLY]
  - Newsrooms (NBC, ABC, Texas Tribune and others): event-by-event reconstructions.
  - Not checked: whether FEMA's IPAWS program office or a commercial vendor has an internal analytics product; whether the Sutton group has automated its coding since 2023.
- **Gap hypothesis:** No one maintains an open, continuously updated, event-linked record of public alerting performance: time from NWS warning or hazard onset to first local alert, polygon versus affected area, people inside the polygon, and completeness of the message against a published rubric.
- **Possible product angle:** An "alert forensics" service: ingest the IPAWS archive nightly, link alerts to NWS warnings and hazard footprints, estimate population in each polygon, score message text against the Warning Response Model elements with a validated classifier (the 6,080 hand-coded messages are a natural benchmark to request), and publish a citable timeline page for any county and date range within a day of an event.
- **Who would use it:** Investigative and local reporters on disaster desks; congressional oversight staff; state emergency management training officers; warning researchers; county emergency managers benchmarking their own messages; after-action contractors.
- **News hook:** "Only a small share of U.S. emergency alerts tell people what to do; here is every county's record" plus next-day timelines after each deadly event.
- **Biggest kill risk:** Absence from IPAWS does not prove nobody was warned, so careless output would generate unfair accusations against named local officials. The tool must state coverage limits on every page. Second risk: an existing internal or academic tool I did not find.
- **Scores (1-5):** impact 5 (lives; recurring national failures) / gap 4 (no open tool found; searching was real but not exhaustive) / recognition 5 (alert failures are front-page after every disaster) / adoption 5 (public data, no permission) / sophistication 4 (CAP parsing at scale, geospatial exposure, validated NLP scoring, event linkage) / feasibility 4 (data loads today; scoring validation is the long pole).

### D06-02. Nobody publishes which communities can send phone alerts, which have never done so, and which depend on a single vendor
- **Origin:** seed lead (coverage and dormancy), extended by own discovery (vendor concentration)
- **Problem in plain terms:** Sending a Wireless Emergency Alert requires a local agency to sign up with FEMA, buy compatible software and train. Many have not, and many that have signed up have never sent one. There is no national public picture of coverage, dormancy or vendor dependence, so state officials and reporters rebuild it state by state.
- **Concrete example:** NBC 5 Dallas (2025-09-03) analyzed FEMA data and FEMA's county adoption map and reported that about 120 of 254 Texas counties had no county or city agency authorized to send IPAWS alerts, that only 48 of more than 1,200 Texas cities were alerting authorities, and that Arlington (over 400,000 residents) could not send them. The article did not analyze actual usage. https://www.nbcdfw.com/investigations/which-texas-cities-counties-cant-issue-emergency-alerts/3911722/ [OPENED]
- **Who has acknowledged it:**
  - GAO-20-294: gaps in local alerting authority remain; 430 pending applications in 2019, some from 2012; as of 2019-10-01 fewer than 20% of state, territorial and local authorities had ever sent a WEA. https://www.gao.gov/products/gao-20-294 [OPENED]
  - NBC 5 follow-up: at least 133 jurisdictions applied to join in the year after the Texas floods, with gaps remaining in dozens of Texas counties. https://www.nbcdfw.com/investigations/more-texas-communities-join-cellphone-emergency-alert-system-after-central-texas-floods/4044167/ [SEARCH-RESULT ONLY]
  - Scripps/Newsy: about 30% of 321 high-wildfire-risk counties examined had not signed up. https://scrippsnews.com/us-news/newsy-investigation-finds-wildfire-emergency-alerts-lacking [SEARCH-RESULT ONLY; date not confirmed, appears to predate 2025]
  - Vendor risk: a November 2025 ransomware attack on the OnSolve CodeRED platform took local alerting offline in several states and exposed subscriber data; at least one county ended its contract. https://www.bleepingcomputer.com/news/security/onsolve-codered-cyberattack-disrupts-emergency-alert-systems-nationwide/ [SEARCH-RESULT ONLY]
- **Still unresolved as of late 2026?** Partly. Sign-ups rose after Kerr County, but I found no national county-level analysis of authority plus usage. The 2019 GAO usage figure is the latest national number I found.
- **How professionals handle it today:** FEMA posts a list of alerting authorities and an adoption map; state agencies (for example Colorado and Texas) keep their own status maps; reporters cross-reference by hand.
- **Why it remains unresolved:** Voluntary program, no certification requirement, software cost, local reluctance, and nobody assigned to publish usage.
- **Can software from an outsider help?** Yes for measurement and transparency; no for the underlying adoption decision.
- **Public data and access:**
  - IPAWS archive (above): cogId and sender on every alert make "has this authority ever sent a WEA, and when last" computable. [CHECKED: fields present] INFERENCE: sender and signature fields may reveal the origination software vendor; I saw a vendor-domain sender address in the newest record but did not test this systematically.
  - FEMA alerting-authority lists and adoption map, https://www.fema.gov/emergency-managers/practitioners/integrated-public-alert-warning-system/public-safety-officials/alerting-authorities : fema.gov returned HTTP 403 to curl, so format and freshness are [NOT CHECKED].
- **Existing solutions found (first pass):** FEMA's adoption map (authorization only); state maps; NBC 5 (Texas only); Newsy (wildfire counties, older). No national usage atlas found. Commercial vendors know their own customers only.
- **Gap hypothesis:** A national, county-level "alerting readiness" layer (authorized or not, ever used, last used, test-only versus live, vendor) does not exist publicly even though it can be derived from public records.
- **Possible product angle:** A companion atlas to D06-01, joined to hazard exposure (wildfire, flash flood) so that "high risk and dormant" places surface first.
- **Who would use it:** State alerting coordinators, statehouse and local reporters, legislators weighing mandates, IAEM and NEMA policy staff.
- **News hook:** "N million Americans live in high-risk counties whose officials have never sent a phone alert."
- **Biggest kill risk:** Mapping cogId to jurisdictions and population is messy (state agencies alert on behalf of counties; cities sit inside counties), so naive maps would mislabel covered places as uncovered. FEMA could also publish this itself.
- **Scores (1-5):** impact 4 / gap 3 (FEMA and state maps cover authorization; usage and vendor layers are the wedge) / recognition 4 / adoption 4 / sophistication 3 / feasibility 4.

### D06-03. Whether phone alerts actually reach people is not measured by anyone
- **Origin:** own discovery (GAO open recommendation)
- **Problem in plain terms:** Sending an alert and people receiving it are different things. Carriers' geotargeting, tower outages, handset settings and opt-outs all intervene, and neither the FCC nor alert originators have delivery data.
- **Concrete example:** In January 2025 a Los Angeles evacuation alert meant for one fire area reached phones across the county [SEARCH-RESULT ONLY: https://www.nbclosangeles.com/news/california-wildfires/kenneth-fire-evacuation-alert-error-report/3699037/].
- **Who has acknowledged it:**
  - GAO-20-294, recommendation 1, status Open: FCC should develop goals and performance measures for WEA capabilities such as enhanced geotargeting. [OPENED]
  - FCC 2023 Third Report and Order created a WEA database and carrier reporting; OMB approved a collection change on 2026-01-12; a 2026 Further Notice asks whether the systems meet their goals. https://www.federalregister.gov/documents/2023/12/15/2023-27236/ and https://www.federalregister.gov/documents/2026/01/20/2026-00960/ [SEARCH-RESULT ONLY]
- **Still unresolved as of late 2026?** Yes per GAO's status note (no FCC timeline as of January 2026).
- **How professionals handle it today:** Post-event surveys, anecdote, and occasional local live tests.
- **Why it remains unresolved:** The data sits with carriers and handset makers; reporting rules are contested; no incentive to disclose.
- **Can software from an outsider help?** Partly at best. A crowdsourced receipt-measurement app would need a large installed base before an event and cannot read WEA receipt on iOS as far as I know (SPECULATION). An outsider can model expected reach but cannot observe delivery.
- **Public data and access:** IPAWS archive (what was sent); FCC WEA participation database [NOT CHECKED]; no public delivery data.
- **Existing solutions found (first pass):** None public that measure delivery. Academic survey studies after individual tests. [Incumbent search limited by search budget.]
- **Gap hypothesis:** Real gap, but it is a data-access gap rather than a software gap.
- **Possible product angle:** Only as a secondary feature: structured, timestamped citizen receipt reports attached to D06-01 timelines.
- **Who would use it:** FCC staff, state alerting coordinators, researchers.
- **News hook:** "Nobody knows how many phones got the evacuation order."
- **Biggest kill risk:** Cannot be solved without carrier data; crowdsourcing cold-start.
- **Scores (1-5):** impact 4 / gap 4 / recognition 3 / adoption 2 / sophistication 4 / feasibility 2.

### D06-04. Disaster-declaration requests sit in limbo, and there is no public running record of what is pending or how comparable requests were treated
- **Origin:** seed lead
- **Problem in plain terms:** Governors' requests for major disaster declarations are taking far longer to decide and are being denied more often. State and local officials cannot plan spending while a request is pending, and the public cannot easily see the queue or compare a denial with past decisions on similar damage.
- **Concrete example:** AP's July 2026 analysis of FEMA data back to 1989 found approvals now average about a month and a half from request, 70% take at least a month, about 80% of requests from Republican governors were approved versus about 60% from Democratic governors, and four Democratic-led states (MA, NJ, NY, RI) were denied for a February snowstorm. The White House told AP there was no politicization. https://www.mprnews.org/story/2026/07/16/trump-is-taking-longer-to-approve-disaster-aid-and-denying-democratic-states-more-frequently [OPENED]
- **Who has acknowledged it:**
  - PolitiFact (2026-01-28): 18 requests pending, 11 older than a month, counted from FEMA's daily operations briefing; it said public data is limited and "no public database provides historical comparisons". https://politifact.com/factchecks/2026/jan/28/jared-moskowitz/FEMA-disaster-declaration-backlog-Trump/ [OPENED]
  - AP analysis above; a New York Times analysis with a similar finding [SEARCH-RESULT ONLY, via the AP search summary].
  - GAO-26-108599 (2025-12-18): states said uncertainty about FEMA's future role makes planning difficult. https://www.gao.gov/products/GAO-26-108599 [OPENED, summary page]
- **Still unresolved as of late 2026?** Yes. VERIFIED from OpenFEMA: five turndowns dated 2026-12-02 (CO, AZ, WA, MN, NM) for requests made 2026-10-31 to 2026-11-20. VERIFIED from the 2026-10-20 FEMA daily briefing: nine requests in process, the oldest from July 22.
- **How professionals handle it today:** State emergency management directors watch the FEMA daily briefing PDF and call their FEMA region; reporters and fact-checkers count rows in that PDF by hand; analysts at AP and the Times build one-off datasets.
- **Why it remains unresolved:** The decision is presidential and discretionary; FEMA publishes outcomes but not a queue history or reasons; the pending list exists only as a table inside separate daily PDFs with no index or machine-readable history.
- **Can software from an outsider help?** Partly. Software can make the queue and the historical record transparent and can test consistency; it cannot change decisions.
- **Public data and access:**
  - OpenFEMA DeclarationDenials v1, https://www.fema.gov/api/open/v1/DeclarationDenials : 1,316 records, refreshed 2026-12-18; request date, status, status date, programs requested, incident type. [CHECKED]
  - OpenFEMA DisasterDeclarationsSummaries v2: 70,702 rows, refreshed 2026-12-19; includes declarationRequestDate and declarationRequestNumber, so request-to-approval time is computable. [CHECKED: fields seen on DR-4967-NJ, requested 2026-10-26, declared 2026-12-02]
  - FEMA Daily Operations Briefing PDFs on GovDelivery, for example https://content.govdelivery.com/attachments/USDHSFEMA/2026/10/20/file_attachments/3823601/FEMA%20Daily%20Ops%20Briefing%2010-20-2026.pdf : about 1 MB each; a "Declaration Requests in Process" table (state or tribe, incident, programs, date requested) extracts cleanly with pdftotext. No index page found; URLs must be collected from the email bulletin. [CHECKED: downloaded and parsed one]
  - FEMA Preliminary Damage Assessment reports (per-request damage figures and per-capita indicators, for approvals and denials), https://www.fema.gov/disaster/how-declared/preliminary-damage-assessments/reports : fema.gov blocked curl (403) and WebFetch timed out, so current availability is [NOT CHECKED].
- **Existing solutions found (first pass):** AP and New York Times analyses (strong, periodic); PolitiFact; E&E News beat coverage [recalled, NOT CHECKED]; Carnegie Disaster Dollar Database (spending, not request timing) https://carnegieendowment.org/features/disaster-dollar-database [SEARCH-RESULT ONLY]. No persistent public tracker of pending requests found.
- **Gap hypothesis:** The journalism exists but is episodic. A continuously updated queue with full history, plus a like-for-like comparison of each decision against past decisions on similar assessed damage, does not exist publicly.
- **Possible product angle:** Archive every daily briefing, build the pending-request time series, join to OpenFEMA outcomes and PDA figures, and publish a model of historical approval odds given damage per capita, program requested and hazard type, with uncertainty stated, so that each new decision can be placed against precedent.
- **Who would use it:** State emergency management directors and governors' offices, NEMA, NACo, congressional delegations, AP and regional reporters, CRS analysts.
- **News hook:** Already a national story; the durable hook is a live, neutral ledger that anyone can cite.
- **Biggest kill risk:** Major newsrooms already own the analysis; small sample sizes per administration make consistency claims fragile and politically explosive; PDA reports may be incomplete for denials.
- **Scores (1-5):** impact 4 / gap 3 / recognition 4 / adoption 5 / sophistication 3 / feasibility 5.

### D06-05. Post-disaster missing-person lists are assembled from incompatible sources and reconciled by hand
- **Origin:** seed lead
- **Problem in plain terms:** After a mass-casualty disaster, reports of missing people arrive through police reports, hotlines, shelters, the Red Cross, hospitals and community spreadsheets. The same person appears many times under different spellings, and people who are safe stay on the list. Officials publish numbers that swing wildly while families wait.
- **Concrete example:** Lahaina 2023: officials said the FBI's job was to de-duplicate reports drawn from many lists, including shelter logs; the validated list required a first and last name and a verified reporter phone number; it started at 388 names while other lists exceeded 1,000 [SEARCH-RESULT ONLY: https://www.npr.org/2023/08/25/1195840838/missing-people-maui-fire-unaccounted and https://www.hawaiinewsnow.com/2023/09/02/new-fbi-validated-list-those-unaccounted-after-lahaina-wildfire-includes-385-names/]. Kerr County 2025: the count fell from over 160 to 3 within about two weeks after agency follow-up [SEARCH-RESULT ONLY: https://www.npr.org/2025/07/20/nx-s1-5473878/missing-floods-drops-3-kerr-county].
- **Who has acknowledged it:** Maui County and FBI statements as reported above; a NIST/OSAC victim-accounting best-practice document notes many reported missing are not missing (dispersed survivors, unidentified hospital patients) https://www.nist.gov/document/osac-2021-n-0008-victim-accounting-bpr-medicolegal-authorities [SEARCH-RESULT ONLY].
- **Still unresolved as of late 2026?** Unclear leaning yes. VERIFIED: Google's Person Finder repository is archived (GitHub API shows archived=true; last push 2024-07-15). I could not confirm the current status of Red Cross reunification tooling or FEMA's NEFRLS because the search budget ran out. I found no official Kerr County account of how its list was reconciled.
- **How professionals handle it today:** Law enforcement and, in large events, the FBI merge lists manually and call reporters back one by one; community volunteers run parallel public spreadsheets and social-media groups.
- **Why it remains unresolved:** Sensitive personal data, legal authority sits with law enforcement and medical examiners, events are rare for any one jurisdiction, and there is no standing owner between disasters.
- **Can software from an outsider help?** Partly. Entity resolution is a well-understood technique, but the data is confidential during the event and adoption requires trust from law enforcement before a disaster, which a solo developer without partnerships is unlikely to get.
- **Public data and access:** Only the published lists (names, sometimes ages) after release; no API; historic lists persist in news archives. PFIF, the People Finder Interchange Format, is an open schema [recalled, NOT CHECKED].
- **Existing solutions found (first pass):** Google Person Finder (archived); ICRC Missing Persons Digital Matching tool, which reports finding duplicated cases https://www.icrc.org/sites/default/files/media_file/2024-12/MPDM_tool_A4_1%20pager.pdf [SEARCH-RESULT ONLY]; NamUs incident module https://namus.nij.ojp.gov/ [SEARCH-RESULT ONLY]; PointClickCare PULSE missing-persons application for patients [SEARCH-RESULT ONLY]; Red Cross reunification services [NOT CHECKED]. Incumbent check incomplete.
- **Gap hypothesis:** A free, offline-capable, privacy-preserving reconciliation tool that a county could run on its own laptop may not exist, but I could not verify that.
- **Possible product angle:** Open-source list-reconciliation toolkit (multilingual name matching, household clustering, audit trail), validated on reconstructed historical lists.
- **Who would use it:** County sheriffs' offices, emergency operations centers, medical examiners, state missing-person clearinghouses.
- **News hook:** "Why the missing count swung from 1,000 to 100."
- **Biggest kill risk:** Adoption. No user can try it without handing over the most sensitive data they hold, and ICRC or NamUs tooling may already cover the need.
- **Scores (1-5):** impact 4 / gap 3 / recognition 4 / adoption 1 / sophistication 4 / feasibility 2.

### D06-06. Local governments cannot see where their FEMA reimbursements stand
- **Origin:** own discovery
- **Problem in plain terms:** Counties and cities pay for debris removal and repairs up front and wait for FEMA Public Assistance reimbursement. In 2025-26 the pipeline slowed sharply and applicants could not see where projects were stuck.
- **Concrete example:** NPR reported in April 2026, from internal FEMA documents, that FEMA owed communities almost $10 billion, down from more than $14 billion before a release of over $5 billion in late February; disbursements slowed from June 2025, coinciding with a DHS requirement that the Secretary's office review grants over $100,000; the new Secretary revoked the policy in April 2026. https://www.opb.org/article/2026/04/10/fema-is-behind-on-billions-in-disaster-payments-to-states [OPENED]
- **Who has acknowledged it:**
  - NACo (2026-05-04): counties submitted project worksheets and waited without clear visibility; Congress responded with Section 313 of the Homeland Security and Further Additional Continuing Appropriations Act of 2026 (H.R. 7147), requiring a public interactive dashboard of Public Assistance reimbursement requests with status, dates and plain-language reasons for delay. https://www.naco.org/news/new-law-brings-long-sought-transparency-fema-disaster-reimbursements [OPENED]
  - GAO-26-108427 (2026-08-04): the $100,000 sign-off rule plus loss of grants staff delayed grant administration; six of ten regions cited grants-oversight staff losses; 1,079 open declarations as of June 2026. https://files.gao.gov/reports/GAO-26-108427/index.html [OPENED]
- **Still unresolved as of late 2026?** Partly. The review rule was rescinded and Congress mandated a dashboard. I could not find evidence that the dashboard is live (search in December 2026 returned only the requirement).
- **How professionals handle it today:** Applicants check FEMA's Grants Portal for their own projects and phone the state; associations lobby; reporters rely on leaked internal totals.
- **Why it remains unresolved:** Internal review steps were not exposed; aggregate backlog figures were not published.
- **Can software from an outsider help?** Partly, and the window is closing. An outsider can estimate pipeline stages from OpenFEMA today; once the statutory dashboard exists the remaining role is independent verification.
- **Public data and access:**
  - OpenFEMA PublicAssistanceApplicantsProgramDeliveries v1: 258,938 rows, refreshed 2026-12-18; per applicant, counts and dollars of projects by phase, process status, and federal share obligated. [CHECKED: sample record]
  - OpenFEMA PublicAssistanceGrantAwardActivities v2: 1,230,844 rows; obligation dates per project version. [CHECKED]
  - OpenFEMA PublicAssistanceSecondAppealsTracker v1: 1,864 rows, refreshed 2026-12-08; received, RFI and decision dates per appeal. [CHECKED: newest appeal received 2026-12-04, status Under Review]
- **Existing solutions found (first pass):** FEMA Grants Portal (applicant-only view); the mandated Section 313 dashboard (status unknown); Carnegie Disaster Dollar Database (obligations by disaster, updated about twice a year) [SEARCH-RESULT ONLY]; a commercial grant-writing blog tracking the backlog [SEARCH-RESULT ONLY].
- **Gap hypothesis:** Narrow and shrinking: an independent, applicant-level aging report (how long each jurisdiction's projects have sat in each phase, compared with pre-2025 norms) and a compliance check on the new dashboard.
- **Possible product angle:** Snapshot the phase-level dataset daily to build the flow history FEMA does not publish, then report dwell times by state, applicant type and phase.
- **Who would use it:** County finance directors, state recovery offices, NACo and NEMA staff, bond analysts, local reporters.
- **News hook:** "How long your county has been waiting, and where the money is stuck."
- **Biggest kill risk:** The statutory FEMA dashboard makes it redundant; a snapshot-based history only starts the day you begin collecting.
- **Scores (1-5):** impact 5 / gap 2 / recognition 3 / adoption 4 / sophistication 2 / feasibility 4.

### D06-07. After-action reports are written after every disaster, but there is no open, analyzable body of them, so the same findings recur
- **Origin:** own discovery
- **Problem in plain terms:** Every significant incident and exercise produces an after-action report with findings and improvement items. They are scattered across thousands of county, state and federal websites as PDFs, many disappear, and nobody systematically compares them. Practitioners often say lessons are identified but not learned.
- **Concrete example:** The 2025 Los Angeles County review found weaknesses in alert policy, staffing and coordination that echo findings from earlier California fire reviews (INFERENCE; I did not do the comparison). The reports for Lahaina (2023-24), Los Angeles (2025) and others exist as separate PDFs on separate sites.
- **Who has acknowledged it:**
  - RAND (2011) analyzed 70 after-action reports with text analysis and argued that common response failures could be reduced with a more systematic way to feed lessons into plans. https://www.rand.org/pubs/external_publications/EP201100255.html [SEARCH-RESULT ONLY]
  - FEMA closed its standalone Lessons Learned Information Sharing site and moved content to the Naval Postgraduate School's Homeland Security Digital Library (HSDL). https://www.hstoday.us/federal-pages/dhs/fema-s-llis-gov-program-moving-to-naval-postgraduate-school-s-digital-library/ [SEARCH-RESULT ONLY; date not confirmed]
  - HSDL describes roughly half of its collection as restricted to homeland-security professionals. https://www.hsdl.org/c/access/ [SEARCH-RESULT ONLY; the site returned HTTP 403 to curl and an empty page to WebFetch]
  - A university library guide said the HSDL was down following an executive order, while a 2026 CHDS document describes it as operating with about 297,760 resources. Conflicting; current public status [NOT VERIFIED]. https://guides.monmouth.edu/homelandsecurity/HSDL and https://www.chds.us/c/resources/uploads/CHDS_2026_HSDL_in-house.pdf [SEARCH-RESULT ONLY]
- **Still unresolved as of late 2026?** Unclear leaning yes. I found no public cross-jurisdiction after-action corpus with structured findings, and no tool that tracks recurring findings. HSDL's current openness needs a manual check in a browser.
- **How professionals handle it today:** Emergency managers search the web or ask peers for a neighbor's report; consultants reuse their own back catalog; researchers hand-collect small samples.
- **Why it remains unresolved:** Nobody's job since LLIS closed; reports are locally owned and sometimes legally sensitive; formats vary; no incentive to publish unflattering findings.
- **Can software from an outsider help?** Yes for collection, structuring and recurrence analysis of the public reports; no for making agencies act on them.
- **Public data and access:** Public PDFs on agency sites (no central index); HSDL (access partly restricted; scripted access blocked); FEMA and state exercise summaries. [NOT CHECKED beyond HSDL]
- **Existing solutions found (first pass):** HSDL (library, not analysis; partly restricted); RAND 2011 (one-off); a NATO NLP study on 397 military lessons reports [SEARCH-RESULT ONLY]; generic lessons-learned software for project teams. An extended web search for an open emergency-management after-action database with recurring-findings analysis returned nothing relevant.
- **Gap hypothesis:** An open corpus of public after-action reports with findings extracted into a common taxonomy (alerting, evacuation, communications interoperability, staffing, sheltering) and linked across events does not exist.
- **Possible product angle:** Crawl and archive public reports, extract finding and recommendation pairs with page-level citations, cluster recurring findings across years and jurisdictions, and show for any new event the prior reports that made the same recommendation.
- **Who would use it:** County and state emergency management planners, exercise designers, after-action contractors, GAO and inspector-general analysts, reporters writing "they were warned before" stories, hazards researchers.
- **News hook:** "The same failures, 20 years running: what a thousand after-action reports say."
- **Biggest kill risk:** HSDL or a vendor may already offer this to credentialed users; extraction quality on heterogeneous PDFs; coverage bias toward agencies that publish.
- **Scores (1-5):** impact 3 / gap 4 / recognition 4 / adoption 4 / sophistication 4 / feasibility 3.

### D06-08. Official disaster death tolls miss most indirect deaths, and there is no standing system to estimate them
- **Origin:** own discovery
- **Problem in plain terms:** Death tolls reported after disasters count mostly direct deaths. Deaths from smoke, interrupted dialysis, heat after outages or delayed care are missed because attribution depends on roughly 2,000 separate death-certifying jurisdictions. Agencies then report different numbers for the same event.
- **Concrete example:** A JAMA research letter (Paglino, Raquib, Stokes; reported 2025-08-07) estimated about 440 excess deaths in Los Angeles County from January 5 to February 1, 2025, against 31 deaths in official records. https://www.bu.edu/sph/news/articles/2025/death-count-for-2025-la-county-wildfires-likely-hundreds-higher-than-official-records-show/ [OPENED]
- **Who has acknowledged it:**
  - National Academies (2020) called for a uniform national framework for counting disaster deaths and illness. https://www.nationalacademies.org/news/federal-agencies-should-adopt-uniform-framework-for-quantifying-disaster-related-deaths-illness-says-new-report [SEARCH-RESULT ONLY]
  - NPR (2024-06-10) documented conflicting state, NWS and CDC counts for the same events and quoted an expert saying there is no national system. https://www.npr.org/2024/06/10/nx-s1-4842299/climate-disasters-death-tolls [SEARCH-RESULT ONLY]
  - CDC guidance says inconsistent reporting on death certificates makes reliable statistics difficult; a January 2026 fact sheet still relies on free-text annotation. https://cdc.gov/disaster-epidemiology-and-response/media/pdfs/2026/01/Death-Certification-Fact-Sheets-508.pdf [SEARCH-RESULT ONLY]
  - The JAMA authors said cities need better mortality surveillance during and after extreme events. [OPENED via the BU summary]
- **Still unresolved as of late 2026?** Yes as far as I can tell: the 2026 CDC material describes the same free-text method and I found no standing excess-mortality monitor for disasters.
- **How professionals handle it today:** Academic teams publish one-off excess-mortality estimates months later; health departments review certificates manually; NWS and states keep separate tallies.
- **Why it remains unresolved:** Fragmented certification, no mandate, data lag and small-count suppression in public mortality files, and attribution is statistically hard.
- **Can software from an outsider help?** Partly. An outsider can run consistent excess-mortality models on public provisional data, but county-week counts under 10 are suppressed in public CDC files (recalled, NOT CHECKED), which blinds the method in rural disasters such as Kerr County or western North Carolina.
- **Public data and access:** CDC WONDER provisional mortality (web query tool; suppression of small counts; lag of weeks to months) [NOT CHECKED this session]; FEMA declarations for event definition [CHECKED]; state vital-statistics files (often restricted).
- **Existing solutions found (first pass):** Per-event academic studies (Los Angeles 2025; Puerto Rico 2017); Young and Hsiang (Nature, 2024) long-run hurricane mortality [SEARCH-RESULT ONLY]; NORC work on counting disaster deaths https://www.norc.org/research/library/why-counting-disaster-deaths-is-complicated-how-norc-is-helping-get-it-right.html [SEARCH-RESULT ONLY]. No continuous public monitor found; incumbent search limited.
- **Gap hypothesis:** A standing, transparent, pre-registered excess-mortality estimate for every major declared disaster, published as data matures, does not exist.
- **Possible product angle:** Automated pipeline: each new major declaration defines place and window; a hierarchical model estimates expected deaths; results update as provisional counts fill in, with intervals and a clear "cannot estimate" for suppressed counties.
- **Who would use it:** State and county health departments, medical examiners, disaster epidemiologists, reporters on anniversary and accountability stories.
- **News hook:** "The real death toll of [event], updated monthly."
- **Biggest kill risk:** Public data granularity is too coarse where it matters; a methodologically weak number attached to a named disaster is worse than none; academic groups already publish the high-profile cases.
- **Scores (1-5):** impact 4 / gap 3 / recognition 5 / adoption 3 / sophistication 5 / feasibility 2.

### D06-09. Gaps in weather observations and forecaster staffing are hard to see from outside, and their effect on warnings is contested
- **Origin:** seed lead
- **Problem in plain terms:** After 2025 staffing cuts, some NWS offices cut or skipped weather-balloon launches and ran short-staffed. Critics tie this to missed forecasts; NWS says operations are near normal. Outsiders lack a neutral running measure of observation gaps and warning performance.
- **Concrete example:** A Washington Post analysis using the radiosonde archive estimated up to about 30 missed launches a day (around 17%) and more than half missed in South Dakota and Nebraska over one period [SEARCH-RESULT ONLY: https://www.msn.com/en-us/weather/topstories/ar-AA1Fuelo]. A July 2026 congressional letter asked NWS whether it had assessed the risk [SEARCH-RESULT ONLY: https://amo.house.gov/sites/evo-subsites/amo.house.gov/files/evo-media-document/7.30.26-amo-weather-balloon-letter.pdf]. NPR reported in May 2026 on tornado outbreaks that surprised forecasters [SEARCH-RESULT ONLY; my fetch timed out: https://www.npr.org/2026/05/06/nx-s1-5805228/tornado-outbreaks-catch-forecasters-by-surprise-after-national-weather-service-cuts].
- **Who has acknowledged it:** The sources above; a Houston TV meteorologist reported that NWS said all 92 launch offices returned to the 00 and 12 UTC schedule on 2026-11-01, after an October 31 map still showed gaps over the High Plains and Four Corners; that check was informal. https://click2houston.com/weather/2026/11/05/nws-weather-balloon-launches-frequency-and-coverage-expanded-heres-what-changed [OPENED]
- **Still unresolved as of late 2026?** Partly. Launch schedules were reported restored in November 2026; staffing and performance questions remain, and nobody outside NWS publishes a continuous record.
- **How professionals handle it today:** Broadcast meteorologists eyeball the NWS sounding map; reporters commission one-off analyses; researchers use IEM.
- **Why it remains unresolved:** NWS does not publish a launch-completeness or staffing dashboard; attribution of a missed forecast to a missing sounding is scientifically hard.
- **Can software from an outsider help?** Partly: counting observations and computing standard verification statistics is easy; causal claims about forecast skill are not.
- **Public data and access:** IEM sounding API, https://mesonet.agron.iastate.edu/json/raob.py [CHECKED: returned the 2026-12-18 00Z Omaha sounding]; IEM warning verification API [CHECKED]; NOAA IGRA archive [NOT CHECKED].
- **Existing solutions found (first pass):** IEM "Cow" already gives probability of detection, false alarm ratio and lead time for any office and period; the NWS sounding map; Washington Post one-off; meteorologist newsletters [recalled, NOT CHECKED]. No dedicated missed-launch tracker surfaced in search.
- **Gap hypothesis:** Small: a persistent launch-completeness tracker and before/after office-level verification trends in one place.
- **Possible product angle:** A weekly public scorecard of launch completeness and warning verification by office, with honest caveats about attribution.
- **Who would use it:** Science reporters, congressional science-committee staff, the NWS employees' union, broadcast meteorologists.
- **News hook:** Weaker now that NWS says launches are restored; revives if cuts recur.
- **Biggest kill risk:** Problem partly resolved; IEM covers most of it; storm-report-based verification is noisy and easy to misread.
- **Scores (1-5):** impact 4 / gap 2 / recognition 3 / adoption 4 / sophistication 3 / feasibility 5.

### D06-10. Flood-warning stream gauges are missing or being discontinued, and the public record of losses is short-lived
- **Origin:** own discovery
- **Problem in plain terms:** Flash-flood warnings for a specific river reach depend on gauges. Many priority sites have never had one, and existing gauges are dropped when local cost-share partners or staff disappear.
- **Concrete example:** After the 2025 flood, a Texas state senator who wrote the 2025 siren-funding bill described having only nine river gauges as "pretty de minimis" [SEARCH-RESULT ONLY: AP via https://www.pbs.org/newshour/nation/texas-hill-country-floods-test-new-warning-systems-after-last-years-deadly-disaster]. A 2024 USGS report, as cited by The Lever in July 2025, counted more than 1,300 federal-priority flood-warning sites without gauges for lack of funding [SEARCH-RESULT ONLY: https://jacobin.com/2025/07/texas-flood-warning-system-congress].
- **Who has acknowledged it:** USGS itself, through its Networks at Risk Mapper of threatened, discontinued and rescued monitoring sites, which covers only the past 13 months. https://www.usgs.gov/tools/networks-risk-mapper [OPENED]. A March 2026 coalition letter to appropriators said priority sites continue to be discontinued [SEARCH-RESULT ONLY: https://westernstateswater.org/wp-content/uploads/2026/04/USGS-Streamgage-Letter-FY2027_House.pdf].
- **Still unresolved as of late 2026?** Yes per the 2026 letter and the live mapper; Texas funded $50 million for sirens and gauges in 30 counties [SEARCH-RESULT ONLY].
- **How professionals handle it today:** USGS water science centers negotiate cost-shares gauge by gauge; NWS relies on radar rainfall estimates where gauges are absent; local officials learn of losses from USGS notices.
- **Why it remains unresolved:** Funding and staffing, not information.
- **Can software from an outsider help?** Partly at most. Analysis can rank where gauge loss or absence exposes the most people; it cannot install gauges.
- **Public data and access:** USGS Water Data APIs (site inventory, period of record) [NOT CHECKED this session]; Networks at Risk Mapper [OPENED page; data download not confirmed]; NWS flash flood warning polygons via IEM [CHECKED].
- **Existing solutions found (first pass):** USGS Networks at Risk Mapper (strong official incumbent, 13-month window); state gauge programs. No long-run archive of discontinued sites joined to downstream population found; search was brief.
- **Gap hypothesis:** A permanent archive of the mapper plus an exposure ranking (people and camps downstream of ungauged or lost reaches with frequent flash-flood warnings).
- **Possible product angle:** Hydrologic-network analysis joining gauge history, river network, warning frequency and population.
- **Who would use it:** State water boards, river authorities, appropriations staff, the Interstate Council on Water Policy, reporters.
- **News hook:** "The next Guadalupe: rivers that flood often, with nobody measuring them."
- **Biggest kill risk:** USGS already publishes the core information; the binding constraint is money.
- **Scores (1-5):** impact 4 / gap 2 / recognition 3 / adoption 3 / sophistication 3 / feasibility 4.

### D06-11. Local hazard mitigation plans govern grant eligibility nationwide (about 37,000 status rows in FEMA's list), but the plans themselves are not collected anywhere
- **Origin:** own discovery
- **Problem in plain terms:** Every state, tribe and local government needs a FEMA-approved hazard mitigation plan, renewed every five years, to receive mitigation grants. FEMA publishes plan status but not the documents. Anyone who wants to compare plans must find the PDFs one site at a time.
- **Concrete example:** In July 2026 a national laboratory team that wanted to study energy content in local plans had to start from the OpenFEMA status list, run an AI-assisted web scrape to find public copies, manually clean the results, and ended with 618 plans, of which it read 59; it said AI tooling could ideally review the whole inventory. PNNL-SA-220183, https://www.pnnl.gov/sites/default/files/media/file/PNNL-SA-220183_LHMP%20Preliminary%20Analysis%20Results_202607.pdf [OPENED; text extracted locally]
- **Who has acknowledged it:** PNNL (above). Vermont reported 67 municipalities with expired plans and warned of more if planning-grant delays continue [SEARCH-RESULT ONLY: Vermont Climate Council notes]. Iowa publishes a county table with statuses such as returned for revisions [SEARCH-RESULT ONLY].
- **Still unresolved as of late 2026?** Yes for the document corpus (INFERENCE from the PNNL method dated July 2026).
- **How professionals handle it today:** Planners and consultants borrow from neighboring plans they happen to find; researchers hand-code small samples; FEMA reviewers use a checklist.
- **Why it remains unresolved:** Plans are locally owned documents; FEMA's portal tracks status only; nobody is funded to collect them.
- **Can software from an outsider help?** Yes for building the corpus and analysis; the impact on safety is indirect.
- **Public data and access:** OpenFEMA HazardMitigationPlanStatuses v1: 37,222 rows, refreshed 2026-12-18; jurisdiction, plan title, approval and expiration dates, status. [CHECKED] Plan PDFs on local sites. [NOT CHECKED]
- **Existing solutions found (first pass):** PNNL's internal 618-plan inventory (not published as far as I saw); academic plan-quality scorecards [recalled, NOT CHECKED]; consulting firms' private libraries.
- **Gap hypothesis:** No open national corpus linking each status row to its plan document and to outcomes (grants won, losses avoided).
- **Possible product angle:** Corpus plus structured extraction of hazards ranked, actions listed and actions completed, joined to OpenFEMA mitigation grants (HmaSubapplications, 63,655 rows [CHECKED]) to show which planned actions were ever funded.
- **Who would use it:** Local planners, state hazard mitigation officers, plan consultants, hazards researchers, resilience nonprofits.
- **News hook:** Modest: "Towns list the same unfunded flood projects plan after plan."
- **Biggest kill risk:** Low urgency and low news value; users may not change behavior.
- **Scores (1-5):** impact 2 / gap 4 / recognition 2 / adoption 4 / sophistication 3 / feasibility 4.

## Leads checked and dropped

- **FEMA Individual Assistance denials and appeals (seed):** real problem (GAO-26-108154 found long helpline waits and survivors misreading information-request letters as denials [OPENED summary: https://www.gao.gov/products/GAO-26-108154]), but analysis is saturated: Carnegie's Disaster Dollar Database, Washington Post, Scripps and Texas Tribune have all mined the public registrant file, and FEMA rewrote its letters in 2024-25. The registrant dataset is public and rich (26.3 million rows with ineligibleReason and appliedDate [CHECKED]) but has no appeal-outcome field that I saw, and helping an individual appeal needs case documents. Dropped as saturated for analysis and not outsider-solvable for casework.
- **Wildfire evacuation-route bottlenecks (seed):** saturated. A 2026 UC Santa Barbara study published an interactive national map of exit-road availability against wildfire hazard for about 30,000 places [SEARCH-RESULT ONLY: https://news.ucsb.edu/2026/022617/six-roads-safety-new-study-finds-critical-threshold-wildfire-survival]; a UC Davis report covered 190 California cities; USA Today network did a statewide ratio analysis. Commercial evacuation modeling vendors exist [recalled, NOT CHECKED].
- **911 outages and NG911 (seed):** real (the FCC opened a docket on a January 2026 Verizon outage and adopted NG911 reliability rules in June 2026 [SEARCH-RESULT ONLY: FCC 26-39]), but I found no public outage dataset to build on; carrier outage filings are confidential as far as I recall [NOT VERIFIED]. No data, so dropped.
- **Damage assessment from imagery (seed):** crowded with funded teams; Texas A&M reported an operational drone-imagery damage system used in federally declared disasters [SEARCH-RESULT ONLY: https://arxiv.org/abs/2511.03132], and an Alaska state agency reportedly had an AI-assisted method accepted by FEMA [SEARCH-RESULT ONLY, Esri blog]. Needs imagery access and agency adoption. Saturated.
- **Volunteer coordination (seed):** not researched beyond recall that established nonprofit tooling exists; no evidence gathered of an open gap. Dropped for lack of evidence, not because it was refuted.
- **Multilingual phone alerts (own):** real and unresolved until at least 2028-06-12, the FCC compliance date for templates in 13 languages plus ASL [SEARCH-RESULT ONLY: FCC DA 26-78; NPR 2025-06-16 on the delay]. An outsider cannot inject or translate WEAs. Not software-solvable from outside.
- **FEMA workforce cuts leaving states without capabilities (seed):** strongly documented (GAO-26-108427: over 4,300 separations in FY2025, surge force of about 240 versus 600, a staffing plan proposing roughly 50% cuts, no workforce analysis [OPENED]; GAO-26-108599 [OPENED summary]). It is a staffing and policy problem; software does not substitute. Kept as context.
- **Google Person Finder as a current reunification tool (seed sub-claim):** refuted as a live option; repository archived [CHECKED].
- **"Requests and denials are not public" (seed sub-claim):** refuted. Denials and request dates are public and fresh on OpenFEMA [CHECKED]; only the pending queue lacks a persistent record.
- **Public Assistance appeals precedent search (own):** FEMA already runs a searchable appeals database and a weekly second-appeals tracker [CHECKED]; a retrieval tool over decisions would be a thin wrapper. Folded into D06-06.

## Observations

- OpenFEMA is the best public data asset in this territory: 41 datasets, no key, refreshed within days, OData filtering works. fema.gov HTML pages, by contrast, returned HTTP 403 to scripted requests, and hsdl.org did the same.
- The public-alerting problems (D06-01 and D06-02) share one pipeline and are the only candidates here that combine severe consequences, public next-day data, no permission barrier and no open incumbent that I could find. They also carry the highest defamation risk: the archive shows what went through IPAWS, not everything a county did.
- Several 2025 pain points were moving targets by late 2026: the $100,000 review rule was rescinded (April 2026), Congress mandated a reimbursement dashboard (Section 313), balloon launches were reported restored (November 2026), and CORE non-renewals were partly reversed. Anything built on "the government is not publishing X" should be checked monthly.
- Newsrooms are the main incumbents in this territory, not software companies. AP, NPR, NBC, the Washington Post and the Texas Tribune have each done the one-off version of nearly every analysis here. The durable wedge is persistence and reproducibility (a standing public record), not a first analysis.
- Problems rooted in funding, staffing or presidential discretion (FEMA workforce, declarations, gauges) are well evidenced but software changes little; I scored them down on gap or feasibility rather than leave them out.
- Search limits: about 45 web searches before the shared budget was exhausted. Not checked: commercial alert-analytics products, FEMA IPAWS internal reporting tools, Red Cross and NEFRLS current status, CDC WONDER access details, PDA report availability in 2026.

## Sources consulted

Opened (page read or request run):
- https://www.gao.gov/products/GAO-26-108599
- https://www.gao.gov/products/GAO-26-108154
- https://files.gao.gov/reports/GAO-26-108427/index.html
- https://www.gao.gov/products/gao-20-294
- https://www.mprnews.org/story/2026/07/16/trump-is-taking-longer-to-approve-disaster-aid-and-denying-democratic-states-more-frequently
- https://politifact.com/factchecks/2026/jan/28/jared-moskowitz/FEMA-disaster-declaration-backlog-Trump/
- https://www.naco.org/news/new-law-brings-long-sought-transparency-fema-disaster-reimbursements
- https://www.opb.org/article/2026/04/10/fema-is-behind-on-billions-in-disaster-payments-to-states
- https://www.nbcdfw.com/investigations/which-texas-cities-counties-cant-issue-emergency-alerts/3911722/
- https://scholarsarchive.library.albany.edu/ehc_fac_scholar/12/
- https://click2houston.com/weather/2026/11/05/nws-weather-balloon-launches-frequency-and-coverage-expanded-heres-what-changed
- https://www.bu.edu/sph/news/articles/2025/death-count-for-2025-la-county-wildfires-likely-hundreds-higher-than-official-records-show/
- https://www.usgs.gov/tools/networks-risk-mapper
- https://www.pnnl.gov/sites/default/files/media/file/PNNL-SA-220183_LHMP%20Preliminary%20Analysis%20Results_202607.pdf
- https://content.govdelivery.com/attachments/USDHSFEMA/2026/10/20/file_attachments/3823601/FEMA%20Daily%20Ops%20Briefing%2010-20-2026.pdf
- https://www.fema.gov/api/open/v1/DataSets (and the IpawsArchivedAlerts, DeclarationDenials, DisasterDeclarationsSummaries, PublicAssistance*, HazardMitigationPlanStatuses and IndividualsAndHouseholdsProgramValidRegistrations endpoints)
- https://api.weather.gov/alerts/active/count
- https://mesonet.agron.iastate.edu/api/1/cow.json and https://mesonet.agron.iastate.edu/json/raob.py
- https://api.github.com/repos/google/personfinder and GitHub repository search

Attempted but not readable (blocked, empty or timed out): https://www.hsdl.org/c/access/ ; https://www.fema.gov/disaster/how-declared/preliminary-damage-assessments/reports ; https://www.fema.gov/emergency-managers/practitioners/integrated-public-alert-warning-system/public-safety-officials/alerting-authorities ; https://www.federalregister.gov/documents/2026/07/31/2026-15600/ ; https://www.npr.org/2026/05/06/nx-s1-5805228/ ; https://www.disastercenter.com/

All other URLs in these notes are marked [SEARCH-RESULT ONLY] where they appear.
