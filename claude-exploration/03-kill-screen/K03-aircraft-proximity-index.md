# K03: Open aircraft close-proximity encounter index from public ADS-B data

**Verdict: WOUNDED (close to KILLED), confidence medium.** The idea as framed is overtaken on two sides: an active open-source project already publishes a nationwide encounter index from the same dataset, and on 16 Dec 2026 Congress cleared a bill that orders FAA to define close-proximity encounters and publish encounter data within 6 months of enactment. Only a thin, time-boxed wedge remains.

All web checks were made on 18 Dec 2026 (US Eastern; 19 Dec UTC). Labels: VERIFIED = source opened today; INFERENCE = reasoned from verified facts; SPECULATION = guess. Sources are marked [OPENED] or [SEARCH-RESULT ONLY].

## 1. The idea as tested (and the surviving wedge)

**As framed:** an open, reproducible index of aircraft close-proximity encounters at about 30 mixed-traffic US airports, back-filled over several years from the adsb.lol archive, with a published definition, helicopter-route altitude conformance statistics and event replays. News hook in the discovery notes: "FAA was told to publish close-call data; here is what open data already shows."

**Surviving wedge (thin):** a one-off, reproducible before/after study, not a standing product: helicopter-versus-fixed-wing encounters at the roughly 20 to 30 towered airports with charted helicopter routes, 2025 versus 2026, measured with a published definition and normalised for receiver coverage, to test whether FAA's March 2026 order ending visual separation between helicopters and airplanes changed what open data can see. It doubles as an independent baseline to compare with whatever FAA publishes under the new statute. It should publish aggregates only (no tail numbers or callsigns) and would most sensibly be built on, or contributed to, the incumbent's BSD-licensed code.

## 2. Sweep for existing solutions

### (a) Government

| Name | URL | What it does | Last activity | Covers / leaves open | Opened? |
|---|---|---|---|---|---|
| ROTOR Act, H.R. 7613, Sec. 114 "Close proximity encounters" | https://www.govinfo.gov/content/pkg/BILLS-119hr7613eas/html/BILLS-119hr7613eas.htm | VERIFIED: within 6 months of enactment FAA must set objective definitions of close proximity encounters, set monitoring parameters, and "make publicly available aggregated and de-identified information regarding such encounters, including the date and location of each encounter." Sec. 115 adds an FAA event database and notification process within 9 months, with annual reports to Congress. | VERIFIED: Senate passed its amendment 10 Dec 2026; House agreed 16 Dec 2026, 413 to 9 (Roll 367). Congress.gov API showed no public-law number yet. | Covers the core of the idea officially, with radar-grade data. Leaves open: not yet signed when checked; no dedicated appropriation found in the text (I searched for "authorized to be appropriated" and found none); "aggregated and de-identified" may mean thin summaries; no replays or open method required. | [OPENED] bill text, Congress.gov API actions, House Clerk roll367.xml |
| NTSB recommendation A-26-37 | https://www.ntsb.gov/investigations/Pages/DCA25MA108.aspx | VERIFIED: asks FAA for an objective definition and "a public database of those encounters and their locations." | Report AIR-26-02 PDF last modified 26 Feb 2026 | The mandate the idea leaned on. Status in NTSB's CAROL system could not be read (JavaScript page returned no text). | [OPENED] |
| FAA internal analysis (ASIAS, PDARS, ARIA, "AI tools") | https://www.faa.gov/newsroom/faa-statements-midair-collision-reagan-washington-national-airport | VERIFIED: FAA says that since Feb 2025 it has used "AI tools" to find hotspots with mixed helicopter and airplane traffic; it lowered the Van Nuys pattern permanently on 5 Jan 2026; its 19 May 2026 statement says it suspended visual separation between airplanes and helicopters near busy airports nationwide and is "evaluating how to address the other recommendations." | 19 May 2026 | Not public. No public database found on the FAA statements page or the FAA safety portal. | [OPENED] |
| FAA Aviation Safety Intelligence Platform (formerly the public ASIAS portal) | https://asip.faa.gov/ | Catalogue of public safety databases (accident and incident data, near-midair reports and others). The page carried a notice that the runway-incursion database was unavailable. | Live 18 Dec 2026 | Voluntary and mandatory reports, not objective proximity data. | [OPENED] home page only |
| NASA ASRS | https://asrs.arc.nasa.gov/search/database.html | Voluntary, de-identified narrative reports. | HTTP 200 | Subjective reports; no trajectories. | [OPENED] status only |

### (b) Commercial

| Name | URL | What it does | Last activity | Covers / leaves open | Opened? |
|---|---|---|---|---|---|
| ADS-B Exchange "Recent Close Calls" | https://www.adsbexchange.com/maps/interesting-map-activity/ | VERIFIED: a live list of aircraft pairs that "recently came unusually close," each with a map link; the page says "This is new for 2026! Details to follow." Four entries were listed, all timestamped within the previous hour. | 19 Dec 2026 UTC | Live curiosity feed. No method, history, airport index or download seen. | [OPENED] |
| Robust Analytics, Risk Tracker / Aviation Safety Monitor | https://robust-analytics.com/ | VERIFIED: measures "buffer encroachments" between aircraft pairs in terminal areas at 26 airports; publishes articles on safety margins, including one discussing DCA. | Home page links a report for the week ending 13 Apr 2024 and an article with data to Feb 2025 | Airline-style separation margins from streaming data; not a public event index, not helicopter-focused. Possibly lapsed (INFERENCE from the dates). | [OPENED] |
| Aireon | https://aireon.com/products/ | Product menu lists a "Safety Dashboard" and "Flight Events". | Live | Paid enterprise products; not public. | [OPENED] menu only |
| Flightradar24, FlightAware, Cirium, PASSUR, GE FlightPulse, Enhanced Radar | n/a | Not opened. Flightradar24 appears in search results as the source for single-incident replays. | n/a | No public encounter index seen in any search result. | [SEARCH-RESULT ONLY] or not checked |

### (c) Open source and (e) independent developers

| Name | URL | What it does | Last activity | Covers / leaves open | Opened? |
|---|---|---|---|---|---|
| **Airborne Hotspots** (a service of 6061 Ventures LLC) with code in eastham/adsb_actions | https://airbornehotspots.org/ ; https://github.com/eastham/adsb_actions | VERIFIED: nationwide map of "loss of separation" events from adsb.lol data with per-event replay, altitude filters, airport and tail-number search, and a ForeFlight content pack. About page: 5,231 airports, 54,450 events, 3.0 billion points, 15 May to 5 Aug 2026. Rule: within 0.3 nm and 400 ft, below 18,000 ft, resampled to 1 Hz, with a four-level quality rating. Lists the 100 busiest towered airports with events per day. Code is BSD-2-Clause; site data CC BY-NC 4.0. | Map data through 14 Aug 2026; page modified 16 Aug 2026; repository pushed 26 Aug 2026 | Covers most of "an open index from public ADS-B." Leaves open, in its own words: towered airports have not "been the focus so far"; parallel runways generate false positives; any event involving a helicopter is rated Low and excluded from counts; history is "3-6 months"; no route-conformance, no ASRS link, no trend over time. About four months without a data refresh. | [OPENED] home, about, methodology, FAQ, case studies, ForeFlight pages, robots.txt, repository metadata |
| vineetv36/adsb-near-miss | https://github.com/vineetv36/adsb-near-miss | Streaming demo (Kafka, Spark) on OpenSky or simulated data. | Pushed 5 Mar 2026, 0 stars | Toy; not a public index. | [OPENED] README |
| adsb.exposed (ClickHouse) | https://adsb.exposed/ | Interactive SQL-driven heat maps over ADS-B points. | Live | General visualisation; no encounter detection seen. | [SEARCH-RESULT ONLY] |

GitHub code search for the dataset name plus "loss of separation" returned only the incumbent's two pipeline files and one unrelated roadmap document.

### (d) Academic

| Work | URL | Relevance | Opened? |
|---|---|---|---|
| "Evaluating near midair collision reporting systems using aircraft surveillance data: a case study at a university airport" (2024) | https://doi.org/10.1016/j.jsr.2024.09.004 | Compares reports with surveillance data at one airport. | metadata only |
| "Spatial modelling of midair collision risk using ADS-B data" (2025) | https://doi.org/10.59490/joas.2025.7402 | Geospatial risk-model method with case studies. | abstract |
| "Invisible Aircraft in U.S. Airspace" (2025) | https://doi.org/10.58940/2374-6793.2008 | Near-midair exposure of airline flights at 212 small airports. | abstract |
| "Towards Automated Air Traffic Safety Assessment Around Non-Towered Airports Using Large Language Models" (2026) | https://doi.org/10.2514/6.2026-4220 | ADS-B plus radio transcripts at one airport. | abstract |
| "Collecting and Utilizing ADS-B Data at Airports", National Academies (2026) | https://doi.org/10.17226/29450 | Airport-practice report; contents not read. | catalogue record only |
| MIT Lincoln Laboratory encounter models built from OpenSky tracks (2020 to 2022 papers) | e.g. https://doi.org/10.3390/aerospace9020058 | Statistical encounter models for collision-avoidance design, not a public event index. | titles only |

None is a maintained public index.

### (f) Nonprofits and journalism

No newsroom tool or dataset found. Search results show coverage built on NTSB and FAA releases (the 15,214 figure), NASA ASRS counts and single-incident replays. A search result mentions a Teterboro users' group working with MITRE on airborne hotspots at that airport. [SEARCH-RESULT ONLY]

### (g) Non-US

| Name | URL | What it does | Opened? |
|---|---|---|---|
| UK Airprox Board | https://www.airproxboard.org.uk/reports-and-analysis/ | VERIFIED: publishes individual reports, monthly reviews, annual summaries, statistics and an interactive map of Airprox locations. Report-based, with expert assessment. | [OPENED] |
| Canada CADORS | https://wwwapps.tc.gc.ca/Saf-Sec-Sur/2/cadors-screaq/m.aspx?lang=eng | Public occurrence reports; HTTP 200. | status only |
| Switzerland (FOCA), France (BEA), Finland (Traficom) | search results | Official airprox statistics and reports. German and French searches found no ADS-B-derived public index. | [SEARCH-RESULT ONLY] |

INFERENCE: foreign analogues are report-and-review systems. The UK map is the closest model for what FAA is now told to publish.

## 3. Why has nobody done this?

- **Someone has.** Airborne Hotspots launched in 2026 on exactly this dataset. Tested and confirmed.
- **No open history before 2023.** VERIFIED: adsb.lol says its archive runs "since 2023"; the incumbent warns that data before 2024 has lower coverage.
- **The definition problem.** VERIFIED: NTSB found FAA "lacked a standardized approach to defining and tracking" proximity data. The incumbent calls its own threshold "an arbitrary choice."
- **Towered airports produce legal close passes.** VERIFIED from the incumbent's FAQ (parallel runways, helicopters). An outsider cannot see clearances or which separation rule applied.
- **The best data is closed.** VERIFIED: ASIAS holds radar data and proprietary operator data; NTSB got only limited aggregated access.
- **Dead predecessors:** none confirmed. Robust Analytics' public weekly reports may have stopped (INFERENCE).

## 4. Data reality (what was actually opened)

| Source | Finding |
|---|---|
| adsb.lol archive, https://github.com/adsblol/globe_history_2026 | VERIFIED via GitHub API: licence ODbL-1.0; README states 2,277 GiB for 2026; release for 18 Dec 2026 published 19 Dec 00:14 UTC, 3.0 GB in two tar parts, plus a 1.0 GB "mlatonly" release; 17 Dec prod release 3.8 GB. Format: gzip JSON traces per aircraft per day (readsb). The docs page states 5,817 GB in total. No key needed. Files are not spatially indexed, so a regional study still downloads whole days. |
| adsb.lol live API, https://api.adsb.lol/v2/lat/{lat}/lon/{lon}/dist/{nm} | VERIFIED: HTTP 200, no key. |
| OpenSky Network | VERIFIED: automated requests to its site returned HTTP 403. The Internet Archive copy of its terms (10 Nov 2026) limits data use to non-profit research and education and requires a licence for operational API use. |
| ADS-B Exchange | VERIFIED: terms link redirects to jetnet.com; data products are sold as enterprise products; robots.txt disallows /api/. |
| Airborne Hotspots | VERIFIED: site data is CC BY-NC 4.0; robots.txt carries content-signal terms. |
| NTSB AIR-26-02 | VERIFIED: 14.9 MB PDF. States 15,214 airplane-helicopter occurrences near DCA within 1 nm and 400 ft (Oct 2021 to Dec 2024) and 85 within 1,500 ft and 200 ft, from FAA's ASIAS programme. |

**Small live test (documented public API, 02:13 UTC 19 Dec 2026, one snapshot each, 15 nm radius):** aircraft returned: DCA 25, LAS 40, BUR 25, SFO 42, JFK 64. Airborne pairs within 3 nm and 1,000 ft: LAS at least 6 (closest 0.47 nm and 100 ft, two light general-aviation aircraft), BUR 1, SFO 1, DCA 0, JFK 0. A second snapshot at 12 nm found rotorcraft broadcasting at LAS (2), New York (2) and LAX (2) and none at DCA; every position was ADS-B-sourced and none carried the military flag. Reading: proximity is plainly visible in open data, mostly among light aircraft; a snapshot proves nothing about risk, and the DCA-type traffic was absent at that moment. I did not download a full day of the archive (3 GB exceeds the download budget).

## 5. Legal, terms-of-use and ethical risks

- **Licences:** ODbL requires attribution and share-alike for derived databases. Incumbent data is non-commercial only. OpenSky and ADS-B Exchange are unsuitable without licences.
- **Accusation risk (high if event-level):** a replay with a callsign or tail number reads as "this crew flew unsafely." The incumbent handles this with disclaimers yet offers tail-number search. A defensible version publishes aggregates by place and time only and says that close passes can be legal.
- **Sensitive traffic:** the archive is unfiltered, so law-enforcement, air-ambulance and military aircraft appear. Do not publish identifiers.
- **Political sensitivity:** VERIFIED: the same bill restricts using ADS-B data to identify aircraft for revenue collection (Sec. 113) and states that Sec. 115 data "shall be used solely for safety assurance and safety risk management." Neither binds an outside analyst, but both show how operators view punitive uses.
- **Misuse:** noise or anti-airport campaigns and harassment of flight schools or helicopter operators using event lists.
- **Measurement honesty:** barometric altitude is quantised and uncorrected; non-broadcasting aircraft are invisible; receiver coverage grew over time, so raw counts rise with coverage.

## 6. Demand reality and first five users

- VERIFIED demand for the *official* fix: NTSB (A-26-37) and Congress (Sec. 114, 115).
- VERIFIED evidence that people use an unaffiliated developer's tool: the incumbent's case studies describe a residential airpark whose advocates "reported difficulty obtaining supporting traffic data from the FAA" and used a custom analysis, and a soaring club that requested glider-versus-powered-aircraft analysis.
- No named reporter, auditor, union or congressional office was found asking for an outsider-built index. An airline trade group's June 2026 statement about daily close calls is [SEARCH-RESULT ONLY]; the page refused the request (HTTP 429).
- Plausible first five (INFERENCE): transportation reporters at national outlets; aviation-subcommittee staff tracking Sec. 114; DOT OIG auditors reviewing FAA's air traffic safety management; airport user groups at mixed-traffic airports; pilot-union and helicopter-association safety committees. Today they rely on NTSB and FAA releases, ASRS, records requests, single-incident replays and, at small airports, the incumbent.

## 7. Still unresolved in December 2026?

Formally yes, practically closing.
- VERIFIED: no FAA public database exists yet; FAA said in May 2026 it was still evaluating remaining recommendations.
- VERIFIED: the statutory fix cleared Congress on 16 Dec 2026. If signed in December 2026, the Sec. 114 deadline falls around June 2027 (INFERENCE). Agencies often miss such deadlines (INFERENCE), and the published form may be minimal.
- VERIFIED: FAA already changed operations. NPR reported on 18 Mar 2026 that FAA suspended visual separation between helicopters and planes around major airports; FAA's May statement says controllers must use radar separation. The phenomenon that motivated the idea should now be rarer (INFERENCE).

## 8. Solo feasibility and cost

- **Risks:** multi-terabyte back-fill (roughly 1 TB or more per year of daily tars); coverage normalisation; separating formation flights, parallel approaches and pattern work; altitude error near the surface; validating against only one public benchmark (the DCA numbers, which came from radar data that sees aircraft open data misses).
- **Time:** 5 to 6 months at 10 to 15 hours a week for a credible wedge study; about half of that if built on the incumbent's pipeline (INFERENCE).
- **Cost:** under $60 a month if raw data is streamed and discarded and only derived events are kept.

## 9. Recognition and the strongest substantiable headline

Press on the problem is extensive (the 15,214 figure, the NTSB report, the bill). The incumbent has had general-aviation trade coverage. The "FAA has not published this" hook expires when FAA publishes or misses its deadline.

Strongest honest headline for the wedge: "Open flight-tracking data shows helicopter and airliner close passes at N large airports [fell by X% / did not fall] after FAA's March 2026 radar-separation order." It can be substantiated only with coverage normalisation and a clear statement that open data misses non-broadcasting aircraft.

## 10. Verdict and reasoning

**WOUNDED, close to KILLED.** Two kill conditions are each mostly, but not fully, met:
1. *Existing tool.* A free, open-source index on the same data exists and was active through August 2026. It does not serve the towered, helicopter-versus-airliner case and has not refreshed in four months, so it does not fully cover the framed job.
2. *Responsible body about to ship.* The fix is now mandated with a date and has cleared both chambers, but it is unsigned as checked, has no dedicated funding in the text, and is not shipped.

Together they remove the original reason to build: the gap and the news hook both have a shelf life of about six months, roughly the build time. The wedge in section 1 avoids both problems only by becoming a one-off study that complements the official data. It is defensible but small, and the incumbent's author could do it faster.

## 11. Re-scored rubric (the wedge)

| Criterion | Score | Reason |
|---|---|---|
| impact | 3 | Useful to oversight reporters and staff; FAA has already acted on the main hazard. |
| gap | 2 | Open-source incumbent plus an imminent official dataset; thin wedge. |
| recognition | 3 | Trade press likely; national only if the before/after result is striking. |
| adoption | 3 | Usable without permission, but no named professional has asked for it. |
| sophistication | 4 | Terabyte-scale trajectory analytics with coverage normalisation and validation. |
| feasibility | 3 | About 5 to 6 months; low cost; heavy data handling. |

## 12. What was not checked

- Whether the President has signed H.R. 7613 (API showed no law number on 18 Dec 2026).
- NTSB CAROL status and FAA's written response for A-26-37 (page returned no text).
- Pages that refused automated requests: General Aviation News article (403), a pilots' forum thread (403), an AOL-hosted wire article (404), a local-news article (429), OpenSky live pages (403).
- Contents of the FAA near-midair database, ASRS queries, CADORS records, the UK Airprox map, Eurocontrol tools, the MITRE Teterboro work, and Flightradar24, FlightAware, Cirium, PASSUR and GE products.
- The National Academies report text and the MIT thesis cited by the incumbent.
- A full-day archive download and an end-to-end encounter run on historical data.
- Newsroom methods behind 2023 to 2025 near-miss investigations.

## 13. Search log

**WebSearch (7 used, 0 refused; 6 standard, 1 extended)**
1. FAA "close proximity" encounters public database NTSB A-26-37 response 2026
2. ADS-B data analysis near misses helicopter airplane airports map investigation 2026 "close calls" interactive
3. FAA "near midair collision" OR "close proximity" public dashboard OR database launched 2026 ADS-B "hot spots" helicopter fixed-wing ROTOR Act ALERT Act
4. ROTOR Act H.R. 7613 House passes Senate amendment December 16 2026 president sign close proximity encounters
5. newsroom analysis flight tracking ADS-B data helicopters airliners "close calls" airports nationwide investigation (named outlets) 2025 2026
6. FAA releases public data "ARIA" OR "close proximity events" OR "mixed traffic" hotspots website helicopter airplane 2026
7. (extended) website OR tracker OR dataset tracking helicopter airplane close encounters at U.S. airports from ADS-B Exchange OR adsb.lol OR OpenSky data, "loss of separation" events map by airport

**Firecrawl search (4 used)**
1. ADS-B data analysis close proximity encounters helicopters airliners airports open source OR dashboard OR tool 2026
2. (German, country DE) gefährliche Annäherung Flugzeuge ADS-B Daten Auswertung Karte AIRPROX Statistik offene Daten
3. (French, country FR) rapprochements dangereux aéronefs airprox données ADS-B carte analyse ouverte hélicoptères
4. "airbornehotspots" OR "airborne hotspots" ADS-B loss of separation website towered airports helicopters FAA NTSB

**GitHub search (15 calls; 4 refused with a rate-limit message, then retried after a wait)**
Repositories: "loss of separation ADS-B"; "near miss ADS-B aircraft"; "loss of separation adsb"; "near miss adsb"; "TCAS resolution advisory adsb" (refused); "close proximity aircraft adsb" (refused); "midair collision risk adsb" (refused); "near miss adsb" first attempt (refused); "adsb proximity aircraft detection"; "TCAS RA adsb"; "near midair collision". Code: "globe_history" "loss of separation"; "adsb.lol" "near miss" separation; "globe_history" "closest point of approach". Plus direct repository, release, README and issue reads for adsblol/globe_history_2026, eastham/adsb_actions and vineetv36/adsb-near-miss.

**Hacker News (7):** airbornehotspots; airborne hotspots; ADS-B near miss; ADS-B loss of separation; close calls ADS-B map; TCAS resolution advisory map; near midair collision data. No relevant project found.

**OpenAlex (9 searches, 5 record lookups):** ADS-B loss of separation detection crowdsourced; OpenSky near midair collision encounters ADS-B; helicopter airplane encounters ADS-B terminal airspace close proximity; TCAS resolution advisories Mode S OpenSky dataset; near midair collision ADS-B non-towered airports; ADS-B data traffic conflicts airports Embry-Riddle near midair; Collecting and Utilizing ADS-B Data at Airports; encounter model OpenSky Network Lincoln Laboratory aircraft tracks; midair collision Reagan National helicopter route ADS-B analysis.

**Other APIs and direct reads:** Congress.gov API (bill, actions, text versions, amendments for H.R. 7613 and S. 2503); House Clerk roll-call XML; GovInfo bill text; Senate Commerce PDF of the negotiated text; NTSB investigation page and report PDF; FAA statements page and safety portal; adsb.lol docs and live API (two small scripts, 9 requests); Internet Archive availability API; UK Airprox Board; Transport Canada CADORS; Aireon; Robust Analytics; ADS-B Exchange; NPR; AVweb; Newsweek (turned out to be about runway incursions, not relevant).
