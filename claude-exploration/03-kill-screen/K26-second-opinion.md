# K26 second opinion: running record of federal health datasets that miss their own update schedule

**Verdict: NARROWER (confidence: medium-high).** The running record does not stand as a project. Only 2 of the 13 recently stopped CDC datasets are clear unexplained pauses, and the schedule field the tool depends on is disappearing. What stands is a short data note, buildable in one to two weeks, partly from archived catalog copies the first review did not find.

Checked 2026-12-21. VERIFIED = opened or computed today. EXCERPT = search excerpt only. INFERENCE = my reasoning.

## 1. Existing or in-progress solutions

| Name | What it covers | What it leaves open | Status |
|---|---|---|---|
| CDC's own dashboards | The COVID-19 and flu vaccination dashboards now state a schedule: third Wednesday of each month | Not carried into most of the dataset records | VERIFIED: https://www.cdc.gov/covidvaxview/weekly-dashboard/index.html |
| CMS Provider Data Catalog | "Data Updates" log of what was refreshed, plus a next-update date on some records (33 of 239) | CMS quality data only | VERIFIED: https://data.cms.gov/provider-data/dataset/bzsr-4my4 |
| SHADAC, University of Minnesota | Marks major federal health surveys as on time, late or overdue for 2025 | An article (updated 2025-12-18), not a feed | VERIFIED: https://www.shadac.org/news/federal-health-survey-data-releases-landscape-2025 |
| USAFacts Data Source Dashboard | Says it lists release frequency and notes delayed releases and removed pages | Only the data USAFacts uses; I could not read the embedded table | VERIFIED page text: https://usafacts.org/data-source-dashboard/ |
| dataindex.us | 375-entry terminations tracker (last updated 2026-10-05), collection checkups; says it is building tools to track a broad range of changes | No cadence check visible; the "New Data Releases" section is still commented out of the page | VERIFIED: https://dataindex.us/ |
| Binoc, Harvard Library Innovation Lab | Open-source dataset differ, v0.3.0 (November 2026) | No hosted feed and no announced date | VERIFIED: https://github.com/harvard-lil/binoc |
| data.gouv.fr (France) | The national portal's API returns an "update fulfilled in time" flag for each dataset | France only | VERIFIED: https://www.data.gouv.fr/api/1/datasets/ |
| DatosVivos (Colombia) | Daily check of about 25,000 datasets against declared frequency; its README says 71 percent are out of date | Colombia only | VERIFIED README: https://github.com/jsricop/DatosVivos |

I found no live equivalent for U.S. health data. INFERENCE: France and Colombia show that the mechanical part is routine. The hard part is the human review.

## 2. What is already public about the finding

- The January 2026 Annals audit reported 38 of 82 frequently updated CDC databases paused, and a December 2025 recheck found one updated. NBC, BMJ and others covered it. EXCERPT.
- Scientific American reported that some have since resumed. EXCERPT.
- Twelve works cite the audit in OpenAlex. None of the titles is a follow-up count. VERIFIED.
- **What would be new:** a count of how many resumed, and the loss of the schedule field described in section 4. One targeted search found no report of the latter.

## 3. Demand

**For.**
- The Annals authors asked CDC to show update status, reasons for pauses and the next expected date (EXCERPT, January 2026).
- A Delaware Journal of Public Health paper (October 2026) recommends documenting changes and keeping historical releases. VERIFIED abstract (PMC13712906).
- By hand in 2025 and 2026: the Annals team and SHADAC.

**Against.**
- These requests are addressed to the agencies, not to outsiders.
- I found no named organization asking for a third-party cadence ledger, and no bill or congressional letter on the point.
- The public issue list for the HHS open data plan contains no request about update schedules in its titles. VERIFIED: https://github.com/HHS/living-hhs-open-data-plan/issues
- Developers are complaining about something else: the retirement of HealthData.gov broke their pipelines. VERIFIED: https://github.com/NAU-CCL/Epymorph/issues/332

## 4. The data test

**(a) Today's count.** Socrata discovery API, 1,103 datasets on data.cdc.gov.

| | Declare it | Overdue by more than 3 cycles plus 14 days | Of those, last updated 2025-26 |
|---|---|---|---|
| Any numeric cadence | 199 | 70 | 13 |
| Daily to monthly | 116 | 51 | 11 |

**(b) Hand review of all 13 recent ones.** I read descriptions, newest observation dates and related CDC pages.

| Reading | Count | Datasets |
|---|---|---|
| Unexplained pause | 2 | Two provisional COVID-19 death files (yrur-wghw, mpx5-t7tu): declared weekly, last updated 2026-09-17, while a sister file was updated 2026-12-17 |
| Unclear | 2 | RSV pharmacy doses (52ds-xw49), possibly seasonal; NCHS Rapid Surveys (p89x-xx88) |
| Archived, with a notice and a successor | 2 | Two wastewater files (2ew6-ywp6, g653-rqe2) |
| Replaced by a newer file | 3 | k87d-gv3u, g57i-yx3r, mcvh-596h (INFERENCE from matching titles) |
| Quarterly series replaced by a twice-yearly one | 1 | wpti-gvdi; SHADAC says the survey's website announced it |
| Programme finished | 2 | Provider Relief Fund, Coverage Assistance Fund |
| Wrong cadence label | 1 | 367e-pucc: labelled monthly, described as twice-yearly |

"Unexplained" means only that I found no notice in the dataset description or on the NCHS pages I read. The NCHS page points readers to CDC WONDER for updated figures.

I also read 24 older overdue records. Four carry a clear notice. Nineteen look finished or replaced (INFERENCE, mostly closed COVID-19 programmes and past flu seasons). One, provisional birth and death counts (hmz2-vwda), is unclear. Across all 70, only 6 descriptions say plainly that updates have ended.

**The timestamp misleads in the other direction too.** A nursing-home file (tscn-ryh9) is labelled weekly and stamped 2026-11-24, but its newest survey week is 2026-03-29. A metadata-only monitor would call it current.

**(c) Change since 2026-12-18.** The first review found 112, 48 and 11 for the daily-to-monthly row. I find 116, 51 and 11. The small difference comes from which metadata fields are read. The recent count did not move in three days.

**Correction to the first review.** It said cadence history must be collected prospectively because per-dataset pages were not archived. The Internet Archive holds copies of the whole catalog file (data.cdc.gov/data.json) for 18 different months from March 2024 to November 2026. I compared six of them with the live file.

| Catalog copy | Entries | Declare daily to monthly | Overdue, 3 cycles plus 14 days |
|---|---|---|---|
| 2025-01-23 | 1,312 | 140 | 62 |
| 2025-10-30 | 1,359 | 140 | 103 |
| 2026-07-13 | 1,417 | 152 | 94 |
| 2026-08-09 | 1,384 | 86 | 36 |
| 2026-10-02 | 1,392 | 87 | 0 |
| 2026-11-02 | 1,393 | 88 | 29 |
| 2026-12-21 (live file) | 1,416 | 106 | 6 |

**What broke.** The last column is not a reliable history. The "modified" date in this file moves when anyone edits the description, not only when data arrive. Bulk edits around 2026-09-09 and 2026-12-14 reset it, which is why the count falls to 0 in October and 6 today, while the Socrata data timestamp gives 51 today. Archived copies therefore give only a floor for overdue counts. The declared-schedule column does not have this problem.

The October 2025 copy has 1,359 entries, the same number the Annals team is reported to have reviewed. Of 74 records then overdue but modified in the previous 15 months, 33 have a later data timestamp today, 40 do not, and one has left the dataset list. The 33 include the two archived wastewater files, so this overstates real resumptions.

**The most interesting result.** Between the 2026-07-13 and 2026-08-09 copies, 67 daily-to-monthly records lost their declared frequency.
- All 67 list CDC's vaccination-coverage team as contact. In the August copy, all 67 carry modification dates of 2026-07-30 or 2026-08-03.
- 55 of the 67 were overdue by their own schedule in July.
- 54 still show no frequency in any field today. Data in 16 of those 54 has been updated since mid-July.
- Overdue records fell from 94 to 36 between those two copies. Most of that drop is these 55 losing their label, not data resuming.

The records give no reason. A harmless explanation is available: the team's dashboards now describe a monthly schedule, and many of the records cover past seasons. No motive should be implied.

**(d) Other HHS portals.**
- HealthData.gov was retired on 2026-12-10. VERIFIED: https://healthdata.gov/
- Its replacement, the HHS Data Inventory (10,483 records), lists 1,125 data.cdc.gov records, and **none carries an update frequency**.
- data.cms.gov does declare cadence. A naive count over the inventory gives 2,735 of 3,688 overdue, which is meaningless because each past edition is a separate record. Collapsed into 159 series in the live CMS catalog, 13 are overdue, and most look like closed programmes. I did not review them by hand.

**(e) Hosted feed.** None launched and no date found on the dataindex.us or Harvard pages.

## 5. Timing and durability

- CDC could end the need by filling in one field or posting notices. dataindex.us says it is building change-tracking tools; I found no date.
- The larger threat is the reverse. As labels vanish, there is no declared schedule to measure against, and the most contested datasets drop out first.
- Possible hooks: the NCHS mortality page's next scheduled update (2027-01-07) and the first anniversary of the audit (2027-01-26).

## 6. Risks

- "Removed the schedule" can read as an accusation. The note must quote the records, give the harmless explanation and avoid motive.
- Two unexplained pauses is too few to sustain a public tracker, and each status needs human judgement that goes stale.
- Archived copies are irregular, so dates of change are ranges.

## 7. Verdict, size and scores

**The version that stands:** a reproducible note and open dataset, built from the archived CDC catalog files. It would show which records gained or lost a declared schedule and when, a floor for how many were overdue, and a hand-reviewed status for the recent cases. A trustworthy history of actual data updates can only be collected from now on, through the Socrata API. Offer the code and the ongoing check to dataindex.us or the Annals authors rather than running a site.

**Size:** a short release of one to two weeks. Most of the counting was done in this session. It is not a main project.

| Criterion | Score | Reason |
|---|---|---|
| Impact | 2 | Clarifies which data can be trusted as current; restores nothing |
| Gap | 3 | No live U.S. equivalent and the label finding looks new, but the audit, SHADAC and others cover much of the ground |
| Recognition | 3 | A plausible health-trade follow-up to a national story |
| Adoption | 2 | No one found asking for it; most likely users can repeat it |
| Sophistication | 2 | Comparing catalog files plus manual review |
| Feasibility | 5 | Public files, no cost |

Weighted: **2.65**. This does not beat the leader at 3.34.

## 8. What was not checked

- Full text of the Annals paper (figures come from excerpts).
- STAT's tracker: its robots file names AI crawlers, so I did not open it.
- The USAFacts table, the 33 older overdue records not hand-reviewed, and the CMS series.
- The other 12 archived months.
- Private roadmaps of dataindex.us, the Harvard lab or the American Statistical Association.

## 9. Search log

- WebSearch, 6 of 6: paused-dataset follow-ups; HealthData.gov retirement; bills and letters on notices; the September 2026 COVID-19 death files; hosted monitors planned for 2027; removal of update-frequency fields.
- Firecrawl, 2 of 2: a U.S. status page; a French freshness dashboard.
- GitHub, 11 searches (6 repository, 3 issue, 2 code), plus direct reads of harvard-lil, HHS, GSA, NAU-CCL, jsricop and jtouley repositories.
- Hacker News, 4 queries. OpenAlex (topic searches rate-limited; citation list worked), Semantic Scholar, Crossref, Europe PMC, DataCite, Harvard Dataverse, Hugging Face, NIH RePORTER, NSF awards. Nothing equivalent found.
- Data: Socrata catalog and per-dataset APIs, data.cdc.gov/data.json, HHS Data Inventory, data.cms.gov/data.json, CMS provider catalog, Internet Archive index and six catalog copies. About 90 MB in total.
- One access problem: the Internet Archive was briefly offline for one query.
