# K08 second opinion: census of public-facing chatbots on U.S. government websites

**Verdict: NARROWER (confidence: medium).** No maintained U.S. census exists and none was found in progress, so the wedge is not killed. But the "census of 17,000 .gov domains" framing overclaims coverage, the expected headline is weak, and nobody has asked for it. What stands is a small, legally anchored first-screen survey (Texas first), run as a 6-to-10-week pilot with a stop rule, not a six-month flagship.

Research date: 2026-12-18. Labels: VERIFIED = opened today (URL given); INFERENCE = reasoned from verified facts; SPECULATION = untested. "SEARCH-RESULT ONLY" = seen in a search result, page not opened.

## 1. New existing or in-progress solutions (not in the first analyst's notes)

| Name / URL | Category | What it does | Last activity | Covers | Leaves open | Opened? |
|---|---|---|---|---|---|---|
| Texas HB 149 (TRAIGA), Bus. & Com. Code 552.051, https://capitol.texas.gov/tlodocs/89R/billtext/html/HB00149F.htm ; AG page https://www.texasattorneygeneral.gov/consumer-protection/file-consumer-complaint/consumer-ai-rights | Government | A governmental agency offering an AI system that interacts with consumers must disclose this "before or at the time of interaction", even if obvious; clear, conspicuous, plain language; a hyperlink is allowed. AG has exclusive enforcement through an online complaint mechanism; civil penalties from $10,000 | In effect 2026-01-01 | A legal benchmark for exactly the first-screen check; "governmental entity" is defined to include units of political subdivisions | Enforcement is complaint-driven; no proactive survey found | VERIFIED (enrolled text and AG page) |
| Texas SB 1964 (enrolled), https://capitol.texas.gov/tlodocs/89R/billtext/html/SB01964F.htm | Government | State agencies report AI systems to the Department of Information Resources; state agencies with public-facing AI must disclose interaction, unless a reasonable person would know | Text says effective 2025-09-01; signature not checked | An official inventory channel in Texas | Publication of that inventory not checked | VERIFIED (text) |
| California SB 896, committee analysis https://sjud.senate.ca.gov/sites/sjud.senate.ca.gov/files/sb_896_dodd_sjud_analysis.pdf | Government | State agencies using generative AI to communicate with a person must identify the AI clearly and give instructions for reaching a person | Chaptered 2024 (SEARCH-RESULT ONLY) | Second legal benchmark | State agencies only; final statute text not opened (three sites returned 403) | Analysis VERIFIED |
| HTTP Archive technology reports, https://cdn.httparchive.org/v1/technologies?category=Live%20chat | Open data | Monthly crawl of millions of sites; a "Live chat" category of about 95 products; latest data 2026-11-01 | Live | Generic chat-vendor detection is already a public commodity | The list has no Citibot, Polimorphic, Bot Framework, Amazon Connect, Dialogflow or Watson; no first screen; no AI versus live-chat distinction; per-site .gov rows not opened (cloud account needed) | VERIFIED (API) |
| Krüger, "AI Deployment Patterns in German Municipal Services: A Data Descriptor Paper on Public Sector Chatbot Adoption", https://doi.org/10.2139/ssrn.5466652 | Academic, non-U.S. | Per search snippet, maps AI chatbot implementations across 191 German municipal bodies | 2025-09-10 | A second foreign national mapping, by one academic | U.S.; method not read | Crossref record VERIFIED; abstract SEARCH-RESULT ONLY |
| Ayuntamiento Fácil, "Ayuntamientos con inteligencia artificial: 30 casos", https://ayuntamientofacil.com/ayuntamientos-con-inteligencia-artificial/ | Commercial, non-U.S. | Vendor-published list of 30 Spanish municipal assistants with amounts and sources | 2026 | Hand list as content marketing | No first-screen audit | SEARCH-RESULT ONLY (excerpt) |
| UC Irvine-led city-chatbot project, https://research.uci.edu/?p=35282 | Academic, in progress | Per search summary: $30,000 Social Science Research Council grant, June 2026 to May 2027, three "Policy Innovation Days", public report, evaluation protocols and tools; examples Santa Clarita and Riverside | 2026 | Evaluation method for city chatbots in one region | Not a census | SEARCH-RESULT ONLY (page 403 today; no archive copy) |
| Granicus "State of Digital Government 2026"; CivicPulse/CivicPlus spring 2026 survey of 1,083 county and municipal officials; NACo "Key AI Issues Facing US Counties" (Aug 2026) | Commercial, associations | Survey-based AI adoption figures | 2026 | How associations and vendors already answer "how common is this" | Self-report; no site-level list | SEARCH-RESULT ONLY |

Also checked: GovChat (https://icml.cc/virtual/2026/80664, abstract page VERIFIED today) concerns officials' own use of chatbots; it is not a list of resident-facing bots. Nothing relevant in 14 GitHub searches, Zenodo, Hugging Face datasets, Harvard Dataverse, or GSA's public issue trackers ("chatbot" in the site-scanning and dotgov-data repositories: 0 issues).

INFERENCE: the two closest foreign analogues (Netherlands, Spain) were produced by small vendors as marketing research, and the German one by a single academic. The barrier to a one-off U.S. version is days, not months.

## 2. What is already public about the headline finding

The first analyst's headline: "N of 17,000 U.S. government websites greet residents with a chatbot; only X% say it is AI on the first screen and Y% appear in any public AI inventory."

Already public:
- VERIFIED: Stanford's 25-state unemployment-insurance audit states that "Nearly every chatbot identified itself" as a chatbot or virtual agent (https://dho.stanford.edu/wp-content/uploads/ALR.pdf, p. 870).
- VERIFIED: the Dutch study found 35 of 37 municipal chatbots say on the first screen that they are a bot; only 8 name AI and 10 show a route to a person (https://codint.nl/onderzoek/chatbot-gemeenten/). It was prompted by a regulator guideline published 2026-11-30.
- Survey-based adoption rates and one-at-a-time launch stories (VERIFIED example: StateScoop, 2026-10-09, https://statescoop.com/georgia-launches-chatbot-to-help-residents-navigate-state-services/).

Not found in English, German, French or Spanish searches: any U.S. count of government sites with chatbots, any first-screen audit, or any check of Texas agencies against 552.051.

INFERENCE: the "only X% disclose" line will probably be dull. Both prior measurements put "says it is a bot" near 90% or above. The variance sits in "names AI" and "shows a route to a human", and only Texas and California give those a legal meaning.

Small real-data test (run today; scripts in the working folder, one robots.txt read and one homepage read per domain, plain client, no messages sent). VERIFIED from the CISA registry (https://github.com/cisagov/dotgov-data): Texas has 780 .gov domains (506 city, 154 county, 39 state). Sample: all 39 state domains plus 180 random city and county domains (219).
- 107 (49%) returned a homepage; 50 (23%) returned 403; 56 (26%) did not connect on either the bare or www host; 3 disallowed by robots.txt; 3 other.
- Of the 107 readable homepages, 5 carried a recognisable chatbot-vendor string in static HTML (about 5%); 6 more only contained a generic word such as "chatbot".
- INFERENCE: among sites that answer at all, roughly three in ten refuse a plain automated client. A survey that honours refusals is a survey of the accessible part, not a census. Static-HTML prevalence of about 5% is a lower bound (widgets loaded by tag managers are missed). A headless browser was not tested.

## 3. Demand, for and against

**(a) Done by hand in 2025 or 2026.** VERIFIED: Stanford RegLab located bots through web searches of state sites (August 2024, July 2025; published November 2025). VERIFIED: the Route Fifty commentator tested three city bots in March 2026 and could not reach three others. VERIFIED: Codint checked 342 Dutch municipalities on 2026-12-04. SEARCH-RESULT ONLY: UC Irvine team (2026 to 2027), Krüger (2025).

**(b) Explicit requests.** None found for a census or list. The Route Fifty piece asks cities to keep their bots reachable on the open web so journalists, researchers and oversight bodies can test them (VERIFIED, https://www.route-fifty.com/artificial-intelligence/2026/03/i-tested-3-city-ai-chatbots-heres-what-they-actually-do/412202/). That is a request for access, not for a directory. Two targeted searches and the GSA issue trackers returned no request.

**(c) Signs users have enough.** INFERENCE: each research team builds a scoped list in hours and needs it once. Associations and vendors rely on surveys. Trade reporters work from press releases. Texas enforcement runs on consumer complaints. None of these groups depends on a recurring feed.

**(d) Precedents.** VERIFIED: WebAIM Million, an annual scan of one million homepages, is live (https://webaim.org/projects/million/) and Hacker News lists editions from 2020 to 2026; INFERENCE: it is institution-backed. VERIFIED: one individual published repeated analyses of federal .gov domains (2014 and 2015 editions seen, https://ben.balter.com/2015/05/11/third-analysis-of-federal-executive-dotgovs/); INFERENCE: the series was not continued. First analyst, VERIFIED: Algorithm Tips stopped in 2022. INFERENCE: recurring web surveys that last have an institution behind them; solo ones end as one-offs.

**First five users (INFERENCE).**
1. StateScoop, state and local AI reporter: context figures for launch stories. Needs a methods page, dated screenshots, a hand-checked error rate.
2. Stanford RegLab, researchers extending the state chatbot audit: a sampling frame. Needs capture dates and measured precision and recall.
3. UC Irvine-led project team: comparison data for a report expected around May 2027. Needs coverage of city sites that are not on .gov.
4. A Texas statehouse or technology reporter (for example at the Texas Tribune): first-year check of 552.051. Needs legal review of wording and each government's response.
5. Texas Department of Information Resources AI staff, or Beeck Center Digital Benefits Network researchers: a view of what is deployed. Needs a correction channel and stable identifiers.

## 4. Timing and durability

- VERIFIED: 552.051 took effect 2026-01-01; its first anniversary falls in two weeks. INFERENCE (constitutional calendar, not opened): the Texas Legislature's regular session opens in January 2027, so a Texas release in the first half of 2027 is timely.
- VERIFIED: the December 2025 executive order on state AI laws says its preemption proposal shall not cover "State government procurement and use of AI" (https://www.federalregister.gov/documents/2025/12/16/2025-23092/ensuring-a-national-policy-framework-for-artificial-intelligence). INFERENCE: the Texas and California duties are less exposed to federal preemption.
- Redundancy risk: no official body has announced a census. INFERENCE: a vendor, a trade outlet or an academic team could publish a one-off within weeks. Statewide assistants (Georgia; California per a Bloomberg Government headline, SEARCH-RESULT ONLY) may reduce the number of separate agency bots.
- Upstream: the CISA registry is public and stable. Site access is the fragile part (23% refusals in the sample).

## 5. Risks to the developer

- **Implied accusation.** In Texas, "no AI disclosure seen" reads as an alleged violation with penalties from $10,000. Whether a widget is an "AI system" cannot be determined from outside, and the law allows disclosure by hyperlink. Reduce: publish observations only, state "not a legal determination", classify each widget as scripted, live chat, generative or unknown, send each government its record before release, keep a public correction log.
- **Access and terms.** Honour robots.txt and refusals; identify the client; one visit per site per run. SPECULATION: opening a widget may start a vendor session that the agency pays for or counts; check vendor documentation and read the page without opening the widget where possible.
- **Political sensitivity.** VERIFIED: the federal america.gov chatbot drew politically charged coverage in September 2026 (Hacker News listings). Keep federal rows factual.
- **Misuse.** Publish page addresses, not chat endpoints.
- **Misreading.** .gov covers only part of local government; say so on every chart.

## 6. Pre-mortem

1. **Dull finding, no pickup (45%).** Most bots say they are bots; one trade article, then silence. Early signal: the pilot shows more than 90% with a visible AI notice, or fewer than about 40 bots in Texas.
2. **Coverage and accuracy erode (30%).** Refusals, lazily loaded widgets and confusion between live chat and AI make the list untrustworthy. Early signal: hand-checked precision under 90%, or refusals above one third.
3. **Scooped or unused (20%).** A vendor, newsroom or university publishes a one-off; the recurring feed has no readers. Early signal: neither of two would-be users asks for a second run.
4. Other (5%).

## 7. Verdict, the version that stands, scores

**NARROWER.** The first analyst's wedge holds on the gap but was generous on impact, adoption and the word "census".

**Version that stands:** a first-screen survey with a legal benchmark. Scope: all 780 Texas .gov domains (state, city, county) against 552.051; California state-agency sites against SB 896; federal sites as a by-product of GSA's scan file. Output: one open dataset with dated screenshots, a classification of each widget, a methods note with measured error, and each government's response. The national .gov sweep is published only as an unvalidated sampling frame. Repeat only if a named user asks. Stop rule after a two-week Texas pilot (see pre-mortem 1).

| Criterion | Score | Reason |
|---|---|---|
| impact | 2 | Small compliance nudge and a convenience for a few researchers; no path to decisions on safety or money |
| gap | 4 | Nothing in the U.S. records government chatbot first screens; partial pieces exist; the gap is cheap for others to close |
| recognition | 3 | Trade or Texas press if the pilot finds real non-disclosure; none if not |
| adoption | 2 | Usable without permission, but nobody requested it and natural users build their own lists |
| sophistication | 2 | Crawler, fingerprints, manual validation |
| feasibility | 5 | About 2,000 domains; under three months; under $50 a month |

## 8. What was not checked

Final statute text of California SB 896 (leginfo, public.law and LegiScan returned 403); whether SB 1964 was signed and whether the Texas AI inventory is public; the Texas AG complaint portal's start date (a Cloud Security Alliance note says 2026-09-01, SEARCH-RESULT ONLY); UC Irvine page (403), NASCIO (403), OpenReview API (403); the Krüger paper's method; Dutch press pickup of the Codint study; HTTP Archive per-site .gov rows; headless-browser behaviour; vendor billing on widget open; other states with government-chatbot disclosure duties; the number of local governments not on .gov; foundation grant databases; conference programmes; job ads. OpenAlex and Semantic Scholar refused requests (rate limits); the Internet Archive was partly offline. No chatbot was opened or messaged.

## 9. Search log

- WebSearch (9 of 9; one extended): crawl-based chatbot prevalence studies; UC Irvine project; BuiltWith/Wappalyzer/HTTP Archive .gov chat data; laws requiring government chatbot disclosure; SB 896 text; TRAIGA 552.051 compliance reviews; "state of" local-government chatbot reports; database/census/map of public-facing government chatbots (extended); "no comprehensive list" statements.
- Firecrawl (5 of 5): German (Krüger dataset, --country DE); French (recensement chatbots collectivités, --country FR); Spanish (chatbots ayuntamientos, --country ES); "we scanned government websites for chatbots"; association and nonprofit trackers.
- GitHub (14): repository searches for gov chatbot detectors, scans, fingerprints, trackers, disclosure audits, Dutch and German terms, municipal datasets; issue searches in GSA and CISA repositories.
- Other APIs: Hacker News (about 12 queries), Crossref (6), arXiv (4, no results returned), NSF awards (3, noisy), Federal Register (2), Zenodo, Hugging Face, Harvard Dataverse, Wikipedia, HTTP Archive, Internet Archive availability.
- Pages and files opened: about 20, including two Texas bills, the Texas AG page, the SB 896 analysis, the Stanford article, the Codint study, the CISA registry and the executive order.
- Data test: 219 Texas .gov homepages, static HTML only (results and scripts in the working folder, not in the repository).
