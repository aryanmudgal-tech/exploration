# K04 validation: judges' disclosed holdings against parties in their cases

Independent replication and stress test of the first analyst's data claims for idea K04.
All work was done on **2026-12-18** from public sources. Nothing here names a judge, a case or a
company-judge pair: counts and rates only.

Labels: **VERIFIED** = opened or computed today (URL given); **INFERENCE** = reasoned from verified facts;
**SPECULATION** = guess; **[SEARCH-RESULT ONLY]** = seen in a search snippet, page itself not opened.

## 1. Bottom line

- The first analyst's five data claims hold. Four reproduce exactly; the portal claim reproduces as to the
  facts but its conclusion ("cannot be collected automatically") needs narrowing.
- The open disclosure data really does stop at report year 2020, and 2020 is partial: 60% of sitting district
  judges have a 2020 report in the file, against 81% for 2018.
- A caption-level match is feasible from bulk files alone, and I ran one on a 7.3% sample of the docket file
  for 2011-2019. The headline is how much the number depends on definitions:
  **720 raw name overlaps shrink to 155 (21.5%) after basic checks, and to 22 (3.1%) under the tightest
  caption-level definition.** A raw name match is not publishable.
- Nothing computed here says anything about 2021-2025. That period can only be measured after hand collection
  from the judiciary's portal.

## 2. Claims replicated

| # | First analyst's claim | Status | My number | Method |
|---|---|---|---|---|
| 1 | Disclosure bulk file has 32,336 rows; last substantial year is 2020 | REPRODUCED | 32,336 rows; by report year 2018: 2,296, 2019: 2,254, 2020: 1,759, 2021: 14, 2022: 12, none later | `01_disclosures_by_year.py`, full parse of `financial-disclosures-2026-09-30.csv.bz2` |
| 2 | Investments file has 1,901,720 rows | REPRODUCED | 1,901,720 rows; 27,404 flagged redacted; 208,568 from 2020 reports | same script, `financial-disclosure-investments-2026-09-30.csv.bz2` |
| 3 | Portal needs a named registration each session and a CAPTCHA, so later reports cannot be collected automatically | PARTLY | Registration each access: yes. Google reCAPTCHA (invisible type) on the registration step: yes. "Cannot be automated": unattended collection, yes; but Free Law Project reported batch downloads of 100 inside a manually opened session | Read the portal home page HTML and Free Law Project issue #3961; no form submitted |
| 4 | Dockets bulk file is about 5.1 GB with case-name and assigned-judge fields | REPRODUCED | 5,144,011,100 bytes; header has `case_name`, `assigned_to_id`, `assigned_to_str`; 93.0% of sampled 2011-2019 federal district civil dockets carry `assigned_to_id` | HTTP HEAD plus 38 range requests, `02_sample_dockets.py` |
| 5 | No bulk party file | REPRODUCED | 1,111 objects under `bulk-data/`, none for parties or attorneys | `00_list_bulk_files.py` |

Caveats found while replicating (all VERIFIED by computation unless marked):

- **2020 is partial.** 1,753 filers in 2020 against 2,249 in 2018 (78%). Among people recorded as sitting
  district judges, 743 of 1,236 (60%) have a 2020 report; 944 of 1,163 (81%) have a 2018 report
  (`completeness_article3_by_year.csv`; the denominator comes from CourtListener's judge database and looks
  somewhat inflated in recent years, so treat shares as approximate).
- **The row count includes duplicates.** 83,238 of the 208,568 investment rows from 2020 reports (39.9%) are
  exact duplicates of another row in the same report (same description, codes, dates and page); 15,253 (10.0%)
  for 2019; about 1% for 2014-2018 (`investment_rows_quality.csv`).
- **The file is frozen.** Its byte size has not changed since the 2025-01-31 snapshot (investments: since
  2025-02-28); newest row created 2023-08-31 (`bulk_file_types.csv`, `disclosures_summary.json`).
- **The format bites.** The files are PostgreSQL CSV with backslash escapes; they parse cleanly only with
  `escapechar='\\'` and `doublequote=False`.
- **A second bulk route to party names exists.** The bulk `fjc-integrated-database` file (279.6 MB) has
  `plaintiff` and `defendant` text columns (schema file, VERIFIED), and dockets carry `idb_data_id`. I did not
  download it (size limit). CourtListener's own party and attorney tables exist in the schema but are not
  exported in bulk; the REST API returned 401 without a token.
- **The portal has its own full-text search.** Fix the Court reports that searching one company name on the
  portal returns "270 disclosure hits, but many of those are false hits" (VERIFIED quote, source 9). A
  "neutral holdings lookup" is therefore an improvement on an existing capability, not a new one.

## 3. Extensions

### (a) Disclosures by year and completeness of 2018-2020

`outputs/disclosures_by_year.csv` has every year 1987-2022. Key rows:

| Report year | Disclosure rows | Distinct filers | Investment rows | Share of sitting district judges with a report |
|---|---|---|---|---|
| 2017 | 2,256 | 2,247 | 144,681 | 83.6% |
| 2018 | 2,296 | 2,249 | 159,570 | 81.2% |
| 2019 | 2,254 | 2,235 | 153,105 | 76.8% |
| 2020 | 1,759 | 1,753 | 208,568 (39.9% duplicates) | 60.1% |
| 2021 | 14 | 13 | 100 | 0.2% |
| 2022 | 12 | 12 | 379 | 0.1% |

Free Law Project's coverage page (source 4, VERIFIED) describes 2019 as a "partial set", 2020 as "Only
received ~1200 disclosures" and 2021 as "None received".

### (b) Conditions for obtaining and reusing reports; manual effort

Statute, 5 U.S.C. 13107 (source 5, VERIFIED text):

- (b)(2): a report may be provided only "upon a written application by such person stating (A) that person's
  name, occupation, and address; (B) the name and address of any other person or organization on whose behalf
  the inspection or copy is requested; and (C) that such person is aware of the prohibitions on the obtaining
  or use of the report. Any such application shall be made available to the public".
- (c)(1): "It shall be unlawful for any person to obtain or use a report (A) for any unlawful purpose; (B) for
  any commercial purpose, other than by news and communications media for dissemination to the general public;
  (C) for determining or establishing the credit rating of any individual; or (D) for use, directly or
  indirectly, in the solicitation of money for any political, charitable, or other purpose."
- (c)(2): civil penalty "in any amount not to exceed $10,000".
- (d): reports are public "for a period of 6 years after receipt", then "shall be destroyed".
- 2022 amendment (Pub. L. 117-125, quoted in the notes to the section): reports must be on the database
  within 90 days "in a full-text searchable, sortable, and downloadable format".

Judiciary regulations, Guide to Judiciary Policy Vol. 2D Ch. 5 (source 6, VERIFIED, last revised
2024-09-23): section 540 requires Form AO 10A "or [to] register for access to the online database"; section
540.20 says reports "will be provided via reliable electronic means at no charge"; section 550.10 repeats the
six-year retention; section 550.30(c)(1) removes "spouse's and dependents' names, initials, and designations";
section 560 repeats the four prohibited uses.

Portal home page (source 7, VERIFIED): "Users must register each time they access this system"; the form
requires first name, last name, occupation, address, city, state, postal code, country and "Requesting on
Behalf of"; the user affirms "that this request for examination is a matter of public record"; the page loads
Google reCAPTCHA with `data-size="invisible"` on the registration step. It covers "reports ... that judges
filed in 2022 and future years"; earlier reports need Form AO-10A. `robots.txt` is `Allow: /`. I did not
register, submit anything, or see the search and download screens.

INFERENCE on reuse: neither the statute nor the regulations address republication as such; the limits are the
four prohibited uses. Free Law Project and Fix the Court both republish reports (VERIFIED that they do). A
paid tier or a donation appeal tied to the data would sit close to (c)(1)(B) and (D). Not legal advice.

INFERENCE on the six-year clock: reports filed in 2022 (covering 2021) leave the portal from 2028, so a
2021-2025 archive has a deadline.

Manual effort (INFERENCE unless marked):

- Volume. About 2,200 judges must file each year (VERIFIED, Fix the Court, source 8); CourtListener has
  2,235 to 2,366 filers a year for 2011-2019 and a mean of 10.0 pages per report in 2018 (VERIFIED by
  computation). Five report years is roughly 11,000 annual reports and 110,000 pages, plus amendments and
  transaction reports (count unknown).
- Steps seen on the public page: accept terms, fill about ten required fields, pass the invisible reCAPTCHA, enter.
  Search and download steps: NOT TESTED.
- Free Law Project wrote in April 2024 that "The website restricts downloads to 100 disclosures at a time"
  (source 3). If hand selection in batches of 100 works: about 110 batches, 10 to 20 hours for the backlog and
  3 to 5 hours a year after that. If only one report at a time at about a minute each: about 185 hours for the
  backlog and 37 hours a year.
- Parsing is easier than for the old data. Ten reports for 2021-2025 taken from Fix the Court's public copies
  (two per year, one circuit) all had a text layer (2,049 to 4,683 characters a page, 6 to 14 pages, 38 to
  152 KB) and a Part VII heading. There are two layouts: letter-coded tables for 2021-2024 and a new 2025 form
  with dollar ranges and per-asset transaction sub-tables (`new_format_pdf_test.json`). Ten files from one
  circuit is a small sample.

### (c) Plans or funding to extend the database past 2020

- VERIFIED (source 2): Free Law Project roadmap issue, open, created 2024-09-20, last updated 2024-09-25,
  proposes "A scraper for the new gov't disclosure website" and "Inclusion of all the data we have that hasn't
  yet been added to the disclosures DB", estimates "Two months", and says "We've never gotten a dime that I
  can think of for financial disclosure work".
- VERIFIED (source 3): issue #3961, open since 2024-04-11, no comments: "the AO will no longer be providing
  financial disclosure deliveries".
- INFERENCE: Free Law Project already holds some post-2020 reports that are not in the bulk data.
- VERIFIED: the disclosure-specific posts under Free Law Project's "financial-disclosures" tag are all dated
  2021 (source 4b), and its director's letter of 2026-12-09 (https://free.law/2026/12/09/directors-letter/)
  mentions disclosures only in the site footer. One web search found no funding announcement. Absence of
  evidence only.
- VERIFIED (source 8): Fix the Court published a 2021-2025 database for circuit judges on 2026-11-16 and
  "has not yet decided whether to create a disclosure database comprising district, magistrate and/or
  bankruptcy judges". It is the most likely organisation to close this gap first.
- GitHub repository searches (7 queries) found data mirrors and Free Law Project's old extractor, and no
  holdings-to-case matcher.

### (d) Holdings-to-caption match, 2011-2019, on a 7.3% docket sample

Design (all in `02_sample_dockets.py` and `03_match_holdings_to_captions.py`):

- **Dockets.** 38 evenly spaced 10 MB byte ranges of `dockets-2026-09-30.csv.bz2` (380 MB fetched; 374.4 MB
  in complete bzip2 blocks, so the sampling fraction is 7.28%). 5,206,875 docket rows parsed, 1,842,949 from
  federal district courts. Kept: civil dockets (docket number contains `-cv-`) filed 2011-2019 with an
  `assigned_to_id`: 149,192, of which 145,983 (97.8%) are assigned to someone with a disclosure for the filing
  year.
- **Issuers.** 503 S&P 500 constituents as listed on Wikipedia on 2026-12-18, plus 24 hand-added former
  constituents and a short alias table (former names, well-known subsidiary brands). 534 name phrases.
- **Holding classes.** Each investment row that names an issuer is classed as explicit equity (stock cue or
  ticker), bare name, fund, account, bond or insurance.
- **Raw overlap.** A civil case filed in year Y, assigned to a filer whose year-Y report has any row naming
  an issuer whose name also appears in the case caption.
- **Strict overlap.** As raw, and (1) the holding is explicit equity, or a bare name of a non-financial
  issuer; and (2) the issuer name begins a party name in the caption, with a corporate cue required for
  dictionary-word names.
- **Strictest.** As strict, and the caption names the parent itself (not an affiliate) and the holding row
  carries a year-end value code.

Results (`match_summary.json`, `match_by_year.csv`):

| Step | Overlaps in sample | Share of raw |
|---|---|---|
| Raw name overlap | 720 | 100% |
| After holding-type check | 165 | 22.9% |
| After name-collision check (= strict) | 155 | 21.5% |
| Strict, parent named in caption | 43 | 6.0% |
| Strict, holding has year-end value | 92 | 12.8% |
| Strictest (both) | 22 | 3.1% |

Reasons a raw overlap failed the holding-type check (a case can have several): account 323, bare name of a
financial firm 152, fund 55, bond 18, insurance 10.

| Rate, pooled 2011-2019 | Raw | Strict | Strictest |
|---|---|---|---|
| Per 10,000 assigned civil cases | 49.3 | 10.6 (95% interval 7.9 to 13.3, jackknife over the 38 chunks) | 1.5 |
| Per 100 district-judge-years (8,687 judge-years) | 113.9 | 24.5 | 3.5 |
| 2018 alone, per 100 judge-years (12 strict overlaps in sample) | 64.0 | 17.5 | 2.9 |

Other facts about the 155 strict overlaps: 91 distinct judges, 62 of them with one overlap; the five judges
with most overlaps account for 21.9%; 47 courts, the largest with 12.9%; 41 issuers, the top five with
54.8%; 112 (72%) name an affiliate rather than the parent; 23 (14.8%) of the cases ended within 30 days of
filing; 5 are assigned to filers outside the district-judge denominator (23.7 per 100 without them).

Hand reading of all 155 captions (`hand_review_tally.json`, INFERENCE): 145 (93.5%) name the issuer or a
same-brand affiliate; 3 (1.9%) name a different company that shares a brand; 7 (4.5%) name a bank or plan in
a nominal capacity (trustee, benefit plan). No docket entries were read, so recusal, reassignment and
judicial action are unknown for every item.

Holdings side, full data, no sampling (`holdings_side_by_year.csv`): each year from 2011 to 2020, 54% to 58%
of district-judge filers with extracted investments list at least one strict equity holding in this issuer
universe (2018: 514 of 916, 56.1%).

Benchmarks:

- Wall Street Journal, 2021, as summarised by the ABA Journal (source 10, VERIFIED): 131 judges, 685 cases,
  forms of "about 700 federal district and appeals judges from 2010 through 2018"; the Administrative Office
  said the cases were "less than three one-hundredths of 1% of the 2.5 million civil cases filed". That is
  about 2.7 per 10,000 civil cases (my arithmetic), and at least 10.9 per 100 judge-years among the roughly
  700 judges reviewed (INFERENCE; upper bound on the denominator).
- My strict caption-level rate (10.6 per 10,000) is about four times the Journal's verified rate and my
  strictest rate (1.5) about half of it. INFERENCE: the verified truth lies between my two tiers; perhaps one
  strict overlap in four would survive newsroom verification. My issuer universe is narrower than the
  Journal's, so this comparison is rough.
- Journal of Accounting and Economics, 2026, doi 10.1016/j.jacceco.2026.101949 [SEARCH-RESULT ONLY; the
  publisher page and SSRN returned 403]: district courts 2000-2021; a party's chance of a favourable decision
  is 4.1 points higher when the judge owns its stock. No comparable per-judge-year count was available.

### (e) Reforms since 2021 and evidence on whether overlaps still occur

| Reform | Date | Evidence |
|---|---|---|
| Courthouse Ethics and Transparency Act, Pub. L. 117-125: online database, posting within 90 days | 2022-05-13 | VERIFIED, source 5 |
| Transaction reports for trades over $1,000 "made on or after Aug. 11, 2022", due within 45 days | 2022 | VERIFIED, source 6, section 210.45 |
| Mandatory conflict screening policy "amended in 2022": recusal list reviewed "at least semiannually", semiannual certification, chief judges report annually | 2022 | VERIFIED, source 11 |
| Portal live | Nov. 2022 | VERIFIED as Fix the Court's statement, source 8 |
| Advisory Opinion 57: the 10% disclosure threshold "creates a threshold rebuttable presumption of control" of a party by a parent | text current as of 2026-09-08 | VERIFIED text, source 12; date of the change [SEARCH-RESULT ONLY] |
| Supreme Court recusal-check software; rules effective 2026-03-16 | 2026-02-17 | VERIFIED, source 13 |
| Posting compliance: 1,184 of 2,200 (53.8%) 2025 reports by Aug. 13, 2,054 (93.4%) by Nov. 13, 2026 | 2026 | VERIFIED, source 8 |

Do overlaps still occur? **No systematic post-2021 measurement was found.** What exists:

- VERIFIED (source 9): Fix the Court counts "at least 199 federal judges (9.8%)" holding one named technology
  stock at the end of 2025, and in a hand review of 50 judges' recent transaction reports, 26 bought stock.
- INFERENCE: the precondition (individual stock ownership by judges) is still common. Whether assignment
  overlaps still occur at the 2010-2018 rate after the 2022 screening changes is unknown, and is the one
  question this project could answer that nobody has.

## 4. Expert objections, tested

| # | Objection | Test | Verdict |
|---|---|---|---|
| 1 | Most name matches are bank accounts, funds, bonds or insurance, which are not a disqualifying "financial interest" (28 U.S.C. 455(d)(4); Advisory Opinions 57 and 106) | 555 of 720 raw overlaps (77%) rest only on such holdings or on an unclassifiable bare name of a financial firm | **FATAL for a raw name-match count.** Survives only with a published holding-type rule |
| 2 | A caption name is not the party: subsidiaries, trustees, benefit plans and unrelated firms with the same brand | 112 of 155 strict overlaps (72%) name an affiliate; on reading, 3 are a different company and 7 are nominal-capacity parties; control of affiliates was not checked | NEEDS_CAVEAT: report parent-named and affiliate-named separately |
| 3 | Assignment is not participation. The judge may have recused, been replaced, or done nothing; the bulk file shows only the current assigned judge and no docket entries. The Administrative Office called the 2021 cases "inadvertent mistakes, flaws in software and simple human error" | Cannot be tested from bulk data. 23 of 155 (14.8%) ended within 30 days. The Journal's verified rate is about a quarter of my strict rate | NEEDS_CAVEAT for aggregates; **FATAL for naming any case without reading the docket** |
| 4 | Timing and ownership. An annual report does not show when in the year a holding was bought or sold, or whose asset it is | 63 of 155 strict overlaps (41%) have no year-end value code, so the holding may have been sold before the case or the code lost in extraction; regulations remove spouse and dependent labels | NEEDS_CAVEAT: say "reported in the annual report for the filing year", never "owned while presiding" |
| 5 | Pre-2021 data, extraction artefacts and coverage gaps make the rate unreliable and say nothing about today | 39.9% duplicate rows in 2020; text is OCR with visible errors; 19% of sitting district judges lack a 2018 report; sample-implied civil filings swing from 151,000 to 375,000 a year against 282,936 official for 2018 (source 14), because rows are clustered on disk; issuer list is S&P 500 only | NEEDS_CAVEAT: pooled rates and intervals only; no single-year claims; no claim about 2021-2025 |
| 6 | Name collisions with surnames and common words make matching useless | Only 10 of 165 overlaps were dropped by the collision rule and 3 of 155 survivors were wrong on reading | FAILS as a general objection (it is a minor error source next to objection 1) |
| 7 | The count is driven by a handful of judges or one court | 91 judges, top five 21.9%, largest court 12.9% | FAILS, with the note that concentration is real but moderate |

## 5. Definitions a first public version would need

1. **Name of the measure:** "apparent overlap between a reported holding and a captioned party in an
   assigned civil case". Never "conflict", "violation" or "failure to recuse".
2. **Case:** federal district civil docket, by filing year, where the docket's assigned judge is the filer.
   State that the field shows the latest assigned judge and that recusal and judicial action are not observed.
3. **Holding:** a Part VII row naming an issuer's equity (stock wording, ticker, or a bare non-financial
   issuer name). Funds, deposit and brokerage accounts, bonds, insurance and annuities are excluded. Bare
   names of financial firms are counted separately as "unclassified".
4. **Issuer universe:** a frozen, published list per year, wider than the S&P 500.
5. **Party:** the issuer name must begin a party name. Publish parent-named and affiliate-named counts
   separately; count an affiliate only where control is documented.
6. **Timing:** "reported in the annual report covering the filing year". A stricter tier requires a year-end
   value; from 2022, use transaction-report dates.
7. **Denominators and uncertainty:** per 10,000 assigned civil cases and per 100 judge-years, pooled over
   years, with intervals that respect the sampling design and a stated coverage rate.
8. **Publication rule:** aggregates only. Any named item requires a docket read, a holding-date check and a
   request for comment first.

## 6. Strongest finding fully supported today

In CourtListener's open data for 2011-2019, 54% to 58% of district-judge filers each year reported at least
one individually named large-company stock, and in a 7.3% sample of dockets, 720 raw name overlaps between a
judge's reported holdings and a party in a civil case assigned to that judge fell to 155 after excluding
funds, accounts, bonds, insurance and name collisions: about 10.6 per 10,000 assigned civil cases (95%
interval 7.9 to 13.3), or roughly 25 per 100 district-judge-years.

Caveat in one sentence: these are caption-level overlaps in pre-2021 data, limited to S&P 500 names, from a
clustered sample, with no check of recusal, judicial action, holding dates or ownership, so they are
candidates for review and not findings about any judge.

## 7. Feasibility notes

- **Volumes.** Disclosures 5.6 MB, investments 36.6 MB, dockets 5.14 GB compressed (about 71 million rows by
  extrapolation). Total downloaded today: about 435 MB.
- **Rate limits.** None met on the S3 bucket. CourtListener's API returned 401 without a token. The journal
  page and SSRN returned 403; I did not work around them.
- **What made the docket file usable.** bzip2 blocks decode independently, so byte ranges plus
  `bzip2recover` gave valid CSV without the whole file (2,409 blocks, none bad, no malformed rows).
- **What broke.** (1) Default CSV parsing; (2) rows are stored in disk order, not random order, so
  single-year estimates from a range sample are unreliable; (3) my first holding-type rule misfiled equity
  held in retirement wrappers and had to be rewritten; (4) the first collision rule let through names that
  appear mid-party; (5) old reports are OCR text with garbage strings among the commonest descriptions.
- **Hardest step.** Not collection or parsing. It is deciding, per overlap, whether the caption entity is the
  issuer or a controlled affiliate and whether the judge acted in the case. That needs docket entries and
  corporate-family data that are not in any bulk file.
- **Workload implied.** 155 strict overlaps in a 7.28% sample over nine years is about 240 candidate cases a
  year nationwide in this issuer universe (INFERENCE), before widening the universe; at 20 minutes each that
  is about 80 hours a year of verification.
- **What could stop one person.** Twice-yearly manual portal sessions under their own name on a public
  record; two PDF layouts already and no guarantee the form stays stable; the verification workload; the
  solicitation clause, which rules out funding the work by donations tied to it; and Fix the Court or Free
  Law Project publishing the same dataset first.

## 8. Sources (all accessed 2026-12-18)

1. CourtListener bulk data listing: https://com-courtlistener-storage.s3-us-west-2.amazonaws.com/?list-type=2&prefix=bulk-data/ (snapshot 2026-09-30 files under `bulk-data/`)
2. Free Law Project roadmap issue: https://github.com/freelawproject/foresight/issues/11
3. Free Law Project issue on the new portal: https://github.com/freelawproject/courtlistener/issues/3961
4. CourtListener disclosure coverage: https://wiki.free.law/c/courtlistener/help/data-coverage/judicial-financial-disclosures ; 4b. https://free.law/tag/financial-disclosures/
5. 5 U.S.C. 13107: https://www.govinfo.gov/content/pkg/USCODE-2025-title5/html/USCODE-2025-title5-partIV-chap131-subchapI-sec13107.htm
6. Guide to Judiciary Policy, Vol. 2D (financial disclosure): https://www.uscourts.gov/sites/default/files/guide-vol02d.pdf
7. Judiciary disclosure portal home page and robots.txt: https://pub.jefs.uscourts.gov/
8. Fix the Court, circuit-judge database post, 2026-11-16: https://fixthecourt.com/2026/11/fix-the-court-creates-its-own-disclosure-database-for-circuit-judges-finds-more-posted-than-expected/ ; deadline post, 2026-11-05: https://fixthecourt.com/2026/11/fix-the-court-gears-up-for-second-financial-disclosure-deadline/ ; public report copies: https://fixthecourt.com/cca-fdrs/
9. Fix the Court, holdings post, 2026-12-09: https://fixthecourt.com/2026/12/widespread-judicial-ownership-of-nvidia-underscores-need-to-include-third-branch-in-any-federal-stock-ban-bill/
10. ABA Journal summary of the 2021 Wall Street Journal investigation: https://www.abajournal.com/news/article/131-federal-judges-oversaw-cases-involving-companies-in-which-they-or-their-families-owned-stock
11. Guide to Judiciary Policy, Vol. 2C, Ch. 4 (mandatory conflict screening): https://www.uscourts.gov/file/35739/download
12. Published advisory opinions (Vol. 2B, Ch. 2; No. 57): https://www.uscourts.gov/sites/default/files/document/guide-vol02b-ch02.pdf
13. Supreme Court press release, 2026-02-17: https://www.supremecourt.gov/publicinfo/press/pressreleases/pr_02-17-26
14. U.S. District Courts, Judicial Business 2018: https://www.uscourts.gov/statistics-reports/us-district-courts-judicial-business-2018
15. S&P 500 constituent list: https://en.wikipedia.org/wiki/List_of_S%26P_500_companies (API, section 1)

Search log: WebSearch 3 (Free Law Project plans; the 2026 paper; post-2021 overlap evidence). Firecrawl 1.
GitHub: 7 repository searches, 1 issue search, 5 issue reads. Hacker News 2. OpenAlex, Crossref and Semantic
Scholar lookups for the 2026 paper (no abstract returned).

## 9. Not tested

- The portal's search, download, batch limit and any per-download checks (would require registering).
- Any 2021-2025 holdings-to-case match.
- Docket entries, recusal orders, corporate disclosure statements, or corporate-family data for any overlap.
- Appellate, bankruptcy and magistrate assignments; criminal cases.
- The FJC bulk file's party columns; the CourtListener API with a token.
- The pending civil-rule change on corporate disclosure statements mentioned by the first analyst.
- Whether transaction reports are text PDFs and how many are filed each year.

## 10. How to re-run

Needs Python 3 (standard library only), `curl`, `bzip2recover`, `pdftotext` and `pdfinfo`. About 435 MB of
downloads and 15 to 40 minutes. Run Python with `-I`; keep downloads and scripts in separate folders.

```
DL=/path/to/empty/download/dir ; OUT=/path/to/output/dir ; S=scripts
B=https://com-courtlistener-storage.s3-us-west-2.amazonaws.com/bulk-data
for f in financial-disclosures financial-disclosure-investments people-db-people people-db-positions courts; do
  curl -s -o $DL/$f-2026-09-30.csv.bz2 $B/$f-2026-09-30.csv.bz2; done
curl -s -o $DL/sp500_wikitext.json 'https://en.wikipedia.org/w/api.php?action=parse&page=List_of_S%26P_500_companies&prop=wikitext&section=1&format=json'
python3 -I $S/00_list_bulk_files.py $OUT
python3 -I $S/01_disclosures_by_year.py $DL $OUT
python3 -I $S/04_completeness.py $DL $OUT
python3 -I $S/02_sample_dockets.py $DL 38 10000000      # 380 MB of range requests
python3 -I $S/03_match_holdings_to_captions.py $DL $OUT   # add --show N to read N matches on screen only
python3 -I $S/05_quality_checks.py $DL $OUT
python3 -I $S/06_new_format_pdf_test.py $DL $OUT
```

Notes: the S&P 500 list changes over time, so match counts will drift slightly on a later run; the name
collision filter uses `/usr/share/dict/words` where present; `03` reads `dockets_sample_stats.json` written by
`02`. Outputs in `outputs/` are the ones produced on 2026-12-18.
