# K10: National sewage-overflow record

**Verdict: WOUNDED (confidence: medium).** A "national record" is not buildable from public data (about half of states publish nothing), the national map built on EPA's file already exists as an independent site, and EPA's own file is growing toward a December 2028 target; what survives is a narrower, time-limited wedge: a harmonized open dataset of the state-portal layer that EPA's file does not contain, plus a measured audit of the difference.

All checks were made on 2026-12-18 unless another date is given. Labels: VERIFIED (source opened today), INFERENCE, SPECULATION. Sources are marked [OPENED] or [SEARCH-RESULT ONLY].

## 1. The idea as tested (and the surviving wedge)

**As framed:** an open, versioned national dataset and map of sewer overflows (CSO, SSO, bypass), built from per-state ingestors on a common schema, with a "reporting gap index" per state.

**Surviving wedge:** a *state-portal layer and reporting-gap audit*. Ingest the state portals that publish event-level data but are nearly absent from EPA's ECHO file (verified today: Texas, Maryland, North Carolina, New York, Massachusetts, Connecticut; candidates: California, Indiana, Vermont, Florida, Georgia, Washington), map them to EPA's Phase 2 event schema, publish versioned files, and publish one measured comparison: events in EPA's national file against events the states themselves publish. It does not claim national coverage and it has a sunset: EPA's stated full implementation in December 2028.

## 2. Sweep for existing solutions

### (a) Government systems

| Name | URL | What it does / coverage | Last activity | Covers | Leaves open | Status |
|---|---|---|---|---|---|---|
| EPA ECHO sewer overflow and bypass event download | https://echo.epa.gov/tools/data-downloads/sewer-overflow-download-summary | National schema (event, cause, impact, receiving water, corrective action). 7,080 event rows, 24 jurisdictions, 708 permits | File modified 2026-12-17 | The official national record, in EPA's own words "in development" | TX 9 rows, NC 6, MA 21, no MD, NY, CA, FL rows | [OPENED, downloaded] |
| EPA NPDES eRule Phase 2 | https://www.epa.gov/compliance/npdes-ereporting | Mandates electronic sewer overflow event reports. Page states the deadline as 2025-12-21 with state flexibility to request more time | Page updated 2026-02-12 | The funded federal fix | Timing: see section 7 | [OPENED via WebFetch] |
| Maryland "Reported Sewer Overflows (New for 2023)" | https://opendata.maryland.gov/d/stgj-u72u | Socrata API, 3,694 rows, 2023-01-04 to 2026-12-16; older set 27,479 rows | Updated 2026-12-18 | One state, event level | No volume or coordinates in this table | [OPENED, queried] |
| Texas TCEQ SSO dataset | https://data.texas.gov/d/8kc5-95uk | Socrata API, 56,545 rows, 2010 to 2026-08-29, volume, cause, county | Data to 2026-08-29 | One state, event level | No coordinates; about 4 months lag | [OPENED, queried] |
| North Carolina DWR SSO full dataset | ArcGIS FeatureServer (owner DWR_GIS_Team, services2.arcgis.com/kCu40SDxsCGcuUWO) | 3,431 features since 2023, coordinates, volume, cause | Modified 2026-12-14 | One state | Submitter and reporter name fields present | [OPENED, queried] |
| New York DEC Sewage Pollution Right to Know | https://dec.ny.gov/environmental-protection/water/water-quality/sewage-pollution-right-to-know | 11.7 MB Excel workbook, 28 irregularly named sheets (2021 to Nov 2026), coordinates, volume text, cause | File modified 2026-12-16 | One state | Not an API; messy workbook; one sheet declares 1,029,753 rows | [OPENED, downloaded] |
| Connecticut Sewage Right-to-Know | https://portal.ct.gov/deep/municipal-wastewater/ct-sewage-right-to-know | Annual CSO and SSO event Excel files, 2022 to 2024 linked | 2024 files present | One state | Annual, not live | [OPENED page; files not downloaded] |
| Vermont ANR overflow reports | https://anrweb.vt.gov/DEC/WWInventory/SewageOverflows.aspx | Searchable HTML tables of alerts and incident reports | Live | One state | HTML only | [OPENED] |
| Indiana IDEM bypass/overflow | https://www.in.gov/idem/cleanwater/wastewater-compliance/sewer-bypassoverflow-incident-reporting | Page links a wastewater_bypass.zip | Live | One state | Zip not opened | [OPENED page] |
| California Water Boards CIWQS | https://www.waterboards.ca.gov/ciwqs/publicreports.html | Public SSO reports and a "Sanitary Sewer System Data Flat Files" page | Live | One state | GIS service answered with a bot-protection page (section 4) | [OPENED page; flat files not downloaded] |
| Florida Public Notice of Pollution | https://prodenv.dep.state.fl.us/DepPNP/ | Search form over pollution notices (all pollution, not only sewage) | Live | One state | No bulk file seen | [OPENED page] |
| Washington Ecology sewage spills list | https://ecology.wa.gov/blog/july-2026/when-sewage-spills-happen-we-have-the-data | Public list under the Sewage Spill Public Notice Law (RCW 90.48.632, .636) | Blog dated 2026-07-21 | One state | Main page returned 403 to curl | [Blog OPENED via WebFetch] |
| Tennessee TDEC data viewer | https://dataviewers.tdec.tn.gov/dataviewers/f?p=9034:34510 | SSO report viewer | n/a | One state | HTTP 403 to curl | [REFUSED] |
| Georgia EPD Sewage Spills Report | https://epd.georgia.gov/watershed-protection-branch/wastewater/sewage-spills-report | State report page; Georgia also has 1,339 rows in ECHO | Live | One state | Not examined in detail | [OPENED page] |

### (b) Commercial

| Name | URL | What it does | Covers | Status |
|---|---|---|---|---|
| National Sewer Spills | https://nationalsewerspills.com/ | Independent map and explorer of EPA ECHO sewer overflow data; search snippets say "EPA ECHO Data, Updated Weekly", "Data through Dec 8", 5,148 events across 21 states or territories in an earlier snapshot. Page carries an advertising tag (INFERENCE: commercial or lead-generation purpose). No Internet Archive captures (INFERENCE: recent launch) | The "national map of the federal file" slice of this idea | [Homepage shell OPENED once (2.9 KB, title and meta only); robots.txt disallows Anthropic and other AI agents by name, so no further requests were made; content is SEARCH-RESULT ONLY] |
| Utility-side monitoring vendors (StormSensor, Kando, Xylem, SmartCover) | not opened | Sensors and analytics sold to utilities; not a public record | None of the core job | [NOT OPENED; from memory, unverified] |
| "2026 Sewer Stress Index" (Nationwide Waste Service) | contractormag.com item | Marketing ranking of 20 cities | None | [SEARCH-RESULT ONLY] |

### (c) Open source

| Name | URL | What it does | Last push | Covers | Status |
|---|---|---|---|---|---|
| Prathmesh-S/Harmful-Algae-Bloom | github.com/Prathmesh-S/Harmful-Algae-Bloom | Student project; pushes EPA ECHO overflow data to a Google Sheet to study algal blooms | 2026-01-08 | ECHO only; handed to "next cohort" | [OPENED] |
| elementexlabs/cso-insight | github.com/elementexlabs/cso-insight | QA and modelling of Massachusetts CSO reports (16,720 rows) | 2026-11-01 | One state, analysis not a record | [OPENED] |
| cbs-news-data/combined-sewer-overflows | github.com/cbs-news-data/combined-sewer-overflows | CBS News analysis of EPA CSO outfall locations against Justice40 areas | 2025-04-20 | Outfalls, not events | [OPENED] |
| Omega0x013/cso | github.com/Omega0x013/cso | "Combined sewer overflow data aggregator" (scraper plus server); sources not stated in README | 2025-08-18 | Unknown, 0 stars | [README OPENED] |
| ChesapeakeCommons/Maryland-Sewer-Overflow; vprnet/twitter-bot-sewage | GitHub | Maryland data copy; Vermont overflow alert bot | 2015 | Dead single-state predecessors | [SEARCH-RESULT ONLY] |

GitHub code search for the dataset identifiers (`sewer_overflow_bypass_event`, `stgj-u72u`, `8kc5-95uk`, `SPRTK_Data.xlsx`, the ECHO zip name) found catalogues, hackathon entries and the student project above, and no cross-state aggregator. [OPENED]

### (d) Academic

OpenAlex (6 queries), Semantic Scholar (1, empty response), Zenodo and DataCite (1 each) returned no multi-state U.S. overflow event dataset. Hits were single-city or non-U.S. studies and reviews (for example a 2021 systematic review of sewer overflow and public health, doi 10.1016/j.envres.2021.111609). NSF award search returned engineering and control grants, none for a national record. [OPENED: API results only, papers not read]

### (e) Independent developers

| Name | URL | What it does | Status |
|---|---|---|---|
| AMEND (Archive of Massachusetts ENvironmental Data) | https://openamend.org/ | Independent open archive; CSO/SSO notification CSV, 5.2 MB, modified 2026-12-18 | [OPENED] One state |
| National Sewer Spills | see (b) | | |
| Hawaii, Richmond VA, Baltimore, Merrimack hobby repos | GitHub | Single-place trackers, 0 to 1 stars | [SEARCH-RESULT ONLY] |

### (f) Nonprofits and newsrooms

| Name | URL | Finding | Status |
|---|---|---|---|
| Associated Press, March 2026 | https://wtop.com/national/2026/03/beyond-the-potomac-river-sewage-spills-threaten-cities-with-old-infrastructure-and-little-funds/ | One-off review: about half of states do not publicly report overflows; EPA extended the reporting deadline for most states from 2025 to 2028. No methodology section or data download in the article | [OPENED via WebFetch] |
| Bayou City Waterkeeper sewage overflow mapper | https://bayoucitywaterkeeper.org/mapping-sewer-overflow-patterns-in-houston/ | Houston-only mapper, updated August 2026 | [OPENED via WebFetch] |
| Environmental Integrity Project, American Rivers, River Network | site searches | Litigation, reports and explainers on sewage; no national tracker in results | [OPENED search pages] |
| Waterkeeper Alliance, Environment America | site searches | HTTP 403 | [REFUSED] |
| PennEnvironment Philadelphia and Camden map; WBUR Massachusetts map | search results; wbur.org returned 200 | Regional | [SEARCH-RESULT ONLY / status only] |
| American Rivers "What's in Your Water?" (11-state notification-law review, undated in results) | aahealth.org copy | Old policy comparison, not data | [SEARCH-RESULT ONLY] |

### (g) Non-U.S.

| Name | URL | Finding | Status |
|---|---|---|---|
| sewagemap.co.uk; AlexLipp/sewage-map | https://www.sewagemap.co.uk/ | Real-time downstream impact map, England and Wales; repo pushed 2026-08-28, GPL-3.0 | [Status 200; repo metadata OPENED] |
| Top of the Poops | https://top-of-the-poops.org/ | England and Wales spill statistics | [Status 200] |
| Water UK storm overflow data hub | https://www.streamwaterdata.co.uk/pages/storm-overflows-data | Industry open-data hub | [Status 200] |
| Rivers Trust, Surfers Against Sewage | theriverstrust.org, sas.org.uk | HTTP 403 | [REFUSED] |
| Canada (French query) | maps-cartes.ec.gc.ca RESAEU service | Federal effluent-compliance layer, not overflow events | [SEARCH-RESULT ONLY] |
| Germany (German query) | n/a | No overflow tracker surfaced | [EMPTY] |

GitHub shows about fifteen UK spill projects pushed in 2026 alone. INFERENCE: where a mandate produces uniform open data (England's event-duration monitors), the tool space fills quickly; the U.S. gap is a data gap first and a software gap second.

## 3. Why has nobody done this?

- **No data in half the country.** VERIFIED as AP's finding; consistent with the portals probed. This is the main reason and software cannot fix it.
- **Somebody has done the easy half.** National Sewer Spills already maps the ECHO file (search-result evidence).
- **The federal fix is scheduled.** Anyone considering a multi-year effort sees EPA's 2028 date. Tested in section 7.
- **Non-comparable definitions.** States differ on thresholds, on counting reports versus events (Massachusetts reports are staged; cso-insight counts "report rows"), and on volume units (New York stores free text such as gallons per minute). VERIFIED from field samples.
- **Users are local.** INFERENCE: a riverkeeper needs one state's portal, which already exists; only national reporters, national NGOs and researchers need the roll-up.
- **Dead predecessors.** 2015 Maryland and Vermont repos; data.ny.gov CSO dataset last updated 2020-11-11; Seattle dataset ends 2017 (VERIFIED via Socrata catalog). Federal "sewage right-to-know" bills date back to the 108th Congress (H.R. 2215, SEARCH-RESULT ONLY). No dead national aggregator was found.

## 4. Data reality (what was actually opened)

| Source | HTTP | Size / records | Latest record | Format | Licence / limits |
|---|---|---|---|---|---|
| ECHO zip | 200 | 1.63 MB; 7,080 events; 5,965 reports | 2026-12-16 | CSV | No login. 6,779 rows have coordinates, 5,188 have volume |
| Maryland stgj-u72u | 200 | 3,694 rows | 2026-12-16 | Socrata JSON/CSV | Labelled "Public Domain" |
| Texas 8kc5-95uk | 200 | 56,545 rows | 2026-08-29 | Socrata | No licence stated |
| North Carolina FeatureServer | 200 | 3,431 features | 2026-12 | ArcGIS REST | No licence seen |
| New York SPRTK_Data.xlsx | 200 | 11.7 MB, 28 sheets | Nov 2026 sheet | XLSX | No licence seen |
| Massachusetts via AMEND | 200 | 5.2 MB CSV | Modified 2026-12-18 | CSV | No licence stated (also noted by cso-insight) |
| California GIS MapServer | 200 but bot-protection interstitial | n/a | n/a | n/a | Automated request not served; not worked around |
| Tennessee viewer; Washington page | 403 | n/a | n/a | n/a | Refused |
| nationalsewerspills.com | 200 shell | 2.9 KB | n/a | SPA | robots.txt disallows AI agents by name |

**Small query on real data (VERIFIED, my computation).** ECHO, current report versions with a 2025 start date: 1,818 events across 16 jurisdictions (IL 758, GA 368, PR 317, then all others under 70; TX 4). State portals for 2025: Texas 4,184 rows, Maryland 1,026, North Carolina 761, total 5,971. Three state portals alone list about 3.3 times the 2025 events in EPA's national file, and almost none of those state events are in it. Caveat: rows are reports under different state rules, not reconciled discharges.

ECHO growth (reports received per quarter): 147 in 2024Q4, 608 in 2025Q4, 956 in 2026Q2, 862 in 2026Q3; cumulative jurisdictions 17, 20, 22, 24. Volume is rising fast, but new jurisdictions are arriving at about two to four a year.

## 5. Legal, terms-of-use and ethical risks

- Government data is public; only Maryland's table carries an explicit licence. Two state sites and one GIS service refuse automated requests; those states would need records requests or manual downloads.
- Personal data: the North Carolina layer has submitter and reporter fields; a separate Maryland-area ArcGIS overflow layer (owner "MDPublisher", 5,212 features) has reporter name and phone fields; New York rows carry street addresses, some described as residential. These fields must be dropped or generalized.
- Accusation risk: all data is self-reported. Utilities and states that report diligently look worst. Any ranking must be framed as "reported events", with the reporting-bias caveat on every view.
- Misuse: property stigma around addresses; selective quoting of non-comparable state totals.

## 6. Demand reality and first five users

Evidence of the problem is strong (GAO-23-105285; AP). Evidence that a named professional wants an outsider's national roll-up was **not found**: no letter, hearing statement, issue or job ad. The AP article quotes a Baltimore waterkeeper and an NRDC attorney on the spills, not on data. This is the weakest part of the case.

Plausible first users (INFERENCE): (1) AP reporters who did the 2026 state review; (2) NRDC water attorneys; (3) Environmental Integrity Project staff working sewage cases in Pennsylvania, Virginia and Maryland (case list VERIFIED on its site); (4) American Rivers staff (Potomac named most endangered river of 2026, VERIFIED); (5) GAO analysts following up the open CSO recommendations, or public-health researchers. Today they use single-state portals, records requests, consent-decree reports and one-off scrapes. No evidence either way on willingness to rely on an unaffiliated developer's dataset.

## 7. Still unresolved in December 2026?

Yes, with a scheduled end. GAO page (status updated February 2026, OPENED via WebFetch): all three recommendations open; EPA "expects to be fully implemented by December 2028", after an earlier December 2025 target. AP: deadline extended to 2028 for most states. Federal Register API: no new eRule notice since the 2020 Phase 2 extension rule (INFERENCE: extensions are state-by-state under the 2020 rule). The date has slipped twice (2020, 2025), so 2028 is not certain, but it is a dated commitment and the ECHO file is visibly filling. This limits the useful life of the wedge to roughly two to three years unless the gap audit becomes the lasting product.

## 8. Solo feasibility and cost

ECHO plus four API-backed states (MD, TX, NC, and MA through AMEND) is a few weeks of work. New York's workbook, Connecticut's annual files, and California's flat files add format work. A credible first version with 8 to 10 jurisdictions: about 3 months at 10 to 15 hours a week. Cost: under $30 a month (static hosting, scheduled jobs). Main risks: silent schema changes in a dozen sources, non-comparable definitions, de-duplication between ECHO and state portals, and maintenance fatigue (the pattern seen in dead single-state repos).

## 9. Recognition and strongest substantiable headline

Prior coverage: AP (March 2026, national), CBS News data team (2025), regional outlets. Strongest headline supportable today: "EPA's national sewage-spill file lists 1,818 events for 2025; three state websites alone list 5,971." It extends AP's reported finding with a number, but the underlying story has already run nationally, so a regional or trade pickup is more likely than a second national piece.

## 10. Verdict and reasoning

WOUNDED. Not KILLED: no existing tool harmonizes the state portals, data for about ten states is lawfully and practically reachable, and one person can build it. Not SURVIVES: (1) the "national" claim fails on data, (2) the federal-file map already exists independently, (3) EPA's fix has a date and visible momentum, (4) no named professional demand was found, (5) the engineering is mostly collection. The wedge in section 1 avoids (1) and (2), is honest about (3), and remains exposed to (4).

## 11. Re-scored rubric (the wedge)

- impact 3: useful to reporters, national NGOs and researchers; indirect path to decisions.
- gap 3: federal file, an independent map of it, and state portals cover much; cross-state harmonization and the measured audit are uncovered.
- recognition 3: substantiable number, but AP already told the main story.
- adoption 3: no permission needed, but no documented ask.
- sophistication 2: multi-format collection, schema mapping, some de-duplication.
- feasibility 4: about 3 months, under $30 a month; ongoing scraper upkeep.

## 12. What was not checked

- The content of nationalsewerspills.com (robots.txt excludes AI agents; not rendered). Whether it already ingests state portals is unknown.
- EPA's Phase 2 implementation dashboard and per-state plans (state-by-state deadlines).
- California flat files, Indiana zip, Connecticut Excel files, Florida and Georgia data contents.
- The remaining roughly 30 states' portals one by one; the count of publishing states rests on AP's "about half".
- Bills in the 119th Congress (GovInfo query returned no usable result).
- An AOL-hosted article titled "How much sewage is spilled near you?" (404; outlet and country unknown).
- Commercial vendors were not opened.

## 13. Search log

- **WebSearch (7 of 7, none refused):** national database/map of sewage overflows all states; AP analysis "half of states"; states publishing overflow data / right-to-know laws comparison; nationwide tracker launched 2026 (extended); named NGOs multi-state analysis; "no national" database + Potomac + Congress bill; "How much sewage is spilled near you?".
- **Firecrawl (4 of 4):** multi-state dataset compiled from state data; "National Sewer Spills"; French "carte interactive déversements d'eaux usées surverses" (country CA); German "Mischwasserentlastung Karte Echtzeit offene Daten" (country DE).
- **GitHub (13):** repositories: sewage overflow; "combined sewer overflow"; "sanitary sewer overflow"; sewer spills; sewage spills; CIWQS sewer; sewer overflow ECHO national. Code: sewer_overflow_bypass_event; stgj-u72u; 8kc5-95uk; SPRTK_Data.xlsx; ECHO zip name; "sewer overflow" in one civic-data organization.
- **Hacker News (4):** sewage overflow; sewage map; combined sewer overflow; sewage spill data.
- **Scholarly (10):** OpenAlex x6; Semantic Scholar x1 (empty); Zenodo x1; DataCite x1; NSF awards x1.
- **Other APIs:** Socrata catalog x3; ArcGIS Online search x2; Federal Register x4 (two malformed); GovInfo x1 (no result); Wikipedia x1; Internet Archive x3.
- **Direct page checks:** about 45 pages or files, listed in sections 2 and 4.
