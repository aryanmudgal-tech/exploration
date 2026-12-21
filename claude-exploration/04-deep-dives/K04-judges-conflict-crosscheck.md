# K04 deep dive: structured holdings data from federal judges' disclosure reports (the narrowed wedge)

Date: 2026-12-21. Labels: **[V-me]** VERIFIED, opened or computed by this analyst today; **[V-1]**, **[V-2]**, **[V-R]** VERIFIED on 2026-12-18 by the first analyst, the second reviewer or the replication analyst; **[INF]** INFERENCE; **[SPEC]** SPECULATION; **[SRO]** search result only, page not opened. S-numbers resolve to URLs in the source key at the end. Nothing here says that any judge, court or organization did anything wrong: the text reports what public records and published sources state. No judge, case or company-judge pair is named.

> **Summary**
>
> **What it is.** After two reviews this is no longer an audit of judges' holdings against their cases. What can be built without a partner is an open-source parser for the two layouts of the judiciary's financial disclosure form, run on the roughly 1,100 to 1,200 circuit-judge reports for 2021-2025 that a watchdog already hosts, giving a structured, validated table of reported investments and transactions with published error rates. Matching holdings to cases is a second stage that happens only for, and through, a watchdog or newsroom.
>
> **Verdict.** Worth a 48-hour test first, and only as a data release of about six weeks; it is not a project worth months of evenings unless a watchdog or newsroom commits to the case-matching stage.
>
> **Scores.** Impact 2, gap 3, recognition 2, adoption 3, sophistication 2, feasibility 5.
>
> **New today.** A 160-line probe parsed 37 reports for 2025 after about an hour of work, so the parser is days of work, not weeks. A plain text search reproduced the watchdog's published single-stock list for two circuits, so the proposed success test is too easy. The same probe silently dropped 15% of rows while its own consistency check passed, so validation is the real work. Nothing in the official or competitor picture changed between 18 and 21 December.

## 1. The problem

The Courthouse Ethics and Transparency Act of 13 May 2022 told the judiciary to put judges' financial disclosure reports online within 90 days of filing "in a full-text searchable, sortable, and downloadable format" [S7, V-R]. What exists is a portal of PDF files. It asks for name, occupation and address at every visit, states that the request is a public record, and runs a CAPTCHA at registration [S5, V-me]. Fix the Court reports that it has full-text search [S1, V-me]. No analyst has seen its result screens, so whether they sort is unknown. No structured table of holdings for report years 2021-2025 was found by three analysts [V-1, V-2, V-R].

**Example.** On 9 December 2026 Fix the Court published a count of judges who listed one technology stock in their 2025 reports. Its note says a portal search for the company returned 270 hits, many of them false (a misspelt word, shares sold mid-year), that only 2,040 of about 2,200 required reports were posted, and that the count of 199 is therefore a minimum. The same post describes a staff member downloading 50 judges' transaction reports (160 transactions) to tabulate them by hand [S1, V-me]. That is the workflow in late 2026.

The original problem was larger: in 2021 the Wall Street Journal reported that 131 judges had heard 685 cases involving companies in which they or their families held stock, from disclosures for 2010-2018 [S10, V-1]. No comparable measurement exists for any year after 2021 [V-R].

## 2. Evidence

| Who | What they acknowledged | Date | Source, label |
|---|---|---|---|
| Chief Justice | Cites the 685 matters, calls them under three hundredths of one percent of civil filings, says the judiciary must aim for full compliance and make more use of technology in conflict checking | 2021-12-31 | S8 V-me |
| Judicial Conference witness, House Judiciary subcommittee | Courts must use conflict-checking software; automated screening is described as a supplement that is not foolproof | 2021-10-26 | S9 V-me |
| Congress | Pub. L. 117-125: online database, 90-day posting, searchable, sortable, downloadable | 2022-05-13 | S7 V-R |
| Judicial Conference policy | Recusal lists reviewed at least twice a year; chief judges report yearly to circuit councils; reports not public | amended 2022 | S19 V-1, V-R |
| Fix the Court | 93.4% of 2025 reports posted by 13 Nov 2026 (53.8% in August); 237 of 272 circuit judges' 2025 reports in its own database | 2026-11 | S4 V-R; S3 V-me |
| Free Law Project | Its disclosure data ends with 2020 reports; the work is described as popular and unfunded | 2024 | S13, S14 V-1, V-R |
| Center for Public Integrity | Three years of reports for 255 of 258 appellate judges, searched by hand: 24 cases where a judge reported stock in a company before the court | 2014-04-28 | S11 V-me |
| Newsrooms | Hand reviews: Louisiana coastal cases (April 2026), a Maryland case (Nov 2026), posting compliance (2023) | 2023-2026 | S25, S26, S30 V-1 |
| GAO | One 2018 report on redaction reporting; no audit of conflict screening found | 2018 | S31 SRO |
| ProPublica | Reported about a dozen disclosure staff at the Administrative Office in 2022 for 4,000-plus reports a year | not checked | S32 SRO |

## 3. Existing workflow

Inside the courts [S19, V-1]: each judge keeps a recusal list; case-management software compares it with party names; chief judges report to circuit councils. None of it is public.

Outside the courts [S1, S5 V-me; S24, S27 V-1, V-2]:
1. Register on the portal for the session (identity fields, public-record notice, CAPTCHA).
2. Search by judge or keyword; download PDFs. Free Law Project reported a limit of 100 per download in 2024 [S14, V-R; not tested].
3. Read Part VII of each report and copy rows into a spreadsheet.
4. Remove false hits and holdings sold during the year.
5. For case matching: search CourtListener or PACER by party, read the docket, check dates and recusals.
6. Ask the judge for comment; publish.

## 4. The bottleneck

Steps 3 and 4 for anything wider than one company. Counting one issuer is already cheap: on 37 reports for 2025, a text search found the issuer in five Second Circuit reports and no First Circuit reports, exactly the judges on Fix the Court's public sheet for those courts [S2, S3, V-me]. What a text search cannot give is every issuer for every judge in every year, with holding type, year-end value and transaction dates, in rows that can be counted.

Steps 5 and 6 are slow for a different reason, and software does not remove it. In the replication's 2011-2019 sample, 720 raw name overlaps fell to 155 after excluding funds, accounts, bonds, insurance and name collisions; 72% of the 155 named an affiliate, not the parent; recusal and judicial action could not be observed in bulk data [S29, V-R].

## 5. Proposed product

**First public version (about six weeks).**
- Parser code for the 2025 form and the 2021-2024 form, open-source, with tests.
- A validation report: hand-labelled sample, row recall and field accuracy with intervals, every known failure listed.
- Aggregate tables for circuit judges, 2021-2025: reports present and missing by circuit and year; share of judges reporting at least one individually named stock; distribution of counts; issuer-level counts by circuit and year; transactions by type and month.
- Codebook and method note.

Row-level fields: report id, judge id (CourtListener person id), court, report year, form layout, row id, parent row id, raw description, holding class (equity, fund, account, bond, insurance, other, unclassified), normalized issuer with ticker, income range, year-end value range (empty when none is reported), value method; per transaction: type, date, value range; provenance: source URL, file hash, page, parser version, hand-checked flag.

The row-level table with judge identifiers goes first to the two organizations in section 11 and is opened only after their review. This is friction, not protection: anyone can run the code on the same files (section 19).

**After six months, only with a partner.** District judges if a partner supplies files; transaction reports; a private list of candidate overlaps for the partner under the replication's definitions [S29]. Cadence: once a year, in December, after the November posting date.

**Deliberately not done.** No per-judge pages. No case names or "conflict" labels. No sections other than investments. No portal scraping. No files from the largest mirror in version one. No donation link or paid tier (5 U.S.C. 13107(c) bars commercial use and use in soliciting money [S6, V-R]). No continuous monitor.

## 6. Target users

| User | What they would do with it |
|---|---|
| Fix the Court research staff | Replace hand tabulation for circuit judges; check their own lists; extend to all issuers |
| Free Law Project data team | Adopt the parser to close a roadmap item open since 2024 [S14] |
| Courts reporters at legal trade press | Re-checkable figures for posting-deadline and stock-ban stories |
| Empirical legal scholars | Extend pre-2021 samples; need stable ids and versioned releases |
| Congressional judiciary staff | Cite ownership shares when scoping a stock ban |

No request from any of them was found [V-2].

## 7. Available data

| Dataset | Size, format, freshness | Terms and limits | Verified |
|---|---|---|---|
| Fix the Court circuit reports [S3] | 13 circuit pages; 44 PDFs for the First Circuit, 127 for the Second; about 1,100-1,200 in all [INF]; 2021-2025; posted Oct-Nov 2026 | No licence stated; robots.txt asks a 10-second crawl delay | V-me: index, two circuit pages, 46 PDFs (37 for 2025, 9 for 2023), all with a text layer; tracker sheet: 278 judges, 272 required to file, 237 in database |
| Fix the Court lists [S2] | Sheets of 199 judges and 160 transactions | Public links | V-me: unchanged since 18 Dec. The sheet's title column gives 25 circuit and 105 district judges; the post's text says 26 and 104 |
| Judiciary portal [S5] | Reports filed 2022 onward; PDFs | Identity each session; CAPTCHA; destroyed six years after filing; use limits in S6 | V-me: home page only |
| ThirdBranch mirror [S15] | 13,106 PDFs today (13,101 on 18 Dec); Article III judges; annual and transaction reports | robots.txt allows crawling; provenance of files unverified | V-me: sitemaps. No structured holdings file; the only two CSVs are unrelated |
| CourtListener disclosures [S12] | 32,336 reports, 1,901,720 investment rows; ends at 2020; latest snapshot 2026-09-30 | Free of known copyright restrictions [V-2] | V-R full parse; V-me listing unchanged |
| CourtListener dockets [S12] | 5.14 GB; case name, assigned judge | Same | V-R 7.28% sample. V-me on that sample: assigned-judge id present on 85.8% of 2022, 88.9% of 2023, 78.5% of 2024 and 71.0% of 2025 district civil dockets; a further 10-20% carry only a name string |
| CourtListener opinion clusters [S12] | 2.47 GB; free-text `judges` field | Same | V-me: header only; panel coverage for circuit cases not measured |
| Issuer reference (SEC ticker and subsidiary lists) | Not opened | Not checked | Not verified |

## 8. Competitive analysis

| Actor | Covers | Leaves open |
|---|---|---|
| Judiciary screening software and policy [S19] | Prevention inside courts | No public audit |
| Supreme Court recusal software [S21, V-1] | Nine justices since March 2026 | Lower courts |
| Judiciary portal [S5] | Official PDFs, full-text search | Structured data; identity requirement |
| Fix the Court [S1-S4] | Circuit PDFs, hand lists, posting tracker; says district judges are only a possibility for next year [V-2, V-me]; no post after 14 Dec in its feed [S35, V-me] | Structured data, all-issuer counts, validation |
| ThirdBranch [S15, S16] | Open mirror; a November write-up states a plan for automated cross-referencing of cases and disclosed interests [V-2] | No flags or structured data on the site today [V-me] |
| Free Law Project [S13, S14] | Structured data to 2020, used by the Journal | 2021 onward; put disclosure pages behind login in 2026 citing threats to judges [V-2]. Three old disclosure issues received comments on 18 Dec from one contributor account that has commented on 55 recently updated issues across the repository: backlog cleanup, not a restart [V-me, INF] |
| Wall Street Journal 2021 [S10, S24] | The benchmark study; three reporters, about a year | One-off |
| Center for Public Integrity 2014 [S11] | The same circuit-judge scope, by hand | One-off; twelve years old |
| Academic [S22] | Holdings linked to case outcomes, cases to 2021 [SRO for the abstract] | No public dataset found; later years |
| Open source [S37] | An extractor for the pre-2021 form (2020); a CSV flattener (2022) | Current forms. Four GitHub searches today: nothing new |
| Commercial trackers [S38, V-1] | Congress and executive trades | Judges; the statute bars commercial use |
| McClatchy [S34, V-2] | In-house evidence packets for congressional trades | Judges |
| Investigate Europe 2026 [S28, V-1] | EU court declarations against cases, expert-reviewed | No tool or dataset |

## 9. Differentiation

- **Different in three ways.** Published error rates from a hand-labelled sample; every row linked to a page of a public file; neutral scope (what reports state, no flags).
- **Why others have not.** Free Law Project has no funding for it and has reduced exposure of this data. Fix the Court's advocacy needs counts, which search and spreadsheets supply. The mirror's operators have announced flagging, not validation. The statute removes commercial incentive.
- **What stops them next month.** Nothing. Today's probe shows a competent developer can reproduce the parser in a week. The only durable assets are the validation set and being first with a neutral method. The position is thin.

## 10. Technical feasibility

**Architecture.** Polite fetch of public PDFs (10-second delay) to local disk with hashes; `pdftotext -layout`; layout detector (the 2025 form is produced by one PDF library; 2021-2024 uses letter codes [V-R, V-me]); row parser per layout; holding classifier; issuer normalizer; SQLite and CSV outputs; static site. Under 1 GB; a laptop suffices.

**Probe run today [V-me].** A 160-line script on 37 reports for 2025 (10 First Circuit, 27 Second Circuit) captured 2,115 rows and 1,547 transactions, with no empty descriptions. It also missed 380 rows (15.2%) in three reports where nested rows carry letter-only identifiers, 348 of them in one report, while its row-number continuity check reported zero breaks. One of five reports holding the test issuer was lost this way at row level.

**Hard parts and answers.**
1. Silent row loss from layout variants: count identifier-like lines independently of the parser and fail the file on any difference.
2. Descriptions wrapped around the identifier line and across pages (465 of 1,655 parsed Second Circuit rows): rebuild from column positions, not line order.
3. Nested trusts and accounts: keep parent-child links so a stock inside a retirement account is classed as stock.
4. Holding type: the replication found 77% of raw overlaps rested on non-equity holdings [S29]; publish the rule and the unclassified share.
5. Issuer names: many 2025 rows carry tickers in brackets, which helps; the rest need an alias table.
6. Stage 2 only: affiliates, assignment against participation, falling assigned-judge coverage in recent dockets, and panel membership for circuit judges, which exists only as free text in opinion data.

**Validation.** 600 hand-labelled rows across 60 reports stratified by size and layout; row recall and field accuracy with intervals; a second pass on 100 rows to measure labelling error; reconciliation against Fix the Court's lists; invariants in point 1; a public errata file.

**Timeline at 10-15 hours a week.**
| Week | Milestone |
|---|---|
| 1 | Fetch all circuits; 2025 parser with invariants |
| 2 | 2021-2024 parser |
| 3 | Hand labels; error rates |
| 4 | Holding classes; issuer normalization |
| 5 | Aggregates; method note; codebook |
| 6 | Private preview to two organizations; fixes; release |

Stage 2, if a partner commits: a further 8 to 12 weeks [INF].

**Monthly cost.** Domain about $1.50; static hosting $0; archive with DOI $0; compute $0. Under $5. Stage 2 adds storage for docket files and possibly a CourtListener membership (price not checked): under $50 [V-1 estimate, INF].

## 11. Adoption strategy

Plan only; nobody has been contacted.
1. **Fix the Court, research staff.** Why now: stock-ban push in the new Congress; a possible district database. Artifact: a one-page reconciliation of the table against their public list, including the 25-or-26 circuit count, each difference tied to a PDF page.
2. **Free Law Project, data lead.** Why now: a parser for the current forms answers their 2024 roadmap item. Artifact: code with tests and the validation report, plus a question about what they would expose.
3. **A courts reporter at a legal trade publication.** Why now: 13 May 2027 is five years since the Act; reports for 2026 are due 15 May 2027 [V-2]. Artifact: method note and one aggregate.
4. **Authors of the 2026 accounting paper and one recusal scholar.** Artifact: codebook and versioned files.
5. **Judiciary committee staff working on stock-ban bills.** Artifact: a one-page table of ownership shares by judge type.

Organizations 1 and 2 decide whether stage 2 exists; 3 to 5 follow a release.

## 12. Public demonstration

- **Launch finding.** The share of circuit judges whose 2025 report lists at least one individually named stock, set beside the same judges' 2021 reports. The number is unknown today.
- **Visual.** One chart of that share by year; one coverage grid of reports present by circuit and year.
- **Lookup.** Issuer to counts by circuit and year, no names.
- **Caveats that must travel with it.** Reports state value ranges, not amounts. Spouse and dependent labels are removed by regulation [S20, V-R]. A holding is not a conflict; funds are exempt under 28 U.S.C. 455(d)(4) [V-R]. About 13% of circuit reports for 2025 are missing from the source [S3]. Parser error rates are stated beside every figure.

## 13. Impact measurement

| When | Leading | Lagging |
|---|---|---|
| 3 months | Validation report public with row recall of at least 98%; one written reply from organization 1 or 2 naming a use or a requirement | One outside person reproduces a figure |
| 6 months | Parser merged, forked or run by one organization; three professionals have filed an issue or question | One watchdog or trade-press mention with attribution |
| 12 months | Refresh for 2026 reports within 30 days of the November 2027 posting date | One partner-published analysis or one paper using the table; zero errors left uncorrected for more than 14 days |

## 14. Failure conditions

- By 10 January 2027: the technical thresholds of the 48-hour test (section 17) are missed. Stop.
- By 31 January 2027: no reply from either organization within 14 days of seeing the artifact. Publish what exists, archive, do not start stage 2.
- Before release: Fix the Court or Free Law Project publishes structured 2021-2025 holdings. Offer the parser upstream and stop.
- At any time: automated conflict flags appear on a public site built from similar data and both organizations decline association. Withhold the row-level table.
- A stock-ownership ban covering lower-court judges is enacted. Stop. (The broader bill failed on 9 December and the 119th Congress ends on 3 January 2027 [S17, V-me].)
- By 30 June 2027: no named professional has used the table. Archive.

## 15. Verified facts, reasonable inferences, speculation

**Verified.**
- Portal terms, CAPTCHA and six-year destruction notice are unchanged [S5, V-me].
- Fix the Court's post and sheets are unchanged since 18 December; its feed shows nothing after 14 December and no district database [S1, S2, S35, V-me].
- H.R. 11235, covering the President, Members of Congress and Supreme Court justices, passed the House 296-126 on 9 December and was received in the Senate on 10 December; H.R. 11236, the Banning Congressional, Presidential and Judicial Stock Trading Act, which Fix the Court's post says omits magistrate and bankruptcy judges, failed 242-177 under a two-thirds rule; no later action on either [S17, S1, V-me].
- The Rule 7.1 amendment is still projected for 1 December 2027 [S18, V-me].
- Free Law Project's roadmap issue was last updated 2024-09-25 [S14, V-me].
- The mirror grew by five PDFs in three days and shows no structured data or flags [S15, V-me].
- All 46 sampled PDFs have a text layer; probe results as in section 10 [V-me].
- CourtListener disclosure data ends at 2020; 155 strict overlaps in a 7.28% docket sample, 10.6 per 10,000 assigned civil cases (95% interval 7.9 to 13.3), 2011-2019 only [S29, V-R].
- Reported security incidents involving judges rose 57 percent in fiscal 2025 [S23, V-me].

**Inferences.**
- The parser is about two weeks of work for both layouts; the six weeks are mostly validation and normalization.
- Reproducing a single-issuer count does not test the parser.
- Both House bills lapse on 3 January 2027 unless the Senate acts first.
- Redundancy within 12 to 24 months is likely [V-2's assessment, shared].
- Circuit-only scope limits usefulness: case matching is cleaner for district judges, whose files the watchdog does not host.

**Speculation.**
- Individual-stock ownership among circuit judges changed little between 2021 and 2025.
- A trade publication would cover a clean aggregate if a watchdog presented it.
- A post-2021 overlap rate would be lower than the 2011-2019 rate because of the 2022 changes.

## 16. Scores

| Criterion | Score | Reason |
|---|---|---|
| impact | 2 | A holdings table for about 270 judges; the part that bears on decisions is partner-gated and may never ship |
| gap | 3 | Files, search and hand counts exist; structured, validated 2021-2025 data does not |
| recognition | 2 | Aggregates repeat a line a watchdog already publishes; trade press only through that watchdog |
| adoption | 3 | Usable without permission; nobody has asked; needs a champion |
| sophistication | 2 | Text-layer PDF parsing and light name normalization; validation is careful work, not hard engineering |
| feasibility | 5 | Six weeks, under $5 a month, inputs already public |

## 17. Most important unvalidated assumption and a 48-hour test

**Assumption.** That a validated table says something not already public, accurately enough to publish, and that one named organization wants it. Today's probe weakens the first half: the published count can be had by text search.

| Hours | Work | Output |
|---|---|---|
| 0-8 | Fix the letter-identifier failure; add the independent row-count invariant; fetch all 2025 circuit reports (about 237 files, 40 minutes at the crawl delay) | Parsed table, per-file invariant report |
| 8-18 | Hand-label 300 rows from 30 reports against the PDFs | Row recall, field accuracy, error list |
| 18-26 | Holding classes and tickers for the 200 commonest descriptions | Share of circuit judges with at least one named stock; issuer counts |
| 26-36 | 2021-2024 parser on the same judges' 2021 reports; 100 more labels | 2021 against 2025 comparison |
| 36-44 | Reconcile against the public list; write a two-page method note | Reconciliation sheet, note, CSV |
| 44-48 | The developer sends the artifact to Fix the Court's research staff and Free Law Project's data lead with one question: would you use this, and what would it need | Two messages |

**Pass (all four).** Row recall at least 98% and field accuracy at least 97% on the labelled rows. Circuit count for the test issuer within one of the published 25 or 26, every difference explained from a PDF page. At least one aggregate that no source in section 8 has published. A reply from either organization within 14 days naming a use or a requirement.

**Fail (any one).** Recall under 95% after two rounds of fixes. More than two unexplained differences. Only already-published figures. No reply, or two refusals.

## 18. Candidate launch headlines

| Headline | Must be true | Already verified |
|---|---|---|
| "N of 237 federal appeals judges reported individual stocks for 2025; M of the same judges did in 2021" | Parser validated; classification rule published; N and M computed | Files are public text PDFs; 237 reports present [S3, V-me] |
| "The open database of judges' holdings stops at 2020. Here is 2021-2025 for the appeals courts" | Release exists with error rates | CourtListener ends at 2020 [V-R]; no structured successor found [V-1, V-2, V-me] |
| "A simple parser dropped 15% of rows and passed its own check" (methods note) | Nothing further | Probe on 37 reports [V-me] |
| "Five years on, a reproducible check finds N apparent overlaps in 2022-2025" (partner only) | Stage 2 done; every item docket-verified; comment sought | Nothing for post-2021; 2011-2019 rate only [V-R] |

## 19. Questions for the developer

1. Is a six-week data release with no assured press acceptable as the chosen project, or is a multi-month flagship required? If the latter, this is not it.
2. Are you willing to be publicly associated with judicial-disclosure data while threats to judges are rising and the largest mirror is politically contested?
3. Would you register on the portal under your own name, on a public record that may be shown to the judges concerned, to verify a small sample of files?
4. Can you accept no donations, sponsorship or paid tier tied to this data, permanently? Whether portfolio use raises any issue under the statute is a question for a lawyer.
5. Should the row-level table with judge identifiers be open from day one, given the files are already public, or held until a partner reviews it?
6. Would you contribute the parser into Free Law Project's codebase instead of running a separate site?
7. Would you hand candidate overlaps to a partner and stay out of the byline?

## Source key

- S1 https://fixthecourt.com/2026/12/widespread-judicial-ownership-of-nvidia-underscores-need-to-include-third-branch-in-any-federal-stock-ban-bill/
- S2 https://docs.google.com/spreadsheets/d/119MXHzsPI3cklkGgn6afdBqMH9ETaPaL-5Y5xcUGIMI
- S3 https://fixthecourt.com/cca-fdrs/ and https://docs.google.com/spreadsheets/d/1FVCQpIiEC3rjbMs_GEu9HwOPNbROQ_D0utxkHsSJFts
- S4 https://fixthecourt.com/2026/11/fix-the-court-creates-its-own-disclosure-database-for-circuit-judges-finds-more-posted-than-expected/
- S5 https://pub.jefs.uscourts.gov/
- S6 https://www.govinfo.gov/content/pkg/USCODE-2025-title5/html/USCODE-2025-title5-partIV-chap131-subchapI-sec13107.htm
- S7 https://www.govinfo.gov/content/pkg/PLAW-117publ125/html/PLAW-117publ125.htm
- S8 https://www.supremecourt.gov/publicinfo/year-end/2021year-endreport.pdf
- S9 https://docs.house.gov/meetings/JU/JU03/20211026/114165/HHRG-117-JU03-Wstate-WalkerElrodJ-20211026-U1.pdf
- S10 https://www.abajournal.com/news/article/131-federal-judges-oversaw-cases-involving-companies-in-which-they-or-their-families-owned-stock
- S11 https://www.nbcnews.com/news/investigations/blind-justice-judges-owned-stock-firms-ruled-cases-anyway-n90916
- S12 https://com-courtlistener-storage.s3-us-west-2.amazonaws.com/?list-type=2&prefix=bulk-data/ and https://www.courtlistener.com/help/api/bulk-data/
- S13 https://wiki.free.law/c/courtlistener/help/data-coverage/judicial-financial-disclosures
- S14 https://github.com/freelawproject/foresight/issues/11 ; https://github.com/freelawproject/courtlistener/issues/3961 ; https://github.com/freelawproject/courtlistener/issues/7582
- S15 https://thirdbranch.icu/ (sitemap.xml, sitemap-files.xml)
- S16 https://www.tftc.io/federal-judges-accountability-thirdbranch-garrett-ziegler
- S17 https://api.congress.gov/v3/bill/119/hr/11235 ; https://api.congress.gov/v3/bill/119/hr/11236 ; https://clerk.house.gov/evs/2026/roll346.xml
- S18 https://www.uscourts.gov/forms-rules/pending-rules-and-forms-amendments
- S19 https://www.uscourts.gov/file/35739/download
- S20 https://www.uscourts.gov/sites/default/files/guide-vol02d.pdf
- S21 https://www.supremecourt.gov/publicinfo/press/pressreleases/pr_02-17-26
- S22 https://doi.org/10.1016/j.jacceco.2026.101949
- S23 https://www.brennancenter.org/media/16154/download/2026_08_judicial_safety_final.pdf
- S24 https://businessjournalism.org/2022/11/wsj-judges/
- S25 https://www.thenation.com/article/environment/judges-louisiana-oil-conflict-of-interest/
- S26 https://thedailyrecord.com/2026/11/24/judge-spacex-elon-musk-doge-maryland/
- S27 https://fixthecourt.com/2026/11/weve-identified-two-additional-conflict-u-judges/
- S28 https://www.investigate-europe.eu/posts/investigating-the-eus-top-court-what-we-found-what-changed-and-how-we-did-it
- S29 ../05-validation/K04-judges-conflict-crosscheck/README.md
- S30 https://www.law360.com/pulse/articles/1770621
- S31 https://www.gao.gov/products/gao-18-406
- S32 https://www.propublica.org/article/judicial-conference-scotus-federal-judges-ethics-rules
- S34 https://github.com/mcclatchyai/newsroom-data
- S35 https://fixthecourt.com/feed/
- S37 https://github.com/flooie/disclosure-extractor ; https://github.com/VolVox99/Judge-Financial-Disclosures
- S38 https://www.quiverquant.com/ ; https://unusualwhales.com/i_am_the_senate/scotus

Searches today: WebSearch 3 of 4; Firecrawl 0; GitHub 6 searches and about 10 direct reads; Hacker News 3; OpenAlex, Crossref and Semantic Scholar one lookup each (no abstract returned for S22). Not checked: the portal's search and download screens; the mirror's file provenance; SEC reference files; panel coverage in opinion data; private work at the organizations named.
