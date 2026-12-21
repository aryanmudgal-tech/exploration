# K13 deep dive: age-on-arrival series and retrospective-filing ledger for FDA device reports

Date: 2026-12-21. Labels: **[V-me]** opened or computed by this analyst on 2026-12-21; **[V-1]**, **[V-2]**, **[V-R]** opened or computed on 2026-12-18 by the first analyst, the second reviewer or the replication analyst; **[INF]** inference; **[SPEC]** speculation; **[FC]** opened or re-computed on 2026-12-21 by an independent fact-checker (details in the fact-check log at the end). "Summary" after V-me means the page was read through a summarising fetch tool. S-numbers resolve to URLs in the source key. All counts are unvalidated openFDA counts of reports (not events or patients) built on awareness dates that manufacturers supply. Nothing here says that any firm broke a reporting rule. Device makers are not named in the text; their names appear only inside source titles and URLs.

> **Summary**
>
> **What it is.** A short open data release, not a monitoring product. Part one: a yearly and monthly series since 2019 of how many manufacturer reports reached FDA more than 180 days after the awareness date the manufacturer supplied. Part two: a sourced ledger of the large waves of such reports, giving product code, reporting site, receipt window, count, age distribution, the share whose own text says the report comes from a retrospective review, and dated links to FDA letters and recalls. A script refreshes both each quarter.
>
> **Verdict.** Worth a 48-hour test first, and after that only as a four-to-six-week data release: it is not worth months of evenings and should not be the developer's main project. The fact-check leaves this verdict in place but weakens the case for it (see "Changed by the fact-check").
>
> **Scores.** Impact 3, gap 2, recognition 3, adoption 3, sophistication 2, feasibility 5 (2.75 on the mission weights; it was 3.00 with gap 3 before the fact-check).
>
> **New today.** A subscription newsroom already runs a recurring column on this database whose headlines describe report backlogs at named firms (the piece opened is dated 2026-07-15); both earlier reviews missed it [S16; the column and the headline are FC through a search-engine listing, the date is the analyst's and was not re-checked]. A paid product for industry built on the same files appeared by 2026-12-10 [S17, FC]. The 2026 count re-ran exactly with separately written code [V-me; FC a third time]. No change was found on the official pages since 2026-12-18 [FC].
>
> **Changed by the fact-check (2026-12-21).** (1) Gap is lowered from 3 to 2. A search-engine excerpt of the subscriber column says one piece gave the share of a firm's monthly reports made within the 30-day period, which is the condition section 16 set for lowering the score [S16, FC excerpt only; INF]. (2) The statement that no regulator publishes both dates was wrong: Health Canada's public incident extract carries a receipt date and an awareness date for 325,271 of 327,430 incidents [S35, FC]. (3) "Most reports say they come from a retrospective review" is not yet supported: 57.8% contain the word "retrospective", 39.0% the phrase "retrospective review" [S1, FC]. (4) A paper on report timeliness for one device class was published on 2026-12-21 [S36, FC title only], so academic work on the measure did not stop with the 2025 paper. (5) "Every number has been validated" was too strong and has been narrowed. All headline counts re-ran.

## 1. The problem

A device maker must report a death, serious injury or reportable malfunction to FDA within 30 calendar days of becoming aware of it (21 CFR 803.50) [S25, V-R]. Each public record carries the date FDA received it and the awareness date the maker entered [S1, V-R]. No open, continuing series of how old reports are on arrival was found [V-1, V-2, V-me; FC searches in the log]. Fixed-period academic studies exist [S2, S4, S36], and a subscriber column has reported a firm-level on-time share at least once [S16, FC search excerpt only]. Batches of reports about events logged months or years earlier therefore enter the public database looking like new activity, and a clinician, researcher or reporter cannot tell a new problem from an old one being filed now.

**Example, published.** In a BMJ study of 4,432,548 reports received from September 2019 to December 2022, 9.1% arrived more than 180 days after the awareness date. One glucose monitor accounted for 7% of all late reports (late meaning more than 30 days), and nearly all of them arrived in March 2021, the month of a recall [S2, V-me, full text read today; FC].

**Example, 2026.** From January to November 2026 FDA received 3,287,803 manufacturer reports; 458,568 (13.9%) arrived 181 or more days after the supplied awareness date, the highest share in any year since 2019 [S1, S18; V-R; total re-run V-me; total, 2026 count and the 2022 share re-run FC]. One glucose-monitor product code (QBJ) had 84,871 such reports in the second quarter, 73,502 in the third and 50 in October and November [V-me, FC]. 57.8% of the 458,568 (265,003) contain the word "retrospective" and 39.0% (178,940) the exact phrase "retrospective review"; 97.2% are malfunction reports and 479 are death reports [V-R, FC]. The second reviewer's firm-level query places most of the April-to-September wave at one maker, whose FDA warning letter of 2026-01-23 cites quality-system rules and not the reporting rule [S8; V-2, V-me summary; letter text FC]. The firm-level query itself was not re-run in full; in one month checked (June), one manufacturer-name string held 77% of that code's 181-day-plus reports [FC]. No cause is inferred.

## 2. Evidence

| Who | What they said | Date | Source, label |
|---|---|---|---|
| Researchers (BMJ) | 13.6% of reports late on the makers' own dates; three makers held 54.8% of late reports; the authors noted FDA's reluctance to single out firms and wrote that non-government groups could publish such a list | 2025-03-12 | S2 V-me, FC |
| Researchers (BMJ) | 55% of 6,308 summary reports were past the deadline | 2026-10-14 | S4 V-2 (abstract), FC (abstract); S28 V-me |
| ICIJ | Covered that study; reports that summary reporting continued under exemptions that were never made public | 2026-11-20 | S5 V-me, FC |
| Two senators | Asked GAO for "data, including the number of adverse events not submitted in a timely manner" (question 8) | 2023-12-13 | S6 V-me (PDF text), FC |
| GAO | GAO-26-107619 is about recalls; both recommendations "Open", with HHS written comments received in June 2026; the product page carries an "Adverse events" topic tag but says nothing on the timeliness of adverse-event reports, and the full report mentions those reports only as background | 2025-12-08 (released 2025-12-12) | S7 V-me (summary), V-2; FC from the full report and an archived product page of 2026-12-08 [S40], because the live product page refused a scripted request (HTTP 403) |
| FDA | A warning letter to an infusion-set site cites 21 CFR 803.50(a)(1) and (a)(2) for unreported events and records the firm's plan to review past complaints and submit newly identified reports | 2026-01-08 | S9 V-me (summary), FC (page text) |
| HHS OIG | Lists ensuring the safety, effectiveness and availability of FDA-regulated products among its top management and performance challenges | 2026 | S31, discovery scout 2026-12-18; FC |
| The Capitol Forum | Recurring subscriber column on this database; a piece dated 2026-07-15 refers in its headline to late reports after FDA scrutiny | 2026 | S16 V-me (headline and date only); FC: column and headline confirmed from the URL and a search-engine listing, site not opened, date not re-checked |
| Patient Safety Solutions newsletter | December 2026 column relays the BMJ summary-report findings to hospital safety readers | 2026-12 | S28 V-me, FC |
| A device maker, to MedTech Dive | Its late reports came from a retrospective review of service records after an inspection | 2025-03-18 | S19 V-1, FC |

Not found: any agency, hospital, newsroom or advocate asking for a continuing tool [V-1, V-2; two more searches V-me; three more FC]. The nearest thing found is the remark in the BMJ 2025 paper, already in the table, that organisations outside FDA could publish a list. Timeliness of adverse-event reports is absent from the draft user-fee commitment letter [S15, V-2; FC by text search of the PDF], and FDA's page still shows only that draft, with content current as of 2026-07-10 [S15, V-me summary; FC].

## 3. Existing workflow

1. A reporter or researcher searches FDA's MAUDE page or openFDA by brand or product code and reads narratives one at a time [V-1].
2. To measure delay, an academic group downloads the bulk files, writes one-off code, publishes a paper and stops: the BMJ 2025 dataset is still version 1, issued 2025-02-03 [S3, V-me, FC].
3. Subscribers to a paid newsroom column or a paid search tool read someone else's monthly selection [S16, S20].
4. Regulatory staff at device makers pull counts for periodic safety reports; a new paid product serves that job [S17, V-me, FC archived page].
5. FDA acts case by case through inspections and warning letters; no published FDA timeliness statistics were found [V-1; three more searches FC]. S2 says only that FDA has been reluctant to single out firms.

## 4. The bottleneck

- **No computed field.** Neither FDA's search page nor openFDA can filter on receipt date minus awareness date. An exact count needs one clause per receipt day or a local copy of about 13.5 GB of zipped files for 2019 to 2026 [S18, V-R; index read V-me; 13,469 MB FC].
- **FDA's own bulk server refused scripted downloads** on 2026-12-18 [V-R, V-2].
- **The feed has artifacts.** Ten receipt days in August and September 2026 hold 169,270 manufacturer reports of which 167,091 lack an awareness date; report keys jump at 2026-07-16 [V-R; the day counts match the package file, FC; the key jump comes from a three-partition bulk sample and was not re-run].
- **Context lives in free text.** Whether a wave is a declared retrospective review is stated only in narratives [V-R; sample V-me].
- **Exemptions are not public** according to ICIJ's report [S5, V-me, FC], so some delay has explanations no outsider can see.
- **Site identity is implicit.** The reporting site is recoverable only from the report-number prefix [V-1; one case V-me].

## 5. Proposed product

**First public version (about week 6).** A static page and a download folder.

- *Series.* By receipt month and year since 2019: manufacturer reports, reports with lag 31 to 122, 123 to 180 and 181 or more days (the first band overlaps permitted quarterly summary reporting [S24, V-R]), undated reports shown beside them, feed-artifact days listed and excluded, a marked break at 2026-07-16.
- *Ledger.* One row per wave (a product code and reporting site with at least 1,000 reports of 181+ days in a quarter): product code and name, registration-number prefix and site, receipt window, count beside all reports from that site, age quartiles, event-type mix, share with a "retrospective review" phrase, share listing a recall as remedial action, summary-reporting eligibility, and dated links to any FDA warning letter or recall for that site or code.
- *Lookup.* Type a product code, see its monthly series and waves.
- *Downloads.* CSV and Parquet, codebook, snapshot date and file hashes, method note that leads with what the data cannot show, corrections log.

Fixed wording: "reports FDA received more than 180 days after the awareness date the manufacturer supplied".

**After six months.** Two quarterly refreshes with a DOI each; cross-check against bulk files; ledger back to 2019; snapshot diffs showing what FDA restated.

**It does not** rank firms, use "late", "violation" or "concealed" as its own words, send alerts, reclassify deaths, use a language model, compute recall ageing, republish narratives or contact names, or give an all-industry percentage as its headline.

## 6. Target users

| User | What they would do |
|---|---|
| Health-policy researchers behind the two BMJ papers | Extend a 2019 to 2022 result to 2026 without rebuilding it |
| Investigative and trade reporters (ICIJ, MedTech Dive, RAPS, STAT, KFF Health News) | Check whether a spike is new events or old ones; cite a sourced number |
| Senate HELP and House Energy and Commerce health staff; the two offices behind the 2023 letter | Use the number GAO did not supply during the 2027 user-fee reauthorization |
| GAO health-care analysts | Outside replication if they scope follow-up work [SPEC] |
| Patient-safety newsletter editors and the Association of Health Care Journalists | A reference table for readers |

Hospital purchasing committees are not realistic users [INF, V-1].

## 7. Available data

| Dataset | Size, format, freshness | Terms and limits | Verified |
|---|---|---|---|
| openFDA device events [S1] | 27,115,485 JSON records; last updated 2026-12-09; latest receipts November 2026 (a December query returns nothing) | CC0, "unvalidated" disclaimer [S34, V-1]; 1,000 requests a day without a key, 120,000 with a free key [S34, V-me] | V-me: five headline counts re-run; FC: re-run again |
| openFDA bulk export [S1] | 380 partitions, 19,031 MB zipped, export 2026-12-18; no 2026 Q4 partition; 557,028 records under "All other data" | Same | V-me index only; V-R three partitions; FC index |
| FDA MDR files [S10] | Current-year base file 3,216,872 records; monthly | Page current 2026-11-16; server refused scripts on 2026-12-18 [V-R; not re-tested] | V-me (summary); FC page text |
| openFDA recalls [S23] | 60,043 records, updated 2026-12-18 | CC0 | V-me, FC |
| openFDA classification [S21] | Summary-reporting flag per product code | CC0 | V-me: 11 codes; the five largest 2026 codes are "Ineligible" (FC) |
| openFDA registration listing [S22] | Updated 2026-12-07 | CC0 | V-me, FC: one registration number resolved to its site |
| FDA warning letters [S8, S9] | One web page per letter; no API was looked for or used | Public | V-me: two letters (summary); FC: both letters, page text |
| BMJ 2025 data and code [S3] | Stata files, version 1 | CC BY 4.0 [V-1, FC] | V-me, FC: no version 2 in DataCite |
| Company filings (SEC full-text search) | For firms' own explanations | Refused an undeclared automated request (HTTP 403) [V-me; not re-tested] | Not used |

Where October and November 2026 records sit in the bulk export was not determined.

## 8. Competitive analysis

| Actor | Covers | Leaves open |
|---|---|---|
| **Government.** FDA MAUDE search, openFDA, MDR files | Raw records | No lag measure [V-1] |
| FDA AEMS [S11] | Page still dated 2026-03-11; says nothing on device timing [V-me summary; FC page text] | The public dashboard did not finish loading in about a minute today, so its device coverage is unchecked |
| GAO-26-107619 [S7] | Recalls | Report timeliness |
| **Newsrooms.** The Capitol Forum "MAUDE Monthly" [S16] | Subscriber-only; the analyst recorded ten pieces on its public search page and a date of 2026-07-15 on the one opened [V-me; not re-opened]; headlines refer to report backlogs at several named firms. A search-engine excerpt read on 2026-12-21 says one piece gave the share of a firm's January reports that were made within the 30-day period [FC, excerpt only, year not shown] | Article text is locked, and the site's robots file reserves its content against AI training and AI input and disallows named AI crawlers [S37, FC], so the analyst read only headlines and one date and the fact-checker did not open the site at all. On the excerpt evidence the column has reported a firm-level on-time share at least once; how often, for which firms, and whether it computes lags beyond the 30-day test is unknown. No open dataset is visible |
| ICIJ [S5]; Hunterbrook Media [S26, V-2]; ProPublica [V-1] | Single stories; ICIJ's device database last grew in 2019 [V-1] | No series |
| **Commercial.** Device Events [S20] | Paid search, trend visualisations and email notifications; founder co-authored the 2026 study [V-2; S4 FC] | The home page loaded on 2026-12-21 without a CAPTCHA and names no timeliness measure [FC]; inner pages and features are unchecked. On 2026-12-18 the second reviewer received a CAPTCHA page [V-2] |
| MDR Ledger [S17] | Paid evidence packages for regulatory staff (free tier; $299 a package; $1,490 a year; $399 a month); loads FDA bulk and change files; tracks AEMS status | Archived home page of 2026-12-10 shows no lag or awareness-date measure; the live site answered HTTP 429 [V-me; FC, including a 429 on its robots file] |
| Basil, Atlas Compliance, ClearDocket, seal.run | Industry intelligence, inspection citations, count surges | No lag measure seen on the pages the earlier reviewers opened [V-1, V-2; not re-opened] |
| **Open source.** Recall-linkage and count-spike projects from November 2026 [S29, V-2; creation dates FC]; twelve FDA-MAUDE repositories created since 2026-12-10 in a GitHub search for "maude" on 2026-12-21 [FC; the analyst counted nine] | Recall joins, classifiers, dashboards | None was found publishing an age-on-arrival series. One earlier recall-prediction project computes the awareness-to-receipt lag as a model feature [S38, FC]. Code search for the awareness-date field with "retrospective" returns 0 [V-me, FC] |
| **Academic.** BMJ 2025 with code [S2, S3]; BMJ 2026 [S4]; MAUDE-Atlas and PyMAUDE [S30, V-2]; a paper on the timeliness, completeness and follow-up of reports for surgical robotic systems, published 2026-12-21 [S36, FC title and machine summary only] | Method, 2019 to 2022 result, infrastructure, one device class | No all-device update found: 19 citing papers in Europe PMC [V-me, FC] and 62 citing works in OpenAlex [S41, FC], none a continuing tracker judging by titles |
| **Non-U.S.** | Health Canada publishes a receipt date and an incident-awareness date for each incident in its public Medical Device Incidents extract: 327,430 incidents in the extract dated 2026-07-31, of which 325,271 carry both dates [S35, FC]. The earlier reviews opened the landing page but did not examine the fields. The EU's EUDAMED vigilance module is still listed as in development [S39, FC] | Whether anyone publishes a lag series from the Canadian file was not checked |

## 9. Differentiation

- **Different from what was found:** free, all product codes, per-record lag with denominators, published code, and the makers' own stated explanation beside each count. The paid column selects firms for subscribers and has reported a firm-level on-time share at least once [S16, FC search excerpt only]; the BMJ 2025 series stops in 2022; a December 2026 paper covers one device class [S36].
- **Why others have not:** FDA will not single out firms [S2]; academics publish once; vendors sell to industry and lawyers [V-1]; a newsroom sells the analysis.
- **What would stop them next month:** nothing. The replication took about 500 requests in all, and its series script about 12 minutes [S18, V-R; FC]. The BMJ group, either vendor or the newsroom could publish the same table. The only durable assets are the frozen snapshots, the validation record and neutral wording.

## 10. Technical feasibility

**Architecture.** openFDA bulk partitions (about 13.5 GB zipped) → slim Parquet of eight fields plus phrase flags → DuckDB on a laptop → CSV, Parquet and a static site. The count endpoint is an independent second route to every headline number. No server, no model calls.

**Hard parts, honestly sized.**
1. *Exact lag counts.* Day-level clauses work and have been run three times independently [V-R; V-me; FC]; the local-file route is planned and has not been run on full data.
2. *Artifacts and restatements.* A rule flags days with at least 1,000 reports and 90% undated [V-R]. A vendor reports that FDA's November 2026 change file re-issued 19.87 million records [S17, third-party claim; the claim is on the archived page, FC]. Each release freezes and hashes its snapshot and publishes a diff against the previous one.
3. *Site attribution.* Report-number prefix to registration listing. In three samples of 300 records today no report number repeated within a sample, and in two samples one prefix carried more than one name string [V-me; no script for these samples is in the replication package, so they were not re-run]. A product code can hold more than one firm.
4. *Phrase flag.* In 600 old-on-arrival 2026 reports containing "retrospective" (six pulls, not random), 582 (97%) contained the phrase "retrospective review", in the commonest wordings as the stated reason for submitting; none used the word in a clinical-study sense [V-me; no script in the replication package, not re-run]. The pulls were not representative: across all 265,003 such reports the exact phrase appears in 178,940, which is 67.5% [S18, V-R; both counts re-run FC]. A stratified hand check must precede release.
5. *Enforcement links.* Manual. Test today: an FDA letter dated 2026-01-08 quotes a report number; its prefix resolves to the same site in the registration listing; reports under that prefix rose from about 1,000 a month in January and February 2026 to between 11,687 and 22,127 a month from April to November. Only 916 of that year's reports carried an awareness date on or before 2025-06-30 (919 on the fact-checker's query), and 128,485 of the 137,418 received from April carried 2026 awareness dates [S9, S22, S1; V-me; FC]. No cause is inferred. The lesson is methodological: an age measure alone misses surges of current-dated reports, so the ledger must show counts beside age.

This is ingestion, careful counting and curation. It is not hard engineering.

**Validation.** Calibration against BMJ 2025 within about 0.5 points, the largest gap being 0.53 (done) [V-R; package file read FC]; three separately written implementations agree on 458,568 (done) [V-R, V-me, FC]; API against bulk for two quarters within 0.5%; a 300-record stratified hand check of the phrase flag with the error rate published; an outside reader before release.

| Weeks (10 to 15 hours each) | Milestone |
|---|---|
| 1 | Free API key, frozen snapshot, series re-run, bulk files local |
| 2 | Wave rule, artifact list, site attribution |
| 3 | Phrase flag and hand check; eligibility flags |
| 4 | Letters and recalls linked for roughly 30 to 40 waves; bulk cross-check |
| 5 | Method note, static page, outside read |
| 6 | Release with DOI; then about three hours a quarter |

**Monthly cost.** Domain about $2; static hosting $0; API key $0; archive DOI $0; laptop compute. Under $5.

## 11. Adoption strategy

Plan only; nobody has been contacted.

1. **Washington University in St. Louis, corresponding author of the BMJ 2025 paper** (co-authors at Minnesota, Yale and UCSF [S2, V-me, FC]). Why now: their series ends in 2022 and 2026 is the highest year since. Show a two-page brief and the table reproducing their published shares. Ask for a critical read.
2. **Device Events, its founder** (a former FDA official according to ICIJ [S5, FC], co-author of the 2026 study [S4, FC]). Why now: that study is two months old and concerns exemptions, which may explain some waves. Show the method note and artifact-day list. Also the likeliest competitor.
3. **ICIJ, the reporter on the 2026-11-20 article.** Why now: a follow-up on individual rather than summary reports. Show the ledger with FDA record links.
4. **MedTech Dive and RAPS, the reporters who covered the 2025 paper.** Why now: an update to a story they ran. Show it once an academic has read it.
5. **Health staff of the two Senate offices behind the 2023 letter, then HELP and Energy and Commerce staff.** Why now: FDA must send its user-fee recommendations to Congress by 2027-01-15, and the current authority expires 2027-09-30 [S13, S14; V-me; FC]. Show a one-page memo answering question 8, caveats first.

## 12. Public demonstration

- **Launch finding:** the 2026 figure with its two qualifiers in the same sentence: concentrated in five product codes (77.7%), and with the word "retrospective" in 57.8% of the reports' own text (the phrase "retrospective review" in 39.0%) [V-R, FC]. "Mostly self-described as retrospective review" is not established until the hand check is done.
- **Visual:** monthly bars 2019 to 2026 of 181+ day reports, coloured by product code, with each wave labelled and artifact days hatched.
- **Lookup:** product code to series and ledger rows.
- **Caveats on the page:** reports are not events; dates are self-reported; a lag is not a finding that a rule was broken; retrospective filing can be remediation; exemptions are unpublished; the feed changed systems in July 2026; December is missing.

## 13. Impact measurement

| When | Leading | Lagging | Threshold |
|---|---|---|---|
| 3 months | One outside reader named in the method note; release with DOI | One trade or newsroom mention, or one academic acknowledgement | Both leading items, at least one lagging |
| 6 months | Two refreshes on time; one unsolicited data question | Two citations in press, a paper or a congressional document | At least two citations |
| 12 months | Three people who used two releases | Use in a user-fee hearing record, a GAO or CRS product, a peer-reviewed paper or a national story | At least one, or archive |

## 14. Failure conditions

- No substantive reply from any of the five within 14 days of sending the brief (2027-01-20 if sent by 2027-01-06): stop.
- The Capitol Forum column, a vendor or an academic group is shown to publish the same lag figures openly: reduce to a replication note.
- API and bulk counts differ by more than 2% for a quarter, or the phrase flag is under 90% precise: stop until explained.
- December 2026 receipts are still absent from openFDA on 2027-01-31, or FDA announces a successor feed without both date fields: pause.
- Fewer than two outside uses by six months after release: one last refresh, then archive.
- A firm shows a material error the method cannot fix: withdraw that row and say so publicly.

## 15. Verified facts, reasonable inferences, speculation

**Verified**
- 3,287,803 manufacturer reports were received in January to November 2026; 458,568 had a lag of 181+ days; 431,929 had no awareness date [S1; V-R, V-me, FC].
- The five largest product codes hold 214,262, 58,103, 55,191, 15,247 and 13,493 of them [V-R, V-me]. These rest on top-100 lists per quarter and are lower bounds; a month-by-month re-run gave 55,197 and 15,251 for the third and fourth [FC].
- Product codes with at least 1,000 such reports in a quarter numbered 8 in 2024, 8 in 2025 and 21 in 2026; with at least 5,000, 3, 3 and 8 (lower bounds; top-100 codes per quarter) [V-me; the same numbers from top-100 lists per month, FC].
- The method matches BMJ 2025 within about 0.5 points (largest gap 0.53) on the paper's sample [V-R].
- Yearly 181+ shares for 2019 to 2026 were 1.5, 1.0, 7.2, 10.2, 4.1, 5.8, 4.3 and 13.9% [V-R; 2022 and 2026 re-run FC, the other years read from the package file].
- FDA's device-files page and AEMS page carry the same dates and wording as on 2026-12-18; openFDA's updates page has no notice on device events [S10, S11, S12; V-me; FC].
- A warning letter dated 2026-01-23 to a glucose-sensor site cites quality-system regulations and not Part 803 [S8, V-me summary; FC page text].
- No bill on device-report timeliness appeared in two GovInfo searches of the 119th Congress [V-me] or in six more [FC]. The searches did surface a bill on the recall process (S. 3421 and H.R. 6594, introduced 2025-12-10); its text did not match the adverse-event search terms and was not read.
- Health Canada's public incident extract carries both a receipt date and an awareness date per incident [S35, FC].

**Inference**
- The paid column lowers the news value of firm-level 2026 waves, and on the search-excerpt evidence it has reported at least one firm-level on-time share. No open series or ledger was found.
- After the first release the ledger gains roughly 3 to 8 large rows a year.
- The 2026 rise reflects a few very large waves, not a general change in reporting.

**Speculation**
- An academic refresh or vendor feature within 12 to 24 months: perhaps one in three [V-2's estimate].
- Hearings in the first half of 2027 will touch postmarket reporting.
- A firm might object formally to a ledger row.

## 16. Scores on the rubric

- **Impact 3.** Context for a niche of researchers, reporters and staff; the path to a decision is indirect.
- **Gap 2 (was 3).** Method published through 2022; firm-level 2026 waves covered behind a paywall, where a search-engine excerpt indicates the column has reported a firm's on-time share [S16, FC excerpt only]; plumbing sold commercially; one device class covered by a December 2026 paper [S36]. An open, reproducible all-device series and ledger were not found elsewhere and remain the wedge. This document said the score would fall to 2 if the column computes lags; on the excerpt evidence it is lowered [INF]. Reading the column's own text (question 6 in section 19) could move it either way.
- **Recognition 3.** A trade-press item is plausible if an academic vouches; national coverage would need a newsroom to re-run it.
- **Adoption 3.** Usable without permission and matches a documented request, but nobody has asked for continuing use.
- **Sophistication 2.** Ingestion, exact counting, phrase rules and manual linkage.
- **Feasibility 5.** Six weeks, under $5 a month; the risk is feed continuity, not build effort.

## 17. The most important assumption still unvalidated, and a 48-hour experiment

**Assumption.** That at least one credible professional wants this enough to check it and put a name to it, and that the paid column has not already made the finding stale. The headline counts have been re-run independently three times. The phrase flag, the site-attribution samples and the API-to-bulk comparison have not been validated, and no demand has.

| Hours | Work | Output |
|---|---|---|
| 0-6 | Freeze a snapshot with a free API key; re-run the replication scripts; cross-check 2026 Q2 against its ten bulk partitions (675 MB) | Series CSV; API-to-bulk difference |
| 6-16 | Build ledger rows for the 8 product codes with a 5,000+ quarter in 2026; hand-read 200 narratives stratified by wave | Ledger CSV; phrase-flag error rate |
| 16-22 | List every headline of the paid column and any unlocked text; note which waves it already names | Overlap table |
| 22-36 | Write a two-page brief, a method note and one chart, with the wording rules applied | PDF and repository |
| 36-48 | Send to the five people in section 11, in that order, asking for a critical read | Sent log |

**Pass (within 14 days):** two substantive replies, at least one from an academic or reporter who checks a number or agrees to review; API-to-bulk difference under 0.5%; phrase precision at least 95%; the overlap table shows the open series is not already published.
**Fail:** no substantive reply; or a reply that an equivalent update is in press; or either data check misses its threshold.

## 18. Candidate launch headlines

| Headline | Must be true | Already verified |
|---|---|---|
| "In the first 11 months of 2026 FDA received about 459,000 device reports more than six months after makers say they learned of the problem. More than half use the word 'retrospective' in their own text." (The earlier wording, "Most say they come from retrospective reviews", is not supported yet.) | Bulk cross-check holds; phrase precision measured, and the hand check shows what the word refers to; December added or excluded by name | Count, share, 57.8% keyword share, 39.0% exact-phrase share [V-R; count V-me; FC] |
| "Three-quarters of 2026's old device reports sit in five device types, three of them glucose monitors." | Same | 77.7%; code names [V-R, V-me, FC] |
| "The number senators asked GAO for in 2023, computed from public records." | Framed as a lag, not as "untimely" in the legal sense | Letter text; GAO scope [V-me, V-2, FC] |
| "A ledger of every large wave of old device reports since 2019, with what each maker said." | Ledger built and hand-checked | Wave counts for 2024 to 2026 [V-me, FC] |

Not supportable: "late reporting is rising", or any headline using "violation", "hid" or a firm ranking.

## 19. Questions for the developer

1. Is a six-week data release acceptable as the project, or must the project carry months of real engineering? If the second, drop K13.
2. Two product codes are in effect two companies [V-2 firm-level query; not re-run in full]. Are you comfortable publishing that under your own name, and would you pay for one legal read first?
3. Would you hand the finding to an academic group or newsroom and accept that the byline is theirs?
4. Do you have any professional or financial ties to device makers or to funds that trade them? Short sellers already use this database [V-2; S26 FC: the publisher states that its affiliated fund held a short position at publication].
5. Will you keep a quarterly refresh going for two years, including through a change of FDA feed?
6. Would you request a trial of the paid column to see exactly what it already publishes?

## Source key

- S1 https://api.fda.gov/device/event.json and https://api.fda.gov/download.json
- S2 https://pmc.ncbi.nlm.nih.gov/articles/PMC11898541/ (text via https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11898541/fullTextXML)
- S3 https://data.mendeley.com/datasets/mydr3vdzcr/1 and https://api.datacite.org/dois/10.17632/mydr3vdzcr.1
- S4 https://doi.org/10.1136/bmj-2026-100812
- S5 https://www.icij.org/investigations/implant-files/medical-device-makers-have-gotten-worse-at-disclosing-when-their-products-harm-people-new-study-finds-the-fda-let-them/
- S6 https://www.durbin.senate.gov/imo/media/doc/letter_to_gao_refdaoversightofmedicaldevicerecallsfinal.pdf
- S7 https://www.gao.gov/products/gao-26-107619 and https://files.gao.gov/reports/GAO-26-107619/index.html
- S8 https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/abbott-diabetes-care-inc-722046-01232026
- S9 https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/unomedical-device-sa-de-cv-719428-01082026
- S10 https://www.fda.gov/medical-devices/medical-device-reporting-mdr-how-report-medical-device-problems/mdr-data-files
- S11 https://www.fda.gov/safety/fda-adverse-event-monitoring-system-aems
- S12 https://open.fda.gov/about/updates/ and https://api.fda.gov/status
- S13 https://www.law.cornell.edu/uscode/text/21/379j-1
- S14 https://www.federalregister.gov/documents/2026/07/08/2026-13778/medical-device-user-fee-amendments-public-meeting-request-for-comments
- S15 https://www.fda.gov/industry/medical-device-user-fee-amendments-mdufa-fees/medical-device-user-fee-amendments-2028-mdufa-vi and https://www.fda.gov/media/193465/download
- S16 https://thecapitolforum.com/maude-monthly-abbott-cgm-low-reading-problem-continues-to-grow-as-company-discloses-additional-death-medline-reports-hundreds-of-late-reports-in-wake-of-fda-scrutiny-maude-data-reveals-additional-i/ and https://thecapitolforum.com/?s=maude+monthly
- S17 http://web.archive.org/web/20261210034145/https://mdrledger.com/ and https://github.com/BigBalli/mdrledger-mcp
- S18 Replication package in this repository: `05-validation/K13-device-report-lateness-monitor/README.md`
- S19 https://www.medtechdive.com/news/bmj-medical-device-adverse-events-late-reporting/742781/
- S20 https://www.deviceevents.com/
- S21 https://api.fda.gov/device/classification.json
- S22 https://api.fda.gov/device/registrationlisting.json
- S23 https://api.fda.gov/device/recall.json
- S24 https://www.federalregister.gov/documents/2018/08/17/2018-17770/
- S25 https://www.ecfr.gov/current/title-21/part-803
- S26 https://newsletter.hntrbrk.com/p/dexcoms-fatal-flaws
- S28 https://www.patientsafetysolutions.com/docs/December_2026_Postmarketing_Surveillance_of_Medical_Devices.htm
- S29 https://github.com/anton-schedel/maude-recall-risk and https://github.com/krishna6116/Medical-Device-Quality-Copilot
- S30 https://doi.org/10.21203/rs.3.rs-11789568/v1
- S31 https://www.oig.hhs.gov/documents/tmc/11981/2026_OIG_TMPCs.pdf
- S34 https://open.fda.gov/terms/ and https://open.fda.gov/apis/authentication/
- S35 https://hpr-rps.hres.ca/mdi_landing.php and https://hpr-rps.hres.ca/files/extract.zip (extract folder dated 2026-07-31; field meanings in its "Glossary of Fields.pdf")
- S36 https://doi.org/10.1007/s11701-026-04399-x (title and date via https://api.crossref.org/works/10.1007/s11701-026-04399-x ; abstract not available to the fact-checker)
- S37 https://thecapitolforum.com/robots.txt
- S38 https://github.com/benedict-brunker/medical-device-recall (file `wiki/planning/event_date_fields.md`)
- S39 https://health.ec.europa.eu/medical-devices-eudamed/overview_en
- S40 http://web.archive.org/web/20261208171350/https://www.gao.gov/products/gao-26-107619
- S41 https://api.openalex.org/works?filter=cites:W4408406037
