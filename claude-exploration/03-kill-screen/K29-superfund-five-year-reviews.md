# K29: Structured record of remedy concerns stated in Superfund five-year review reports

**Verdict: KILLED (high confidence).** EPA has agreed, with dates, to work through the auditor's own list of 1,010 concerns and record a decision on each one. The server that holds the reports tells every automated client to stay out. No written request for the product was found. What is left is a records request and a small table.

Labels: VERIFIED = opened on 2026-12-21; INFERENCE = reasoned from verified facts; SPECULATION = untested.

## 1. The idea as tested

A pipeline over all public five-year reviews that extracts each stated concern, classifies it, links it to a site, tracks whether the next review resolves it, and is checked against the totals in EPA Inspector General Report 27-P-0008 (2026-12-01).

I read the audit PDF, not only its summary page ([full report](https://www.epa.gov/system/files/documents/2026-12/20261201-27-p-0008_cert.pdf)). All points in this list are VERIFIED:

- The 235 and 1,010 figures cover engineering controls only (caps, fences, signs, pumps, drainage). They do not cover every kind of concern.
- 125 of 1,284 reports held at least one official engineering-control issue. Capping (425) and fencing (235) make up most of the 1,010.
- The auditors call the 1,010 "potential issues", say the counting involved subjectivity, and describe the numbers as less definitive than the themes. Some looked minor.
- They used a document-review tool, a published keyword list, human coding with page numbers and text excerpts, and supervisory checks. The coded list went to EPA.

## 2. Existing solutions by category

**Government**

| Name | What it does | Leaves open | Opened |
|---|---|---|---|
| EPA corrective actions on 27-P-0008 (Appendix D of the audit) | EPA concurred with all four recommendations. It will assess the auditor's list and track decisions in a spreadsheet: by 2027-06-30 where the next review is already done, and on a rolling basis to 2029-12-31 for the rest. | No statement that the spreadsheet will be public | Yes |
| [EPA five-year review search](https://www.epa.gov/superfund/search-superfund-five-year-reviews) | Sortable index of reports. Its data file lists 7,189 documents in the collection, some of which are letters or memos. | Index only, no extracted content | Yes |
| Superfund Enterprise Management System | Tracks official issues internally. Headquarters sends regions yearly lists of unimplemented recommendations (per the audit). | No public issue-level export was found | Described in the audit |

**Academic and data repositories**

| Name | What it does | Leaves open | Opened |
|---|---|---|---|
| [Five-Year Review issue-resolution dataset and pipeline, 1993–2026](https://zenodo.org/records/22820805) | Its abstract claims 6,938 reports, 1,463 sites, 4,241 linked pairs of consecutive reviews, issue tables, and validation (83% accuracy on issue tables; linkage precision 0.98, recall 0.87). | **Withdrawn by its owner on 2026-09-27**, ten days after publication. The abstract covers formal issues, not unrecorded concerns. | Removal page and [DataCite metadata](https://api.datacite.org/dois/10.5281/zenodo.22820804) only; files not sought |
| [Oregon State University site scraper](https://zenodo.org/records/17595062) (2025-11-14) | Site-level facts and milestones | No review content | Metadata |

The withdrawn dataset is not usable today, so it does not kill the idea by itself. It does show that another team built the larger half of this pipeline three months ago. The reason for removal is given only as a retraction or withdrawal. A corrected version or a paper may follow (SPECULATION).

**Open source and independent developers**

| Name | What it does | Leaves open | Opened |
|---|---|---|---|
| [PNNL nepa-mcp, issue 57](https://github.com/pnnl/nepa-mcp/issues/57) (opened 2026-10-20) | Proposes nine Superfund research tools, including a document index covering five-year reviews | Still open; no concern extraction | Yes |
| [American Toxics](https://americantoxics.com) (code last pushed 2026-07-29) | Language-model map of Superfund sites for the public | No review-level tracking | Yes |
| [hearth](https://github.com/reclinerhead/hearth/issues/143) | Homeowner app; an issue proposed adding review dates and outcomes | Not a research dataset | Issue only |

**Commercial, newsroom, nonprofit and non-U.S.** Nothing specific to five-year review content appeared in seven web searches, three Firecrawl searches or eight GitHub repository and code searches. This is weaker than proof of absence, because I did not open commercial site-intelligence vendors one by one. Canada publishes a Federal Contaminated Sites Inventory (seen in its open-data catalogue, not opened).

## 3. Why has nobody done this?

- **Nobody noticed the problem.** False. The Inspector General did it by hand, and another team built the formal-issue half (VERIFIED).
- **Access is discouraged.** True. `semspub.epa.gov/robots.txt` disallows everything for all agents, and `cumulis.epa.gov` disallows all but one search engine (VERIFIED).
- **The public collection is incomplete.** True. [Report 25-N-0022](https://www.epa.gov/sites/default/files/oig/documents/_epaoig_20250326-25-n-0022_cert.pdf) (2025-03-26) could not find 56% of federal-facility reviews and about 15% of the others through EPA's public search, for reviews listed in the 2021 to 2023 reports to Congress (VERIFIED). Federal facilities hold 360 of the 1,010 concerns, so the auditor's totals may not be reproducible from public files (INFERENCE).
- **The answer needs site knowledge.** True. EPA's response says judging whether a concern matters depends on site-specific circumstances (VERIFIED). Text cannot settle that.
- **Few people need it.** Likely (INFERENCE; see section 6).

## 4. The data test

**Method.** I did not fetch from the EPA document host. I drew a random sample, stratified by region, from EPA's index for fiscal years 2020 to 2024, limited to files of 15 or more pages and 25 MB or less. I then used Internet Archive copies. Region 9 titles its files differently, so my first filter missed it and I drew it separately.

| Step | Result |
|---|---|
| Archived copy exists | 30 of 31 checked |
| Complete, readable PDF | 28 of 30 (two archived copies stop at exactly 1 MiB) |
| Usable text layer | 27 of 28. One report has text that extracts as garbage characters, yet would count as searchable. |
| Large image-only stretches | One further report has 101 of 134 pages with almost no text |
| Issues section heading found by rule | 27 of 28 |
| Protectiveness determination found by rule | 27 of 28 |
| Formal issues parsed by rule | 68 across 19 reports. A twentieth report uses a different layout, and the rule missed all six of its issues. |

The official table is therefore easy to parse, which also means it is the part with the least value.

**Finding unrecorded concerns is much harder.** A keyword-plus-control filter returned 198 candidate sentences. By my reading they contain roughly 14 distinct unrecorded engineering-control concerns, in 8 of 27 reports. Most hits were checklist boilerplate, descriptions of maintenance plans, or statements that nothing was wrong. The same 27 reports hold about 6 formal issues that I would class as engineering controls. That is about 2 to 1. The direction matches the auditor's 4.3 to 1, but this was a keyword pass by one reader, not a full read, and the numbers are small.

**Five reports drawn at random, with the inspection, assessment, issue and findings sections read:**

| Site (fiscal year) | Formal issues | Of which engineering controls | Unrecorded engineering-control concerns |
|---|---|---|---|
| Haviland Complex (2022) | 0 | 0 | 0 |
| Shaw Avenue Dump (2020) | 0 | 0 | 0 |
| Synertek (2022) | 2 | 1 | 0 |
| Pacific Sound Resources (2024) | 5 | 2 | 2, both minor |
| Southeast Rockford (2023) | 10 | 0 | 0 |
| **Total** | **17** | **3** | **2** |

The auditor's ratio is **not** visible in these five.

**What made judgement hard:**

- Many reports have an "Other Findings" section (heading matched in 18 of 28 files). It lists recommendations the authors say do not affect protectiveness. Many "buried" concerns are openly listed there.
- One report's checklist says the fencing is undamaged on one line and damaged on the next. Its narrative describes damage in several places.
- At another site a fence gap was noted, but the report says the decision document required that fence only during construction. The auditor's rules would probably exclude it.
- At Synertek several monitoring wells had loose or unlocked covers. The auditor's rules exclude monitoring wells.

Reliable extraction would need a labelled set of several hundred reports, coded by more than one person. The auditor's list would be the natural answer key, and it is not public.

## 5. Risks

- **Access.** A public project that ignored the robots rule would be hard to defend. The Internet Archive route worked, but the service was offline for part of the session and some copies are truncated.
- **Fairness.** Publishing "untracked hazards" at named sites could alarm residents about a tire rut or a repaired sign. The auditors themselves declined to say which concerns matter.
- **Staleness.** The audit says some concerns have probably been fixed since the reports were issued.
- **Personal data.** Reports contain names, interview forms and residents' details, which would need removal.

## 6. Demand and first five users

**No written request by a named organization for concern-level data was found.** The nearest evidence is the audit's own recommendations, which are addressed to EPA and which EPA has accepted.

Who does this by hand today: the audit team (once), EPA regional project managers, and anyone reading a single site's report.

Plausible first users (all INFERENCE, none contacted): an Inspector General follow-up team, which already holds the list; a state Superfund project manager, who knows the sites; a technical adviser to a community group, who needs one site and not 1,300; an environmental reporter, for one story; a researcher on long-term cleanup performance. None clearly changes a decision because of a national table.

## 7. Still unresolved in December 2026?

Formally open, but committed and dated (VERIFIED, audit pages 17 to 24):

| Recommendation | Commitment | Date |
|---|---|---|
| 1. Assess the list | Decisions tracked in a spreadsheet | 2027-06-30 for sites with a completed later review; 2029-12-31 for all |
| 2. Process to fix confirmed issues | Confirmed concerns become official issues in the next review | 2027-03-31 |
| 3. Criteria for what counts as an issue | New guidance and training | 2027-12-31 |
| 4. Searchable files | EPA says all PDFs are already reprocessed; other formats pending | 2026-12-31 |

EPA could miss these dates. Even so, a part-time project would finish at about the time the first tranche is due.

## 8. Feasibility and cost

The formal-issue half would take one to two months at 10 to 15 hours a week. The unrecorded-concern half would take four to six more, mostly labelling. Running cost would be under $100 a month (INFERENCE). Main risks: no public answer key, no permitted bulk access, and missing federal-facility reports.

## 9. Recognition and strongest headline

No press coverage of the December audit was found, but two news-index queries failed, so this is weak evidence. The strongest headline is the auditor's and is already published: cleanup reviews mention four times more engineering concerns than EPA formally tracks.

The strongest headline this project could support today: "In a 27-report sample, Superfund reviews mention cap and fence problems that never reach the official issues table." That is a smaller echo of the audit.

## 10. Verdict, the version that stands, its size

**KILLED.** Three tests are met: the responsible body has committed to a dated fix, the data are not practically available by permitted automated means, and no identifiable professional would change what they do.

**What stands:** file a public-records request for the auditor's coded list and, after June 2027, for EPA's tracking spreadsheet. Publish both as one clean table joined to site identifiers. This is a **short release** of days of work plus an uncertain wait. It is not a main project, and I would not choose it over the current leader. Whether the list would be released is untested.

## 11. Scores (for the version that stands)

| Criterion | Score | Reason |
|---|---|---|
| Impact | 2 | Real hazards, but EPA is already assessing the same list |
| Gap | 3 | Nothing public today; EPA's work and a withdrawn dataset cover much of the ground |
| Recognition | 2 | The finding belongs to the auditor; trade press at most |
| Adoption | 2 | No request found; users need one site, not a national table |
| Sophistication | 1 | A records request and a join |
| Feasibility | 4 | Cheap and quick, but release depends on the agency |

Weighted: 2.25. This does not beat the leader (3.34).

## 12. What was not checked

- The withdrawn dataset's files, the reason for withdrawal, and any related paper.
- GAO: its site returned 403 to the robots request, so no GAO page was opened.
- PNNL technical report 40175 on AI for environmental remediation (403).
- Commercial site-intelligence vendors, state portals and university Superfund centres one by one; the ten-builder check was not completed.
- EPA's reports to Congress, which sit on the disallowed host.
- Whether the next review resolved any concern. No pair of consecutive reviews was linked.
- My classifications were not checked by a second reader.

## 13. Search log

- **Web search (7 of 8):** review text mining; audit news; the withdrawn dataset's authors; report copies (two queries); AI tools for Superfund documents; news analyses of reviews.
- **Firecrawl (3 of 3):** report copies; demand for a database; press on the audit.
- **GitHub:** six repository, two code and one issue search, plus direct reads.
- **Scholarly and data:** OpenAlex, Crossref, Europe PMC, arXiv, DataCite, Zenodo, Harvard Dataverse, Hugging Face, data.gov. OpenAlex hit its daily limit late on, so the last four queries there are inconclusive. The data.gov query returned nothing usable.
- **Funding and news:** NIH RePORTER (0 hits), NSF (nothing relevant), USAspending (nothing), Federal Register (0 hits), Hacker News (nothing relevant), GDELT (all queries failed).
- **Access refusals:** robots disallow on `semspub.epa.gov` and `cumulis.epa.gov`, so neither was opened; 403 from GAO, PNNL, Arizona and Washington State hosts.
- **Process notes:** several Zenodo API calls were made before I read its robots file, which disallows most API paths. After reading it I used only record pages. Downloads totalled about 334 MB.
