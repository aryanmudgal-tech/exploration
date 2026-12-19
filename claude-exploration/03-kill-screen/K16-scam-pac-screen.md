# K16: Scam-PAC spending-integrity screen from FEC filings

**Verdict: WOUNDED (confidence: medium).** The gap the idea rests on ("nobody has operationalised the FEC's scam-PAC signature across committees") is false: OpenSecrets, a Princeton working paper, a Stanford political scientist's 2025-2026 investigation with a public replication archive, and a 2025 student project have each done it; what is left is a thin wedge (a live, both-party, label-free table), and that wedge carries a legal-threat risk that has already stopped two national publications.

Research date: 2026-12-18. Labels: VERIFIED = source opened today; INFERENCE = reasoned from verified facts; SPECULATION = unverified. Sources marked [OPENED] or [SEARCH-RESULT ONLY].

## 1. The idea as tested (and the surviving wedge)

As framed (D10-04): for every non-connected PAC, compute candidate-support share, fundraising-cost share, vendor concentration, officer-vendor links, donor-age proxies and refund rates from FEC filings; publish metrics with filing links, no verdicts. News hook: no FEC quorum for the 2026 cycle.

Surviving wedge, scored below: an open, reproducible, continuously refreshed, both-party table of descriptive spending-composition and payee-concentration metrics for non-connected committees, with shared-treasurer and shared-payee links, covering in particular Republican-aligned and unaffiliated committees and the 2024 and 2026 cycles, for which I found no public committee-level indicator table. No labels, no "scam" ranking, documented classification rules, a right of reply.

## 2. Sweep for existing solutions

### (a) Government systems

| Name | What it does | Last activity | Covers | Leaves open | Status |
|---|---|---|---|---|---|
| FEC committee pages, bulk files, OpenFEC API (fec.gov, api.open.fec.gov) | Per-committee totals; itemised disbursements; aggregates by recipient and by purpose | Bulk files modified 2026-12-13 and 2026-12-18 | All raw inputs; per-committee totals | No ratios, no cross-committee screen, no payee identifiers | [OPENED] |
| FEC enforcement | Needs four votes; two commissioners sit | CRS R45160 (2026-11-24): quorum lost April 2025, longest lapse in FEC history | Nothing while no quorum; FEC has also told Congress it lacks statutory authority | Everything | [OPENED] fec.gov commissioners page; everycrsreport.com |
| State charity officials and attorneys general (NASCO guidance; Minnesota AG; Colorado SOS) | Consumer tip sheets; point donors to FEC and OpenSecrets lookups | Pages live 2026-12-18 | Awareness only | No screening | [OPENED] |
| DOJ criminal cases | Wire-fraud prosecutions of individual operators (ABA Journal, 2024-06-01, describes them) | n/a | Egregious cases, on solicitation misstatements | Not systematic | [OPENED] abajournal.com |

No announced, funded or dated government screening system found. VERIFIED: zero Federal Register documents and zero NSF awards for the phrase "scam PAC".

### (b) Commercial products

None found that rate PAC spending. A paid scraper for FEC independent expenditures appears on Apify [SEARCH-RESULT ONLY]. Donation processors act as gatekeepers: per Bonica (below), ActBlue tightened rules on deceptive fundraising in 2025 after his reporting, and the DNC started an effort against PACs trading on the party name (Axios 2025-10-15: 403 to my request, [SEARCH-RESULT ONLY]).

### (c) Open-source projects

| Name | What it does | Last activity | Covers | Leaves open | Status |
|---|---|---|---|---|---|
| abonica/spam_fundraising_replication_analysis (github.com) | Replication archive for "Hook and Squeeze": 662-row indicator matrix (61 columns incl. fundraising cost per dollar raised, candidate-support share, vendor share, refund rate, donor age), hand-built directory of 145 committees, rule-based directory of 316, 50,000+ hand-coded disbursement lines for one network, R code | Pushed 2026-09-10; 12 stars | Most of the K16 metric set | Democratic-aligned committees only (my check: 129 rows party code 100, 470 code 328, 63 blank, none coded Republican; name keywords confirm); static snapshot; no site | [OPENED], files downloaded |
| abonica/Mothership-Strategies-FEC-Analysis | Earlier FEC analysis of one fundraising firm's client network | 2025-08-03; 16 stars | One network | Rest | [OPENED] via API listing |
| sarahmathey/scam_pacs | Graduate course project: 2024-cycle Schedule B and E lines for 7,157 PACs (1,283,302 line items), payee-name clustering, PAC-payee network explorer aimed at reporters | Pushed 2025-12-16; hosted app returns 404 today | Payee network for one cycle | Abandoned; report itself says name clustering was unreliable | [OPENED] |

GitHub repository searches for eight phrasings returned nothing else relevant.

### (d) Academic work

| Name | What it does | Date | Covers | Leaves open | Status |
|---|---|---|---|---|---|
| Zhao Li, "Lemons in the Political Marketplace: A Big-Data Approach to Detect 'Scam PACs'" (law.nyu.edu PDF) | Random-forest classifier trained on 46 media-identified committees versus about 3,800 others, 2010-2018, using spending categories, retiree share, donor, treasurer and vendor networks | Draft dated 2021-01-19, marked preliminary | The classifier version of K16 | No published list or tool; I found no journal version in Crossref (INFERENCE: stalled) | [OPENED] |
| Bonica and Grumbach, "Old Money", Journal of Public Economics (2025), doi 10.1016/j.jpubeco.2025.105451 | Donor-age estimation by linking FEC records to a commercial voter file | 2025 | Donor-age metric | Needs licensed voter file | Crossref record [OPENED] |
| Rep. Porter staff report on scam PACs (Dec 2023) | Policy report; cites Li; no dataset | 2023-12 | Problem statement | Data | [OPENED] via Internet Archive |

OpenAlex refused (shared daily budget exhausted); Semantic Scholar returned 429; Crossref and arXiv returned nothing further.

### (e) Independent developers

Only the student project above. Hacker News: one 2020 submission of the Reuters investigation (2 points); nothing on tools.

### (f) Nonprofits and newsrooms

| Name | What it does | Last activity | Covers | Leaves open | Status |
|---|---|---|---|---|---|
| OpenSecrets | Codes every PAC's expenditures by category; in Aug 2023 published a screen for the 2022 cycle: 86 committees that spent over $100k with at least half of itemised spending coded as fundraising; 42% conservative, 19% liberal, 34% unaffiliated | Screen: 2023-08; newsroom active (posts dated 2026-12-16 in archived copy) | The simplest version of K16, both parties | No 2024 or 2026 rerun found; opensecrets.org returned 403 to me, so I could not confirm whether the list or current per-PAC breakdowns are public | Raw Story republication and ABA Journal [OPENED]; OpenSecrets itself [403] |
| Adam Bonica, "On Data and Democracy" (data4democracy.substack.com) | Series Aug 2025 to Aug 2026; "Hook and Squeeze" (2026-08-16) | 2026-08-26 | See (c) | Republican side at committee level | [OPENED] |
| Campaign Legal Center | "Pop-up Super PACs in the 2026 Election" (2026-12-02): 65 committees, 87 elections, about $77M, including hand-traced shared and shell vendors; earlier scam-PAC complaints | 2026-12-02 | Manual case work | Systematic screening | Report PDF [OPENED]; site search [403] |
| ProPublica PAC Track | Super PAC spending database | Page says it "is no longer maintained" | Nothing now | n/a | [OPENED] via Internet Archive |
| Reuters (2020), Politico and ProPublica (2019), CNN (2024), NYT (2021) | One-off investigations | 2019-2024 | Named cases | Ongoing screen | [SEARCH-RESULT ONLY] or cited in opened sources; Reuters 401 |
| AARP | Consumer advice | Live | Awareness | Screening | [OPENED] |
| Issue One, CREW | Site searches returned no scam-PAC screening work | 2026 | None | n/a | [OPENED] |

### (g) Non-U.S.

No analogue found. French search (firecrawl, country FR): the regulator CNCCFP's 2025 activity report discusses the rise of micro-parties (747 parties under its control); it audits accounts, and I found no outside screening tool [SEARCH-RESULT ONLY]. German search: charity cost-ratio seals (DZI) exist for charities, nothing for political fundraising vehicles [SEARCH-RESULT ONLY]. UK Electoral Commission search returned 403; Elections Canada third-party pages return 200 (not analysed). INFERENCE: contribution and spending limits abroad make the U.S. pattern rare, so there is little to borrow.

## 3. Why has nobody done this?

They have, four times. The better question is why no one keeps a standing public list.

- **No data?** False. Everything is in free bulk files.
- **Too hard?** Partly. Payee names carry no identifier (Li had standardised only the top 50 vendors; the student project reports clustering failures). Purpose text is self-reported and drifts; Bonica reports one network's lawyers put its fundraising spend $72M below his figure, a gap driven by how digital spending is labelled.
- **Legal risk?** Yes, and documented. Per Bonica's own account (2026-08-16) and The Nation (2026-08-17): the investigation was edited for eight months at The New York Times, lawyers for party committees sent a cease-and-desist letter, and the paper did not publish; The Bulwark then received further legal letters and the piece was withdrawn after an editing dispute. Bonica states that no respondent identified an error in the FEC records. A Stanford professor with two newsrooms' lawyers still ended on Substack.
- **No users?** No. The work drew wide attention (Election Law Blog, The Nation, LA Times opinion per search results).
- **Dead predecessors:** Li's classifier (2021, unpublished); the student app (404); ProPublica PAC Track (unmaintained); OpenSecrets' screen (not visibly rerun).

INFERENCE: the standing list is missing because the organisations able to publish it have chosen not to carry the legal and judgement burden, not because they overlooked it.

## 4. Data reality (opened today)

| Source | HTTP | Size and records | Latest | Format, terms, limits |
|---|---|---|---|---|
| fec.gov bulk `webk26.zip` (PAC summary) | 302 to S3, 200 | 495,711 bytes; 13,107 rows | Modified 2026-12-18; most coverage ends 2026-11 | Pipe-delimited; no key |
| `cm26.zip` (committee master) | 200 | 887,636 bytes; 21,219 rows | 2026-12-18 | Same |
| `oppexp26.zip` (operating expenditures) | 200 | 58.6 MB zip, 372 MB text, 1,938,795 rows | 2026-12-13 | Payee name, city, state, ZIP, purpose text; filer category code on 568,864 rows only; no payee street address or ID |
| `pas226`, `oth26`, `indiv26`, `oppexp24` | 200 (HEAD) | 9.9 MB, 231.6 MB, 2.73 GB, 67.9 MB | 2026-12-13 | Not downloaded |
| OpenFEC API | 200 | 101 documented paths; `totals/pac` has 9,783 rows for 2026; `schedule_b/by_recipient` worked | Live | DEMO_KEY showed a limit header of 10; free key gives 1,000 calls/hour, 7,200 on request (API description) |
| fec.gov robots.txt | 200 | Disallows query-string pages under /data/ | n/a | Use bulk and API |
| FEC sale-or-use rule | 200 | n/a | n/a | Individual contributor data may not be used for solicitation or commercial purposes |

Refusals recorded: opensecrets.org 403, projects.propublica.org 403, campaignlegal.org search 403, axios.com 403, reuters.com 401, lailluminator.com 403, UK Electoral Commission search 403; api.congress.gov and api.govinfo.gov DEMO_KEY over limit after one call; Wayback CDX offline; OpenAlex budget exhausted; Semantic Scholar 429.

Not available to a solo developer: the commercial voter file behind Bonica's donor-age measure. The only age proxy in FEC data is the self-reported "retired" occupation on itemised receipts.

**Small real-data check** (scripts under the scratch `scripts/` folder; counts only, no committee named). 2026 cycle, non-connected PACs, super PACs and hybrids (6,844 with a summary record):

- 1,109 raised at least $250k from individuals and spent at least half of receipts. Of these, 243 sent under 10% of disbursements to candidates, other committees, independent or coordinated expenditures and affiliates combined; together they report $637M in individual contributions and $869M in disbursements. 92 report exactly zero. 58 refunded at least 5% of individual contributions.
- Among 698 with at least $100k itemised operating spending, the top payee's median share is 43%; 97 pay one payee at least 75%.
- A fundraising-purpose keyword screen flagged 331 committees with a broad word list and 160 with a strict one. Requiring low political pass-through as well gave 96 versus 42.
- 68 treasurer name strings appear on ten or more non-connected committees.

INFERENCE: the phenomenon is visible in minutes, and the headline count halves when the word list changes. The only judgement-free metric (pass-through share) also catches legitimate issue-advocacy and organising groups. The metric that discriminates depends on contestable classification.

## 5. Legal, terms-of-use and ethical risks

- **Accusation risk:** high in practice. Ratios from public filings are defensible, but any ranked list reads as an accusation, and well-resourced subjects have shown they respond through counsel. A solo developer has no institutional lawyer or insurer. SPECULATION: a pre-publication media-law review would cost low thousands of dollars.
- **False positives:** new committees, direct-mail-heavy groups, organising groups whose main spend is payroll, and conduits all score badly on pass-through.
- **Personal data:** itemised donor records name individuals, many elderly. Donor-level outputs must stay aggregated; the sale-or-use rule applies. I copied no donor details.
- **Misuse:** partisan weaponisation of a one-sided table (a RealClearPolitics segment already used the Democratic-side findings, [SEARCH-RESULT ONLY]); operators tuning filings to slip under published thresholds.
- **Terms:** FEC bulk and API use is sanctioned; OpenSecrets data could not be opened and should not be scraped.

## 6. Demand reality and first five users

Stated need, VERIFIED: the FEC's request to Congress (per ABA Journal and the D10-04 notes); AARP and state officials telling donors to check filings themselves; Li's paper calling for donor-facing tools; Porter's report citing it; CLC tracing shared vendors by hand in December 2026.

Evidence they would adopt an unaffiliated developer's tool: none found. The attention went to an established scholar, and platforms acted on his findings.

Plausible first five: (1) OpenSecrets News researchers; (2) Campaign Legal Center federal campaign-finance analysts; (3) money-in-politics reporters at outlets such as NOTUS and Raw Story; (4) AARP Fraud Watch staff; (5) state charity-regulation offices that publish scam-PAC guidance. Today they use FEC committee pages, OpenSecrets PAC search, spreadsheets, and now Bonica's archive.

## 7. Still unresolved in December 2026?

- Quorum: unresolved today but closing. VERIFIED (api.congress.gov): two FEC nominations (PN806) had cloture motions presented on 2026-12-16. If confirmed, the commission returns to four members. INFERENCE: the "no enforcer" hook may expire within days.
- Authority: unresolved. The Stop Scam PACs Act had not left committee as of June 2024 (ABA Journal); 119th Congress status not checked (API limit). INFERENCE: not enacted.
- Platform self-regulation: partial; Bonica reports donations to the committees he tracks rose after the 2025 rules.

## 8. Solo feasibility and cost

Buildable. Bulk pipeline 2 to 3 weeks; payee normalisation 4 to 6 weeks; documented purpose classification with an audit sample 4 to 6 weeks; site and reply process 2 to 3 weeks. About 3 to 4 months at 10 to 15 hours a week. Running cost under $30 a month. Main risks: classification defensibility, payee entity resolution, and handling legal letters alone.

## 9. Recognition and the strongest substantiable headline

Prior coverage is extensive on both sides (2019 to 2026). The launch of a tool is not news. The strongest honest headline from public data: "In the 2026 cycle, 243 non-connected committees that each raised at least $250,000 from individuals passed less than a tenth of their spending on to candidates, parties or independent expenditures." It needs the caveat that this includes lawful organising and advocacy groups, which weakens it.

## 10. Verdict and reasoning

WOUNDED. Not KILLED, because no maintained tool covers both parties for current cycles: the Stanford archive is a static, one-party snapshot and I could not open OpenSecrets to confirm a live list. Not SURVIVES, because the stated gap is refuted, the best-equipped author already holds an all-committee pipeline (INFERENCE from his description of metrics he was already tracking), the only judgement-free metric is trivial, the informative one is contestable, and the demonstrated response to publication is legal pressure. The wedge is real but thin, and a poor fit for someone seeking a clearly unmet need.

## 11. Re-scored rubric (the wedge)

- impact 3: real harm to elderly donors, but the path from a table to a decision is indirect and the regulator lacks authority.
- gap 2: analysis saturated; only the live both-party table is missing.
- recognition 3: political and trade press plausible; the national story has been told.
- adoption 3: usable without permission, but users already have trusted sources.
- sophistication 3: entity resolution and transparent classification; solid data engineering.
- feasibility 4: free data, 3 to 4 months, under $30 a month; legal exposure is the uncosted item.

## 12. What was not checked

OpenSecrets pages and bulk data (403); whether OpenSecrets published the 86 names; 119th Congress bill status; whether the Senate voted on the nominees after 2026-12-16; Reuters, Axios and CNN texts; the candidate-linked rows in Bonica's file; Schedule E and raw e-filing address fields for officer-vendor matching; state-level PAC data; UK and Canadian datasets in depth.

## 13. Search log

- **WebSearch (7 of 7, none refused):** scam PAC tracker/database/ratings; FEC quorum 2026 nominees; Zhao Li scam PACs paper; scam PACs 2026 bill/OpenSecrets/CLC; Republican-side scam or spam PAC analysis 2026; German query on fundraising cost-share transparency; OpenSecrets "potential scam PACs" list.
- **Firecrawl (4 of 4):** PAC scorecard "cents of every dollar" (noise); Bonica "Hook and Squeeze" coverage; PAC legitimacy checker tools (no results); French micro-partis query, country FR.
- **GitHub (10):** repositories: "scam PAC", "scam-pac fec", "fec pac spending ratio", "pac overhead fec operating expenditures", "spam pac fec", "fec pac fundraising efficiency", "political fundraising spam fec donors elderly", "fec disbursements vendor classification pac"; code: "scam pac" fec (503), "scam PACs" oppexp OR schedule_b (0).
- **Hacker News (9):** scam PAC, scam PACs, FEC PAC fundraising overhead, PAC donations scam elderly, spam PACs, Mothership Strategies, Bonica fundraising, political donations elderly dementia, FEC data PAC vendors.
- **Scholarly:** OpenAlex x4 (refused, budget); Crossref x3; Semantic Scholar x2 (empty, 429); arXiv x1 (empty).
- **Other APIs:** api.congress.gov nominations (1 ok, then limited); GovInfo (limited); Federal Register (0 hits); NSF awards (0); Internet Archive availability (ok), CDX (offline); GovTrack (non-JSON).
- **Pages and files opened:** about 35.
