# K01 second opinion: IPAWS usage atlas and event timelines

**Verdict: NARROWER (confidence: medium-high).** The wedge as a standing "atlas and timeline site" does not hold: its two halves are each a small query over data that others already package, and three more public projects on the same archive appeared between September and December 2026, one of them a regional "Emergency Alert Atlas" published seven days ago. What stands is a one-time, carefully caveated national authority-usage data release (with enrolment cohorts and state-relay resolution), best delivered as a contribution to WarnText or a newsroom, not as a new product. It is a four-to-six-week data note, not a six-month engineering project.

Research date: 2026-12-18. Labels: VERIFIED (opened today, URL given), INFERENCE, SPECULATION. "First analyst" means `K01-emergency-alert-accountability.md`.

## 1. New existing or in-progress solutions (not in the first sweep)

| Name / URL | What it does | Last activity | Covers of the wedge | Leaves open | Opened? |
|---|---|---|---|---|---|
| NoVA Emergency Alert Atlas (Keystone GIS), doi:10.5281/zenodo.25090885, https://keystonegis.com/datasets/nova-emergency-alerts-day163.html | Every IPAWS message for nine Northern Virginia jurisdictions since 2012, classed by sender, channel and language, joined to tract-level limited-English population; states which local agencies "originated only tests"; date animation; says local opt-in systems are outside IPAWS | Published 2026-12-11 ("Day 163" of a daily series); Zenodo shows 5 views, 4 downloads | The atlas concept end to end, for one region, including the never-sent finding, Spanish and population | National coverage; authority-list join; cohorts | Yes (Zenodo API; page via WebFetch summary) |
| WarnText fields `cog_id`, `organization`, `authority_type`, `channel_wea`, `languages`, `counties`; packaged `alerting_authorities.csv`, https://github.com/obadaKraishan/warntext | The corpus already joins every message to FEMA's authority list and ships a dated copy of that list | v0.2.3, 2026-12-14 | The atlas join is a group-by plus anti-join on files WarnText already publishes | A published per-authority table; never-sent list; population; next-day freshness (weekly builds) | Yes (README, schema, fields.csv, CSV tables) |
| OK FireWarn (University of Oklahoma IPPRA Labs), https://github.com/ippra/okfirewarn | Live static site: NWS Fire Warnings from IEM plus wildfire WEAs from the IPAWS archive on one map and timeline, minute-by-minute playback, three-hourly refresh | Created 2026-09-16, pushed 2026-10-05 | The "IPAWS alerts plus IEM warnings on a timeline" pattern, built by an academic institute | One state, one hazard | Yes (README) |
| Phone Alert Atlas, https://vis772.github.io/phone-alert-atlas/ | National map of every WEA in the archive since January 2025 with ZIP lookup, time windows and CSV export | Data pulled 2026-10-28; pushed 2026-11-06 | Public national WEA map and place/date lookup | Per-authority usage; NWS join; no refresh | Yes |
| Central Alert Repository (Global Weather & EAS Society), https://alerts.globaleas.org/search | Hobby archive of EAS messages, searchable by originator, event and county FIPS; JSON API; mobile apps; 125,167 results shown | Live, copyright 2015-2026 | County search of broadcast alerts | WEA, per-authority statistics, date filter | Yes (WebFetch summary) |
| FEMA "IPAWS Adoption by County Map (As of 2026)" on the authority-list page (URL in the first analyst's notes) | Static county map of authorization; image file name references November 2026 | 2026 | County authorization layer, official | Usage | Yes (WebFetch summary) |
| IEM `vtec_events_byugc`, https://mesonet.agron.iastate.edu/json/vtec_events_byugc.py?ugc=TXC265&sdate=2025-07-03&edate=2025-07-06 | One call returns all NWS warnings for a county and date range; returned the 06:14Z Kerr County flash flood warning | Live | The NWS half of any timeline | Local alerts | Yes (ran it) |
| California State Auditor report 2025-114, https://www.auditor.ca.gov/reports/2025-114/ | Zone-by-zone WEA review of the Palisades and Eaton fires; the page says the auditor "relied on IPAWS data" published by the county | 2026-12-01 | An official event timeline built by hand from IPAWS data | One event | Yes (first 100,000 characters via WebFetch summary) |

Also seen: 9News "Colorado counties are inconsistent in using emergency alerts", described in search results as an interactive county map of IPAWS use (the site returned 403; SEARCH-RESULT ONLY, date unknown). Abroad, the official bodies publish the usage record themselves: France lists each FR-Alert on fr-alert.gouv.fr, and Spanish press reports official ES-Alert counts by region (for example 66 activations in Catalonia since November 2022) (SEARCH-RESULT ONLY). No independent atlas was found in either country. Nothing relevant on ArcGIS Online (active-alert layers only), Hacker News, arXiv, Crossref or NSF awards (one adjacent 2026 RAPID award on layered flood warnings in Texas, award 2638446, is survey-based).

INFERENCE: the archive is now easy enough to work with that small teams and automated pipelines produce a new public artefact on it roughly monthly. None of the ones opened has more than seven GitHub stars.

## 2. Is the headline already public?

Already public (VERIFIED unless noted): GAO's 2019 "less than 20 percent" figure; FEMA's list (2,230 on 2026-12-07 per the first analyst); the WarnText card's "35,153 real alerts from 1,269" authorities; a nonprofit audit's 13.9% Spanish share among non-national senders (https://github.com/ideafe/three-senses/tree/main/research/ipaws-archive-audit-2026); named Northern Virginia agencies with only tests (row 1); Texas authorization gaps (NBC) and Helene (CBS) per the first analyst.

Not found after two targeted web searches (one extended) and the channels in section 9: any published national count of listed authorities with no real alert. The first analyst's "986 of 2,230" is therefore unreported as a sentence, but it is the difference of two public numbers. I reproduced it on WarnText's own list snapshot: 936 of 2,177 (43.0%) have no real "Alert" message (VERIFIED computation).

What would be new, from checks I ran today on WarnText v0.2.3 and Internet Archive copies of FEMA's list (1,631 IDs in January 2022, 1,917 in December 2024):
- Of 1,618 authorities listed since at least January 2022 and still listed, 615 (38.0%) have no real alert in the archive and 878 (54.3%) have none since 2024-01-01. Among those first seen after December 2024, 66% have none. So recent enrolment explains only part of the headline. VERIFIED computation; interpretation INFERENCE.
- 3,063 counties appear in at least one real non-NWS WEA; 2,068 once alerts about people are excluded; 1,193 in a WEA from a Local-type sender. VERIFIED computation.
- A documented confound: the OK FireWarn README states that Oklahoma county and city wildfire WEAs are "relayed through" two state agencies. INFERENCE: an authority can alert without its own ID appearing, so any per-agency "never sent" label is unsafe until relays are resolved.

No Spanish-language search was run on the headline itself.

## 3. Demand

**For.** (a) Done by hand in 2025-2026: NBC 5 Investigates (2025-07, 2025-09, 2026-07), ProPublica (2025-08), per the first analyst; the California State Auditor using IPAWS data (2026-12-01); a nonprofit's archive audit, whose author organisation filed in FCC docket 15-91 on 2026-09-14 and 2026-10-08 (VERIFIED filer list; that the filings cite the audit is INFERENCE); a university lab (OK FireWarn). (b) The closest thing to a stated need: the January 2026 CRS primer says "It is unclear, given the available data, how many alerting authorities are trained in writing effective alerts" or exercise regularly (https://www.everycrsreport.com/files/2026-01-15_R48363_88a5472042e0cc5e77080176a09fe4098474f249.html, VERIFIED).

**Against.** (b) Still no testimony, letter, audit recommendation or issue asking for this tool; the auditor's alert recommendations concern standards and guidance, not usage reporting (visible portion only). (c) Users appear served: one OpenFEMA call plus one IEM call gives a timeline; official reviews add data an outsider lacks (the auditor used county zone maps and fire-tracking data); WarnText ships an Excel workbook filterable by county and date. (d) Attention signals for comparable work are near zero: WarnText has 0 stars, 0 likes and no outside issues or discussions (about 1,015 downloads, possibly automated); the NoVA atlas has 5 views. Precedents in this domain that stalled: a 2021 Kaggle dump and several viewers (first analyst). Volunteer datasets that professionals did adopt elsewhere, such as the COVID Tracking Project, had a team and filled a void officials left during a crisis (RECALLED, not opened today).

**First five users (INFERENCE).**
1. NBC 5 Investigates (Dallas-Fort Worth), investigative data reporter: usage is the follow-up to their authorization stories; needs reproducible code, dated list snapshots and a Texas subset they can re-derive from OpenFEMA.
2. ProPublica, reporters on the 2025 IPAWS story: a national denominator; needs a methods note, raw files and relay caveats they can test.
3. CRS, analyst for report R48363: a citable figure for the next update; needs a DOI, neutral wording and full provenance. An unaffiliated developer's site is unlikely to be cited directly; a Zenodo record or WarnText table is more plausible.
4. A state alerting coordinator (Texas Division of Emergency Management or Colorado DHSEM, which keeps a county status map): a list of authorized but inactive authorities for training; needs correct relay handling and monthly refresh. They may already see this in FEMA's login-only tools (not checked).
5. The WarnText maintainer and warning researchers: an authority-level table as a pull request; needs tests and schema fit.

## 4. Timing and durability

- Redundancy risk within 12 to 24 months is high. WarnText could publish an authorities table in a day; FEMA updates its list about monthly and could add a last-alert column (SPECULATION); the REACT Act would require per-authority reporting but is not enacted (first analyst). H.R. 4669 was still awaiting House floor action per a July 2026 CRS report (SEARCH-RESULT ONLY).
- Upstream: the OpenFEMA dataset record shows no deprecation fields set and a refresh on 2026-12-19 (VERIFIED, https://www.fema.gov/api/open/v1/OpenFemaDataSets). Risks: FEMA's right to rescind use (first analyst); a third party reports 403 from some data-centre address ranges (VERIFIED as their statement, not tested).
- Hooks in the next six months: second anniversary of the Los Angeles fires (2027-01-07); the Texas regular session, for which 90th-Legislature bills are already filed (convening date not checked); the open FCC docket (bureau filings on 2026-11-04 and 2026-12-15, VERIFIED); hurricane season from 2027-06-01. The Kerr County anniversary (2027-07-04) falls just outside.

## 5. Risks to the developer

- **Unfair implication about a named agency** (highest): "no IPAWS alert" read as "did not warn". Reduce by publishing aggregates first, naming authorities only after relay and ID checks, no rankings, a correction channel, and the non-IPAWS caveat on every page.
- **Wrong label** from state relays, changed IDs or the test/real rule: hand-audit a sample before release and publish the error rate.
- **Terms**: OpenFEMA's research and reporting wording and rescission clause; keep the required disclaimer and credit, redistribute derived tables only.
- **Personal data**: sender addresses, and login-like values in a vendor `UserName` parameter (reported in https://github.com/kinnuworks/nadhir audit README, VERIFIED); drop both, and withhold alerts about people as WarnText does.
- **Misuse**: counts treated as a score could encourage over-alerting; avoid per-agency volume comparisons.
- **Political sensitivity**: FEMA's structure is under legislative debate, and local officials face scrutiny after deaths; keep event timelines to records and attribute everything.

## 6. Pre-mortem

1. **Nobody used it (about 45%).** Reporters kept running their own queries and did not rely on an unaffiliated site. Early signal: a draft table sent through public channels to the five users above draws no reply in four weeks.
2. **Absorbed or overtaken (about 30%).** WarnText, a newsroom, FEMA or another generated atlas published the same table. Early signal: an `authorities` table in WarnText's changelog, or Keystone-style atlases for more regions.
3. **Credibility failure (about 15%).** An agency labelled inactive had alerted through a state relay. Early signal: more than 5% errors in a 50-authority hand audit.
Remaining 10%: upstream access or loss of interest.

## 7. Verdict, the version that stands, scores

**NARROWER.** Drop the site and the timeline pages. Timelines are two public API calls, are done better by bodies with non-public logs, and carry the highest risk of misreading. What stands: a single versioned data release with a methods note, "IPAWS alerting-authority usage, 2012-2026": per-authority first and last real alert, WEA use, tests only, language blocks; enrolment cohort from archived FEMA lists; state-relay resolution from sender names and target areas; county-level coverage; a hand-audited error rate. Offer it upstream to WarnText and to the named reporters before any public launch. If the hand audit or the outreach fails, stop.

Scores for that version:
- impact 3: a denominator a professional niche lacks; the path to better alerting is indirect.
- gap 2: the national table is unpublished, but every ingredient is, and a regional atlas exists.
- recognition 3: one national story is possible on the cohort figure, but it is caveat-heavy and needs an event hook; trade and local press are more likely.
- adoption 3: usable without permission, no stated demand, and users will re-derive rather than trust.
- sophistication 2: joins plus entity resolution over about 2,200 names; relay resolution is the only hard part.
- feasibility 5: four to six weeks, under $20 a month.

This fails the developer's bar for technical credibility as a main project. It is defensible only as a short side contribution.

## 8. Not checked

Full text of the auditor's report beyond the first 100,000 characters; the 9News piece (403); FCC filings' contents (ECFS key rate-limited after the filer list); current status of H.R. 4669 and H.R. 5154 (congress.gov key rate-limited); OpenAlex (shared free budget exhausted) and Semantic Scholar (429), so academic work in progress rests on Crossref, arXiv, Zenodo and NSF only; FEMA's login-only portal; vendor products; foundation grant databases; job ads; the date of WarnText's list snapshot (2,177 rows against FEMA's 2,230); whether WarnText's test/real rule is right for the 74 tests-only authorities; county totals; Spanish-language coverage of the headline; commercial products beyond the first analyst's list.

## 9. Search log

- **WebSearch (9; 2 extended):** never-sent analyses; usage tracker or map; FEMA certification and REACT status; 2026 newsroom investigations (extended); NICAR/IRE/Big Local News; California auditor 2025-114; FEMA Act and GAO status; "which counties have never sent" tracker (extended); Texas 2027 prefiled alert bills.
- **Firecrawl (5):** FEMA "have sent" statistics; ES-Alert usage by region (ES); FR-Alert usage by department (FR); Alert Ready usage (CA); Central Alert Repository.
- **GitHub (13 searches, 7 repositories read):** repositories on alerting authorities, recent IPAWS, WEA, `IpawsArchivedAlerts in:readme`; code searches for the FEMA list URL, `cogId` with "never", archive plus mesonet, archive plus "alerting authorit".
- **Other APIs:** Hacker News x5; Crossref x3; arXiv x1; Zenodo x2; Hugging Face x8; NSF awards x10; OpenFEMA metadata x2; FCC ECFS (filer lists, then rate-limited); IEM x2; Internet Archive CDX x1 and two list snapshots; FEMA and ArcGIS Online directories x3; data.gov x2.
- **Pages:** FEMA list (WebFetch), FEMA program-status PDF, CRS R48363, auditor report, Keystone page, Central Alert Repository, Phone Alert Atlas; WarnText CSV tables downloaded (about 7 MB) and analysed locally.
- **Refusals recorded:** 9news.com 403; OpenAlex budget; Semantic Scholar 429; ECFS and congress.gov demo-key limits; the FEMA alerting-authorities parent URL returned 404 to curl.
