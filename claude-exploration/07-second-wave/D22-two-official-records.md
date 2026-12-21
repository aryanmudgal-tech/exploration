# D22: Pairs of official records that should agree and that nobody compares

Date: 2026-12-21. Labels: VERIFIED (opened today), EXCERPT (seen only in a search-engine excerpt), INFERENCE, SPECULATION.

**Result.** One solid candidate (school restraint and seclusion, state record against federal record). One small candidate (FCC tower register against the FAA obstacle file), where the two records mostly agree. The third pair tested, humped rail crossings, has the oldest written request, but a federal project reported building the answer in September 2026, so it is dropped.

## How the search was run

I listed about 25 pairs that law or practice requires two public bodies to keep. I dropped most of them against the first-wave lists or by judgement, then looked for written requests on the rest. Real files were downloaded for three pairs and the comparison was run on whole files, not samples. No personal data was used: all school data are district totals.

### D22-01. School restraint and seclusion: what districts told their state against what they told Washington

**Problem.** Physically restraining a child, or shutting a child alone in a room, can injure or kill. There is no reliable count. Districts in some states report the same events twice: every year to the state education agency, and every second year to the federal Civil Rights Data Collection (CRDC). I found nobody who publishes the two answers side by side.

**Written requests and acknowledgements.**
- Disability Rights California, the state's federally designated protection and advocacy agency, 14 August 2023. It says 735 of 993 California districts reported zero to the state in 2021-22, calls that not credible, asks the state to identify and correct underreporting, and says the state law has the same reporting requirements as the CRDC. In the text I read, it discusses past federal zeros but shows no same-year, district-by-district comparison. VERIFIED: https://www.disabilityrightsca.org/custom-page/restraint-and-seclusion-in-california-schools-findings-and-recommendations-from-the
- GAO-20-345, April 2020. It made six recommendations to the Education Department, including rules to catch implausibly low and high counts and work to find out why districts misreport. VERIFIED in a copy hosted by the Minnesota legislature: https://www.lcc.mn.gov/seclusion/11192025/GAO-Restraint-and-Seclusion-Report.pdf
- Disability Rights Washington and ACLU of Washington, "Coming Into the Light". It says as many as 60 schools failed to report in the state's then most recent collection, and discusses under- and overreporting. VERIFIED: https://ospi.k12.wa.us/sites/default/files/2023-08/restraintandisolationreport.pdf
- **Limit:** these documents ask for accurate counts and for misreporting to be found. None asks for this comparison by name. That the comparison answers them is INFERENCE.

**Status, December 2026.**
- The 2023-24 CRDC was released in August 2026. VERIFIED from a repository abstract: https://doi.org/10.26207/szn3-dp91
- National totals rose from about 105,700 students in 2021-22 to 129,700. VERIFIED through a page-summary tool: https://www.k12dive.com/news/4-takeaways-from-federal-school-civil-rights-data/873691/
- Districts that report zero must now affirm the zero to the federal system. EXCERPT. An affirmation does not reveal a conflicting state filing (INFERENCE).
- A Wisconsin Examiner article of 16 December 2026 covers that state's restraint data and says the federal release came late after staff losses. EXCERPT only; the site bars this reader. The subject is live, and somebody may be close to this story.

**Public data.** District files opened today: California (2019-20 to 2025-26, https://www.cde.ca.gov/ds/ad/filesrsd.asp), Wisconsin (2019-20 to 2024-25, https://dpi.wi.gov/sped/topics/seclusion-restraint) and Washington (2017-18 to 2024-25, https://ospi.k12.wa.us/student-success/health-safety/school-safety-center/restraint-and-isolation). The federal data came from the Urban Institute's bulk file. Join key: state and federal district identifiers, through the federal district directory.

**Test (VERIFIED computation, school year 2021-22, incidents, district totals).**

| | California | Washington | Wisconsin | All three |
|---|---|---|---|---|
| Districts joined | 990 | 310 | 354 | 1,654 |
| Dropped: federal "missing" codes | 232 | 88 | 65 | 385 |
| Compared | 758 | 222 | 289 | 1,269 |
| Zero in both | 549 | 112 | 78 | 739 |
| Any incident in either record | 209 | 110 | 211 | 530 |
| Exactly equal | 57 | 19 | 65 | 141 (27%) |
| Within 20% | 79 | 49 | 95 | 223 (42%) |
| Zero in one, not in the other | 88 | 32 | 50 | 170 (32%) |

Of those 170, 101 districts show zero to the state and a positive number in the federal file; 69 show the reverse. A large example, left out of the table because five of its schools carry federal missing codes: San Francisco Unified appears as zero, certified, in the state file, and as 69 incidents in the federal file. That shows two documents differ. It does not show which is wrong, or why.

Check on my reading of the files: I reproduce Disability Rights California's 735 of 993 exactly.

**Innocent explanations checked.**
- *Definitions.* A California Assembly analysis (22 March 2023) sets out state definitions that closely match the federal wording quoted by GAO, so California is the cleanest pair. VERIFIED: https://aedn.assembly.ca.gov/sites/aedn.assembly.ca.gov/files/AB%201466%20%28Weber%29.pdf. Washington's file includes handcuffing by police, escorts and weighted blankets, so its totals are not like for like. I did not compare Wisconsin's statutory wording.
- *Private placements.* California reports pupils in non-public schools separately. The table excludes them. Including them, 67 districts still show zero to the state and a positive federal number, and 14 still show the reverse.
- *Students counted instead of incidents.* This explains few cases: the federal number equals the state's student count in 6 of 64 unequal California pairs, 3 of 59 in Washington and 4 of 96 in Wisconsin.
- *Swapped columns.* None found.
- *Not checked:* later corrections, wrong-year filings, processing changes in the Urban copy, county-run programmes counted by a different body, and pupils placed across district lines. Redaction removed 95 Wisconsin districts.

**Existing work found.**
- Special Needs Care Network, 23 November 2026: state-level CRDC totals only. VERIFIED abstract: https://doi.org/10.5281/zenodo.24481649
- CRDC repositories on GitHub (search only, not opened), including a Bayesian model of school arrests. None is described as a state-federal comparison.
- GAO compared nothing with state files in the parts I read. National press has covered the federal zeros (NPR, 2019 and 2024, EXCERPT).
- I found no published comparison in four web searches, two repository searches, OpenAlex and DataCite. That is moderate evidence, not proof. State newsrooms and paywalled education journals were not checked one by one.

**Product and honest size.** An open district panel for every state that publishes counts, with a table showing where each state's definition differs from the federal one, a stated reason code for each mismatch, and a page a district, parent or advocate can use to ask for a correction. The three-state test took under an hour of machine work, so this is a SHORT_RELEASE of roughly 8 to 12 weeks, most of it definitions, other states and right-of-reply. It becomes a main project only if extended to other items reported twice, such as school arrests, police referrals and corporal punishment. That extension is untested.

**First users.** State protection and advocacy agencies, state education data offices, education reporters, and researchers using CRDC counts.

**Headline.** "In three states, a third of school districts with any recorded restraint or seclusion told one government zero and the other something else."

**Biggest risks.**
1. California's 2023-24 file hides small counts: 222 of 989 district totals for physical restraint are masked. The newest year therefore supports mainly zero-against-nonzero checks.
2. How many other states publish usable district files is unknown. Reports from Connecticut, Maryland and New Jersey appeared in search results and were not opened.
3. A named list could read as an accusation. Every row needs the innocent explanations beside it.

**Scores.** Impact 4 (child safety, indirect path). Gap 4 (no comparison found, though underreporting itself is well known). Recognition 3 (strong local stories; the national underreporting story has been told). Adoption 4 (named professionals already work with one side of the data). Sophistication 2 (joins and definitions). Feasibility 5. **Weighted: 3.60.**

### D22-02. Radio towers in the FCC register that have no counterpart in the FAA obstacle file

**Problem.** Tall towers are registered with the FCC. Pilots and navigation products rely on the FAA's Digital Obstacle File. A standing tower missing from that file is a hazard to low-flying helicopters and crop dusters.

**Written request.** The Air Line Pilots Association asked the FAA on 30 September 2002 to make sure all built structures with an FAA study appear in the public file. The minutes record an FAA participant saying construction notices did not always reach the charting office. VERIFIED: https://www.faa.gov/air_traffic/flight_info/aeronav/acf/media/RDs/02-02-148_FAA_Approved_Obstacles_Not_in_Public_Obstacle_Data.pdf. This is 24 years old. A January 2026 agricultural-aviation issue brief on towers exists (EXCERPT; the site bars this reader). No recent request for this comparison was found.

**Test (VERIFIED computation, whole files, December 2026).** I took 74,007 FCC registrations marked constructed, over 200 feet, with no dismantling date.

| Best match in the FAA file | Towers |
|---|---|
| Same FAA study number | 45,746 (61.8%) |
| No shared number, but an obstacle within 500 feet | 26,448 (35.7%) |
| Within 2,000 feet | 1,021 (1.4%) |
| Within 1 mile | 344 (0.5%) |
| No shared number and nothing within 1 mile | 448 (0.6%) |

A first run read the wrong FCC column and matched nothing on study number. The table is from the corrected run.

**The records largely agree, which is a useful negative result.** Of the 448, 221 are listed at 300 feet or more and 18 at 500 feet or more; 24 were built in 2026 and may be filing lag; 403 carry an FAA study number that the FAA file does not contain. Wrong FCC coordinates and unreported demolition are likely causes and were not tested. No tower has been confirmed as standing. Imagery would be needed for each.

**Existing solutions.** The FAA says it uses FCC data as a source (EXCERPT). Commercial obstacle databases exist and were not examined. Two small FCC-register tools appeared in a repository search; neither is described as making this comparison.

**Product and size.** A checked list of a few hundred sites sent to the FAA and FCC for correction. CONTRIBUTION, two to four weeks.

**First users.** FAA obstacle data staff, air-ambulance and agricultural operators. **Headline, only if imagery confirms it:** "Tall towers standing in one federal register are missing from the file pilots use." **Biggest risk:** most of the 448 turn out to be typing errors or demolished towers.

**Scores.** Impact 3, gap 3, recognition 3, adoption 3, sophistication 3, feasibility 5. **Weighted: 3.10.**

## Leads looked at and dropped

"Checked" means something was opened or run today. "Judgement" means dropped without a fresh search.

| Pair | Reason | Basis |
|---|---|---|
| Rail-crossing inventory against measured road profile (humped crossings) | NTSB asked in 1996 for profiles in the inventory (EXCERPT). A September 2026 FRA report describes a national profile database, dashboard and truck simulator built by the University of Maryland (https://rosap.ntl.bts.gov/view/dot/93753). Public access is not stated. | Checked |
| Rail-crossing inventory against stuck-vehicle collisions | Of 126 open public crossings with a hang-up style narrative since 2016, 90 have no low-clearance sign recorded, and 80 of those records were revised after the collision. The FRA dashboard already combines these fields. | Checked |
| Hospital heliports: FAA record against reality | Congress ordered an assessment (section 314). The FAA said in January 2022 that 2,614 of 2,637 hospital records had been updated within five years. | Checked |
| Single-audit reports against grant awards | First wave K15; official tracker exists | List |
| Dams, federal against state | First wave K22 | List |
| Sewage overflow and discharge permits | First wave K10 | List |
| Deaths in custody | First wave D11-08 | List |
| Excluded health providers | First wave D04-03 | List |
| Foreign-agent filings against lobbying | First wave D12-07 | List |
| Nursing-home owners | First wave D04-04 | List |
| Hazardous-waste manifests | First wave D08-03 | List |
| Workplace injuries | First wave K24 | List |
| Bridge load postings and clearances | Plausible; no request found, not tested | Judgement |
| Lead service line inventories | Several well-funded groups likely active; not verified | Judgement |
| Underground tanks | State lag would explain most differences | Judgement |
| Pipeline incidents against spill hotline calls | Different reporting thresholds | Judgement |
| Election survey against state counts | Definitions differ; easily politicised | Judgement |
| Recalled vehicles in public fleets | Completion needs per-vehicle lookups | Judgement |
| State debarment lists against the federal list | Names businesses; different legal grounds | Judgement |
| Import refusals against state recalls | No shared key | Judgement |
| Campus crime against police statistics | Known definitional differences | Judgement |
| Boating accidents | Records name individuals; weak demand | Judgement |
| Emergency shelters and evacuation zones | No stable public pair found by reasoning; not searched | Judgement |
| Drone waivers and airworthiness | Weak consequence | Judgement |

## Access limitations and rule deviations

**Refusals and limits**
- gao.gov and one railroads.dot.gov PDF returned 403. Not retried.
- The federal CRDC sites name AI crawlers in robots.txt, so they were not opened. The Urban Institute bulk file was used.
- wisconsinexaminer.com, agaviation.org and marylandpublicschools.org bar AI crawlers. Not opened beyond robots.txt.
- One California Department of Education information page returned a bot challenge. It was not worked around.
- The GovInfo demonstration key was rate-limited on both tries, and OpenAlex's free daily budget ran out, so ten late literature checks returned nothing.

**Deviations to disclose**
- I requested one page of the UNT web archive in the same command that read its robots.txt, which bars ClaudeBot. The response was deleted and the site was not used again.
- I queried Zenodo's documented API in the same command that read its robots.txt, which disallows `/api`. DataCite was used afterwards.
- For ntsb.gov, faa.gov and data.fcc.gov, page requests went out in the same command as, or in parallel with, the robots.txt read.
- For k12dive.com, robots.txt was read only after the page.

## Search log

- WebSearch: 11 of 11. Firecrawl: 4 of 4. GitHub API: about 8 calls.
- WebSearch topics: Pecos collision; FAA obstacle file; restraint data mismatch (four searches); humped crossings (two); heliports; audits on unreconciled records; 2023-24 CRDC.
- Other sources: Federal Register API, OpenAlex, DataCite, Harvard Dataverse, data.transportation.gov, and state and federal bulk files.
- Downloads: about 270 MB.
- Not searched: state newsroom archives, regulations.gov comments on the 2025-26 CRDC, and whether that collection keeps these questions.
