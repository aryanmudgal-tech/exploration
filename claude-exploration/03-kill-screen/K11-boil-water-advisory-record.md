# K11: National record of boil-water advisories

**Verdict: KILLED (confidence: medium).** A funded nonprofit (EPIC) already collects, standardizes and links to water-system IDs every state advisory list it could reach (14 states) inside a free, open-source national tool, a Virginia Tech lab is actively building the news-based national database, and a truly national record is not obtainable from public sources; what is left over is a thin, low-sophistication wedge.

All checks were run on 2026-12-18. Labels: VERIFIED = opened today; INFERENCE = reasoned from verified facts; SPECULATION = guess.

## 1. The idea as tested (and the surviving wedge, if any)

Tested: continuous collection of boil-water advisories (BWAs) from every state list plus news and utility posts, extraction of system, cause, dates and population, matching to SDWIS water-system IDs (PWSID), a duration and repeat-issuer view, and an open citable file.

Residual wedge (not recommended as a standalone project): an open **event-level** file (issue date, lift date, duration, cause, PWSID) for the roughly ten states whose lists are machine-readable, plus a "listed as open for more than a year" view. EPIC holds these rows but publishes only per-system summaries. The wedge exists only while EPIC chooses not to publish its event tables.

## 2. Sweep for existing solutions

### (a) Government systems

| Name | What it does | Coverage / last activity | Leaves open | Opened? |
|---|---|---|---|---|
| EPA Report to Congress, EPA 810-R-24-003 (May 2024), copy at https://in.gov/idem/cleanwater/files/dw_report_bwa_congress.pdf | One-time study of 2021 BWAs from 20 state replies (via ASDWA), state sites, Google and a news-derived list | About 4,035 BWAs found (INFERENCE from "29.5 percent (1,190)" and "58.1 percent (2,345)"); 80 percent (3,221) were main breaks, repairs or pressure loss. States "are not required to report information regarding BWAs to the EPA" | No ongoing collection described | [OPENED] PDF text. epa.gov copy [SEARCH-RESULT ONLY] |
| EPA SDWIS / ECHO | Violations, including public-notification violations | National | Not advisories; most BWAs involve no violation | Not re-opened today (report text describes it) |
| Federal Register, 2024-01-01 to today | API search "boil water advisories" | 2 documents, both FCC emergency-alert rules; 0 EPA documents | No federal reporting rule proposed | [OPENED] API |
| EPA Hazard Data Explorer https://www.epa.gov/waterutilityresponse/hazard-data-explorer | Natural-hazard risk for utilities | Not advisories | n/a | [OPENED] |
| State lists | See section 4 | About 13 states publish a list (EPIC count, Aug 2025) | 37 states publish none | 12 [OPENED] |
| EPA OIG report 19-P-0318 (25 Sep 2019) | Found some states do not track public notices | Page lists agency response and IG comment dated Dec 2020 | Current status of recommendations not established | [OPENED] landing page only |

### (b) Commercial

| Name | What it does | Coverage / last activity | Leaves open | Opened? |
|---|---|---|---|---|
| TapWaterData https://www.tapwaterdata.com/boil-water-advisory | Hourly read of 7 state lists (AK, AR, KS, ME, MO, OR, WV), live status, ZIP lookup | Live today for 5; Kansas "no successful read recorded"; Maine last read 15 Oct 2026. robots.txt disallows /api/ | No history, no download, no method | [OPENED] |
| WaterToday https://watertoday.ca (plus wtla.us, wtny.us, wtga.us, Ohio, California sites) | News site with advisory pin maps | Canada nationally; U.S. maps for five states; live today | Recent-advisory maps only, no open data | [OPENED] home pages |
| Esri "Drinking Water Advisory" solution | Template for a utility's own map | Per utility | Not an aggregate | [SEARCH-RESULT ONLY] |

No commercial nationwide aggregator or API was found (one web search, one Firecrawl search).

### (c) Open source

| Name | What it does | Last activity | Leaves open | Opened? |
|---|---|---|---|---|
| Environmental-Policy-Innovation-Center/national-dw-tool-public (MIT) | R workers per state: daily AK, AR, ME, MO, OH, WA; quarterly FL, MA, NM, OR, RI, WV; manual LA; FOIA'd TX. Diffs each pull against the last to build history; fixes PWSIDs | Created 2026-02-20, pushed 2026-10-09 | Event tables in S3 return 403; public output is a summary | [OPENED] tree, README, 3 scripts |
| Environmental-Policy-Innovation-Center/water-data-tool (MIT) | Front end; imports `national_bwn_highlevel_summary.csv` | Pushed 2026-09-22 | Same | [OPENED] docs |
| elidcook51/BoilWaterAdvisory | GDELT (2013 onward) discovery, fetch, LLM extraction, dedupe pipeline; matches the Virginia Tech abstract's first author | Created 2025-12-19, pushed 2026-11-20, at least 30 commits, no licence, no data | No released dataset | [OPENED] via API |
| eula2299/seminole-water | Address report reading Oregon and Cleveland advisory services; explicitly "not nationwide" | Pushed 2026-11-13 | Two sources | [OPENED] one file |
| CrinaGgutu/2015BWA-datalab-extraction | Coding of 2015 Nexis Uni articles | Pushed 2021-10 | Dead | API listing |
| City alert tools (NOLAnotify 2015, yyc-water 2014, Commbocc/hc-boil-water-notices 2021) | Single-city | Dead | n/a | API listing |

### (d) Academic

| Name | What it does | Date | Leaves open | Opened? |
|---|---|---|---|---|
| Cook, Marston, Cohen (Virginia Tech), "Toward a National Database of Boil Water Advisories in the United States Using Web Scraping and Large Language Models", EGU26-7185, https://doi.org/10.5194/egusphere-egu26-7185 | Exactly this idea's news half; validated against Kentucky and Canadian ground truth | Abstract 13 Mar 2026; conference 3 to 8 May 2026 | Abstract only; no dataset or paper found | [OPENED] |
| Alzahrani and Tawfik, Water 2024, https://doi.org/10.3390/w16030443 | Kentucky 2004 to 2020: 36,673 BWAs, 378 systems, 87 percent line breaks | Jan 2024 | One state | [OPENED] abstract |
| Alzahrani and Tawfik, Water 2026, https://doi.org/10.3390/w18070770 | West Virginia FY2023, 239 systems, BWA days versus utility cost | Mar 2026 | One state | [OPENED] abstract |
| Shaffer et al., ES&T 2026, https://doi.org/10.1021/acs.est.5c18579 | Texas BWNs 2010 to 2022 versus weather and bottled-water sales | Jul 2026 | One state | [OPENED] abstract |
| Univ. of Michigan Graham Institute, "Drinking Water Advisories" (2022), https://graham.umich.edu/system/files/pubs/Drinking-Water-Advisories.pdf | NewsBank scraper, Great Lakes states, 18,462 articles 2007 to 2019; reports "a roughly ten-fold undercount" against Wisconsin main-break filings; cites Reynolds (2016), 20,978 alerts 2012 to 2014 from state requests | Mar 2022 | One-off | [OPENED] |
| O'Shay et al., Health Communication 2020 | 1,040 news articles on BWAs coded | 2020 | Content analysis, not a record | [OPENED] |

Zenodo title search: 0 results. HydroShare: 0. Harvard Dataverse and Zenodo full-text returned nothing relevant in the first ten. arXiv and Semantic Scholar returned nothing (possibly throttled).

### (e) Independent developers
Covered in (c): one address-lookup project with two sources, dead city alert bots. Hacker News: one story (2022 Houston notice), no projects.

### (f) Nonprofits and journalism

| Name | What it does | Date | Leaves open | Opened? |
|---|---|---|---|---|
| **EPIC National Drinking Water Explorer** https://www.policyinnovation.org/drinking-water-explorer-tool | 44,000+ community water systems, about 30 datasets, national or state download. BWA variables per system: `total_bwn`, `date_of_first_advisory`, `date_of_last_advisory`. Methodology lists 14 states: OR, WV, NM, OH, RI, WA, MO, ME, AK, AR, FL, MA, LA, TX | v1.1 July 2026; Oct 2026 patch made BWN "filterable across states" | No event rows, no durations, no cause; summaries dated 2026-02-05 in the public task file (last modified 2026-09-25); TX static since Apr 2024, LA since Jul 2025, OH since Jul 2025 | [OPENED] page, methodology PDF, data dictionary, task file |
| EPIC blog, 25 Aug 2025, https://www.policyinnovation.org/insights/collecting-advisories-for-the-national-drinking-water-tool | "13 states report their advisories in a publicly accessible format"; 8 show lift dates; 9 give PWSID; "persistent notices lasting years"; EPIC is "reaching out to states for permission" | Aug 2025 | n/a | [OPENED] |
| Center for Accountability in Science | 2021 news-derived BWA list used by EPA | Latest post visible: "10 Biggest Tap Water Failures of 2022" | Appears dormant (INFERENCE) | [OPENED] about page |
| WWNO / Louisiana Illuminator, 13 May 2021 | Year of Louisiana notices analysed | 2021 | One state, one-off | [OPENED] title; findings from search summary |
| National Drinking Water Alliance map | News reports of tap-water exceedances | Unknown | Not an advisory list | [SEARCH-RESULT ONLY] |

### (g) Non-U.S.

| Name | What it does | Opened? |
|---|---|---|
| Canada: CNPHI Drinking Water Advisories application and ECCC indicator https://www.canada.ca/en/environment-climate-change/services/environmental-indicators/boil-water-advisories.html | Shared real-time application used by participating jurisdictions; annual indicator 2010 to 2023 (87 percent equipment and process in 2023). ECCC states the data "represent a subset (less than 50%) of the Canadian population" | [OPENED] |
| Indigenous Services Canada long-term advisories | 159 lifted as of 7 Dec 2026; the page's next figure is 39 (INFERENCE: still in effect) | [OPENED] |
| Ireland, Uisce Eireann boil-water notice pages | Single national utility publishes notices | [OPENED] landing page |
| Norway | Paper on advisories 2008 to 2019 (https://doi.org/10.2166/wh.2021.141) | [SEARCH-RESULT ONLY] |
| French search (Canada) | Surfaced the federal real-time advisory application and Quebec water atlas; no new aggregator | Firecrawl results only |
| German search | Municipal press releases only (for example Wiesbaden, Oct 2026); no national register surfaced | Firecrawl results only |

Lesson (INFERENCE): the only country with a shared national application still covers under half its population after more than a decade.

## 3. Why has nobody done this?

- **No reporting duty, and most states publish nothing.** VERIFIED (EPA report; EPIC blog).
- **People keep doing it and stopping.** Reynolds 2016, CAS 2021, Michigan 2022, EPA 2024 were all one-offs. VERIFIED.
- **News-based collection undercounts badly.** Michigan reports roughly ten-fold. VERIFIED as their statement.
- **Sources break.** Ohio's public service is gone (404 "Service not found" today; EPIC: "retired by the state"). Maine returns 403. EPIC's task file notes Arkansas "state website blocked" and Massachusetts "blocked by RSelenium". VERIFIED.
- **Counts are not comparable.** West Virginia logs one row per affected street; Missouri excludes precautionary notices; Florida lists only storm-related ones. VERIFIED (EPIC methodology; pages opened).
- **Two funded teams are now doing it.** VERIFIED above.

## 4. Data reality (what was actually opened)

| Source | Result today | Content | PWSID | History | Limits |
|---|---|---|---|---|---|
| Oregon yourwater.oregon.gov/advisories.php | 200, 1.18 MB HTML | 1,791 advisories, 2014-12-22 to 2026-12-18; 28 open, 15 open over 365 days; closed median 4 days, max 2,262 | Yes (5-digit) | Since May 2017 | robots.txt disallows `/*?*`. I fetched the parameterised URL once before reading robots.txt and did not repeat it |
| West Virginia oehsportal.wvdhhr.org/boilwater | 200, 773 KB JSON | 2,459 rows, 229 systems, issued 2025-12-19 to 2026-12-21; 347 without lift date, 116 of them older than 180 days; closed median 2 days | Yes | Rolling 12 months | No robots.txt (404) |
| Missouri data.mo.gov j2a5-itxh (Socrata) | 200 | 6 rows, latest 2026-10-26 | Yes | Current only | Crawl-delay 1; no licence field; excludes precautionary notices |
| Alaska ArcGIS BWN_DND | 200 | 69 open; 38 open over 365 days | Yes | Open only | Layer exposes staff contact fields; robots.txt 403 |
| Ohio ArcGIS DAGW_advisories_Public | 404 Service not found | Retired | n/a | n/a | Gone |
| Arkansas boilwaterorder.aspx | 200 | 32 rows, issue and lift columns | No | Recent | Name matching needed |
| New Mexico env.nm.gov | 200 | 60 rows, oldest listed 2011 | Partly, in name text | Yes | 1 robots disallow line |
| Washington active-alerts | 200 | 61 rows, oldest 2018 | No | Active only | Contact phones in table |
| Mississippi msdh.ms.gov | 200 | Current plus 5 released; one notice listed as issued 2012 | No | Minimal | Detail pages per notice |
| Massachusetts Boil_Order app | 200 | Paginated app | In pop-up | Yes | Needs a browser driver |
| Florida | 200 | Storm-related only | No | Partial | JS table |
| Maine | **403** | n/a | n/a | n/a | Refused |
| Kentucky eec.ky.gov BWA page | **403**; Drinking Water Watch 503 | n/a | n/a | n/a | Refused |
| Texas dww2.tceq.texas.gov | 522, then timeout | n/a | n/a | n/a | EPIC used a records request |
| Louisiana sdw.ldh.la.gov | 200 shell | n/a | n/a | n/a | robots.txt `Disallow: /`; EPIC reports reCAPTCHA and manual export capped at 5,000 rows |

Population share (INFERENCE, state populations from memory, approximate): states with a list readable by script today hold roughly 37 million people, about 11 percent of the country; those that also expose PWSID hold roughly 22 million, about 7 percent.

Wayback backfill test: Internet Archive has 71 daily captures of the Arkansas list (2020 to 2026), 73 of Washington, 53 of Mississippi, 6 of West Virginia. History before a collector starts is mostly unrecoverable. VERIFIED (CDX API).

Phenomenon check: West Virginia's list alone holds 2,459 rows for the last 12 months and Kentucky averaged about 2,157 a year (36,673 over 17 years), against about 4,035 nationally in EPA's 2021 compilation. INFERENCE: the federal figure is a large undercount. Caveat: West Virginia counts each affected area separately (2,053 unique system-days).

## 5. Legal, terms-of-use and ethical risks

- robots.txt: Louisiana disallows everything; Oregon disallows query-string URLs; TapWaterData disallows its API. Several states refuse scripted requests outright.
- EPIC says it is asking states for permission before showing the data; an outsider republishing event rows would be doing what the incumbent chose to clear first.
- News-based collection means bulk retrieval of copyrighted, often paywalled articles.
- Personal data: Alaska and Washington lists carry staff names, phones and emails. Do not republish.
- Accusation risk: a "repeat issuer" ranking mostly measures how diligently a state or utility reports. Open-ended rows may be unclosed records, not ongoing hazards (EPA could not determine status for 22.3 percent). Naming small systems as long-term offenders on that basis is not defensible without checking each one.
- Safety risk: residents treating an archive as current guidance. EPIC and TapWaterData both carry explicit warnings.

## 6. Demand reality and first five users

Stated need, VERIFIED: the Virginia Tech abstract (epidemiology, resilience, policy); EPIC (missing piece for judging struggling utilities); EPA's report; three 2024 to 2026 papers that each obtained one state's data directly from the state.

Plausible first users of the wedge (INFERENCE): the Virginia Tech team (multi-state ground truth), the Carnegie Mellon and King Faisal University authors, EPIC's data team, a regional water reporter. What they do today: ask the state, or use EPIC. No evidence was found of anyone asking an unaffiliated developer for this, and no issue, forum post or job ad requesting it.

## 7. Still unresolved in December 2026?

Federally, yes: no EPA rule or collection found. Practically, it is being addressed: EPIC shipped v1.0 and v1.1 in 2026 with advisory data, and the Virginia Tech pipeline was committed to as recently as 20 Nov 2026. Neither has published an event-level national file.

## 8. Solo feasibility and cost

As framed (national, with news): not realistic part-time; the hard part is a completeness problem two better-resourced teams have not solved. Wedge: ten collectors, daily snapshots, PWSID matching for three name-only states; about 3 months; under 20 dollars a month. Main risk is source breakage (of EPIC's fourteen sources, Ohio was retired and Arkansas and Massachusetts are flagged as blocked in its task file).

## 9. Recognition and the strongest substantiable headline

Prior coverage: WWNO and Louisiana Illuminator (2021); PBS NewsHour explainer and Bipartisan Policy Center post [SEARCH-RESULT ONLY; both sites returned 403 to curl].

Strongest honest headline: "EPA's only national tally found about 4,000 boil-water advisories in a year. West Virginia's own list shows more than 2,000 in the last twelve months." Trade or regional press at best; EPIC or the Virginia Tech team are better placed to land it.

## 10. Verdict and reasoning

KILLED, on two rules together.

1. **Existing maintained free tool does most of the achievable core job for the same users.** EPIC already does the collection, standardization, history-building and PWSID linkage for every state list it could reach, with open code and a national download aimed at researchers, technical-assistance providers and regulators. Its per-system count is the repeat-issuer view.
2. **The data for a national record is not practically available.** About 37 states publish no list; of the fifteen sources tried today, five were refused, unreachable, retired or closed to automated access by robots.txt; the news route undercounts roughly ten-fold by one team's own test, and a university lab is already working on it.

What remains is publishing rows EPIC already holds. That is a contribution to EPIC's MIT repository or a one-off analysis, not a six-month project. Confidence is medium because EPIC's advisory layer shows staleness and the Virginia Tech dataset is unreleased; if both stalled the gap would reopen.

## 11. Re-scored rubric (residual wedge)

- impact 3: useful to a small research and reporting niche; most advisories are precautionary.
- gap 2: collection is done by EPIC; only event-level publication is open.
- recognition 3: regional or trade story.
- adoption 2: users already go to states or EPIC; no one found asking for it.
- sophistication 2: collectors, name matching, snapshots.
- feasibility 4: wedge buildable in about 3 months at low cost; the national idea would score 1.

## 12. What was not checked

- Whether EPIC plans to release event-level tables, and how states answered its permission requests.
- Virginia Tech project funding, release date and measured recall.
- Texas Drinking Water Watch (unreachable), Kentucky, Kansas and other states' lists; the full set of 50 was not enumerated independently of EPIC.
- Current status of OIG 19-P-0318 recommendations; Congressional bills (GovInfo demo key was rate-limited).
- CDC, USGS, EWG, SimpleLab and AWWA were not opened individually; none surfaced in any search.
- UK Drinking Water Inspectorate; Norwegian and Dutch sources.
- Dataset repositories beyond title-level searches.

## 13. Search log

- **WebSearch (7 of 7, none refused):** national BWA database tracker map; Virginia Tech national database LLM; EPA and ASDWA national collection 2025 or 2026; newsroom tracker or statewide analysis; nationwide alerts API or app; EPIC Drinking Water Explorer BWN launch; multi-state BWN dataset released.
- **Firecrawl (4 of 4):** French "carte nationale avis d'ebullition ... donnees ouvertes" (CA); German "Abkochgebot ... bundesweit Datenbank" (DE); "boil water advisory map USA live nationwide tracker"; "no national database ... boil water advisories ... reporters".
- **GitHub (9 searches):** repos "boil water advisory", "boil water notice", "boil water" tracker or scraper or dataset, org:Environmental-Policy-Innovation-Center; code "boil water" in that org, "boil water advisory" scrape pwsid (0), the West Virginia portal URL, the Oregon advisories URL, the Missouri dataset ID.
- **Hacker News (2):** "boil water advisory"; "boil water notice tracker".
- **Scholarly:** OpenAlex (5 searches, 5 record lookups), Crossref (1), arXiv (1, empty), Semantic Scholar (1, empty), Zenodo (2), Harvard Dataverse (1), HydroShare (1).
- **Government APIs:** Federal Register (2), GovInfo (3, rate-limited, no result), NSF awards (2; no award for a BWA database), NIH RePORTER (1; none), data.gov (1; null response), Internet Archive CDX (6).
- **Refusals recorded:** Maine 403, Kentucky 403 and 503, Texas 522 and timeout, Ohio 404, Bipartisan Policy Center 403, WorldAtlas 403, EPIC event-level S3 objects 403, GovInfo demo-key limit.
