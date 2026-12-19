# Discovery notes: Financial crime, consumer protection and market integrity

Scout territory: financial crime and consumer protection; market integrity; insurance; fraud and scams against the public. Date of research: 2026-12-18.

**What I found and how I searched.** I started from acknowledgment sources (GAO products and their live recommendation-status pages, a CRS report, the NASAA enforcement report, the FBI IC3 annual report, FINRA's oversight report, agency release notes and press releases, a Senate letter) and then loaded the public data myself (CFPB complaint API and bulk files, Polymarket and Kalshi public APIs, California DFPI scam tracker, Texas open data, SEC EDGAR, California data-broker registry). The strongest finding is one I did not expect: in August-September 2026 the CFPB stopped publishing consumer complaint narratives and removed its trend visualizations, while complaint volume reached about 7.3 million in 2026 and untimely company responses rose more than twelvefold versus 2024 (my own counts from the live API). The most-hyped seed lead, prediction-market insider trading, is real and nationally prominent but already crowded with trackers. Several seed leads are now partly handled by government itself (state securities regulators launched a multi-state scam-website sweep tool in late 2026; Nasdaq microcap IPOs largely dried up after an SEC crackdown).

**Important limitation.** The shared web-search budget for this workflow was exhausted for most of my session: roughly two thirds of my search calls were refused. I worked around this legitimately by opening primary URLs directly and by loading data. The consequence is that my incumbent checks are thinner than intended, especially for D09-01, D09-02, D09-04 and D09-08. Where an incumbent check was not possible I say so. Treat every "gap" score here as provisional until the kill stage searches properly. For the same reason only 4 of 10 problems are own-discovery rather than the requested half.

Labels: VERIFIED = I opened a source that states it (URL given). INFERENCE = my reasoning from verified facts. SPECULATION = plausible, untested. [SEARCH-RESULT ONLY] = seen in a search-result summary, source page not opened.

---

## Problems

### D09-01. CFPB removed complaint narratives and trend visualizations from its public database
- **Origin:** seed lead (CFPB retrenchment), substantially changed by what I found. The seed assumed narratives were available for early warning; they no longer are.
- **Problem in plain terms:** For more than a decade the public CFPB Consumer Complaint Database published consumers' own descriptions of what happened, plus trend and map views. On August 14, 2026 the CFPB announced it would stop publishing narratives and visualizations; by late September 2026 every narrative had been removed from the live database and API. Journalists, advocates, researchers, fair-housing groups, compliance teams and state enforcers lose the text that told them what a spike in complaints was actually about.
- **Concrete example:** ProPublica's data reporter wrote that complaint narratives fed its reporting on tribal lending, credit-bureau errors and a fintech firm; that route now requires FOIA or a frozen archive. On the live API, a full-text search for a common word such as "harassing" now returns zero hits out of 19.96 million records (my test, 2026-12-18).
- **Who has acknowledged it:**
  - CFPB itself: announcement that it is ceasing discretionary publication of narratives and visualizations; says narratives are one-sided and unverified; previously published narratives are treated as public for FOIA and posted in the FOIA reading room; complaint data still shared with federal and state agencies. "The CFPB to cease discretionary publication of complaint narratives and visualizations", https://www.consumerfinance.gov/about-us/newsroom/the-cfpb-to-cease-discretionary-publication-of-complaint-narratives-and-visualizations/ , 2026-08-14 [OPENED]
  - CFPB release notes: Release 24 (September 2026) records the removal of narratives and visualizations; Release 23 (July 2026) capped filtered exports at 100,000 rows and retired JSON export; Release 22 (June 2026) dropped the consent and disputed columns; Release 21 (April 2026) removed the per-1,000 map measure. https://cfpb.github.io/api/ccdb/release-notes.html [OPENED via WebFetch; consistent with my live API tests]
  - National Consumer Law Center with CFA, PIRG, Consumer Action and the National Fair Housing Alliance: say the change hides corporate wrongdoing and that law enforcement, Congress, the press and fair-housing investigators used narratives. https://www.nclc.org/cfpb-hides-corporate-wrongdoing-from-public-view/ , 2026-08-14 [OPENED]
  - ProPublica (Joel Jacobs): describes the removal as a business-friendly move; notes the consent option was removed so future complaints cannot be published; says FOIA is slow. https://www.propublica.org/article/cfpb-consumer-complaint-database , 2026-09-23 [OPENED]
  - American Banker opinion (Marcia Tal, analytics vendor to banks): calls the removal a mistake even for industry, which used narratives as business intelligence; says narratives were moved to a FOIA reading room. https://www.americanbanker.com/opinion/cfpbs-removal-of-customer-complaint-data-is-a-major-mistake , 2026-09-30 [OPENED]
  - Trade press and law-firm notes confirming the change (American Banker news, ABA Banking Journal, HousingWire, Consumer Finance Monitor, Orrick InfoBytes). [SEARCH-RESULT ONLY]
- **Still unresolved as of late 2026?** Yes. VERIFIED by live test on 2026-12-18: API records contain no narrative, consent or disputed fields; the aggregations list no longer includes narrative; a single-record fetch of a 2024 complaint shows a re-index date of 2026-09-28 and no narrative.
- **How professionals handle it today:** INFERENCE: they fall back on (a) the frozen FOIA-reading-room archive, which is 21 zip exports covering 2011-12-01 to 2026-08-14, (b) older private copies (Kaggle, Hugging Face, internal copies), (c) FOIA requests for anything newer, which ProPublica describes as slow, and (d) the structured fields that remain (company, product, issue, sub-issue, state, ZIP, response type, timeliness).
- **Why it remains unresolved:** A deliberate policy choice by the agency, supported by the credit-bureau trade association (per ProPublica); agency staff and budget cuts; and going forward there is no consent mechanism, so new narratives are probably not releasable even under FOIA (INFERENCE from the removal of the consent option).
- **Can software from an outsider help?** Yes for the historical record and for structured-data monitoring; no for new narratives. An outsider can make the frozen archive searchable and analyzable, rebuild the removed trend and map views from the still-daily structured feed, and add things the CFPB tool never had (semantic search, clustering, near-duplicate detection, per-capita normalization, company-parent resolution). An outsider cannot recreate post-August-2026 narratives without a new intake channel.
- **Public data and access:**
  - CFPB complaint API, https://www.consumerfinance.gov/data-research/consumer-complaints/search/api/v1/ , JSON, CC0 per the API metadata, updated daily. [CHECKED 2026-12-18: 19,958,039 records; latest record dated 2026-12-18; needs a browser-like User-Agent, a bare client got an empty reply; the trends endpoint returned an HTML page instead of JSON]
  - Bulk file, https://files.consumerfinance.gov/ccdb/complaints.csv.zip [CHECKED: HTTP 200, 380 MB zipped, last-modified 2026-12-18; not downloaded in full]
  - FOIA reading-room narratives archive, https://www.consumerfinance.gov/foia-requests/foia-electronic-reading-room/cfpb-consumer-complaint-database-narratives-archive/ [CHECKED: page lists 21 zip files named CCDB_Export_1 through _21 on files.consumerfinance.gov, covering complaints received 2011-12-01 through 2026-08-14 that were previously published; sizes not checked; not downloaded]
  - Hugging Face copies with narratives of varying vintage (for example CFPB/consumer-finance-complaints last modified 2024-07; several community copies from 2025-2026). [CHECKED via the Hugging Face dataset API listing only]
  - Internet Archive has a capture of the bulk file dated 2026-08-15. [CHECKED: availability API only]
- **Existing solutions found (first pass):**
  - CFPB FOIA archive (above): raw zips, no search, frozen.
  - Community dataset copies on Hugging Face and similar: raw data, no maintained public search service that I could confirm.
  - Commercial complaint-analytics vendors serving banks (the American Banker author runs one): paid, industry-facing.
  - U.S. PIRG has historically published reports from this database (from memory, not re-verified this session).
  - I could NOT run a proper search for a public, searchable post-removal mirror (search budget exhausted). It is quite possible a newsroom, library or advocacy group has built one since September 2026. This must be checked before any commitment.
- **Gap hypothesis:** INFERENCE: the data is preserved but not usable. No free tool (that I could find) lets a reporter or an assistant attorney general search and cluster the 2011-2026 narratives, link them to the live structured feed, and see the trend views the CFPB deleted.
- **Possible product angle:** An open "complaint record" built from the FOIA archive: hybrid lexical and semantic search over the narratives, topic and near-duplicate clustering, company-to-parent resolution, restored trend and map views on the live structured data, and reproducible exports. Optionally a consent-based channel where consumers donate a copy of a complaint they file.
- **Who would use it:** Data reporters (ProPublica, American Banker, local TV consumer desks), consumer advocates (NCLC, PIRG, CFA, National Fair Housing Alliance), state attorney general consumer divisions and state banking regulators, legal-aid lawyers, academic researchers, bank compliance analysts.
- **News hook:** "The complaint stories the CFPB took offline, searchable again."
- **Biggest kill risk:** Someone has already shipped the mirror (not excluded). Second: the archive is frozen, so value decays; third: re-hosting consumer narratives that the agency scrubbed but consumers can no longer withdraw raises privacy and takedown questions.
- **Scores (1-5):** impact 4 (core public accountability function lost) / gap 3 (data exists in bulk; usable tool not found, but check was weak) / recognition 4 (ProPublica, American Banker already covering the removal) / adoption 5 (no permission needed, CC0 data) / sophistication 3 (large-scale text search and clustering, not novel research) / feasibility 5.

### D09-02. Nobody outside the CFPB is watching whether companies still answer complaints, and the signal is buried under a credit-reporting flood
- **Origin:** own discovery (from my own counts on the live API; adjacent to the CFPB seed lead).
- **Problem in plain terms:** Complaint volume has exploded and is now about 91 percent credit reporting. At the same time the share of complaints closed with any relief has fallen and late responses have jumped. With the CFPB's own trend views removed and its supervision and enforcement staff shrunk, there is no public monitor of company responsiveness, and anyone looking for emerging problems in mortgages, bank accounts, debt collection or money transfers has to dig through a feed dominated by one product.
- **Concrete example (my counts, CFPB API, 2026-12-18; 2026 is year-to-date and still filling in):**
  - Complaints received: 2023: 1,292,041; 2024: 2,734,252; 2025: 5,442,906; 2026 YTD: 7,275,740.
  - Credit reporting share: 2024: 2,365,584 (86.5%); 2025: 4,810,279 (88.4%); 2026 YTD: 6,642,691 (91.3%).
  - Response "Untimely response": 2024: 1,482; 2026 YTD: 18,576.
  - "Closed with explanation": 2024: 1,339,947; 2026 YTD: 4,619,861. Closed with monetary or non-monetary relief: 2024: 1,392,810 (50.9% of all); 2026 YTD: 2,008,981 (27.6% of all; 30.2% excluding 628,322 still in progress).
  - Non-credit products also grew: money transfer and virtual currency 16,751 to 39,056; checking or savings 52,821 to 89,053; debt collection 155,894 to 298,741; mortgage 21,438 to 33,902; student loan 14,643 to 19,386 (2024 versus 2026 YTD).
  - These are VERIFIED counts but the interpretation is INFERENCE: mix shifts, template-driven filings and reporting lags could explain part of the change.
- **Who has acknowledged it:**
  - NCLC comment letter opposing changes to the CFPB complaint portal sought by the credit-bureau trade association that would discourage credit-reporting complaints, and objecting that the CFPB had already adopted one of them. https://www.nclc.org/resources/comments-opposing-changes-to-the-cfpb-complaint-portal-that-discourage-credit-reporting-complaints/ , 2026-03-02 [SEARCH-RESULT ONLY: seen in NCLC's own site listing, document not opened]
  - ProPublica: credit bureaus drew more than 4 million complaints in 2025; the bureau tried to cut about 90 percent of staff in 2025 before a court blocked it; Congress cut its budget by nearly half. https://www.propublica.org/article/cfpb-consumer-complaint-database , 2026-09-23 [OPENED]
  - NCLC and partners: more than 6.5 million requests for help in 2025 sent to more than 4,000 companies; volume doubling year over year. https://www.nclc.org/cfpb-hides-corporate-wrongdoing-from-public-view/ [OPENED]
  - CFPB 2025 Consumer Response Annual Report, published 2026-03-31. https://www.consumerfinance.gov/data-research/research-reports/2025-consumer-response-annual-report/ [OPENED landing page only; PDF not read]
  - I did not find (and could not search for) an oversight body stating the responsiveness decline in these terms. The decline itself is my observation, not an acknowledged finding.
- **Still unresolved as of late 2026?** Yes on the data; the trend views were removed in September 2026 (see D09-01).
- **How professionals handle it today:** INFERENCE: ad hoc pulls from the bulk CSV by reporters and advocates; state agencies receive complaint data through the CFPB's government sharing channel (the CFPB says sharing continues).
- **Why it remains unresolved:** The agency removed its own analytics; the debate over whether the credit-reporting surge is genuine harm or template-driven volume is politically contested and nobody neutral has measured it; scale (7 million rows a year) deters casual analysis.
- **Can software from an outsider help?** Yes. This is public structured data updated daily. Anomaly detection by company, issue and geography with the credit-reporting flood modelled separately, plus responsiveness scorecards, is squarely doable. With the archive in D09-01, template and near-duplicate measurement on historical narratives could inform the "is the flood real" debate (for complaints through August 2026 only).
- **Public data and access:** same API and bulk file as D09-01 [CHECKED]. Filtered exports from the website are capped at 100,000 rows (release notes) so the bulk file or API is required.
- **Existing solutions found (first pass):**
  - CFPB's own visualizations: removed September 2026.
  - CFPB annual report to Congress each spring: yearly, PDF.
  - Hugging Face dataset "paperswithbacktest/Stocks-Weekly-CFPBComplaints" (updated 2026-12-16): weekly complaint counts mapped to stock tickers, aimed at traders, not at enforcement or the public interest. [CHECKED: listing only]
  - Commercial reg-tech and complaint analytics for banks: paid.
  - PIRG and other advocates publish periodic reports (from memory).
- **Gap hypothesis:** INFERENCE: a continuously updated, methodologically careful public monitor (surge detection with false-alarm control, response-quality metrics, per-capita and per-account normalization) does not exist now that the official one is gone.
- **Possible product angle:** A weekly "complaint weather report": statistically defensible surge alerts per company and issue, a responsiveness index (timeliness, relief rate, time-to-response), and a state view designed for attorney general intake teams. Combine with D09-01 as one project.
- **Who would use it:** State attorney general consumer-protection units and state financial regulators (for example California DFPI, New York DFS), reporters, advocates, congressional oversight staff.
- **News hook:** "Late responses to consumer complaints are up twelvefold since 2024, and the dashboard that would have shown it was deleted."
- **Biggest kill risk:** It reads as "another dashboard" unless the statistics are rigorous and produce findings; the CFPB could stop publishing the structured feed too; the surge may be mostly template filings, making naive alerts noisy.
- **Scores (1-5):** impact 3 / gap 3 / recognition 4 / adoption 4 / sophistication 3 / feasibility 5.

### D09-03. Suspected insider trading on prediction markets, with a shrinking regulator
- **Origin:** seed lead.
- **Problem in plain terms:** People with advance knowledge of government, military and corporate events appear to be betting on those events on Polymarket and Kalshi. Detection is easy to gesture at and hard to prove; the regulator has little capacity; rules are unsettled.
- **Concrete example:** CRS cites reporting on a roughly $400,000 payout after the capture of Venezuela's president and on anonymous bettors trading ahead of a strike on Iran; a U.S. soldier was charged in the first matter and has pleaded not guilty (per Al-Monitor). CRS lists CFTC v. Spagnuolo and CFTC v. Van Dyke (S.D.N.Y. 2026).
- **Who has acknowledged it:**
  - Congressional Research Service, "Prediction Markets Legislation in the 119th Congress" (R49266): catalogs more than 30 bills and resolutions, a Senate rule change (S.Res. 708, agreed 2026-04-30) barring senators and staff from trading event contracts, a CFTC proposed rule (2026-06-12), and notes only one CFTC commissioner is serving. https://www.everycrsreport.com/reports/R49266.html , 2026-08-17 [OPENED]
  - Anti-Corruption Data Collective (via Reuters and Al-Monitor): 556 "Orca" wallets, 152 of them in military and defense markets with about $8 million in winnings and a 97.2 percent win rate; ACDC stresses this is not proof. https://al-monitor.com/originals/2026/08/exclusive-more-150-polymarket-wallets-may-have-traded-military-secrets-research , 2026-08 [OPENED]
  - Bloomberg Businessweek via FinanceFeeds: 34,000 Polymarket trades flagged by the analytics firm Polysights, August 2025 to June 2026, about $200 million flagged volume in the first half of 2026; notes Kalshi customer trades are not traceable the same way. https://financefeeds.com/polymarket-insider-trading-34000-trades-flagged/ , 2026-08-03 [OPENED]
  - Senator Warren letter asking GAO to review CFTC staffing: staff down 25 percent since January 2025; 58 enforcement actions in FY2024 versus 11 in the following twelve months (figures attributed to Reuters). https://www.banking.senate.gov/newsroom/minority/warren-calls-for-gao-investigation-into-deep-cftc-staffing-cuts , 2026-07-22 [OPENED]
  - CFTC enforcement advisory on prediction markets (2026-02-25) and House Oversight probe. [SEARCH-RESULT ONLY]
- **Still unresolved as of late 2026?** Partly. Platforms added controls in March 2026 and say they refer accounts; the CFTC has brought a handful of cases; none of the bills in the CRS list is reported as enacted in that report; a New York Times piece cited by CRS says many flagged traders will not face charges.
- **How professionals handle it today:** Exchanges run their own surveillance (CFTC Part 38 duty); Polymarket uses on-chain monitoring and a blockchain-analytics vendor [SEARCH-RESULT ONLY]; journalists rely on Polysights, Lookonchain, Unusual Whales and ad hoc chain analysis.
- **Why it remains unresolved:** Legal: proving a duty and the source of information; identity: wallets are pseudonymous and Kalshi's public tape has no account identifier; capacity: CFTC staffing and enforcement are down; incentives: flagged insider trades are sold as copy-trading signals.
- **Can software from an outsider help?** Partly. Pattern-flagging is already abundant. What is scarce is calibration: how often do "suspicious" patterns occur by chance, and which contract designs are most exposed. Software cannot supply identity or legal duty.
- **Public data and access:**
  - Polymarket Gamma API, https://gamma-api.polymarket.com/markets [CHECKED: live JSON, no key]
  - Polymarket Data API v2, https://data-api.polymarket.com/v2/trades [CHECKED: live; each trade carries a proxy wallet address; v1 is retired]
  - Kalshi public trades, https://api.elections.kalshi.com/trade-api/v2/markets/trades [CHECKED: live, no key; fields are ticker, price, count, taker side, time; no account identifier]
  - Polygon chain data for settlement-level history (not checked).
- **Existing solutions found (first pass):**
  - Polysights "Insider Finder": flags and publishes suspected insider trades; about 24,000 users and a Polymarket grant per Gizmodo. https://gizmodo.com/tracking-insider-trading-on-polymarket-is-turning-into-a-business-of-its-own-2000709286 , 2026-01-12 [OPENED]
  - Anti-Corruption Data Collective report "Classifying Insider Trading Risk": nonprofit, public-interest, Polymarket only.
  - Unusual Whales "Unusual Predictions"; Lookonchain; Bitquery insider-detection API docs; open-source Kalshi anomaly detectors and whale trackers on DEV Community; a 2026 UCLA master's thesis on NBA markets. [SEARCH-RESULT ONLY]
  - Bloomberg and New York Times data investigations.
- **Gap hypothesis:** The gap is narrow: (a) a statistically honest baseline (false-positive rate of "fresh wallet, long-shot, big win" under realistic null models), (b) Kalshi, where only market-level price and volume anomalies before official announcements can be measured, and (c) contract-level exposure ratings to inform the many pending bills.
- **Possible product angle:** An open, reproducible event-study framework across both venues with timestamped "information became public" moments and published error rates, positioned as methodology for newsrooms and committee staff rather than a signal feed.
- **Who would use it:** Reporters at Bloomberg, Reuters, NYT, ProPublica; ACDC; House and Senate committee staff working on the listed bills; academics.
- **News hook:** Already a running national story; the hook would have to be a new, defensible number.
- **Biggest kill risk:** Saturation. A dozen trackers, two major newsrooms and a nonprofit are already on it, and a tool can be repurposed as a copy-trading signal.
- **Scores (1-5):** impact 4 / gap 2 / recognition 5 / adoption 4 / sophistication 4 / feasibility 4.

### D09-04. Scam victims cannot show that their losses are linked to cryptocurrency the government has seized
- **Origin:** own discovery (ICIJ reporting, Executive Order 14390 text, IC3 report).
- **Problem in plain terms:** The U.S. seized 127,271 bitcoin tied to an alleged Southeast Asian scam-compound operator (announced October 2025 as about $15 billion). Lawyers for hundreds of alleged victims filed claims. According to ICIJ, the Justice Department rejected many of them because victims had not produced specific evidence linking their cases to the seized funds, and advocates fear the coins will go to the federal bitcoin reserve instead.
- **Concrete example:** ICIJ reports that one victims' attorney travelled to Cambodia to interview former scam-compound workers and still found little documentation tying specific scams to the seized wallets. https://www.icij.org/investigations/coin-laundry/questions-swirl-around-us-plans-for-record-15b-prince-group-crypto-seizure/ , 2026-03-18 [OPENED]
- **Who has acknowledged it:**
  - ICIJ (above): claims rejected for lack of linking evidence; value now around $9 billion; a senator suggested the reserve; experts see legislation as the likeliest route. [OPENED]
  - Executive Order 14390, "Combating Cybercrime, Fraud, and Predatory Schemes Against American Citizens" (2026-03-06), Sec. 3: directs the Attorney General to recommend, within 90 days, whether to establish a Victims Restoration Program funded from seized and forfeited assets. It asks for a recommendation only. https://www.federalregister.gov/documents/full_text/text/2026/03/11/2026-04826.txt [OPENED]
  - FBI IC3 2025 report: cryptocurrency-linked losses $11.366 billion (181,565 complaints); crypto investment fraud $7.228 billion; "recovery scams" 10,516 complaints and $1.4 billion, meaning victims seeking recovery are themselves heavily targeted. https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf [OPENED: PDF text extracted locally]
  - Operation Shamrock (founder quoted by ICIJ) says it will push legislation directing seized funds to victims. [OPENED via ICIJ]
  - DOJ and IRS releases on the Scam Center Strike Force and further seizures. [SEARCH-RESULT ONLY]
- **Still unresolved as of late 2026?** Unclear to likely yes. I found no source showing a restoration program exists or that the claims were resolved; I could not search for post-March 2026 developments. Must be re-checked.
- **How professionals handle it today:** INFERENCE: victims hire lawyers and paid blockchain-tracing firms, or rely on federal agents; many cannot afford tracing; advocates lobby for legislation. NASAA notes that tracing requires specialized knowledge and that funds move quickly to exchanges (2026 Enforcement Report, [OPENED]).
- **Why it remains unresolved:** Legal: remission and forfeiture rules require a traceable nexus; technical: the laundering is complex (ICIJ); informational: the government has disclosed little about the seizure; political: competing claims on the assets.
- **Can software from an outsider help?** Partly, and possibly not for the headline case. Public-chain tracing from a victim's deposit address toward addresses named in public forfeiture filings is technically possible for some asset types (stablecoin flows on public chains), and a free, transparent tool would also undercut recovery scammers. But for the large bitcoin seizure the link between individual victims' payments and those specific coins may simply not exist on-chain, and an outsider's trace is not legal proof.
- **Public data and access:**
  - forfeiture.gov: official notices as PDFs with a search tool. https://www.forfeiture.gov/ [CHECKED: landing page only; whether notices list wallet addresses NOT CHECKED]
  - Court dockets for forfeiture complaints (PACER/CourtListener) [NOT CHECKED]; whether the seized addresses are public was not stated by ICIJ.
  - Public blockchains (Bitcoin, Ethereum, Tron) via public nodes and open datasets [NOT CHECKED this session].
  - California DFPI Crypto Scam Tracker: 655 entries, 627 with websites (my count). https://dfpi.ca.gov/crypto-scams/ [CHECKED]
- **Existing solutions found (first pass):**
  - Commercial tracing (Chainalysis, TRM Labs, Elliptic and boutique investigators): capable, expensive, serve agencies and law firms (from memory; Chainalysis is named in the NASAA report).
  - FBI Operation Level Up: proactive victim notification (named in the IC3 report).
  - Operation Shamrock: advocacy and coordination.
  - I did not find, and could not properly search for, a free public tool that matches victim transactions against seized-asset addresses.
- **Gap hypothesis:** SPECULATION: there is no public, free, auditable way for a victim or a legal-aid lawyer to produce a first-pass trace report against the address sets in federal forfeiture actions.
- **Possible product angle:** An open tracing notebook and service: extract addresses from public forfeiture filings, build a labelled graph, and produce a reproducible path report (or an honest "no on-chain link found") for a victim's transaction, with clear non-legal-advice framing.
- **Who would use it:** Victims' attorneys and legal-aid clinics, AARP-style fraud helplines, Operation Shamrock, state securities and attorney general victim units, local detectives, reporters covering the seizure.
- **News hook:** "Billions seized from scam compounds; victims told to prove a link they have no tools to prove."
- **Biggest kill risk:** The on-chain link may be unprovable for the big case (ICIJ's own lawyers say so); status may have changed since March 2026; legal exposure and false hope; any "recovery" tool resembles the recovery scams it competes with.
- **Scores (1-5):** impact 5 / gap 3 (weakly checked) / recognition 5 / adoption 3 / sophistication 5 / feasibility 2.

### D09-05. No common definition of "scam" and no national estimate of scam losses
- **Origin:** seed lead.
- **Problem in plain terms:** At least eight federal agencies take scam complaints in different systems with different categories. Nobody can say how many scams or how much money is lost nationally, so nobody can tell whether anything is working.
- **Concrete example:** GAO: the FBI's intake has no predefined scam fields (analysts classify free text); the CFPB does not require a dollar loss; the FTC's $158.3 billion figure for 2023 covers all consumer fraud after an under-reporting adjustment, not scams specifically.
- **Who has acknowledged it:**
  - GAO-25-107088 (2025-04-08): 16 recommendations to FBI, FTC and CFPB. The product page shows all 16 open, with status notes through July 2026: the FBI paused strategy work to respond to EO 14390, declined to lead a single estimate, is waiting on legislation for a definition, and said measuring education effectiveness is not feasible. https://www.gao.gov/products/gao-25-107088 [OPENED]
  - GAO-26-109023, testimony to the Joint Economic Committee (2026-03-25): agencies described plans without timelines; FBI says it lacks authority to compel a definition; FTC objects to the Federal Reserve's definition. https://files.gao.gov/reports/GAO-26-109023/index.html [OPENED]
  - GAO-26-108842 (January 2026 testimony, Senate Aging) and FedScoop coverage calling progress limited. [SEARCH-RESULT ONLY]
  - EO 14390 (2026-03-06): creates an action plan and coordination cell aimed at transnational criminal organizations; it does not mandate a national scam strategy, a single reporting system or data standards (my reading of the text). [OPENED]
  - FBI IC3 2025 report: 1,008,597 complaints, $20.877 billion in losses, age 60+ losses $7.748 billion, crypto kiosk losses $389 million. [OPENED]
- **Still unresolved as of late 2026?** Yes as of GAO's July 2026 status notes.
- **How professionals handle it today:** Each agency publishes its own annual numbers; journalists quote whichever is handy; states use FTC Consumer Sentinel through law-enforcement access.
- **Why it remains unresolved:** Nobody's job (FBI and FTC each point elsewhere); statutory definitions differ; no statistical agency owns it; raw complaint data is not public.
- **Can software from an outsider help?** Partly. An outsider cannot harmonize intake. An outsider can build a transparent crosswalk between the published categories and a documented, uncertainty-aware estimate from public aggregates, but without microdata it would be a modelling exercise that agencies may ignore.
- **Public data and access:**
  - IC3 annual reports and state reports, PDF. [CHECKED: 2025 report text extracted]
  - FTC Consumer Sentinel: public Tableau dashboards; raw data not on the page I opened. https://www.ftc.gov/news-events/data-visualizations/explore-data [CHECKED: dashboards only]
  - CFPB complaint database (structured fields only now). [CHECKED]
  - GAO status pages. [CHECKED]
- **Existing solutions found (first pass):** FTC's own under-reporting-adjusted estimate; private surveys and task-force reports (Aspen Institute, GASA, AARP, BBB Scam Tracker) from memory, not re-verified this session.
- **Gap hypothesis:** A reconciled, reproducible public estimate with a category crosswalk does not exist; GAO says so directly. Whether an unofficial one would be adopted is doubtful.
- **Possible product angle:** Open crosswalk of IC3, Sentinel and CFPB categories plus a Bayesian multi-source estimate at state level with explicit under-reporting assumptions; published as a methods paper with data.
- **Who would use it:** GAO analysts, congressional committee staff, state attorney general offices, AARP and Aspen researchers, reporters.
- **News hook:** "The government will not estimate national scam losses, so here is one with its error bars."
- **Biggest kill risk:** Public aggregates are too coarse; overlap between systems is unknowable without microdata; low day-to-day utility.
- **Scores (1-5):** impact 4 / gap 3 / recognition 3 / adoption 3 / sophistication 3 / feasibility 3.

### D09-06. Investment-scam websites: disruption is improving, but accountability for the infrastructure behind them is not measured
- **Origin:** seed lead (scam infrastructure and takedowns), narrowed by what I found.
- **Problem in plain terms:** Fake trading platforms are spun up on freshly registered domains through mainstream registrars and hosts, live for days, and are replaced. Regulators historically reacted to complaints one site at a time.
- **Concrete example:** NASAA's 2026 report says staff commonly send individual takedown requests to registrars or hosts, and describes British Columbia's regulator taking down 274 suspect sites in one operation and Canadian regulators deactivating more than 14,000 malicious websites.
- **Who has acknowledged it:**
  - NASAA 2026 Enforcement Report (2025 data): 9,044 investigations; 677 digital-asset, 215 pig-butchering, 192 impersonation and 181 social-media investigations; digital-asset cases need specialized tracing knowledge; elder-exploitation reports to state securities regulators up more than 27 percent in a year and more than 483 percent since 2021. https://www.nasaa.org/wp-content/uploads/2026/11/2026-NASAA-Enforcement-Report-FINAL.pdf [OPENED: PDF text extracted locally]
  - NASAA press release on EDWIN (Emerging Domains and Web Intelligence Navigator): 45 jurisdictions; nearly 2,000 newly registered sites targeted; more than 1,300 disrupted; managed by Maryland, Massachusetts and Wisconsin; notes disposable sites on legitimate registrars evade reputation-based warnings. https://www.nasaa.org/83327/state-securities-regulators-disrupt-suspicious-investment-websites/ , 2026-12-03 [OPENED]
  - FBI IC3 2025: investment fraud $8.65 billion. [OPENED]
- **Still unresolved as of late 2026?** Partly. Government now has its own proactive tool (EDWIN, late 2026). Whether lists are public and how long sites survive is not reported.
- **How professionals handle it today:** EDWIN sweeps; complaint-driven cease-and-desist orders; public caution lists (California DFPI tracker, CFTC list, Canadian caution lists); manual takedown requests.
- **Why it remains unresolved:** Scale (hundreds of thousands of new domains daily, per NASAA); registrars and hosts have weak incentives; offshore operators.
- **Can software from an outsider help?** Partly. Detection now has a government incumbent plus commercial brand-protection vendors. The open wedge is measurement: which registrars, hosts and CDNs serve the sites regulators have named, how long those sites stayed up after being named, and how often operators reuse infrastructure.
- **Public data and access:**
  - California DFPI Crypto Scam Tracker, HTML table (subject, narrative, scam type, website, screenshot). [CHECKED: 655 data rows, 627 with a website; no download link found; no last-updated stamp found]
  - Certificate-transparency logs, DNS, RDAP/WHOIS: public (not checked this session).
  - State cease-and-desist orders: scattered across state sites (not checked).
- **Existing solutions found (first pass):** EDWIN (government, not public); BCSC proactive site identification (Canada); DFPI tracker; commercial anti-phishing and brand-protection services; registrar-abuse league tables exist for phishing and spam from groups such as Interisle and Spamhaus (from memory, not verified this session) but I know of none specific to investment-scam sites.
- **Gap hypothesis:** INFERENCE: nobody publishes survival-time and provider-concentration statistics for regulator-named investment-scam domains.
- **Possible product angle:** An open observatory joining regulator caution lists to passive DNS, certificate logs and RDAP: time-to-takedown curves by registrar and host, infrastructure-reuse clusters, and candidate sibling domains handed to regulators.
- **Who would use it:** NASAA's enforcement technology group and state securities examiners, California DFPI, reporters covering platform and registrar accountability, registrar trust-and-safety teams.
- **News hook:** "Which domain companies keep selling storefronts to pig-butchering operations, and how long the sites survive after a regulator names them."
- **Biggest kill risk:** EDWIN or a vendor already produces this privately; naming providers needs careful, defensible methodology; probing scam sites carries operational and legal risk.
- **Scores (1-5):** impact 4 / gap 2 / recognition 3 / adoption 3 / sophistication 4 / feasibility 4.

### D09-07. Home-insurance rate filings are public but not usable, and structured versions are commercial
- **Origin:** seed lead.
- **Problem in plain terms:** Premium increases and withdrawals are reshaping housing markets. The filings in which insurers justify rate changes are public state records, but they sit in a filing system as PDFs; the structured versions used by regulators, GAO and the Federal Reserve come from paid vendors.
- **Concrete example:** GAO's 2026 homeowners-insurance study obtained 12,999 rate filings (2020-2024) from a commercial ratings firm's platform and used a modelled premium dataset from a private climate-risk firm whose correlation with NAIC premium data was 0.66; the Chicago Fed's rate-change index is built from the same public filings via another vendor [SEARCH-RESULT ONLY for the Chicago Fed detail].
- **Who has acknowledged it:**
  - GAO-26-107867, "Homeowners Insurance: Premiums Generally Tracked Inflation but Rose More in Disaster-Prone Areas" (released 2026-03-30): average premium $2,235 to $2,829 from 2019 to 2024; real increases of 25 percent or more in some ZIP codes; residual-market share up from about 1.4 to about 2.5 percent (2019-2023); median rate-approval times of 331 days in Colorado and 305 in California; no recommendations. https://files.gao.gov/reports/GAO-26-107867/index.html [OPENED; first 100,000 characters read]
  - Treasury Federal Insurance Office release (January 2025): ZIP-level analysis of 2018-2022 data from more than 330 insurers; non-renewal rates about 80 percent higher in the riskiest ZIP codes; a subset of ZIP-level data published. https://home.treasury.gov/news/press-releases/jy2791 [OPENED]
  - I did not find a 2026 source stating that regulators or advocates lack filing data; that part of the seed is unverified.
- **Still unresolved as of late 2026?** Partly. Aggregate studies exist; open, filing-level structured data across states does not appear to (not exhaustively checked). The public federal ZIP-level data ends in 2022.
- **How professionals handle it today:** Paid datasets (S&P Global's product-filings dataset; A.M. Best); state-by-state lookups in the public filing portal; a few states publish their own tables.
- **Why it remains unresolved:** Fifty-one regulators; PDF filings with inconsistent exhibits; commercial incentive to sell the cleaned version; portal access controls.
- **Can software from an outsider help?** Partly. Document extraction from actuarial exhibits is a good fit for modern document AI, but access is the obstacle.
- **Public data and access:**
  - SERFF Filing Access, https://filingaccess.serff.com/sfa/home/CA [CHECKED: HTTP 403 to both a plain client and the fetch tool; terms of use NOT read; automated access may be prohibited]
  - Texas "Property & Casualty Rate Filings" open dataset (id ittv-5xew) with company, line, percent change, SERFF ID and dates. https://data.texas.gov [CHECKED: catalog entry updated 2026-12-18]
  - Oklahoma periodic homeowners rate-change PDFs. [SEARCH-RESULT ONLY]
  - Treasury ZIP-level XLSX (2018-2022). [link seen, NOT downloaded]
- **Existing solutions found (first pass):** S&P Global "SNL Insurance Product Filings" (paid, API and bulk) [SEARCH-RESULT ONLY]; A.M. Best (used by GAO); Chicago Fed index; Texas and Oklahoma state publications; academic and newsroom analyses (from memory).
- **Gap hypothesis:** The gap is an open, free, filing-level dataset that goes beyond the headline percent change (territory factors, model changes, justification text). It exists commercially, so the gap is "open and deeper", not "nothing exists".
- **Possible product angle:** Start with states that publish open data (Texas) and extract the rate-change story from filing documents for a handful of high-stress states, publishing an open dataset with provenance.
- **Who would use it:** State legislators' staff, consumer advocates, housing and climate reporters, academic economists, smaller state insurance departments.
- **News hook:** "What insurers told regulators when they raised your premium, in one open dataset."
- **Biggest kill risk:** Portal terms and bot blocking; commercial incumbents; fifty different document formats.
- **Scores (1-5):** impact 5 / gap 2 / recognition 4 / adoption 3 / sophistication 4 / feasibility 2.

### D09-08. Microcap "ramp-and-dump" schemes on U.S. exchanges
- **Origin:** own discovery (SEC and FINRA sources).
- **Problem in plain terms:** Tiny foreign-based companies listed on U.S. exchanges with very small public floats; nominee accounts controlled the float; victims recruited through social media and "investment clubs" were told when and at what price to buy; insiders sold into them.
- **Concrete example:** The SEC's trading-suspension list shows 12 suspensions in 2025 (all from late September on) and 5 in 2026, most recently 2026-12-14. Trade press reports the SEC fined Nasdaq $8 million, saying the exchange had rated 55 IPO applicants as high risk for volatile trading from January 2024 to December 2025 and approved them anyway; 51 began trading; Nasdaq did not admit wrongdoing.
- **Who has acknowledged it:**
  - SEC Cross-Border Task Force announcement (2025-09-05): targets pump-and-dump and ramp-and-dump manipulation and gatekeepers (auditors, underwriters). https://www.sec.gov/newsroom/press-releases/2025-113-sec-announces-formation-cross-border-task-force-combat-fraud [OPENED]
  - SEC trading suspensions list. https://www.sec.gov/enforcement-litigation/trading-suspensions [OPENED]
  - FINRA 2026 Annual Regulatory Oversight Report, Manipulative Trading section: schemes continued through 2024-2025 and now occur more often months after the IPO; red flags include nominee accounts, foreign omnibus accounts, account takeovers and investment-club texts. https://www.finra.org/rules-guidance/guidance/reports/2026-finra-annual-regulatory-oversight-report/manipulative-trading [OPENED]
  - Financial Advisor magazine on the Nasdaq settlement. https://www.fa-mag.com/news/nasdaq-ignored-pump-and-dump-risks-on-microcap-ipos--sec-says-89455.html?section=152 , 2026-12-04 [OPENED]
  - Bloomberg Law and The Star: 14 Asia-based companies suspended; only 13 microcap IPOs by mid-2026 versus almost 80 a year earlier. [SEARCH-RESULT ONLY]
- **Still unresolved as of late 2026?** Partly. The IPO pipeline has largely closed and Nasdaq gained discretion to refuse listings; but FINRA says schemes moved to already-listed issuers, and suspensions continue.
- **How professionals handle it today:** Broker-dealer surveillance and FINRA exams (non-public data); SEC suspensions after the fact; exchange listing review.
- **Why it remains unresolved:** Offshore actors and nominee structures; victims recruited in private chat groups; the decisive account-level data is not public.
- **Can software from an outsider help?** Partly. Public filings and price-volume data can rank listed issuers by structural exposure (tiny float, shared underwriter-auditor-law-firm networks, ownership concentration) and map gatekeeper networks retrospectively. It cannot see nominee accounts or chat groups.
- **Public data and access:**
  - SEC EDGAR submissions API (data.sec.gov). [CHECKED: JSON returned with a generic declared client]
  - EDGAR full-text search. [CHECKED: HTTP 403 to my client; may require a browser or a declared contact]
  - SEC suspensions list (HTML table, 1,351 items per the page). [CHECKED via fetch tool; direct client got 403]
  - Daily price and volume from free market-data sources (not checked).
- **Existing solutions found (first pass):** Nasdaq's internal risk scoring (exists, per the SEC order as reported); FINRA and broker surveillance; newspaper investigations. I could not search for public trackers or academic screens; unknown.
- **Gap hypothesis:** SPECULATION: no public, reproducible exposure score or gatekeeper-network map exists for listed microcaps.
- **Possible product angle:** Open "float-fragility" screen and gatekeeper graph from EDGAR registration statements, with a back-test against the SEC suspension list.
- **Who would use it:** Financial reporters, state securities examiners, retail-brokerage risk teams, academics.
- **News hook:** "The same handful of underwriters and auditors behind the listings the SEC later froze."
- **Biggest kill risk:** The problem is shrinking on its own; the audience inside public institutions is thin; naming gatekeepers demands careful sourcing.
- **Scores (1-5):** impact 3 / gap 3 (unchecked) / recognition 3 / adoption 3 / sophistication 4 / feasibility 4.

### D09-09. Corporate-ownership and real-estate transparency rules were rolled back
- **Origin:** seed lead.
- **Problem in plain terms:** The federal registry of who really owns U.S. companies now excludes all U.S. companies, and the rule requiring reports on non-financed residential real-estate transfers to legal entities was struck down.
- **Concrete example:** FinCEN's site states that a final rule effective 2026-08-14 made the domestic-company exemption permanent, and that a federal court in the Eastern District of Texas vacated the residential real-estate rule on 2026-03-19 (appeal pending; no filing required).
- **Who has acknowledged it:**
  - FinCEN beneficial-ownership page (updated 2026-08-11). https://www.fincen.gov/boi [OPENED]
  - FinCEN residential real-estate page. https://www.fincen.gov/rre [OPENED]
  - I did not open a GAO, FATF or advocacy source this session; the consequences for investigators are INFERENCE.
- **Still unresolved as of late 2026?** Yes (by design).
- **How professionals handle it today:** Subpoenas and bank records for law enforcement; state corporate registries, county deed records, leaks and commercial databases for journalists and researchers.
- **Why it remains unresolved:** Policy choice and litigation.
- **Can software from an outsider help?** Partly. Open entity resolution across state registries and county property records can surface anonymous-entity purchases, but the registry was never public anyway, bulk state and county data is patchy or paid, and established organizations already work this space.
- **Public data and access:** State business registries (mixed access and fees), county recorder and assessor data (fragmented) [NOT CHECKED this session].
- **Existing solutions found (first pass):** OpenCorporates, ICIJ Offshore Leaks, the Anti-Corruption Data Collective, FACT Coalition, commercial parcel-data vendors (from memory, not verified this session).
- **Gap hypothesis:** Weak. The barrier is data access and cost rather than missing software.
- **Possible product angle:** A single-metro open pipeline linking deed transfers to entity registrations to measure all-cash purchases by opaque entities, as a replicable template.
- **Who would use it:** Local investigative reporters, housing researchers, city attorneys.
- **News hook:** "After the federal rules fell, who is buying homes through anonymous companies in one city."
- **Biggest kill risk:** Incumbents and data costs; results are local, not national.
- **Scores (1-5):** impact 4 / gap 2 / recognition 3 / adoption 2 / sophistication 4 / feasibility 2.

### D09-10. The derivatives regulator is shrinking while the markets it oversees expand
- **Origin:** own discovery (Senate letter, public-radio reporting, inspector general coverage).
- **Problem in plain terms:** The CFTC has lost a fifth to a quarter of its staff and its enforcement output has collapsed while prediction markets and crypto derivatives grow and Congress considers giving it more to do.
- **Concrete example:** Warren's letter cites 58 enforcement actions in FY2024 against 11 in the twelve months after the change of administration. Public-radio reporting says staff were 21 percent below the ten-year average at end-2025, enforcement actions in 2025 were nearly 80 percent below the decade average, six prediction markets were approved in 2025, and GAO planned to start a review in December 2026. The inspector general named digital-asset regulation a top risk and urged priority on human capital.
- **Who has acknowledged it:**
  - Senate Banking minority press release and letter to GAO. https://www.banking.senate.gov/newsroom/minority/warren-calls-for-gao-investigation-into-deep-cftc-staffing-cuts , 2026-07-22 [OPENED]
  - NPR member-station story on the shrinking regulator, 2026-10-08, for example https://www.kuow.org/npr-news/2026-10-08/as-crypto-and-prediction-markets-expand-their-regulator-shrinks [SEARCH-RESULT ONLY]
  - CFTC inspector general management-challenges coverage (Yahoo Finance). [SEARCH-RESULT ONLY]
  - CRS R49266: one commissioner serving. [OPENED]
- **Still unresolved as of late 2026?** Yes; the CFTC says it is hiring about 100 staff by end-2026 [SEARCH-RESULT ONLY].
- **How professionals handle it today:** Exchanges self-police; states litigate over sports contracts; Congress writes bills.
- **Why it remains unresolved:** Budget, personnel policy and politics.
- **Can software from an outsider help?** No. This is a capacity and governance problem. Outside analysis (D09-03) can inform it but cannot substitute for it.
- **Public data and access:** CFTC enforcement press releases and annual reports; OPM workforce data [NOT CHECKED].
- **Existing solutions found (first pass):** Not applicable; enforcement-activity trackers by advocacy groups and law firms exist (from memory).
- **Gap hypothesis:** None for software.
- **Possible product angle:** None recommended on its own.
- **Who would use it:** Not applicable.
- **News hook:** Already covered nationally.
- **Biggest kill risk:** Not a software problem.
- **Scores (1-5):** impact 4 / gap 1 / recognition 4 / adoption 1 / sophistication 1 / feasibility 1.

---

## Leads checked and dropped

- **Proactive detection of investment-scam websites for state regulators:** government incumbent now exists (NASAA's EDWIN sweep, announced 2026-12-03; 45 jurisdictions). Kept only the narrower measurement angle as D09-06.
- **Polymarket wallet-flagging tool:** saturated (Polysights, Unusual Whales, Lookonchain, Bitquery, ACDC, Bloomberg, hobby projects). Kept only the calibration angle in D09-03.
- **Crypto ATM fraud:** real and growing (IC3 2025: 13,460 complaints, $389 million, of which $257 million from people 60 and over) but it is a legislative and retail-compliance problem; I found no outsider software wedge and could not search for incumbents. Dropped as not software-solvable on current evidence.
- **Elder fraud generally:** large (IC3 2025: $7.748 billion for 60+; NASAA elder reports up more than 483 percent since 2021) but the bottleneck is investigative capacity and bank intervention, not public software.
- **Check fraud, synthetic identity, payment-app fraud, AI voice-clone fraud:** not researched beyond the seed (search budget). From prior knowledge the decisive data sits inside banks and carriers and is not public; dropped as unverified and probably not feasible for an outsider.
- **Decline in SEC enforcement and what NASAA says states need:** NASAA's report asks policymakers for more resources for elder-exploitation work and notes a changing regulatory landscape, but does not state a tooling wish-list or discuss an SEC retreat. I could not verify FY2026 SEC enforcement figures (searches refused). Dropped as unverified.
- **A 50-state database of state securities enforcement orders:** plausible gap (NASAA publishes only aggregates) but I found no professional asking for it and could not search for incumbents. SPECULATION; not reported as a problem.
- **Data brokers:** California's registry is downloadable (about 930 lines in the current CSV, my check) and the state deletion platform is live per the regulator's site. Measurable, but from prior knowledge newsrooms and privacy groups already audit registries; not verified this session. Dropped as probably crowded.
- **Junk fees and dark patterns at scale:** not researched (search budget). No finding.
- **Scam advertising on large platforms:** could not open the key investigative source (fetch blocked) and platform ad archives are limited for U.S. commercial ads (from memory). Dropped as unverified.
- **Home-insurance non-renewal data:** federal ZIP-level data exists for 2018-2022 only; I found no fresher public source and could not search further. Folded into D09-07.

## Observations

1. **The ground moved in 2026.** Three seed assumptions were out of date: CFPB narratives are gone (August-September 2026), beneficial-ownership reporting for U.S. companies is permanently exempted (August 2026), and the real-estate reporting rule is vacated (March 2026). Any idea in this territory needs a live status check, ideally by loading the data, not by reading descriptions.
2. **Loading the data found the best lead.** The narrative removal and the responsiveness decline surfaced from API calls, not from searching. D09-01 and D09-02 are really one project and are the only candidates here that score well on adoption and feasibility at once.
3. **Government is building its own tools in the scam space** (EDWIN; FBI victim notification; Canadian regulators' site takedowns). Outsider detection tools risk redundancy; outsider measurement and accountability are less contested.
4. **Where the money is biggest, public data is thinnest.** Scam losses, check and payment fraud, nominee-account manipulation and insurance non-renewals all turn on data held by banks, brokers, insurers or agencies. The feasible projects are the ones where a public feed already exists (CFPB complaints, prediction-market tapes, EDGAR, regulator caution lists).
5. **Prediction markets are the most newsworthy and the most crowded.** A new entrant needs a methodological contribution, not another flagger.
6. **Retrenchment creates "restore what was removed" projects.** These have unusually clear users and news hooks but carry the risk that the remaining feed is removed too, and that others restore it first.
7. **Access friction is real even for public sites:** SEC pages, the insurance filing portal and one GAO listing returned 403 to automated clients; the CFPB API needed a browser-like client string.

## Sources consulted

Opened (fetch tool, or direct data request):
- https://www.gao.gov/products/gao-25-107088
- https://files.gao.gov/reports/GAO-26-109023/index.html
- https://files.gao.gov/reports/GAO-26-107867/index.html
- https://www.everycrsreport.com/reports/R49266.html
- https://www.federalregister.gov/api/v1/documents.json (query for Executive Order 14390) and https://www.federalregister.gov/api/v1/documents/2026-04826.json
- https://www.federalregister.gov/documents/full_text/text/2026/03/11/2026-04826.txt
- https://www.consumerfinance.gov/data-research/consumer-complaints/search/api/v1/ (multiple queries)
- https://files.consumerfinance.gov/ccdb/complaints.csv.zip (headers and first bytes only)
- https://www.consumerfinance.gov/data-research/consumer-complaints/
- https://cfpb.github.io/api/ccdb/release-notes.html
- https://www.consumerfinance.gov/about-us/newsroom/the-cfpb-to-cease-discretionary-publication-of-complaint-narratives-and-visualizations/
- https://www.consumerfinance.gov/foia-requests/foia-electronic-reading-room/ and https://www.consumerfinance.gov/foia-requests/foia-electronic-reading-room/cfpb-consumer-complaint-database-narratives-archive/
- https://www.consumerfinance.gov/data-research/research-reports/2025-consumer-response-annual-report/ (landing page)
- https://www.nclc.org/cfpb-hides-corporate-wrongdoing-from-public-view/ and an NCLC site listing page
- https://www.propublica.org/article/cfpb-consumer-complaint-database
- https://www.americanbanker.com/opinion/cfpbs-removal-of-customer-complaint-data-is-a-major-mistake
- https://huggingface.co/api/datasets (two listing queries)
- https://archive.org/wayback/available (one availability check for the CFPB bulk file)
- https://al-monitor.com/originals/2026/08/exclusive-more-150-polymarket-wallets-may-have-traded-military-secrets-research
- https://gizmodo.com/tracking-insider-trading-on-polymarket-is-turning-into-a-business-of-its-own-2000709286
- https://financefeeds.com/polymarket-insider-trading-34000-trades-flagged/
- https://www.banking.senate.gov/newsroom/minority/warren-calls-for-gao-investigation-into-deep-cftc-staffing-cuts
- https://gamma-api.polymarket.com/markets ; https://data-api.polymarket.com/v2/trades ; https://api.elections.kalshi.com/trade-api/v2/markets/trades
- https://www.nasaa.org/policy/enforcement/enforcement-statistics/
- https://www.nasaa.org/wp-content/uploads/2026/11/2026-NASAA-Enforcement-Report-FINAL.pdf
- https://www.nasaa.org/83327/state-securities-regulators-disrupt-suspicious-investment-websites/
- https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf
- https://dfpi.ca.gov/crypto-scams/
- https://www.icij.org/investigations/coin-laundry/questions-swirl-around-us-plans-for-record-15b-prince-group-crypto-seizure/
- https://www.forfeiture.gov/
- https://www.sec.gov/newsroom/press-releases/2025-113-sec-announces-formation-cross-border-task-force-combat-fraud
- https://www.sec.gov/enforcement-litigation/trading-suspensions
- https://www.finra.org/rules-guidance/guidance/reports/2026-finra-annual-regulatory-oversight-report and its /manipulative-trading section
- https://www.fa-mag.com/news/nasdaq-ignored-pump-and-dump-risks-on-microcap-ipos--sec-says-89455.html?section=152
- https://data.sec.gov/submissions/ (one test record)
- https://www.fincen.gov/boi ; https://www.fincen.gov/rre
- https://home.treasury.gov/news/press-releases/jy2791
- https://data.texas.gov/api/catalog/v1 (one catalog query)
- https://www.ftc.gov/news-events/data-visualizations/explore-data ; https://www.ftc.gov/policy/reports
- https://cppa.ca.gov/data_broker_registry/ and its registry.csv

Attempted but blocked or empty (no content used): S&P Global research page (403), SERFF Filing Access (403), Good Jobs First Violation Tracker user guide (403), a GAO listing page (403), a Reuters investigation (fetch refused), a guessed inspector-general URL (404), EDGAR full-text search (403).
