# K10 second opinion: state-portal sewage-overflow layer and reporting-gap audit

**Verdict: NARROWER (confidence: medium).** No one was found harmonizing the state portals, so the wedge is not killed by an incumbent. But its headline is weaker than the first review assumed: EPA itself publishes the list of 34 states it has allowed to delay sharing this data until 21 December 2028, and the gap in EPA's file is almost exactly that list. No request for a cross-state file was found, and local users already run their own single-state collectors. What stands is smaller: a time-boxed, reproducible reconciliation audit (state-published events against EPA's file, permit by permit, where both exist), a per-state status table, and open ingestion code. A maintained harmonized dataset should wait for a named user.

Review date: 2026-12-18. Labels: VERIFIED = opened today (URL given); INFERENCE = reasoned from verified facts; SPECULATION = guess. [OPENED] / [SEARCH-RESULT ONLY] as in the first review.

## 1. New existing or in-progress solutions

| Name and URL | What it does | Last activity | Covers of the wedge | Leaves open | Opened? |
|---|---|---|---|---|---|
| EPA, "Approved Alternate Phase 2 Compliance Deadlines". https://www.epa.gov/compliance/approved-alternate-phase-2-compliance-deadlines | Official table of approval memos. 34 states have a new deadline of 21 December 2028 for sharing all Phase 2 data with EPA (most signed 6 November 2025; Texas 28 January 2026; Vermont 15 January 2026; Michigan 13 May 2026). Rhode Island has one for construction stormwater only. A separate memo gives EPA's own reporting tools the same date. The page states extensions cannot go "beyond December 21, 2028" | Page updated 2026-12-01 | The "which states are missing, and why" half of the audit | Says nothing about how many events each state holds | [OPENED] page; Texas and EPA memos downloaded (text layer garbled, relied on the page) |
| EPA NPDES eRule Phase 2 Implementation Dashboard. https://edap.epa.gov/public/extensions/eRule_Phase2/eRule_Phase2.html | Shows, per state and report type, whether EPA's tool or a state-built tool is used and whether it is deployed | "Last Refresh: 12/14/2026" | Official per-state status for sewer overflow reports | Event counts; comparison with state portals | [OPENED] in a browser; text and refresh date read, charts did not render |
| National Sewer Spills. https://nationalsewerspills.com/ | Independent map of EPA's file. A search summary says it describes itself as not an EPA site, lists 5,148 events in 21 jurisdictions, and says absent states "report through their own programs" | Domain registered 2026-05-01 (VERIFIED, public registration record via rdap.org); no Internet Archive captures | The federal-file map. INFERENCE: it does not ingest state portals | The state layer and any comparison | [SEARCH-RESULT ONLY]; robots.txt excludes AI agents, not opened |
| csheaff/enviolations and its Hugging Face copy. https://github.com/csheaff/enviolations , https://huggingface.co/datasets/claysheaff/enviolations | One developer's 74-connector library that normalizes federal and state environmental compliance data into one database with a facility risk score. Its North Carolina connector ingests the state's public overflow-report layer as "violations" | Created 2026-04-27; last push the same day; 0 stars; dataset 0 likes, not modified since | One of the wedge's states, inside a different product | Texas, Maryland, New York, California overflow events; EPA schema; any audit | [OPENED] README, six connector files, dataset API |
| WWALS Watershed Coalition (Suwannee Riverkeeper) spill archive. https://wwals.net/pictures/spills/ | Automated pickup "each business day" of Georgia's Sewage Spills Report, kept as dated spreadsheet and text files; earlier copies obtained by open-records request | Files from 2026-01-02 to 2026-12-18 (2,059 Georgia links) | A persistent copy of one state's list, which the state shows for 30 days only | Other states; matching to EPA's file | [OPENED] index and one file |
| SkyTruth, monitor-jobs. https://github.com/SkyTruth/monitor-jobs | Scheduled jobs for the nonprofit's alert service, including a scraper of Florida's Public Notice of Pollution | Created 2025-10-30; pushed 2026-09-24 | One candidate state, all pollution types | Sewage-only extraction; other states | [OPENED] README and job list |
| Tampa Bay Estuary Program, sso-reporting. https://github.com/tbep-tech/sso-reporting | Parses Florida pollution notices for sewer overflows | Created 2024-12-04; pushed 2025-11-21 | Same Florida source, regional | Statewide and cross-state use | [OPENED] metadata only |
| Trinnex (consulting firm) state-law list. https://www.trinnex.io/insights/which-states-require-public-notifications-for-sewage-pollution-discharges | Snippet: 14 states require utilities to send sewage notifications | Undated in results | The legal-landscape table | Data | [SEARCH-RESULT ONLY] |

Also checked. A university journalism lab's student project already in the first review (Prathmesh-S/Harmful-Algae-Bloom) was re-read: it pushes EPA's overflow file to a shared sheet daily for a media-lab client, covers no state overflow portal, and is "transferred to the next cohort" (VERIFIED, README) [OPENED]. GitHub code search for the North Carolina layer name, California's flat-file path and Connecticut's file path found only the items above and one hackathon entry; none is a cross-state harmonizer [OPENED]. Hugging Face, Zenodo, Crossref, Europe PMC and NSF/NIH award searches found no multi-state event dataset and no grant for one; NSF award 2623281 (a one-year grant, $299,886, on ecosystem response to the Potomac spill) and NIH project DP2MD019355 (household exposure to sewer overflows) are users of such data, not builders [OPENED, API results]. Non-U.S.: Dutch and Spanish searches returned nothing relevant; the volunteer-run Top of the Poops site for Britain is live, with a media page (VERIFIED, https://top-of-the-poops.org/) [OPENED].

**Corrections to the first review (VERIFIED today).** Connecticut's event files run through 2026, not 2024 (https://portal.ct.gov/deep/municipal-wastewater/ct-sewage-right-to-know). Indiana's zip is labelled "2005 - 2016", so Indiana is not a live candidate. California's flat files are live and were regenerated on 2026-12-18 (SSO.txt about 50 MB; https://www.waterboards.ca.gov/water_issues/programs/sso/docs/index.php). Georgia shows only "the most recent 30-day period" (https://epd.georgia.gov/watershed-protection-branch/wastewater/sewage-spills-report). The Texas dataset's rows were last updated 2026-09-24 (Socrata metadata, https://data.texas.gov/d/8kc5-95uk).

## 2. What is already public about the headline finding

First review's headline: "EPA's national sewage-spill file lists 1,818 events for 2025; three state websites alone list 5,971."

- Already public: EPA's download page says the dataset "is currently in development and does not represent all sewer overflow and bypass events" (VERIFIED, https://echo.epa.gov/tools/data-downloads/sewer-overflow-download-summary). EPA's deadline page names every state allowed to wait until 2028. AP reported on 2026-03-10 that EPA extended the deadline "from 2025 to 2028" for a majority of states and that "about half of states" do not publicly report, from an AP "review of state reporting practices" (VERIFIED, wtop.com copy). GAO's page says EPA "expects to be fully implemented by December 2028" (VERIFIED via WebFetch, status updated February 2026).
- Reproduced today (my computation): 1,818 current 2025 events in EPA's file; Texas 4,184 and Maryland 1,026 rows for 2025.
- New in this review (my computation, VERIFIED on files opened today): of 7,080 event rows in EPA's file, 114 (1.6%) come from the 34 extension states, and 27 of those states have none. So the gap is the published extension list. Four authorized states with no listed extension (Connecticut, Missouri, Montana, North Dakota) also have no rows; INFERENCE: they may be covered by EPA's own tool extension, which I could not confirm from the dashboard.
- Would still be new: the numbers themselves, and any permit-level reconciliation. A first test for Georgia, 2026-11-18 to 2026-12-17: the state's list has 57 events (50 permit-day pairs), EPA's file 48 (42 pairs), and only 25 pairs appear in both. This is a naive match with known confounders (EPA's file lags by about a week, time zones, bypass events, different thresholds), so it is a lead, not a finding.

No report, hearing or letter stating the state-versus-EPA numbers was found in nine web searches.

## 3. Demand, for and against, and first five users

**For.**
- Done by hand in 2025-2026 (VERIFIED): AP's state-practice review (March 2026); the Georgia riverkeeper's daily archive (2026); the Tampa Bay program's Florida parser (2024-2025); the student pipeline for a media-lab client (late 2025). A South Carolina riverkeeper's annual overflow ranking and a Pennsylvania advocacy group's Philadelphia overflow report (October 2025) appeared in search results only.
- State legislatures are still adding notification laws: Washington's 2025 act (VERIFIED, https://www.pugetsoundinstitute.org/new-law-requires-sewage-spills-to-be-revealed-to-the-public-through-a-new-statewide-website/, which says the advocate behind it researched other states' laws by hand); 2026 bills in Connecticut and Massachusetts [SEARCH-RESULT ONLY].

**Against.**
- No explicit request for a cross-state file was found: no testimony, letter, audit recommendation, issue or job ad. GAO's recommendations are addressed to EPA.
- Every hand-built effort found is single-state and serves a local need; each group already has its own collector.
- AP did its own review and published no data; reporters re-verify at source.
- State definitions differ, so a harmonized roll-up cannot be summed or ranked safely; the natural national users know this.
- Precedent for neglect: the 74-connector library above, published openly in April 2026, has no stars or likes and no updates. The 2015 Maryland and Vermont repositories in the first review also died.
- Precedent for adoption exists only where a mandate produces uniform data (Britain). INFERENCE: the U.S. lacks that condition until Phase 2 completes.

**First five users (INFERENCE).**
1. AP climate and data reporters who wrote the March 2026 story. Why: anniversary follow-ups. Need: row-level links to each state source and a methods note.
2. WWALS Watershed Coalition, staff who run the Georgia archive. Why: learn whether Georgia's list and EPA's file agree for their basins. Need: per-permit matches they can check, and credit for their archive.
3. GAO Natural Resources and Environment analysts tracking GAO-23-105285 (status updated each winter). Why: an independent measure of how much state data reaches EPA. Need: official sources only, reproducible code.
4. Environmental Integrity Project or NRDC water staff. Why: state counts for comments and case context. Need: no rankings, clear definitions per state.
5. The university journalism lab's next student cohort and its media client. Why: add state layers to an EPA-only sheet. Need: stable identifiers and documented schema.

## 4. Timing and durability

- Redundancy: the rule caps extensions at 21 December 2028 (VERIFIED, EPA page citing 40 CFR 127.24). A further slip would need a new rulemaking, as in 2020 (INFERENCE). States may start sharing earlier; EPA's file grew from 17 to 24 jurisdictions in two years (first review). The existing national map could add state sources quickly (SPECULATION).
- A reconciliation audit does not expire in 2028: it becomes more useful as each state starts sending data (INFERENCE).
- Upstream risk: Georgia's 30-day window; Texas three months stale; EPA staff down about 23 percent (discovery notes). Archiving has value in itself.
- Hooks: 19 January 2027, first anniversary of the Potomac collapse [SEARCH-RESULT ONLY for the date]; GAO status update, likely early 2027 (INFERENCE from the December 2024 and February 2026 pattern); 10 March 2027, AP anniversary; 21 December 2027, one year before the cap.

## 5. Risks to the developer

- Accusation and misreading: all figures are self-reports; diligent reporters look worst; the federal gap is lawful. Use "reported", "not yet shared", never "hiding" or "violating"; publish no league table.
- Personal data: Georgia rows carry street addresses of spill sites; North Carolina and New York carry names or addresses (first review). Publish coordinates rounded or block-level, drop names.
- Secondary use: one 2026 repository describes an evidence framework for homeowner claims over sewage backups (darrow-ai-24/Sewage_block, description only). Address-level data invites lead generation; rounding reduces it.
- Terms: Maryland is public domain; Texas, North Carolina, New York, the Georgia archive and the Massachusetts archive state no licence. Link to sources, republish only derived tables where licence is unclear, and ask the two archives.
- Access: Tennessee and Washington refused automated requests (first review); do not work around them.

## 6. Pre-mortem

1. Nobody used it (about 50%). Early signal: a one-page state table sent to the five users above draws fewer than two concrete replies; no inbound citation within 60 days of launch.
2. Credibility eroded by non-comparable definitions or broken collectors (about 25%). Early signal: the Georgia match rate cannot be explained after two weeks of work; a source changes format in the first two months.
3. Overtaken (about 15%). Early signal: Texas or California rows appear in EPA's weekly file, or the existing map announces state sources.
Other causes, about 10%.

## 7. Verdict, the version that stands, scores

**NARROWER.** Build, in six to eight weeks: (a) a per-state table joining EPA's extension list, EPA's event counts and what each state publishes; (b) a permit-level reconciliation for states present in both sources, starting with Georgia, with every unmatched row explained or listed; (c) dated snapshots of ephemeral state lists; (d) open ingestors for Texas, Maryland, North Carolina, New York, Connecticut, California. Go on to a maintained harmonized file only if one named professional asks for it.

- impact 3: useful to a small set of reporters, watershed groups and oversight analysts; indirect path to decisions.
- gap 3: no harmonizer or reconciliation found, but EPA discloses the gap, a map of the federal file exists, and local users are served.
- recognition 3: regional or trade pickup is plausible on state-specific numbers; the national story has run.
- adoption 2: no documented ask; needs a champion.
- sophistication 2: collection, schema mapping and simple record linkage.
- feasibility 4: public files, under $30 a month.

## 8. What was not checked

- The content of nationalsewerspills.com (robots.txt) and the charts on EPA's dashboard (did not render), so no state's planned start date is known.
- The decoded text of the extension memos; bills in Congress (GovInfo rate-limited; one web search found only a funding bill, H.R. 5730).
- New York, Florida, Washington and Vermont data contents; the roughly 30 remaining states.
- Whether Illinois, Mississippi or Rhode Island publish state lists to reconcile.
- Job ads; newsroom methods notes beyond AP; The Conversation article (403).
- OpenAlex (daily budget exhausted) and Semantic Scholar (empty); scholarly coverage rests on Crossref and Europe PMC.

## 9. Search log

- **WebSearch (9 of 9; one extended):** National Sewer Spills sources; EPA file incomplete and 2028 extension; nationwide tally compiled from states; 119th Congress bills; inspector general, GAO or senators' request; advocacy-group state scorecards; new national tracker (extended); "How much sewage is spilled near you"; named data organizations harmonizing overflow data.
- **Firecrawl (5 of 5, no scrape):** National Sewer Spills; Dutch national overflow map (NL); Spanish national overflow map (ES); multi-state tracker; Trinnex state-law list.
- **GitHub (14 of 15):** repositories x6 (recent overflow, sewage spills, Texas terms, tracker or aggregator, one university organization, project name); code x8 (Vermont page, Florida notice path, Texas plus Maryland terms, North Carolina layer, California flat-file path, one civic-data organization, Connecticut path, EPA volume column).
- **Other APIs:** Crossref x3; Europe PMC x1; Semantic Scholar x2 (empty); arXiv x1; Zenodo x1; OpenAlex x5 (refused, budget); NSF awards x3; NIH RePORTER x1; Hugging Face x5; data.gov x1 (empty); Federal Register x2; GovInfo x5 (rate-limited); Hacker News x4; Internet Archive CDX x1; RDAP x1; Socrata x8.
- **Direct page and file checks (about 25):** EPA eReporting, implementation-plan, alternate-deadline, download-summary, What's New and dashboard pages; three EPA memos; EPA overflow zip; GAO page; AP article; California, Indiana, Connecticut, Georgia state pages; Georgia archive index and one file; Puget Sound Institute article; Top of the Poops; five GitHub repositories.
