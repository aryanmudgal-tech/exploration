# K14: CFPB complaint narratives archive plus surge and responsiveness monitor

**Verdict: KILLED (confidence: high).** Every component of the idea already exists in free, public, currently maintained form (several live sites and packages built since August 2026, on top of the CFPB's own archive and daily file), the headline finding has already been published by ProPublica and by the CFPB itself, and the professional users named in the notes either have privileged access (state attorneys general) or do their own analysis (newsrooms, advocates).

Research date: 2026-12-18. Labels: VERIFIED = opened today; INFERENCE = reasoned from verified facts; SPECULATION = guess. Sources marked [OPENED] or [SEARCH-RESULT ONLY].

## 1. The idea as tested (and the surviving wedge, if any)

As framed (from D09-01 and D09-02): (i) make the frozen CFPB narrative archive searchable and analyzable; (ii) rebuild the removed trend views from the still-daily structured feed; (iii) add statistically careful surge alerts and a company responsiveness index (timeliness, relief rate); aimed at reporters, advocates, state attorney general units and researchers.

Surviving wedge: none that justifies a multi-month project. The only piece I could not find in finished form is a reporter-friendly, citation-stable web search page over the 3.85 million archived narratives run by a durable institution. That is a search box over a frozen, CFPB-hosted file whose newest content is already thin (section 4), with the least technical sophistication and a decaying audience. I do not score it as a wedge.

## 2. Sweep for existing solutions

### (a) Government systems

| Name | URL | What it does | Last activity | Covers | Leaves open | Status |
|---|---|---|---|---|---|---|
| CFPB bulk complaint file | https://files.consumerfinance.gov/ccdb/complaints.csv.zip | All structured fields, daily | last-modified 2026-12-18 | Raw input for any monitor | No narratives, no views | [OPENED] HEAD plus 60 MB partial read |
| CFPB FOIA Reading Room narratives archive | https://www.consumerfinance.gov/foia-requests/foia-electronic-reading-room/cfpb-consumer-complaint-database-narratives-archive/ | 21 zip exports, complaints received 2011-12-01 to 2026-08-14 with narratives | page modified 2026-09-14 | The archive itself, hosted by the agency | No search | [OPENED] |
| CFPB Consumer Response Annual Report (2025) | https://files.consumerfinance.gov/f/documents/cfpb_2025-cr-annual-report_2026-03.pdf | Per-product response outcomes, including share without a timely response (figures such as 0.1%, 3%, 4%, 8% by product; 99.6% timely overall) | 2026-03 | Official responsiveness metrics by product | Annual, PDF, not by company | [OPENED] PDF text |
| CFPB FCRA 611(e) annual report | https://files.consumerfinance.gov/f/documents/cfpb_fcra-611-e-report_2026-12.pdf | Relief rates and mean days to respond for the three nationwide credit bureaus, Jan 2025 to Jun 2026 (12.2M complaints, 10.8M credit reporting) | 2026-12 | The credit-bureau responsiveness story, by company, with the agency's explanation (closure categories were used inconsistently) | Only three companies | [OPENED] PDF text |
| CFPB secure sharing with agencies | https://www.consumerfinance.gov/compliance/consumer-complaint-program/ | States, FTC and prudential regulators receive complaint information through a non-public channel | page live | State enforcers' need | Not public | [OPENED] |
| State open-data complaint sets (e.g. Washington AG, Connecticut insurance, New York City DCWP) | https://api.us.socrata.com/api/catalog/v1?q=consumer%20complaints | State and city complaint datasets, several updated 2026-12-18 | 2026-12 | Analogues, not CFPB data | Not finance-specific | [OPENED] catalog API only |

No announced, funded or dated plan to restore narratives or views was found. The release notes record removal in Release 24, September 2026 (VERIFIED, https://cfpb.github.io/api/ccdb/release-notes.html [OPENED]).

### (b) Commercial products

| Name | URL | What it does | Last activity | Covers | Status |
|---|---|---|---|---|---|
| Tensorust "CFPB complaint spikes" | https://huggingface.co/datasets/tensorust/cfpb-complaint-spikes-sample | 4,962 companies with growth, spike flags, untimely rate, relief rate; from $12,000 a year | 2026-12-16 | Surge plus responsiveness scorecard, paid | [OPENED] dataset card |
| Apify actor "CFPB Complaint Narratives" | https://apify.com/j0401/cfpb-complaint-narratives | Hosted search of the 3.85M archived narratives with filters; priced per record | modified 2026-12-16 | Narrative search as a paid service | [OPENED] |
| paperswithbacktest weekly complaint datasets | Hugging Face listing | Weekly counts mapped to stock tickers | 2026-12-16 | Trend feed for traders | [OPENED] listing only |
| PositivityTech | https://positivitytech.com/ | Complaint analytics vendor for financial firms | site live | Industry-facing | [OPENED] home page only |
| PerformLine cheat sheet | content.performline.com | Compliance vendor guidance on using the database | unknown | Industry-facing | [SEARCH-RESULT ONLY] |

### (c) and (e) Open-source and independent projects

GitHub repository search for "cfpb complaints" returns 779 repositories, 386 of them created after 2026-08-14 (VERIFIED, GitHub search API, 2026-12-18). Only one has five or more stars. The ones that overlap the idea most:

| Name | URL | What it does | Last activity | Covers | Leaves open | Status |
|---|---|---|---|---|---|---|
| Grumble | https://grumble.mprathi.com , github.com/mprathirao-stack/grumble-data-platform | Daily pipeline on the full file; trends since 2011 with credit bureaus separated; per-capita and per-deposit comparisons; forecast; weekly review (latest covers Dec 7 to 13, 2026, reporting 182,408 complaints in the latest complete week and 99.8% answered on time); downloads and in-browser SQL; MIT | pushed 2026-12-17, about 370 commits | Restored trend views, weekly monitor, timeliness, normalization | No narrative search (it states it quotes no real complaints) | [OPENED] site and README |
| Complaint Radar | https://complaint-radar-site.onrender.com , github.com/grizz6/complaint-radar | Size-adjusted bank rankings (FDIC deposits, HMDA), relief share by product, "getting worse and fixing less" view, unusual jumps, study of the August 2023 form change, uses the narrative archive | pushed 2026-12-18 | Responsiveness index, normalization, jumps | 23 banks only | [OPENED] site and README |
| cfpb-complaints-analysis | github.com/bnovarini/cfpb-complaints-analysis , PyPI 0.1.3 | Parquet of the live file joined to 3,851,415 archived narratives; MCP server with narrative search, trends, company profiles; hosted endpoint listed | 2026-10-08 | Archive joined to live feed, searchable | Developer tool, no web page | [OPENED] README, PyPI JSON |
| Complaint-Radar (second project of that name) | https://complaint-radar-six.vercel.app , github.com/leonac24/Complaint-Radar | Early-warning radar built on the archive: velocity and lift, copy-paste template detection, themes | 2026-10-07 | Surge plus template detection on narratives | Demo scale | README [OPENED]; demo returned HTTP 200, not explored |
| How Financial Companies Treat Complaints | github.com/mayurbijarniya/cfpb-complaints-analysis | Relief scorecard, interrupted-time-series estimate of the 2026 intake changes, spike events, with the caveat that relief rates partly measure labelling | 2026-10-22 | Responsiveness and surge analysis with intervals | One-off | [OPENED] README |
| complaint-early-warning-system | github.com/Raakeshmenona/complaint-early-warning-system | Negative-binomial detection with market adjustment, point-in-time backtest on 12 incidents | 2026-09-25 | The "false-alarm-controlled surge detection" design | One-off | [OPENED] README |
| cfpb-complaint-intelligence | github.com/ChetanYarlagadda/cfpb-complaint-intelligence | MinHash dedup, topic burst detection, similar-case search; reports that over half of recent payment complaints are template copies | 2026-12-18 | Template measurement, surge, search | One product | [OPENED] README |
| Relief Radar | github.com/jkerlin86/relief-radar | Audit of how far the opt-in narratives represent all complaints (22.86% carry a narrative in the publication window) | 2026-11-11 | Selection-bias analysis of the archive | One-off | [OPENED] README |
| FraudSignal, BankSense AI, cfpb-compliance-risk-monitor and others | GitHub | Fraud-complaint anomaly indicators; daily forecasts with review queue; flags for rising complaints and missed deadlines | 2026-10 to 2026-12 | More of the same | | README [OPENED] for the first two; rest [SEARCH-RESULT ONLY] |

### (d) Academic

| Item | DOI | Relevance | Status |
|---|---|---|---|
| "Detection Is Not Early Warning: Taxonomy-Aware Statistical Surveillance of Emerging Themes in U.S. Consumer-Finance Complaint Narratives, 2019-2023" (preprint, 2026-09-15) | 10.21203/rs.3.rs-11029331/v1 | The statistical-surveillance contribution, already attempted | [SEARCH-RESULT ONLY] Crossref |
| "Administrative Routing Delay, Recovery Substance, and Consumer Dispute Behavior in the CFPB Complaint Process" (2026-10) | 10.20944/preprints202610.2329.v1 | Responsiveness research | [SEARCH-RESULT ONLY] |
| Zenodo: 154 records for the query, including a December 2026 series of per-topic CFPB complaint datasets by one author and one comparing annual-report totals with the public file | zenodo.org search | Niche cuts already being published | [OPENED] API listing only |
| Hugging Face: about 38 datasets matching "cfpb", many updated in the last three months | huggingface.co API | Mirrors of varying vintage | [OPENED] listing only |

### (f) Nonprofits and journalism

| Name | URL | What it does | Date | Covers | Status |
|---|---|---|---|---|---|
| ProPublica | https://propublica.org/article/credit-report-mistakes-cfpb-experian-transunion | Own analysis of complaint data: relief rates at two credit bureaus fell sharply in 2025 | 2026-03-10 | The responsiveness finding, in a national newsroom | [OPENED via summarizer] |
| ProPublica | https://www.propublica.org/article/cfpb-consumer-complaint-database | Story on the narrative removal | 2026-09-23 | Recognition of the problem | [SEARCH-RESULT ONLY] today; opened by the scout |
| NCLC and partners | https://www.nclc.org/cfpb-hides-corporate-wrongdoing-from-public-view/ | Statement opposing the removal | 2026-08-14 | Acknowledgement, no tool | [SEARCH-RESULT ONLY] today |
| U.S. PIRG Education Fund | pirg.org | Periodic complaint-database reports (servicemember report; older bank, card and bureau reports); statement on the removal | dates not confirmed | Advocacy analysis | [SEARCH-RESULT ONLY]; pirg.org answered HTTP 403 to a plain request |
| Internet Archive | CDX API | Capture of the full bulk file dated 2026-08-15, 1.41 GB (the last version with narratives), and 2026-10-22, 356 MB | 2026-10 | Independent preservation | [OPENED] CDX |
| Data Rescue Project, Harvard LIL | portal search returned HTTP 200 with no visible match; LIL API path returned 404 | Not confirmed | | Not established |

No newsroom, library or advocacy group was found running a public narrative search.

### (g) Non-U.S. analogues

| Name | URL | What it does | Last activity | Status |
|---|---|---|---|---|
| Banco Central do Brasil, Ranking de Reclamações (Portuguese search) | https://www.bcb.gov.br/meubc/rankingreclamacoes | Quarterly complaint index by institution, 3rd quarter 2026 | 2026 | [OPENED] via search content and HTTP 200 |
| consumidor.gov.br open data and indicators (Portuguese) | https://www.consumidor.gov.br/pages/dadosabertos/externo/ | Government complaint platform with company indicators and open data | live | [OPENED] HTTP 200, content not read |
| BaFin Beschwerdestatistik (German search) | https://www.bafin.de/DE/die-bafin/publikationen-daten/statistiken/statistiken_node.html | Complaint statistics by insurer; article says 2025 complaints rose by about a third | 2026-04-20 | [SEARCH-RESULT ONLY] |
| UK FCA firm-level complaints data | https://www.fca.org.uk/data/complaints-data | Published every six months, firm-specific | updated 2026-10-22 | [OPENED] |
| UK Financial Ombudsman Service | https://www.financial-ombudsman.org.uk/businesses/resolving-complaint/our-insight | Half-yearly business complaints data, H1 2026 published 2026-10-22 | 2026-10 | [OPENED] |
| Australia AFCA Datacube | https://data.afca.org.au/ | Not readable: HTTP 403 with a bot challenge | | Access limitation |
| Canada OBSI | guessed statistics URL returned 404 | Not established | | |

INFERENCE: abroad, firm-level complaint and resolution metrics are published by the regulator or ombudsman, not by outsiders.

## 3. Why has nobody done this?

The premise is wrong: hundreds have. The better question is why none of the 386 post-removal projects has visible professional uptake (one repository with five or more stars; Hacker News stories on the topic have 1 to 2 points).

- No data? False. Data is open and daily.
- Too hard? False. Individuals shipped live sites within weeks.
- No users? Most plausible. State enforcers receive complaints through the CFPB's non-public channel (VERIFIED, CFPB program page and the 2026-08-14 announcement); a search result describes 22 to 24 state attorneys general suing in 2026 over loss of access to CFPB resources because they rely on that system [SEARCH-RESULT ONLY]. Newsrooms with data desks analyse the file themselves (ProPublica did). Bank compliance teams buy commercial tools. That leaves small newsrooms, legal aid and students.
- Legal risk? Low for structured data; moderate for re-hosting narratives (section 5).
- Dead predecessors? The CFPB's own trend and map views (2020 to 2026) are the dead predecessor, removed by policy, not for lack of use.

## 4. Data reality (what I actually opened)

| Source | Result |
|---|---|
| robots.txt, consumerfinance.gov | HTTP 200; does not disallow the complaint search, API or files paths |
| Complaint search API, `/data-research/consumer-complaints/search/api/v1/` | Two plain curl requests (HTTP/2, then HTTP/1.1) received no bytes and timed out after 30 seconds. Access limitation: the documented API did not answer an unmodified automated client. I did not alter headers. The scout's API counts were therefore not re-verified through the API. |
| Bulk file | HTTP 200; 380,258,325 bytes zipped; last-modified 2026-12-18 10:15 GMT; one CSV member; 15 columns: Date received, Product, Sub-product, Issue, Sub-issue, Company public response, Company, State, ZIP code, Tags, Submitted via, Date sent to company, Company response to consumer, Timely response?, Complaint ID. No narrative, consent or disputed columns. Range requests work. |
| FOIA archive | 21 zips, 1,429,655,864 bytes in total, each last-modified 2026-09-14. The August 2026 export (10.5 MB zipped, 177 MB CSV) has 667,140 rows dated 2026-08-01 to 2026-08-31 and adds one column, "Consumer complaint narrative"; exactly 1 row has a narrative. |
| Terms | CFPB data page: "All complaint data we publish is freely available for anyone to use, analyze, and build on." The announcement says the Bureau considers previously published narratives public domain for FOIA purposes. (VERIFIED, both [OPENED]) |

Small query (VERIFIED computation, my script, on the first 60 MB of the zip, which inflates to 1.14 GB and 3,792,270 rows; this is not a random sample: 3,790,533 rows are dated 2026, almost all April to December):

- Credit reporting share of the 2026 rows: 93.5%. Still "In progress": 616,400.
- Non-credit-reporting 2026 rows: 245,384, of which 9,500 (3.87%) are marked not timely and 6,250 closed as "Untimely response".
- Concentration: 12,079 not-timely rows across 1,146 of 2,982 companies; the top company accounts for 18.2%, the top five for 47.7%, the top ten for 56.2%. Five of the top ten show a 100% not-timely rate in the sample. By product, debt collection (4,670) and student loans (2,253) lead.

INFERENCE: the scout's "untimely responses up twelvefold" is real in direction but is largely a small set of companies that appear not to answer at all, in debt collection and student lending. That is a narrower story than a general decline in responsiveness, and it needs checking whether those firms are still operating before anything is published. Company names are deliberately not recorded here.

Second INFERENCE: narrative publication was already winding down before August 2026. The cfpb-complaints-analysis README reports about 17,000 narratives each for May and June 2026, about 10,000 for July and 1 for August; my count of 1 for August matches. The release notes say the consent filter was removed in September 2025.

## 5. Legal, terms-of-use and ethical risks

- Terms: permissive (above). No key or login for the bulk files.
- Personal data: narratives are redacted by the CFPB, but consumers consented to publication on a government site with a withdrawal option; the consent mechanism no longer exists. Re-hosting by a private party removes any practical route to withdrawal. Moderate risk; needs a takedown process.
- Accusation risk: the CFPB itself says complaints are unverified and one-sided. Company-level "surge" or "non-responder" lists read as accusations. The FCRA 611(e) report documents that relief rates moved because companies applied closure categories differently, so a relief-rate ranking can mislead. Defensible only with careful framing.
- Gaming: the CFPB attributes much of the volume to credit-repair firms and automated filers; volume-based alerts can be manipulated.
- Misuse: marketing by credit-repair or claims firms; trading signals (already sold commercially).

## 6. Demand reality and first five users

Stated need (VERIFIED or search-result level): NCLC and partners and a ProPublica data reporter said the narratives mattered for reporting and enforcement; an American Banker opinion piece from an analytics vendor said industry used them too (scout-opened). None asked for a third-party tool. I found no job ad, issue, letter or hearing statement requesting an outside monitor.

First five professional users, honestly assessed:
1. ProPublica data desk: already does its own analysis; would not switch.
2. NCLC or PIRG researchers: plausible occasional users of a search page; they have historically produced their own reports.
3. State attorney general consumer units: use the CFPB government channel with full records; a public tool adds little.
4. Local TV or newspaper consumer reporters: plausible, unproven, and already served by the free sites in section 2.
5. Legal-aid attorneys searching old narratives for pattern evidence: plausible niche; nothing found showing demand.

What they do today: download the CFPB files, use the secure portal, or read the CFPB's annual reports.

## 7. Still unresolved in December 2026?

- Narratives and views remain removed (VERIFIED: release notes; bulk file has no narrative column).
- The structured feed still updates daily (VERIFIED: last-modified 2026-12-18).
- No restoration commitment, lawsuit over the narrative removal, or dated mandate found (one search; Senate Banking minority statements and letters exist on related CFPB changes [SEARCH-RESULT ONLY]).
- The "problem" of usability has been addressed many times over by third parties since September 2026.

## 8. Solo feasibility and cost

Technically easy: about 7 GB of CSV and 3.85M narratives fit DuckDB or SQLite full-text search on one small server; under $50 a month; a credible first version in 6 to 10 weeks part-time. Risks: the CFPB could stop the daily file; API unreliability for plain clients (use the bulk file); narrative takedown handling. Feasibility is not the constraint. Differentiation is.

## 9. Recognition and the strongest substantiable headline

Prior coverage: ProPublica (two pieces), American Banker, Bloomberg Law, HousingWire, ABA Banking Journal, law-firm notes (mostly [SEARCH-RESULT ONLY]).

Strongest headline I could honestly support today: "About half of this year's late or missing responses to federal consumer-finance complaints trace to five companies" (from a non-random partial sample; would need the full file and checks on whether those firms still operate). That is a single story a newsroom could reproduce in an afternoon, not a product. "Relief rates collapsed" is already published by ProPublica and explained, in part, by the CFPB's December 2026 report. "The deleted dashboard, rebuilt" is already true of several live sites.

## 10. Verdict and reasoning

KILLED, on three independent grounds.

1. A maintained free tool already does most of the core job. Grumble (daily, live, weekly review current to mid-December 2026, open source) restores trends, normalizes, and reports timeliness; Complaint Radar adds size-adjusted responsiveness and jumps; cfpb-complaints-analysis and a hosted Apify actor provide archive search joined to the live feed; the CFPB hosts the archive and the Internet Archive holds the last full file. I opened each of these.
2. No identifiable professional would change what they do. Enforcers have the non-public channel; data desks self-serve; industry buys commercial feeds; and none of roughly 386 new projects shows professional uptake.
3. The distinctive findings are taken or fragile. Relief-rate decline: published March 2026 and addressed by the agency. Surge and template detection: multiple projects and a 2026 preprint. New narratives cannot be obtained, and the archive's last months are nearly empty.

Searches most likely to overturn this, all run: a public mirror or search (found several); newsroom or nonprofit tools (none found, which leaves only the thin wedge in section 1); demand statements for an outside monitor (none found); academic surveillance work (exists); non-U.S. analogues (regulator-run).

## 11. Re-scored rubric

| Dimension | Score | Reason |
|---|---|---|
| impact | 2 | Real public-accountability topic, but the tool would change no identified decision |
| gap | 1 | Trend views, monitors, scorecards and archive search all exist free; only a polished institutional search page is missing |
| recognition | 2 | Problem is covered nationally; another rebuild has no new hook |
| adoption | 2 | Usable without permission, but target users have better access or their own analysis |
| sophistication | 2 | Search plus time-series alerts; rigorous versions already published |
| feasibility | 5 | Weeks of work, under $50 a month |

## 12. What was not checked

- The complaint API (no response to plain requests); full-file yearly counts (only a 60 MB partial read, to stay within the download limit).
- Whether the hosted MCP endpoint and the Apify actor return correct results; whether hobby sites will persist.
- PIRG, AFCA and OBSI pages (refused or not found); OpenAlex (free daily budget exhausted); Kaggle; Data Rescue Project and Harvard LIL holdings.
- The ProPublica September article, NCLC statement, American Banker pieces and Senate letters were not re-opened today.
- Whether any state attorney general office uses the public database rather than the secure channel.
- Operating status of the companies behind the untimely-response concentration.

## 13. Search log

WebSearch (7 of 7, none refused):
1. CFPB complaint narratives removed searchable archive mirror database launched 2026
2. "complaint" CFPB narratives "searchable" tool OR database after removal PIRG OR "Data Rescue Project" OR "Harvard" OR ProPublica OR "Public Citizen" archive narratives search
3. PIRG Education Fund CFPB complaint database analysis report 2026 complaints surge credit bureaus untimely responses
4. CFPB complaint narratives removal lawsuit OR "letter" senators Warren OR Waters demand restore complaint database narratives 2026
5. PIRG "complaints" CFPB database report 2026 analysis (restricted to six advocacy domains)
6. (extended) "complaint narratives" CFPB archive "search" tool built by journalists OR researchers OR nonprofit "now searchable" OR "we built" OR "rescued"
7. after CFPB stopped publishing complaint narratives advocates OR state attorney general launch own public complaint portal OR "share your complaint" OR FOIA request

Firecrawl search (4 of 4, no scrape flag):
1. search CFPB complaint narratives archive online tool 3.8 million narratives searchable site
2. CFPB complaint data analytics product banks competitive intelligence complaint monitoring vendor peer benchmarking
3. (Brazil, Portuguese) ranking de reclamações bancos índice de solução consumidor.gov.br painel dados abertos monitoramento empresas respondem
4. (Germany, German) Beschwerdestatistik Banken BaFin Verbraucherbeschwerden Datenbank öffentlich Unternehmen Auswertung Dashboard

GitHub search API (9): repositories "cfpb complaints pushed:>2026-08-14"; "cfpb complaint narratives archive"; "cfpb complaint ... stars:>15"; code "CCDB_Export_1_December_2011_through_April_2018" (35 hits); repositories "cfpb complaints narratives search semantic OR datasette OR full-text" (0); "cfpb complaints anomaly OR surge OR spike OR early warning pushed:>2026-01-01" (565); "cfpb complaints created:>2026-08-14" (386); "cfpb complaints" (779); "cfpb complaints stars:>=5" (1). Plus README reads for ten repositories.

Hacker News (Algolia): "CFPB complaint" since 2026 (first attempt failed on URL encoding, repeated); "CFPB complaints database"; "CFPB narratives"; Show HN "CFPB complaint".

Scholarly: OpenAlex (3 attempts, refused: shared free budget exhausted); Crossref "CFPB consumer complaint database narratives" from 2025-09; Semantic Scholar (empty reply); arXiv (empty reply); Zenodo (2 queries).

Other: Hugging Face dataset and space listings; Socrata catalog; Internet Archive CDX; PyPI JSON; direct reads of CFPB pages and PDFs, FCA, FOS, BCB, consumidor.gov.br, Apify, PositivityTech; browser reads of grumble.mprathi.com and complaint-radar-site.onrender.com. data.gov catalog API returned no usable reply.
