# K08: Independent verification of government AI: chatbot census and testing; AI found in contracts but missing from inventories

**Verdict: WOUNDED (confidence: medium-high).** The contract-versus-inventory half does not hold up as a product (thin, noisy purchase data; "missing" is unprovable; the most newsworthy slice is already covered), and continuous automated testing of government chatbots carries terms-of-use, cost and accusation problems while funded academic teams are already doing audits. What survives is a narrow wedge: a no-conversation census of public-facing U.S. government chatbots, with a first-screen disclosure audit and a cross-check against published AI inventories.

Research date: 2026-12-18. Labels: VERIFIED = source opened today; INFERENCE = reasoned from verified facts; SPECULATION = untested. [OPENED] / [SEARCH-RESULT ONLY] mark each source.

## 1. The idea as tested (and the surviving wedge)

As framed (from D14-01 and D14-02): (A) crawl government sites to build a chatbot census, then run a recurring regression harness that questions each bot and flags wrong answers; (B) match state and local purchasing records against a knowledge base of AI products and diff against each government's published AI inventory.

**Surviving wedge:** a recurring census of chatbots on roughly 17,000 .gov domains that (1) detects chat widgets by vendor fingerprint, (2) records the first screen without sending any message (does it say it is a bot or AI, is there a route to a human, disclaimers, languages), (3) tracks appearance and disappearance over time, and (4) checks each observed chatbot against the federal, state or city AI inventory where one exists. The inventory "diff" is done on chatbots that are directly observable on the public web, not on purchase records. Conversation testing is left to reporters and researchers, who get a sampling frame they do not have today.

## 2. Sweep for existing solutions

### (a) Government systems

| Name / URL | What it does | Last activity | Covers | Leaves open | Opened? |
|---|---|---|---|---|---|
| GSA Site Scanning, https://api.gsa.gov/technology/site-scanning/data/site-scanning-latest.csv | Daily scan of federal sites, 106 fields incl. third-party service domains | 2026-12-18 | Federal chatbot-widget fingerprints fall out of it in minutes (see section 4) | State, local, courts; no first-screen capture; nobody labels chatbots | OPENED (downloaded) |
| OMB 2025 federal AI inventory, https://github.com/ombegov/2025-Federal-Agency-AI-Use-Case-Inventory | 3,611 self-reported use cases | pushed 2026-05-14 | Federal self-report | Not validated against the web | OPENED |
| NYS AI Systems Inventory, https://data.ny.gov/d/fgvt-qr4i | State inventory, 5 columns | data updated 2025-12-30; still 19 rows today | NY self-report | Everything the reporting found missing | OPENED (API) |
| Connecticut inventory, https://data.ct.gov/d/8kut-uzcx | State inventory | 2025-12-08 | CT self-report | n/a | catalog entry OPENED |
| NY S10425 / A9253, https://www.nysenate.gov/legislation/bills/2025/S10425 | Would require police AI inventories | In committee | Nothing yet | Not enacted | OPENED |
| California SB 813 / AB 1405 and EO of 2026-09-18, https://www.gov.ca.gov/2026/09/18/governor-newsom-issues-executive-order-to-accelerate-independent-oversight-and-advance-the-creation-of-an-ai-kill-switch/ | Independent verification organizations and an AI-auditor registry | 2026-09-18 | Aimed at AI companies and frontier models | Says nothing about testing government chatbots | OPENED |

### (b) Commercial products

| Name | What it does | Covers | Leaves open | Opened? |
|---|---|---|---|---|
| Civic IQ, https://civiciq.com | Sales intelligence for vendors over 100K+ state, local and education agencies; blog on AI purchases in spending records | Has the raw spend signals | Built for sellers, no inventory diff, no oversight output | Home page OPENED via Internet Archive (2026-10-27); live site returned 403 |
| GovSpend, Deltek GovWin, Starbridge | Procurement intelligence | Same as above | Same; paid | SEARCH-RESULT ONLY |
| Pavilion GovAI Coalition Contract Hub, https://withpavilion.com/associations/gov-ai | AI contracts for government buyers | Buyer-side contract search | Not an oversight tool | 403, not opened |
| Chatbot QA tools sold to agencies and vendors | Private regression testing | Internal QA | Nothing public | NOT CHECKED |

### (c) Open-source projects

| Name | What it is | Last activity | Opened? |
|---|---|---|---|
| liip/SwissGovernmentChatbots | Hand list of Swiss government LLM chatbots, vendor-maintained | 2024-08 | OPENED |
| GSA/site-scanning-analysis (third-party-services report) | GSA's own tally of third-party services on federal sites | n/a | code-search hit only |
| GitHub searches for government chatbot audit/census/benchmark, state AI inventory, AI procurement tracker | Nothing relevant (demo chatbots only) | n/a | 16 searches, see log |

### (d) Academic projects

| Name / URL | What it does | Covers | Leaves open | Opened? |
|---|---|---|---|---|
| Ho, Martin, Perez, Rodolfa, "Evaluation as Due Process", Admin. L. Rev. 77:4 (Nov 2025), https://dho.stanford.edu/wp-content/uploads/ALR.pdf | Found unemployment-insurance chatbots in 25 states by targeted searches; audited them by hand in Aug 2024 and Jul 2025 with three questions; 14 of 25 gave a helpful answer to the simplest one; five states used generative AI | A partial census plus an audit, by the most credible lab in the field | One program, state level, manual, two snapshots | OPENED (PDF text) |
| "GovChat", ICML 2026 AI for Law workshop, https://icml.cc/virtual/2026/80664 | Catalogues generative-AI chatbot deployments at 53 federal agencies, 50 states, 77 local governments; 3,216 chat threads obtained by records requests | Staff use of chatbots | Not a census of public-facing bots | Abstract OPENED |
| Stanford HAI/RegLab issue brief, Nov 2026, https://hai.stanford.edu/assets/files/hai-reglab-issue-brief-blueprint-for-evaluating-ai-public-administration.pdf | Recommends third-party evaluation as a procurement condition and post-deployment monitoring | Policy demand | No tool | OPENED |
| UC Irvine-led project on evaluation protocols and tools for city chatbots, https://research.uci.edu/?p=35282 | Per search summary (June 2026): Southern California cities; public report, protocols and tools to be shared | Directly overlaps the testing half | Scope and dates unconfirmed | SEARCH-RESULT ONLY (403) |
| Duke "AI Audits and Access to Justice" practicum, https://scholarship.law.duke.edu/dclt/4 | Spring 2026 audit of a Nevada court self-help chatbot, in partnership with the court office | Audit with expert reviewers | One bot, by invitation | Abstract OPENED (OpenAlex) |
| Lurie et al., arXiv 2607.29540; Das et al., arXiv 2611.04153 | Triangulation and longitudinal analysis of federal inventories | Federal inventory validation | State and local | Abstracts OPENED |
| Escher et al., UPLBench, arXiv 2611.17622 | Benchmark of general chatbots giving legal advice, with attorney review | Method for legal ground truth | Not government-run bots | Abstract OPENED |
| Chen and Gasco-Hernandez (CTG UAlbany), 2026 | Interviews at 22 state agencies about chatbot results | Qualitative | No census or test | News release OPENED |

### (e) Independent developers and hobby projects

| Name | What it is | Opened? |
|---|---|---|
| joshgreenman1973/the-ai-city-preview | Draft essays on NYC's algorithm list (86 tools for 2025) and the NY state inventory | OPENED (one draft) |
| BetaNYC/ny-gov-web-registry | Registry of NY government web sources, pushed 2026-11-18 | repo metadata OPENED |
| No hobby census or tester of U.S. government chatbots found | | |

### (f) Nonprofits and journalism

| Name / URL | What it does | Last activity | Leaves open | Opened? |
|---|---|---|---|---|
| EPIC "Outsourced & Automated", https://epic.org/outsourced-automated/ | 621 state AI contracts (records requests in 27 states and D.C. plus contract databases), Airtable table | Sept 2023 | One-off; no inventory diff | OPENED via Internet Archive (2026-12-07); live 403 |
| EFF Atlas of Surveillance, https://www.atlasofsurveillance.org | Police technology by agency, compiled from procurement, news and records by 1,000+ volunteers | Live | Covers the law-enforcement slice (the Dataminr and facial-recognition type of finding); nothing on benefits or service AI | Home OPENED |
| Algorithm Tips (Northwestern), http://algorithmtips.org | Curated database of government algorithm leads for journalists, NSF-supported | Blog last post Aug 2022; db.algorithmtips.org did not connect | **Dead predecessor** of the "leads for reporters" idea | OPENED |
| New York Focus (2026-07-30) | Manual comparison of NY inventory with contract records | July 2026 | One state, by hand | OPENED via Internet Archive; live 403 |
| StateScoop "Chatbot snapshot" (2024-07-17), https://statescoop.com/government-ai-chatbots-state-local-websites-2024/ | Descriptive survey article of state and local website chatbots | 2024 | Not systematic, not maintained | OPENED |
| Route Fifty commentary (2026-03-18), https://www.route-fifty.com/artificial-intelligence/2026/03/i-tested-3-city-ai-chatbots-heres-what-they-actually-do/412202/ | Hand test of three city chatbots; two more could not be reached without an app | March 2026 | Three bots, once | OPENED |
| Code for America Government AI Landscape Assessment 2026 | State AI maturity ratings | April 2026 | No chatbot list, no validation | PDF OPENED |
| GovTech AI Tracker and inventory analysis | Policy tracker; reading of VT and CT inventories | 2024 | No validation | OPENED |
| Revolving Door Project tracker | News-based list of federal AI uses | 2026-08-18 | Federal, news clippings | OPENED |
| Beeck Center Digital Government Hub | 14 library results for "chatbot"; no census or tracker | Live | | OPENED |
| AI Incident Database | Incidents after the fact | Live | No testing | Site OPENED, government-chatbot entry SEARCH-RESULT ONLY |
| MuckRock | Records-request platform | | API returned 403 | NOT OPENED |

### (g) Non-U.S.

| Name / URL | What it does | Relevance | Opened? |
|---|---|---|---|
| Codint, "Chatbot bij gemeenten" (2026-12-07), https://codint.nl/onderzoek/chatbot-gemeenten/ | Checked home and contact pages of all 342 Dutch municipalities on one day: 37 (11%) had a chatbot; 20 of 37 (54%) were in the national Algorithm Register; 35 of 37 said on the first screen that it was a bot; 10 of 37 showed a route to a person. No conversations were held | **The wedge already done in the Netherlands**, as a small company's research note | OPENED (Dutch search) |
| Rudzitis and Weissmuller, PCP framework (2025), https://doi.org/10.31235/osf.io/me7pf_v1 | Benchmarked all deployed Dutch municipal chatbots with 26 prompts, n=326 interactions | Testing half done once, academically | Abstract OPENED |
| Dutch Algorithm Register, https://algoritmes.overheid.nl | 1,714 entries, full download | Register to diff against | OPENED |
| UK ATRS hub, https://www.gov.uk/algorithmic-transparency-records | 162 records | Register | OPENED |
| Chile GobLab repository, https://www.algoritmospublicos.cl | Public-algorithm repository | Register | OPENED |
| Hamburger Abendblatt (2026-03-20) | Newsroom tested two municipal chatbots | One-off journalism | SEARCH-RESULT ONLY (German search) |
| Open Data Institute study, 11 models, 22,000+ GOV.UK questions | Tests general models, not deployed bots | Method only | SEARCH-RESULT ONLY |
| Canada TAG tracker, https://tagtracker.ca | Page returned almost no content | | Not usable |

## 3. Why has nobody done this?

- **Census: it is easy and looked unimportant.** VERIFIED: a Dutch firm did a national version in a day. INFERENCE: the U.S. gap is neglect, not difficulty; that also means low defensibility.
- **Testing: ground truth needs lawyers, and results go stale.** VERIFIED: Stanford used program experts and three questions; Duke used a law practicum; UPLBench used attorney reviewers. An engineer alone cannot label an answer "legally wrong".
- **Testing: access is uneven.** VERIFIED: Route Fifty could not test two cities that require an app and one that was down; Stanford notes Nevada's bot vanished between audits; New York county benefit bots sit on phone lines.
- **Contracts diff: a dead predecessor and weak data.** VERIFIED: Algorithm Tips (leads for journalists, NSF-backed) stopped in 2022. VERIFIED: purchase records rarely name the AI product (section 4).
- **Someone credible is already on it.** VERIFIED: Stanford RegLab has an audit, a deployment catalogue and a November 2026 brief; a UC Irvine team announced city-chatbot evaluation tools (search result only).

## 4. Data reality (what was actually opened)

| Source | Status | Size / counts | Latest | Terms / limits |
|---|---|---|---|---|
| CISA dotgov-data current-full.csv | 200 | 1.46 MB; 17,277 domains (9,805 city, 3,069 county, 1,500 state, 1,179 special district, 1,169 federal executive) | commit 2026-12-18 | CC0 |
| GSA site-scanning-latest.csv | 200 | 42.5 MB; 29,760 rows; 11,154 with third-party list | scans 2026-12-16 to 12-18 | No key for bulk file; API DEMO_KEY header showed x-ratelimit-limit 10 |
| OMB 2025 inventory CSV | 200 | 3.1 MB; 3,611 rows | 2026-05-14 | Public repo |
| Texas DIR sales archive (Socrata w64c-ndf7) | 200 | 10,749,743 rows, FY2010-2025 | rows updated 2025-10-03 | Free API; contains named contact fields (not copied) |
| NY inventory (fgvt-qr4i) | 200 | 19 rows, 13 agencies | 2025-12-30 | Free API |
| Socrata catalogue search "artificial intelligence inventory" | 200 | 4 datasets nationwide (CT, NY, two federal DOT) | | |

**Small real-data tests (run today).**
1. Federal census from GSA's file: matching third-party domains against about 20 chat-vendor patterns found **34 distinct base domains at 19 agencies** loading chat-vendor code (for example Interior's own chat host on 396 scanned pages, a commercial chatbot script on 109 Job Corps sites, plus Salesforce, Genesys, Microsoft Bot Framework, Botpress, Voiceflow and Dialogflow endpoints). The OMB inventory has **229** entries mentioning chatbot, virtual assistant/agent or conversational. INFERENCE: the phenomenon is visible and matchable at federal level, but a widget is not proof of generative AI (many are live chat or scripted), so every match needs a first-screen check.
2. Texas purchases since FY2023, brand or vendor name match: Dataminr 6 lines, 5 customers, about $2.53M; Cellebrite 768 lines, 73 customers; Polimorphic 2 lines; **zero** for Copilot, OpenAI, ChatGPT, Palantir, Clearview, Flock, ShotSpotter, Draft One, Citibot, Veritone; "Otter" returned 3,466 lines that are phone cases, not the transcription product. INFERENCE: line items name the manufacturer or reseller, AI arrives bundled under ordinary software brands, and naive matching yields false positives. The diff would produce a handful of leads per state, mostly police technology.
3. Only two states publish an inventory as open data; others are PDFs or aggregate reports (New Mexico's is aggregate per the search summary). The states with good line-item purchase data and the states with a usable inventory barely overlap.

## 5. Legal, terms-of-use and ethical risks

- VERIFIED: California's state conditions of use prohibit using the system "for other than its intended purposes" and mention criminal prosecution (https://www.ca.gov/legal/conditions-of-use/, OPENED). INFERENCE: scripted bulk questioning of a state chatbot is arguably outside intended use; low-volume manual testing by reporters is routine, automated weekly regression is a grey zone.
- INFERENCE: each generative answer costs the agency money and may be logged as resident demand; bot-detection is likely; bypassing it is off the table.
- Accusation risk: "this bot gives unlawful advice" about a named government is a factual claim needing expert review. The contracts half is worse: "agency X bought product Y and did not report it" implies concealment when exemptions exist (VERIFIED: New York Focus reports agencies may ask for systems to be withheld).
- The wedge avoids these: page loads only, robots.txt honoured, statements limited to observable facts ("a chat widget from vendor V was present on date D; first screen said S; no matching inventory entry was found").
- Misuse: a public list of chatbot endpoints is a target list for prompt-injection hobbyists. Mitigation: publish pages, not API endpoints.
- No personal data is needed for the wedge.

## 6. Demand reality and first five users

Stated need (VERIFIED): Stanford's Daniel Ho (CalMatters, per scout notes) and the November 2026 brief call for independent third-party evaluation; the Route Fifty commentary asks cities to make chatbots testable by journalists, researchers and oversight bodies; the Stanford article says state chatbots "have received little to no independent evaluation". Nobody was found asking for a census as such, and no evidence that these groups would adopt an unaffiliated developer's tool (INFERENCE: Atlas of Surveillance shows reporters do use volunteer-built datasets).

First five plausible users (INFERENCE): (1) state and local technology reporters at Route Fifty, StateScoop, Government Technology; (2) Stanford RegLab researchers, as a sampling frame for the next audit; (3) the UC Irvine city-chatbot evaluation team; (4) New York State Comptroller AI-governance auditors; (5) Beeck Center Digital Benefits Network researchers. Today they find chatbots by targeted web searches and press releases.

## 7. Still unresolved in December 2026?

- VERIFIED: NY inventory unchanged at 19 rows; police-inventory bills in committee.
- VERIFIED (scout): MyCity was withdrawn 2026-02-04. VERIFIED: america.gov/chat responds (HTTP 200) and drew September 2026 coverage (Hacker News listings), so federal public chatbots are a live topic.
- VERIFIED: no body has a funded, dated plan for a census or outside testing of government chatbots; California's 2026 verification laws address AI companies.
- Moving target: UC Irvine's deliverables (unverified) and Stanford's continuing work could cover the testing side within a year.

## 8. Solo feasibility and cost

Wedge: headless-browser crawl of 17,277 domains (home plus contact page), vendor fingerprint library, first-screen capture, manual validation sample, monthly re-run. About 3 months to a credible first release at 10 to 15 hours a week; under $50 a month. Risks: lazy-loaded widgets, false positives from live chat, sites that refuse automated requests (recorded, not bypassed). The full conversation harness (per-vendor drivers, ground truth, legal review) is not realistic for one person without partners. The contracts diff is feasible to build but not to make accurate.

## 9. Recognition and strongest substantiable headline

Prior coverage: national for MyCity (The Markup, Ars Technica), NBC on Alaska, CalMatters on Cal Fire, multi-outlet for New York's inventory. Strongest honest headline for the wedge: "N of 17,000 U.S. government websites now greet residents with a chatbot; only X% say it is AI on the first screen and Y% appear in any public AI inventory." The Dutch equivalent (37 of 342; 54% registered) was a trade-level story. National pickup would need wrong-answer findings, which the wedge does not produce.

## 10. Verdict and reasoning

- **Contracts-versus-inventory half: fails.** No incumbent does exactly this, but the data test shows sparse, noisy signals; inventories exist as data in two states; exemptions make "missing" unprovable; outputs are insinuations needing records requests; Atlas of Surveillance and EPIC cover the best-documented slices; Algorithm Tips shows the "leads for journalists" model did not sustain.
- **Chatbot testing: wounded badly.** Terms-of-use grey zone, agency cost, legal ground truth beyond a solo engineer, and credible academic teams active.
- **Chatbot census: survives as a wedge.** Nothing maintained exists for the U.S.; data is lawful and public; no contract needed; facts are observable. Weaknesses: modest impact and low technical depth.

## 11. Re-scored rubric (the wedge)

- impact 3: a sampling frame and disclosure facts for a professional niche; indirect path to better decisions.
- gap 4: partial, one-off or foreign efforts; no maintained U.S. census found.
- recognition 3: trade press; national only with testing findings.
- adoption 3: usable without permission, but nobody has asked for it by name.
- sophistication 2: crawler, fingerprints, validation.
- feasibility 4: about 3 months, under $100 a month.

## 12. What was not checked

UC Irvine project page (403); MuckRock (403); Tech Inquiry (no connection); Pavilion and Civic IQ live pages (403); NYC terms of use (403); GovSpend, GovWin, Starbridge products; NCSC court-chatbot resources; NASCIO and GovAI Coalition libraries; New York Comptroller Open Book; Texas or other states' unpublished inventories; chatbot vendors' terms (two pages fetched, no relevant clause text extracted); EPIC's Airtable; the GovChat full paper; any state crawl (no state or local site was crawled, no chatbot was messaged).

## 13. Search log

- WebSearch (7 of 7, none refused): government chatbot census/tracker; state and local AI contracts database; state AI inventories compared; researchers tested state chatbots; GovChat Stanford catalogue; New York inventory update and legislation; map/tracker of public-facing chatbots with independent testing.
- Firecrawl (4 of 4): German "Behörden Chatbots Test falsche Antworten ..." (--country DE); Dutch "algoritmeregister onvolledig ontbrekende algoritmes gemeenten chatbots ..." (--country NL); AI purchases tracker from contract records; "we scanned government websites for AI chatbots".
- GitHub (16 searches, one over the cap): repositories: government chatbot audit; government chatbot census/tracker; state AI inventory government; AI procurement contracts tracker; government AI inventory state local; govchat logs; public sector chatbot benchmark; chatbot detection .gov crawl; algorithm register tracker; "AI inventory" state government; chatbot census crawler; org:ombegov inventory; federal AI use case inventory 2025. Code: "w64c-ndf7"; "fgvt-qr4i"; "third_party_service_domains" chatbot.
- Hacker News (3): government chatbot; government AI inventory; city chatbots evaluation Irvine.
- Scholarly: OpenAlex (6 searches), arXiv (7 queries, 4 abstracts), Semantic Scholar (1, HTTP 429), OpenReview (1).
- Other APIs: Socrata catalogue and Texas/NY/CT datasets; GSA Site Scanning; NSF awards (keyword search returned unrelated results); Federal Register (1 result, irrelevant); Internet Archive availability and CDX.
- Pages and files opened: about 45.
