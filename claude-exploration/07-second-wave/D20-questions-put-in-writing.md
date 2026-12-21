# D20: Questions that legislators, auditors and courts put in writing and nobody has answered

**Result.** No fully open main project was found. The best lead is Texas low-water crossings, which might become a main project if one untested step works. The clearest written question, on hospital "immediate jeopardy" citations, is now answerable from a file the agency published in 2026, but it is a short release. Humped rail crossings have the strongest paper trail, and a federal project reported building most of the answer in September 2026.

**Labels.** VERIFIED means opened on 21 December 2026 at the linked address. INFERENCE is my reasoning from verified facts. EXCERPT means I saw only a search-engine excerpt. A label at the end of a paragraph or bullet covers all of it.

## How the search was run

I read 2026 congressional committee reports (371 titles listed, seven searched in full for "no data" language), NTSB reports and testimony, state auditor follow-up pages, court-monitor leads and state planning documents. For each survivor I looked for who already does it, then ran a small test where files allowed. About 45 leads were considered.

### D20-01. Which Texas road crossings go under water, and which are missing from the official lists

**Problem.** A low-water crossing is a road that dips through a creek bed and floods often. The state's flood plan says Texas leads the nation in flood deaths, mostly in vehicles. Planners must list these crossings, and the lists are uneven.

**Written request and hand work.**
- The 2024 State Flood Plan recommends dedicated funding for safety at these crossings, prioritized by traffic counts, road type and existing risk, with support from Regions 9 to 12. Regions reported 11,395 crossings. Functionality was unknown for 98% and condition for about 99%. VERIFIED: https://www.twdb.texas.gov/flood/planning/sfp/2024/doc/SFP-2024.pdf
- The July 2025 technical guidelines tell regional groups to pick low-water crossings out of all roadway crossings by comparing road-deck height with water-surface height, and they allow LiDAR. They also let communities use discretion. VERIFIED: https://www.twdb.texas.gov/flood/planning/planningdocu/2028/doc/2025_07_31_ExhibitC_TechnicalGuidelines_2028RFP.pdf
- I found 65 public map services with this title from cities, counties and consultants. VERIFIED (ArcGIS Online search). Repeated hand compilation is an INFERENCE.
- No independent request outside Texas was found.

**Status, December 2026.** Draft regional plans are due to the state on or before 26 May 2027. VERIFIED: https://www.twdb.texas.gov/flood/planning/planningdocu/2028/doc/2026_10_19_Newsletter.pdf. A new tool would probably miss that date and could at best help the final 2028 plans (INFERENCE). I did not verify the final due date.

**Public data and access.** The state layer has 8,339 points and describes itself as the start of a statewide inventory. VERIFIED: https://feature.geographic.texas.gov/arcgis/rest/services/Basemap/Low_Water_Crossing/MapServer/0. USGS elevation, Census roads and stream maps are free.

**Existing solutions.**
- A September 2026 contest entry on GitHub joins two official Texas inventories to open road maps, estimates which buildings are cut off, and ties 20 deaths to 16 named crossings. It uses the inventories as found and says both have gaps and stale entries. VERIFIED: https://github.com/PeterTheDataScientist/bias-bounty-coverage-gap. This removes the "who is cut off" story, not the "which are missing" question.
- TX-Bridge and LAS2RAS extract bridges from LiDAR, not low-water crossings (project descriptions read today; VERIFIED as descriptions only).
- Several small flood-prediction apps exist on GitHub. VERIFIED (search listing).
- I found no national inventory and no published method that detects unlisted crossings. The search was moderate, not exhaustive.
- Consultants are already paid to do this for each region (INFERENCE).

**Product and honest size.** Screen every road and stream intersection, estimate deck height against frequent-flood height, compare with the official lists, and publish candidates with a confidence level in the state's own table format. MAIN_PROJECT only if detection works; otherwise it is a map.

**First users.** Regional flood planning groups, their engineers, and county floodplain and emergency managers.

**Headline.** "Texas counts its deadly creek crossings by hand. A public scan found the ones left off the list." This is SPECULATION until a test is run.

**Biggest risk.** Bare-earth elevation usually has bridge decks removed, so a bridge and a low crossing can look alike. Separating them probably needs raw point clouds (INFERENCE). Water height for the two-year flood is also not available everywhere (INFERENCE).

**Small test.** No detection test was run. I only counted the state layer. It holds 250 county names; 24 have two or fewer points, and the top ten hold 34% of all points. VERIFIED. This may reflect terrain as much as missing data.

**Scores.** Impact 4 (drowning deaths, regional scale). Gap 3 (lists, consultants and a recent exposure study exist). Recognition 3 (strong in Texas, unproven nationally). Adoption 3 (consultants hold the pen). Sophistication 4 (geometry plus hydrology). Feasibility 3 (statewide point clouds are heavy). Weighted: 3.35.

### D20-02. How many hospitals have been cited for immediate jeopardy, and which ones

**Problem.** Immediate jeopardy is the most serious finding a Medicare hospital inspector can make. It means patients were, or were likely to be, seriously harmed.

**Written request.** The House report on the fiscal 2027 health spending bill (House Report 119-696, July 2026) says the Medicare agency does not maintain consolidated national data on these hospital findings. It encourages the agency to track the citations and hospitals, and to publish them where practicable. VERIFIED: https://www.govinfo.gov/content/pkg/CRPT-119hrpt696/html/CRPT-119hrpt696.htm

**Second request and hand work.** A 2022 paper that abstracted 385 California cases called for standardized statewide reporting of these findings. VERIFIED (abstract, https://doi.org/10.1097/pts.0000000000000822). It concerns state licensing, so it is related rather than identical.

**Status, December 2026.** The agency's reporting site says hospital inspection texts became available on 18 March 2026, before the House report. VERIFIED: https://qcor.cms.gov/main.jsp. The full export has 18 columns and none marks immediate jeopardy, so it must be read from the text. VERIFIED: https://qcor.cms.gov/Hospital_2567_Reports

**Public data and access.** One public Excel export of about 250 MB with 284,391 rows, covering 2010 to 2026. No robots file was present. VERIFIED.

**Existing solutions.**
- A national paper analyzed 34,522 deficiencies from 2007 to 2017 and found 730 marked as immediate jeopardy. VERIFIED (abstract, https://doi.org/10.1097/pts.0000000000000588). So the count has been done once, for older years.
- HospitalInspections.org, run by health journalists, covers complaint inspections since 2011 and warns of incomplete records. VERIFIED: http://www.hospitalinspections.org/
- FacilitySignal, a GitHub project started on 25 November 2026, already ingests this export but states that it leaves out the narrative columns. VERIFIED: https://github.com/JeremyHennessy/FacilitySignal. It could add this feature quickly.
- The agency could simply add a column.

**Product and honest size.** A versioned table of every hospital inspection that asserted, ruled out or removed immediate jeopardy, with the source sentence and measured error rates. SHORT_RELEASE, a few weeks of work.

**First users.** Health reporters, patient-safety researchers, hospital compliance staff and committee staff.

**Headline.** "Congress asked how often hospitals put patients in immediate jeopardy. Here is the first public count since 2017." "First" would need a wider check.

**Biggest risk.** A wrong label harms a named hospital, and the agency may publish its own flag.

**Small test.** I read the first 125,095 rows (44% of the file, ordered by provider number, so states from Alabama to about Massachusetts and not a random sample).
- They cover 31,995 inspections; 2,168 mention the term.
- A keyword count gives Georgia 31.1% of inspections. Many Georgia reports only say a possible case was investigated, and often that none was found. A simple rule that removes such phrases gives 5.7%.
- Overall, 1,558 inspections at 923 hospitals remained.
- I read short excerpts by eye. Of 25 accepted rows outside Georgia, none looked wrong. Of 20 accepted Georgia rows, about four looked wrong. Of 25 rejected rows, about four looked like real findings.

These figures are VERIFIED as my own test output. They are not publishable counts.

**Scores.** Impact 3 (serious harm, but information only). Gap 3 (raw text is public and a one-time national count exists; no current one found). Recognition 3 (health trade press, perhaps more). Adoption 4 (usable at once). Sophistication 2 (text classification with careful checking). Feasibility 5. Weighted: 3.10.

### D20-03. Rail crossings where a long truck can get stuck

**Problem.** On a humped crossing, a low trailer can hang on the rails in front of a train.

**Written requests.**
- The NTSB report of 25 November 2026 on the Pecos, Texas collision, in which two crew members died, says agencies and carriers can reduce risk by identifying crossings with difficult vertical profiles. VERIFIED: https://www.ntsb.gov/investigations/AccidentReports/Reports/RIR2620.pdf
- In January 2024 the NTSB Chair told Congress that humped crossings remain a problem and that better crossing data is needed. VERIFIED: https://www.ntsb.gov/news/Testimony/Pages/Homendy20240118.aspx
- An August 2026 Wisconsin study reports that Florida consultants update crossing geometry on a three-year field cycle. VERIFIED: https://www.wisconsindot.gov/documents2/research/0092-25-28-final-report.pdf

**Status and existing solutions.** A September 2026 federal report describes a national database of estimated crossing profiles, a dashboard and a truck simulator, built by the University of Maryland. VERIFIED: https://rosap.ntl.bts.gov/view/dot/93753. The project page shows no public download that I could find: https://www.cattlab.umd.edu/rail-crossing/. That access is limited to partners is an INFERENCE. The profile uses only five points per crossing. Scout D22 dropped this lead for the same reason.

**Public data and access.** The federal crossing inventory and incident files, Census roads and rails, and USGS elevation are all open.

**Product and honest size.** CONTRIBUTION: an open, checked list of crossings whose measured hump disagrees with the sign field, offered to state crossing coordinators and the Maryland team.

**First users.** State crossing coordinators and heavy-haul route planners.

**Headline.** "Trucks got stuck here before. The federal record still lists no warning sign."

**Biggest risk.** The Maryland database becomes public and makes this unnecessary.

**Small test.** I sampled elevation along the road for 355 crossings: 94 whose past incident reports describe a hang-up, 129 listed with a low-clearance sign and 132 listed without one.

| Group | Sites | Median hump under an 11 m wheelbase | Share above 5 inches |
|---|---|---|---|
| Past hang-up | 94 | 0.25 m | 87% |
| Sign listed | 129 | 0.11 m | 45% |
| No sign listed | 132 | 0.15 m | 59% |

- The hump measure separated past hang-up sites from no-sign sites moderately well (AUC 0.71, or 0.70 with one-metre data only). It did not separate signed from unsigned sites (0.46).
- Of the 94 hang-up sites, 53 are listed as having no sign, 33 as having one, and 8 are blank.
- Limits: the comparison sites were drawn in clusters of 25, the narratives were matched by keyword, and 59% of no-sign sites also exceed 5 inches. The measure alone would raise many false alarms.

These figures are VERIFIED as my own test output.

**Scores.** Impact 3. Gap 2 (the core was built with federal money). Recognition 2 (secondary to the federal work). Adoption 3. Sophistication 3. Feasibility 4. Weighted: 2.55.

## Dropped leads

| Lead | Reason |
|---|---|
| Low-head dam inventory | A 2024 law already assigns a national inventory to the Army Corps |
| Child-welfare consent decrees, Maryland and Mississippi (EXCERPT) | Confidential case records |
| Jail and prison monitors, Philadelphia and Fulton County (EXCERPT) | Staffing problem, not a missing measurement |
| California audits on Native American remains | Needs physical searches of collections |
| California audit on failing water systems | Internal process timing |
| California audits on perinatal data, school cleanliness, batterer programs (titles only) | Private claims or on-site work |
| Certificate-of-need, zoning, AI prior authorization, inclusive-access textbooks, stroke units, 3D mammography, rural hospitals near bases | House reports assign them to GAO; policy studies |
| Physician fee-schedule overestimates (House Report 119-271) | GAO assigned; one-time analysis; not explored |
| Legacy admissions | Federal collection already changed |
| AI risk-framework adoption | Needs a survey; NIST assigned |
| Religious diets, wildfire smoke health, missing Indigenous women, territorial data | Needs new data collection |
| Pediatric acetaminophen label | Regulatory decision, not a data gap |
| TRICARE directory audit | GAO assigned; similar idea in the first wave |
| Defense inventories; Army Corps project lists | Internal or classified |
| Crossing storage distance; navigation-app warnings | Mostly blank field; depends on private companies |

## Access limitations

- gao.gov and railroads.dot.gov returned 403 and were not worked around. The robots files of congress.gov, vimeo.com and live5news.com restrict AI crawlers, so I relied on excerpts.
- The GovInfo search interface was over its shared limit, Overpass returned 406, and the OpenAlex daily budget was exhausted.
- The NTSB recommendation database was not queried, so the December 2026 status of older recommendations is unconfirmed.
- Only 44% of the hospital file was read.

**Slips to disclose.** One live5news.com page was fetched in the same command as its robots check; it was deleted unread. One unrelated test request to example.com carried a browser-style user agent; no data was used. One search call to the Texas planning data hub followed its robots check at once, although the file asks for a 60-second delay; it returned nothing. Some later sites were also opened before or alongside their robots check. A probe of the hospital export may have transferred the whole file and discarded it, so total traffic may have passed 300 MB, although saved downloads were about 200 MB.

## Search log

- Web searches: 11 of 11. Firecrawl searches: 4 of 4. GitHub calls: about 20 of 25.
- Free indexes: Crossref, Europe PMC, PubMed, arXiv, ArcGIS Online, Internet Archive.
- Not covered: most state legislatures, inspectors general other than by excerpt, court dockets in full, and non-US bodies.
