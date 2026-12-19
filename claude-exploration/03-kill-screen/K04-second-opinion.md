# K04 second opinion: reproducible audit of federal judges' disclosed holdings against parties in their cases

**Verdict: NARROWER (confidence: medium).** The wedge is not killed, but three of its four parts are weaker than the first review assumed: the raw reports for 2021-2025 are already mirrored openly by two organizations, the "neutral holdings lookup" largely exists (portal full-text search plus Fix the Court's lists), and a staffed project has publicly announced automated cross-referencing of cases against disclosed interests. What still stands is a parser and structured holdings table built from already-mirrored reports, validated against published figures, with case matching done only for and with a watchdog or newsroom.

Review date: 2026-12-18. Labels: VERIFIED = opened today (URL given); INFERENCE = reasoned from verified facts; SPECULATION = guess. [OPENED] / [SEARCH-RESULT ONLY] as in the first review.

## 1. New existing or in-progress solutions

| Name and URL | What it does | Last activity | Covers of the wedge | Leaves open | Opened? |
|---|---|---|---|---|---|
| ThirdBranch, by the nonprofit Marco Polo. https://thirdbranch.icu/ | Directory of Senate-confirmed federal judges. Each judge page has a "Financials" list of yearly reports. Its file sitemap lists 13,101 PDFs: 6,055 annual reports (1,115 to 1,173 per year for 2021-2025; 1,336 distinct filers) and 6,793 periodic transaction reports (2022-2026; 518 distinct filers). No registration; robots.txt allows crawling | Judge page "last revised 2026-12-18"; sitemap dated 2026-12-15 | The "hand-collect portal reports" step, for Article III judges, including transaction reports | No structured holdings, no case matching visible on the pages opened. Magistrate and bankruptcy judges absent. Provenance of each file not independently verified | [OPENED] home page, directory page, one judge page, both sitemaps (counts are mine, from file names) |
| Podcast write-up about ThirdBranch. https://www.tftc.io/federal-judges-accountability-thirdbranch-garrett-ziegler | States the project has "an MCP layer on top of the data" and that "the end state is agents running 24/7, cross-referencing case assignments against disclosed financial interests in real time, and flagging conflicts automatically", using CourtListener for dockets | 2026-11-30 | A declared plan for the wedge's core match, automated and unreviewed | Nothing shipped that I could see; no mention of manual verification or right of reply | [OPENED] |
| Fix the Court circuit-judge database. https://fixthecourt.com/cca-fdrs/ | Hosts annual-report PDFs for about 272 circuit judges, 2021-2025, by circuit, plus a missing-report tracker. Says district judges are "a 'maybe' for next year" | 2026-11-16 | Raw reports for circuit judges without the portal | PDFs only; no structured data; no stock-to-case match | [OPENED] index, First Circuit page (44 PDF links), two PDFs |
| Fix the Court, "Conflict U." report and updates. https://fixthecourt.com/2026/11/weve-identified-two-additional-conflict-u-judges/ | Hand match of judges' disclosed university positions to cases where the university is a party, using CourtListener and PACER; names judges and cases | Report July 2025; update 2026-11-09 | The same disclosure-to-docket method, for teaching positions rather than stock | Stock holdings; scale | [OPENED] post and report PDF (method lines) |
| Judiciary portal full-text search. https://pub.jefs.uscourts.gov/ | Fix the Court reports that searching "Nvidia" returns 270 disclosure hits, many false | Live | A crude holdings lookup already exists behind the registration form | Deduplication, sold-during-year, name collisions | Portal home [OPENED]; search behaviour via Fix the Court post [OPENED], not exercised |
| Free Law Project access changes. https://github.com/freelawproject/courtlistener/issues/7582 and pull 8022 | July 2026: disclosure pages put behind login because they "can have a lot of sensitive details and judges are under constant threat these days"; September 2026: judge and disclosure API endpoints require authentication after a distributed scraper caused outages | 2026-09-29 | Nothing new for 2021-2025; signals the incumbent is restricting, not expanding | Roadmap issue (foresight #11) silent since 2024-09-25 | [OPENED] |
| Harit, Parupati, Pinto, Sadka, Journal of Accounting and Economics (2026), doi 10.1016/j.jacceco.2026.101949 | A search summary of the abstract says: hand-collected disclosures matched to federal civil cases against public firms, cases filed 2000-2021 | Published 2026-10-14 | An academic match that stops where the wedge begins | 2022-2025; no public dataset found | Metadata [OPENED] (Crossref, Semantic Scholar); abstract [SEARCH-RESULT ONLY]; SSRN and ScienceDirect returned 403 |
| McClatchy newsroom repository. https://github.com/mcclatchyai/newsroom-data | Evidence packets for transaction reports with issuer, SEC identity, lobbying and committee context. Field names ("member", committees) indicate Congress, not judges (INFERENCE) | Pushed 2026-12-19 | Nothing directly; shows a newsroom building this pattern in-house | Judges | [OPENED] one file |

Also checked, nothing relevant: NSF award 2611363, "Creating the Federal Judicial Database" (Washington University, $483,086, to November 2027) is biographical, no disclosures [OPENED]; Hugging Face, Zenodo, Harvard Dataverse, arXiv returned no judge-disclosure dataset beyond mirrors of the CourtListener file that ends in 2022; an Apify actor only wraps the CourtListener API [OPENED]. The "Judicial Integrity Tracker" from the first review could not be found by two web searches and one Firecrawl search; still unverified. Non-U.S.: Portuguese (Brazil) and Romanian searches returned only court pages and noise; the Slovak Open Courts site returned 403.

## 2. What is already public about the headline finding

The first review's headline: "The only open, structured database of federal judges' holdings stops at 2020; the public record since then is PDFs behind a registration form."

- Already public: Free Law Project's coverage page says deliveries ended and 2021 is "None received" (VERIFIED, https://wiki.free.law/c/courtlistener/help/data-coverage/judicial-financial-disclosures); its 2024 issues say the same. No news story framing this as a finding was found (two searches).
- No longer accurate as worded: the second half. Reports for 2021-2025 are downloadable without registration from Fix the Court (circuit judges) and ThirdBranch (Article III judges) (VERIFIED above).
- Already public on holdings: at least 199 judges listed Nvidia in 2025 reports; 26 of 50 sampled judges bought stock in recent transaction reports (VERIFIED, https://fixthecourt.com/2026/12/widespread-judicial-ownership-of-nvidia-underscores-need-to-include-third-branch-in-any-federal-stock-ban-bill/).
- Would be new: any structured 2021-2025 holdings table; any count of holdings-to-party overlaps after 2021 (none found in nine web searches); simple aggregates such as the share of Article III judges filing transaction reports (518 of 1,336 filers on the mirror, about 39%, is my count from file names; INFERENCE, not checked against the portal).

## 3. Demand, for and against, and first five users

**For.**
- Done by hand in 2025-2026 (VERIFIED): Fix the Court staff compiled the Nvidia list and reviewed 50 judges' transaction reports (160 transactions) the week of 30 November 2026; built the circuit database (November 2026); matched disclosures to dockets for "Conflict U." (July 2025, November 2026). The Daily Record (November 2026) and Floodlight with partners (April 2026) did single-topic reviews (first review).
- Stated interest (VERIFIED): Free Law Project wrote in 2024 that disclosure work is "popular" and unfunded.
- A senator proposed three judicial-ethics bills on financial conflicts in July 2026 (VERIFIED headline and first sentence, https://news.bloomberglaw.com/us-law-week/judicial-ethics-proposals-on-financial-conflicts-foia-revived).

**Against.**
- No explicit request for an outside dataset or audit was found: no GAO request, committee letter or issue-tracker request (one web search, GitHub issue search). Job ads were not searched.
- Natural users are supplying themselves: Fix the Court uses the portal search and spreadsheets and is building its own database; a newsroom is building transaction-report tooling in-house.
- The incumbent has moved toward less exposure of this data, citing threats to judges.
- Reporters re-verify every lead by hand whatever the source (the Journal's 2021 method, first review).

**Precedents.** Adopted: CourtListener's own disclosure database, used by the Journal and ProPublica (VERIFIED, Free Law Project coverage page). Died: House Stock Watcher, an individual's congressional-trades site; the domain did not connect today and the last Internet Archive capture is 2025-05-23 (VERIFIED); its past use by reporters is from memory, not checked.

**First five users (INFERENCE).**
1. Fix the Court, research staff. Why this year: a stock-ban push in the new Congress and a possible district-judge database. Needs: the table must reproduce their published figures (199 Nvidia holders, 26 circuit judges), with a link from each row to the source page.
2. Free Law Project, data team. Why: a parser for the current form layout closes a two-year-old roadmap item. Needs: code in their stack, tests, and agreement on what is exposed publicly.
3. Bloomberg Law, courts reporter covering disclosure posting and ethics bills. Why: August and November 2027 posting-deadline stories. Needs: a methods note and the ability to re-check every row against the PDF.
4. Floodlight and Type Investigations reporters. Why: sector lookups (which judges in a district report a given issuer). Needs: issuer normalization and coverage gaps stated per court.
5. Empirical legal scholars (the 2026 accounting-paper authors; the Washington University database team). Why: extends samples past 2021. Needs: stable judge identifiers, a codebook, versioned releases.

## 4. Timing and durability

- Redundancy risk within 12 to 24 months: medium to high. Fix the Court may extend to district judges in 2027; ThirdBranch has announced automated flagging; Free Law Project could resume at any time (INFERENCE).
- Legislation: on 9 December 2026 the House passed a stock bill covering Congress, the President and Supreme Court justices (296-126); a broader bill covering federal judges got 242-177, short of two-thirds; Senate action is unclear [SEARCH-RESULT ONLY, multiple news reports]. A ban reaching lower-court judges would shrink the problem; none is enacted.
- Rule 7.1 amendment projected for 1 December 2027 (first review).
- Upstream data: the portal says reports are destroyed six years after filing (VERIFIED), so reports filed in 2022 leave the official record in 2028 (INFERENCE); mirrors reduce that risk today.
- Hooks in the next six months: 13 May 2027 is five years since the Courthouse Ethics and Transparency Act was approved (VERIFIED, https://www.govinfo.gov/content/pkg/PLAW-117publ125/html/PLAW-117publ125.htm); 15 May 2027 is the filing deadline for 2026 reports; a new Congress convenes in January 2027.

## 5. Risks to the developer

| Risk | Evidence | Reduction |
|---|---|---|
| Use restrictions, 5 U.S.C. § 13107(c): no commercial use, no use in soliciting money | Portal text (VERIFIED) | No paid tier, donation link or sponsorship tied to the data. Not legal advice |
| Identity exposure when collecting | Portal: the request "is a matter of public record" and requester information "may be disclosed to ... the individuals whose reports are accessed" (VERIFIED) | Build from mirrored files; register by hand only for a small verification sample |
| Upstream provenance and association | The largest mirror's home page presents the project as exposing judges' "potential conflicts" and carries a disclaimer citing judicial-security statutes (VERIFIED text). That a dataset built on it would be read as part of the same effort is my INFERENCE | Prefer Fix the Court's files; spot-check any mirror file against the portal; document sources per file |
| Political sensitivity and safety | Free Law Project gated its pages citing threats (VERIFIED) | Publish investments only (issuer, value code, year); drop every other section; keep redactions; no per-judge "conflict" pages |
| False or misleading overlaps | Classes listed in the first review | The developer publishes no named overlap; a partner verifies, seeks comment and publishes |
| Misuse | An open structured table is exactly what an automated flagger needs (INFERENCE from the announced plan) | Release to vetted partners first; decide on open release with them. This conflicts with "open dataset" and is unresolved |
| Licences | CourtListener bulk files "free of known copyright restrictions" (VERIFIED, https://www.courtlistener.com/help/api/bulk-data/) | None needed |

## 6. Pre-mortem (built, failed a year later)

1. **Null or grey result (about 40%).** After verification, few clean overlaps remain and aggregates repeat what Fix the Court already says. Early signal: the circuit pilot yields under ten exact-match candidates, or all are explained by recusal, sale or fund exemptions.
2. **No institutional partner (about 30%).** Nobody verifies or publishes; the dataset sits unused. Early signal: no commitment from Fix the Court or Free Law Project within a month of seeing a validated circuit table; or Fix the Court announces its own district database.
3. **Overtaken or tainted (about 20%).** An automated flagger or a newsroom publishes first, or the work is read as part of a campaign against judges and partners keep their distance. Early signal: ThirdBranch ships conflict flags; the portal or Free Law Project tightens terms; a judges' stock ban advances.
Remaining 10%: a parsing error produces a public false statement about a named judge.

## 7. Verdict, the version that stands, scores

**NARROWER.** Not killed: no structured 2021-2025 holdings data and no published post-2021 match were found, and professionals demonstrably do this by hand. Not held as framed: collection is already done by others; the lookup is half-built by the government and a watchdog; twice-yearly cadence over 2,200 filers has no demonstrated user; and an unreviewed automated competitor has been announced.

**Version that stands:** a one-time, staged build. Stage 1 (about 6 weeks): open-source parser for both form layouts, run on Fix the Court's circuit-judge reports (roughly 1,200 files; my estimate from about 272 judges and up to five years each), with a hand-labelled validation sample and published error rates; success test is reproducing Fix the Court's circuit Nvidia count. Stage 2 only with a named partner: exact issuer-to-caption matching for cases where the judge sat, candidates delivered privately, nothing named in public by the developer. Feasibility evidence (VERIFIED): nine sampled 2025 reports and one 2021 report all carry a text layer; the 2025 files are generated by one PDF library; a naive row heuristic failed on nested trust rows, so the parser is real work but not hard research.

| Criterion | Score | Reason |
|---|---|---|
| impact | 3 | A professional niche; clear violations are rare and the path to a decision runs through a partner |
| gap | 3 | Raw files, lookups and hand matches exist; structured data and a verified match do not |
| recognition | 3 | Trade press through a partner; national only if a verified count is large |
| adoption | 3 | Usable without permission, but needs a champion and none has asked |
| sophistication | 3 | Born-digital PDFs, issuer normalization, temporal joins: solid data engineering |
| feasibility | 4 | Circuit pilot in about three months under $50 a month, because collection is already done |

## 8. What was not checked

- Whether ThirdBranch's files match the portal's; whether its MCP layer or flags exist anywhere public.
- The portal's search and batch limits (form not submitted). The "Judicial Integrity Tracker" page.
- The accounting paper's full text, sample and data availability (403).
- The actual join of holdings to cases; coverage of assigned-judge and panel fields in the bulk files (2.5 GB and 5.1 GB, over the download cap).
- Private work at newsrooms, Fix the Court or Free Law Project; nobody was contacted. Job ads. Foundation grant databases.
- An FJC notice that directory updates are paused (search summary only; not found on the two FJC pages opened).
- Past professional use of House Stock Watcher.

## 9. Search log

- **WebSearch (9 of 9; 8 standard, 1 extended; 0 refused):** tracker by name (2 phrasings); 2025-2026 stock-conflict analyses; Free Law Project and Fix the Court 2026 data; House stock-ban votes; transaction-report and recusal-lapse reporting; GAO or senator audit requests; parsed 2022-2025 datasets, preprints, grants (extended); ThirdBranch launch and reaction.
- **Firecrawl (5 of 5, no scraping):** 2025-2026 investigations; tracker by name (2 calls, 0 results); Portuguese, Brazil; Romanian.
- **GitHub (15 of 15):** 11 repository searches (disclosure parsers, holdings, recusal, mirror name; date-filtered), 1 issue search, 3 code searches (portal host, transaction-report file pattern, form parser). Direct reads of 7 issues and 3 repositories.
- **Other APIs:** Hacker News (3 working queries, 0 relevant); OpenAlex (2 lookups, then the shared daily budget was exhausted: access limitation); Crossref (4); Semantic Scholar (1, then 429); NSF awards (4); Federal Register (1, 0 results); Hugging Face (2); Zenodo (1); Harvard Dataverse (1); arXiv (1).
- **Pages and files opened directly:** about 30, including Fix the Court's feed, five posts, three sheets and twelve PDFs; ThirdBranch (four pages, two sitemaps); the portal home page; Free Law Project blog index, coverage and bulk-data pages; the public bulk-file listing; the statute.
- **Refusals recorded, not worked around:** SSRN 403, ScienceDirect 403, WND 403, otvorenesudy.sk 403, housestockwatcher.com no connection.
