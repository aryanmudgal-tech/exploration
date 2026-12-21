# K08 deep dive: government chatbot census, narrowed to a Texas AI-notice and first-screen survey

Analysis date: 2026-12-21. No chatbot was messaged, no widget was opened, nobody was contacted, and no local government is named here.

> **Summary.** The "census of chatbots on 17,000 .gov domains" did not hold up under two reviews and a replication. What stands is a single-state data release: find every Texas state and local government website that shows the public an automated chat assistant, record what the first screen says without sending a message, and collect every "AI System Facts" notice, the standard public notice Texas law has required since 2025 wherever a government runs public-facing AI. The state's IT department published the notice form in April 2026 and says notices need not be submitted to it; no public list of them was found. A check made today found a home-page link labelled "AI Notice" on 2 of 35 Texas government home pages that load web-chat vendor code; that is a count of where a link was seen in static HTML, not a finding about any government's compliance.
>
> **Verdict: worth a 48-hour test first.** If the test passes, this is a 6-to-8-week data release (about 80 to 100 hours) with an optional quarterly refresh. It is not a project that fills months of evenings, and it will not demonstrate hard engineering.
>
> **Scores:** impact 2, gap 4, recognition 3, adoption 3, sophistication 2, feasibility 5.
>
> **Fact-check, 2026-12-21 (independent pass; details in the "Fact-check log" at the end).** The legal, legislative and data-file claims were re-opened and hold. Five things changed. (1) Of the two home-page "AI Notice" links, one leads to a notice that describes a search-summary feature and does not mention a chat assistant, so only 1 of the 35 pages was seen linking a notice that describes its chat assistant. (2) One of the four pages cited as example notices is a statement that the agency does not use public-facing AI, not a completed notice; four completed notices were nonetheless opened today, because a further state-agency notice was confirmed. (3) The "open source: nothing" entry was wrong: a public repository describes a compliance product for Texas municipalities with a scanner that looks for AI on a city's public website. It is not a public list, and whether it is in use was not checked, but per its README the scanning half has already been built by someone working in Texas municipal IT. (4) Host counts were off by one or two (30 or 31 hosts, not 32; the site-map finding is one host, not two). (5) "Nobody" and "the one place" wording has been reduced to what the searches support. The verdict and the scores are unchanged; the headline example is weaker than first written, and the gap is better described as "no public list found" than "nobody does this".

**Labels.** V-T = opened or computed by the author on 2026-12-21. V-R = replication analyst, 2026-12-18. V-2 = second reviewer, 2026-12-18. V-1 = first reviewer, 2026-12-18. V-S = discovery scout, 2026-12-18. FC = re-opened or recomputed by the independent fact-check on 2026-12-21 (URL in the source list or the Fact-check log). INF = inference. SPEC = speculation.

**Sources (cited as [S#]).**
- [S1] Texas SB 1964, enrolled: https://capitol.texas.gov/tlodocs/89R/billtext/html/SB01964F.htm ; history: https://capitol.texas.gov/BillLookup/History.aspx?LegSess=89R&Bill=SB1964
- [S2] Texas HB 149 (TRAIGA), enrolled: https://capitol.texas.gov/tlodocs/89R/billtext/html/HB00149F.htm
- [S3] DIR, AI Templates and Resources: https://dir.texas.gov/ai-templates-and-resources
- [S4] DIR, AI System Facts template: https://dir.texas.gov/resource-library-item/ai-system-facts
- [S5] DIR, notice for its own chatbot: https://dir.texas.gov/resource-library-item/ai-notice
- [S6] Texas.gov notice (for its "AI Summary Search" feature): https://www.texas.gov/ai-notice ; Texas Regulatory Efficiency Office notice: https://efficiency.texas.gov/ai-notice ; Texas Workforce Commission notice for its chatbot: https://www.twc.texas.gov/agency/ai-system-facts-larry ; Texas Commission on the Arts "AI Notice" page, which states that the agency does not currently deploy or use public-facing AI and is therefore not a completed notice: https://www.arts.texas.gov/ai-notice/
- [S7] Industry Insider Texas, 2026-07-17: https://insider.govtech.com/texas/news/dir-chatbot-notice-offers-look-at-ai-disclosure-expectations
- [S8] Texas HB 585 (90R), introduced: https://capitol.texas.gov/tlodocs/90R/billtext/html/HB00585I.htm
- [S9] Texas HB 605 (90R), introduced: https://capitol.texas.gov/tlodocs/90R/billtext/html/HB00605I.htm
- [S10] Texas Legislative Council, dates of interest: https://tlc.texas.gov/docs/legref/Dates-of-Interest.pdf
- [S11] Texas Attorney General, Consumer AI Rights: https://www.texasattorneygeneral.gov/consumer-protection/file-consumer-complaint/consumer-ai-rights
- [S12] CISA .gov registry: https://raw.githubusercontent.com/cisagov/dotgov-data/main/current-full.csv
- [S13] GSA Site Scanning file: https://api.gsa.gov/technology/site-scanning/data/site-scanning-latest.csv ; documentation: https://github.com/GSA/site-scanning-documentation
- [S15] Census Bureau, 2022 Government Units Listing: https://www2.census.gov/programs-surveys/gus/datasets/2022/govt_units_2022.ZIP
- [S16] Texas State Library, agencies list: https://www.tsl.texas.gov/apps/lrs/agencies/index.html
- [S17] Codint, Dutch municipal chatbot study: https://codint.nl/onderzoek/chatbot-gemeenten/
- [S18] Stanford RegLab, "Evaluation as Due Process": https://dho.stanford.edu/wp-content/uploads/ALR.pdf ; issue brief: https://hai.stanford.edu/assets/files/hai-reglab-issue-brief-blueprint-for-evaluating-ai-public-administration.pdf
- [S19] Route Fifty commentary, 2026-03-18: https://www.route-fifty.com/artificial-intelligence/2026/03/i-tested-3-city-ai-chatbots-heres-what-they-actually-do/412202/
- [S20] Governing, 2026-08-03: https://www.governing.com/artificial-intelligence/the-first-step-to-governing-ai-finding-it
- [S21] NYCPA news item on a TIGTA audit, 2026-06-24: https://nysscpa.org/news/7290825-irs-chatbots-under-scrutiny-after-audit-finds-accuracy-and-oversight-concerns-2026-06-24
- [S22] California SB 896, chaptered text (archive copy of 2026-08-08): http://web.archive.org/web/20260808020233/https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202320240SB896
- [S23] Executive order of December 2025: https://www.federalregister.gov/documents/2025/12/16/2025-23092/ensuring-a-national-policy-framework-for-artificial-intelligence
- [S24] HTTP Archive technology list: https://cdn.httparchive.org/v1/technologies?category=Live%20chat
- [S25] Risk Meridian, Texas public-sector AI compliance product: https://riskmeridian.com/solutions/government
- [S26] UC Irvine announcement: https://research.uci.edu/?p=35282
- [S27] Socrata catalogue search: https://api.us.socrata.com/api/catalog/v1?domains=data.texas.gov&q=artificial%20intelligence&only=datasets
- [S28] Replication package: `05-validation/K08-government-chatbot-census/README.md`
- [S29] Public repository describing a compliance product for Texas municipalities (README opened 2026-12-21 by the fact-check): https://github.com/leaveitok/traiga-auditor

## 1. The problem

Governments put chat assistants on their websites. No public list was found of which U.S. governments do, what the assistant says before the first message (that it is automated, that it is AI, how to reach a person), or whether a required public notice exists [V-1, V-2; FC searches 2026-12-21, see Fact-check log].

Texas is the one state found in these reviews with a standard notice form that applies to both state agencies and local governments; other states' duties were not surveyed [V-2 lists this as not checked]. Since 2025-09-01, Government Code 2054.711 has required each state agency and local government "deploying or using an artificial intelligence system that is public-facing" (or one that is a controlling factor in a consequential decision) to "include a standardized notice on all related applications, Internet websites, and public computer systems", on a form developed by the Department of Information Resources (DIR) [S1, V-T, FC]. DIR's form, "AI System Facts", was last updated 2026-04-23 [S4, V-T, FC]; another agency's notice page says DIR published the template on that date [S6, FC], so notices on the form have existed for about eight months, not since September 2025. DIR's page says: "Standardized notices do not need to be submitted to DIR for review" [S3, V-T, FC]. The notices are therefore scattered across individual websites, and no public list of them was found.

**Dated example (V-T, computed 2026-12-21; recomputed by FC from the author's saved result files).** The author re-requested, once each, the 38 Texas government home pages on which a static pass on 2026-12-18 had seen web-chat vendor code or an AI-notice link. 36 returned HTML and 2 refused the robots.txt request. 35 embedded web-chat vendor code (30 distinct hosts, or 31 if www and non-www names are counted separately; the earlier figure of 32 matches the count across all 36 returned pages, one of which has no vendor code; 29 pages from vendors that market an AI chatbot). 2 of the 35 had a home-page link labelled "AI Notice". One of those two notices describes a search-summary feature and does not mention a chat assistant [S6, FC], so 1 of the 35 pages was seen linking a notice that describes its chat assistant. For 3 more pages (three registered domains that resolve to one state-agency host) the site map listed an "AI System Facts" page that the static home page did not link; that page exists and describes the agency's chatbot [S6, FC]. For the 25 city and county pages, neither check found a notice; a site map was readable for only 9 of them. This is not a finding that any government lacks a notice: one can sit inside the chat window, on another page or in a PDF, under a different link label, or in a footer added by script, and whether a widget is an "AI system" under the statute cannot be decided from outside.

## 2. Evidence

- **Texas Legislature.** SB 1964 was signed 2025-06-20 and took effect 2025-09-01 [S1 history, V-T, FC]. HB 149 (Business and Commerce Code 552.051, effective 2026-01-01) requires a governmental agency to disclose AI interaction "before or at the time of interaction", even if obvious; a hyperlink is allowed [S2, V-T, FC].
- **Texas DIR.** Published the form and a completed example for its own chatbot; says notices need not be submitted to it [S3, S5, V-T, FC].
- **Pending Texas bills, filed 2026-11-09.** HB 585 would require each state agency to publish an "Artificial Intelligence Impact Statement" linked from its home page [S8, V-T]. HB 605 would create a department to "monitor and assess state agency compliance" and keep a public registry of state-agency AI systems, stating the registry "does not replace" the 2054.711 notice [S9, V-T, FC]. Both would take effect 2027-09-01 if enacted and cover state agencies only; their transition sections set later first deadlines (initial impact statements by 2028-09-01 under HB 585, the initial registry by 2029-03-01 under HB 605) [S8, S9, FC]. The session opens 2027-01-12 [S10, V-T, FC].
- **Inspector general.** A Treasury Inspector General for Tax Administration audit, as summarized on 2026-06-24, found the IRS had set no performance measures for its chat applications; the same summary reports an IRS official saying the chat programme serves millions of taxpayers a year [S21, V-T and FC for the summary; the audit itself was not opened].
- **Researchers.** Stanford RegLab found unemployment-insurance chatbots in 25 states by targeted web searches and wrote that "Nearly every chatbot identified itself" as a chatbot or virtual agent, without giving a count [S18, V-R, V-2, FC]. Its November 2026 brief recommends independent evaluation and announces no census [S18, V-R, FC].
- **Practitioners and journalists.** A Route Fifty commentator tested three city bots and could not reach three others [S19, V-1, FC]. Reporting republished by Governing said chatbots used by "at least seven" New York county social-services departments were absent from the state AI inventory [S20, V-S, FC]. Industry Insider Texas covered DIR's own notice as a preview, for technology vendors, of the information government customers may seek [S7, V-T, FC].
- **Non-U.S.** Codint checked all 342 Dutch municipalities on 2026-12-04: 37 had a chatbot; 35 of 37 said so on the first screen, 8 named AI, 10 showed a route to a person [S17, V-R, FC]. The page was re-stamped "updated 21 December 2026"; the findings are unchanged [V-T, FC].

Nobody was found asking for a census or an index of notices [V-2; the author's searches, V-T; three further web searches by FC]. Absence in a few searches is weak evidence: requests made in meetings, email or records requests would not appear.

## 3. Existing workflow

1. A government buys a chat product and embeds the vendor's script. In Texas, if the product is an AI system under the statute, it should also complete the DIR form and post it; notices are not submitted to DIR [S3, V-T, FC]. (Separately, local governments must review heightened-scrutiny systems and give that review to DIR on request [S1, FC]; this does not cover ordinary chat assistants.)
2. DIR collects an inventory of each state agency's AI systems [S1, V-T, FC]. A catalogue search for "artificial intelligence" on the Texas open data portal returned zero datasets [S27, V-T, FC; a control query on the same portal returned results].
3. The Attorney General runs a complaint page; under 2054.709 the Attorney General reviews reports and complaints and decides whether to act [S1, S11, V-T, FC].
4. Researchers build a list by hand for one program or region, use it once and move on [S18, V-R].
5. Reporters work from launch announcements; associations and vendors rely on surveys of officials [V-2].

## 4. The bottleneck

The slow step is establishing, site by site, what a chat element is and where its notice lives.

- A plain page fetch finds vendor code but not meaning. In the replication's national sample, 13 of 20 hits were a text-message prompt, not a chatbot; none of the 20 showed first-screen wording in HTML [S28, V-R].
- A plain fetch misses widgets loaded by scripts: it saw 20 of 27 widgets that GSA's rendered scan saw (74%, interval 55 to 87%) [S28, V-R].
- A notice has no fixed location. Today's check found notices linked from a footer [S5, S6, V-T, FC], listed in a site map but not linked from the static home page (one state agency; the notice page was opened) [S6, V-T, FC], and, per a search-engine excerpt for one state agency, referred to inside the chat window [search excerpt only, seen by the author and by FC; the chat window was not opened, so this is not verified].
- Access is uneven. In the Texas pass of 2026-12-18, 45 of 699 domains (6.4%) refused or excluded a polite client, 83 did not respond and 27 returned other errors [V-T, recomputed; FC recount from the saved results file]. Two pages that answered on 2026-12-18 refused today [V-T, FC recount]. A default client fared worse: 23% of 219 Texas domains returned 403 [V-2].

## 5. Proposed product

**First public version (Texas only).** A static site and a downloadable dataset with three tables.

1. *Assistants observed.* One row per government website where an automated chat assistant was seen: date, page address, widget class (automated assistant, staff live chat, text-message prompt, unknown), vendor family, and first-screen facts recorded without sending a message (says bot, says AI, shows a route to a person, links a notice), with a dated screenshot.
2. *Notices found.* Every "AI System Facts" notice on a Texas government site, for chat or any other system, transcribed into the DIR form's fields: base model, developer, description, use of government data, training on inputs, data sharing, testing, human oversight, retention, feedback, security [S5, V-T]. Link, capture date, archived copy.
3. *Coverage.* Every site in the frame with its outcome: read, refused, no site.

A methods note gives the notice search procedure and hand-checked error rates. A correction log records each government's response.

**After six months.** Two more quarterly snapshots showing notices and assistants that appeared or disappeared; Texas cities and counties not on .gov; optionally California state-agency sites against Government Code 11549.66, which requires a prominent generative-AI disclaimer and information on reaching a human employee [S22, V-T]; the national .gov static sweep released only as an unvalidated sampling frame [V-2].

**Deliberately not done.** No message to any bot. No accuracy testing. No legal conclusion; the wording is "not found by this procedure on this date". No "AI" label unless the government, its notice or the vendor says so. No comparison with AI inventories: the federal one has no website field and the replication found the claim unsupportable [S28, V-R]. No chat endpoints published. No phone, text-message or app-only assistants.

## 6. Target users

- **DIR artificial intelligence and innovation staff.** DIR developed the form, and SB 1964 assigns it an educational outreach programme (2054.704) [S1, S3, V-T, FC]. Use: see uptake, target outreach. INF; their interest was not verified.
- **Public Sector Artificial Intelligence Systems Advisory Board** (created by 2054.705 to assist state agencies, including to "obtain and disseminate information" on AI systems) [S1, V-T, FC]. Use: a view of what is deployed. INF. Whether the board has been seated was not checked.
- **Legislative staff working on HB 585 and HB 605** [S8, S9, V-T]. Use: evidence on how the existing notice duty is working. INF.
- **Texas technology and statehouse reporters**, starting with the trade outlet that covered DIR's notice [S7, V-T]. Use: a session-timed story.
- **Texas Municipal League and Texas Association of Counties staff; city and county IT directors.** Use: peer examples of completed notices. INF; their interest was not verified.
- **Researchers** at Stanford RegLab and the UC Irvine-led city-chatbot project. Use: a dated sampling frame with error rates [V-2]. The UC Irvine page still returns 403 [S26, V-T, FC]; its content is known here only from an aggregator copy [V-R].

## 7. Available data

| Dataset | Size, format, freshness | Terms and limits | Verified |
|---|---|---|---|
| CISA .gov registry [S12] | 17,294 rows today (17,277 on 12-18); CSV; daily | CC0-1.0 per the repository licence field [V-1, FC]. Domains, not governments | V-T, FC: Texas has 780 domains of all types, of which 506 city, 154 county, 39 state (699) |
| Texas State Library agency list [S16] | Web page; 138 agency sites extracted by an earlier run | Public page | V-T: page live; extraction not re-done |
| Census 2022 Government Units Listing [S15] | 11.5 MB zip, XLSX; 2022 | Public; web addresses are four years old | V-T, FC: Texas has 254 counties and 1,223 active municipalities; a web address is listed for 167 and 710 |
| DIR form and example notices [S4, S5, S6] | Web pages, PDF, DOCX | Public. The first request for the form page was answered 429; a single retry after a pause succeeded | V-T, FC |
| Texas home pages | 699 domains requested 2026-12-18 by an earlier, interrupted run using the replication's polite fetcher; 544 returned HTML | robots.txt obeyed; refusals recorded | V-T: detection re-run on the saved pages; 38 pages re-requested today. FC recounted the saved result files and did not re-request the pages |
| GSA Site Scanning [S13] | 42.5 MB CSV; daily; 29,760 rows on 12-18, 29,762 today | Federal sites only; by-product, not needed for Texas | V-R; file refreshed 2026-12-21 [V-T, FC] |

**Texas static pass (V-T, recomputed from the 2026-12-18 pages).** Of 544 home pages, 31 embed web-chat vendor code (5.7%, interval 4.0 to 8.0%), on 27 distinct hosts (28 if www and non-www names are counted separately); 26 from vendors that market an AI chatbot; 26 carry a text-message prompt; 36 mention chat wording with no known vendor signature. Of 114 state-agency home pages, 7 embed web-chat vendor code. These are lower bounds on vendor code, not counts of chatbots. FC recomputed these figures from the saved result files and they match.

**Coverage limit (INF from V-T, FC).** The .gov registry can cover at most 41% of Texas municipalities and 61% of counties by count (506 of 1,223 and 154 of 254; fewer in practice, because some governments hold several domains). The Census listing extends the frame; its addresses are stale.

## 8. Competitive analysis

| Actor | Covers | Leaves open |
|---|---|---|
| Texas DIR [S3, V-T, FC] | Form, example, rules | Notices need not be submitted; no public list found |
| Texas Attorney General [S11, V-T, FC] | Complaint page | No proactive survey found |
| HB 605, HB 585 [S8, S9, V-T, FC] | Proposed registry and home-page statement | Not enacted (both "Filed", 2026-11-09); state agencies only; effective September 2027 at the earliest, with first statements due 2028-09-01 and the first registry 2029-03-01 |
| Risk Meridian [S25, V-T, FC] | Paid compliance tool with a notice generator | Internal tool; no public index seen on the page (INF) |
| A municipal compliance product described in a public repository [S29, FC] | Per its README: a governance platform for municipalities with an "external scanner" that finds AI on a city's public website and produces evidence under HB 149; documentation dated July 2026, last push 2026-08-26, no stars | A per-customer tool, not a public list; whether it is in use was not checked. Per its README, the scanning half is already built by someone working in Texas municipal IT |
| GSA Site Scanning [S13, V-R] | Third-party services on federal home pages | No chat label; no state or local sites. The federal slice is a short script, not a project |
| HTTP Archive [S24, V-R] | Generic chat-vendor detection | No first screen; misses government vendors |
| Stanford RegLab [S18, V-R, FC] | 25-state manual audit of one programme | No list; no notices. Publications page (https://reglab.stanford.edu/publications/) shows no census [V-T, FC] |
| UC Irvine-led project [S26, V-R via an aggregator copy] | Evaluation protocols for city chatbots | Not a census |
| Codint [S17, V-R] | The same method, Netherlands, one day | U.S.; one-off; a vendor's research note |
| German data paper (Krüger); Spanish vendor list [V-2, search results only] | Foreign mappings | U.S. |
| StateScoop 2024 snapshot; Route Fifty test [V-1] | Descriptive one-offs | Not systematic |
| Granicus, CivicPulse, NACo surveys [V-2, search results only] | Self-reported adoption | No site-level facts |
| Open source [V-1, V-2, V-T, FC] | No public census, notice list or first-screen dataset found in 34 GitHub searches across three reviews plus 13 by FC. Corrections: a code search for the exact phrase "AI System Facts" returns 26 files, none seen to concern Texas notices (0 when "texas" or "2054.711" is added); and one adjacent repository exists [S29, row above] | A small Swiss list of government LLM chatbots also exists (https://github.com/liip/SwissGovernmentChatbots, FC); nothing equivalent for the U.S. was found |

Changes since 2026-12-18 (V-T): no new U.S. census, audit or notice list was found (four web searches, two Firecrawl searches, four GitHub searches, Hacker News); both Texas bills still show "Filed" [FC]. The fact-check added three web searches, one Firecrawl search, 13 GitHub searches, five Hacker News queries and four OpenAlex or Crossref queries: no public list or census was found, but the adjacent repository [S29] was, which earlier searches had missed.

## 9. Differentiation

Different in one respect: it assembles public documents that a statute requires and for which no public compilation was found, and pairs them with dated observations of the pages they relate to. The Dutch precedent shows the method was workable once, with hand checks (31 municipalities checked by hand; 3 chatbots found only by hand on sites that blocked the browser) [S17, FC]; it had a voluntary register to compare against, while Texas has a mandatory notice. The reframing also answers the second reviewer's main worry. "Does the bot say it is a bot" was 35 of 37 (95%) in the Dutch measurement and "nearly every" in Stanford's, which gives no figure, and would be dull [V-2, FC]; the variation is expected to be in the notice (INF; the 48-hour test is what would show it).

Why others have not done it (INF): DIR does not require submission; the Attorney General acts on complaints; researchers need a list once; vendors sell compliance privately.

What stops them next month: nothing. A compliance vendor, a Texas newsroom or a university could produce a one-off in days [V-2, INF]; at least one municipal compliance product already describes a website scanner [S29, FC]. The only durable assets are a published error rate, the correction log and repeat snapshots. This is a timing play, not a defensible position.

## 10. Technical feasibility

**Architecture.** (1) Frame builder joins the registry, the agency list and the Census listing into one table of governments and sites. (2) Polite fetcher (exists in the replication package). (3) Rendered pass with a headless browser for sites that allow it. (4) Signature matcher with a versioned list. (5) First-screen capture for the few dozen confirmed sites, semi-manual; one vendor's script accounts for 17 of today's 35 pages [V-T, FC recount], so a handful of launcher handlers cover most. (6) Notice finder: page links, rendered links, site map, widget first screen. (7) Notice transcription into form fields. (8) Static site and CSV. Storage is a few gigabytes; a laptop is enough.

**Hard parts.**
- *Classification.* Vendor code does not say whether a bot, a person or nothing answers [S28, V-R]. Solution: assign "automated assistant" only from a rendered first screen; hand-check every positive.
- *Rendering under blocking.* DOM dumps saved by the interrupted run on 2026-12-18 covered 23 pages; recomputed today, 10 were usable and 13 were block pages, shells or failures [V-T; FC re-ran the author's script on the saved dumps and got the same counts; unvalidated]. None of the 10 usable dumps showed a notice link or AI wording without a click. Solution: honour refusals, report the unreadable share, and check the small Texas set by hand in an ordinary browser.
- *Notice recall.* Solution: a fixed search procedure, scored against a gold set of sites where a notice is known to exist [S5, S6].
- *Unknown vendors.* The a-priori list found 3 of 7 web-chat hits nationally [S28, V-R]. Solution: review all generic "chat" mentions by hand each run.
- *Entity resolution.* 35 pages today were 30 hosts (31 counting www separately), and some governments hold several domains [V-T, corrected by FC]. About 1,600 entities (254 counties, 1,223 municipalities, roughly 140 state agencies); normalised names plus manual review.

**Validation.** All positives and 100 random negatives hand-checked; notice-finder recall on the gold set; a second pass a week later to count "not found" records that flip; every figure published with its denominator and unreadable share.

**Timeline at 10 to 15 hours a week.** Week 0: 48-hour test. Weeks 1 to 2: frame, static and rendered passes. Weeks 3 to 4: first-screen capture, notice finder, transcription, validation. Week 5: methods note, site, records sent to each government for comment. Weeks 6 to 8: reply window, corrections, release. Later runs: 6 to 8 hours a quarter.

**Monthly cost (INF, prices not checked today).** Domain about $2; static hosting $0 on a free tier; optional small server about $6; storage under $1. Total under $10. One-off: a media-law read of the wording, cost unknown.

## 11. Adoption strategy

Plan only; nobody has been contacted.

1. **Trade reporter, Industry Insider Texas.** Already wrote about one notice [S7]. Artifact: the notices table and three aggregate figures.
2. **DIR artificial intelligence staff.** The data shows uptake of their own form. Artifact: the dataset before release, with a request for corrections.
3. **A Texas statehouse or technology reporter.** The session opens 2027-01-12 with two AI-disclosure bills filed [S8, S9, S10]. Artifact: a one-page brief and the lookup.
4. **Staff of the HB 585 and HB 605 author.** Artifact: the same brief, framed as baseline data.
5. **A Stanford RegLab researcher.** Artifact: the sampling frame with precision and recall.

The DIR check (2) comes before any press contact, so that errors surface privately.

## 12. Public demonstration

- **Lookup.** Type a Texas city, county or agency; see what was observed, when, and where a notice was or was not found.
- **Notices side by side.** Which model and developer each government names, how long conversations are kept, whether testing is reported. Example from two notices read today: DIR's says its chatbot "retains inputs and outputs for two years"; Texas.gov's, which covers a search-summary feature, says "No user inputs or search outputs are logged/retained" [S5, S6, V-T, FC].
- **Caveats on every page.** Not a legal determination. One date. Listed pages only, so a lower bound. Unreadable sites shown separately. Whether a widget is an "AI system" under Texas law is not assessed.

## 13. Impact measurement

| When | Leading | Lagging |
|---|---|---|
| 3 months | Release out; precision for "automated assistant observed" at least 95%; at least 2 professionals ask for data or a re-run | At least 1 article cites it; at least 5 governments reply |
| 6 months | Second snapshot; at least 1 researcher uses the frame | At least 10 governments post or link a notice after being sent their record; cited by DIR, a municipal association or a bill analysis |
| 12 months | Four snapshots or a handover to an institution | Share of observed assistants with a findable notice at least doubles from baseline; at least 3 independent citations |

## 14. Failure conditions

- The 48-hour test fails (section 17).
- By 2027-01-31: hand-checked precision under 90%, or unreadable sites above one third [V-2 thresholds].
- By 2027-02-28: more than 25% of "not found" records turn out to have had a reasonably findable notice. Then publish only the notices table.
- By 2027-04-30: no reporter, DIR contact or legislative staffer has responded. Then stop after one release.
- A newsroom, vendor, university or DIR publishes an equivalent Texas list first.
- More than 10% of governments or any vendor object to widgets being opened. Then stop first-screen capture.
- The 2027 session repeals or rewrites 2054.711 or 552.051.

## 15. Verified facts, reasonable inferences, speculation

**Verified.**
- 2054.711 covers state agencies and local governments; DIR says notices need not be submitted to it [S1, S3, V-T, FC].
- SB 1964 signed 2025-06-20, effective 2025-09-01; the second reviewer had left this open [S1, V-T, FC].
- Texas: 31 of 544 home pages with web-chat vendor code on 2026-12-18; today 2 of 35 with a home-page link labelled "AI Notice", of which 1 leads to a notice that describes a chat assistant; 1 further host with a chatbot notice listed in its site map and opened [V-T, corrected by FC]. A second further host rests on a search excerpt only and is not verified.
- National sample: 7 of 229 home pages with web-chat vendor code (3.1%, interval 1.5 to 6.2%); static recall 74% on 27 federal pages [S28, V-R; FC re-ran the detection scripts on the saved pages and got the same counts].
- The December 2025 order's preemption proposal excludes state government use of AI [S23, V-2, FC via the Federal Register full-text file]. One search by the author found no enacted federal preemption; no source is given for this, FC did not re-check it, and it should be read as unverified.

**Inferences.**
- Texas has roughly 30 to 60 government sites with an automated web assistant, counting rendering losses and non-.gov sites.
- In static HTML, none of the 25 city and county home pages with web-chat vendor code linked a page labelled as an AI notice; whether that holds for rendered pages, other link labels or the chat window is untested, and the share with no notice anywhere is unknown.

**Speculation.**
- Opening a widget may start a vendor session the government pays for (raised by the second reviewer).
- Governments will post notices after being sent their record.
- A reporter will treat "not found" as a story before the session ends.

## 16. Scores on the rubric

- **Impact 2.** A compliance nudge in one state and a convenience for a few researchers.
- **Gap 4.** No public list of the notices or first screens was found; the gap is cheap for others to close, and one compliance product already describes the scanning step [S29, FC].
- **Recognition 3.** Texas or trade press if the pattern survives hand checking.
- **Adoption 3.** Usable with no permission and tied to a live statute and pending bills, hence one point above the second reviewer's 2; still, nobody was found asking for it, and the extra point rests on inference, not on any observed demand.
- **Sophistication 2.** Crawler, signatures, rendered capture, manual validation.
- **Feasibility 5.** Under two months, under $10 a month.

## 17. The most important assumption still unvalidated, and a 48-hour experiment to test it

**Assumption.** That "automated assistant observed, notice not found" can be established reliably from outside, and that after proper checking the result is neither trivial nor wrong. Today's 2 of 35 comes from static home pages and a narrow set of link labels ("AI notice", "AI System Facts"); the count of governments without a findable notice will shrink under a proper search, and one of the two linked notices already turned out to describe a different system [FC].

The blocks below are working hours, about 16 in total, spread over one weekend.

**Hours 0 to 2.** Read the public documentation of the five most common vendor families in the Texas hits to learn whether opening the launcher creates a billable session. If any does, do not open that vendor's widgets.

**Hours 2 to 9.** In an ordinary browser, visit the 30 hosts from today's check and 40 randomly chosen non-hit Texas home pages. For each: is an automated assistant shown; what does the first screen say; is a notice linked in the widget, the footer, the privacy page or the site map. Send no message. Save screenshots.

**Hours 9 to 11.** Repeat the notice search for all positives by a second route (site search for "AI System Facts", "AI notice", "artificial intelligence"). Count records that flip.

**Hours 11 to 14.** Transcribe every notice found, plus those on state-agency sites.

**Hours 14 to 16.** Write a two-page memo with aggregates only and a ten-row sample of the notices table. Draft notes to the trade reporter and to DIR's AI office; send them only if the test passes.

**Pass.** At least 25 distinct governments with a confirmed automated assistant; static detection precision at least 85%; at most 1 automated assistant among the 40 non-hits; fewer than 10% of "not found" records flip on the second route; and either a notice is findable for under 60% of confirmed assistants or at least 20 notices exist to tabulate.

**Fail.** Any threshold missed. Fewer than 25 assistants together with fewer than 15 notices means there is nothing to publish.

## 18. Candidate launch headlines

1. *"Texas requires a standard notice wherever a government runs public-facing AI. On N government sites showing a chat assistant, we found one on X."* Must be true: hand-confirmed assistants, a multi-route notice search, each government given time to reply, and text that does not assert any assistant is an "AI system" in the legal sense. Already verified: the statute, the form date, DIR's statement, and 2 of 35 home-page links labelled "AI Notice" (1 of them to a notice describing a chat assistant) [FC].
2. *"What Texas governments say about their AI, in one table."* Must be true: at least 20 notices. Already verified: four completed notices, from DIR, Texas.gov (for a search feature), the Regulatory Efficiency Office and the Workforce Commission [S5, S6, FC]. The Commission on the Arts page is a statement that it uses no public-facing AI, not a completed notice [S6, FC].
3. *"About one in twenty Texas government .gov home pages loads chatbot vendor code."* Verified as a static lower bound on vendor code (5.7% of the 544 pages that returned HTML), not on chatbots; "chatbot vendor code" would need to read "web-chat vendor code", since some of it is contact-centre or live-chat software. True but dull.

## 19. Questions for the developer

1. Is a two-month, one-state data release acceptable as the project, or is engineering depth a requirement? If depth is required, drop this.
2. Are you willing to publish "not found" records naming small local governments under your own name, and to handle their replies?
3. Do you have access to a media lawyer or a newsroom partner for the wording?
4. Is opening a chat window without typing acceptable to you, or should observation stop at the page?
5. Will you do 10 to 15 hours of hand checking per snapshot?
6. Would handing the dataset to DIR, a municipal association or a university after the first release count as success?

## Fact-check log

Independent fact-check, 2026-12-21. Every source below was opened on that date unless stated. Classifications: CONFIRMED; CORRECTED (right value given); NOT SUPPORTED BY SOURCE; SOURCE UNREACHABLE; UNSOURCED. "Recount" means recomputed from the author's saved result files without re-requesting the websites. No chatbot was messaged, no widget was opened, nobody was contacted. One request was answered 429 (the DIR form page); a single retry after a pause succeeded. One page returned 403 (UC Irvine) and one showed an access interstitial (the Federal Register HTML page); neither was worked around.

| # | Claim | Classification | Source |
|---|---|---|---|
| 1 | Government Code 2054.711 requires state agencies and local governments with public-facing AI to post a standardized notice on a DIR form; quoted wording | CONFIRMED. The section also covers systems that are a controlling factor in a consequential decision | S1 |
| 2 | SB 1964 signed 2025-06-20, effective 2025-09-01 | CONFIRMED | S1 history |
| 3 | DIR form "AI System Facts" last updated 2026-04-23 | CONFIRMED | S4 |
| 4 | DIR: "Standardized notices do not need to be submitted to DIR for review" | CONFIRMED, verbatim | S3 |
| 5 | The form dates from April 2026 | CONFIRMED. Another agency's notice says DIR published the template on 2026-04-23; DIR's own notice file is dated 9 April 2026 | S4, S5, S6 |
| 6 | HB 149, section 552.051: disclosure "before or at the time of interaction", even if obvious, hyperlink allowed; effective 2026-01-01 | CONFIRMED | S2 |
| 7 | DIR published a completed notice for its own chatbot; the form's field list | CONFIRMED | S5 (PDF) |
| 8 | DIR notice: "retains inputs and outputs for two years" | CONFIRMED | S5 (PDF) |
| 9 | Texas.gov notice: "No user inputs or search outputs are logged/retained" | CONFIRMED. The notice covers an "AI Summary Search" feature, not a chat assistant | S6 |
| 10 | Regulatory Efficiency Office notice exists | CONFIRMED | S6 |
| 11 | Commission on the Arts page is an example notice | CORRECTED. The page states the agency does not currently deploy or use public-facing AI; it is not a completed notice | S6 |
| 12 | HB 585 filed 2026-11-09; would require an "Artificial Intelligence Impact Statement" linked from each state agency's home page | CONFIRMED | S8 and bill history |
| 13 | HB 605: "monitor and assess state agency compliance"; public registry; registry "does not replace" the notice | CONFIRMED | S9 |
| 14 | Both bills effective 2027-09-01 if enacted; state agencies only | CONFIRMED. First statements due 2028-09-01 (HB 585); first registry due 2029-03-01 (HB 605) | S8, S9 |
| 15 | Both bills still show "Filed" | CONFIRMED | https://capitol.texas.gov/BillLookup/History.aspx?LegSess=90R&Bill=HB585 and the same address with Bill=HB605 |
| 16 | Session opens 2027-01-12 | CONFIRMED | S10 |
| 17 | Attorney General complaint page; action follows reports and complaints | CONFIRMED | S11; S1 (2054.709, 2054.710) |
| 18 | DIR collects an inventory of state-agency AI systems | CONFIRMED | S1 (2054.068(b)(6)) |
| 19 | Advisory board created by 2054.705 to "obtain and disseminate information" | CONFIRMED; its stated purpose is to assist state agencies | S1 |
| 20 | DIR runs the outreach programme SB 1964 requires | CONFIRMED that the statute assigns it (2054.704); how it is run was not checked. Wording softened | S1 |
| 21 | No AI dataset on the Texas open data portal | CONFIRMED for the query used: zero results; a control query returned results | S27 |
| 22 | TIGTA audit summary: no performance measures for IRS chat applications | CONFIRMED for the summary; "millions of taxpayers" is an IRS official's statement in the same summary. Audit not opened | S21 |
| 23 | Stanford: chatbots in 25 states via targeted searches; "Nearly every chatbot identified itself" | CONFIRMED (p. 870); no count is given | S18 |
| 24 | Stanford brief dated November 2026; recommends independent evaluation; no census | CONFIRMED | S18 |
| 25 | Route Fifty, 2026-03-18: three city bots tested, others unreachable | CONFIRMED (three others) | S19 |
| 26 | Governing, 2026-08-03: chatbots at seven New York county departments absent from the state inventory | CONFIRMED ("at least seven"); republished from another outlet | S20 |
| 27 | Industry Insider Texas, 2026-07-17, covered DIR's notice | CONFIRMED | S7 |
| 28 | Codint: 342 municipalities, 2026-12-04, 37 chatbots, 35 say so, 8 name AI, 10 show a route to a person | CONFIRMED | S17 |
| 29 | Codint page re-stamped "updated 21 December 2026" | CONFIRMED | S17 |
| 30 | California Government Code 11549.66: prominent generative-AI disclaimer and information on reaching a human employee | CONFIRMED from the archive copy | S22 |
| 31 | December 2025 order: preemption proposal excludes state government procurement and use of AI | CONFIRMED | S23 via https://www.federalregister.gov/documents/full_text/html/2025/12/16/2025-23092.html |
| 32 | "One search today found no enacted federal preemption" | UNSOURCED; not re-checked | none given |
| 33 | CISA registry: 17,294 rows; Texas 780 domains (506 city, 154 county, 39 state) | CONFIRMED | S12 |
| 34 | Registry is CC0 | CONFIRMED (licence field CC0-1.0) | https://github.com/cisagov/dotgov-data |
| 35 | Census listing: 11.5 MB; Texas 254 counties and 1,223 municipalities; web address for 167 and 710 | CONFIRMED (1,223 active municipalities; 1,225 rows including 2 inactive) | S15 |
| 36 | Registry covers at most 41% of municipalities and 61% of counties | CONFIRMED (arithmetic) | S12, S15 |
| 37 | Texas State Library list live; 138 agency sites extracted | CONFIRMED (page live; 138 rows in the saved list; extraction not redone) | S16 |
| 38 | GSA file: 42.5 MB, refreshed 2026-12-21, 29,760 rows | CORRECTED: 29,762 rows today (29,760 on 2026-12-18) | S13 |
| 39 | Texas pass: 699 domains requested, 544 returned HTML | CONFIRMED (recount) | saved results |
| 40 | 31 of 544 with web-chat vendor code (5.7%, 4.0 to 8.0%); 26 from AI-chatbot vendors; 26 text-message prompts; 36 generic mentions; 27 hosts | CONFIRMED (recount); 28 hosts if www is counted separately | saved results |
| 41 | 7 of 114 state-agency home pages | CONFIRMED (recount) | saved results |
| 42 | 45 of 699 (6.4%) refused or excluded; 83 no response | CONFIRMED (recount); a further 27 returned other errors | saved results |
| 43 | 38 pages re-requested today; 36 HTML; 2 robots.txt refusals | CONFIRMED (recount; pages not re-requested by the fact-check) | saved results |
| 44 | 35 pages with web-chat vendor code; 29 from AI-chatbot vendors; 17 from one vendor | CONFIRMED (recount) | saved results |
| 45 | 32 distinct hosts | CORRECTED: 30 (31 counting www separately) | saved results |
| 46 | 2 of 35 with a home-page "AI Notice" link | CONFIRMED as a link count; CORRECTED in meaning: one of the two notices describes a search feature, not a chat assistant | saved results; S5, S6 |
| 47 | Site map lists an "AI System Facts" page for 3 more pages (2 hosts) | CORRECTED: 3 pages, 1 host; the page was opened and is a chatbot notice | saved results; S6 |
| 48 | 25 city and county pages: no notice by either check; site map readable for 9 | CONFIRMED (recount) | saved results |
| 49 | Rendered dumps: 23 pages, 10 usable, 13 not | CONFIRMED (author's script re-run on saved dumps) | saved dumps |
| 50 | One state agency shows its notice inside the chat window | NOT SUPPORTED beyond a search-engine excerpt; label weakened | search excerpt only |
| 51 | Second reviewer: 23% of 219 Texas domains returned 403 to a default client | CONFIRMED against the second review (50 of 219); not re-run | 03-kill-screen/K08-second-opinion.md |
| 52 | National pilot: 7 of 229 (3.1%, 1.5 to 6.2%); 13 of 20 hits a text-message prompt; 0 of 20 with first-screen wording; a-priori list found 3 of 7 | CONFIRMED (detection script re-run on the saved pages) | S28 |
| 53 | Static recall 20 of 27 (74%, 55 to 87%) | CONFIRMED (script re-run on the saved pages) | S28 |
| 54 | Federal AI inventory has no website field | CONFIRMED from the replication output; file not re-downloaded | S28 |
| 55 | Risk Meridian: paid tool with a notice generator | CONFIRMED; "no public index" is an inference from the page | S25 |
| 56 | HTTP Archive has a "Live chat" category that lacks government-niche vendors | CONFIRMED (94 products; none of the government-niche names checked appear) | S24 |
| 57 | UC Irvine page returns 403 | SOURCE UNREACHABLE (HTTP 403); content rests on an aggregator copy read by the replication analyst | S26 |
| 58 | Stanford RegLab publications page shows no census | CONFIRMED | https://reglab.stanford.edu/publications/ |
| 59 | German data paper (Krüger) | CONFIRMED as a Crossref record only; paper not read | https://doi.org/10.2139/ssrn.5466652 |
| 60 | Spanish vendor list; Granicus, CivicPulse and NACo surveys; StateScoop 2024 snapshot | UNSOURCED in this document (no addresses given); earlier reviewers saw them as search results or opened them; not re-opened | earlier reviews |
| 61 | Open source: nothing | CORRECTED: one adjacent repository found (a municipal compliance product with a website scanner); no public list or census found | S29 |
| 62 | Code search for "AI System Facts" returned 0 | CORRECTED: 26 files for the exact phrase, none seen to concern Texas notices; 0 when "texas" or "2054.711" is added | GitHub code search |
| 63 | 34 GitHub searches across three reviews | CONFIRMED as arithmetic (16 + 14 + 4) from the reviews' own logs | reviews |
| 64 | Nobody keeps a list of government chat assistants, first screens or notices | No counterexample found; wording reduced to "no public list was found" | searches below |
| 65 | Nobody was found asking for a census or index | No counterexample found | searches below |
| 66 | Attorney General: no proactive survey found | No counterexample found | searches below |
| 67 | Texas is the one place with a published standard | NOT SUPPORTED as written: other states were not surveyed. Reduced to what was found | S22; second review |
| 68 | "Says it is a bot" is near 90% in both prior measurements | CORRECTED: 35 of 37 (95%) in one; the other gives no figure | S17, S18 |
| 69 | The Dutch precedent shows the method works | NOT SUPPORTED as a general statement; one run, with hand checks. Softened | S17 |
| 70 | Monthly cost under $10 | UNSOURCED (the document says prices were not checked) | none |
| 71 | About 1,500 entities | CORRECTED: about 1,600 (254 + 1,223 + roughly 140 state agencies) | S15, S16 |
| 72 | Notices are linked from footers | CONFIRMED on the DIR and Texas.gov pages | S5, S6 |
| 73 | Two pages that answered on 2026-12-18 refused today | CONFIRMED (recount) | saved results |
| 74 | A notice has been required "since 2025" | CONFIRMED for the duty; the form it must use was published in April 2026 | S1, S4, S6 |

Tally: 74 claims; 58 confirmed, 9 corrected, 3 not supported as written, 1 source unreachable, 3 unsourced.

**Searches for counterexamples to the "nobody does this" claims (all 2026-12-21).**
- Web search (3): notice lists or trackers for 2054.711; studies that scanned U.S. government websites for chatbots; reports on how many Texas local governments have posted a notice. Result: no list, tracker, census or compliance review found. One result, a paper on officials' own use of chatbots (https://icml.cc/virtual/2026/80664), was opened and is not a list of resident-facing assistants.
- Firecrawl (1): "AI System Facts" with Texas city, county and agency terms. Result: individual notices only, no compilation.
- GitHub (13): code and repository searches on "AI System Facts", 2054.711, Texas AI notice, TRAIGA, government chatbot census, .gov chatbot detection, disclosure audits. Result: one adjacent repository [S29]; one small Swiss list (https://github.com/liip/SwissGovernmentChatbots); no U.S. list or census.
- Hacker News (5), OpenAlex (3), Crossref (1): nothing relevant.

**Residual concerns.**
- The Texas figures rest on the author's saved result files. They were recounted, not re-collected, and the detector was not hand-validated; the replication's national sample found most raw hits were not chatbots.
- The notice check looked for links labelled "AI notice" or "AI System Facts" in static HTML and site maps. A notice under another label, in a script-built footer, in a PDF or inside the chat window would be missed, so "not found" counts are upper bounds on absence.
- 35 pages are 30 hosts and fewer distinct governments. Several of the 35 load contact-centre or live-chat software where a person may answer. The 48-hour test's threshold of 25 confirmed automated assistants is therefore close to the ceiling of what the current list can deliver.
- One of only two home-page notice links already proved to describe a different system. Matching a notice to the system it covers needs a human read every time.
- Whether a chat widget is an "AI system" under the statute, and whether a "no AI in use" statement counts as a notice, are legal questions this document does not settle.
- The adjacent compliance product [S29] was read from its README only. Whether it is in use, how many cities it covers and whether its operator plans a public list are unknown.
- Other states' disclosure duties were not surveyed, so nothing here supports a claim that Texas is unique.
- Demand is unobserved: nobody was contacted, and the adoption score of 3 rests on inference.
- Not re-checked: the federal preemption statement, the cost figures, the first reviewer's StateScoop item, the association surveys, the Spanish list, and the second reviewer's 219-domain test.
- The UC Irvine project is known here only through an aggregator copy; its scope could be wider than described.
