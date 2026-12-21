# D21 sceptic: precinct and district assignment check

Date: 2026-12-21. Labels: VERIFIED (opened today), EXCERPT (seen only in a search result), INFERENCE, SPECULATION.

**Result: D21-01 is WOUNDED. It fails as a main project. A short release aimed at small Kentucky counties stands.**

## D21-01. Offline check that voters are assigned to the right precinct and districts

### Were the requests real?

Both were opened and broadly say what the scout reports. Neither asks for a free desktop tool.

- **Louisville solicitation.** The Jefferson County Clerk sought an independent audit and a repeatable automated validation process, due 14 August 2026. VERIFIED on an aggregator: https://app.govly.com/public/opportunities/16910101 . It is recent and specific, but closed, and it sought a contractor. The clerk planned to choose a vendor in late September or early October. VERIFIED: https://www.jeffersoncountyclerk.org/News-articles/Clerk-Updates-Voter-Registration-Audit-Election-Integrity-Review . I found no award notice. The original portal's robots rules bar automated reading, so I did not open it.
- **Kentucky's queue.** The state board said it has one mapping specialist and a list of counties waiting. VERIFIED, 22 July 2026: https://www.wkms.org/government-politics/2026-07-22/louisville-voters-got-wrong-ballots-kentucky-officials-say-statewide-accuracy-will-take-money . This is the strongest evidence of need. However, the clerks' association asks for maps built into the state registration system, and for money. The board also hopes to give counties their own way to do this work.
- **2022 state survey.** The wording on street ranges, hand work and rural frustration is accurate, and 29% did regular spatial audits. The scout left out that 57% said they routinely audited address assignments by some method. VERIFIED: https://nsgic.memberclicks.net/assets/docs/GEE/2022_October_StateElectionDirectorReport_final.pdf . It is general and four years old.
- **Amos and McDonald, 2018.** They recommend building the method into existing election systems. They also saw officials who had the capability fail to use it. VERIFIED: https://esra.wisc.edu/wp-content/uploads/sites/1556/2020/11/amos.pdf . That second point weakens the adoption case.

State officials also dispute that the Louisville pattern exists elsewhere in Kentucky. VERIFIED, 2 July 2026: https://www.wkms.org/government-politics/2026-07-02/jefferson-county-clerk-state-elections-officials-offer-dueling-takes-on-ballot-errors

### Who already does it

1. **Maptitude for Precinct and Election Management (Caliper).** The scout missed this. It is a Windows desktop program for county and state election offices. It opens voter files, geocodes them, adds precinct, district and ballot-style codes, and compares the results with the voter file to find errors. It also builds street index files and ballot-style layers. VERIFIED: https://www.caliper.com/precinct/precincts.htm . A first copy costs $6,000 to $10,000, with yearly maintenance at 20%. VERIFIED: https://www.caliper.com/precinct/pricing.htm . This covers most of the scout's "main project" list. I read the vendor's claims and did not test the product.
2. **Amos and McDonald replication code.** The scout had not opened this. Its readme describes free Python scripts that join geocoded voters to districts, list mismatches, drop addresses within 100 feet of a boundary, mark clusters, and check against a second geocoder. VERIFIED: https://doi.org/10.7910/DVN/Y18MK5 . The scripts are for Python 2.7 and rely on Esri geocoding, so they are not usable by a clerk. The method is nevertheless solved.
3. **North Carolina.** A 2017 state presentation describes rebuilding the weekly audit with free software (PostGIS, QGIS, Python). It includes an on-demand audit in which counties upload their own local district maps. VERIFIED: https://it.nc.gov/sboe-open-source-implementation-20171221/open . I found no published code.
4. **Blue Raster and Esri.** Georgia's cloud system lets county officials check assignments and correct mismatches; the vendor offers the service to other governments. VERIFIED: https://blueraster.com/capabilities/gis-mapping-for-election-services/

Esri's Election Management templates maintain precincts and polling places. The introduction page lists no voter-assignment check. VERIFIED: https://doc.arcgis.com/en/arcgis-solutions/latest/reference/introduction-to-election-management.htm

General mapping software such as QGIS can also do the core join for free (background knowledge, not tested today). My GitHub searches found no maintained free tool. The remaining gap is price and ease of use, not capability. INFERENCE.

### Data access checked

- **North Carolina.** Voter files and address points answer without login. The address file was refreshed today. VERIFIED: https://s3.amazonaws.com/dl.ncsbe.gov/?delimiter=/&prefix=ShapeFiles/
- **Kentucky, not checked by the scout.** The state publishes about 2.49 million 911 address points and 3,194 precinct boundaries, the latter described as current through the November 2026 election. VERIFIED: https://services3.arcgis.com/ghsX9CKghMvyYjBU/arcgis/rest/services/Ky_911_Site_Structure_Address_Points_gdb/FeatureServer and https://services3.arcgis.com/ghsX9CKghMvyYjBU/arcgis/rest/services/Ky_SBE_VTD_Boundaries_WM/FeatureServer . About 120 county labels appear after rough cleaning. I did not check completeness within counties.
- **Kentucky's voter file.** I did not check access or permitted use. An outsider therefore cannot yet show that a Kentucky assignment is wrong.

### Is it a main project?

No. The central step is a point-in-polygon join plus address cleaning. The scout ran it on eight counties in 23 seconds with a standard library. A Georgia elections director estimated a couple of hours for Louisville. The proposed extensions (street ranges, ballot styles) already exist in the commercial product. Supporting more states' file formats adds labour without adding a new result.

The harder problem is deciding whose map is right, and software cannot settle it. The October 2026 agreed order returned some voters to their former counties because the county boundaries themselves are disputed. VERIFIED: https://www.jeffersoncountyclerk.org/News-articles/Agreed-order-for-voter-reassignment

### Has the story been told?

Yes, for Louisville. The local newsroom published the finding and its method. VERIFIED: https://www.wvxu.org/local-news/2026-07-07/how-lpm-untangled-voter-assignment-errors-in-louisville . National public radio carried it (EXCERPT). A free tool is a modest follow-up. New findings elsewhere would be news, but they would need voter files and careful confirmation by each county.

### The version that stands

A free Kentucky kit, taking roughly three to six weeks (INFERENCE):

- a reference table giving the precinct that the state's own map implies for each public address point, with distance to the boundary;
- a small offline checker that compares a county's own export with that table and groups differences by street;
- a plain guide, with published false-alarm tests on North Carolina files.

It holds no voter records and calls results "differences to review", never errors. Its value lasts only until the state builds its own version or clears its queue.

### Scores for that version

| Criterion | Score | Reason |
|---|---|---|
| Impact | 3 | Wrong ballots matter, but few voters are affected, and offices must act on the list |
| Gap | 2 | A desktop product, free research code and state services cover the function; price and ease remain |
| Recognition | 3 | Local or trade press; the main story has been told |
| Adoption | 3 | Real waiting list, but no request for this tool, and office computers need a champion |
| Sophistication | 3 | Solid data engineering, with a known method |
| Feasibility | 5 | Public data, almost no running cost |

Weighted: 2.85, against the scout's 3.55.

### Cheapest decisive test

Give one North Carolina county's public voter file, address points and precinct map to free QGIS and follow a one-page guide. Time it, and compare the flagged list with the scout's script. If a newcomer gets the same list in an afternoon, publish the guide and stop. If address matching or street grouping defeats them, the small checker has a purpose.

## Search log

- WebSearch: 6 of 7, all standard. Topics: free audit tools; Esri templates; Louisville award; vendor modules; Kentucky follow-up; Blue Raster deployments.
- Firecrawl: 1 of 2, no scraping. It surfaced the Caliper product.
- GitHub: 12 of 12 (repositories and code). One replication-style repository on another topic, no maintained tool.
- Also: ArcGIS Online public search, Harvard Dataverse, Zenodo and Hacker News (nothing relevant). An OpenAlex query failed, so its silence means nothing.
- Not opened because robots rules name AI crawlers: lpm.org, npr.org, spectrumnews1.com, spectrumlocalnews.com.
- Not established: who won the Louisville contract; any 2027 bill; how many counties use the Caliper product; whether major voter-registration vendors include this check.
- Downloads: about 27 MB, no voter files.
