# K04: Continuous cross-check of federal judges' holdings against parties in their cases

**Verdict: WOUNDED (confidence: medium).** Nobody publishes the cross-check, but the idea as framed rests on a data layer that stopped in 2020, on a government portal that blocks automation with a CAPTCHA and per-session identity registration, and on output that names judges; only a narrower, periodic, human-reviewed version is buildable by one person.

Research date: 2026-12-18. Labels: VERIFIED = source opened today; INFERENCE = reasoned from verified facts; SPECULATION = guess. [OPENED] / [SEARCH-RESULT ONLY] mark each source.

## 1. The idea as tested (and the surviving wedge)

**As framed:** a standing pipeline that, whenever disclosures or periodic transaction reports post, matches each judge's holdings (with corporate parents and subsidiaries) to parties in that judge's cases and gives reporters ranked evidence packets.

**What broke:**
1. The "open data layer" does not cover the period that matters. CourtListener's disclosure data effectively ends with 2020 reports (section 4).
2. Reports filed since 2022 exist only on the judiciary's portal, which requires a named registration every session and loads Google reCAPTCHA. "Continuous" automated collection is not possible without defeating an access control.
3. Any public per-judge flag is, in effect, an allegation of a 28 U.S.C. § 455 violation. The known 2024-2026 cases are mostly grey-zone (affiliates, non-party interests), where automated matching is weakest.

**Surviving wedge (scored in section 11):** a periodic (twice-yearly, after the August and November posting deadlines) reproducible audit, not a monitor:
- manually obtained reports parsed into an open structured dataset for filing years 2021-2025, which nobody publishes;
- exact and parent-level matching of individually named securities against captioned parties in the judge's cases, using CourtListener bulk dockets;
- public output limited to aggregates and a neutral holdings lookup ("which judges in court X reported company Y"); named case overlaps released only after manual docket verification and a request for comment, preferably through a watchdog or newsroom.

## 2. Sweep for existing solutions

### (a) Government systems

| Name | What it does | Status / date | Covers | Leaves open | Opened? |
|---|---|---|---|---|---|
| Judicial Conference mandatory conflict screening (Guide to Judiciary Policy, Vol. 2C, Ch. 4) https://www.uscourts.gov/file/35739/download | Requires automated screening in CM/ECF against each judge's own "financial recusal list"; judges update lists at least semiannually; chief judges report annually to circuit councils, including "any observed failure to identify a conflict" | Adopted 2006, amended March 2022; page footer "last revised December 18, 2026" | Prevention inside the courts | Not public; depends on each judge's list; no outside audit; reports to councils are not published (INFERENCE) | [OPENED] |
| Judiciary disclosure portal (JEFS) https://pub.jefs.uscourts.gov/ | PDFs of reports filed 2022 onward, including transaction reports | Live; HTTP 200 | Raw documents | No structured data, no case linkage; registration plus reCAPTCHA | [OPENED] home page only |
| Supreme Court recusal software https://www.supremecourt.gov/publicinfo/press/pressreleases/pr_02-17-26 | In-house software compares parties and attorneys with lists from each chambers | Rules effective 16 March 2026 | Nine justices | Internal; lower courts excluded | [OPENED] |
| Civil Rule 7.1 amendment https://www.uscourts.gov/forms-rules/pending-rules-and-forms-amendments | Parties must disclose any publicly held business organization that "directly or indirectly" owns 10% or more (grandparents) | In the October 2026 Supreme Court package; projected effective **1 December 2027** | Better inputs for internal screening, and better public parent data for an outside matcher | Not an audit | [OPENED] page and package PDF |
| GAO / inspector-general work | None found | gao.gov search returned 403 to curl | n/a | n/a | Not checked |

### (b) Commercial products

| Name | Finding | Opened? |
|---|---|---|
| Unusual Whales, "Stock Trading on SCOTUS" https://unusualwhales.com/i_am_the_senate/scotus | One report dated 19 May 2022 on justices' trades; not a tracker, no case matching | [OPENED] |
| Quiver Quantitative https://www.quiverquant.com/ | Home page lists Congress and executive datasets; zero mentions of judges | [OPENED] home page |
| Capitol Trades | HTTP 403 to curl | Not checked |
| Lex Machina, Docket Alarm, Trellis, Bloomberg Law analytics | No conflict product surfaced in any search | [SEARCH-RESULT ONLY, negative] |

INFERENCE: 5 U.S.C. § 13107(c)(1)(B) makes it unlawful to use the reports "for any commercial purpose, other than by news and communications media", which plausibly explains the empty commercial field (statute text VERIFIED at https://www.law.cornell.edu/uscode/text/5/13107 [OPENED]).

### (c) Open-source projects

| Name | What it is | Last activity | Covers | Opened? |
|---|---|---|---|---|
| freelawproject/courtlistener (disclosure models, bulk export) | The data layer through 2020 | Active repo; disclosure ingestion stalled | Data only | [OPENED] issues |
| freelawproject/foresight issue #11, "Enhance financial disclosure DB with search and new scraper for gov't website" | Roadmap item: scraper for the new portal plus holdings search. Text says "We had that role at first, but haven't been maintaining it" and "We've never gotten a dime ... for financial disclosure work, but it is popular" | Open; created 2024-09-20, last update 2024-09-25 | Nothing yet | [OPENED] |
| freelawproject/courtlistener issue #3961 | Notes that the Administrative Office stopped delivering disclosures; the portal has reCAPTCHA and a 100-per-download limit | Open; 2024-04-11, no comments | n/a | [OPENED] |
| flooie/disclosure-extractor | Extractor for the old form layout | Pushed 2020-08 | Parsing only | [OPENED] metadata |
| VolVox99/Judge-Financial-Disclosures | Flattens the CourtListener API to CSV | 2022-02, 2 stars | Data only | [OPENED] README |
| ian-nason/courtlistener-database | DuckDB mirror of bulk files | 2026-11, 0 stars | Data only | [OPENED] metadata |

GitHub repository searches for "judge stock conflict recusal", "judicial recusal stock", "jefs uscourts": 0 results. No open-source matcher found.

### (d) Academic

| Name | What it does | Date | Covers | Opened? |
|---|---|---|---|---|
| Harit, Parupati, Pinto, Sadka, "Judge financial holdings and case outcomes: Evidence from judge financial disclosures", Journal of Accounting and Economics, doi 10.1016/j.jacceco.2026.101949 | Links judges' disclosed holdings to case outcomes | Published 2026-10-14; SSRN version 2022 | A one-off research match at scale. Abstract and data years not retrieved (SSRN and ScienceDirect returned 403). INFERENCE: built on the pre-2021 CourtListener data | Metadata [OPENED] via OpenAlex; content [SEARCH-RESULT ONLY] |
| Johnson and Parton, "Judges Breaking the Law: An Empirical Study of Financially Interested Judges Deciding Cases", North Carolina Law Review (2020) | Earlier empirical match | 2020 | One-off | Metadata [OPENED] |

No maintained academic dataset or dashboard found.

### (e) Independent developers

| Name | Finding | Opened? |
|---|---|---|
| "Judicial Integrity Tracker" (press-release page on a manus.space site) | A search summary described a tool that "cross-references judges' financial holdings with the corporate parties appearing in their court dockets". The page returned HTTP 502 twice; the Internet Archive has no snapshot. Existence, coverage and activity are unverified | [SEARCH-RESULT ONLY] |
| One public repository holding portal downloads for a single judge | Shows the manual route: one filer's reports fetched after registration | [OPENED] |

### (f) Nonprofits and newsrooms

| Name | What it does | Last activity | Covers | Leaves open | Opened? |
|---|---|---|---|---|---|
| Fix the Court https://fixthecourt.com | Posting-compliance counts; a five-year database of circuit judges' reports (16 Nov 2026); a list of 199 judges reporting Nvidia shares in 2025 reports (9 Dec 2026); a hand review of 50 judges' transaction reports | 2026-12-14 | Holdings-side analysis, done by hand | No systematic match to cases | [OPENED] three posts, WordPress feed, public sheet |
| Free Law Project https://free.law/2021/09/28/announcing-federal-financial-disclosures/ | Built the 2021 database with the Journal | Tagged posts end 2021-12-30 | 2003-2020 data | Everything since | [OPENED] |
| Wall Street Journal (2021), via ABA Journal https://www.abajournal.com/news/article/131-federal-judges-oversaw-cases-involving-companies-in-which-they-or-their-families-owned-stock | 131 judges, 685 cases, disclosures 2010-2018; 56 judges planned to notify parties in 329 cases | 2021-09-29 | One-off | Later years | [OPENED] summary; original paywalled |
| How the Journal did it https://businessjournalism.org/2022/11/wsj-judges/ | Three reporters from late September 2020; database queries plus months of review; name collisions were a named problem | 2022-11 | Method | n/a | [OPENED] |
| Floodlight, WWNO/WRKF, Type Investigations, in The Nation https://www.thenation.com/article/environment/judges-louisiana-oil-conflict-of-interest/ | 12 of 46 judges in Louisiana coastal cases had investments in or business ties to defendants; the article says almost none appear to have broken ethics rules | 2026-04-13 | One topic, one region | National coverage | [OPENED] |
| Law360 Pulse https://www.law360.com/pulse/articles/1770621 | Review of 1,300+ judges' statements for posting compliance | 2023-11-29 | Posting only | Matching | [OPENED] lead paragraphs |
| ProPublica, Supreme Connections | Supreme Court only (from memory) | Cloudflare 403 | n/a | n/a | Not checked |

### (g) Non-U.S.

| Name | Finding | Opened? |
|---|---|---|
| Investigate Europe and partners https://www.investigate-europe.eu/posts/investigating-the-eus-top-court-what-we-found-what-changed-and-how-we-did-it | Compared declarations of 92 EU Court of Justice members with cases from 2018-2024; three experts reviewed findings and discarded some; the court then agreed to release older declarations and the European Ombudsman opened an inquiry. No tool or dataset published | [OPENED], July 2026 |
| PROSUD (Ukraine) https://prosud.info/ | Judge profile site; no evidence of holdings-to-case matching on the home page | [OPENED] home page |
| Ukrainian-language search (declarations, conflict of interest, shares, party to case) | Only official guidance pages from the anti-corruption agency and the Council of Judges | [SEARCH-RESULT ONLY] |
| Spanish-language search (Mexico; asset declarations, shares, cross-check) | Only court case-law pages | [SEARCH-RESULT ONLY] |

INFERENCE: the closest foreign analogue was also a one-off journalistic project with expert review, not a standing tool.

## 3. Why has nobody done this?

| Reason | Test | Result |
|---|---|---|
| No machine-readable data for recent years | Parsed CourtListener bulk file | VERIFIED: 2020 is the last substantial year |
| Portal resists automation | Home page HTML; Free Law Project issue #3961 | VERIFIED: registration each visit, reCAPTCHA script; 100-per-download cap reported by Free Law Project in 2024 (not independently verified) |
| No funder | Free Law Project roadmap issue | VERIFIED quote above |
| Commercial use barred | Statute text | VERIFIED; link to the empty market is INFERENCE |
| Verification labour and accusation risk | Journal method write-up | VERIFIED: three reporters, about a year, judges contacted individually |
| Lower yield after reforms | Administrative Office statement that the 685 cases were under 0.03% of civil filings (via ABA Journal) | INFERENCE: post-2022 exact-match violations are probably rarer; 2024-2026 stories are mostly grey-zone |
| Someone tried and it died | Free Law Project database | VERIFIED: last disclosure row created 2023-08-31 |

## 4. Data reality (what was actually opened)

| Source | URL | Result |
|---|---|---|
| CourtListener bulk listing | https://com-courtlistener-storage.s3-us-west-2.amazonaws.com/?list-type=2&prefix=bulk-data/financial-disclosure | HTTP 200; latest snapshot 2026-09-30; no key needed |
| financial-disclosures-2026-09-30.csv.bz2 | same bucket | 5,635,744 bytes; **32,336 rows; years 1987-2022; 2019: 2,254; 2020: 1,759; 2021: 14; 2022: 12; nothing later**; latest date_created 2023-08-31. Byte size identical in every snapshot from 2025-10-31 to 2026-09-30 |
| financial-disclosure-investments-2026-09-30.csv.bz2 | same bucket | 36,608,328 bytes; 1,901,720 rows; 27,404 flagged redacted; rows from 2020 reports: 208,568; from 2021: 100; from 2022: 379 |
| File format | n/a | PostgreSQL CSV with backslash escapes; a default CSV reader silently mis-parses it (observed) |
| CourtListener coverage page | https://wiki.free.law/c/courtlistener/help/data-coverage/judicial-financial-disclosures | U.S. Courts deliveries 2011-2020; 2019 partial; 2021 "None received"; no licence stated on that page |
| CourtListener API | https://www.courtlistener.com/api/rest/v4/financial-disclosures/ | HTTP 401 without a token. Documented default limits: 5 requests a minute, 50 an hour, 125 a day; more with membership (docs page text read directly) |
| courtlistener.com/robots.txt | n/a | CloudFront 403 "Request blocked" to curl; not read |
| dockets-2026-09-30.csv.bz2 | same bucket | 5,144,011,100 bytes. First 6 MB sampled: header has case_name, court_id, date_filed, date_terminated, assigned_to_id, federal_dn_judge_initials_assigned, idb_data_id; 74,254 rows of which 26,519 had assigned_to_id (sample mixes state courts; not representative) |
| Parties in bulk | prefix bulk-data/parties | Empty. Party and attorney records exist only through the throttled API. Bulk matching is therefore limited to case captions, the same limit the Journal had |
| Judiciary portal | https://pub.jefs.uscourts.gov/ | HTTP 200; robots.txt "Allow: /". Requires name, occupation and postal address; "Users must register each time"; the request "is a matter of public record"; reports filed 2022 and later online, earlier ones by Form AO-10A; reports destroyed six years after filing. Search and download not exercised (would require submitting a form) |
| Statute | Pub. L. 117-125, https://www.govinfo.gov/content/pkg/PLAW-117publ125/html/PLAW-117publ125.htm | Requires reports to be available within 90 days "in a full-text searchable, sortable, and downloadable format" |
| FJC Integrated Database | https://www.fjc.gov/research/idb | HTTP 200; fields not examined |

**Small query run (holdings side only).** Crude name patterns over the investments file, judges with at least one matching row in 2019 reports: Microsoft 325, Apple 360, Exxon 273, Nvidia 57 (the Apple pattern over-matches). Fix the Court reports at least 199 judges with Nvidia in 2025 reports. INFERENCE: individual-stock ownership remains widespread, so the raw material for conflicts exists, but the comparison mixes methods. **The join to cases was not run**: no API token, and the dockets file exceeds the download cap for this review.

## 5. Legal, terms-of-use and ethical risks

- **Use restrictions (VERIFIED, 5 U.S.C. § 13107(c)):** unlawful to obtain or use a report for a commercial purpose (news media excepted) or "directly or indirectly, in the solicitation of money for any political, charitable, or other purpose"; civil penalty up to $10,000. A paid tier or a donation appeal tied to the tool is a real exposure. Not legal advice.
- **Access controls:** bulk collection needs a human at the keyboard. Scripting past the reCAPTCHA is out of bounds.
- **Identity:** every portal session records the requester's name and address as a public record.
- **Accusation risk (high):** false positives from name collisions, bank accounts versus stock, exempt funds under § 455(d)(4), value ranges, redacted ownership, holdings sold before assignment, and recusals not visible in captions. Experts disagreed about the November 2026 Maryland story in the discovery notes. Defensible framing exists ("reported holding" plus "assigned case", dated, sourced, reviewed) but only with per-item human verification and a right of reply.
- **Misuse:** weak matches used for recusal motions or judge-shopping; a ranked public list of named judges at a time of elevated threats against judges.

## 6. Demand reality and first five users

- VERIFIED: Free Law Project wrote that people want to search investments to see which judges hold them, that a journalist asked for alerts on new disclosures, and that the work is "popular" but unfunded.
- VERIFIED: Fix the Court calls disclosures "a backstop for litigants and the public" and does the work by hand.
- VERIFIED: newsrooms keep doing manual versions (2021, 2023, April 2026, November 2026).
- No evidence found of a professional asking for a tool from an unaffiliated developer. INFERENCE: adoption depends on these groups trusting and re-verifying the leads.

First five users (INFERENCE): (1) Fix the Court research staff; (2) Free Law Project data team, as recipient of a parser and dataset; (3) the Floodlight and Type Investigations reporters; (4) Law360 Pulse and Bloomberg Law courts reporters; (5) local legal press such as The Daily Record. Today they register on the portal, download PDFs and read them.

## 7. Still unresolved in December 2026?

Yes for outside auditing; partly addressed inside the courts.
- Mandatory screening policy: last substantive revision March 2022 (VERIFIED).
- Supreme Court software: in force since 16 March 2026 (VERIFIED).
- Rule 7.1: projected 1 December 2027 (VERIFIED).
- Posting compliance: 2,054 of about 2,200 reports for 2025 posted by 13 November 2026, 93.4%, up from 53.8% in August (VERIFIED, Fix the Court).
- Stock-ban legislation: news reports say the House passed a bill on 9 December 2026 covering Congress, the President and Supreme Court justices, while a broader bill reaching lower-court judges fell short of two-thirds [SEARCH-RESULT ONLY]. INFERENCE: a ban that included all judges would shrink this problem; none is enacted.

## 8. Solo feasibility and cost

- Risks: manual acquisition of roughly 2,200 annual reports a year plus transaction reports in batches; a new parser for the current form layout; free-text asset names to issuers; corporate families; caption-only party data; verification labour.
- Time: 6 to 8 months at 10-15 hours a week to a credible first release (dataset plus aggregates plus a small set of verified overlaps). INFERENCE.
- Cost: under $50 a month (storage for a 5 GB docket file, a small server). Free Law Project membership price for higher API limits not checked.

## 9. Recognition and the strongest substantiable headline

Prior coverage is strong: Wall Street Journal 2021 (led to the 2022 Act), The Nation 2026, Law360, Bloomberg Law, a February 2026 Supreme Court announcement, and December 2026 stock-ban votes.

Substantiable today: "The only open, structured database of federal judges' holdings stops at 2020; the public record since then is PDFs behind a registration form." Substantiable only after building and verifying: "Five years after 131 judges were found hearing cases involving their own stocks, a reproducible check of 2022-2025 filings finds N." N is unknown and may be small.

## 10. Verdict and reasoning

Not KILLED: no maintained tool or dataset does the core job (the closest are a stalled database, hand analyses and one academic paper); the data is lawfully obtainable by hand; watchdogs and reporters demonstrably do this work manually.

Not SURVIVES: (1) "continuous" collection is blocked by an access control; (2) the idea assumed a current data layer that does not exist, so most of the first months go to rebuilding it; (3) per-judge public flags are accusatory unless each is hand-verified; (4) Fix the Court is already extracting 2025 holdings and is the natural owner, which narrows the visible gap each quarter; (5) the yield of clear violations after 2022 is uncertain.

Key assumption behind the wedge: hand-collected reports can be parsed and republished as structured data, as Free Law Project did for earlier years, and a watchdog or newsroom will review named findings.

## 11. Re-scored rubric (the wedge)

| Criterion | Score | Reason |
|---|---|---|
| impact | 3 | Accountability value for litigants and watchdogs; clear violations were under 0.03% of civil cases in the 2021 study |
| gap | 4 | No structured post-2020 data and no standing match; partial hand work exists |
| recognition | 4 | Proven national interest, but the finding is unknown and may be modest or grey-zone |
| adoption | 3 | Users need no permission but must trust and re-verify an outsider's leads |
| sophistication | 4 | PDF parsing, issuer and corporate-family resolution, temporal joins, uncertainty ranking |
| feasibility | 3 | 6-8 months, low cost, recurring manual collection and review |

## 12. What was not checked

- The portal's search and download behaviour, full-text search, and current batch limit (registration form not submitted).
- The "Judicial Integrity Tracker" page (HTTP 502, no archive copy).
- Abstract, data years and results of the 2026 Journal of Accounting and Economics paper (403).
- GAO (403), Capitol Trades (403), ProPublica Supreme Connections (403), Lex Machina, Docket Alarm, Trellis.
- Whether a newsroom or Free Law Project runs a private matcher; nobody was contacted.
- Coverage of assigned-judge fields across federal civil dockets in the full bulk file; FJC database fields; SEC Exhibit 21 and LEI data.
- The actual join of holdings to cases.
- Licence terms for CourtListener bulk data.

## 13. Search log

**WebSearch (7 run, 0 refused):** (1) tool or database matching federal judges' stock holdings to parties, conflict tracker 2026; (2) Free Law Project CourtListener disclosures conflict detection 2025/2026; (3) judiciary automated conflict screening audit, Administrative Office, GAO; (4) judges' stock trades tracker, Quiver / Unusual Whales / Capitol Trades; (5) 2025/2026 analyses of judges presiding over cases involving stock they owned; (6) stock trading ban bill, federal judges, House vote December 2026; (7) civil-society tools cross-checking judges' asset declarations against cases, Ukraine / Georgia / Moldova / Brazil / Argentina.

**Firecrawl (4):** (1) federal judges stock conflicts tracker website (noise); (2) Ukrainian: judges' declarations, conflict of interest, automatic check, shares, party to case; (3) Spanish, Mexico: judges' asset declarations, shares, conflict of interest, data cross-check; (4) title search for the 2026 accounting paper.

**GitHub (12 search calls; 2 refused by rate limit):** repositories "judge financial disclosure conflict" (0), "judicial recusal stock" (0), "judge recusal conflict courtlistener" (0), two refused, "judicial financial disclosures" (5), "judge stock conflict recusal" (0), "jefs uscourts" (0); code "financial-disclosure-investments", "pub.jefs.uscourts.gov" (13); issues "repo:freelawproject/courtlistener jefs", "org:freelawproject financial disclosures ...".

**Hacker News (4):** judges financial disclosures conflict; judge stock recusal; courtlistener financial disclosures; federal judges stocks conflicts. One relevant story (2024).

**Scholarly (about 12):** OpenAlex keyword searches (5), citing-works filter, single-work lookup; Crossref (2); Semantic Scholar (2, one returned 429).

**Pages and files opened directly:** about 32 (listed in the tables above).
