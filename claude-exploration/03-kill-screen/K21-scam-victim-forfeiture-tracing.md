# K21: Tracing aid linking scam victims' crypto payments to federal forfeiture addresses

**Verdict: KILLED, high confidence.** In the two headline cases the link a victim needs either cannot exist on-chain (the 127,271 BTC case) or runs through custodial exchange accounts that only the government and the exchange can see (the $225M USDT case, where the FBI already runs its own address-matching intake form), and the generic "free victim trace report" job is already served.

Research date: 2026-12-18. Labels: VERIFIED = source opened today; INFERENCE = reasoned from verified facts; SPECULATION = guess. Sources are marked [OPENED] or [SEARCH-RESULT ONLY].

## 1. The idea as tested (and the surviving wedge, if any)

Tested: an open tool that extracts wallet addresses from public federal forfeiture filings, then takes a victim's transaction and produces a reproducible path report to those addresses (or an honest "no on-chain link found"), for victims' lawyers, helplines and reporters.

No wedge of the tracing idea survives. One residual observation, which is a different and much smaller product (an archive and deadline watch of crypto assets in forfeiture.gov notices), is described in section 10. It was not swept and is not scored.

## 2. Sweep for existing solutions

### (a) Government systems

| Name | URL | What it does | Last activity | Covers | Leaves open | Opened? |
|---|---|---|---|---|---|---|
| FBI IC3 case intake form for the $225M USDT seizure (Civil Action 25-cv-1907) | https://bt06182025.ic3.gov/ | A person enters the wallet address(es) they paid; the page says they "will be advised" if they are a victim, and identified victims are notified by FBI or DOJ on how to petition | Live 2026-12-18 (HTTP 200) | The core job for this case, using the government's non-public address list | Only this case; I did not submit anything, so response behaviour is untested | [OPENED] |
| DOJ press release, same case | https://www.justice.gov/opa/pr/united-states-files-civil-forfeiture-complaint-against-225m-funds-involved-cryptocurrency | States USSS and FBI traced funds and identified 400+ suspected victims; tells victims to file at IC3 with a case code | Updated 2025-07-30 | Government-led victim identification | - | [OPENED] |
| FBI Operation Level Up | fbi.gov page (403 to curl; read via Internet Archive snapshot 2026-11-30) | Proactive notification of crypto investment fraud victims: 8,103 notified as of December 2025, estimated savings $511.5M | Snapshot 2026-11-30 | Notification before or during the scam | Not a recovery or forfeiture-matching service | [OPENED via archive] |
| Threat Disruption Center (DHS/DOJ task force, TRM Labs as technology partner) | https://www.malwarebytes.com/blog/news/2026/11/us-launches-center-to-disrupt-scams-and-warn-victims-sooner | Triage of victim reports, freezing funds, takedowns; article states it is not a public-facing recovery service | Announced November 2026 | Government tracing capacity | No public lookup | [OPENED, secondary source] |
| DOJ MLARS victim compensation (remission and restoration) | https://www.justice.gov/criminal/criminal-mlars/victims | States more than $14B returned since 2000; remission petitions after forfeiture | Live | The legal route the court pointed victims to | Slow, discretionary | [OPENED] |
| DOJ OneCoin remission (administrator: Kroll) | https://www.justice.gov/opa/pr/justice-department-announces-compensation-process-onecoin-fraud-victims-funds-recovered | Petition form on a dedicated site; eligibility by purchase period, not by blockchain trace | April 2026 | Shows remission runs on documented loss | - | [OPENED] |
| forfeiture.gov notices and notice search | https://www.forfeiture.gov/ | Daily PDFs of pending notices per agency; a search tool exists | PDFs last modified 2026-12-18 | Raw data (see section 4) | Search tool not exercised (no form submissions); whether it searches by wallet address NOT CHECKED | [OPENED] |
| Executive Order 14390 sec. 3, Victims Restoration Program | Federal Register API: one document matches the phrase (the order itself, 2026-03-11) | Asked the Attorney General for a recommendation within 90 days | No later document found | - | No evidence the program exists | [OPENED via API]; two web searches found no announcement |
| California DFPI Crypto Scam Tracker | https://dfpi.ca.gov/crypto-scams/ | Complaint-based list of scam sites | Live (HTTP 200) | Scam identification | No tracing | [OPENED] |

### (b) Commercial products

| Name | URL | What it does | Covers | Opened? |
|---|---|---|---|---|
| TraceBrief | https://tracebrief.io | Victim-facing fund-movement report from a transaction ID: free check, EUR 49 PDF, 10 chains including Ethereum, Tron and Bitcoin, up to 6 hops, licensed Arkham labels, "not legal advice" wording | Most of the generic "plain trace report for a victim" job; no forfeiture matching seen | [OPENED] |
| MetaSleuth (BlockSec) | https://metasleuth.io/ | Fund-flow tracing platform with a free start | Generic tracing | [OPENED: home page only] |
| Chainabuse (TRM Labs) | https://www.chainabuse.com/ | Public scam-address reporting database | Reporting, not tracing | [OPENED: home page only] |
| Chainalysis, TRM Labs, Elliptic | elliptic.co article below | Attribution data and tracing used by agencies and law firms; Elliptic published the provenance of the seized bitcoin on the day of the announcement | The attribution layer an outsider lacks | Elliptic [OPENED]; others from memory, NOT CHECKED |
| Arkham, Breadcrumbs | intel.arkm.com, breadcrumbs.app | Tracing and labels | - | Refused (403); NOT CHECKED |

### (c) Open-source projects

| Name | URL | Notes | Opened? |
|---|---|---|---|
| GraphSense (dashboard, lib, public TagPacks) | github.com/graphsense | Maintained (pushed 2026-12-18); general analytics; code search for "seized" in the TagPacks repo returned 0 | [SEARCH-RESULT ONLY] |
| RustyTaintChain | github.com/TaintChain/RustyTaintChain | FIFO taint tracking for Bitcoin, last push 2021 | [SEARCH-RESULT ONLY] |
| tracebrief-solana | github.com/tracebrief/tracebrief-solana | MIT, Solana module of TraceBrief, September to October 2026 | [OPENED: README] |
| Digital-Defenders-Group/225m-usdt-forfeiture-docket | github.com/Digital-Defenders-Group/225m-usdt-forfeiture-docket | Full public docket of the $225M case as PDFs, text, search site and an MCP server; 151 entries, 262 documents, to 2026-11-04 | [OPENED: README, DOCKET.md] |

GitHub repository searches for forfeiture address lists, seized-address datasets, forfeiture.gov scrapers and victim tracing tools returned 0 to 1 results each (section 13).

### (d) Academic work

| Item | Source | Notes |
|---|---|---|
| "How Do Crypto Flows Finance Slavery? The Economics of Pig Butchering" (2024) | Crossref, doi 10.2139/ssrn.4742235 | Traces scam flows at scale [SEARCH-RESULT ONLY] |
| "Tracing commingled funds in professional money laundering: A methodological approach" (2026) | Crossref, doi 10.12972/jdfr.2026.3.1.1 | [SEARCH-RESULT ONLY] |
| "Putting Victims First: Reforming Federal Asset Forfeiture to Fulfill Its Original Intent" (2025) | Crossref, doi 10.2139/ssrn.5650311 | Policy critique [SEARCH-RESULT ONLY] |
| arXiv "pig butchering" (4 papers, 2024 to 2025) | arXiv API | Lifecycle and victim studies, none a victim-to-forfeiture tool [SEARCH-RESULT ONLY] |

OpenAlex and Semantic Scholar refused (rate limits), so the academic sweep is thin.

### (e) Independent developers

| Name | URL | Notes | Opened? |
|---|---|---|---|
| usdt-token-group-g-trace | github.com/angelalara1219/usdt-token-group-g-trace | One person's trace of one seized address from the $225M complaint using public explorer data, pushed 2026-12-07 | [OPENED: README] |
| The Coin Dryer (Substack) | cannabiccino.substack.com | Independent analysis of the $225M docket and remission framework, July 2026 | [OPENED] |

### (f) Nonprofits and journalism

| Name | URL | Notes | Opened? |
|---|---|---|---|
| Digital Defenders Group | https://digitaldefendersgroup.com/ and 225millionusdtforfeiture.com | Describes itself as a U.S. nonprofit that aggregates victim claims, does forensic tracing, packages "litigation-ready" briefs and retains counsel to intervene in forfeiture proceedings; publishes the docket site (as of 2026-11-22) and a March 2026 critique of LIFO tracing | [OPENED] |
| Intelligence for Good | https://www.intelligenceforgood.org/ | Nonprofit; volunteers trained in crypto tracing turn reports into intelligence for exchanges and law enforcement | [OPENED: home page] |
| Operation Shamrock | https://operationshamrock.org/ | Education and advocacy; founder told ICIJ the group will push legislation | [OPENED: home page; ICIJ] |
| ICIJ "The Coin Laundry" | https://www.icij.org/investigations/coin-laundry/questions-swirl-around-us-plans-for-record-15b-prince-group-crypto-seizure/ | 2026-03-18 reporting on rejected claims | [OPENED] |
| AARP Fraud Watch, state attorney-general units | - | NOT CHECKED | - |

### (g) Non-U.S. analogues

| Name | Source | Notes | Opened? |
|---|---|---|---|
| UK High Court process for the 61,000 BTC case | https://news.cnyes.com/news/id/6350445 (Chinese, 2026-02-24, citing Caixin) | Victims register and prove they were investors in the underlying scheme under the Proceeds of Crime Act s. 281; more than 11,300 of 128,409 victims had applied; registration deadline 22 May 2026. Proof is documentary, not a blockchain trace | [OPENED] |
| Hong Kong Police Scameter | https://cyberdefender.hk/en-us/scameter/ | Public scam-indicator lookup; wallet coverage not confirmed from the page text | [OPENED, partly] |
| Australia Scamwatch | scamwatch.gov.au | Refused (403) | NOT CHECKED |

Two Chinese-language searches (section 13) surfaced only news about the UK case and the Prince Group dispute, no victim tracing tool. Singapore: NOT CHECKED.

## 3. Why has nobody done this?

1. **The on-chain link does not exist for the largest case.** VERIFIED (Elliptic, 2025-10-14, https://www.elliptic.co/blog/15-billion-us-seizure-reveals-prince-groups-connection-to-iran-china-bitcoin-mining-theft [OPENED]): the indictment lists 25 addresses; the coins are those taken from the LuBian mining operation in December 2020 and stayed dormant until mid-2024. INFERENCE: a victim who paid a scammer after 2020 cannot have an on-chain path into those coins, and earlier payments would have had to pass through the mining and laundering structure the indictment describes.
2. **The court has already said what counts.** VERIFIED (CryptoSlate text syndicated at https://cryptonews.net/news/legal/33523286/, 2026-10-01 [OPENED]): on 2026-09-25 the E.D.N.Y. judge rejected nine alleged victims' claims for lack of standing because none plausibly connected their funds to the seized bitcoin; one relied on an investigator's belief with no supporting facts. Per a law-firm summary on JD Supra dated 2026-12-04 (read through a page summariser, so treat details with care): reconsideration was denied on 2026-11-11 where a claimant's trace reached an exchange and not the seized bitcoin; two appeals were noticed; 26 late-claim or extension motions were granted.
3. **In the stablecoin case the path runs through custodial accounts.** VERIFIED (verified complaint, https://www.justice.gov/usao-dc/media/1403996/dl?inline, 1.45 MB PDF [OPENED]): OKX contacted law enforcement about 144 accounts; investigators identified about 434 suspected victims, 93 initial deposit addresses and 22 OKX accounts receiving victim funds, traced with a last-in-first-out method, then through 35 further intermediary addresses to the seized addresses. INFERENCE: the hop inside an exchange is visible only in the exchange's records, so an outsider's trace ends at an exchange deposit address, which is exactly what the court found insufficient.
4. **Remission does not turn on a wallet trace.** VERIFIED (same CryptoSlate text): the judge pointed victims to remission under 28 CFR 9.8, which requires a documented loss directly caused by the underlying or a related offense, with pro rata sharing.
5. **The people with claims are already represented.** VERIFIED (DDG docket copy [OPENED]): the $225M case has claimant groups of 118 and 147 (the court calls the second "Claimants 119-266"), each with counsel; on 2026-08-07 the court stayed the case after the government, the corporate claimant and both victim groups reported an agreement in principle.
6. **Recovery-scam resemblance.** VERIFIED (IC3 2025 report, https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf, 3.4 MB [OPENED]): recovery scams drew 10,516 complaints and $1.4B in losses, with an increase in impersonation of officials and recovery firms.

Dead predecessors: none found. The pattern is that tools exist for generic tracing and none claims to prove a link to seized assets.

## 4. Data reality (what I actually opened)

| Source | Result |
|---|---|
| forfeiture.gov home | HTTP 200, 7.7 KB. robots.txt returns 403 (storage "AccessDenied"), so no robots file is served |
| forfeiture.gov/pdf/USSS/OfficialNotification.pdf | 200, 57,858 bytes, 4 pages, last modified 2026-12-18 |
| forfeiture.gov/pdf/FBI/OfficialNotification.pdf | 200, 134,792 bytes, 24 pages, same date |
| forfeiture.gov/pdf/USAO/OfficialNotification.pdf | 200, 3,270,567 bytes, 1,757 pages, same date |
| $225M verified complaint (justice.gov) | 200, PDF; 12 distinct full Ethereum addresses in extracted text; the 93 deposit addresses and the exchange accounts are not listed in full |
| CourtListener | REST search 401 without a token; docket HTML 403 to curl. Access limitation: free account token needed |
| Justia docket page, CryptoSlate | 403 (bot challenge). Not worked around |
| Ethereum public node (publicnode) | `eth_call` works without a key; historical `eth_getLogs` refused (403). Historical logs need a keyed provider |
| TronGrid public API | TRC-20 transfer history works without a key at low volume |

Counts from today's notices (my script, regex on extracted text): USSS, 3 crypto-related lines, 2 full addresses; FBI, 39 crypto-related lines, 2 full Tron addresses, 16 masked addresses plus 2 "ending in" references; USAO, 68 crypto-related lines, 20 full addresses, 60 masked strings (some may be bank accounts). INFERENCE: most wallet addresses in forfeiture.gov notices are masked, notices are a rolling current list with no archive, and full addresses live mainly in court complaints behind PACER. Notices name private account holders, which is personal data.

Small real-data tests:
- Ethereum: the largest address in the $225M complaint returns `isBlackListed = true` on the USDT contract and a current `balanceOf` of 0 (block 26,661,440, 2026-12-18). A hobbyist's repository reports 1,679 inbound transfers to it, about 84.5M of 149M USDT arriving directly from addresses it identifies by explorer labels as exchange hot wallets [OPENED: README; not independently reproduced].
- Tron: three seized addresses printed in full in today's USSS and FBI notices received 25, 151 and 301 inbound USDT transfers from 16, 42 and 55 distinct senders, totalling about 11.24M, 0.96M and 1.31M USDT (2023-12 to 2026-04), while the notices list about 480,326, 8,582 and 8,504 USDT seized. The phenomenon (many payers into a seized address) is visible from public data. Whether any sender is a victim, a laundering wallet or an exchange cannot be told without attribution data.

## 5. Legal, terms-of-use and ethical risks

- A victim-facing "enter your transaction" site from an unaffiliated developer looks like the recovery scams the FBI warns about, and could be cloned by scammers. VERIFIED basis: IC3 figures above.
- False hope: a path "toward" seized funds has no legal effect unless it reaches the seized asset (court order above), and the government opposed victim claims in both cases (ICIJ quotes a government filing arguing victims' transfers were voluntary).
- Unauthorized practice of law risk if the output suggests filing a claim; 18 U.S.C. 983(h) allows a civil fine for frivolous claims (stated on forfeiture.gov).
- Personal data: notices and dockets name private individuals; victims' transaction data is sensitive.
- Accusation risk: labelling an intermediate address as "scam-linked" without attribution data is an unsubstantiated claim about whoever controls it.
- Terms: government documents are public; commercial label sets (Arkham, explorer labels) are licensed or restricted.

## 6. Demand reality and first five users

Named demand: victims' attorneys quoted by ICIJ (Daniel Thornburgh, Marc Fitapelli) say the government gives no viable path and that more information about the seizure would help; one travelled to Cambodia and called linking his clients to the seized funds "impossible". What they ask for is disclosure, a court-appointed custodian and legislation, not a tracing tool. A law-firm article says transaction hashes and transfer paths are the evidence that matters, which those firms already obtain from forensic experts.

First five plausible users: (1) counsel for the two victim groups in the $225M case, (2) counsel in the E.D.N.Y. case, (3) Digital Defenders Group, (4) Intelligence for Good volunteers, (5) reporters on the ICIJ project. INFERENCE: groups 1 to 3 already have tracing and are in settlement or appeal; none has said they would rely on an unaffiliated developer's output, and a court filing needs an expert declaration, not a web report.

## 7. Still unresolved in December 2026?

- 127,271 BTC case: pending; responses due 2026-12-18 and a government reply due 2027-01-15 per the JD Supra summary; no remission process announced (web search, 2026-12-18).
- $225M case: stayed since 2026-08-07 pending settlement; one pro se claimant still litigating (docket to 2026-11-04).
- Victims Restoration Program: no announcement found; the Federal Register holds only the order.
- Legislation directing seized crypto to victims: one web search found no bill. NOT exhaustively checked on congress.gov.
- The policy problem (victims rarely recover) is unresolved. The technical sub-problem this idea addresses is not what blocks them.

## 8. Solo feasibility and cost

Buildable: address extraction from PDFs, public-chain graph walking and a report generator are about 4 to 6 months part-time, under $100 a month (keyed RPC or explorer plans). Main risks: no lawful free attribution data for exchange and service addresses; masked addresses; Bitcoin and Tron scale; liability handling. Feasibility is not the reason to stop; usefulness is.

## 9. Recognition and the strongest substantiable headline

Prior coverage is heavy (ICIJ, CNBC, Bloomberg Law, CryptoSlate). A tool launch would add little. The strongest finding supportable with public data is descriptive: "In one day's federal forfeiture notices, most seized wallet addresses are masked; three printed in full received about $13.5M from 113 sender addresses while about $0.5M was seized." That is a records story with a heavy caveat (senders are not shown to be victims), suited to trade press at best.

## 10. Verdict and reasoning

KILLED. Rules met:
- **Depends on confidential information.** The victim-to-seized-address link in the $225M case passes through exchange accounts; in the bitcoin case it does not exist on-chain. The court requires the trace to reach the seized asset.
- **The responsible body already does the matching** for the flagship stablecoin case (IC3 address intake form, direct notification) and runs proactive notification at scale.
- **Existing tools cover the generic remainder** (TraceBrief, MetaSleuth, nonprofit and commercial forensics).
- **No identified professional would change behaviour**; represented claimants are settling or appealing on legal grounds.
- Residual legal and harm risk is high for a victim-facing product.

Residual observation, not a surviving wedge: forfeiture.gov notices are ephemeral, carry 60-day-style deadlines (today's files show deadlines in January and February 2027) and include crypto seizures whose addresses received funds from many senders. An archive with deadline alerts could be a small public-records project. It is a collector, most addresses are masked, the official search tool was not tested, and no demand evidence was found.

## 11. Re-scored rubric

| Dimension | Score | Reason |
|---|---|---|
| Impact | 2 | The tool cannot produce the link that courts or remission require |
| Gap | 2 | Government matching for the main case; generic victim trace reports exist; thin remainder |
| Recognition | 2 | Problem is well covered; the tool has no strong finding |
| Adoption | 2 | Target users have counsel and experts; no stated need for this output |
| Sophistication | 3 | Solid graph and data engineering, no defensible novelty without attribution data |
| Feasibility | 3 | About 4 to 6 months, low cost, but ongoing label and liability burden |

## 12. What was not checked

PACER and CourtListener dockets directly (token or fee needed); the E.D.N.Y. order itself (read through secondary sources); CryptoSlate, Justia, FBI.gov, Arkham, Breadcrumbs and Scamwatch pages (refused); the forfeiture.gov search tool and the IC3 intake form's behaviour (no form submissions); congress.gov bill search; AARP, state attorney-general units, Singapore and Australia schemes; Chainalysis and TRM victim-facing offerings; academic literature beyond Crossref and arXiv titles; whether the Attorney General delivered the EO 14390 recommendation; reproduction of the hobbyist's inflow breakdown.

## 13. Search log

- **WebSearch (7 used, 0 refused):** Prince Group 127,271 bitcoin forfeiture victims claims ruling December 2026 | "Victims Restoration Program" Attorney General recommendation Executive Order 14390 | (extended) Prince Group seized bitcoin victims remission petition DOJ November/December 2026 Victims Restoration Program announced | free tool for scam victims to check whether stolen crypto reached addresses seized or frozen by DOJ | bill Congress 2026 seized cryptocurrency returned to scam victims fund | Justice Department "Victims Restoration Program" established OR launched 2026 | free blockchain tracing report for crypto scam victims nonprofit volunteer investigators.
- **Firecrawl (4):** "127,271 Bitcoin" Kovner order victims claims standing | "225,364,961 USDT" verified complaint OKX accounts victims traced | 钱志敏 6万枚比特币 受害人 赔偿方案 英国高等法院 登记 索赔 2026 (CN) | 太子集团 陈志 12.7万枚比特币 受害者 索赔 追踪 链上 证明 美国司法部 2026 (CN).
- **GitHub (15):** repositories: pig butchering crypto tracing; forfeiture crypto addresses; seized cryptocurrency addresses government; scam victim fund tracing blockchain; forfeiture.gov; crypto fund flow tracing open source; taint tracking bitcoin FIFO; usdt blacklist tracker; crypto tracing fund flow stars:>50; graphsense; LuBian bitcoin; scam victim crypto trace report. Code: the Token Group G address; "forfeiture.gov" OfficialNotification; seized in graphsense-tagpacks.
- **Hacker News (4):** pig butchering tracing; crypto scam victims seized forfeiture; Prince Group bitcoin; crypto recovery scam tracing tool.
- **Scholarly:** OpenAlex, 4 queries, all refused (shared daily budget exhausted); Semantic Scholar, 3 queries, refused (429); Crossref, 3 queries; arXiv, 2 queries.
- **Other APIs:** Federal Register (2 queries); CourtListener search (401); Internet Archive availability (1); public Ethereum node (2 calls ok, 1 refused); TronGrid (3 addresses).
- **Pages opened:** about 38 (listed in the tables above).
