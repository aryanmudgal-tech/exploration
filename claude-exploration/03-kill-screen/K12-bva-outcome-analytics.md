# K12: Board of Veterans' Appeals outcome analytics: judge-level consistency and remand reasons

**Verdict: WOUNDED (the product as framed is dead), confidence medium-high.** A free, maintained site (CaseScribe "VA Law Explorer") already publishes a page for each of 244 Veterans Law Judges with grant, denial and remand rates, same-condition Board comparisons, reasons and a similar-case search over 940,000+ decisions; only a narrow, one-off, open consistency audit for oversight users is left.

All checks were made on 2026-12-18. Labels: VERIFIED (opened today), INFERENCE, SPECULATION. Sources: [OPENED] or [SEARCH-RESULT ONLY].

## 1. The idea as tested (and the surviving wedge)

As framed: parse every Board decision since 2019 into issue-level records (condition, disposition, judge, docket lane, representation), show between-judge variation and remand reasons, and give advocates a similar-case finder.

Surviving wedge (scored in section 11): a reproducible, one-off statistical audit of between-judge consistency in the post-2019 system, with an open public-domain issue-level dataset, uncertainty estimates and adjustment for condition, docket lane and year, written for oversight readers (GAO, congressional staff, reporters, academics). No judge league table. It is a study with a dataset, not a product.

## 2. Sweep for existing solutions

### (a) Government systems

| Name | What it does | Last activity | Covers | Leaves open | Opened? |
|---|---|---|---|---|---|
| Board decision text files, va.gov/vetappYY/FilesN/ | One plain-text file per decision | Decision dated 2026-09-28 retrieved | Raw data only | All analytics | OPENED |
| Board quality page https://department.va.gov/board-of-veterans-appeals/decision-wait-times/better-decision-quality-leading-to-fewer-court-appeals | Aggregate "no flaws found" rate and court-appeal rate | Undated | Aggregate quality | Nothing by judge | OPENED |
| Board annual reports https://department.va.gov/board-of-veterans-appeals/annual-reports-to-congress/ | Aggregate dispositions | Latest listed is FY2024; page updated 2025-10-07 | Aggregates | Judge level | OPENED |
| GAO-24-106156 https://www.gao.gov/products/gao-24-106156 | Recommended the Board study how to evaluate judges' decisional consistency | Published 2023-11-29; recommendation 4 Open, status note March 2025, Board disagrees | The mandate | The study itself | OPENED (page via WebFetch; PDF text read) |
| Board internal tracking | GAO status notes say the Board now tracks a "VLJ compliance rate" and sends judges monthly court-remand reports | July 2025 | Internal only | Nothing public | OPENED (GAO page) |

No announced, funded or dated government plan to publish judge-level outcomes was found. VERIFIED for the GAO status; INFERENCE for the absence.

### (b) Commercial products

| Name | What it does | Last activity | Covers | Leaves open | Opened? |
|---|---|---|---|---|---|
| **CaseScribe VA Law Explorer** https://casescribe.ai/explorer | Free "Beta" site: 940,000+ decisions (2017 to 2026-04-30); 244 judge pages, 242 condition pages, 76 secondary-condition pairs, 107 data stories, AI question answering, connector for AI assistants. Each judge page gives decisions signed, issues granted/denied/remanded, the rest of the Board's rates "for the same mix of conditions", per-condition and per-year tables, most common grant and denial reasons, recent decisions. States it is "not a ranking" and does not adjust for evidence, hearing type or representation. | Sitemap lastmod 2026-12-18; regulation tracker current to 2026-12-17 | Most of the framed idea: judge rates, condition adjustment, reasons, similar-case search, a story on court remands | No dispersion or uncertainty measures; no lane or representation adjustment; no bulk download seen; AI-extracted labels; decisions lag about five months behind va.gov | OPENED (explorer, judges index, 11 judge pages, about, pricing, terms, sitemap, robots) |
| CaseScribe company | Independent company founded 2023 out of the Hill & Ponton disability law firm (per its About page); paid product is claims-file review at $85 a case | 2026 | Funding and motive for the free explorer | n/a | OPENED |
| Hugging Face dataset `williamTLmiller/bva-veterans-appeals-decisions` | Card describes a private paid release of 821,117 decisions and 2,058,699 issues (2019 to Aug 2026) with judge, lane, condition, outcome, reasoning; public toy sample of 980 decisions, CC-BY-NC-4.0 | 2026-11-12 | The structured dataset, commercially | Open licence; analysis | OPENED (card and toy CSV) |
| ratemyvso.net | Search snippet: Board grant, denial and remand rates by representative type, 1992 to 2018 | Unknown | Representation angle | Judges | SEARCH-RESULT ONLY (page returned HTTP 403 to a plain request; not retried) |
| Westlaw, Lexis | Carry Board decisions; no judge analytics found in searches | n/a | Search | Analytics | NOT CHECKED (paywalled) |

### (c) Open-source projects

| Name | What it does | Last push | Covers | Opened? |
|---|---|---|---|---|
| gohokies2005/bva-reversal-census | Regex classifier over 295,756 decisions 2021 to 2025; labels CSV; README reports 33.3% of decisions had at least one merits grant and discloses the author's financial interest | 2026-09-12, 0 stars | Decision-level dispositions; no judge analysis | OPENED |
| opsarticaDev/bva-representation-pipeline | Replication package, 1.19M decisions 2010 to 2025, representation effects | 2026-03-13, 0 stars | Representation; no judge analysis | OPENED |
| SocialCatalystLab/ape-papers, apep_1316 | Automated-research project (repo description asks whether policy evaluation can be automated). Paper parses 11,422 FY2017-18 decisions, 106 judges, claims quasi-random assignment and a strong judge-leniency first stage | 2026-04-02 | The headline claim, on a small pre-reform sample, not peer reviewed | OPENED |
| LLTLab/VetClaims-JSON (Hofstra) | Hand-annotated PTSD decisions | 2025-05-04 | NLP benchmark | Metadata only |
| olayis/veterans-appeals-corpus, harrelchris/bva-search, worldwidelaw/legal-sources | Corpus or search scrapers | 2025 to 2026 | Collection only | Metadata only |
| department-of-veterans-affairs/caseflow | The Board's case system | Repository now returns 404; docs page redirects to a GitHub sign-in | Was the public source for assignment rules | OPENED (refused) |

### (d) Academic work

| Name | Finding | Covers | Opened? |
|---|---|---|---|
| Ho, Handan-Nader, Ames, Marcus, "Quality Review of Mass Adjudication" (2019) | Internal data, about 600,000 cases 2003 to 2016; quality review had no measurable effect | GAO footnote 32 cites these authors as saying inconsistency among judges is a recurring problem; data are internal and end 2016 | SEARCH-RESULT ONLY (GAO citation OPENED) |
| Gailmard, Ho, Krass, Yale Law Journal (2025) | Congressional inquiries and Board cases | Not judge variation | SEARCH-RESULT ONLY |
| Zenodo 10.5281/zenodo.24116062 (2026-11-11) | Board outcomes by representation type | Representation | SEARCH-RESULT ONLY |

OpenAlex (five queries) and arXiv returned no judge-variation study of the post-2019 Board.

### (e) Independent developers

Hugging Face: `srithetree/va-bva-decisions` (77,641 parsed decisions, updated 2026-08-23) [OPENED card]; the toy dataset above. Hacker News: four queries, nothing relevant.

### (f) Nonprofits, advocacy, journalism

| Name | What exists | Opened? |
|---|---|---|
| CCK Law article, 2026-05-08, by a partner who is a former Veterans Law Judge | Calls for "publishing outcomes by regional office, by representation status, and by VLJ"; uses only VA aggregate reports | OPENED |
| DAV testimony, House hearing 2023-11-29 | Board quality; no judge-level data | OPENED (PDF) |
| The Beam / Military Times, 2026-11-05 | Aggregate evidence-error analysis (per discovery notes) | NOT RE-OPENED |
| NVLSP, NOVA, VFW, TRAC | No judge-level Board analytics surfaced in any search | SEARCH-RESULT ONLY (absence) |

### (g) Non-U.S.

| Item | Finding | Opened? |
|---|---|---|
| Canada, Veterans Review and Appeal Board | Publishes aggregate favourable and unfavourable counts only (2024-25 annual report); no member-level study found; French query returned nothing relevant | SEARCH-RESULT ONLY |
| France | A French-language legal blog describes the law of 23 March 2019 barring reuse of judges' identity data to evaluate or predict their practices | OPENED (blog) |
| Australia, UK | Nothing found in one English query | SEARCH-RESULT ONLY |

## 3. Why has nobody done this?

Somebody has. The scouts' gap hypothesis was accurate a year ago and is stale now: a February 2026 CaseScribe blog post said a public explorer was being built [OPENED], and by December it is live. At least six independent 2026 efforts parse the same corpus. What nobody has done is the formal consistency study GAO asked for. Tested reasons:

- No data: false. Text is public and parseable.
- Agency refusal: true. The Board told GAO a study would conflict with judicial independence (VERIFIED, GAO PDF).
- Interpretation risk: true. The Board says remand counts do not show whether remands were warranted (VERIFIED).
- Low actionability: INFERENCE. A claimant cannot choose a judge, so judge statistics rarely change what an advocate files.
- Dead predecessors: the one-off 2026 repositories have zero stars. INFERENCE: unaffiliated one-off analyses of this corpus draw little attention.

## 4. Data reality

| Source | Result |
|---|---|
| https://www.va.gov/robots.txt | HTTP 200, 2,414 bytes. No rule covers /vetapp. No stated rate limit. |
| Decision files, e.g. https://www.va.gov/vetapp26/Files1/A26000001.txt | HTTP 200; 4 to 20 KB each, Latin-1 text. Folder number tracks month. Directory listings return 403, so files must be requested by citation number. Latest retrieved: decision dated 2026-09-28 (Files9); numbers above about A26093000 returned 404. |
| Sample of 17 decisions from 2026 | Judge name 17/17; docket number 17/17 (format YYMMDD-NNNNNN gives the docket date); at least one issue disposition 17/17 by regular expression. Representation phrase 1/17; regional office phrase 5/17. INFERENCE: representation is not a reliable field in post-2019 text. |
| Hugging Face toy CSV (2,456 issues) | Judge on 2,373 issues; docket lane present on 962 of 1,070 post-reform issues. Lane is extractable. |
| https://catalog.data.gov/dataset/board-of-veterans-appeals-decisions | HTTP 404 today. The CC0 listing in the discovery notes is unverified. |
| www.index.va.gov search | No response to a HEAD request. |
| GAO PDF by plain request | HTTP 403; readable through WebFetch. |
| https://www.uscourts.cavc.gov/robots.txt | HTTP 200; datestamp 20260807; disallows named AI crawlers site-wide. One HEAD request was sent in the same batch before the file was read; nothing further was requested. |
| Caseflow documentation | Sign-in wall; repository 404; no Internet Archive copy. Assignment rules could not be verified from a primary source. |

Phenomenon check (ten highest-volume judge pages on CaseScribe; its AI-extracted figures, not independently validated): issue grant rates ranged from 13.3% to 27.8% while the same-condition Board comparison stayed between 19.4% and 20.1%; remand rates ranged from 26.5% to 56.6% against 46.4% to 47.8%; denial rates from 17.0% to 49.0%. VERIFIED as what the pages state. The variation is large and already public.

## 5. Legal, terms-of-use and ethical risks

- Decisions are federal government works; va.gov robots does not restrict them. Low legal risk.
- Named judges: judges sign public decisions, and CaseScribe already publishes per-judge rates. A page or list that singles out individuals with low grant rates would read as an accusation the data cannot support, because assignment and case mix are only partly observable. Defensible framing exists (system-level dispersion, no ranking).
- Assignment is not simply random. A Caseflow documentation snippet says distribution follows docket order, priority cases are balanced, and some legacy appeals are tied to judges [SEARCH-RESULT ONLY]. GAO's status note says court-remanded appeals return to the signing judge (VERIFIED).
- Privacy: decisions are anonymized but medically detailed. Linking them to court records that name appellants would re-identify veterans. Do not link at case level.
- Misuse: veterans reading rates as personal odds; harassment of judges.

## 6. Demand reality and first five users

Evidence: GAO reports that two experts, a VSO official and attorneys at a veterans' law firm said inconsistency across judges is a problem and that studying it would be useful (VERIFIED). The CCK article asks for outcomes by judge (VERIFIED). No job advertisement, forum request or issue asking for an outside tool was found.

For the framed product, the users (accredited representatives, firms, clinics) already have CaseScribe free. For the wedge, plausible first users: (1) the GAO team that tracks recommendation 4; (2) House Veterans' Affairs disability subcommittee staff; (3) policy counsel at a national veterans' law firm or NVLSP; (4) reporters at Military Times or The Beam; (5) administrative-law researchers. Today they rely on interviews, aggregates and now CaseScribe pages. None is known to be waiting for this. INFERENCE.

## 7. Still unresolved in December 2026?

The official gap is open: recommendation 4 is Open and disputed; recommendation 3 is Open (VERIFIED). A Senate hearing on a nominee for Board chair was reported in September 2026 [SEARCH-RESULT ONLY]. The public gap in judge-level descriptive statistics is closed by CaseScribe.

## 8. Solo feasibility and cost

Wedge: download about 800,000 files (roughly 8 GB, a week or two at polite rates), deterministic parsing, validation sample, mixed-effects model with lane, condition and year strata. About four months at 10 to 15 hours a week; under $50 a month. Risks: issue-level parsing errors in multi-issue decisions; unverifiable assignment rules; judge-name disambiguation (the CaseScribe index shows the same person under variant names).

## 9. Recognition and the strongest substantiable headline

Prior coverage: Stanford's 2019 study; GAO report and House hearing in November 2023; Military Times in November 2026. Honest headline for the wedge: "Among the Board's busiest judges, the share of issues sent back ranges from about a quarter to more than half for a similar mix of conditions, and the Board has declined GAO's request to study why." A reporter can already write most of that from CaseScribe.

## 10. Verdict and reasoning

Kill condition met for the idea as framed: a maintained free tool does most of the core job for the same users. I opened it and checked the judge pages, coverage, update dates and method notes. A commercial dataset with the same schema and several one-off analyses add to the crowding. The remaining wedge is real but thin: it needs assignment rules that can no longer be verified publicly, it produces a report whose headline is partly pre-empted, and no identified professional is waiting for it. I would not build the product. The audit is a defensible small research project, not a strong six-month side project.

## 11. Re-scored rubric (the wedge)

- impact 3: informs an open GAO recommendation; no direct path to a changed decision.
- gap 3: descriptive job covered; formal open audit is not.
- recognition 3: trade press plausible; national novelty reduced.
- adoption 2: oversight users need a champion; advocates cannot act on judge identity.
- sophistication 4: hierarchical modelling with validation on a large text corpus.
- feasibility 4: about four months, low cost.

## 12. What was not checked

Whether CaseScribe offers bulk export behind its free account (no account created); ratemyvso.net content (403); Westlaw and Lexis features; the NOTUS quota story; VA OIG reports; CAVC decision data; Reddit threads; the FY2025 Board annual report; current case-assignment rules from a primary source; German, Australian and UK sources beyond one query.

## 13. Search log

- WebSearch (7, none refused): judge grant-rate lookup; CaseScribe and alternatives; Caseflow case distribution; 2026 Board quality and hearings; Stanford RegLab judge disparities; Canada/Australia/UK tribunal member statistics; judge analytics excluding CaseScribe.
- Firecrawl (4): judge grant rates tool; French query on the Canadian tribunal's per-member statistics; French query on the judge-profiling ban; Reddit and community demand.
- GitHub (6 searches: 4 answered, 2 refused with a rate-limit message): repositories "board of veterans appeals"; "bva decisions veterans"; two judge-term repository searches (refused); code "vetapp" "Veterans Law Judge"; code "va.gov/vetapp" judge grant. Plus direct repository reads.
- Hacker News (4): veterans appeals; BVA judge; veterans law judge; Board of Veterans Appeals.
- Scholarly (9): OpenAlex x5; Zenodo; Harvard Dataverse; arXiv; OSF node lookup (empty).
- Hugging Face API (3): datasets "veterans appeals", datasets "bva", spaces.
- Pages opened: about 60, including 20 decision files and 11 CaseScribe judge pages.
