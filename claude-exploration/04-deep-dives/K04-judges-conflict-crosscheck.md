# K04 deep dive: structured holdings data from federal judges' disclosure reports (the narrowed wedge)

Date: 2026-12-21. Fact-checked the same day by an independent reviewer; corrections are marked **[V-fc]** and listed in the Fact-check log at the end. Labels: **[V-me]** VERIFIED, opened or computed by this analyst today; **[V-fc]** VERIFIED, opened or recomputed by the fact-checker on 2026-12-21; **[V-1]**, **[V-2]**, **[V-R]** VERIFIED on 2026-12-18 by the first analyst, the second reviewer or the replication analyst; **[INF]** INFERENCE; **[SPEC]** SPECULATION; **[SRO]** search result only, page not opened. S-numbers refer to the source key at the end. Nothing here says that any judge, court or organization did anything wrong; the text reports what public records and published sources state, and names no judge, case or company-judge pair.

> **Summary**
>
> **What it is.** After two reviews this is no longer an audit of judges' holdings against their cases. What one person can build without a partner is an open-source parser for the two layouts of the judiciary's disclosure form, run on the roughly 1,200 circuit-judge reports for 2021-2025 that a watchdog already hosts (1,201 PDF links counted on its 13 circuit pages on 21 December), giving a validated table of reported investments and transactions with published error rates. Matching holdings to cases is a second stage, done only for and through a watchdog or newsroom.
>
> **Verdict.** Worth a 48-hour test first, and only as a data release of about six weeks; it is not a project worth months of evenings unless a watchdog or newsroom commits to the case-matching stage.
>
> **Scores.** Impact 2, gap 3, recognition 2, adoption 3, sophistication 2, feasibility 5.
>
> **New today.** A 160-line probe parsed 37 reports for 2025 after about an hour of work (the analyst's own account of the time), so a first parser looks like days of work, not weeks [INF]; section 15 puts a parser for both layouts at about two weeks. A plain text search reproduced the watchdog's published single-stock list for two circuits, so the proposed success test is too easy. The same probe silently dropped 15% of rows while its own consistency check passed, so validation is the real work. No change was found between 18 and 21 December on the official and competitor pages that were re-opened.
>
> **Fact-check, 21 December.** The headline numbers, the probe results and the House votes were re-opened or re-run and hold. Corrections that matter: the "plan" for automated conflict flagging at the largest mirror is an offer and an end state described by a podcast host in his own write-up, and the text read states no plan by the mirror's operator; one commercial tracker did publish a one-off report on Supreme Court justices' trades in 2022; the Journal's "about a year" is an inference from dates, where the source says "months"; the watchdog's count of 237 reports for 2025 is a mid-November figure that its pages now exceed for at least two circuits. The verdict and the scores are unchanged. One inference is weakened: redundancy within 12 to 24 months is now stated as plausible, where it was stated as likely.

## 1. The problem

The Courthouse Ethics and Transparency Act of 13 May 2022 told the judiciary to put judges' financial disclosure reports online within 90 days of the date each report is required to be filed, "in a full-text searchable, sortable, and downloadable format" [S7, V-R, V-fc]. What exists is a portal offering "downloadable electronic copies" of reports [S5, V-fc]. It asks for name, occupation and address at every visit, states that the request is a public record, and runs a CAPTCHA at registration [S5, V-me, V-R]. Fix the Court's post describes searching a company name there and getting hits inside reports, which implies full-text search [S1, V-me; INF]. No analyst has seen its result screens, so whether they sort is unknown. No structured table of holdings for report years 2021-2025 was found by three analysts [V-1, V-2, V-R] or by the fact-checker's searches on 21 December. What was found is hand-compiled sheets: the two in S2, and a 2023 public sheet, apparently Fix the Court's [INF from its notes], summarising transactions of 106 Article III judges and last updated May 2023 [V-fc, F1].

**Example.** On 9 December 2026 Fix the Court published a count of judges who listed one technology stock in their 2025 reports. Its note says a portal search for the company returned 270 hits, many of them false (a misspelt word, shares sold mid-year), that only 2,040 of about 2,200 required reports were posted, and that the count of 199 is therefore a minimum. The same post describes a staff member downloading 50 judges' transaction reports (160 transactions) and links a sheet tabulating them [S1, V-me, V-fc]; that the tabulation was done by hand is an inference. 

The original problem was larger: in 2021 the Wall Street Journal reported that 131 judges had heard 685 cases involving companies in which they or their families held stock, from disclosures for 2010-2018 [S10, V-1, V-fc]. No comparable measurement for any year after 2021 was found [V-R; the fact-checker's searches on 21 December found none either].

## 2. Evidence

| Who | What they acknowledged | Date | Source, label |
|---|---|---|---|
| Chief Justice | Cites the 685 matters, calls them under three hundredths of one percent of civil filings, says the judiciary must aim for full compliance and make more use of technology in conflict checking | 2021-12-31 | S8 V-me |
| Judicial Conference witness, House Judiciary subcommittee | Courts must use conflict-checking software; automated screening is described as a supplement that is not foolproof | 2021-10-26 | S9 V-me |
| Congress | Pub. L. 117-125: online database, 90-day posting, searchable, sortable, downloadable | 2022-05-13 | S7 V-R |
| Judicial Conference policy | Recusal lists reviewed at least twice a year; chief judges report yearly to circuit councils; the policy text requires no public report [INF] | amended 2022 | S19 V-1, V-R, V-fc |
| Fix the Court | 93.4% of 2025 reports posted by 13 Nov 2026 (53.8% in August); 237 of 272 circuit judges' 2025 reports in its own database | 2026-11 | S4 V-R; S3 V-me |
| Free Law Project | Its disclosure data ends with 2020 reports; the work is described as popular and unfunded | 2024 | S13, S14 V-1, V-R |
| Center for Public Integrity | Three years of reports for 255 of 258 appellate judges, searched by hand: 24 cases where a judge reported stock in a company before the court | 2014-04-28 | S11 V-me |
| Newsrooms | Single-topic reviews: Louisiana coastal cases (13 April 2026), a Maryland case (24 Nov 2026), posting compliance (29 Nov 2023). Whether each was done by hand is not stated in the lines read | 2023-2026 | S25, S26, S30 V-1; dates V-fc |
| GAO | GAO-18-406 on redaction reports to Congress; a 2004 GAO report on disclosure procedures appears in search results (not opened); no audit of conflict screening found | 2018-05-31 | S31 V-fc through an Internet Archive capture of 2026-12-10 (the live page returned 403); the 2004 item is SRO |
| ProPublica | "About 12 full-time staffers" in the Administrative Office's financial disclosure division in 2022, plus temporary staff, reviewing more than 4,000 reports a year | 2023-12-13 | S32 V-fc |

## 3. Existing workflow

Inside the courts [S19, V-1]: each judge keeps a recusal list; case-management software compares it with party names; chief judges report to circuit councils. The policy text provides for no public report [INF].

Outside the courts [S1, S5 V-me; S24, S27 V-1, V-2]:
1. Register on the portal for the session (identity fields, public-record notice, CAPTCHA).
2. Search by judge or keyword; download PDFs, reportedly up to 100 at a time [S14, V-R; not tested].
3. Read Part VII of each report and copy rows into a spreadsheet.
4. Remove false hits and holdings sold during the year.
5. For case matching: search CourtListener or PACER by party, read the docket, check dates and recusals.
6. Ask the judge for comment; publish.

## 4. The bottleneck

Steps 3 and 4 for anything wider than one company. Counting one issuer is already cheap: on 37 reports for 2025, a text search found the issuer in five Second Circuit reports and no First Circuit reports, exactly the judges on Fix the Court's public sheet for those courts [S2, S3, V-me]. What a text search cannot give is every issuer for every judge in every year, with holding type, year-end value and transaction dates, in rows that can be counted.

Steps 5 and 6 are slow for a reason software does not remove. In the replication's 2011-2019 sample, 720 raw name overlaps fell to 155 after excluding funds, accounts, bonds, insurance and name collisions; 72% of the 155 named an affiliate, not the parent; recusal and judicial action could not be observed in bulk data [S29, V-R].

## 5. Proposed product

**First public version (about six weeks).** A visitor sees a method page, one chart and a coverage grid, and can download:
- Parser code for the 2025 form and the 2021-2024 form, open-source, with tests.
- A validation report: hand-labelled sample, row recall and field accuracy with intervals, every known failure listed.
- Aggregate tables for circuit judges, 2021-2025: reports present and missing by circuit and year; share of judges reporting at least one individually named stock; distribution of counts; issuer-level counts by circuit and year; transactions by type and month.
- Codebook and method note.

Row-level fields: report id, judge id (CourtListener person id), court, report year, form layout, row id, parent row id, raw description, holding class (equity, fund, account, bond, insurance, other, unclassified), normalized issuer with ticker, income range, year-end value range (empty when none is reported), value method; per transaction: type, date, value range; provenance: source URL, file hash, page, parser version, hand-checked flag.

The row-level table with judge identifiers goes first to the two organizations in section 11 and is opened only after their review. This is friction, not protection: anyone can run the code on the same files (section 19).

**After six months, only with a partner.** District judges if a partner supplies files; transaction reports; a private list of candidate overlaps for the partner under the replication's definitions [S29]. Cadence: once a year, in December, after the November posting date.

**Deliberately not done.** No per-judge pages. No case names or "conflict" labels. No sections other than investments. No portal scraping. No files from the largest mirror in version one. No donation link or paid tier (5 U.S.C. 13107(c) bars commercial use, other than by news media for dissemination to the public, and use in soliciting money [S6, V-R, V-fc]). No continuous monitor.

## 6. Target users

| User | What they would do with it |
|---|---|
| Fix the Court research staff | Replace hand tabulation for circuit judges; check their own lists; extend to all issuers |
| Free Law Project data team | Adopt the parser to close a roadmap item open since 2024 |
| Courts reporters at legal trade press | Re-checkable figures for posting-deadline and stock-ban stories |
| Empirical legal scholars | Extend pre-2021 samples; need stable ids and versioned releases |
| Congressional judiciary staff | Cite ownership shares when scoping a stock ban |

No request from any of them was found [V-2].

## 7. Available data

| Dataset | Size, format, freshness | Terms and limits | Verified |
|---|---|---|---|
| Fix the Court circuit reports [S3] | 13 circuit pages; 44 PDFs for the First Circuit, 127 for the Second; 1,201 distinct PDF links on the 13 pages [V-fc, counted 21 Dec; a few may not be annual reports]; 2021-2025; posted Oct-Nov 2026 | No licence stated on the pages opened; robots.txt asks a 10-second crawl delay | V-me: index, two circuit pages, 46 PDFs (37 for 2025, 9 for 2023), all with a text layer; tracker sheet: 278 judges, 272 required to file, 237 in database. V-fc: the tracker lags the pages for at least two circuits (Second: 27 links for 2025 against 24 in the tracker; Third: 16 against 13) |
| Fix the Court lists [S2] | Sheets of 199 judges and 160 transactions | Public links | V-me: unchanged since 18 Dec. The sheet's title column gives 25 circuit and 105 district judges; the post's text says 26 and 104 |
| Judiciary portal [S5] | Reports filed 2022 onward; PDFs | Identity each session; CAPTCHA; destroyed six years after filing; use limits in S6 | V-me: home page only |
| ThirdBranch mirror [S15] | 13,106 PDFs today (13,101 on 18 Dec); Article III judges; annual and transaction reports | robots.txt allows crawling; provenance of files unverified | V-me, V-fc: sitemaps. No structured holdings file in the file sitemap; the only two CSVs are unrelated |
| CourtListener disclosures [S12] | 32,336 reports, 1,901,720 investment rows; effectively ends at report year 2020 (14 report rows for 2021, 12 for 2022, none later); latest snapshot 2026-09-30 | Free of known copyright restrictions [V-2, V-fc] | V-R full parse; V-fc re-ran the count script with the same totals; V-me listing unchanged |
| CourtListener dockets [S12] | 5.14 GB; case name, assigned judge | Same | V-R 7.28% sample. V-me on that sample: assigned-judge id present on 85.8% of 2022, 88.9% of 2023, 78.5% of 2024 and 71.0% of 2025 district civil dockets; a further 10-20% carry only a name string |
| CourtListener opinion clusters [S12] | 2.47 GB; free-text `judges` field | Same | V-me: header only; panel coverage for circuit cases not measured |
| Issuer reference (SEC ticker and subsidiary lists) | Not opened | Not checked | Not verified |

## 8. Competitive analysis

| Actor | Covers | Leaves open |
|---|---|---|
| Judiciary screening software and policy [S19] | Prevention inside courts | No public audit |
| Supreme Court recusal software [S21, V-1, V-fc] | The Supreme Court only; revised rules supporting the software took effect 16 March 2026 | Lower courts |
| Judiciary portal [S5] | Official report files; search inside reports as described by Fix the Court [S1] | Structured data; identity requirement |
| Fix the Court [S1-S4] | Circuit PDFs, hand lists, posting tracker; says district judges are only a possibility for next year [V-me]; nothing in its feed after 14 Dec [S35, V-me] | Structured data, all-issuer counts, validation |
| ThirdBranch [S15, S16] | Open mirror; in a podcast write-up dated 30 November 2026 the host says he offered to help build a layer on the data and describes automated cross-referencing of case assignments against disclosed interests, with automatic conflict flags, as "the end state". The text read states no plan by the mirror's operator [V-fc; corrects the earlier reading] | No flags or structured data on the home page, one judge page or the two sitemaps opened today [V-me, V-fc] |
| Free Law Project [S13, S14] | Structured data to 2020, used by the Journal | 2021 onward; put disclosure pages behind login in 2026 citing threats to judges [V-2, V-fc]. Comments on three old disclosure issues on 18 Dec came from one contributor's repository-wide backlog pass, not a restart [V-me, INF] |
| Wall Street Journal 2021 [S10, S24] | The benchmark study; three reporters; the write-up says the work began in late September 2020 and that the case review took "months" [V-fc]; about a year from start to publication in late September 2021 is an inference from dates (publication date from search-result links only) | One-off |
| Center for Public Integrity 2014 [S11] | The same circuit-judge scope, by manual keyword search; the article links an interactive database of the judges' stock holdings published at the time (link seen, not opened) [V-fc] | One-off; twelve years old |
| Academic [S22] | "Judge financial holdings and case outcomes: Evidence from judge financial disclosures", Journal of Accounting and Economics [title and journal V-fc from Crossref]; cases to 2021 [SRO for the abstract] | No public dataset found; later years |
| Open source [S37] | An extractor for the older forms (a 2020 personal repository; Free Law Project's own extractor, last commit February 2023, works by image processing and OCR [V-fc]); a CSV flattener (2022) | Current forms. Four GitHub searches by the analyst and eleven more by the fact-checker today found no parser for the 2021-2025 layouts. Nearest items [V-fc]: a DuckDB repackaging of the CourtListener files (the same data, effectively to 2020) and a civic-platform repository whose test fixtures refer to trades read from Supreme Court justices' reports |
| Commercial trackers [S38, V-1, V-fc] | Congress and executive trades; one of them published a one-off report on Supreme Court justices' trades, dated 19 May 2022, built from 2019-2020 reports and CourtListener data | Lower-court judges; any current tracker of judges. The statute bars commercial use other than by news media |
| McClatchy [S34, V-2] | In-house evidence packets for transaction reports; that they concern Congress is the second reviewer's inference from field names. The repository's README today describes only local map data, though a `ptr` folder exists [V-fc] | Judges |
| Investigate Europe 2026 [S28, V-1, V-fc] | EU court declarations against cases from 2018-2024, reviewed by three experts (23 July 2026) | No tool or dataset mentioned on the page |

## 9. Differentiation

- **Different in three ways.** Published error rates from hand labels; every row linked to a page of a public file; neutral scope (what reports state, no flags).
- **Why others have not.** Free Law Project wrote in 2024 that it had never been funded for disclosure work, and in 2026 it put disclosure pages behind a login. Fix the Court needs counts, which search and spreadsheets supply. The podcast write-up about the mirror speaks of automated flagging as an end state and does not mention validation. The statute removes commercial incentive.
- **What stops them next month.** Nothing. Today's probe suggests a competent developer could reproduce the parser in a week or two [INF]. The only durable assets are the validation set and a neutral method. The position is thin.

## 10. Technical feasibility

**Architecture.** Polite fetch of public PDFs (10-second delay) to local disk with hashes; `pdftotext -layout`; layout detector (the 37 sampled 2025 files come from one PDF library, in two versions; the nine sampled 2023 files use letter codes [V-R, V-me, V-fc]); row parser per layout; holding classifier; issuer normalizer; SQLite and CSV outputs; static site. Under 1 GB; a laptop suffices.

**Probe run today [V-me; re-run by the fact-checker with identical counts, V-fc].** A 160-line script on 37 reports for 2025 (10 First Circuit, 27 Second Circuit) captured 2,115 rows and 1,547 transactions, with no empty descriptions. It also missed 380 rows (15.2%) in three reports where nested rows carry letter-only identifiers, 348 of them in one report, while its row-number continuity check reported zero breaks. One of five reports holding the test issuer was lost this way at row level. The re-run also shows 64 of the 2,115 parsed descriptions containing stray amount, page or header text, so the captured rows are not yet clean [V-fc].

**Hard parts and answers.**
1. Silent row loss from layout variants: count identifier-like lines independently of the parser and fail the file on any difference.
2. Descriptions wrapped around the identifier line and across pages (465 of 1,655 parsed Second Circuit rows): rebuild from column positions, not line order.
3. Nested trusts and accounts: keep parent-child links so a stock inside a retirement account is classed as stock.
4. Holding type: the replication found 77% of raw overlaps rested on non-equity holdings [S29]; publish the rule and the unclassified share.
5. Issuer names: 773 of the 2,115 parsed 2025 rows (37%) carry a ticker-like code in parentheses [V-fc], which helps; the rest need an alias table.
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

**Monthly cost.** Domain about $1.50; static hosting $0; archive with DOI $0; compute $0: under $5 (the analyst's estimates; no price page was opened, so UNSOURCED). Stage 2 adds docket storage and possibly a CourtListener membership (price not checked): under $50 [V-1, INF].

## 11. Adoption strategy

Plan only; no one was contacted.
1. **Fix the Court, research staff.** Why now: stock-ban push in the new Congress; a possible district database. Artifact: a one-page reconciliation of the table against their public list, including the 25-or-26 circuit count, each difference tied to a PDF page.
2. **Free Law Project, data lead.** Why now: a parser for the current forms answers their 2024 roadmap item. Artifact: code with tests and the validation report, plus a question about what they would expose.
3. **A courts reporter at a legal trade publication.** Why now: 13 May 2027 is five years since the Act [S7, V-fc]; the yearly filing deadline is 15 May [S4], which falls on a Saturday in 2027, so the effective date may shift [V-fc for the weekday]. Artifact: method note and one aggregate.
4. **Authors of the 2026 accounting paper and one recusal scholar.** Artifact: codebook and versioned files.
5. **Judiciary committee staff working on stock-ban bills.** Artifact: a one-page table of ownership shares by judge type.

Organizations 1 and 2 decide whether stage 2 exists; 3 to 5 follow a release.

## 12. Public demonstration

- **Launch finding.** The share of circuit judges whose 2025 report lists at least one individually named stock, set beside the same judges' 2021 reports. The number is unknown today.
- **Visual.** One chart of that share by year; one coverage grid of reports present by circuit and year.
- **Lookup.** Issuer to counts by circuit and year, no names.
- **Caveats that must travel with it.** Reports state value ranges, not amounts. Spouse and dependent labels are removed by regulation [S20, V-R]. A holding is not a conflict; under 28 U.S.C. 455(d)(4)(i) ownership in a mutual or common investment fund is not a "financial interest" in the fund's securities unless the judge takes part in managing the fund [V-R, V-fc]. About 13% of circuit reports for 2025 (35 of 272) were missing from the source at its mid-November count [S3, S4]; its pages have gained files since [V-fc]. Parser error rates are stated beside every figure.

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
- A stock ban covering lower-court judges is enacted. Stop. (The broader bill failed on 9 December [S17, V-me]; the 119th Congress ends on 3 January 2027.)
- By 30 June 2027: no named professional has used the table. Archive.

## 15. Verified facts, reasonable inferences, speculation

**Verified.**
- Portal terms, CAPTCHA and six-year destruction notice are unchanged [S5, V-me].
- Fix the Court's post and sheets are unchanged since 18 December; its feed shows nothing after 14 December and no district database [S1, S2, S35, V-me].
- H.R. 11235 (Stop Insider Trading Act), covering Members of Congress, the President, the Vice President and Supreme Court justices according to the bill text linked from Fix the Court's post, passed the House 296-126 on 9 December (roll call 346) and was received in the Senate on 10 December, still its latest action today [S17, S1, V-me, V-fc]. H.R. 11236, the Banning Congressional, Presidential and Judicial Stock Trading Act, which Fix the Court's post says omits magistrate and bankruptcy judges, failed 242-177 under a two-thirds rule the same day (roll call 345) [V-me, V-fc]. That H.R. 11236 has had no later action is the analyst's reading [V-me]; the bill-status API was rate-limited when the fact-checker tried it.
- The Rule 7.1 amendment is still projected for 1 December 2027 [S18, V-me].
- Free Law Project's roadmap issue was last updated 2024-09-25 [S14, V-me].
- The mirror's file sitemap grew by five PDFs in three days (13,106 today); no structured data or flags were seen on its home page, one judge page or the sitemaps [S15, V-me, V-fc]. All 46 PDFs sampled from Fix the Court have a text layer [V-me].
- CourtListener disclosure data effectively ends at report year 2020; for 2011-2019 the strict overlap rate was 10.6 per 10,000 assigned civil cases (95% interval 7.9 to 13.3) [S29, V-R].
- The Brennan Center, quoting the judiciary's fiscal 2027 budget summary, reports that "security incidents of significant concern" for judges, as counted by the U.S. Marshals Service, rose 57 percent in fiscal 2025 [S23, V-me, V-fc].

**Inferences.**
- The parser is about two weeks of work for both layouts; the six weeks are mostly validation and normalization.
- Reproducing a single-issuer count does not test the parser.
- H.R. 11235 lapses on 3 January 2027 unless the Senate acts first; H.R. 11236 failed in the House and ends with the Congress in any case.
- Redundancy within 12 to 24 months is plausible. The second review rated the risk medium to high; one of its three grounds, an announced flagging plan at the mirror, is weaker than it stated (section 8) [weakened by the fact-check].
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
| 0-8 | Fix the letter-identifier failure; add the independent row-count invariant; fetch all 2025 circuit reports (237 in the mid-November tracker, somewhat more on the pages now; about 40 minutes at the crawl delay) | Parsed table, per-file invariant report |
| 8-18 | Hand-label 300 rows from 30 reports against the PDFs | Row recall, field accuracy, error list |
| 18-26 | Holding classes and tickers for the 200 commonest descriptions | Share of circuit judges with at least one named stock; issuer counts |
| 26-36 | 2021-2024 parser on the same judges' 2021 reports; 100 more labels | 2021 against 2025 comparison |
| 36-44 | Reconcile against the public list; write a two-page method note | Reconciliation sheet, note, CSV |
| 44-48 | The developer sends the artifact to Fix the Court's research staff and Free Law Project's data lead, asking whether they would use it and what it would need | Two messages |

**Pass (all four).** Row recall at least 98% and field accuracy at least 97% on the labelled rows. Circuit count for the test issuer within one of the published 25 or 26, every difference explained from a PDF page. At least one aggregate that no source in section 8 has published. A reply from either organization within 14 days naming a use or a requirement.

**Fail (any one).** Recall under 95% after two rounds of fixes. More than two unexplained differences. Only already-published figures. No reply, or two refusals.

## 18. Candidate launch headlines

| Headline | Must be true | Already verified |
|---|---|---|
| "N of 237 federal appeals judges reported individual stocks for 2025; M of the same judges did in 2021" | Parser validated; classification rule published; N and M computed | Files are public text PDFs (46 sampled); 237 reports present at the mid-November count [S3, V-me] |
| "The open database of judges' holdings stops at 2020. Here is 2021-2025 for the appeals courts" | Release exists with error rates | CourtListener effectively ends at 2020 [V-R, V-fc]; no structured successor found [V-1, V-2, V-me, V-fc] |
| "A simple parser dropped 15% of rows and passed its own check" (methods note) | Nothing further | Probe on 37 reports [V-me] |
| "Five years on, a reproducible check finds N apparent overlaps in 2022-2025" (partner only) | Stage 2 done; every item docket-verified; comment sought | Nothing for post-2021; 2011-2019 rate only [V-R] |

## 19. Questions for the developer

1. Is a six-week data release with no assured press acceptable as the chosen project, or is a multi-month flagship required? If the latter, this is not it.
2. Are you willing to be publicly associated with judicial-disclosure data while reported threats to judges are rising?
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
- S17 https://api.congress.gov/v3/bill/119/hr/11235 ; https://api.congress.gov/v3/bill/119/hr/11236 ; https://clerk.house.gov/evs/2026/roll346.xml (H.R. 11235) ; https://clerk.house.gov/evs/2026/roll345.xml (H.R. 11236) ; bill text linked from S1: https://cha.house.gov/sites/evo-subsites/cha.house.gov/files/evo-media-document/steil-stock-trading-bill.pdf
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
- S31 https://www.gao.gov/products/gao-18-406 (403 to a direct request; read at http://web.archive.org/web/20261210021536/https://www.gao.gov/products/gao-18-406)
- S32 https://www.propublica.org/article/judicial-conference-scotus-federal-judges-ethics-rules
- S34 https://github.com/mcclatchyai/newsroom-data
- S35 https://fixthecourt.com/feed/
- S37 https://github.com/flooie/disclosure-extractor ; https://github.com/VolVox99/Judge-Financial-Disclosures ; https://github.com/freelawproject/disclosure-extractor
- S38 https://www.quiverquant.com/ ; https://unusualwhales.com/i_am_the_senate/scotus

Searches today: WebSearch 3; Firecrawl 0; GitHub 6 plus about 10 direct reads; Hacker News 3; scholarly lookups 3. Not checked: the portal's search and download screens; the mirror's file provenance; SEC reference files; panel coverage in opinion data; private work at the organizations named.

## Fact-check log

Independent check on 2026-12-21. Every source named below was opened that day by the fact-checker unless the row says otherwise; numbers derived from data were recomputed from the replication package and the analyst's saved working files. Classifications: CONFIRMED; CORRECTED (the text above now carries the right value); NOT SUPPORTED BY SOURCE; SOURCE UNREACHABLE; UNSOURCED. Nothing here says that any judge, court or organization did anything wrong.

| # | Claim as first written | Classification | Source and note |
|---|---|---|---|
| 1 | Courthouse Ethics and Transparency Act approved 13 May 2022; "full-text searchable, sortable, and downloadable format" | CONFIRMED | S7, 136 Stat. 1205-1206 |
| 2 | Reports to be online "within 90 days of filing" | CORRECTED | S7: 90 days after the date a report is required to be filed; the database itself was due within 180 days of enactment |
| 3 | Portal asks name, occupation and address at every visit, states the request is a public record, runs a CAPTCHA at registration | CONFIRMED | S5 home page: "Users must register each time"; invisible reCAPTCHA in the page source. No form was submitted |
| 4 | Portal covers reports filed in 2022 and later; reports destroyed six years after filing | CONFIRMED | S5; S6 subsection (d) |
| 5 | Portal notice that requester details may be disclosed to the judges whose reports are accessed | CONFIRMED | S5 |
| 6 | "Fix the Court reports that it has full-text search" | CORRECTED | S1 describes keyword hits inside reports; "full-text" is an inference and is now labelled so |
| 7 | Fix the Court post of 9 Dec 2026: 270 hits, many false; 2,040 of about 2,200 reports posted; "at least 199" | CONFIRMED | S1 |
| 8 | 50 judges' transaction reports, 160 transactions, tabulated "by hand" | CORRECTED | S1 and the linked sheet (160 rows, 50 distinct filers) confirm the counts; "by hand" is not stated and is now an inference |
| 9 | Sheet title column gives 25 circuit and 105 district judges; post text says 26 and 104; 199 rows | CONFIRMED | S1, S2 (CSV export) |
| 10 | Fix the Court sheets unchanged since 18 December | CONFIRMED | S2 exports are byte-identical to the copies saved on 18 December |
| 11 | Wall Street Journal 2021: 131 judges, 685 cases, disclosures for 2010-2018 | CONFIRMED | S10 (ABA Journal summary); S8 repeats 131 and 685. The Journal's own article was not opened |
| 12 | Chief Justice, 2021 year-end report: 685 matters, under three hundredths of one percent, aim for full compliance, more use of technology | CONFIRMED | S8, pages 3-4 |
| 13 | House testimony of 26 Oct 2021: courts required to use conflict-checking software; automated screening "not foolproof", a "supplement" | CONFIRMED | S9 |
| 14 | Screening policy: recusal lists reviewed twice a year; chief judges report yearly to circuit councils; amended 2022 | CONFIRMED | S19 ("at least semiannually"; "report annually"). The file shows a minor revision dated 18 Dec 2026 |
| 15 | Those reports are "not public"; "none of it is public" | NOT SUPPORTED BY SOURCE | S19 is silent on publication; reworded as an inference |
| 16 | 93.4% of 2025 reports posted by 13 Nov 2026; 53.8% in August | CONFIRMED | S4: 2,054 and 1,184 of 2,200 |
| 17 | 237 of 272 circuit judges' 2025 reports in the database; tracker 278 / 272 / 237 | CONFIRMED | S4, S3 tracker sheet. Dated mid-November: the pages now list more 2025 files than the tracker for the Second and Third Circuits |
| 18 | About 13% of circuit reports for 2025 missing | CONFIRMED | 35 of 272 is 12.9% at the mid-November count; now dated in the text |
| 19 | 13 circuit pages; 44 PDFs for the First Circuit, 127 for the Second | CONFIRMED | S3 and the two circuit pages |
| 20 | "About 1,100-1,200 in all [INF]" | CORRECTED | 1,201 distinct PDF links counted across all 13 circuit pages (requests spaced 10 seconds apart). A few links may not be annual reports; one circuit's file names carry no year |
| 21 | robots.txt asks a 10-second crawl delay; no licence stated | CONFIRMED | fixthecourt.com/robots.txt; no licence text on the pages opened |
| 22 | 46 sampled PDFs (37 for 2025, 9 for 2023), all with a text layer | CONFIRMED | Re-checked on the analyst's saved files |
| 23 | 2025 form produced by one PDF library; 2021-2024 uses letter codes | CONFIRMED | 34 files from one version and 3 from another version of the same library; code tables present in the 2023 files tested. Years 2021, 2022 and 2024 were not re-tested |
| 24 | Fix the Court: district judges only a possibility for next year; nothing in the feed after 14 Dec | CONFIRMED | S3 ("a 'maybe' for next year"), S35 |
| 25 | Free Law Project: disclosure data ends with 2020 reports; work "popular" and never funded; roadmap issue last updated 2024-09-25 | CONFIRMED | S13 (2021: "None received"), S14 |
| 26 | Portal downloads reportedly limited to 100 at a time | CONFIRMED | S14, issue 3961 (April 2024); not tested |
| 27 | Free Law Project put disclosure pages behind login in 2026, citing threats to judges | CONFIRMED | S14, issue 7582, opened 2026-07-15, closed 2026-09-29 |
| 28 | Comments on three old disclosure issues on 18 Dec came from one contributor's backlog pass | CONFIRMED | GitHub API: three issues, one account, and 20 pre-2025 issues updated that day. "Not a restart" stays an inference |
| 29 | Center for Public Integrity 2014: 255 of 258 appellate judges, three years, 24 cases, by hand | CONFIRMED | S11, dated 2014-04-28. The article also links an interactive database of holdings from that time (not opened), now noted in section 8 |
| 30 | Newsroom reviews: Louisiana (April 2026), Maryland (Nov 2026), posting compliance (2023) | CONFIRMED | S25 (2026-04-13), S26 (2026-11-24), S30 (2023-11-29) |
| 31 | Those reviews were "hand reviews" | NOT SUPPORTED BY SOURCE | Method not stated in the lines read; wording changed |
| 32 | GAO: one 2018 report on redaction reporting | CONFIRMED | S31 read from an Internet Archive capture; the live page returned 403 and was not retried another way |
| 33 | GAO: no audit of conflict screening found | CONFIRMED | No counterexample in one Firecrawl search; it surfaced a 2004 GAO report on disclosure procedures and a 2023 cost estimate for a bill that would have required GAO reviews (search results only) |
| 34 | ProPublica: about a dozen disclosure staff in 2022 for 4,000-plus reports a year (search result only, date not checked) | CORRECTED | S32 opened: "about 12 full-time staffers ... and a rotating crew of temps"; "more than 4,000"; dated 2023-12-13 |
| 35 | Text search finds the issuer in five Second Circuit and no First Circuit reports for 2025, the same judges as the public sheet | CONFIRMED | Re-run on the 37 saved files; the five files' first pages match the five Second Circuit entries on the sheet |
| 36 | Replication: 720 raw overlaps fall to 155; 72% of the 155 name an affiliate; 77% of raw overlaps rest on non-equity holdings | CONFIRMED | S29, `match_summary.json`: 112 of 155; 555 of 720 |
| 37 | Strict overlap rate 10.6 per 10,000 assigned civil cases (7.9 to 13.3), 2011-2019 | CONFIRMED | S29, `match_summary.json` (10.62; 7.93 to 13.3). The docket-sample match itself was not re-run |
| 38 | 5 U.S.C. 13107(c) bars commercial use and use in soliciting money | CONFIRMED | S6; the news-media exception is now stated |
| 39 | ThirdBranch: 13,106 PDFs today; robots.txt allows crawling; only two CSVs, unrelated | CONFIRMED | S15 sitemaps and robots.txt |
| 40 | No flags or structured data "on the site" | CORRECTED | True of the home page, one judge page and the sitemaps; scope narrowed to what was opened |
| 41 | A November write-up "states a plan" for automated cross-referencing at the mirror | NOT SUPPORTED BY SOURCE | S16 (2026-11-30): the host writes that he "offered to help build" such a layer and calls automatic flagging "the end state". Reworded in sections 8, 9 and 15 |
| 42 | CourtListener: 32,336 disclosure rows, 1,901,720 investment rows, snapshot 2026-09-30 | CONFIRMED | Re-ran `01_disclosures_by_year.py` on the saved bulk files; S12 listing |
| 43 | CourtListener disclosure data "ends at 2020" | CORRECTED | 1,759 rows for 2020, 14 for 2021, 12 for 2022, none later: "effectively ends" |
| 44 | Dockets file 5.14 GB; opinion clusters 2.47 GB | CONFIRMED | S12 listing: 5,144,011,100 and 2,467,613,433 bytes |
| 45 | Bulk files "free of known copyright restrictions" | CONFIRMED | S12 help page |
| 46 | Assigned-judge id on 85.8% (2022), 88.9% (2023), 78.5% (2024), 71.0% (2025) of sampled district civil dockets; 10-20% more with a name only | CONFIRMED | Re-ran the analyst's script on the saved 7.28% sample |
| 47 | Supreme Court recusal software: "nine justices since March 2026" | CORRECTED | S21 (2026-02-17): revised rules supporting the software take effect 16 March 2026; the release does not count justices |
| 48 | Wall Street Journal: three reporters, about a year | CORRECTED | S24 confirms three reporters and a start in late September 2020 and says the review took "months"; the year is an inference from dates |
| 49 | Academic paper [S22]: holdings linked to case outcomes | CONFIRMED | Crossref and OpenAlex metadata: title, journal, four authors |
| 50 | The paper covers cases to 2021 | SOURCE UNREACHABLE | No abstract in Crossref or OpenAlex; earlier reviewers recorded 403 from the publisher and SSRN; not retried. Stays search-result only |
| 51 | Open source: an extractor (2020) and a CSV flattener (2022) | CONFIRMED | S37 repository metadata |
| 52 | Commercial trackers leave "judges" open | CORRECTED | S38: one tracker published a report on Supreme Court justices' trades dated 2022-05-19. The other's home page has no mention of judges |
| 53 | McClatchy repository holds evidence packets for congressional trades | NOT SUPPORTED BY SOURCE | S34 README today describes only local map data; a `ptr` folder exists. The Congress reading is the second reviewer's inference |
| 54 | Investigate Europe 2026: declarations against cases, expert-reviewed | CONFIRMED | S28, 2026-07-23; "no tool or dataset" narrowed to "none mentioned on the page" |
| 55 | Probe: 37 reports, 2,115 rows, 1,547 transactions, no empty descriptions; 380 rows missed (15.2%) in three reports, 348 in one; zero sequence breaks; one of five issuer reports lost at row level | CONFIRMED | Re-ran `parse2025_probe.py`, `check_seq.py` and `letter_ids.py`; every missed line carries an amount, so they are rows. Added: 64 parsed descriptions contain stray text |
| 56 | 465 of 1,655 parsed Second Circuit rows have wrapped descriptions | CONFIRMED | Same re-run |
| 57 | "Many 2025 rows carry tickers in brackets" | CORRECTED | 773 of 2,115 parsed rows (37%), in parentheses |
| 58 | Probe took "about an hour"; timeline of six weeks; stage 2 of 8 to 12 weeks | UNSOURCED | The analyst's own account and estimates |
| 59 | Monthly cost: domain about $1.50, hosting and archive $0 | UNSOURCED | No price page cited or opened |
| 60 | 13 May 2027 is five years since the Act | CONFIRMED | S7 |
| 61 | Reports for 2026 are due 15 May 2027 | CORRECTED | S4 gives 15 May as the yearly deadline; 15 May 2027 is a Saturday, so the effective date may shift |
| 62 | Spouse and dependent labels are removed by regulation | CONFIRMED | S20, section 550.30(c)(1), revised 2024-09-23 |
| 63 | "Funds are exempt under 28 U.S.C. 455(d)(4)" | CORRECTED | Section 455(d)(4)(i): not a financial interest "unless the judge participates in the management of the fund" (govinfo, U.S. Code 2024 edition) |
| 64 | H.R. 11235 passed the House 296-126 on 9 Dec; received in the Senate 10 Dec; covers the President, Members and justices | CONFIRMED | Roll call 346; bill-status API (latest action 2026-12-10); bill text adds the Vice President |
| 65 | H.R. 11236 failed 242-177 under a two-thirds rule | CONFIRMED | Roll call 345, 9 Dec 2026. The source key cited only roll call 346; fixed |
| 66 | No later action on H.R. 11236 | SOURCE UNREACHABLE | The bill-status API returned 429 (demo-key rate limit) twice; not worked around |
| 67 | Fix the Court's post says H.R. 11236 omits magistrate and bankruptcy judges | CONFIRMED | S1 |
| 68 | "Both House bills lapse on 3 January 2027 unless the Senate acts" | CORRECTED | Only H.R. 11235 is before the Senate; H.R. 11236 failed in the House. The end date of the Congress is not sourced in the document |
| 69 | Rule 7.1 amendment projected for 1 December 2027 | CONFIRMED | S18 lists Civil Rule 7.1 under 1 December 2027 |
| 70 | Security incidents involving judges rose 57 percent in fiscal 2025 | CONFIRMED | S23; wording tightened to the source's "security incidents of significant concern" |
| 71 | "Nothing in the official or competitor picture changed between 18 and 21 December" | CORRECTED | Holds for the pages re-opened (portal home page, the two sheets, the feed, bill status); narrowed to those |
| 72 | "Redundancy within 12 to 24 months is likely [as V-2]" | CORRECTED | The second review said "medium to high"; one of its grounds is row 41. Now "plausible" |

**Claims that nobody does something: fresh searches and what they found.**

- *No structured table of holdings for report years 2021-2025.* Channels: two web searches (structured or downloadable judge disclosure data for 2022-2025; parsed datasets of judges' transaction reports), seven GitHub repository searches, four GitHub code searches (portal host name, form heading, mirror host name, watchdog file pattern), Hacker News (3), Zenodo, Harvard Dataverse, Hugging Face (2) and OpenAlex. No structured 2021-2025 table was found. Nearest items: a 2023 public sheet, apparently Fix the Court's, summarising transactions of 106 Article III judges and last updated May 2023 [F1]; a DuckDB repackaging of the CourtListener files [F2]; a civic-platform repository whose test fixtures refer to trades read from Supreme Court justices' annual reports [F3]; a quantitative-trading repository that only cites the portal as a source. None covers circuit or district judges' holdings for 2021-2025.
- *No measurement of holdings-to-case overlaps for any year after 2021.* One web search for 2023-2026 analyses returned the 2014 and 2021 studies and the April 2026 Louisiana report, which covers one region and one set of cases. OpenAlex returned nothing relevant from 2024 onward. No counterexample found.
- *No parser for the current forms in open source.* Covered by the GitHub searches above. No counterexample found.
- *No GAO audit of conflict screening.* One Firecrawl search. No counterexample found; see row 33.
- *Commercial trackers do not cover judges.* Counterexample in part: row 52.

Search counts for the fact-check: WebSearch 3 (standard); Firecrawl 1; GitHub 14 searches (7 repository, 5 code, 2 issue) plus about 15 direct reads; Hacker News 3; Zenodo 1; Dataverse 1; Hugging Face 2; OpenAlex 2; Crossref 1; Internet Archive 1. Refusals recorded and not worked around: gao.gov (403), the bill-status API (429).

Additional sources opened by the fact-checker on 2026-12-21 (not in the source key):

- F1 https://docs.google.com/spreadsheets/d/1cimePh8pC8cQECTQoW6-5gdYn1WAnXLI-LCosjFxphs
- F2 https://github.com/ian-nason/courtlistener-database
- F3 https://github.com/ThePillory/thepillory-web (file `workers/sync/test/scotus.test.mjs`)
- F4 https://fixthecourt.com/robots.txt ; https://thirdbranch.icu/robots.txt ; https://pub.jefs.uscourts.gov/robots.txt
- F5 https://www.govinfo.gov/content/pkg/USCODE-2024-title28/html/USCODE-2024-title28-partI-chap21-sec455.htm
- F6 https://api.crossref.org/works/10.1016/j.jacceco.2026.101949
- F7 Transactions sheet linked from S1: https://docs.google.com/spreadsheets/d/1IEcjwoNeg3OqIoXNe_hAHBH9uEpqqmZL7Buev0TBPfQ
- F8 The thirteen circuit pages linked from https://fixthecourt.com/cca-fdrs/
- F9 https://api.github.com/repos/freelawproject/courtlistener/issues/1867 , /2295 and /2682 (comments of 2026-12-18)

**Residual concerns.**

1. The probe's "15% missed" figure comes from one unusual report: 348 of the 380 missed rows are in a single file. It shows that silent loss happens; it is not an estimate of a typical loss rate across circuits.
2. The count of 237 reports for 2025, the 13% missing share and the file count in the 48-hour test are mid-November figures from the watchdog's tracker. Its pages list more files now for at least two circuits, and one circuit's file names carry no year, so the present total for 2025 was not established.
3. The Journal's findings are verified only through the ABA Journal summary and the Chief Justice's report; the Journal's own articles were not opened by any reviewer.
4. The accounting paper's sample period, the status of H.R. 11236 after 9 December and the 2004 GAO report rest on search results or on the analyst's earlier read, because the sources refused or rate-limited direct requests.
5. Nobody has seen the portal's search and download screens, so the 100-file batch limit, sorting and the form of downloads are second-hand (Free Law Project, 2024; Fix the Court, 2026).
6. The provenance of the mirror's files is unverified, and whether anyone is building the automated flagging described in the podcast write-up is unknown; the correction in row 41 lowers the evidence for a near-term competitor but does not rule one out.
7. The letter-coded layout was re-checked only on nine 2023 files from one circuit; 2021, 2022 and 2024 files were not re-tested here.
8. Cost and effort figures (hours, weeks, dollars) are the analyst's estimates with no source.
9. Absence findings are limits of search, not proof: private work at the organizations named, paid legal-analytics products and non-indexed datasets were not checked.
