# K22: National dam risk screening: satellite deformation and downstream hazard creep

**Verdict: WOUNDED (confidence: medium).** The satellite-deformation half should not be built by a solo non-geodesist (free per-point OPERA time series already exist in a NASA/ASF portal, two academic groups are ahead, an independent kill-test on the same data came back negative, and a named dam owner has already disputed an expert group's finding); what survives is the hazard-creep half, narrowed to a triage list of non-high-hazard dams ranked by downstream development, validated against the roughly 600 hazard-class upgrades visible in the public inventory.

All checks were made on 2026-12-18 unless another date is given. Labels: VERIFIED (source opened today), INFERENCE, SPECULATION. Sources are marked [OPENED] or [SEARCH-RESULT ONLY].

## 1. The idea as tested (and the surviving wedge)

**As framed:** join NASA OPERA DISP-S1 displacement time series to the National Inventory of Dams (NID) and publish per-dam deformation indicators plus a "moving and not recently inspected" worklist; separately, run simplified breach routing for about 75,000 non-high-hazard dams and count structures in the path.

**Surviving wedge ("hazard-creep triage list"):** for dams classed Low or Significant, compute structures and night-time population in a simplified downstream corridor (public elevation data plus the USACE National Structure Inventory), and the growth of developed land there over time (Annual NLCD). Publish a per-state ranked list worded as "candidates for a hazard-classification review run", not as "misclassified". Validate by backtest: do dams that states actually upgraded between archived NID snapshots rank near the top? No satellite deformation claims about named dams.

## 2. Sweep for existing solutions

### (a) Government systems

| Name | URL | What it does / coverage | Last activity | Covers | Leaves open | Status |
|---|---|---|---|---|---|---|
| ASF DAAC Displacement Portal (NASA) | https://displacement.asf.alaska.edu/ ; docs https://docs.asf.alaska.edu/vertex/displacement/ | Click any point in the OPERA footprint, get a "local displacement" time series (signals under 30 km wavelength), linear fit, CSV export; velocity base layer; ascending and descending | Live; underlying collection updated this week | The per-dam lookup: any engineer can click a dam today, free | No join to NID, no ranking, no dam-specific quality flags | [Docs OPENED via WebFetch; portal shell OPENED, HTTP 200] |
| NASA OPERA DISP-S1 (validated, v1) | CMR collection C3294057315-ASF | 30 m posting, HDF5/NetCDF, from 2016-07-01; 235,705 granules (CMR-Hits header) | Newest granule seen at a North Carolina point: 2026-11-07 to 2026-11-19, produced 2026-11-27 | The raw ingredient | Everything dam-specific | [CMR API OPENED] |
| FEMA DSS-WISE Lite (Univ. of Mississippi NCCHE) | https://dsswiseweb.ncche.olemiss.edu/ | Automated 2D dam-break flood modelling; page says free, 24/7, for "FEMA, state dam safety offices, and stakeholder federal and state agencies"; access by request | Live (HTTP 200) | The official per-dam tool for hazard classification work | Not open to the public; run dam by dam, so it does not triage 70,000 dams | [OPENED] |
| USACE NID | https://nid.sec.usace.army.mil/ | 92,675 rows, 85 columns; hazard class, condition, EAP, inspection date; inundation maps flagged for 1,533 dams only | File header "Data Last Updated: 2026-12-17" | Inventory and labels | No downstream exposure metric; no date of last hazard-class review | [OPENED, downloaded] |
| USACE National Structure Inventory API | https://nsi.sec.usace.army.mil/nsiapi/structures | Point structures with occupancy, population, block-group median year built | Live | Exposure data for the wedge | n/a | [OPENED, queried] |
| South Carolina statewide low-hazard assessment (2017) | des.sc.gov "State of the Dams" 2025 | Search summary says a one-time statewide assessment of low-hazard dams in 2017, with periodic re-evaluation for new downstream hazards | 2025 report | Shows states do this job themselves, occasionally | One state, one time | [SEARCH-RESULT ONLY; PDF exceeded fetch size limit] |
| Japan NILIM/MLIT manual for SAR displacement measurement of rockfill dams | https://www.nilim.go.jp/lab/bcg/siryou/tnn/tnn1233.htm | Government methodology (draft manual) for L-band SAR measurement of rockfill dam bodies and reservoir slopes | Technical Note 1233 | Official per-dam method, not a national public screening | n/a (non-US) | [Page HTTP 200; content from Japanese search snippet] |

No federal mandate, rule or dated funding for a national dam deformation screening or hazard-creep screening was found: Federal Register full-text search returned 0 documents for "dam safety" + InSAR and 0 for "hazard creep" (VERIFIED, API).

### (b) Commercial

| Name | URL | What it does | Covers | Status |
|---|---|---|---|---|
| TRE Altamira | https://site.tre-altamira.com/ | Asset-level InSAR monitoring, historical analysis, corner reflectors, TREmaps platform; homepage does not name dams | Paid per-asset version of the deformation half | [OPENED via WebFetch] |
| SkyGeo | https://www.skygeo.com/ | InSAR for civil assets, tailings and pit walls; no dam customers named on homepage | Same | [OPENED via WebFetch] |
| Stantec (consultant practice) | https://damsafety.org/reference/use-insar-support-dam-health-monitoring-programs | ASDSO Dam Safety 2022 paper: free Sentinel-1 used as a supplement to existing monitoring at multiple dams | Shows consultants already sell this to owners | [Abstract OPENED; full paper members-only] |
| Rezatec, ASTERRA, Sixense | homepages HTTP 200 | Dam and water-asset monitoring products (from memory; Rezatec whitepaper URL returned 404) | Unverified | [Homepages reachable; content NOT OPENED] |
| CATALYST | https://catalyst.earth/ | n/a | n/a | [REFUSED, HTTP 403] |

### (c) Open source

| Name | URL | What it does | Last activity | Status |
|---|---|---|---|---|
| zachdissington/insar-accountability-killtests | https://github.com/zachdissington/insar-accountability-killtests | Published negative results on this exact pattern (free InSAR versus official safety record). Tailings: free pipeline measured -4 to -16 mm at a crest where the literature reports -39 mm; an early "match" was a false positive 850 m off the dam. Levees with OPERA DISP-S1: levee median -16.5 mm/yr versus regional -16.3 mm/yr, p = 0.66; README says a 30 m pixel cannot isolate a narrow levee | 2026-06-29 | [README OPENED] |
| neric-joel/strainwatch | https://github.com/neric-joel/strainwatch | Ranks roads, rail, pipelines and canals by differential subsidence from OPERA DISP-S1; GNSS checks; hackathon project | 2026-11-15 | [README OPENED] |
| opera-adt/disp-s1, opera-adt/bowser, mgovorcin/disp-xr | GitHub | Official workflow, InSAR browsing tool, xarray tools | Dec 2026 | [Repo metadata OPENED] |
| kalchikee/dam-failure-explorer | https://github.com/kalchikee/dam-failure-explorer | Map of 16,805 high-hazard dams with a composite score and a Froehlich-equation reach estimate ("1 mile per 1,000 m3/s") | 2026-03-15 | [README OPENED] |
| GreatTombProductions/dam-safety, dmoul/us-dams, jsta/dams | GitHub | NID lookups and analyses | 2026 | [SEARCH-RESULT ONLY] |
| manojkgme/nisar-dam-insar | GitHub | NISAR L-band dam pipeline manual | 2026-11-29 | [README OPENED] |

### (d) Academic

| Name | URL | What it does | Status |
|---|---|---|---|
| Virginia Tech (Khorrami, Shirzaei), AGU abstract IN42C-06, presented 2025-12-18 | https://news.agu.org/press-release/exposing-the-most-dangerous-dams-in-the-us/ | Sentinel-1 InSAR on hydropower dams 50 ft or taller, overlaid with Census and FEMA data; states intent to build a public interactive national map. WHRO (2026-02-02) reports 41 dams and that the final analysis was expected "within the next few months" | [OPENED]. No journal paper found in Crossref and no map found as of today (two web searches, three Crossref queries) |
| Singh et al., "Portfolio-scale InSAR screening of North American dam failures using NASA OPERA DISP-S1" (SSRN preprint, 2026) | https://doi.org/10.2139/ssrn.7072901 | Automated OPERA workflow on 10 failures; abstract reports detection in 8 of 10, an optimal buffer of 200 to 300 m, and proposes extension to the NID | [Abstract OPENED via Crossref] |
| Shirzaei, "Validating and Comparing Open InSAR Vertical Land Motion Products" (EarthArXiv, 2026-10-09) | https://doi.org/10.31223/x58n6q | Reports that one widely cited open product agrees with GNSS at R2 = 0.3 versus 0.87 for a reprocessing; disputes among expert groups | [Abstract OPENED] |
| Verma et al. 2025, six California dams | https://doi.org/10.22541/essoar.176555977.71582215/v1 | Seasonal dam deformation tied to reservoir level and rainfall | [Abstract OPENED] |
| Kravits et al. 2021, "Screening Tool for Dam Hazard Potential Classification Using Machine Learning" (J. Water Resour. Plann. Manage.) | https://doi.org/10.1061/(ASCE)WR.1943-5452.0001414 | Geospatial and ML screening of hazard class | [Metadata only; open PDF returned 403] |
| I-GUIDE "population vulnerable to dam failure" | https://github.com/I-GUIDE/population_vulnerable_to_dam_failure | Social vulnerability in NID inundation maps for 345 dams | [README OPENED; last push 2023-09] |
| Song et al. 2021 (Water) | https://doi.org/10.3390/w13081066 | NID-based national hazard and EAP statistics | [Abstract OPENED] |

### (e) Independent developers
Covered in (c): one published negative result, several NID map dashboards, one differential-subsidence ranker for linear assets. None publishes per-dam deformation flags or a development-growth ranking. Impakter article (2026-09-14) by the founder of a ZIP-code records site states that no national total of people downstream of high-hazard dams exists. [OPENED]

### (f) Nonprofits and journalism

| Name | URL | Finding | Status |
|---|---|---|---|
| ASDSO Roadmap | https://damsafety.org/Roadmap | States that hazard creep "continues to worry regulators"; about 173 dams per inspector. The page text contains no occurrence of "satellite", "InSAR" or "remote sens" | [OPENED, text searched] |
| ASDSO "Dam Failures and Lessons Learned" | https://damfailures.org/lessons-learned/the-hazard-classification-of-a-dam-can-change-over-time-hazard-creep | Says regulators are forced to address hazard creep "reactively"; illustrates with aerial photo pairs; names no screening tool | [OPENED] |
| Washington Post (2025-12-30), via Newser summary (2026-01-02) | https://www.newser.com/story/381309/satellites-reveal-sinking-high-risk-dams-across-us.html | ASDSO president called InSAR "absolutely helpful as a first tool"; the owner of one named dam disputed the satellite finding (section 5) | [Newser OPENED; Post article not opened] |
| The Nevada Independent (Dec 2026) | https://thenevadaindependent.com/article/oh-dam-a-federal-database-overstated-problems-with-nevadas-dams-heres-how-we-found-out | Reports that 60 of 152 Nevada high-hazard dams carried wrong condition ratings in the NID after a state spreadsheet error | [OPENED] |
| Stanford NPDP | https://npdp.stanford.edu/ | Incident and failure databases; no screening product | [OPENED] |
| Associated Press dam investigations (2019, 2022) | n/a | Remembered, not verified today | [NOT OPENED] |

### (g) Non-US

| Name | URL | Finding | Status |
|---|---|---|---|
| European Ground Motion Service | https://egms.land.copernicus.eu/ | Free continental InSAR explorer; releases 2020-2024 and 2020-2025; time-series plot and CSV export; archive download needs EU Login. Equivalent of the ASF portal, not dam-specific | [OPENED] |
| ReMoDams (Spain, Univ. of Jaen) | https://doi.org/10.1109/igarss47720.2021.9553375 ; https://doi.org/10.4995/jisdm2022.2022.13883 | Research project monitoring embankment dams with satellite InSAR, case-study based | [Crossref metadata] |
| Japan NILIM manual | see (a) | Government method, L-band, per dam | [SEARCH-RESULT plus page status] |
| Italy | ANSA 2018 item on radar satellites for dams; ISPRA IdroGEO platform | No national per-dam public product seen in Italian search | [SEARCH-RESULT ONLY] |

Non-English searches run: Japanese and Italian (Firecrawl).

## 3. Why has nobody done this?

- **Deformation half: people have tried, and it is hard.** VERIFIED: a university geodesy group presented 41 dams in December 2025 and, a year later, no paper or map could be found. VERIFIED: an independent developer ran the same "free InSAR versus official record" idea on levees with OPERA and published an inconclusive result, and a tailings no-go. INFERENCE: the limiting factor is measurement validity on small vegetated embankments, not software.
- **Geometry.** VERIFIED from today's NID file: of 2,774 high-hazard dams rated Poor or Unsatisfactory, 2,352 (85%) are earth dams; median length 180 m (41% under 150 m, that is five 30 m pixels); median height 9.1 m. INFERENCE: a 9 m embankment is roughly one to two pixels wide, mostly grass-covered. The OPERA cal/val dashboard README states the validation criterion as 68.3% of pairs under 5 mm/yr over 0.1 to 50 km, which is the same order as the settlement rates reported in press coverage (about 8 mm/yr at one dam).
- **Hazard-creep half: split authority and a gated official tool.** VERIFIED: ASDSO says regulators lack zoning control and act reactively; DSS-WISE Lite is limited to agencies. INFERENCE: officials can model any one dam for free, so the unmet need is triage across thousands, which is a narrower gap than the notes assumed.
- **Security habit.** SPECULATION: reluctance to publish consequence estimates for critical infrastructure; USACE now publishes inundation maps for 1,533 dams in the NID, so the norm has moved.

## 4. Data reality (what was actually opened)

| Source | Result |
|---|---|
| NID CSV https://nid.sec.usace.army.mil/api/nation/csv | HTTP 200, 69,761,849 bytes, 92,675 rows, 85 columns, header date 2026-12-17, no login; robots.txt 404. Contains "Owner Names" (47% of the poor or unsatisfactory high-hazard dams are privately owned) |
| NID archived copy (Internet Archive, 2024-04-20) | HTTP 200, 66.9 MB, header date 2024-04-17. CDX lists snapshots for 2024-04, 2024-08, 2026-01, 2026-08, 2026-09 |
| OPERA DISP-S1 via CMR | 235,705 granules; about 390 to 410 MB each; 295, 289 and 846 granules intersect three test points in NC, GA and MS. Download needs a free Earthdata login (not created). A HEAD request answered 303 to a signed link; no download attempted. INFERENCE: the full archive is on the order of 90 TB, so any national run needs in-cloud partial reads |
| NSI API | HTTP 200, GeoJSON, no key; a 1 km box returned 396 structures (354 KB) with occupancy, population and block-group median year built |
| JPL OPERA product page; earthdata.nasa.gov news page; congress.gov CRS page; GAO highlights PDF; CU Scholar PDF | HTTP 403 to automated requests (access limitation recorded; not worked around) |
| OpenAlex | Refused: shared free daily budget exhausted |

**Small real-data checks (scripts under the scratch work folder, not in the repository):**

1. *Hazard-class changes are visible in public files.* Comparing the 2024-04-17 and 2026-12-17 NID files by NID ID (88,073 dams in both): 598 upgrades (276 Significant to High, 138 Low to High, 184 Low to Significant) and 275 downgrades (139 Significant to Low, 94 High to Significant, 42 High to Low). Top states for upgrades: Washington 92, North Carolina 71, Texas 53, Nebraska 49. The files do not say why a class changed; INFERENCE: causes include downstream development, re-study and data correction.
2. *Development near low-hazard dams is measurable.* Random sample of 30 low-hazard dams (10 each in Wake NC, Collin TX, Gwinnett GA): median 259 structures within a box of about 2.2 by 1.8 km around the dam; 20 of 30 had 100 or more; for 22 of 30, most residential structures sit in block groups with median year built 2000 or later. This is a proximity proxy, not a flood path, and proves only that the signal and the data exist.
3. *Inspection recency.* 3,476 high-hazard dams list a last inspection in 2020 or earlier and 1,380 have no date.

## 5. Legal, terms-of-use and ethical risks

- **Disputed findings about named dams.** VERIFIED (Newser summarising the Washington Post): the owner of one North Carolina dam said the settlement reported by the university team was "highly unlikely if not physically impossible". INFERENCE: if a credentialed lab's result is contested by the owner, an unaffiliated developer's per-dam deformation flag would be an unsubstantiated claim about a named asset. This is the main reason the deformation half is dropped.
- **Label errors propagate.** VERIFIED (The Nevada Independent): NID condition ratings for one state were wrong for 60 of 152 high-hazard dams, all documented errors overstating problems; the Corps said its checks do not compare values with past submissions. A "poor and moving" join would inherit such errors.
- **Personal data.** NID lists owner names, many of them private individuals. The wedge should not publish owner names.
- **Alarm and property effects.** A list implying homes sit in a failure path can frighten residents and affect property values; wording must be "candidate for review".
- **Misuse.** Consequence rankings for critical infrastructure; mitigated by using only already-public attributes and coarse corridors.
- **Terms.** NID and NSI are federal public data; OPERA is open NASA data behind a free login.

## 6. Demand reality and first five users

- VERIFIED demand statements: ASDSO Roadmap (hazard creep "continues to worry regulators"; one inspector per about 173 dams); ASDSO lessons-learned page (reactive handling); ASDSO president on InSAR as "a first tool" (press). No statement was found asking for an outside screening tool, and no job ad, forum post or issue requesting one (not exhaustively searched).
- What they do today: periodic inspections, aerial imagery review, DSS-WISE Lite runs per dam, occasional statewide reviews (South Carolina 2017, search result only).
- First five plausible users (INFERENCE, none contacted): (1) a state dam-safety program engineer in a fast-growing state with many unrated or uninspected low-hazard dams (NC, TX, GA); (2) ASDSO technical committee staff; (3) a county emergency manager or floodplain administrator reviewing subdivision plans; (4) FEMA National Dam Safety Program staff who prioritise DSS-WISE support; (5) a regional data reporter. Evidence that any would act on an unaffiliated list: none found.

## 7. Still unresolved in December 2026?

- Condition and inspection backlog: yes (NID dated 2026-12-17).
- National public deformation screening: not launched as far as could be found; the Virginia Tech plan has no public date. It could appear at any time.
- Hazard creep: yes; ASDSO still lists it, and the inventory shows hundreds of upgrades in 32 months.
- National Dam Safety Program authorization: the CRS report copy opened (dated 2023-04-13) gives authorization through FY2023; current status not verified.

## 8. Solo feasibility and cost

- Deformation half: not credible for one non-specialist. Needs TB-scale partial reads, per-dam geometry, atmospheric and reference handling, and independent validation the developer cannot supply.
- Wedge: NID plus 10 m elevation plus NSI plus Annual NLCD; a simplified downstream corridor (height above nearest drainage with distance attenuation) for about 71,000 dams; backtest on about 600 upgrades. INFERENCE: 5 to 7 months at 10 to 15 hours a week; one-off compute under $150; hosting under $30 a month. Main technical risks: NID coordinate errors, corridor method producing too many flags, NSI year-built being a block-group median, and upgrades in the label set that were data corrections.

## 9. Recognition and the strongest substantiable headline

- Prior coverage (VERIFIED): AGU press release, Popular Science, Gizmodo, WHRO, Newser on the Washington Post piece (deformation); Nevada Independent on inventory errors; PBS NewsHour (search result) on low-hazard dams not inspected in eleven states.
- Substantiable today: "Public records show states raised the hazard class of about 600 dams in under three years, and lowered about 275."
- Substantiable after the wedge is built and validated: "N dams still classed low hazard have more than X homes built since 2000 in the valley directly below them."
- Not substantiable: any headline that a named dam is "moving" or "sinking".

## 10. Verdict and reasoning

WOUNDED. Against the kill rules: (1) existing free tool: for deformation, the ASF portal already gives officials the per-dam time series, and two academic efforts target the national join; for hazard creep, the official tool is per-dam and agency-only, and no national public triage list was found. (2) Data are lawfully available for both halves. (3) No contract needed. (4) Accusation: inherent for per-dam deformation flags, avoidable for a development-growth list. (5) Professional behaviour change: plausible but unproven for the wedge. (6) No funded, dated official fix found. (7) The wedge is buildable by one person; the deformation half is not defensibly so. The idea as titled fails on (1), (4) and (7) for its headline component, so the score below is for the wedge only.

## 11. Re-scored rubric (wedge)

| Criterion | Score | Reason |
|---|---|---|
| Impact | 3 | Life-safety topic, but the tool only orders review work; classification remains a state engineering decision |
| Gap | 3 | Official per-dam tool, an academic ML screening paper and hobby maps exist; a public national triage list was not found after a budget-limited search |
| Recognition | 3 | Regional and trade press likely; national only with a validated count |
| Adoption | 2 | Free to consult, but no evidence officials would act on an outsider's list and they already have an official modelling tool |
| Sophistication | 4 | Geospatial modelling with a real backtest set |
| Feasibility | 3 | About six months part-time, low cost |

## 12. What was not checked

- Whether Virginia Tech presented an update at AGU 2026 (programme pages are script-rendered) or has a map in private beta.
- Full text of the Kravits 2021 paper and the SSRN preprint (false-alarm rates, controls).
- Associated Press investigations, First Street, NRCS DamWatch, USACE and Reclamation internal InSAR use, FERC guidance.
- Whether FEMA, ASDSO or individual states hold internal statewide hazard-creep screenings (South Carolina's was seen only in a search summary).
- Actual OPERA pixel validity over embankments (needs an Earthdata login).
- Norway, Germany and Netherlands national InSAR portals; current National Dam Safety Program authorization.

## 13. Search log

- **WebSearch (7 used, 0 refused; 1 extended):** Virginia Tech Khorrami Shirzaei dams InSAR national database 2026; "hazard creep" dams study building footprints national analysis; Virginia Tech dams study published interactive map 2026; ASF "Displacement Portal" OPERA DISP-S1 viewer coverage 2026; state dam safety statewide hazard classification screening DSS-WISE Lite "hazard creep"; InSAR dam safety portfolio monitoring US agency programs 2025 2026; (extended) nationwide screening dams hazard potential misclassified downstream buildings simplified dam breach.
- **Firecrawl (5 used; budget was 4, exceeded by one in error):** national analysis dams hazard classification outdated "National Structure Inventory" OR "building footprints"; Japanese: 衛星SAR ダム 変位計測 マニュアル 国土交通省 フィルダム 外部変形 (country JP); Italian: monitoraggio satellitare dighe InSAR nazionale Direzione Generale Dighe (country IT); InSAR state dam safety program portfolio screening pilot ASDSO OR FERC OR USACE OR Reclamation; Associated Press analysis high-hazard dams "hazard creep".
- **GitHub (12):** repositories: dam InSAR; OPERA DISP-S1; national inventory of dams; dam break inundation screening; dam deformation OPERA displacement; dams downstream population inundation NID high hazard; hazard creep dam; dam screening sentinel-1 NID; Kravits dam hazard; dam hazard potential classification. Code: "OPERA_L3_DISP-S1" dam; "nid.sec.usace.army.mil" "DISP".
- **Hacker News (8):** dams InSAR; dam satellite sinking; high hazard dams; OPERA displacement NASA; dams poor condition Associated Press; dams sinking satellite; National Inventory of Dams; InSAR. No relevant stories.
- **OpenAlex (9 attempts):** all failed or refused (free shared daily budget exhausted).
- **Crossref (about 18):** Khorrami Shirzaei dams InSAR; hydropower dams Sentinel-1 national; hazard creep dams; OPERA DISP-S1 dam embankment; dam hazard classification building footprints; author Khorrami + dams; author Shirzaei + dam; EGMS dams screening; ReMoDams; nationwide InSAR dams; dam hazard potential population change; population downstream of dams NID; three title searches for the AGU abstract; four DOI lookups.
- **Semantic Scholar (4):** three searches returned no data; one DOI lookup succeeded.
- **arXiv (2):** dam + InSAR + United States; OPERA DISP-S1. No results.
- **Other APIs:** NSF awards (2, nothing relevant); USAspending (2, zero results); Federal Register (3); GovInfo (1, no result); Wikipedia (1); Internet Archive CDX (1); NASA CMR (6).
