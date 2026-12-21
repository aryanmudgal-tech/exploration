# D19: Requests left open in tools that public-interest professionals already use

Date of work: 2026-12-21. Labels: VERIFIED (opened today, URL given), INFERENCE (reasoned from verified facts), SPECULATION, and EXCERPT (seen only in a search result, page not opened).

## Result in short

Two candidates survived out of about 30 leads.

- **D19-01** is a voter-to-district assignment auditor that county election offices run on their own records. It has written requests, documented hand work and a legislature due to take it up in January 2027. It could be a main project, but it has serious risks.
- **D19-02** is a compatibility layer for the U.S. Geological Survey (USGS) water-data service that shuts down on 22 February 2027. It is a short release only.

An honest finding about the assigned starting point: issue trackers were poor ground. Most old, popular issues were small features, internal engineering notes, or gaps the maintainers are now closing themselves. D19-01 did not come from a tracker. It came from asking which public offices run records through tools that cannot check them.

## How the search was run

I ran GitHub issue searches sorted by reactions and comments across roughly 70 organizations and repositories. They covered courts, legal aid, elections, budget, environment, public health, archives, humanitarian mapping and journalism. I read about a dozen threads through the API and then followed the strongest leads into state reports, committee minutes and public-radio reporting.

### D19-01. An auditor that finds voters assigned to the wrong precinct or district

**Problem.** Many election offices decide which ballot a voter gets from tables of street ranges typed in by hand. After redistricting, a mistyped range silently puts a street or an apartment block in the wrong district. Those voters get the wrong ballot.

**The request and the hand work**

- *Kentucky, July 2026.* State election board officials said counties are waiting in a queue for the state to map their voters, and that the board has one specialist who can do it. In the assistant director's words: "A lot of counties want us to geocode their voters." They also said they are working toward a self-service option. The clerks' association elections chair asked for mapping tied to the registration system and said small offices cannot match the resources of larger ones. VERIFIED: https://www.wkms.org/government-politics/2026-07-22/louisville-voters-got-wrong-ballots-kentucky-officials-say-statewide-accuracy-will-take-money
- *Louisville, July 2026.* A newsroom wrote its own program, compared about 450,000 public addresses with the clerk's lookup tool, and found 1,827 mismatched addresses. The clerk confirmed five voters were wrongly kept out of a state House primary decided by five votes. VERIFIED: https://www.wvxu.org/2026-07-02/voters-across-louisville-may-have-gotten-the-wrong-ballots-for-years
- *Same county, later in July.* The state review found about 2,186 records (0.405%) needing examination. The clerk's audit team grew from about eight to sixteen people, checking street ranges and boundary lines. VERIFIED: https://www.jeffersoncountyclerk.org/News-articles/Clerk-Updates-Voter-Registration-Audit-Election-Integrity-Review
- *Independent second request, Santa Clara County, California.* After a 2017 state audit recommended integrating mapping software, the registrar asked all counties by mailing list for methods of verifying district boundaries. One county replied that its import and export program was proprietary to its vendor and could not be shared. VERIFIED: https://information.auditor.ca.gov/reports/responses/2017-107/3
- *Vermont, November 2025.* A 2025 law made 24 towns audit their voter lists. Street-range errors affected 32 voters in three towns, and old data errors affected 68 voters in twelve. The state recommends repeating the audit after each redistricting. VERIFIED: https://legislature.vermont.gov/assets/Legislative-Reports/Act-70-Multi-district-Town-Audit-Report-Nov2025-2.pdf

**Status in December 2026.** Not settled.

- The Louisville clerk told a legislative committee on 18 August that his office had audited 587,000 voters and submitted a request for proposals for an outside review. The chair expects the legislature to consider the issue in the 2027 session. VERIFIED: https://apps.legislature.ky.gov/CommitteeDocuments/33/44465/St%20Gov%20Aug%2018%202026%20minutes.pdf
- An October newspaper headline says the county fixed its precinct errors before the election (EXCERPT, Courier Journal, 26 October 2026). I found no contract award.
- Kentucky already has a new state mapping system and a one-address-at-a-time lookup for clerks. An official self-service audit there is a real possibility.

**Public data and access.** The tool would run on an office's own voter file, so it needs no privileged access. For testing, North Carolina publishes county voter files, precinct shapes and state address points. VERIFIED: all three were downloaded today, the address points only in part. Other states' terms and prices were not checked.

**Existing solutions found**

- *North Carolina* runs a weekly statewide audit and an on-demand county audit on open-source components. VERIFIED: https://it.nc.gov/documents/gicc/gicc-elections20220223pdf/open. I found no public release of that code.
- *Georgia* has a commercial tool built by Blue Raster on Esri software (EXCERPT).
- *Published method:* a 2020 academic paper describes the approach and its authors recommend routine audits. VERIFIED: https://electionlab.mit.edu/articles/method-audit-assignment-registered-voters-districts-and-precincts. Replication data is on Harvard Dataverse.
- *OpenPrecincts/voterroll-geocode* on GitHub is a small geocoding service last updated in December 2022. VERIFIED through the GitHub API.
- *National survey, 2022:* 57% of the 28 responding state election directors said they routinely audit address agreement, but methods vary. VERIFIED: https://nsgic.memberclicks.net/assets/docs/GEE/2022_October_StateElectionDirectorReport_final.pdf. The project behind it describes itself as running from 2017 to 2022.
- Fifteen GitHub repository searches found no maintained open tool. This does not prove that none exists.

**Product idea and honest size.** A free program that runs offline on an ordinary office computer.

- Inputs: the voter file, address points, district shapes and, where available, the street-range table.
- Output: a short, ranked review list. Errors are grouped by street and cause, each with a map and a confidence level.
- The point-in-polygon check is easy. The hard part is false alarms. In an Arkansas pilot, nearly 14% of voters in one case looked misassigned, but the figure was closer to 5% after address-matching errors were resolved. VERIFIED: https://elections.nsgic.org/wp-content/uploads/2023/07/Pilot_Studies_March2021_final.pdf
- INFERENCE: a usable first version is two to three months of part-time work. A tested tool with several state formats, street-range checks, split precincts and a published accuracy benchmark is five to six months. It is a main project only if that second part is done.

**First users.** Clerks in small Kentucky counties waiting in the state queue; election directors in states that redrew maps; local data reporters. One Georgia county election director already teaches other counties his own checking routine (same WKMS article), so he is a plausible reviewer (INFERENCE).

**Headline.** "Your ballot may be for the wrong district. A free tool lets any county check." The Louisville story is already told. What I did not find is a multi-state measurement or a free tool.

**Biggest risks**

1. *A skilled person may not need it.* The same Georgia director said he could do Louisville's check in a couple of hours. The value lies in offices without such a person, and they are the hardest to reach.
2. *Misuse.* Lists of "wrong" voters could feed mass challenges to registrations. The tool must report addresses and streets, never eligibility, and must never change a record.
3. *Boundary disputes.* A state mapping review moved voters between Kentucky counties and ended in a lawsuit and an agreed order that temporarily reversed some changes. VERIFIED: https://www.jeffersoncountyclerk.org/News-articles/Agreed-order-for-voter-reassignment
4. *Trust.* Election offices are cautious about outside software. I have no evidence that any office would install this one.

**Small test.** I compared Granville County, North Carolina's voter file (dated 20 December 2026) with state address points and the August 2026 precinct map, using about 80 lines of code.

| Measure | Result |
|---|---|
| Active and inactive voters | 42,294 |
| Address points obtained (the server failed on the rest) | 16,000 of 28,550 |
| Voters matched to one precinct | 22,179 (52.4%) |
| Matched voters whose recorded precinct disagreed with the map | 0 |
| Matched addresses within 100 feet of a precinct line | 154 of 10,666 |

What this shows: the basic check is easy, and it raised no false alarms among matched records in a county the state already audits. What it does not show: how the method behaves on the 47.5% left unmatched, or in a county that is not audited. No misassigned voter was found. Only address, status and precinct fields were used, no names were saved, and the voter file was deleted afterwards.

**Scores.** Impact 4: voting rights and close races, but usually well under 1% of voters. Gap 3: in-house and commercial tools exist; a free tool for offices without mapping staff was not found. Recognition 4: NPR carried the Louisville story nationally (EXCERPT). Adoption 3: stated need, unproven willingness. Sophistication 3: moderate, rising if the matching is properly validated. Feasibility 4. Weighted: 3.55.

### D19-02. A drop-in replacement for the USGS water-data service that shuts down in February 2027

**Problem.** Programs that read river levels from the old USGS WaterServices address will stop working on 22 February 2027. USGS offers a new service, but its addresses and data format differ.

**The request and the hand work**

- The USGS product owner for the new service is opening GitHub issues one project at a time to warn users whose traffic was spotted. A title search returned five. VERIFIED: https://github.com/crome1394/point-forecast/issues/6 and https://github.com/ulmo-dev/ulmo/issues/224 (the second seen in search results only).
- Contributors to a National Weather Service water toolkit raised the same break in August 2025. VERIFIED: https://github.com/NOAA-OWP/hydrotools/issues/296. A replacement client was under development in May 2026.

**Status.** USGS added a 2-second delay on 16 November. It plans longer delays, redirect outages on 27 January and 15 February, and final shutdown on 22 February. VERIFIED from an Internet Archive copy of 9 October 2026: http://web.archive.org/web/20261009094331/https://waterdata.usgs.gov/blog/wdfn-waterservices-degradation/

**Public data and access.** Both services are public. The new one limits requests made without a free key, according to users in the threads above.

**Existing solutions found.** USGS publishes a migration guide and updated R and Python packages. An independent scanner, bonyohana/ws-sunset (created October 2026), lists the lines of code that will break. I found no compatibility layer that answers old-style requests with new data, in five narrow repository searches.

**Product idea and size.** A small program that accepts old-style requests and returns old-style answers from the new service, for software nobody maintains. SHORT_RELEASE: about three to five weeks, and useful only if out by late January.

**First users.** Owners of older flood displays, research scripts and hobby river apps. I found no emergency-management office asking for it.

**Headline.** "River-level tools face a February cutoff." Trade press at best.

**Biggest risk.** The window is about nine weeks. A shim could also hide a change that users should make properly, and an error in a flood display could cause harm.

**Small test.** Three requests to the old service for one gauge: one failed, two succeeded in about 4.5 seconds each. GitHub code search counted 4,936 files containing the old address and 11,248 containing the new one. These counts include copies and abandoned code.

**Scores.** Impact 3, gap 3, recognition 2, adoption 4, sophistication 2, feasibility 5. Weighted: 2.85.

## Leads looked at and dropped

"Listed" means I saw only the title, dates and counts. "Read" means I opened the thread or page.

| Lead | Source | Reason dropped |
|---|---|---|
| Free legal citator | Free Law Project (listed) | Being built now, with a benchmark and an academic partner |
| Hidden AI instructions in court PDFs | x-ray #227 (read) | A contributor took it in December 2026; maintainers want it small |
| Missing court opinions | juriscraper #929 (read) | Active work by staff |
| Court division labels, duplicate dockets | CourtListener (listed) | Internal features |
| Comparing two versions of a government PDF | EDGI web-monitoring #36 (read) | Real, open since 2017, called critical in 2019; a contribution, not a project |
| Change logs for public datasets | Harvard binoc (read) | Exists and is active; overlaps first-wave idea K26 |
| Committee membership and hearing links | Congress.gov API #51, #364 (listed) | API features for the Library of Congress |
| Bulk legal text by section | GPO trackers (listed) | Agency backlog items |
| Older results only in PDF | OpenElections Wisconsin #28 (read) | Historical backfill; low current consequence |
| Court location list checks | Suffolk LIT Lab #61 (read) | One-state script |
| Confidentiality defaults for e-filing | Suffolk LITEfile #257 (listed) | Active internal work |
| Elevator outages in transit feeds | GTFS #268 (read) | Needs a standards vote; map-to-pathways converter is a contribution |
| Energy data integration | PUDL (listed) | Maintained by a funded team |
| Discontinued federal infrastructure map layers | HIFLD Next (listed) | A maintained successor exists |
| Immigration enforcement data cleaning | Deportation Data Project (listed) | Small tasks handled by the team |
| Clinical-trial results reporting | FDAAA TrialsTracker (read) | Live; updated today |
| Hazus flood-loss tools | FEMA Hazus (listed) | Old bug reports |
| Stormwater model requests | EPA SWMM (listed) | Specialist features |
| Payer price files | CMS guide (listed) | Commercial market |
| Nonprofit tax form mapping | Nonprofit Open Data Collective (listed) | Active academic team |
| Data cleaning for field surveys | KoboToolbox #2888 (listed) | Vendor product feature, mostly non-U.S. users |
| Large file uploads, entity search | Aleph (listed) | Product features |
| Forecast delays and errors | Weather Service API (listed) | Operations problem for the agency |
| Next-generation 911 map validation | GitHub search (listed) | State toolkits exist; no request found |
| Photo and officer-roster tasks | OpenOversight (listed) | Small features |
| Archives and email preservation | ArchivesSpace, ePADD (listed) | Bugs and features |
| CDC pipelines | CDCgov (listed) | Internal engineering |
| Address coverage | OpenAddresses (listed) | Steady volunteer work |

## Access limitations and rule lapses

- **Rule lapse:** I fetched one WLKY news page before seeing that its robots file names AI crawlers and reserves text-mining rights. I have not used its content.
- **Rule lapse:** robots files for the Vermont legislature and the NSGIC document host ask for delays of 30 and 10 seconds. My single document request to each followed sooner than that.
- Louisville Public Media, NPR, NCSL, Courier Journal, Yahoo, Fox 5 Atlanta and Valley News Live name AI crawlers, so I did not open them. The Louisville reporting was read on partner stations whose robots files allow all.
- waterdata.usgs.gov returned 403, so I used an Internet Archive copy. The new USGS service bars crawlers from its data paths, so I did not test it.
- Ohio's Secretary of State site returned 403 with a maintenance page. News From The States and Courthouse News showed bot challenges. None was worked around.
- The North Carolina address server returned repeated errors, which is why the test is partial.
- OpenAlex returned no usable results for the election queries.
- The Utah election-mapping slides did not download.

## Search log

- GitHub: 19 calls, several of them bundling many searches in one request.
- Web search: 10 calls. Firecrawl search: 2 calls.
- Also used: Crossref, Harvard Dataverse, Hacker News, Internet Archive, and direct reads of public pages and PDFs.
- Not searched: DHIS2 and ODK user forums, state open-source offices, MuckRock's data request lists, other states' voter-file terms, and vendor price lists.
