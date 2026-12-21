# K08 deep dive: government chatbot census, narrowed to a Texas AI-notice and first-screen survey

Analysis date: 2026-12-21. No chatbot was messaged, no widget was opened, nobody was contacted, and no local government is named here.

> **Summary.** The "census of chatbots on 17,000 .gov domains" did not hold up under two reviews and a replication. What stands is a single-state data release: find every Texas state and local government website that shows the public an automated chat assistant, record what the first screen says without sending a message, and collect every "AI System Facts" notice, the standard public notice Texas law has required since 2025 wherever a government runs public-facing AI. The state's IT department published the notice form in April 2026 and says notices need not be submitted to it; no public list of them was found. A check made today found a home-page link labelled "AI Notice" on 2 of 35 Texas government home pages that load web-chat vendor code; that is a count of where a link was seen in static HTML, not a finding about any government's compliance.
>
> **Verdict: worth a 48-hour test first.** If the test passes, this is a 6-to-8-week data release (about 80 to 100 hours) with an optional quarterly refresh. It is not a project that fills months of evenings, and it will not demonstrate hard engineering.
>
> **Scores:** impact 2, gap 4, recognition 3, adoption 3, sophistication 2, feasibility 5.
>
> **Fact-check, 2026-12-21 (independent pass; details in the "Fact-check log" at the end).** The legal, legislative and data-file claims were re-opened and hold. Five things changed. (1) Of the two home-page "AI Notice" links, one leads to a notice that describes a search-summary feature and does not mention a chat assistant, so only 1 of the 35 pages was seen linking a notice that describes its chat assistant. (2) One of the four pages cited as example notices is a statement that the agency does not use public-facing AI, not a completed notice; four completed notices were nonetheless opened today, because a further state-agency notice was confirmed. (3) The "open source: nothing" entry was wrong: a public repository describes a compliance product for Texas municipalities with a scanner that looks for AI on a city's public website. It is not a public list, but it shows the scanning half has already been built by someone closer to the users. (4) Host counts were off by one or two (30 or 31 hosts, not 32; the site-map finding is one host, not two). (5) "Nobody" and "the one place" wording has been reduced to what the searches support. The verdict and the scores are unchanged; the headline example is weaker than first written, and the gap is better described as "no public list found" than "nobody does this".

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

**Dated example (V-T, computed 2026-12-21; recomputed by FC from the author's saved result files).** The author re-requested, once each, the 38 Texas government home pages on which a static pass on 2026-12-18 had seen web-chat vendor code or an AI-notice link. 36 returned HTML and 2 refused the robots.txt request. 35 embedded web-chat vendor code (30 distinct hosts, or 31 if www and non-www names are counted separately; the earlier figure of 32 counted a page with no vendor code; 29 pages from vendors that market an AI chatbot). 2 of the 35 had a home-page link labelled "AI Notice". One of those two notices describes a search-summary feature and does not mention a chat assistant [S6, FC], so 1 of the 35 pages was seen linking a notice that describes its chat assistant. For 3 more pages (three registered domains that resolve to one state-agency host) the site map listed an "AI System Facts" page that the static home page did not link; that page exists and describes the agency's chatbot [S6, FC]. For the 25 city and county pages, neither check found a notice; a site map was readable for only 9 of them. This is not a finding that any government lacks a notice: one can sit inside the chat window, on another page or in a PDF, under a different link label, or in a footer added by script, and whether a widget is an "AI system" under the statute cannot be decided from outside.

## 2. Evidence

- **Texas Legislature.** SB 1964 was signed 2025-06-20 and took effect 2025-09-01 [S1 history, V-T]. HB 149 (Business and Commerce Code 552.051, effective 2026-01-01) requires a governmental agency to disclose AI interaction "before or at the time of interaction", even if obvious; a hyperlink is allowed [S2, V-T].
- **Texas DIR.** Published the form and a completed example for its own chatbot; says notices need not be submitted to it [S3, S5, V-T].
- **Pending Texas bills, filed 2026-11-09.** HB 585 would require each state agency to publish an "Artificial Intelligence Impact Statement" linked from its home page [S8, V-T]. HB 605 would create a department to "monitor and assess state agency compliance" and keep a public registry of state-agency AI systems, stating the registry "does not replace" the 2054.711 notice [S9, V-T]. Both would take effect 2027-09-01 if enacted and cover state agencies only. The session opens 2027-01-12 [S10, V-T].
- **Inspector general.** A Treasury Inspector General for Tax Administration audit, as summarized on 2026-06-24, found the IRS had set no performance measures for chat applications used by millions of taxpayers [S21, V-T for the summary; the audit itself was not opened].
- **Researchers.** Stanford RegLab found unemployment-insurance chatbots in 25 states by targeted web searches and wrote that "Nearly every chatbot identified itself" as a bot [S18, V-R, V-2]. Its November 2026 brief recommends independent evaluation and announces no census [S18, V-R].
- **Practitioners and journalists.** A Route Fifty commentator tested three city bots and could not reach others [S19, V-1]. Reporting republished by Governing found chatbots at seven New York county social-services departments that were absent from the state AI inventory [S20, V-S]. Industry Insider Texas covered DIR's own notice as a preview of disclosure expectations [S7, V-T].
- **Non-U.S.** Codint checked all 342 Dutch municipalities on 2026-12-04: 37 had a chatbot; 35 of 37 said so on the first screen, 8 named AI, 10 showed a route to a person [S17, V-R]. The page was re-stamped "updated 21 December 2026"; the findings are unchanged [V-T].

Nobody was found asking for a census or an index of notices [V-2; my searches today, V-T].

## 3. Existing workflow

1. A government buys a chat product and embeds the vendor's script. In Texas it should also complete the DIR form and post it; nothing is filed centrally [S3, V-T].
2. DIR collects an inventory of each state agency's AI systems [S1, V-T]. No AI dataset appears on the Texas open data portal [S27, V-T: zero results].
3. The Attorney General runs a complaint page; enforcement starts from reports and complaints [S1, S11, V-T].
4. Researchers build a list by hand for one program or region, use it once and move on [S18, V-R].
5. Reporters work from launch announcements; associations and vendors rely on surveys of officials [V-2].

## 4. The bottleneck

The slow step is establishing, site by site, what a chat element is and where its notice lives.

- A plain page fetch finds vendor code but not meaning. In the replication's national sample, 13 of 20 hits were a text-message prompt, not a chatbot; none of the 20 showed first-screen wording in HTML [S28, V-R].
- A plain fetch misses widgets loaded by scripts: it saw 20 of 27 widgets that GSA's rendered scan saw (74%, interval 55 to 87%) [S28, V-R].
- A notice has no fixed location. Today's check found notices linked from a footer [S5, S6, V-T], listed only in a site map [V-T], and, per a search excerpt for one state agency, shown inside the chat window and absent from the static HTML [search result, V-T].
- Access is uneven. In the Texas pass of 2026-12-18, 45 of 699 domains (6.4%) refused or excluded a polite client and 83 did not respond [V-T, recomputed]. Two pages that answered on 2026-12-18 refused today [V-T]. A default client fared worse: 23% of 219 Texas domains returned 403 [V-2].

## 5. Proposed product

**First public version (Texas only).** A static site and a downloadable dataset with three tables.

1. *Assistants observed.* One row per government website where an automated chat assistant was seen: date, page address, widget class (automated assistant, staff live chat, text-message prompt, unknown), vendor family, and first-screen facts recorded without sending a message (says bot, says AI, shows a route to a person, links a notice), with a dated screenshot.
2. *Notices found.* Every "AI System Facts" notice on a Texas government site, for chat or any other system, transcribed into the DIR form's fields: base model, developer, description, use of government data, training on inputs, data sharing, testing, human oversight, retention, feedback, security [S5, V-T]. Link, capture date, archived copy.
3. *Coverage.* Every site in the frame with its outcome: read, refused, no site.

A methods note gives the notice search procedure and hand-checked error rates. A correction log records each government's response.

**After six months.** Two more quarterly snapshots showing notices and assistants that appeared or disappeared; Texas cities and counties not on .gov; optionally California state-agency sites against Government Code 11549.66, which requires a prominent generative-AI disclaimer and information on reaching a human employee [S22, V-T]; the national .gov static sweep released only as an unvalidated sampling frame [V-2].

**Deliberately not done.** No message to any bot. No accuracy testing. No legal conclusion; the wording is "not found by this procedure on this date". No "AI" label unless the government, its notice or the vendor says so. No comparison with AI inventories: the federal one has no website field and the replication found the claim unsupportable [S28, V-R]. No chat endpoints published. No phone, text-message or app-only assistants.

## 6. Target users

- **DIR artificial intelligence and innovation staff.** They wrote the form and run the outreach programme SB 1964 requires [S1, V-T]. Use: see uptake, target outreach.
- **Public Sector Artificial Intelligence Systems Advisory Board** (created by 2054.705 to "obtain and disseminate information" on government AI) [S1, V-T]. Use: a view of what is deployed. Whether the board has been seated was not checked.
- **Legislative staff working on HB 585 and HB 605** [S8, S9, V-T]. Use: evidence on how the existing notice duty is working. INF.
- **Texas technology and statehouse reporters**, starting with the trade outlet that covered DIR's notice [S7, V-T]. Use: a session-timed story.
- **Texas Municipal League and Texas Association of Counties staff; city and county IT directors.** Use: peer examples of completed notices. INF; their interest was not verified.
- **Researchers** at Stanford RegLab and the UC Irvine-led city-chatbot project. Use: a dated sampling frame with error rates [V-2]. The UC Irvine page still returns 403 [S26, V-T].

## 7. Available data

| Dataset | Size, format, freshness | Terms and limits | Verified |
|---|---|---|---|
| CISA .gov registry [S12] | 17,294 rows today (17,277 on 12-18); CSV; daily | CC0 per V-1. Domains, not governments | V-T: Texas has 780 domains of all types, of which 506 city, 154 county, 39 state (699) |
| Texas State Library agency list [S16] | Web page; 138 agency sites extracted by an earlier run | Public page | V-T: page live; extraction not re-done |
| Census 2022 Government Units Listing [S15] | 11.5 MB zip, XLSX; 2022 | Public; web addresses are four years old | V-T: Texas has 254 counties and 1,223 municipalities; a web address is listed for 167 and 710 |
| DIR form and example notices [S4, S5, S6] | Web pages, PDF, DOCX | Public | V-T |
| Texas home pages | 699 domains requested 2026-12-18 by an earlier, interrupted run using the replication's polite fetcher; 544 returned HTML | robots.txt obeyed; refusals recorded | V-T: detection re-run on the saved pages; 38 pages re-requested today |
| GSA Site Scanning [S13] | 42.5 MB CSV; daily; 29,760 rows | Federal sites only; by-product, not needed for Texas | V-R; file refreshed 2026-12-21 [V-T] |

**Texas static pass (V-T, recomputed from the 2026-12-18 pages).** Of 544 home pages, 31 embed web-chat vendor code (5.7%, interval 4.0 to 8.0%), on 27 distinct hosts; 26 from vendors that market an AI chatbot; 26 carry a text-message prompt; 36 mention chat wording with no known vendor signature. Of 114 state-agency home pages, 7 embed web-chat vendor code. These are lower bounds on vendor code, not counts of chatbots.

**Coverage limit (INF from V-T).** The .gov registry can cover at most 41% of Texas municipalities and 61% of counties by count. The Census listing extends the frame; its addresses are stale.

## 8. Competitive analysis

| Actor | Covers | Leaves open |
|---|---|---|
| Texas DIR [S3, V-T] | Form, example, rules | Notices need not be submitted; no list found |
| Texas Attorney General [S11, V-T] | Complaint page | No proactive survey found |
| HB 605, HB 585 [S8, S9, V-T] | Proposed registry and home-page statement | Not enacted; state agencies only; September 2027 at the earliest |
| Risk Meridian [S25, V-T] | Paid compliance tool with a notice generator | Internal tool; no public index |
| GSA Site Scanning [S13, V-R] | Third-party services on federal home pages | No chat label; no state or local sites. The federal slice is a short script, not a project |
| HTTP Archive [S24, V-R] | Generic chat-vendor detection | No first screen; misses government vendors |
| Stanford RegLab [S18, V-R] | 25-state manual audit of one programme | No list; no notices. Publications page shows no census [V-T] |
| UC Irvine-led project [S26, V-R via an aggregator copy] | Evaluation protocols for city chatbots | Not a census |
| Codint [S17, V-R] | The same method, Netherlands, one day | U.S.; one-off; a vendor's research note |
| German data paper (Krüger); Spanish vendor list [V-2, search results only] | Foreign mappings | U.S. |
| StateScoop 2024 snapshot; Route Fifty test [V-1] | Descriptive one-offs | Not systematic |
| Granicus, CivicPulse, NACo surveys [V-2, search results only] | Self-reported adoption | No site-level facts |
| Open source [V-1, V-2, V-T] | Nothing: 34 GitHub searches across three reviews; a code search for "AI System Facts" returned 0 today | |

Changes since 2026-12-18 (V-T): none that matter. No new U.S. census, audit or notice list was found (four web searches, two Firecrawl searches, four GitHub searches, Hacker News); both Texas bills still show "Filed".

## 9. Differentiation

Different in one respect: it assembles public documents that a statute requires and no one gathers, and pairs them with dated observations of the pages they relate to. The Dutch precedent shows the method works; it had a voluntary register to compare against, while Texas has a mandatory notice. The reframing also answers the second reviewer's main worry. "Does the bot say it is a bot" is near 90% in both prior measurements and would be dull [V-2]; the variation is in the notice.

Why others have not done it (INF): DIR does not require submission; the Attorney General acts on complaints; researchers need a list once; vendors sell compliance privately.

What stops them next month: nothing. A compliance vendor, a Texas newsroom or a university could produce a one-off in days [V-2]. The only durable assets are a published error rate, the correction log and repeat snapshots. This is a timing play, not a defensible position.

## 10. Technical feasibility

**Architecture.** (1) Frame builder joins the registry, the agency list and the Census listing into one table of governments and sites. (2) Polite fetcher (exists in the replication package). (3) Rendered pass with a headless browser for sites that allow it. (4) Signature matcher with a versioned list. (5) First-screen capture for the few dozen confirmed sites, semi-manual; one vendor's script accounts for 17 of today's 35 pages [V-T], so a handful of launcher handlers cover most. (6) Notice finder: page links, rendered links, site map, widget first screen. (7) Notice transcription into form fields. (8) Static site and CSV. Storage is a few gigabytes; a laptop is enough.

**Hard parts.**
- *Classification.* Vendor code does not say whether a bot, a person or nothing answers [S28, V-R]. Solution: assign "automated assistant" only from a rendered first screen; hand-check every positive.
- *Rendering under blocking.* DOM dumps saved by the interrupted run on 2026-12-18 covered 23 pages; recomputed today, 10 were usable and 13 were block pages, shells or failures [V-T; unvalidated]. Solution: honour refusals, report the unreadable share, and check the small Texas set by hand in an ordinary browser.
- *Notice recall.* Solution: a fixed search procedure, scored against a gold set of sites where a notice is known to exist [S5, S6].
- *Unknown vendors.* The a-priori list found 3 of 7 web-chat hits nationally [S28, V-R]. Solution: review all generic "chat" mentions by hand each run.
- *Entity resolution.* 35 pages today were 32 hosts, and some governments hold several domains [V-T]. About 1,500 entities; normalised names plus manual review.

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
- **Notices side by side.** Which model and developer each government names, how long conversations are kept, whether testing is reported. Example from two notices read today: DIR's says its chatbot "retains inputs and outputs for two years"; Texas.gov's says "No user inputs or search outputs are logged/retained" [S5, S6, V-T].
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
- 2054.711 covers state agencies and local governments; DIR says notices need not be submitted to it [S1, S3, V-T].
- SB 1964 signed 2025-06-20, effective 2025-09-01; the second reviewer had left this open [S1, V-T].
- Texas: 31 of 544 home pages with web-chat vendor code on 2026-12-18; today 2 of 35 with a home-page notice link, and at least 2 further hosts with a notice elsewhere [V-T].
- National sample: 7 of 229 home pages with web-chat vendor code (3.1%, interval 1.5 to 6.2%); static recall 74% [S28, V-R].
- The December 2025 order's preemption proposal excludes state government use of AI [S23, V-2]. One search today found no enacted federal preemption; this was not checked exhaustively.

**Inferences.**
- Texas has roughly 30 to 60 government sites with an automated web assistant, counting rendering losses and non-.gov sites.
- Most local governments with a vendor chatbot do not link a notice from the home page; the share with no notice anywhere is unknown.

**Speculation.**
- Opening a widget may start a vendor session the government pays for (raised by the second reviewer).
- Governments will post notices after being sent their record.
- A reporter will treat "not found" as a story before the session ends.

## 16. Scores on the rubric

- **Impact 2.** A compliance nudge in one state and a convenience for a few researchers.
- **Gap 4.** No one lists the notices or first screens; the gap is cheap for others to close.
- **Recognition 3.** Texas or trade press if the pattern survives hand checking.
- **Adoption 3.** Usable with no permission and tied to a live statute and pending bills, hence one point above the second reviewer's 2; still, nobody has asked for it.
- **Sophistication 2.** Crawler, signatures, rendered capture, manual validation.
- **Feasibility 5.** Under two months, under $10 a month.

## 17. The most important assumption still unvalidated, and a 48-hour experiment to test it

**Assumption.** That "automated assistant observed, notice not found" can be established reliably from outside, and that after proper checking the result is neither trivial nor wrong. Today's 2 of 35 comes from static home pages only and will shrink.

The blocks below are working hours, about 16 in total, spread over one weekend.

**Hours 0 to 2.** Read the public documentation of the five most common vendor families in the Texas hits to learn whether opening the launcher creates a billable session. If any does, do not open that vendor's widgets.

**Hours 2 to 9.** In an ordinary browser, visit the 32 hosts from today's check and 40 randomly chosen non-hit Texas home pages. For each: is an automated assistant shown; what does the first screen say; is a notice linked in the widget, the footer, the privacy page or the site map. Send no message. Save screenshots.

**Hours 9 to 11.** Repeat the notice search for all positives by a second route (site search for "AI System Facts", "AI notice", "artificial intelligence"). Count records that flip.

**Hours 11 to 14.** Transcribe every notice found, plus those on state-agency sites.

**Hours 14 to 16.** Write a two-page memo with aggregates only and a ten-row sample of the notices table. Draft notes to the trade reporter and to DIR's AI office; send them only if the test passes.

**Pass.** At least 25 distinct governments with a confirmed automated assistant; static detection precision at least 85%; at most 1 automated assistant among the 40 non-hits; fewer than 10% of "not found" records flip on the second route; and either a notice is findable for under 60% of confirmed assistants or at least 20 notices exist to tabulate.

**Fail.** Any threshold missed. Fewer than 25 assistants together with fewer than 15 notices means there is nothing to publish.

## 18. Candidate launch headlines

1. *"Texas requires a standard notice wherever a government runs public-facing AI. On N government sites showing a chat assistant, we found one on X."* Must be true: hand-confirmed assistants, a multi-route notice search, each government given time to reply, and text that does not assert any assistant is an "AI system" in the legal sense. Already verified: the statute, the form date, DIR's statement, 2 of 35 home-page links.
2. *"What Texas governments say about their AI, in one table."* Must be true: at least 20 notices. Already verified: notices from DIR, Texas.gov, the Regulatory Efficiency Office and the Commission on the Arts [S5, S6, V-T].
3. *"About one in twenty Texas government .gov home pages loads chatbot vendor code."* Verified as a static lower bound (5.7%). True but dull.

## 19. Questions for the developer

1. Is a two-month, one-state data release acceptable as the project, or is engineering depth a requirement? If depth is required, drop this.
2. Are you willing to publish "not found" records naming small local governments under your own name, and to handle their replies?
3. Do you have access to a media lawyer or a newsroom partner for the wording?
4. Is opening a chat window without typing acceptable to you, or should observation stop at the page?
5. Will you do 10 to 15 hours of hand checking per snapshot?
6. Would handing the dataset to DIR, a municipal association or a university after the first release count as success?
