# K01: Emergency-alert accountability: alert timelines, message-quality audit and readiness atlas from the public IPAWS archive

**Verdict: WOUNDED (confidence: medium).** The idea as framed is no longer open ground: a maintained, free, weekly-updated research corpus (WarnText, first released November 2026) already cleans, threads and content-codes every non-weather IPAWS alert, and at least six other 2026 projects read the same archive; what survives is a narrower public "usage atlas plus event timeline" layer that nobody has published.

Research date: 2026-12-18. Labels: VERIFIED (opened today, URL given), INFERENCE, SPECULATION; sources marked [OPENED] or [SEARCH-RESULT ONLY].

## 1. The idea as tested (and the surviving wedge)

As framed: nightly ingest of OpenFEMA `IpawsArchivedAlerts`; (a) next-day alert timelines per event and county, (b) automated message-quality scoring against the Warning Response Model, (c) a national "readiness atlas" of who can alert, who never has, and vendor dependence, (d) optionally citizen receipt reports (D06-03).

What the research did to each part:
- (b) message-quality audit: largely pre-empted by WarnText and owned intellectually by the University at Albany group. An outsider's independent scorer would be a weaker duplicate.
- (d) delivery measurement: not buildable from public data. Dropped.
- (c) atlas: the authorization half exists on fema.gov; the usage half is unpublished but is a small join (I ran it, section 4).
- (a) timelines: reproducible in one API call; national newsrooms already do it by hand in about a week.

**Surviving wedge:** a public, journalist-facing "IPAWS usage atlas and timeline pages": join FEMA's public list of 2,230 alerting authorities to actual use in the archive (ever sent, last sent, wireless alert or not, Spanish block, test-only), resolve each authority to a jurisdiction and population, and generate a citable timeline for any county and date range combining local IPAWS alerts with NWS warnings. Use WarnText's validated codes for message content instead of building a rival scorer. Every page must state that IPAWS is not the only warning channel.

## 2. Sweep for existing solutions

### (a) Government systems
| Name / URL | What it does | Last activity | Covers | Leaves open | Opened? |
|---|---|---|---|---|---|
| OpenFEMA IPAWS Archived Alerts v1, https://www.fema.gov/api/open/v1/IpawsArchivedAlerts | Raw archive, full CAP XML, 24-hour delay | Refreshed 2026-12-19 02:09Z | The raw record | No timelines, no per-authority view, nested and unthreaded | [OPENED] |
| FEMA "List of Alerting Agencies and Organizations", https://www.fema.gov/emergency-managers/practitioners/integrated-public-alert-warning-system/public-safety-officials/alerting-authorities/agencies-organizations | Map and searchable table: authority ID, name, state, region, type; 2,230 rows (2,087 Local, 93 State, 21 Military, 19 Tribal) | "Last updated December 7, 2026" | Authorization half of the atlas | Nothing on whether an authority has ever alerted; no vendor; no population | [OPENED], parsed |
| FEMA ArcGIS "IPAWS_Archive", https://gis.fema.gov/arcgis/rest/services/FEMA/IPAWS_Archive/MapServer | Described as latest six months of archive; layer 0 I queried is a states layer (51 features) | Live | Little | Everything analytic | [OPENED] |
| FEMA Message Design Dashboard (built with the Albany team, 2021) | Helps originators write messages | Per ProPublica (2025-08-28, read through a page summary), the team's training contract ended in May | Authoring aid | Does not audit sent alerts | [SEARCH-RESULT ONLY, via ProPublica] |
| FEMA annual certification of alerting authorities (6 U.S.C. 321o-1) | Mandated late 2019 | ProPublica (2025-08-28): not in place, funding not approved. No evidence of launch found | Would add training, not public reporting | Public performance data | [OPENED: ProPublica]; statute [SEARCH-RESULT ONLY] |
| FCC FNPRM, FR 2026-15600 (2026-07-31) | Proposes resilience, geotargeting, retiring the 90-character message; comments closed 2026-09-29 | 2026 | Carrier and system side | No originator performance reporting found in the text (grep of full text) | [OPENED] |
| GAO-20-294 rec. 1 (FCC goals and measures for WEA) | Status "Open"; FCC had "no specific timeline" as of January 2026 | Wayback snapshot 2026-09-26 | Acknowledges gap | Unresolved | [OPENED via Internet Archive; gao.gov returned 403 to curl] |
| REACT Act, H.R. 5154 | Would fund training and require a FEMA report per alerting authority | Latest action 2025-09-05, referred to subcommittee (congress.gov API) | Would partly mandate the atlas | Not enacted, not funded | [OPENED] |
| FEMA Act of 2025, H.R. 4669 (incorporates H.R. 1076) | Per CRS R48363, would require a GAO study of alerting effectiveness | Ordered reported 2025-09-03 | One-off study | Not enacted | [OPENED: CRS, congress.gov API] |
| California State Auditor report 2025-114 on the Palisades and Eaton fires | Zone-by-zone finding that some evacuation zones got wireless alerts late or never | About December 2026 per news | One event, by hand | Confirms the manual pattern | [SEARCH-RESULT ONLY] |

### (b) Commercial
| Name | Finding | Opened? |
|---|---|---|
| Everbridge, Genasys, Rave, CodeRED/Crisis24, Hyper-Reach | Vendor marketing mentions audit trails and after-action support for a customer's own messages. No cross-agency benchmarking or public audit product found | [SEARCH-RESULT ONLY] |
| The Warn Room, https://www.thewarnroom.com/ | Consulting, training and "evidence-based evaluations and assessments" of messages by the leading warning researcher; a handbook is announced | [OPENED] Paid, case by case; not a continuous public record |

### (c) Open source
GitHub code search for the string `IpawsArchivedAlerts` returned **426 hits** (the scouts reported almost none). Repositories read:
| Repo | What it is | Last push | Overlap |
|---|---|---|---|
| obadaKraishan/warntext | Builds the WarnText corpus (see d) | 2026-12-13 | High on corpus and coding |
| ideafe/three-senses (`research/ipaws-archive-audit-2026`) | One-year archive audit of accessibility features (in 16,508 messages: 0 video entries, 0 resources naming a sign language; a Spanish block on 13.9% of messages from senders other than one automated national sender) | 2026-12-18 | Proves outsiders already publish audits from this archive |
| usv240/countersign | Hackathon alert-drafting agent with minute-by-minute "nights" for Hawaii 2018, Los Angeles 2025, Kerr County 2025 from the archive | 2026-12-03 | Three hand-picked timelines |
| alexhanson96/ipaws-public-alert-dashboard, mjdurham/ipaws-alert-viewer, Aglowgibbon/IPAWS-Message-Puller, davidciani/cap-alerts, jkelly3rd/ipaws_alerts | Live maps, viewers, pullers, a stalled "live database" | 2025-04 to 2026-12 | Display only; no audit |
| kinnuworks/nadhir, ebenezer3428/IPAWSProject, zepam/TranslationToolEvaluation, yongsinp/EmergenCease | Pre-send checks, translation research | 2025-2026 | Adjacent |

### (d) Academic
| Name / URL | What it does | Status | Overlap | Opened? |
|---|---|---|---|---|
| **WarnText**, https://huggingface.co/datasets/obadakr/warntext , doi:10.5281/zenodo.24475949 (Texas Tech) | Every non-NWS IPAWS message: 35,153 real alerts from 1,269 authorities and 49,533 tests; one row per message; updates and cancels linked; authority ID and name; channels; counties; rule-based content codes (time and location validated; hazard, source, guidance experimental); privacy rules withholding 14,007 texts about people | v0.2.3, 2026-12-14; weekly Monday runs; Apache-2.0 code; 1,009 downloads | Most of the data-engineering core and part of the audit | [OPENED: card, tables, repo, prior-art doc] |
| Olson, Sutton, Cain, Waugh, doi:10.1111/1468-5973.12518 | 6,080 hand-coded WEAs, 2012-2022 | Corpus not shared (per WarnText prior-art doc) | The benchmark | [SEARCH-RESULT ONLY] |
| Albany group follow-ups: doi:10.1061/nhrefo.nheng-2293 (2025), doi:10.1111/1468-5973.70076 (2025, over-alerting), doi:10.1080/15614263.2025.2530445 (missing-person alerts) | Continuing content analyses | Active | Owns the rubric | [SEARCH-RESULT ONLY] |
| OSF registration h5472 (2026-10-18) | Planned audit of state and local alert content outside FCC templates; hand coding then a classifier over the full archive | Registered | A second automated content audit in progress | [OPENED] |
| VertexAIco sets, `cacaonut/trace-ipaws-alerts`, CrisiText | Training corpora derived from the archive | Frozen | Low | [SEARCH-RESULT ONLY, via WarnText prior-art doc] |
| Iowa Environmental Mesonet API | NWS warnings and verification | Live | NWS half of timelines | [OPENED: openapi.json] |

### (e) Independent and hobby
PBS WARN map (https://warn.pbs.org/, JavaScript map, no download; robots.txt returned 403) [OPENED, shell only]; Meshtastic, ATAK, Stream Deck and Home Assistant relays; Kaggle 2021 dump (frozen) [SEARCH-RESULT ONLY]. None audits.

### (f) Nonprofits and newsrooms
| Who | What | Date | Opened? |
|---|---|---|---|
| NBC 5 Investigates / NBC News | Kerr County timeline from the archive, seven days after the flood; Texas authorization gaps; follow-up (133 new applicants) did not analyze dormancy | 2025-07-11; 2026-07-02 | [OPENED] |
| CBS News | Helene: of 43 counties with deaths, 29 sent no IPAWS alert; earlier 2023 probe | 2024-10 | [OPENED] |
| ProPublica | 15 disasters since 2016 with missing or late IPAWS alerts; no dataset published | 2025-08-28 | [OPENED] |
| International Deaf Emergency | Archive audit above | 2026 | [OPENED] |

### (g) Non-U.S.
German search (MoWaS, NINA, Cell Broadcast): official pages and a Baden-Württemberg release counting ten cell-broadcast warnings in a year; one NINA API client on GitHub; no outsider audit found. Dutch search: the government publishes survey-based reach of each NL-Alert control message (about nine in ten), which is the delivery measurement the U.S. lacks. Japanese search: ministry review-committee documents on L-Alert; no public per-municipality audit found. A hobby UK archive repo exists (`fablgen-agent/uk-alert-watch`). All [SEARCH-RESULT ONLY]. One comparative essay covers eleven countries (doi:10.5281/zenodo.24351017) [OPENED: record].

## 3. Why has nobody done this?

- **No data:** false. Keyless, next-day.
- **Too hard:** false. The whole non-weather corpus is about 85,000 messages.
- **Someone tried and it died:** several viewers and a "live database" stalled within months (INFERENCE from push dates). The serious attempt, WarnText, is alive.
- **No users:** partly true. I found repeated manual use by named newsrooms and an auditor, but no professional on record asking for a tool.
- **Legal and reputational risk:** real (section 5).
- **Actually, people have:** 2026 saw a wave (WarnText, the accessibility audit, the OSF study, hackathon timelines). The scouts' "no open tool" finding came from a thin search.
- A structural reason (VERIFIED on the WarnText card, citing FEMA correspondence): since August 2023 the NWS sends only wireless-alert-bound messages to IPAWS, so the archive fell from about 505,000 records in 2022 to about 16,000 in 2025. NWS timelines now need IEM as well.

## 4. Data reality (opened today)

| Source | Result |
|---|---|
| OpenFEMA metadata | HTTP 200. recordCount 4,889,032; `lastDataSetRefresh` 2026-12-19T02:09Z; temporal 2012-06-01 onward; licence field null |
| Archive API | HTTP 200, 0.7 s. Count 4,888,880; newest `sent` 2026-12-17T21:05Z. Records: 2022 = 505,278; 2025 = 15,993; 2026 to date = 17,700 |
| Fields | `sender`, `cogId`, `sent`, `msgType`, `info[]` (event, headline, description, instruction, language, `parameter` with `CMAMtext` 90 and `CMAMlongtext` 360, `area` with polygon and geocode), `originalMessage` (signed XML), `searchGeometry` |
| Field coverage, 199 non-NWS records, 7-11 Jan 2025 | 137 with 90-character text, 129 with 360-character text, 111 with polygon, 102 with a Spanish block, 140 with an email-form `sender` |
| Terms, https://www.fema.gov/about/openfema/terms-conditions | Use "solely for statistical research or as a reporting record"; no re-identification; required disclaimer; FEMA "may rescind your use" and can require destroying copies |
| Limits, https://www.fema.gov/about/openfema/api | IPAWS dataset: 100 requests per 5 minutes per IP, 2 concurrent; HTTP 429 then possible IP block. fema.gov robots.txt: crawl-delay 60. A third-party README reports 403 from some data-centre IP ranges (not tested) |
| Refusals | gao.gov 403 (used Internet Archive); preventionweb.net 403; warn.pbs.org/robots.txt 403; one fema.gov page timed out once |

**Reproduction 1 (Kerr County).** One query for 2025-07-04 05:00-16:00Z returned 39 records: NWS flash flood warnings naming Kerr County at 06:14Z (1:14 a.m. CDT), 08:35Z, 09:03Z and later; no record from a Kerr County authority in the window. This matches NBC's report. VERIFIED.

**Reproduction 2 (Los Angeles).** 91 non-NWS records mentioning the Los Angeles area between 2025-01-07 18:00Z and 2025-01-11 08:00Z, with polygons and English/Spanish blocks. VERIFIED.

**Test of the atlas claim.** Joining FEMA's 2,230 listed authority IDs to WarnText v0.2.3 (non-NWS messages through 2026-12-13): 1,244 (55.8%) have at least one real "Alert" message; 1,217 (54.6%) have one requesting wireless delivery; **986 (44.2%) have no real alert on record**, of which 75 have only tests and 911 have no archived message at all. Among Local authorities, 948 of 2,087 have none. Of the 1,217 that have sent a wireless alert, 627 last did so in 2026. VERIFIED computation; the interpretation is INFERENCE and carries caveats: new authorities since 2025, state agencies alerting on behalf of locals, no emergency having occurred, and dependence on WarnText's test/real split. GAO's 2019 figure was "less than 20 percent" ever sending a wireless alert.

**Vendor layer.** In 1,000 recent non-NWS records, 468 had an email-form sender and only some domains were vendors. INFERENCE: vendor dependence is only partly derivable.

## 5. Legal, terms-of-use and ethical risks

- **Accusation risk (highest).** "No IPAWS alert" is not "no warning" (opt-in systems, sirens, NWS alerts). "Never sent" is not negligence. Rankings of named agencies need neutral wording and coverage limits on every page.
- **Terms.** The "reporting record" wording fits, but FEMA can rescind use at its discretion; a project critical of FEMA's partner agencies depends on that tolerance. WarnText reports written confirmation from OpenFEMA for research redistribution with credit.
- **Personal data.** The `sender` field often holds an individual employee's email address; about 40% of real alert texts concern missing or wanted people (WarnText withholds 14,007 of 35,153). A public site must drop both.
- **Misuse.** Scorecards could push agencies to over-alert (the Albany group published on opt-outs and warning fatigue in 2025) or deter cautious ones from joining.

## 6. Demand reality and first five users

Evidence is behavioural, not stated: NBC, CBS and ProPublica each rebuilt the record by hand; a state auditor did a zone-by-zone review; CRS wrote a 2026 primer with no usage statistics; the Hugging Face API shows 1,009 downloads for WarnText (created 2026-11-24; automated downloads cannot be excluded). I found no hearing, letter or issue in which a professional asks for this tool, and the two-year NBC series never analyzed dormancy.

First five plausible users (INFERENCE): (1) an investigative data reporter at a local NBC or CBS station; (2) the ProPublica reporter covering alert failures; (3) a state alerting coordinator, for example in Texas, checking which authorized agencies are dormant; (4) a CRS or state legislative audit analyst; (5) warning researchers at Albany or Texas Tech. Today they query OpenFEMA by hand, read FEMA's list, and file records requests.

## 7. Still unresolved in December 2026?

Yes for the public-accountability layer: GAO recommendation open; FCC proposal silent on originator performance; REACT Act and FEMA Act not enacted; FEMA certification not confirmed launched. No for the "raw archive nobody has cleaned" premise: WarnText closed that in November 2026.

## 8. Solo feasibility and cost

Wedge: 2 to 3 months at 10 to 15 hours a week. Hard parts: resolving 2,230 authorities to jurisdictions and populations (state-on-behalf-of-county cases), test versus real classification, joining IEM warnings, careful wording. Cost under $20 a month (scheduled job plus static site). Risks: OpenFEMA IP blocking, and dependence on one researcher's corpus if WarnText is used.

## 9. Recognition and strongest substantiable headline

Prior coverage is national and recurring (NBC, CBS and ProPublica opened today; AP and NPR per the scout notes). Strongest honest headline from today's join: "Of 2,230 agencies FEMA lists as authorized to send alerts through its national system, 986 have no real alert in the public archive; in 2019 GAO found fewer than one in five had sent a phone alert." It needs the caveats in section 4.

## 10. Verdict and reasoning

WOUNDED. Not KILLED: no existing product gives reporters or oversight staff a per-authority usage record or event timelines, the data is lawful and practical, and one person can build it. Not SURVIVES: the most technically credible component (validated message scoring over a clean corpus) already exists in a maintained free dataset built by a domain researcher, a second academic audit is registered, the timeline is a one-call query that national newsrooms already run, the atlas is a join, and delivery measurement is impossible. What remains is useful but closer to a well-made data-journalism product than to defensible engineering, and its natural form may be a contribution to or collaboration with WarnText.

## 11. Re-scored rubric (the wedge)

- impact 3: transparency for a professional niche; indirect path to better alerting.
- gap 3: corpus and coding exist; usage atlas and timelines do not.
- recognition 4: national outlets have covered the theme repeatedly; the dormancy figure is new but caveat-heavy.
- adoption 4: public data, no permission, reporters already do this by hand; no stated demand.
- sophistication 3: entity resolution and geospatial joins; the modelling part is pre-empted.
- feasibility 5: small data, under $20 a month, about three months.

## 12. What was not checked

Full text of the Albany papers and whether that group has an unpublished automated coder; the California auditor's report itself; FEMA's login-only IPAWS User Portal; vendor products behind logins; FCC docket comments; whether newsrooms keep private pipelines; WarnText's parquet shapes and its test/real rule; population exposure and IEM joins; Canada, Australia and UK evaluations beyond one repo listing; the 403 claim for data-centre IPs.

## 13. Search log

- **WebSearch (8 calls, one over the budget of 7; 2 extended; 0 refused):** IPAWS archive "never sent" analyses (extended); Warn Room / Message Design Dashboard; Mullin bill and metrics; California State Auditor alerts report; "no one tracks" alerts; vendor analytics; IPAWS archive tool/tracker/observatory (extended); FEMA recertification 2026.
- **Firecrawl (4):** English audit-tool query (no results); German MoWaS/NINA archive analysis (DE); Japanese L-Alert timing audit (JP); Dutch NL-Alert evaluation (NL).
- **GitHub (8 searches):** code `"IpawsArchivedAlerts"`; repos `IPAWS`; repos `"wireless emergency alerts"`; repos audit/scorecard; code `"CMAMlongtext" "IpawsArchivedAlerts"`; repos warnung.bund.de; repos NL-Alert/Alert Ready/J-Alert; one in-repo code search. Plus README and metadata reads of 16 repositories.
- **Hacker News (3):** IPAWS; wireless emergency alerts archive; emergency alert timeline Kerr County (no relevant hits).
- **Scholarly (about 20):** OpenAlex x15 (WEA content analysis, IPAWS archive, completeness, LLM coding, geotargeting, adoption); Crossref x1; Zenodo records x3; OSF x3; Hugging Face API x4; NSF awards x1.
- **Government APIs:** Federal Register x4; congress.gov x3; govinfo x2; OpenFEMA x9; FEMA ArcGIS x3; Internet Archive x2.
- **Pages opened (about 20):** fema.gov terms, API docs, alerting-authority pages, robots.txt; thewarnroom.com; warn.pbs.org; CRS R48363; ProPublica, NBC News, CBS News, NBC DFW (via WebFetch); WarnText card, tables and prior-art document; IEM openapi.
