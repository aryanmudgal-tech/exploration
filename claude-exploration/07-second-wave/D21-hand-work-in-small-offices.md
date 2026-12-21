# D21: Work that small public offices and nonprofits visibly do by hand

Date: 2026-12-21. Labels: VERIFIED (opened today, URL given), EXCERPT (seen only in a search result), INFERENCE, SPECULATION.

**Result: one candidate, not two.** County election offices assign voters to precincts and districts largely by hand, and people inside that work have said in writing that they cannot check the result. Two other leads had strong evidence of hand work but failed on an existing builder or on access. They are first in the table of dropped leads.

## How the search was run

I listed about 25 kinds of hand work in small offices and looked for a dated document in which the office, its auditor or its association describes the work. I then looked for whoever already solves it. For the strongest lead I also ran a small test on real public files. Depth was uneven: about ten of the dropped leads got one or two queries or none, and the table says so.

### D21-01. An offline, open-source check that voters are assigned to the right precinct and districts

**Problem in plain words.** Every registered address must be tied to a precinct and to every district that covers it. Many offices still do this by editing tables of street ranges. A wrong entry gives a whole block the wrong ballot, and usually nobody notices.

**Written requests and hand work**

1. *A solicitation, August 2026.* The Jefferson County Clerk (Louisville, Kentucky) issued RFP270024, posted 3 August and due 14 August 2026. It asks for an independent audit of voter address and jurisdiction assignments and for an automated validation process that can be run repeatedly. VERIFIED on an aggregator, not the original portal: https://app.govly.com/public/opportunities/16910101
2. *The state's own bottleneck, 22 July 2026.* The Kentucky State Board of Elections said it has one mapping specialist who can do this analysis. Its assistant director said many counties want their voters geocoded and are in a queue. The county clerks' association elections chair called the matching a manual task and said a small county may be a clerk and three or four deputies. Kentucky has no rule requiring the check. VERIFIED: https://www.wkms.org/government-politics/2026-07-22/louisville-voters-got-wrong-ballots-kentucky-officials-say-statewide-accuracy-will-take-money
3. *A second, independent source, 2022.* The National States Geographic Information Council (NSGIC) surveyed state election directors. Most still used street address range files, and many offices re-created them by hand after redistricting. Directors, especially in rural states, were frustrated by the lack of mapping expertise, software and funding at local level. Of 28 responding states, 29% did regular spatial audits. (The report's text says 36%, which appears to add the 7% who do them irregularly.) VERIFIED: https://nsgic.memberclicks.net/assets/docs/GEE/2022_October_StateElectionDirectorReport_final.pdf
4. *Researchers, 2018.* Amos and McDonald found thousands of misassigned voters in Florida, recommended routine audits using several geocoding sources, and wrote that their unfunded effort was not sustainable. VERIFIED: https://esra.wisc.edu/wp-content/uploads/sites/1556/2020/11/amos.pdf

**Why it matters**

- Louisville Public Media compared the clerk's lookup tool with an independent address file and found 1,827 mismatched addresses. One state House primary was decided by five votes, and the errors kept five Democratic voters out of it. VERIFIED, 2 July 2026: https://www.wkyufm.org/2026-07-02/voters-across-louisville-may-have-gotten-the-wrong-ballots-for-years and https://www.wkms.org/government-politics/2026-07-02/jefferson-county-clerk-state-elections-officials-offer-dueling-takes-on-ballot-errors
- In Multnomah County, Oregon, about 9,000 voters received ballots missing a referendum in the 2024 primary, and another 170 ballots used outdated districts. VERIFIED: https://multco.us/file/a_review_of_address_mapping_and_district_attribution_in_multnomah_county%2C_oregon_-_report_for_the_elections_division/download
- A state report on Nashville's 2022 election found more than 3,000 voters in wrong districts and more than 430 wrong ballots cast. The same article describes the mid-2026 redrawing of congressional maps in several southern states. VERIFIED: https://www.pbs.org/newshour/politics/gop-rush-to-redraw-u-s-house-seats-creates-voter-confusion-headaches-for-election-officials

**Status in December 2026.** Partly in motion, not resolved.

- The state review of Jefferson County reported 99.595% accuracy and about 2,186 records needing examination. It said no neighbourhood was disproportionately affected, whereas the newsroom had reported clusters. The county's audit team grew from about eight to sixteen people. VERIFIED, 23 July 2026: https://www.jeffersoncountyclerk.org/News-articles/Clerk-Updates-Voter-Registration-Audit-Election-Integrity-Review
- I could not find who won the solicitation, or whether anyone did.
- Moving voters by map caused its own dispute. An agreed court order of October 2026 temporarily returned some voters to their former county. VERIFIED: https://www.jeffersoncountyclerk.org/News-articles/Agreed-order-for-voter-reassignment
- A state legislator said he would coordinate needed reforms for the 2027 session, which starts in January (source 2). I did not find a bill.

**Public data and access.** An office would run the tool on its own voter file, so public access is not a condition of use. For development, North Carolina publishes voter files, a statewide address-point file (refreshed today) and precinct and district maps, all without login. VERIFIED: https://s3.amazonaws.com/dl.ncsbe.gov/ . Access, price and permitted use in other states were not checked. Neither was the coverage of the National Address Database.

**Who already does it**

| Who | What it covers | What it leaves |
|---|---|---|
| Georgia, with Esri and Blue Raster | Geocodes nearly 8 million voters; flags mismatches to all 159 counties. VERIFIED: https://blueraster.com/stories/georgia-uses-gis-to-match-voters-with-polling-places/ | A state contract on commercial software |
| North Carolina | Weekly state audit sent to 100 counties. VERIFIED (2019 case study): https://elections.nsgic.org/wp-content/uploads/2023/07/19_06_14-North-Carolina-Case-Study-Final.pdf | In-house |
| Connecticut, TotalVote | New system; testing found about 4,700 records needing a new district. VERIFIED, 10 July 2026: https://portal.ct.gov/sots/press-releases/2026-press-releases/first-voter-registration-upgrade-in-nearly-25-years-is-already-delivering-results | A statewide system replacement |
| Kentucky | A web map for checking one address at a time (source 2) | Bulk checking of existing voters |
| Consultants (The Elections Group and Election Data Services did the Multnomah review) | One-off reviews | Cost and repeatability |
| Amos and McDonald replication files, CC0 | The method, archived as research material: https://doi.org/10.7910/DVN/Y18MK5 | Not opened (1.7 GB); not presented as a maintained tool |

About seven GitHub repository queries and one web search for tools found no maintained open-source tool. That is not an exhaustive search: Esri's free templates and vendor modules were not examined. NSGIC's site describes its project as running 2017 to 2022 and says 89% of states expect mapping to be fully integrated by 2027 (https://elections.nsgic.org/). If that happens, the gap narrows.

**Product.** A desktop program that works without an internet connection. It reads a voter-file export or street-range table, address points and district maps, and produces a ranked review list grouped by street. Each flag would show the evidence, the distance to the boundary, and whether the likelier fault is the voter record, the address point or the map. It would never change a record. Later modules could check street ranges directly and check that each ballot style contains the right contests.

**Honest size.** The basic comparison is small. A Georgia county elections director who does this himself said he could do Louisville's from the kitchen table in a couple of hours (source 2). A useful first release is perhaps six to ten weeks. It becomes a main project only if it handles several states' file formats, uncertain boundaries, street ranges and ballot styles, with published error rates. INFERENCE.

**Adoption without procurement.** The office downloads it, runs it on a copy of its file, and sends nothing out. Trust would come from published tests on North Carolina files, signed releases, readable code, and a first user such as a county that already audits by hand. County IT rules on installing software could still block it. INFERENCE.

**First users.** Clerks in small Kentucky counties waiting in the state queue; county mapping staff; county election directors who already do this privately; local newsrooms and university election labs using public files.

**Headline (only if the data support it).** "Is your street on the wrong ballot? A free tool lets any county check before election day."

**Biggest risk.** A mismatch is not proof of an error. Maps, address points and voter records can each be wrong, and the Kentucky dispute shows that "correcting" people can harm them. Results could also be misused to allege fraud or challenge voters. The tool should report street-level clusters to the office first and never publish names. A second risk is that states close the gap themselves.

**Small test (run today).** I compared active, non-confidential voters in ten North Carolina counties with the state's address points and its August 2026 precinct map.

| Measure | Result |
|---|---|
| Active voters / matched exactly to an address point | 495,342 / 482,781 (97.5%) |
| Precinct differs from map, more than 100 feet from the assigned precinct | 2,042 (0.42%) |
| Seven counties together, same measure | 350 of 419,180 (0.08%) |
| The other three counties | 0.9%, 1.9% and 5.5% |
| State House district differs, more than 100 feet (two larger counties) | 79 of 294,923 (0.03%) |
| Congressional district differs, same two counties | 43 of 294,923 (0.01%) |

It took 23 seconds for the first eight counties, using only Python's standard library. What it shows: matching is feasible, and false alarms are few where maps are good. What it does not show: that any voter got a wrong ballot. The three higher counties may simply have out-of-date or approximate precinct lines, and I did not establish the cause. North Carolina already audits weekly, so this is an easy case and says nothing about error rates elsewhere. The voter files were deleted after the test.

**Scores**

| Criterion | Score | Reason |
|---|---|---|
| Impact | 4 | Voting rights and close contests, but a small share of voters |
| Gap | 3 | Several states and vendors solve it; small counties without them do not have it |
| Recognition | 4 | Repeated national and local coverage of the errors; Louisville's story is already told |
| Adoption | 3 | Real written demand, but software on election-office computers needs a champion |
| Sophistication | 3 | Solid geospatial engineering; higher only with validated uncertainty |
| Feasibility | 4 | Public test data and no running cost; other states' formats are the work |

Weighted: 3.55.

## Leads looked at and dropped

| Lead | Evidence | Reason dropped |
|---|---|---|
| Prison release dates worked out by hand | Strong. California's inspector general (August 2024) described manual worksheets and 2,273 self-reported late-release cases for 2004 to 2022. VERIFIED: https://www.oig.ca.gov/wp-content/uploads/2024/08/Audit-of-the-California-Department-of-Corrections-and-Rehabilitations-Release-Date-Calculations.pdf . Louisiana's auditor repeated its finding on unreviewed changes for a fifth time in February 2026. VERIFIED via Prison Legal News. Tennessee, December 2026: EXCERPT only. | Recidiviz, a nonprofit, already sells this module, with each date traced to its statute. VERIFIED: https://www.recidiviz.org/platform-modules/sentencing-time-comp . No request found for an outside version for defenders or families. |
| Maternal death review: abstracting records | CDC estimates 14 to 15 hours per death, 2,832 deaths a year and 41,789 hours across 52 jurisdictions. VERIFIED, 20 May 2026: https://www.federalregister.gov/documents/2026/05/20/2026-10040/agency-forms-undergoing-paperwork-reduction-act-review | No request found. Real records are closed, so an outsider cannot validate a tool; health-department approval needed. |
| Long-term-care ombudsman paperwork | A local ombudsmen's association asked for a study of the documentation burden. VERIFIED, 31 October 2024: https://www.federalregister.gov/documents/2024/10/31/2024-25358/ | The request is for a study, not a tool. |
| Violent-death narrative coding | Papers in 2025 and 2026 test language models on it (Europe PMC titles) | Active academic field. |
| Overdose drug coding from death records | 2026 papers on language processing (titles) | Active academic field. |
| Overdose fatality review teams | Dashboard design papers, 2025 and 2026 (titles) | Being built by researchers. |
| Coroner case management | NIJ-hosted landscape study of existing systems: EXCERPT | Existing vendors; a full case system needs procurement. |
| Death-record exchange for coroners | HL7 standard project active in December 2026 (GitHub listing) | Institutional standards work. |
| Small water systems' annual consumer reports | EPA rule changes start in 2027. VERIFIED: https://www.epa.gov/ccr/consumer-confidence-report-rule-revisions | EPA already provides a free report writer. |
| Tribal historic preservation reviews | NATHPO opposes 2026 rule changes: EXCERPT | The stated complaint is consultation rights, not software. |
| Precinct results retyped from county PDFs | OpenElections issues, 2014 to 2026 (GitHub listing) | A contribution to an existing project. |
| Ballot proofing by hand | An Illinois county mailed ballots with mislabelled districts, October 2026. VERIFIED: https://www.nprillinois.org/illinois/2026-10-07/illinois-republicans-seek-attorney-generals-help-after-champaign-county-ballot-errors | Folded into D21-01 as a later module. |
| 911 address and map cleaning | Sutter County, California, found more errors in its 911 address data than in its voter roll. VERIFIED: https://elections.nsgic.org/wp-content/uploads/2023/07/Pilot_Studies_Dec2021_vfinal.pdf | A side benefit of D21-01. |
| Public defenders reviewing digital evidence | Two research papers (titles), 2022 and 2026 | Commercial tools exist (background knowledge, not checked). |
| Crime-lab error and corrective-action records | One query, nothing usable | No request found. |
| Fire departments' incident reporting change | One query, nothing usable | No request found. |
| Local health department data entry | One query, nothing usable | No specific request found. |
| Legal-aid intake and technology grants | LSC programme page opened; award list not read | Not researched enough to judge. |
| County veterans service officers | Two queries, nothing usable | No request found. |
| Guardianship account review | Not searched | First wave found court data access blocked. |
| Court interpreters, adult protective services, victim advocates | One combined web search, nothing relevant | Not researched enough to judge. |
| Probation, school districts, small-town planners, small inspectors general | Not searched | Time went to D21-01. |

## Access limitations

- Tennessee Comptroller: the December 2026 corrections audit sits behind an "I Agree" page. I did not accept it, so the audit was not read.
- Robots rules naming AI crawlers: wsmv.com, wafb.com, tennesseelookout.com. Not opened.
- Cambridge University Press: robots rules restrict AI agents. I used the authors' 2018 conference version instead.
- newsfromthestates.com returned 403. The North Carolina budget office's audit document returned 404.
- The original Louisville procurement page was not opened.
- GovInfo search returned nothing for four queries, which may be a query fault rather than an absence.

## Search log

- WebSearch: 11 of 11, all standard. Topics: wrong-district ballots; release-date audits; Louisiana; Tennessee; NSGIC; audit tools; state audit laws; small-office surveys; the Louisville audit; release-date tools; the Louisville solicitation.
- Firecrawl: 4 of 4, without scraping. Topics: sentence calculators; small-office hand work; tribal preservation offices; coroner offices.
- GitHub: about 23 calls. Also OpenAlex, Crossref, Europe PMC, Hacker News, Federal Register, GovInfo, NIH RePORTER, NSF, USAspending, Harvard Dataverse, Zenodo and ArcGIS Online search. Several OpenAlex and Hacker News queries returned little or malformed output, so their silence is weak evidence.
- Downloads: about 300 MB, nearly all North Carolina election files.
