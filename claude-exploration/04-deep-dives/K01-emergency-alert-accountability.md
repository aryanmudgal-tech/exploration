# K01 deep dive: IPAWS alerting-authority usage, as a short data note

Date: 2026-12-21. Labels: **[V-me]** VERIFIED today by this analyst (page opened, API called or number recomputed); **[V-R]** VERIFIED by the replication analyst (analysis 2026-12-21, main record pull 2026-12-19 UTC); **[V-1]**, **[V-2]** VERIFIED on 2026-12-18 by the first analyst or the second reviewer; **[INF]** INFERENCE; **[SPEC]** SPECULATION; **[SRO]** search result only. "Summary" means read through a summarising fetch tool. S-numbers resolve to URLs in the source key. "ID" means a FEMA alerting-authority ID, not an agency. "No alert under its own ID" never means the public was not warned: IPAWS is one channel among several, and nothing here says any agency failed to act. **[FC]** marks a point re-checked or changed by an independent fact-check on 2026-12-21 (sources re-opened that day; see the "Fact-check log" at the end). Figures labelled [V-me] that come from the analyst's own recount scripts, which are kept outside the repository, could not be reproduced by the fact-check and are flagged where they appear.

> **Summary**
>
> **What it is.** A one-time open data note, refreshed quarterly: "IPAWS alerting-authority usage, 2012 to 2026". It joins FEMA's public list of 2,230 authorized IDs to FEMA's public alert archive and reports, with enrolment cohorts, state-relay checks and a hand-audited error rate, how many have sent a real alert or a phone alert. The earlier framing (an atlas site with county timelines) did not survive the second review and is not analysed here.
>
> **Verdict.** Not worth building as the developer's side project: what stands is a data note of about 40 to 60 hours whose main tables already sit in this repository's validation folder and whose headline a few lines of code on an existing free corpus reproduce; release it only as a small contribution to that corpus, and only if the 48-hour test in section 17 passes.
>
> **Size.** About 40 to 60 hours over four to five weeks, then two to three hours a quarter. Not months of evenings, and not a main project.
>
> **Scores.** Impact 3, gap 2, recognition 3, adoption 3, sophistication 2, feasibility 5 (2.75 on the mission weights).
>
> **Checked today.** No official change was found since 2026-12-18: FEMA's list is still dated 7 December with no usage column; both bills are where they were in September 2025; the newest filing in the FCC docket is still the ruling of 15 December on shark attacks; an FCC notice published today only seeks comment on renewing the existing carrier logging collection. WarnText shipped version 0.2.4 today, still without an authority table. Separately written code re-derived the replication's counts (909 and 985 exactly; 1,040 against 1,058 under my own test-wording rule; the 1,040 comes from scripts outside the repository and was not reproducible by the fact-check). **New today:** the regional atlas published on 2026-12-11 states that it already holds a national pull of every non-weather-service message and classifies state relays, so a national version from that source is a small step [INF].
>
> **Fact-check, 2026-12-21 [FC].** 81 claims were re-checked against their sources; 63 held (9 of them only against the replication's own output files), 7 were corrected, 1 is not supported by its source as worded, 6 have no source that could be opened and 4 sources were unreachable. The verdict, size and scores are unchanged. Corrections a reader should know: (1) H.R. 5154 as introduced would require a per-authority report on training, testing and exercises, not on live-alert use, so its enactment is no longer listed as an automatic stop condition (section 14); (2) "nobody publishes the join" is now worded as "none found", and WarnText's manifest already publishes a national count of authorities with real alerts (1,269), so only the join to FEMA's list and the zero rows are missing; (3) the CBS story was first published 2024-10-11 and updated 2024-10-14; (4) monthly proficiency demonstrations are performed by alerting authorities, not sent by FEMA; (5) the "9 seconds" run time and the analyst's own recount figures (1,040; 1,105; 258) have no source in the repository. An independent recount on WarnText 0.2.4 by the fact-check gave 909 listed IDs with no record, 985 with no non-test-coded alert, 1,055 with no real alert, 1,077 of 2,184 (49.3%) for the GAO-like phone-alert measure, 245 IDs in GAO's window and 92 of 180 for Texas, each within 3 IDs of the replication.

## 1. The problem

FEMA publishes which agencies are authorized to send alerts through its national gateway (IPAWS), and separately every message sent through it. No published join was found in searches on 2026-12-18 and 2026-12-21: how many authorized agencies have actually used the system, and how recently [FC; searches listed in the Fact-check log]. The nearest thing is a single number in WarnText's manifest, 1,269 authorities with real alerts, which is not joined to FEMA's list and has no rows for IDs that never sent [S12, FC]. The last national figure found is GAO's: by 1 October 2019, 236 of 1,372 state, territorial and local authorities (17.2%) had sent a Wireless Emergency Alert [S5, V-R]. The Congressional Research Service primer, updated 2026-01-15, still relies on GAO's 2020 report for coverage figures [S6, V-me].

**Example.** CBS News (first published 2024-10-11, updated 2024-10-14 [FC]) reported, from its analysis of FEMA data, that of 43 counties with deaths in Hurricane Helene, 29 sent no alert through IPAWS, and that some counties certified to use the system sent none [S11, V-me]. In the examples found, each newsroom that asks this question rebuilds the answer for one event or one state [INF]: NBC 5 Dallas (2025-09-03) reported, from a FEMA adoption map, that about 120 of Texas's 254 counties had no county or city agency authorized; the story does not report an analysis of use [S10, V-me].

**The limit in the same breath.** The California State Auditor (2026-12-01) used IPAWS data to report that three Palisades evacuation areas received no phone alert for evacuation orders; the county's response, printed in the same report, disputes conclusions that rest mainly on phone alerts and leave out its other warning methods [S7, V-me]. Any usage count inherits that objection.

## 2. Evidence

- **GAO-20-294** (February 2020): the 17.2% figure; recommendation to the FCC on goals and measures listed "Open" in an Internet Archive capture of 2026-09-26 [S5; V-R, V-1; capture re-read, FC]. gao.gov answered HTTP 403 today, so the live status could not be re-read [V-me, FC].
- **CRS R48363, version 7** (2026-01-15): "It is unclear, given the available data, how many alerting authorities are trained in writing effective alerts and how many undergo regular training or exercises" [S6, V-me]. This is a footnote about training, not a request for usage counts.
- **California State Auditor 2025-114** (2026-12-01): its alert recommendation asks the state emergency office to set, by June 2027, standards for verifying that phone alerts were sent. It does not ask for usage reporting [S7, V-me].
- **ProPublica** (2025-08-28): at least 15 federally declared major disasters since 2016 with missing or late IPAWS alerts; the annual training and recertification process Congress required in late 2019 "remains in the works", and a FEMA spokesperson said its parent department did not approve the funding for a contract to create it [S8; article text read directly, FC]. No dataset is linked from the article as read [FC; absence, not proof].
- **NBC News** (2025-07-11): records obtained by NBC 5 Investigates showed Kerr County did not send an IPAWS alert to all cellphones as the flood began [S9, V-1; headline and date FC]; the archive cannot show messages on local opt-in systems. Re-run today: 39 archive records for 2025-07-04 05:00 to 16:00 UTC; the twelve that name Kerr County all came from the National Weather Service, the first at 06:14 UTC [S1, V-me; reproduced exactly, FC].
- **Congress:** H.R. 5154 (REACT Act): last action 2025-09-05, referred to subcommittee. As introduced it would require an annual FEMA report that covers, for each alerting authority, training, testing and exercises, operating procedures, coverage and opt-out rates; it does not ask for a count of live alerts sent [S19, bill text, FC]. H.R. 4669 (would require a GAO study of the effectiveness of alerting systems in weather emergencies, section 412): latest recorded action 2025-09-03, ordered reported as amended [S19, V-me; GovInfo bill-status files, FC].
- **FCC:** a keyword search of the July 2026 proposal finds no originator performance reporting [S20, V-1; keyword search only, FC]. Today's notice is a Paperwork Reduction Act request for comment on extending the existing approval for carriers' alert logging; carriers make logs available on request to the FCC, FEMA and emergency management agencies that offer confidentiality protection, not to the public; comments close 2027-02-19. The newest filing in PS Docket 15-91 is still the bureau's ruling of 2026-12-15 that a shark attack is an event for which a phone alert may be sent [S20, V-me, FC].
- **Against:** in three rounds of searching, no testimony, letter, audit recommendation or issue that asks for this table was found [V-1, V-2; none found today, V-me; none found by the fact-check either, FC]. Absence in searches is not proof that no one has asked.

## 3. Existing workflow

1. Open FEMA's list or county adoption map to see who is authorized [S3].
2. Query the archive by date, place or ID, or download WarnText [S1, S12].
3. Remove tests by reading messages; read sender names to guess who sent what.
4. Telephone the state to learn whether it relays alerts for counties.
5. Request vendor logs and local records for channels outside IPAWS.
6. Publish one event or one state. No reusable table was found published with these three stories [S8, S10, S11].

The steps are inferred from the methods those reports and the auditor describe [INF].

State alert coordinators may see more in FEMA's login-only tools (not checked) [SPEC].

## 4. The bottleneck

The join is not the bottleneck: a group-by on WarnText returns the count [V-R]. The slow, unreliable step is interpretation, and it is hand work per state:

- **An ID is not an agency.** 20 archive IDs are not on FEMA's list and 17 of them sent real alerts; 12 listed IDs with no real alert have their exact name as the sender of a real alert under another ID; 94 IDs send under more than five sender names [V-R; the 20 re-counted V-me].
- **Relays.** For 225 of 770 county-level IDs with no real alert (29.2%), another sender's targeted, non-missing-person alert covered the county: 11 of 11 in Oklahoma, 1 of 60 in Iowa [V-R].
- **Tests under live codes.** 73 IDs have only test-worded alerts under real event codes; the count moves from 984 to 1,070 with the rule [V-R], and to 1,040 under a wording list I wrote separately [V-me; script not in the repository, not reproducible, FC]. WarnText's own test coding gives 1,055 [FC recount].
- **Time window.** "Ever" gives 47.4%; "last 24 months" gives 64.2% [V-R].
- **No history.** FEMA's list is one HTML page; cohorts must be rebuilt from Internet Archive captures (40 calendar months captured since 2021) [S23, V-me].
- **Practice is invisible.** FEMA requires alerting authorities to perform monthly proficiency demonstrations in a separate technical-support environment, so practice messages are not in the public archive [S18, V-R; wording corrected, FC].

That this is a small manual resolution problem is why the residue is a data note and not software.

## 5. Proposed product

**First public version (a release, not a site).** A Zenodo record and repository holding:

- `authority_usage.csv`, one row per listed ID: ID, listed name, state, FEMA type, class, first list copy seen in (cohort), year of first and last real alert, yearly counts, phone alert yes/no, non-missing-person phone alert yes/no, Spanish block yes/no, tests-only flag, `covered_by_other_sender`, `name_seen_under_other_id`, `hand_checked`.
- Aggregates: definition ladder, class, cohort, state (always with the covered share beside it; cells under 10 pooled), a county-level coverage table, the GAO comparison.
- `audit_sample.csv` and a four-page methods note; standard-library scripts.

A visitor sees one page with four tables and one chart, and downloads CSV files. Neutral column names; no rankings; a correction address.

**After six months.** Two quarterly refreshes; a hand-reviewed relay register for the ten states with the most such IDs; and, if its maintainer agrees, the table generated inside WarnText's weekly build. Otherwise it stops. Cadence: monthly snapshot of FEMA's list, quarterly recount.

**Deliberately not done.** County timelines; message scoring (WarnText's field); delivery measurement (carrier data is not public); labels such as "dormant" or "inactive"; vendor attribution; any text of alerts about people; sender email addresses.

## 6. Target users

All [INF]; none has asked.

- **Investigative data reporters** (NBC 5 Investigates, ProPublica, CBS News): a state or national denominator for follow-ups; they will re-run the scripts and not cite the site.
- **CRS analyst for R48363:** a current figure to set beside GAO's 2019 one; needs a DOI and neutral wording.
- **State alert-and-warning coordinators** (for example the California and Texas state emergency offices): IDs in their state with no live use, for training outreach. They may already have this [SPEC].
- **WarnText maintainer and warning researchers** (Texas Tech, University at Albany, University of Oklahoma): authority-level covariates and cohort denominators.
- **A GAO team,** if H.R. 4669's study is ever enacted [SPEC].

## 7. Available data

| Dataset | Size, format, freshness | Terms and limits | Verified |
|---|---|---|---|
| IPAWS Archived Alerts [S1, S2] | 4,889,103 records (metadata, 21:07 UTC today); 84,880 not from the weather service; JSON API; next-day; no deprecation flag | Users agree the data "will be used solely for statistical research or as a reporting record"; required not-endorsed statement; FEMA "may rescind your use of the data" [S4, V-me, FC]. 100 requests per 5 minutes, 2 concurrent; unwindowed counts return 503 [V-R, FC]; published with a 24-hour delay [S1, FC] | Counts 84,880, 15,993 (2025), 505,278 (2022) re-run [V-me]; the two yearly counts reproduced by the fact-check, the 84,880 not (the unwindowed and per-year non-weather counts returned 503); WarnText 0.2.4 holds 84,870 such records to 2026-12-20 14:00 UTC [FC]; full pull about 370 MB transferred, 17 MB stored [V-R] |
| FEMA authority list [S3] | HTML, 2,230 rows, five columns (ID, name, state, region, type); "Last updated December 7, 2026" | No history; parent pages answered 404 to a plain request | Parsed today with my own parser [V-me] |
| Earlier list copies [S23] | 1,631 IDs (Jan 2022) to 2,177 (Sep 2026) | Captures may be incomplete | Five parsed [V-R]; capture index [V-me] |
| WarnText 0.2.4 [S12] | 35,255 alert rows, 49,615 test rows; CSV and Parquet; weekly | Data under OpenFEMA terms, code Apache-2.0 | Card, manifest, file list [V-me]; overlap [V-R] |
| GAO-20-294 [S5] | PDF | gao.gov 403; archive copy | [V-R] |
| National Risk Index 1.20; Census gazetteer [S21, S22] | 25 MB zip; 142 KB | Public | [V-R] |
| Iowa Environmental Mesonet [S16] | JSON | Two requests timed out today (40 s, 75 s); it answered on 2026-12-18 [V-2] | Not needed for this version |

Not public: messages on opt-in vendor systems, carrier logs, practice messages, FEMA's portal.

## 8. Competitive analysis

| Actor | Covers | Leaves open |
|---|---|---|
| **Government.** FEMA list and adoption map [S3] | Authorization, monthly | Use [V-me] |
| GAO (2020) [S5] | The 2019 usage figure [V-R] | Any update |
| FEMA recertification (required 2019) | Still "in the works" per ProPublica 2025 [S8]; no launch found since [V-1, V-me; none found in one web search by the fact-check, FC] | Public reporting |
| H.R. 5154; H.R. 4669 [S19] | Would mandate an annual per-authority report on training, testing and exercises (not on live-alert use) [FC]; a GAO study of alerting effectiveness | Not enacted [V-me, FC]; live-alert use would stay unreported even if H.R. 5154 passed as introduced [INF] |
| State maps (Colorado; a 9News county map) | State status | Colorado's page answered 403 today [S28, V-me]; 9News [SRO, V-2] |
| **Commercial.** Alerting vendors; The Warn Room [S29] | Own customers' logs [INF]; training, consulting and evaluations [S29, FC] | No cross-agency public figures found by the first analyst [V-1]; not re-tested in the fact-check beyond three indirect searches, so this is weak [FC] |
| **Academic.** WarnText [S12] | Every non-weather message with ID, authority name and type, channel, language, counties; its manifest states one national count, 1,269 authorities with real alerts [FC] | No authority table, and no rows for IDs that never sent, as of today's build; 1,208 downloads, 0 likes, 0 stars [V-me, FC] |
| OK FireWarn [S14] | Oklahoma wildfire alerts; README says local alerts are relayed through state agencies | One state [V-me] |
| Registered content audit [S26]; Albany group [S27] | Message content | Usage [V-1] |
| **Independent.** NoVA Emergency Alert Atlas [S13] | Nine jurisdictions: senders, channels, languages, which local agencies sent only tests; method note describes a national pull of every non-weather-service message (84,608 on 2026-12-11) and state-relay handling | National table; 5 views and 4 downloads today [V-me, FC] |
| Phone Alert Atlas [S15] | National map of phone alerts since January 2025 | Per-authority use; single pull dated 2026-10-28 [V-2; live V-me, FC] |
| Viewers and pullers (426 code hits for the dataset name on 2026-12-18; 427 today [FC]) | Display | Analysis [V-1]; no new entrant in today's searches [V-me]; none found by the fact-check (a repository created 2026-11-28 describes itself as a national alert dashboard with maps and email subscriptions; its description mentions no per-authority usage figures) [FC] |
| **Newsrooms, nonprofits.** NBC, CBS, ProPublica; an accessibility audit [S25] | One event, state or theme | Reusable national table [V-me, V-2] |
| **Non-U.S.** France, Spain, Netherlands | Official bodies are said to publish activations or reach themselves [SRO; no page opened, so unverified, FC] | No independent atlas found [SRO, V-1, V-2; none in four repository searches by the fact-check, which found only home-automation integrations, FC] |

## 9. Differentiation

Three things were not found in public sources: cohort denominators from dated list copies; relay and identity resolution with a published error rate; and a phone-alert figure built to GAO's definition and checked on GAO's own window (246 IDs against GAO's 236 [V-R]; 245 in the fact-check's recount on WarnText [FC]; 258 under my looser rules [V-me; not reproducible, FC]).

Why others have not [INF throughout; none of these reasons is documented]: WarnText is a message-level corpus for content research; the newsroom examples found work one event or one state at a time; no requirement that FEMA report use was found; no newer GAO usage figure was found, and the GAO study in H.R. 4669 is not enacted.

What would stop them next month: nothing known [INF]. WarnText could probably add the table quickly, since a group-by on its tables already returns the counts [INF from V-R; the earlier "in a day" was an estimate, not a verified fact, FC]. The Northern Virginia atlas's method note says it already pulled every non-weather-service message nationally [S13, V-me, FC]. A newsroom with WarnText would need little time [INF]. The only assets are care and being first, and both are perishable.

## 10. Technical feasibility

**Architecture.** Standard-library Python scripts pull non-weather records month by month (about 140 requests) into compressed JSON lines (17 MB), parse the list and its archived copies, and write CSV and JSON [V-R]; the analysis is said to run in about 9 seconds on a laptop [UNSOURCED: the run time is not stated in the replication package, FC]. A scheduled job snapshots FEMA's list monthly. Output is static files on Zenodo and a repository. No database, no server.

**Hard parts.**
- *Relay and identity resolution.* Generate candidates from sender names, county codes and polygons, then review by hand per state. This is the only hard step and it is clerical, not algorithmic.
- *Test versus real.* The replication cut free text at 400 characters; re-pull full text, and publish strict and loose counts side by side.
- *Cohorts.* Report "first seen by" dates, since captures are irregular.
- *Wording and privacy.* Drop sender addresses; no text of alerts about people.

**Validation.** Yearly record counts equal the server's for all 15 years [V-R]. Agreement with WarnText on all 1,244 IDs under the event-code rule [V-R]. GAO's window reproduced within 5% (246 against 236) [V-R]. Separately written recount today: 909 with no record and 985 with no non-test-coded alert, both exact; 1,040 (46.6%) with no real alert and 1,105 of 2,184 (50.6%) with a non-missing-person phone alert under my own wording rules, against 1,058 and 1,076 [V-me; the scripts are outside the repository, so the 1,040, 1,105 and 258 could not be reproduced, FC]. Fact-check recount from WarnText 0.2.4 and FEMA's list as downloaded 2026-12-21: 909 and 985 exact; 1,055 listed IDs with no Alert left once messages WarnText codes as tests are dropped; 1,077 of 2,184 (49.3%) with a non-test, non-missing-person phone alert; 245 IDs in GAO's window; 673 of 1,618 in the January 2022 cohort [FC]. The yearly counts for 2022 and 2025 match the server; the "15 of 15" claim rests on the replication's own output file [V-R]. Still missing: the hand audit.

**Timeline at 10 to 15 hours a week.** The counting is done. Week 1: the 48-hour test. Week 2: full-text re-pull, relay register for ten states, county coverage table. Week 3: per-ID table, methods note, privacy pass. Week 4: upstream offer, two outside readers, release. Week 5: buffer. Then two to three hours a quarter.

**Monthly cost.** Hosting and scheduled jobs $0 (repository and Zenodo free tiers); optional domain about $1. Total $0 to $2.

## 11. Adoption strategy

Plan only; nobody has been contacted.

1. **WarnText's maintainer:** an issue proposing an `authorities` table with tests and the methods note. The corpus already carries every input, and a table inside it would outlive this project.
2. **NBC 5 Investigates data reporter:** the Texas cut (180 listed IDs, 92 with no real alert under their own ID [V-R; both reproduced, FC]) with the covered share and the script. The one story read from their series stopped at authorization [S10], and the Texas session convenes 2027-01-12 [S24, V-me, FC].
3. **ProPublica's reporters on the 2025 story:** the cohort table and GAO comparison, as a denominator.
4. **The CRS analyst for R48363:** the DOI and two neutral paragraphs; version 7 still cites 2020 figures.
5. **One state alert-and-warning coordinator** (California, given the auditor's June 2027 deadline [S7]): the state table, with a request to correct relay handling.

The second reviewer put "nobody used it" at about 45% [V-2]. I see no reason to lower that.

## 12. Public demonstration

- **Finding:** about half of authorized state, local and territorial IDs have now sent a real phone alert that is not about a missing person (1,076 of 2,184, 49.3%), against 17.2% in 2019; and 1,058 of 2,230 listed IDs (47.4%) have no non-test alert under their own ID [V-R].
- **Visual:** one chart of IDs listed against IDs sending a real alert each year (177 in 2019, 598 in 2026 to 20 December [V-R]). No lookup of named agencies at launch.
- **Caveats on the face of it:** IDs are not agencies; 29% of such county IDs were covered by another sender; the counties concerned are smaller and lower-risk (median population 33,448 against 58,532); IPAWS is one channel; practice messages are elsewhere [V-R].

This is a context statistic that leans towards good news. The alarming version does not hold: 34 of 789 county IDs with no phone alert sit in high-risk counties, 26 of those were covered by another sender, and 8 remain [V-R].

## 13. Impact measurement

- **3 months.** The upstream issue answered; at least 2 of the 5 named users give substantive feedback; one outside re-run. Zero replies is failure.
- **6 months.** At least one citation in a news story, official report or paper; at least 50 unique Zenodo downloads (the regional atlas had 4 after ten days [V-me]); corrections reversing under 2% of rows.
- **12 months.** The figure used in a CRS update, a GAO study or legislative testimony, or the table maintained upstream; at least three citations. Otherwise archive.

## 14. Failure conditions

- The hand audit finds 3 or more of 50 unflagged rows wrong, or more than 10 unresolvable: publish no per-ID table (end of the 48-hour test).
- No substantive reply within four weeks of the offers (by 2027-02-15): stop; the validation folder stays as the only output.
- WarnText, FEMA, the regional atlas's maker or a newsroom publishes a national per-authority usage table first: stop and contribute the caveats.
- FEMA adds a last-alert column, or any official per-authority report of live-alert use appears: stop. Enactment of H.R. 5154 alone is no longer a stop condition, because the report it requires as introduced covers training, testing and exercises per authority and not live-alert use; if it is enacted, re-assess [changed by the fact-check, FC].
- OpenFEMA sets a deprecation date or rescinds use: stop.
- More than 60 hours spent without a release by 2027-03-01: stop.

## 15. Verified facts, reasonable inferences, speculation

**Verified**
- 2,230 listed IDs on a page dated 2026-12-07, with no usage column [S3, V-me, FC].
- 84,880 non-weather records, all with status "Actual" [S1, V-R, V-me; the total was not re-counted on the server by the fact-check (503); the 84,870 rows in WarnText 0.2.4 all have status "Actual", FC].
- 909 listed IDs (40.8%) have no archived record; 985 no non-test-coded alert; 1,058 (47.4%) no real alert, range 984 to 1,070 [V-R; first two exact V-me and FC; 1,055 under WarnText's test coding, FC].
- 1,076 of 2,184 (49.3%) have sent a real non-missing-person phone alert; GAO found 236 of 1,372 in 2019 [V-R; 1,077 in the fact-check's recount; GAO figure read in the archived PDF, FC]. The two shares have different denominators (1,372 authorities in 2019; 2,184 listed IDs today) and IDs are not agencies.
- Of 1,618 IDs listed since January 2022, 674 (41.7%) have no real alert ever [V-R; 1,618 reproduced from the archived list copy, 673 under WarnText's test coding, FC].
- 225 of 770 such county IDs were covered by another sender's targeted alert [V-R; taken from the replication's output, not re-run, FC].
- Archive volume fell from 505,278 (2022) to 15,993 (2025); the weather service's notice of 19 July 2023 says it stopped sending its full message set to IPAWS on or after 20 July 2023; other senders' records rose [S17, V-R; counts V-me, FC]. That the notice explains the fall is an inference from timing [INF].
- WarnText 0.2.4 has no authority table [S12, V-me, FC].
- Neither bill shows a recorded action after September 2025 [S19, V-me; GovInfo bill-status files, FC].

**Reasonable inferences**
- Recent enrolment explains about six points of the 47.4% [V-R figures].
- Per-agency "never alerted" labels are unsafe; national aggregates with the covered share are defensible.
- Any of three existing actors could publish the table within days.
- Reporters will re-derive the numbers and not cite an unaffiliated source.

**Speculation**
- FEMA could add a last-alert column.
- State coordinators already see usage in FEMA's portal.
- A CRS or GAO analyst would cite a DOI from an individual.

## 16. Scores on the rubric

- **Impact 3.** A denominator a professional niche lacks; the path to better alerting is indirect and the high-risk subset is 8 IDs.
- **Gap 2.** No published national table was found, but every ingredient is public, a corpus reproduces the headline in a few lines and already states one national count of authorities with real alerts, and a regional atlas exists.
- **Recognition 3.** Trade or local press, or a line in someone else's story; the supportable finding is good news with caveats.
- **Adoption 3.** Usable tomorrow without permission; no stated demand; users will re-derive.
- **Sophistication 2.** Joins and a clerical resolution of about 2,200 names.
- **Feasibility 5.** Four to five weeks, under $2 a month.

## 17. The most important assumption still unvalidated, and a 48-hour experiment

**Assumption.** That flags for relays and identity can make a per-ID table accurate enough to publish, and that at least one named professional wants it. The first half can be tested alone in a weekend; the second needs offers.

- **Hours 0 to 3.** Re-pull full message text. Draw 50 listed IDs with no real alert under their own ID (25 county, 10 city or town, 15 from the five states with the highest shares), seed recorded.
- **Hours 3 to 14.** For each, search the archive under other IDs by sender name and area, and read the agency's and its state's public alerting pages. Record one of: no IPAWS origination found; alerted through a relay or another ID; cannot tell.
- **Hours 14 to 20.** Produce the artifact: a two-page methods note, the cohort table, the GAO comparison, the Texas cut and the audit results.
- **Hours 20 to 24.** Draft the WarnText issue (table specification and tests) and a 150-word note each for the NBC 5 data reporter and the CRS analyst. The developer sends them; this analysis contacts no one.
- **Pass.** At most 2 of the unflagged rows turn out to have alerted through IPAWS another way; at most 10 "cannot tell"; and within 14 days one substantive reply (the maintainer accepts the table in principle, or a reporter or analyst asks for a cut).
- **Fail.** Three or more wrong rows, more than 10 unresolvable, or no reply in 14 days. Stop.

## 18. Candidate launch headlines

1. **"Half of the agencies cleared to send phone alerts through FEMA's system have now sent one, up from fewer than one in five in 2019."** Must be true: same definition as GAO; IDs stand in fairly for agencies. Verified: 49.3% against 17.2%, and the method reproduces GAO's window as 246 against 236 [V-R; 49.3% and 245 in the fact-check's recount, FC]; 50.6% under my rules [V-me; not reproducible, FC]. Not verified: the ID-to-agency audit. As worded the headline overstates what is verified: the count is of IDs, not agencies, and 49.3% is "about half" [FC].
2. **"Joining is not using: four in ten alerting IDs listed since January 2022 have never sent a real alert under their own ID."** Must be true: the 2022 archive capture is complete. Verified: 674 of 1,618 [V-R].
3. **"Nearly half of listed IDs show no real alert of their own; for three in ten such county IDs, another agency's targeted alert covered the county."** Verified: 1,058 of 2,230; 225 of 770 [V-R].
4. **Not supportable:** "Millions live in high-risk counties whose officials have never sent a phone alert." The verified residue is 8 county IDs [V-R].

## 19. Questions for the developer

1. Is technical credibility a hard requirement? If so, K01 is out whatever the test shows.
2. Is a four-week data note acceptable as a side contribution beside a different main project?
3. Would you rather give the table to WarnText than own a site?
4. Are you willing to put your name on a table that lists public agencies, and to handle corrections?
5. Will you write to reporters and a CRS analyst yourself? Without that, adoption is nil.
6. Is there any conflict of interest (alerting vendors, carriers, emergency management) that would affect publishing this?

## Source key

- S1 https://www.fema.gov/api/open/v1/IpawsArchivedAlerts and https://www.fema.gov/openfema-data-page/ipaws-archived-alerts-v1
- S2 https://www.fema.gov/api/open/v1/OpenFemaDataSets
- S3 https://www.fema.gov/emergency-managers/practitioners/integrated-public-alert-warning-system/public-safety-officials/alerting-authorities/agencies-organizations
- S4 https://www.fema.gov/about/openfema/terms-conditions and https://www.fema.gov/about/openfema/api
- S5 https://www.gao.gov/products/gao-20-294 (403 today); https://web.archive.org/web/20260922045340/https://www.gao.gov/assets/gao-20-294.pdf ; recommendation status from https://web.archive.org/web/20260926173708/https://www.gao.gov/products/gao-20-294 [FC]
- S6 https://www.congress.gov/crs_external_products/R/PDF/R48363/R48363.7.pdf
- S7 https://www.auditor.ca.gov/reports/2025-114/
- S8 https://www.propublica.org/article/ipaws-emergency-alerts-local-official-failures
- S9 https://www.nbcnews.com/news/us-news/fema-records-show-kerr-county-didnt-alert-cell-phones-flooding-began-rcna218248
- S10 https://www.nbcdfw.com/investigations/which-texas-cities-counties-cant-issue-emergency-alerts/3911722/
- S11 https://www.cbsnews.com/news/hurricane-helene-emergency-alerts-north-carolina/
- S12 https://huggingface.co/datasets/obadakr/warntext and https://github.com/obadaKraishan/warntext
- S13 https://keystonegis.com/datasets/nova-emergency-alerts-day163.html and https://zenodo.org/records/25090885
- S14 https://github.com/ippra/okfirewarn
- S15 https://vis772.github.io/phone-alert-atlas/
- S16 https://mesonet.agron.iastate.edu/json/vtec_events_byugc.py?ugc=TXC265&sdate=2025-07-03&edate=2025-07-06
- S17 https://www.weather.gov/media/notification/pdf_2023_24/scn23-82_cap_change_for_ipaws.pdf
- S18 https://www.fema.gov/emergency-managers/practitioners/integrated-public-alert-warning-system/public-safety-officials/ipaws-technical-support-services-facility/monthly-proficiency-demonstration-scenarios
- S19 https://api.congress.gov/v3/bill/119/hr/5154 and https://api.congress.gov/v3/bill/119/hr/4669 (the demonstration key answered 429 to the fact-check; it used the published bulk files https://www.govinfo.gov/bulkdata/BILLSTATUS/119/hr/BILLSTATUS-119hr5154.xml and https://www.govinfo.gov/bulkdata/BILLSTATUS/119/hr/BILLSTATUS-119hr4669.xml, and the bill texts https://www.govinfo.gov/content/pkg/BILLS-119hr5154ih/xml/BILLS-119hr5154ih.xml and https://www.govinfo.gov/content/pkg/BILLS-119hr4669ih/xml/BILLS-119hr4669ih.xml) [FC]
- S20 https://www.federalregister.gov/documents/2026/07/31/2026-15600/ ; https://www.federalregister.gov/documents/2026/12/21/2026-25867/information-collection-being-reviewed-by-the-federal-communications-commission-under-delegated ; https://docs.fcc.gov/public/attachments/DA-26-1341A1.pdf ; docket filings list from the FCC's public filings API, https://publicapi.fcc.gov/ecfs/filings (proceeding 15-91, newest first) [FC]
- S21 https://www.fema.gov/about/reports-and-data/openfema/nri/v120/NRI_Table_Counties.zip
- S22 https://www2.census.gov/geo/docs/maps-data/data/gazetteer/2024_Gazetteer/2024_Gaz_counties_national.zip
- S23 https://web.archive.org/web/20220119113052/https://www.fema.gov/emergency-managers/practitioners/integrated-public-alert-warning-system/public-safety-officials/alerting-authorities/agencies-organizations (and later captures)
- S24 https://tlc.texas.gov/docs/legref/Dates-of-Interest.pdf
- S25 https://github.com/ideafe/three-senses/tree/main/research/ipaws-archive-audit-2026
- S26 https://doi.org/10.17605/osf.io/h5472
- S27 https://doi.org/10.1111/1468-5973.12518
- S28 https://dhsem.colorado.gov/emergency-management/ipaws/ipaws-alerting-authority-process
- S29 https://www.thewarnroom.com/
- Replication tables and scripts: `../05-validation/K01-emergency-alert-accountability/`. Today's recount scripts are kept outside the repository.

Not checked today: GAO's recommendation status (403); FEMA's login-only portal; Colorado's state page (403); the contents of FCC docket comments; whether newsrooms keep private pipelines; the Iowa Environmental Mesonet (timeouts). Today's searches for a published national count or a new official report (two web searches, five GitHub searches, OpenAlex, Zenodo) returned nothing new.

## Fact-check log

Independent fact-check, 2026-12-21 (sources opened between about 21:25 and 21:45 UTC). Every source below was opened that day with a plain request unless a refusal is recorded. Classifications: CONFIRMED; CORRECTED (the text above now carries the right value); NOT SUPPORTED BY SOURCE; SOURCE UNREACHABLE; UNSOURCED. "Package" means the replication folder `../05-validation/K01-emergency-alert-accountability/`; a claim confirmed "against the package" was read in its output files and not re-run. "Recount" means the fact-check's own group-by on WarnText 0.2.4 (`alerts/messages`, `tests/messages`, `alerts/codes`) joined to FEMA's list as downloaded that day; it is a second derivation from a different corpus build, not a re-run of the replication's raw pull.

| # | Claim | Classification | Source and note |
|---|---|---|---|
| 1 | Archive holds 4,889,103 records; no deprecation flag | CONFIRMED | S2 metadata, read 21:26 UTC: `recordCount` 4889103, deprecation fields empty |
| 2 | 84,880 records not from the weather service | CONFIRMED against the package | Package `summary.json`. Direct server count not obtained: the unwindowed and per-year `cogId ne 200032` counts returned 503. WarnText 0.2.4 holds 84,870 to 2026-12-20 14:00 UTC; the regional atlas reports 84,608 on 2026-12-11 |
| 3 | All of those records have status "Actual" | CONFIRMED | Recount: 84,870 of 84,870 rows |
| 4 | 15,993 records in 2025; 505,278 in 2022 | CONFIRMED | S1, server counts re-run |
| 5 | Unwindowed counts return 503 | CONFIRMED | S1, observed twice |
| 6 | Dataset is next-day | CONFIRMED | S1 dataset page: published with a 24-hour delay |
| 7 | Terms: "solely for statistical research or as a reporting record"; FEMA "may rescind your use"; required statement | CONFIRMED | S4 terms page; the required statement is the not-endorsed-by-FEMA sentence |
| 8 | 100 requests per 5 minutes, 2 concurrent | CONFIRMED | S4 API page names IPAWS Archived Alerts among the reduced-limit datasets |
| 9 | FEMA list: 2,230 rows, five columns, "Last updated December 7, 2026", no usage column | CONFIRMED | S3, parsed with a separately written parser; 2,230 distinct IDs; types 2,087 Local, 93 State, 21 Military, 19 Tribal, 5 Federal, 4 Territory, 1 National |
| 10 | Parent page answers 404 to a plain request | CONFIRMED | 404 on the `alerting-authorities` parent URL |
| 11 | FEMA's list has no history; one HTML page | CONFIRMED | S3; the data.gov catalogue entry for the list links only to the same page |
| 12 | Earlier copies: 1,631 IDs (January 2022), 2,177 (September 2026) | CONFIRMED | S23 captures 20220119113052 and 20260903014121 parsed; 1,618 of the 1,631 still listed, 612 added since |
| 13 | 40 calendar months captured since 2021 | CONFIRMED | Internet Archive CDX index: 40 distinct months with a 200 capture, first 2022-01-19 |
| 14 | GAO: 236 of 1,372 authorities (17.2%) sent a phone alert, 1 April 2012 to 1 October 2019 | CONFIRMED | S5 archived PDF, report page 12; "less than 20 percent" also in the text |
| 15 | GAO recommendation to the FCC listed "Open" in a capture of 2026-09-26 | CONFIRMED | Capture 20260926173708 of the product page |
| 16 | Live GAO status | SOURCE UNREACHABLE | gao.gov answered 403 to a plain request; not worked around |
| 17 | CRS R48363 version 7, 2026-01-15, relies on GAO's 2020 report for coverage | CONFIRMED | S6 PDF: cites the 2020 GAO report for the 70% population coverage figure |
| 18 | CRS quotation on training | CONFIRMED | S6 PDF, footnote text, word for word |
| 19 | CBS: of 43 counties with deaths, 29 sent no IPAWS alert; some certified counties sent none | CONFIRMED | S11 article text |
| 20 | CBS reported this "on 2024-10-14" | CORRECTED | S11 metadata: first published 2024-10-11, updated 2024-10-14 |
| 21 | NBC 5 Dallas, 2025-09-03: about 120 of 254 Texas counties with no authorized county or city agency | CONFIRMED | S10 article text and metadata; the figure is read from a FEMA map |
| 22 | California State Auditor 2025-114, 2026-12-01: three Palisades evacuation areas received no phone alert for evacuation orders; based on IPAWS data; county response disputes the narrowed method | CONFIRMED | S7 report text and the county's printed response |
| 23 | Auditor recommendation: state emergency office to set, by June 2027, standards for verifying that phone alerts were sent; no usage reporting asked | CONFIRMED | S7 recommendation text |
| 24 | ProPublica, 2025-08-28: at least 15 major disasters since 2016 | CONFIRMED | S8 article text and metadata |
| 25 | ProPublica: "FEMA said funding for it had not been approved" | CORRECTED | S8: a FEMA spokesperson said its parent department did not approve the funding for a contract to create the programme |
| 26 | ProPublica published no dataset | CONFIRMED as "none found" | S8 article text contains no dataset or database reference |
| 27 | NBC News, July 2025: FEMA records showed no Kerr County alert as the flood began | CONFIRMED | S9, published 2025-07-11; the headline says the county did not alert all cellphones |
| 28 | Kerr County re-run: 39 records, 12 naming Kerr County, all from the weather service, first at 06:14 UTC | CONFIRMED | S1 query re-run: identical |
| 29 | H.R. 5154: last action 2025-09-05, referred to subcommittee | CONFIRMED | GovInfo bill-status file (the congress.gov demonstration key answered 429) |
| 30 | H.R. 5154 "would require a FEMA report per authority" | CORRECTED | Bill text: the annual report covers, per authority, training, testing and exercises, operating procedures, coverage and opt-out rates; it does not require counts of live alerts |
| 31 | H.R. 4669: ordered reported 2025-09-03; would require a GAO study | CONFIRMED | GovInfo bill-status file and bill text, section 412; no later action recorded |
| 32 | July 2026 FCC proposal contains no originator performance reporting | CONFIRMED by keyword search only | S20 full text (published 2026-07-31) searched for reporting and performance terms; the 187,000-character text was not read in full |
| 33 | Today's FCC notice "extends carrier logging" | CORRECTED | S20: a Paperwork Reduction Act notice asking for comment on extending approval of the existing logging collection (OMB 3060-1126); comments by 2027-02-19; logs go on request to the FCC, FEMA and emergency agencies |
| 34 | Newest filing in the FCC docket is the 2026-12-15 ruling on shark attacks | CONFIRMED | FCC public filings API for proceeding 15-91; DA 26-1341 PDF |
| 35 | "Nobody publishes the join" | CORRECTED | No published join found in the searches listed below; WarnText's manifest does publish a national count of authorities with real alerts (1,269), so the wording is now "none found" and the numerator is noted |
| 36 | No testimony, letter, audit recommendation or issue asks for this table | CONFIRMED as "none found" | Searches listed below; absence only |
| 37 | 909 listed IDs with no archived record; 985 with no non-test-coded alert | CONFIRMED | Recount: 909 and 985 exact (910 and 986 before crediting the weather service) |
| 38 | 1,058 (47.4%) with no real alert; range 984 to 1,070 | CONFIRMED against the package | Package `definition_ladder.csv`; recount under WarnText's test coding: 1,055 |
| 39 | 1,040 under the analyst's own wording rule | UNSOURCED | Script not in the repository |
| 40 | 20 archive IDs not on FEMA's list; 17 with real alerts | CONFIRMED | Recount: 20 and 17 |
| 41 | 12 listed IDs whose name appears as sender under another ID; 94 IDs with more than five sender names | CONFIRMED against the package | Package `summary.json`; not re-run (sender names are not in the WarnText tables used) |
| 42 | 225 of 770 county IDs (29.2%) covered by another sender; 11 of 11 in Oklahoma; 1 of 60 in Iowa | CONFIRMED against the package | Package README and `coverage_test.json`; not re-run |
| 43 | 73 IDs with only test-worded alerts under real codes | CONFIRMED against the package | Package `summary.json`; recount under WarnText's coding: 70 |
| 44 | "Ever" 47.4%; "last 24 months" 64.2% | CONFIRMED | Package; recount 47.3% and 64.1% |
| 45 | "FEMA sends monthly proficiency messages to a separate environment" | CORRECTED | S18: alerting authorities are required to perform monthly proficiency demonstrations in the technical-support environment |
| 46 | WarnText 0.2.4: 35,255 alert rows, 49,615 test rows; CSV and Parquet; weekly; shipped today | CONFIRMED | S12 manifest (version 0.2.4, retrieved 2026-12-21), file list, dataset last modified 2026-12-21 17:04 UTC |
| 47 | WarnText: data under OpenFEMA terms, code Apache-2.0 | CONFIRMED | S12 data card and repository licence |
| 48 | WarnText: 1,208 downloads, 0 likes, 0 stars | CONFIRMED | S12 dataset API and repository API |
| 49 | WarnText has no authority table and no rows for IDs that never sent | CONFIRMED | S12 file list and manifest; no open issue or discussion asks for one |
| 50 | "WarnText could add the table in a day [V-R]" | NOT SUPPORTED BY SOURCE | The package shows a group-by reproduces the counts; the one-day figure is an estimate. Relabelled INFERENCE |
| 51 | National Risk Index zip 25 MB; Census gazetteer 142 KB | CONFIRMED | S21, S22 headers: 24,966,535 and 141,679 bytes |
| 52 | Iowa Environmental Mesonet timed out | SOURCE UNREACHABLE | S16: no answer in 45 seconds; not needed for this version |
| 53 | Colorado state page | SOURCE UNREACHABLE | S28 answered 403; not worked around |
| 54 | A 9News county map of IPAWS use | SOURCE UNREACHABLE | Search result only in the earlier reviews; site refused them; not retried |
| 55 | The Warn Room offers paid evaluations | CONFIRMED in part | S29 lists training, research evaluations and consulting; prices are not on the page read |
| 56 | Vendors publish no cross-agency figures | UNSOURCED | First analyst's search result; the fact-check's three indirect searches (Crossref twice, Hacker News) found nothing and are poorly suited to the question |
| 57 | OK FireWarn README says local alerts are relayed through state agencies | CONFIRMED | S14 README |
| 58 | Registered content audit; Albany group study of message content | CONFIRMED | S26 registration record; S27 Crossref record |
| 59 | Regional atlas: nine jurisdictions; published 2026-12-11; pulled every non-weather-service message (84,608); handles state relays; lists local agencies that sent only tests | CONFIRMED | S13 page and Zenodo record |
| 60 | Regional atlas: 5 views, 4 downloads | CONFIRMED | S13 Zenodo record statistics |
| 61 | Phone Alert Atlas: national map since January 2025, single pull | CONFIRMED | S15 page: pulled 2026-10-28 |
| 62 | 426 code hits for the dataset name | CORRECTED | 427 on 2026-12-21; 426 was the 2026-12-18 figure |
| 63 | Accessibility audit of the archive exists | CONFIRMED | S25 folder listing |
| 64 | Non-U.S.: official bodies publish activations; no independent atlas found | UNSOURCED | Search result only; no page opened. Four repository searches found no independent atlas |
| 65 | GAO window reproduced as 246 IDs against 236 | CONFIRMED | Package `wea_summary.json`; recount 245 |
| 66 | 258 under the analyst's looser rules; 1,105 of 2,184 (50.6%) | UNSOURCED | Scripts not in the repository |
| 67 | 1,076 of 2,184 (49.3%) with a real non-missing-person phone alert | CONFIRMED | Package; recount 1,077 (49.3%) |
| 68 | About 140 requests; 17 MB stored; 370 MB transferred | CONFIRMED against the package | Package README |
| 69 | "The full analysis runs in 9 seconds on a laptop [V-R]" | UNSOURCED | Not stated in the package |
| 70 | Yearly record counts equal the server's for all 15 years | CONFIRMED against the package | Package README and `server_counts.json`; two years re-checked on the server |
| 71 | Agreement with WarnText on all 1,244 IDs | CONFIRMED | Recount: 1,244 listed IDs with a real Alert row |
| 72 | Texas: 180 listed IDs, 92 with no real alert | CONFIRMED | S3 parse: 180; recount: 92; package `by_state.csv` |
| 73 | Texas session convenes 2027-01-12 | CONFIRMED | S24 |
| 74 | Second reviewer put "nobody used it" at about 45% | CONFIRMED | `../03-kill-screen/K01-second-opinion.md` |
| 75 | 177 IDs sending a real alert in 2019; 598 in 2026 | CONFIRMED against the package | Package `summary.json` (all IDs, listed or not); recount 176 and 601 (598 of them listed) |
| 76 | Median county population 33,448 against 58,532; 34 of 789 in high-risk counties, 26 covered, 8 remain | CONFIRMED against the package | Package `nri_join.json`; not re-run |
| 77 | Of 1,618 IDs listed since January 2022, 674 (41.7%) have no real alert | CONFIRMED | 1,618 from the archived copy; recount 673 (41.6%) |
| 78 | Weather service limited its feed from July 2023 | CONFIRMED | S17 notice dated 19 July 2023, effective on or after 20 July 2023 |
| 79 | Score 2.75 on the mission weights | CONFIRMED | `../00-mission/brief.md` weights: 0.25, 0.25, 0.25, 0.10, 0.10, 0.05 |
| 80 | FEMA recertification not launched; no launch found since | CONFIRMED as "none found" | S8; one web search found plans but no launch |
| 81 | "FEMA has no mandate to report use"; "GAO has not been asked again" | UNSOURCED | No source given; relabelled INFERENCE and reworded as "none found" |

Totals: 81 rows. 63 CONFIRMED (of which 9 against the package only, 3 as "none found", 1 by keyword search only and 1 in part); 7 CORRECTED; 1 NOT SUPPORTED BY SOURCE; 4 SOURCE UNREACHABLE; 6 UNSOURCED (rows 39, 56, 64, 66, 69, 81).

Searches for counterexamples to the "nobody" claims, all on 2026-12-21:

- **A published national count or join.** OpenAlex, three queries (alerting-authority usage; never sent; adoption analysis): nothing relevant. Zenodo, "IPAWS": 8 records, of which WarnText and the regional atlas are the only relevant ones. GitHub: repositories matching "IPAWS" (60), "alerting authorities" (175, unrelated) and archive-analysis terms (61); code search for the list page's URL (12 hits, none an analysis) and for the dataset name with "alerting authorities" (5 hits, all in the accessibility audit). Hacker News, three queries: nothing. One web search: the newest figure returned was GAO's; it also surfaced a 2014 Georgia Tech survey of alert authorities, which is older. One Firecrawl search: nothing relevant. Partial counterexample: WarnText's manifest field `authorities_with_real_alerts` (1,269).
- **Someone asking for the table.** One web search (testimony, letter, recommendation): none. Federal Register API, "alerting authorities" with IPAWS since June 2026: one document, the July proposal. GovInfo search of hearings, committee reports and GAO reports for 2026: two committee reports on other alerting bills. GitHub issue search: 4 hits, none a request. WarnText's 18 repository issues and 5 dataset discussions: none asks for an authority table.
- **Non-U.S. independent atlas.** Four GitHub repository searches (FR-Alert, NL-Alert, ES-Alert, cell-broadcast archive terms): home-automation integrations only.
- **Vendors publishing cross-agency figures.** Two Crossref queries and one Hacker News query: nothing; these channels are a weak test.

Residual concerns:

1. The county-coverage, identity, sender-name and hazard-join figures (rows 41, 42, 76) rest on the replication's output files alone. The fact-check did not repeat the 370 MB raw pull, so an error in the replication's coverage or polygon logic would not have been caught.
2. The analyst's own recount figures (1,040; 1,105; 258; 50.6%) have no script in the repository. They should be dropped or the scripts added before anything is published.
3. The 2019 and 2026 phone-alert shares are not like for like: GAO counted 1,372 authorities as of 2019, the new figure counts 2,184 currently listed IDs that have ever sent, and IDs are not agencies. "Up from 17.2% to 49.3%" is a comparison of two differently built ratios.
4. Every "none found" claim is an absence in a limited set of searches (three web searches in total for the fact-check). Private newsroom pipelines, FEMA's login-only tools and vendor reports were not examined.
5. The test-versus-real rule moves the headline by about four points, and the replication truncated message text when pulling; WarnText's independent coding agrees within 3 IDs, which limits but does not remove that risk.
6. Whether the July 2026 FCC proposal contains any originator reporting was tested by keyword only.
7. OpenFEMA's terms restrict use to "statistical research or as a reporting record" and let FEMA rescind use; a per-ID public table that names agencies sits closer to the edge of those terms than aggregates do. This is a reading of the terms, not legal advice.
8. Access limits recorded and not worked around: gao.gov 403; Colorado state page 403; congress.gov demonstration key 429 (bulk files used instead); Iowa Environmental Mesonet timeout; OpenFEMA 503 on unwindowed and per-year non-weather counts.
