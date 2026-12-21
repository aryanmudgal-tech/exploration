# K01 validation: IPAWS alerting-authority usage, re-derived from raw public data

Date of work: 2026-12-21. This folder is an independent replication and stress test of the numbers
behind idea K01 ("emergency-alert usage atlas and event timelines from the public IPAWS archive").
It holds scripts and aggregate tables only. It contains no raw records, no downloaded documents and
no list of named agencies.

Evidence labels: **VERIFIED** (opened on the date given, URL given), **INFERENCE** (reasoned from
verified facts), **SPECULATION**. "ID" means a FEMA alerting-authority ID (the archive's `cogId`).

**Read this first.** "No alert on record" below means: no qualifying message under that authority's
own ID in FEMA's public archive. It does not mean the public was not warned. IPAWS is one channel
among several (local opt-in systems, sirens, National Weather Service warnings, broadcasts), a
state agency or a neighbour can alert for a county, and one agency can send under an ID that is not
the one FEMA lists for it. Sections 4 and 5 measure how often that happens.

## 1. Verdict on the first analyst's five numbers

| # | Claim | Result | This replication |
|---|---|---|---|
| 1 | Archive holds about 4,889,032 records, newest 2026-12-17 | REPRODUCED | Dataset metadata `recordCount` 4,889,102 on 2026-12-21 (4,889,032 on 2026-12-19). Sum of per-year counts 2012-2026: 4,889,064, plus 6 records sent before June 2012. The unfiltered count the API returns (4,888,880) did not change in three days and is stale. Newest `sent` today: 2026-12-20T18:33:37Z; it was 2026-12-17T21:05:34Z in the pull of 2026-12-19 |
| 2 | Annual volume fell from 505,278 (2022) to 15,993 (2025) after the National Weather Service limited its feed | REPRODUCED | 505,278 and 15,993 exactly. NWS records: 497,060 (2022), 5,864 (2025). Records from everyone else rose every year but one: 8,218 (2022), 10,129 (2025), 11,533 (2026 to 20 December). NWS monthly records: 33,731 in July 2023, 769 in August 2023 |
| 3 | FEMA lists 2,230 alerting authorities | REPRODUCED | 2,230 rows, 2,230 distinct IDs; page "Last updated December 7, 2026". Types: 2,087 Local, 93 State, 21 Military, 19 Tribal, 5 Federal, 4 Territory, 1 National |
| 4 | 986 of them (44.2%) have no real (non-test) alert | PARTLY | 985 under the same rule (event code is not a test code): the National Weather Service is itself on FEMA's list and was counted as silent because the corpus used leaves it out. 1,058 (47.4%) once messages that say they are tests, sent under real event codes, are also removed. Range across six definitions of "real alert, ever": 984 to 1,125 (984 to 1,070 if alerts about missing people are kept) |
| 5 | 911 have no archived message at all | PARTLY | 909 on records through 2026-12-20 (910 through 2026-12-17). 911 is one too many for the same reason as in row 4, and was computed on records through 2026-12-13 |

The first analyst's method (a group-by on the WarnText corpus) was re-run on WarnText v0.2.4 and
returns 986 again; an independent pull from OpenFEMA agrees with it on every one of the 1,244
listed IDs that have a non-test-coded Alert (0 disagreements). VERIFIED computation, 2026-12-21.

## 2. Data sources

| Source | URL | Accessed | Use |
|---|---|---|---|
| OpenFEMA IPAWS Archived Alerts v1 (API) | https://www.fema.gov/api/open/v1/IpawsArchivedAlerts | Counts: 2026-12-21 20:47-20:55 UTC. Records: 175 monthly files pulled 2026-12-18 22:22-22:47 local time (2026-12-19 03:22-03:47 UTC) by an earlier, interrupted run of this replication; top-up of 64 records on 2026-12-21 | All counts; every record whose `cogId` is not 200032 (84,880 records) |
| OpenFEMA dataset metadata | https://www.fema.gov/api/open/v1/OpenFemaDataSets (filter `name eq 'IpawsArchivedAlerts'`) | 2026-12-21 | `recordCount`, refresh time |
| OpenFEMA API documentation (rate limits) | https://www.fema.gov/about/openfema/api | 2026-12-21 | 100 requests per 5 minutes per IP and 2 concurrent for this dataset |
| FEMA list of alerting agencies and organizations | https://www.fema.gov/emergency-managers/practitioners/integrated-public-alert-warning-system/public-safety-officials/alerting-authorities/agencies-organizations | 2026-12-21 | The 2,230 listed authorities |
| Earlier copies of the same page (Internet Archive) | `https://web.archive.org/web/<timestamp>/<URL above>` with timestamps 20220119113052, 20230322175834, a December 2024 capture (the archive lists 20241210042151 and 20241214032540), a capture of 2026-06-04, and 20260903014121 | Downloaded 2026-12-18, parsed 2026-12-21 | Enrolment cohorts |
| NWS Service Change Notice 23-82 | https://www.weather.gov/media/notification/pdf_2023_24/scn23-82_cap_change_for_ipaws.pdf | 2026-12-21 | Why archive volume fell |
| FEMA monthly proficiency demonstrations | https://www.fema.gov/emergency-managers/practitioners/integrated-public-alert-warning-system/public-safety-officials/ipaws-technical-support-services-facility/monthly-proficiency-demonstration-scenarios | 2026-12-21 | Practice messages go to a separate environment |
| GAO-20-294 | https://www.gao.gov/assets/gao-20-294.pdf returned HTTP 403 to a plain request (recorded as an access limit); read from https://web.archive.org/web/20260922045340/https://www.gao.gov/assets/gao-20-294.pdf | 2026-12-21 | The 2019 baseline |
| FEMA National Risk Index v1.20 (December 2025), county table | https://www.fema.gov/about/reports-and-data/openfema/nri/v120/NRI_Table_Counties.zip, linked from https://www.fema.gov/about/openfema/data-sets/national-risk-index-data | File downloaded 2026-12-18; URL and size (24,966,535 bytes) re-checked 2026-12-21 | Hazard join |
| Census 2024 county gazetteer | https://www2.census.gov/geo/docs/maps-data/data/gazetteer/2024_Gazetteer/2024_Gaz_counties_national.zip | File downloaded 2026-12-18; URL and size (141,679 bytes) re-checked 2026-12-21 | County names, codes, internal points |
| WarnText corpus v0.2.4 | https://huggingface.co/datasets/obadakr/warntext (files `alerts/messages.csv.gz`, `tests/messages.csv.gz`, `alerts/codes.csv.gz`, `manifest.json`, `README.md`) | 2026-12-21 | Overlap measurement |

Checks made on the reused monthly files before using them (all passed): 175 files, June 2012 to
December 2026, no unreadable file, 84,816 records, no duplicate record ID; record counts equal to
the server's own counts for every year 2012-2025 and for 2026 up to 17 December (15 of 15 exact
matches, `outputs/server_counts.json`); one month (March 2019, 498 records) pulled again today with
the script in this folder and found identical record for record. The earlier pull had missed 5
records sent in 2011 under an ID that is not on FEMA's list, because it started at June 2012; they
were added today together with the 59 records sent after 2026-12-17T21:05:34Z. Final total 84,880,
equal to the server's count of non-NWS records today. Every one of these records has status
"Actual": the public archive holds no record with status Test or Exercise from these senders.

## 3. Method and definitions

Unit: one FEMA ID on the list of 2026-12-07. A message counts for an ID only if it was sent under
that ID. The National Weather Service (ID 200032) is on the list, was not pulled (4.8 million
records), and is credited as having sent real alerts; its yearly counts are in
`outputs/server_counts.json`.

"Real alert", baseline (definition C): message type `Alert`; at least one event code; no event code
among RWT, RMT, DMO, NPT (required weekly test, required monthly test, practice/demo, national
periodic test); no `WEAHandling` value "WEA Test"; and no explicit test wording in the event name,
headline, description, instruction or wireless text (phrases such as "this is a test", "this is
only a drill", "required monthly test", "test message", "exercise, exercise", "esto es una prueba";
the exact expression is `EXPLICIT_TEST` in `scripts/c_analyze.py`). A spot check of 14 dropped
messages found 14 tests; a spot check of 12 kept messages that contain a looser test word found 1
test (a message reading only "test" with a feedback link; its phrase was then added to the rule), so
the rule still lets a few tests through. Definition D bounds that error from above. Free text was cut to 400 characters (description) and 200 (instruction) when pulled; test
wording after that point is not seen.

"Real wireless alert", baseline (W2): a real alert (C) with at least one language block in which the
wireless channel is not blocked (`BLOCKCHANNEL` does not contain CMAS, WEA or CMAM) and a
`CMAMtext` or `CMAMlongtext` parameter is present. W4 also removes alerts about missing or abducted
people (event codes CAE and MEP, `WEAHandling` "Amber", or wording such as "missing child",
"silver alert"), which is the closest match to GAO-20-294's exclusions. Check of this definition:
applied to GAO's own window (1 April 2012 to 1 October 2019) it gives 246 IDs with a wireless alert,
239 of them state, local or territorial IDs still listed, against GAO's 236; and 73 IDs sending 80%
of the messages, against GAO's 69.

Authority classes: FEMA's type for State, Tribal, Military, and Federal/National/Territory (pooled,
10 IDs). FEMA's "Local" is split by words in the listed name: university or school; county (County,
Parish, or Borough in Alaska); city or town; other local. County-level IDs were matched to a Census
county by state and name: 1,652 of 1,663 matched exactly one county, 4 matched two (a county and an
independent city of the same name), 7 matched none.

## 4. Results (records sent through 2026-12-20; list of 2026-12-07; N = 2,230)

### 4a. How the count moves with the definition (`outputs/definition_ladder.csv`)

| Definition | Listed IDs without | Share |
|---|---|---|
| A0. No archived record of any kind | 909 | 40.8% |
| L1. No non-test-coded message of any type (Alert, Update, Cancel) | 984 | 44.1% |
| B. No Alert with a non-test event code (the first analyst's rule) | 985 | 44.2% |
| **C. Baseline: B, and not worded as a test** | **1,058** | **47.4%** |
| D. C, and no looser test word (test, drill, exercise, demo, practice) | 1,070 | 48.0% |
| E. C, excluding administrative messages (ADR) | 1,062 | 47.6% |
| F. C, excluding alerts about missing or abducted people | 1,125 | 50.4% |
| G. C, sent since 2022-01-01 | 1,190 | 53.4% |
| H. C, sent in the last 24 months | 1,432 | 64.2% |

73 listed IDs have Alerts under real event codes that are all worded as tests. The choice of test
rule moves the result by about four points; the choice of time window moves it by up to twenty.

### 4b. By authority class (`outputs/by_class.csv`, `by_fema_type.csv`, `by_state.csv`, `by_fema_region.csv`)

| Class | Listed | No real alert (C) | Share | No real wireless alert (W2) |
|---|---|---|---|---|
| County | 1,663 | 774 | 46.5% | 793 |
| City or town | 316 | 191 | 60.4% | 193 |
| Other local (regional centres, districts, airports) | 98 | 44 | 44.9% | 44 |
| University or school | 10 | 8 | 80.0% | 8 |
| State | 93 | 7 | 7.5% | 9 |
| Tribal | 19 | 13 | 68.4% | 13 |
| Military | 21 | 18 | 85.7% | 19 |
| Federal, national, territory (pooled) | 10 | 3 | 30.0% | 3 |

By state (states with fewer than 10 listed IDs are pooled so that no row points at one agency):
the share with no real alert runs from 15.4% to 81.6%. Highest: WV 81.6% (40 of 49), IA 78.0%
(64 of 82), OK 73.5% (25 of 34), MA 70.0% (7 of 10), MO 67.9% (36 of 53). Lowest: WY 15.4%,
ID 16.7%, CO 18.9%, OR 23.7%, NV 25.0%. State figures must not be read as rankings: in Oklahoma
every one of the 11 county-level IDs with no real alert had a targeted non-missing-person alert
from a state-level sender cover its county (section 4d).

### 4c. Wireless Emergency Alerts against GAO's 2019 finding (`outputs/wea_summary.json`)

GAO-20-294 (VERIFIED 2026-12-21, Internet Archive copy, report pages 11-12): 236 of the 1,372 state,
territorial and local alerting authorities sent a wireless alert between 1 April 2012 and 1 October
2019 (17.2%; "less than 20 percent" in GAO's words), excluding tests, 155 missing-children alerts
and 90 other missing-person alerts.

| Measure, state + local + territory IDs now listed (2,184) | IDs | Share |
|---|---|---|
| Any wireless message including wireless tests (W0) | 1,249 | 57.2% |
| Real wireless alert (W2) | 1,136 | 52.0% |
| Real wireless alert, not about a missing person (W4, GAO-like) | 1,076 | 49.3% |

All listed types: 1,148 of 2,230 (51.5%) have sent a real wireless alert. Of those, 585 last did so
in 2026 and 194 in 2025. Concentration persists: 268 of 1,096 IDs sent 80% of the GAO-like wireless
alerts over the whole period.

### 4d. Does someone else alert for the "silent" counties? (`outputs/coverage_test.json`)

Population: 770 county-level IDs matched to one county with no real alert (C). For each, every real
alert from another sender was tested: does it list the county's code, a statewide code, or does a
polygon contain the county's Census internal point? "Targeted" means the polygon test passed, or
the county's code was listed among at most 5 county codes.

| At least one real alert from another sender covered the county | Random sample of 20 (seed 20261221) | All 770 |
|---|---|---|
| Any content, from a state-level sender (includes statewide AMBER alerts) | 20 | 770 |
| Not about a missing person, from a state-level sender (mostly statewide) | 15 | 656 |
| Not about a missing person and targeted, from anyone else | 6 | 225 (29.2%) |
| ... of which from a state-level sender | 5 | 190 (24.7%) |
| ... of which sent as a wireless alert | 6 | 223 |
| ... of which sent since 2022 | 5 | 168 |

The pattern is concentrated by state: all 11 in OK, 24 of 38 in GA, 22 of 36 in PA, 12 of 21 in LA,
14 of 28 in FL; but 1 of 60 in IA, 2 of 37 in WV, 0 of 26 in MO and 0 of 18 in KS.

Identity checks (`outputs/summary.json`, `identity_checks`):
- 20 IDs appear in the archive but not on FEMA's list; 17 of them sent real alerts; together they
  sent 7,270 messages.
- 12 listed IDs with no real alert (11 Local, 1 State) have their full listed name as the
  `senderName` of a real alert sent under a different ID. The State case has no record under its
  listed ID and 18 real alerts (13 of them in 2025) under an unlisted ID carrying its name.
- For 170 of the 770 silent county-level IDs, a real alert under another ID from the same state
  names that county in its `senderName` (a looser sign of relay or of another agency in the county).
- 94 IDs sent real alerts under more than 5 different sender names.
- 14 silent county-level IDs share their county with another listed county-level ID; in 8 cases
  that other ID has a real alert.

### 4e. Why volume fell after 2022, and what it means

VERIFIED 2026-12-21 (NWS Service Change Notice 23-82, dated 19 July 2023): effective "on or after
July 20, 2023" the weather service stopped sending its full set of CAP messages to IPAWS and sends
only those meant to activate or deactivate Wireless Emergency Alerts. The notice says the change
works around a fault that followed an IPAWS system update. The archive shows it: 33,731 NWS
records in July 2023, 769 in August 2023. The WarnText data card reports the same two figures and
an OpenFEMA confirmation by email (VERIFIED as their statement, 2026-12-21).

Consequences (INFERENCE): (1) "no alert on record" for a state or local ID is not an artefact of
this change, because records from non-NWS senders did not fall (8,218 in 2022, 8,401 in 2023, 9,567
in 2024). (2) A county timeline built from the archive alone omits most NWS watches, warnings and
advisories after July 2023; it needs the NWS or Iowa Environmental Mesonet feeds. (3) FEMA requires
alerting authorities to send a monthly practice message to its Technical Support Services Facility
environment (VERIFIED 2026-12-21, FEMA page in section 2), which is separate from the live system,
so the 909 IDs with no archived record are not thereby shown to be inactive or untrained.

### 4f. Hazard join pilot (`outputs/nri_join.json`)

Of 789 county-level IDs (matched to one county) with no real wireless alert, 34 (4.3%) are in
counties the National Risk Index rates "Relatively High" or "Very High"; of 863 with a real
wireless alert, 115 (13.3%) are. Median county population: 33,448 against 58,532. For 26 of the 34,
another sender's targeted, non-missing-person wireless alert covered the county (22 from a
state-level sender), leaving 8. With the county as the unit: 179 high-risk counties, 141 with a
listed county-level ID, 30 of those where no listed county-level ID has a real wireless alert, and
38 with no listed county-level ID at all (cities or the state may alert there). The index is a
composite that grows with population and building value, so it is a rough proxy for "should have
needed an alert".

### 4g. What WarnText already provides per authority (`outputs/warntext_overlap.json`)

WarnText v0.2.4 (records sent before 2026-12-20 14:00Z): 35,255 real-alert rows and 49,615 test
rows, one row per message, each with `cog_id`, `organization` (FEMA's name), `authority_type`,
`sent_utc`, `msg_type`, `event_code`, `channel_wea`, `wea_handling`, `languages`, `counties`,
`about_missing_person`, and, in the codes table, `about_test`. It does not ship a per-authority
table or the list of authorities with no message. A group-by on its tables gives: 1,244 listed IDs
with a real Alert row (986 without; 985 with NWS credited); 1,217 with a real Alert row flagged for
the wireless channel; 1,174 after dropping rows coded `about_test` (1,055 without, against 1,058
here; the two sets differ by 9 IDs). So the usage half of the atlas is a few lines of code on
WarnText. Not in WarnText: the join to the list (the zero rows), enrolment cohorts, county and
population resolution of authorities, relay and identity resolution, and the hazard join.

### 4h. Enrolment cohorts (`outputs/summary.json`, `cohorts_from_earlier_copies_of_the_list`)

Of 1,618 IDs listed in January 2022 and still listed, 674 (41.7%) have no real alert ever and 804
(49.7%) none since 2022. Of the 612 added since, 384 (62.7%) have none; of the 53 added since
September 2026, 50. Recent enrolment explains about six points of the 47.4%.

## 5. Caveats

1. An ID is not an agency. Relays, shared IDs and changed IDs (section 4d) make any per-agency
   "never alerted" label unsafe; this folder therefore publishes no per-agency rows.
2. The archive records what was submitted to IPAWS, not what reached phones or broadcasts.
3. The test rule is a text heuristic on truncated text; see section 3 for its measured misses.
4. The coverage test uses county codes and a point-in-polygon test on thinned polygons; it can miss
   an alert that covers part of a county but not its internal point, and it counts a polygon that
   covers only the internal point.
5. City/county classification rests on words in names; 7 county-level IDs were not matched.
6. The earlier copies of the list are Internet Archive captures and may be incomplete.
7. OpenFEMA's terms and the dataset description apply: FEMA describes the data as raw and unedited
   and says the dataset is not an official federal report.

## 6. How to re-run

Python 3 standard library only. Run with `python3 -I`. Keep the data outside any repository.

```
# 1. server-side counts (about 60 requests, 8 minutes)
python3 -I scripts/a_server_counts.py OUT/server_counts.json
# 2. pull all non-NWS records (about 140 requests, 370 MB transferred, 25-40 minutes, 17 MB stored)
python3 -I scripts/a_pull_non_nws.py DATA/months 2011-01-01T00:00:00.000Z 2027-01-01T00:00:00.000Z
# 3. save the FEMA list page as HTML, then
python3 -I scripts/b_parse_authorities.py DATA/fema_list.html DATA/authorities.tsv
#    (same script for each Internet Archive copy -> DATA/snaps/snap_<label>.tsv)
# 4. analysis
python3 -I scripts/c_analyze.py DATA/months DATA/authorities.tsv DATA/2024_Gaz_counties_national.txt \
        DATA/NRI_Table_Counties.zip DATA/snaps OUT PRIVATE
# 5. overlap with WarnText (three CSV files and manifest.json from the Hugging Face dataset)
python3 -I scripts/d_warntext_overlap.py DATA/wt/alerts_messages.csv.gz DATA/wt/tests_messages.csv.gz \
        DATA/wt/alerts_codes.csv.gz DATA/wt/manifest.json DATA/authorities.tsv \
        PRIVATE/per_authority_PRIVATE.tsv OUT/warntext_overlap.json
```

`PRIVATE/` receives a per-authority table that names agencies; it is for checking only and is not
part of this folder. Counts will drift as the archive and the list are updated.

What happened in practice: an unwindowed `cogId eq 200032` count and a whole-table sort both
returned HTTP 503; per-year NWS counts take 30 to 60 seconds each; pages of 1,000 records sometimes
return 503 and need a smaller page; one request to the Iowa Environmental Mesonet timed out; gao.gov
refused a plain request with HTTP 403. No request was refused for rate (no HTTP 429); about 100
requests were made to the OpenFEMA API today, spread over 75 minutes.
