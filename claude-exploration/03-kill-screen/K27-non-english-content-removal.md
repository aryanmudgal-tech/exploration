# K27: Record of non-English federal web content removed, with recovered translations

**Verdict: WOUNDED (confidence: medium).** A maintained, free policy-level tracker already exists and the "recovered translations library" half carries real accuracy and misuse risk with no evidenced demand, but a narrower wedge survives: a dated, URL-level evidence ledger of removals built from Wayback captures, which nobody publishes and which caught an apparently unreported removal in a ten-minute test.

All checks were made on 2026-12-18. Labels: VERIFIED = source opened today; INFERENCE = reasoned from verified facts; SPECULATION = unverified.

## 1. The idea as tested (and the surviving wedge)

**As framed (D14-06):** a language-coverage index of federal websites built from archive captures, plus a library of recovered translations paired with the current English page and flagged where the English has since changed.

**Problems found with the framing:**
1. A free, maintained tracker of post-EO 14224 language-access changes already exists (Access Multilingual Services, section 2b). It covers the "what changed, agency by agency" job at policy level.
2. An index of non-English pages that are *still online* is a ready-made removal list. DOJ's guidance says it "encourages other agencies to identify and remove non-English languages from their services" (VERIFIED, 91 FR 72923). Publishing coverage of what remains could accelerate the harm it documents (INFERENCE).
3. Redistributing outdated translations of benefits, tax or immigration content is risky, and no source I opened shows a frontline organization asking for it. The Internet Archive already holds the copies.

**Surviving wedge (scored below):** a **removal ledger only**: for a fixed list of high-stakes federal sites, each entry is one URL with the last capture that contained non-English content, the first capture where it redirected, errored or turned English, the detected language, and links to both Wayback captures. No list of pages still online. No rehosting of translations: link to the archive copy and show whether the English counterpart changed afterwards. Users are reporters, litigators, oversight staff and the maintainers of existing policy trackers.

## 2. Sweep for existing solutions

### (a) Government systems

| Name | What it does | Last activity | Covers | Leaves open | Opened? |
|---|---|---|---|---|---|
| DOJ guidance and RFI, 91 FR 72923, https://www.federalregister.gov/documents/2026/11/12/2026-22966/ | States HUD removed non-English languages on "August 17 of this year"; DHS, Education, Treasury "have already begun removing materials from their website"; several agencies amended or removed Language Access Plans | Published 2026-11-12; comments close 2027-01-11 | Acknowledges removals | No inventory, no counts, no URLs | [OPENED] raw text |
| LEP.gov | Every address redirects to a DOJ notice page | Redirect verified today | Nothing | Whole former library | [OPENED] |
| TIGTA report 2026-4S0-037, https://www.tigta.gov/sites/default/files/reports/2026-07/20264S0037fr.pdf | IRS inventory: 1,677 non-English documents as of Oct 2025; 95 (6%) in 13 languages no longer supported; languages cut from 20 to 7; no recommendations | 2026-07-29 | One agency, document counts by language | No URL list; other agencies | [OPENED] PDF text |
| USCCR briefing report, https://www.usccr.gov/files/2026-05/language-access-report.pdf | Records specific removals at USDA FNS (taglines in 50+ languages, "I Speak" cards, poster translations) and HHS (2023 Language Access Plan, trainings) | May 2026 | Anecdotal, hand-checked | Systematic record | [OPENED] PDF text |
| S. 4985, Language Access for All Act of 2026, https://www.govinfo.gov/content/pkg/BILLS-119s4985is/html/BILLS-119s4985is.htm | Would require DOJ to maintain LEP.gov as central repository | Introduced 2026-07-15; a tracker (2b) says no listed bill has moved past committee | Would restore one site if enacted | Not enacted; no inventory duty found by keyword scan | [OPENED] |
| GSA Site Scanning API | Per-site scan fields | Scan dated 2026-12-18 | Site-level metadata | Not page-level, no history of content | [OPENED] one record |

No government inventory of removed non-English content was found. Nothing is funded or dated to produce one.

### (b) Commercial

| Name | What it does | Last activity | Covers | Leaves open | Opened? |
|---|---|---|---|---|---|
| **Access Multilingual Services, Federal Language Access Tracker**, https://accessmultilingual.com/resources/language-access-toolkit/federal-language-access-tracker | Free tracker by a language-services company: 50-row timeline CSV, agency LEP-guidance status table, bills, state actions, FAQ; data CC BY 4.0. Method stated: Federal Register searches read by hand | "Updated December 15, 2026 · Last reviewed December 18, 2026" | Policy changes agency by agency. Only 3 of 50 rows are type "Website" (LEP.gov, EAC form, Vote.gov), each citing Internet Archive copies | URL-level record; automated detection. It has no row for USA.gov's Spanish site (section 4) | [OPENED] page and CSV |
| Same publisher, "I Speak" cards, .../i-speak-card | 95 newly made language-identification cards, CC BY 4.0 | Updated 2026-10-25 | Replaces the removed federal "I Speak" cards for practical purposes (INFERENCE) | Other removed materials | [OPENED] |
| Generic page-change monitors | Alert on changes to chosen URLs | n/a | Mechanism only | No public record | not opened |

### (c) Open source

| Name | What it does | Last activity | Covers | Opened? |
|---|---|---|---|---|
| EDGI web-monitoring repos (github.com/edgi-govdata-archiving) | Tooling for monitoring federal environmental pages | web-monitoring-ops pushed 2026-12-16 | Reusable diff tooling; environment scope | [SEARCH-RESULT ONLY] repo list |
| No repository found for a non-English removal tracker | 13 repository searches and 1 code search returned nothing relevant | | | |

### (d) Academic

Crossref (2 queries) returned nothing on removed translated federal content; nearest items were a BMJ news piece on reinstated health pages (10.1136/bmj.r321) and a 2024 abstract on NCI cancer-center website access for LEP patients (10.1200/jco.2024.42.16_suppl.e23124) [SEARCH-RESULT ONLY]. arXiv (4 queries) returned zero hits. OpenAlex refused all queries (shared daily budget exhausted). The USCCR report (above) contains an original content analysis of 80 county, 31 state SNAP and 153 hospital websites, i.e. recipients, not federal sites (VERIFIED).

### (e) Independent developers

| Name | What it does | Last activity | Opened? |
|---|---|---|---|
| github.com/ncflaorg/hhs.gov.lep | HTTrack-style static mirror of HHS LEP pages; no README, 0 stars | Pushed 2026-01-29 | [OPENED] via API |
| github.com/ncflaorg/lep.gov | Empty repository | Created 2026-01-29 | [OPENED] via API |

### (f) Nonprofits and journalism

| Name | What it does | Last activity | Covers | Opened? |
|---|---|---|---|---|
| EDGI Federal Environmental Web Tracker, https://edgi-govdata-archiving.github.io/web-tracker/tabular | Curated before/after record of environmental page changes | Latest date string in the page today: 2025-03-04 | Three entries mention Spanish items (DOE link, EPA brownfields PDF, asthma fact sheets) | [OPENED] |
| Harvard EELP Environmental Justice Tracker, LEP entry | Policy timeline | Last entry 2025-07-14 | No URLs of removed content | [OPENED] |
| Immigration Policy Tracking Project, EO 14224 entry | Policy timeline with later actions | Live | Policy level | [OPENED] |
| National Health Law Program, https://healthlaw.org/language-access-is-mission-critical-and-still-the-law/ | Legal analysis; cites a Wayback copy of LEP.gov | 2025-08-07 | No tracker or archive | [OPENED] |
| NPR (republished by WLRN), 2026-12-16 | Reports EAC removed links to voter registration form translations in 20 languages; dates it from Wayback captures; LULAC sued | 2026-12-16 | One agency, by hand | [OPENED] |
| Medill on the Hill / The Fulcrum, 2025-11-11 | Reports DOJ and HUD removals; no counts or method; quotes MPI and NHeLP staff | 2025-11-11 | Narrative | [OPENED] |
| NOTUS, 2025-07-30 | Asked 15 Cabinet agencies; 3 replied | 2025-07-30 | Narrative | [OPENED] via redirect |
| Federal News Network, 2026-02-10 | Internal Interior email directing bureaus to remove non-English content and add an English-authoritative disclaimer | 2026-02-10 | One department | [OPENED] with curl |
| Data Rescue Project, End of Term Archive | Home pages and one portal search show no language-access collection | Live | Raw preservation only | [OPENED] home pages |
| Migration Policy Institute, NILC, Dallas Express | Pages refused automated requests (HTTP 403) | | Unknown | refused |
| Sunlight Foundation Web Integrity Project | **Dead predecessor**: monitored federal web removals from 2016; farewell post 2020-01-02; foundation inactive since Sept 2020 | Static archive | General federal web, staffed nonprofit | [OPENED] |

### (g) Non-U.S.

| Name | Finding | Opened? |
|---|---|---|
| Quebec French Language Commissioner | CTV, 2026-05-28: a commissioner's report found too much English on Quebec government websites. Method and data not in the article | [OPENED] article only |
| Canada, Commissioner of Official Languages | French-language search surfaced historic website audits (1990s, 2002) and Treasury Board directives; no automated public monitor found | [SEARCH-RESULT ONLY]; home page opened |
| Welsh Language Commissioner | Site has a "Monitoring Compliance" section; guessed report URL returned 404, so method not read | partial |
| Spanish-language press (Firecrawl, 1 query) | Coverage of the policy in Portafolio, Semana, Univision; no tracker | [SEARCH-RESULT ONLY] |

Non-English searches run: Spanish (Firecrawl), French (WebSearch), plus French, Welsh and Spanish Wikipedia API queries (no relevant hits).

## 3. Why has nobody done this?

| Reason | Test | Result |
|---|---|---|
| No data | Wayback CDX queried | Data exists (section 4). Rejected |
| HTTP status hides removals | hud.gov/espanol | Confirmed: still HTTP 200 while content turned English. Needs content analysis, which raises effort |
| No owner | DOJ notice, USCCR, TIGTA | Confirmed: removal is policy; no agency inventories it publicly |
| Advocates are lawyers, not engineers | NHeLP, NPR, USCCR all cite single Wayback links | Supported (INFERENCE) |
| Someone tried and died | Sunlight WIP | General-purpose predecessor closed in 2020 when its parent closed; not language-specific |
| Legal risk | Section 5 | Low for a ledger; higher for rehosting translations |
| No users | Section 6 | Partly true: demand for a record is shown by behaviour, not by requests |

## 4. Data reality (what was actually opened)

| Source | URL | Result |
|---|---|---|
| Wayback CDX API | web.archive.org/cdx/search/cdx | No key. Exact-URL queries fast. Prefix and domain queries unreliable: of about 13 attempts, 4 returned data (one took 25 s); the rest returned HTTP 504, an empty body or a dropped connection. Terms page could not be read today (returned a stub) |
| Wayback availability API | archive.org/wayback/available | Worked; no key |
| GSA DAP API | api.gsa.gov/analytics/dap/v2/reports/language/data | DEMO_KEY worked; latest date 2026-12-16; browser-language visit counts (e.g. es-us 987,848 visits that day) |
| GSA Site Scanning API | api.gsa.gov/technology/site-scanning/v1/websites/ | DEMO_KEY worked; site-level only |
| regulations.gov API | api.regulations.gov/v4 | DEMO_KEY returned OVER_RATE_LIMIT; docket comments not read |
| ssa.gov, hhs.gov | live pages | HTTP 403 to plain curl; live verification there must rely on archive captures |

**Small real-data test (VERIFIED, numbers from today's queries):**
- **USA.gov Spanish site.** CDX lists 410 unique HTML URLs under usa.gov/es/ with HTTP 200 captures between 2026-09-01 and 2026-11-20. The root's last 200 capture is 2026-11-08 20:23 UTC; the first 302 is 2026-11-14 15:01 UTC. All 35 URLs captured since 2026-12-01 return 301 or 302. Live today, 6 of 6 sampled Spanish URLs redirect to the matching English page; usa.gov/espanol/ and gobiernousa.gov also land on the English home page, which contains no link to a Spanish version. One web search found no press report of this, and the commercial tracker has no entry for it. I checked 6 of 410 URLs, not all.
- **hud.gov/espanol.** HTTP 200 in every monthly capture, yet a stop-word count shows Spanish share 0.57 in the capture nearest 2025-01-01, 0.00 nearest 2025-07-15 and 0.03 nearest 2026-11-01. Status codes alone miss this removal.
- **ssa.gov/espanol/.** One prefix query listed 447 URL keys for July to December 2024, 205 with HTTP 200 after normalization. The late-2026 comparison query timed out twice, so no before/after figure.
- **LEP.gov.** 1,115 unique PDF URLs with HTTP 200 captures in 2024 to 2025 remain in the archive.
- **USDA FNS.** The tagline-translation and "I Speak" pages cited by USCCR return "Page or Content Not Found" live; Wayback holds HTTP 200 copies from 2025-06-04.

## 5. Legal, terms-of-use and ethical risks

- **Outdated translations (main risk).** A 2024 Spanish page on benefits or taxes can now be wrong. Any reuse must be gated on English-source drift, and the wedge links to the archive rather than rehosting.
- **Target-list misuse.** Do not publish what is still online (section 1).
- **Copyright.** Federal works are generally not copyrighted, but contractor-made translations may differ (INFERENCE from general knowledge, not checked today). Linking avoids the question.
- **Accusation risk.** Low. Agencies and DOJ describe the removals themselves. Entries must state observations ("capture on date X redirected") and never motive. False positives are the real hazard: redesigns, URL moves and bot blocks can look like removals, so each entry needs a check that the content has no new home.
- **Archive gaps.** Absence of a capture is not evidence of removal.
- **Personal data.** None involved.
- **Perception.** The topic is contested policy; a strictly descriptive method is essential.

## 6. Demand reality and first five users

**Evidence of need (VERIFIED):**
- USCCR quotes a language-access planning consultant on vanished USDA poster translations: there is "no way to find out" if they moved, and deletion shifts translation cost to federally funded providers.
- USCCR staff, NPR and NHeLP each established removals by hand from single Wayback captures.
- LULAC filed suit over the EAC form removals (NPR, 2026-12-16).
- 54 House Democrats wrote to DOJ; S. 4985 would restore LEP.gov.

**Evidence against:** no source asks for a tool or a URL-level record. TIGTA judged the IRS reduction to have limited impact. No evidence that frontline organizations would adopt recovered translations from an unaffiliated developer.

**First five professional users (INFERENCE):** (1) reporters on this beat at NPR and Federal News Network; (2) the research team behind the Access Multilingual tracker, which invites tips on missed changes; (3) counsel in LULAC's EAC case and similar suits, for removal dates; (4) USCCR and congressional staff working on S. 4985 and the House companion; (5) language-access analysts at MPI and NHeLP. Today they check the Wayback Machine one URL at a time after someone notices a missing page.

## 7. Still unresolved in December 2026?

Yes, and accelerating (VERIFIED): DOJ guidance published 2026-11-12 with comments open to 2027-01-11; EAC and Vote.gov changes in mid to late November 2026; USA.gov's Spanish site redirected between 2026-11-08 and 2026-11-14; LEP.gov still suspended; S. 4985 not enacted. A first version cannot ship before the comment deadline, so that hook is lost.

## 8. Solo feasibility and cost

- **Risks:** CDX prefix-query reliability; soft removals needing content fetches and language identification; false positives from redesigns; PDFs and JavaScript pages; hand review of each entry.
- **Scope that fits:** 10 to 15 known non-English sections (USA.gov, HUD, EAC, Vote.gov, SSA, IRS, USCIS, FEMA, CDC, FNS, LEP.gov, Interior bureaus).
- **Time:** about 3 to 4 months to a reviewed public ledger at 10 to 15 hours a week (INFERENCE).
- **Cost:** under $50 a month (static site, small VM, no paid data).
- **Upkeep:** weekly re-scan and hand verification, indefinitely.

## 9. Recognition and the strongest substantiable headline

Prior coverage: NPR (2026-12-16), Federal News Network (2026-02-10), NOTUS (2025-07-30), Medill/The Fulcrum (2025-11-11), wire coverage of the White House Spanish site (January 2025).

Strongest headline supportable today: **"The federal government's Spanish-language portal, with at least 410 pages archived this autumn, began redirecting to English between November 8 and 14, 2026."** Caveats: 6 of 410 URLs checked live; no announcement was searched for beyond one query.

## 10. Verdict and reasoning

Not KILLED: the one maintained tracker is manual and Federal Register-centred, with 3 website entries; it does not do the URL-level job and missed a 410-page change. Data is public and the phenomenon is measurable. The problem is live.

Not SURVIVES as framed: the policy-tracking half is taken; the coverage index invites misuse; the translation library has unproven demand and a real accuracy hazard; whole-of-government language detection is too large for the hours available.

WOUNDED: the removal-only evidence ledger for a fixed list of sites avoids each problem. Its weakness is demand: users have shown the behaviour (manual Wayback checks) but have not asked for the product.

## 11. Re-scored rubric (the wedge)

| Criterion | Score | Reason |
|---|---|---|
| Impact | 3 | Evidence for reporters, litigators and oversight staff; documents rather than remedies |
| Gap | 4 | No URL-level record found; one manual policy tracker covers the narrative |
| Recognition | 4 | National outlets cover this now; a dated, countable finding already exists |
| Adoption | 3 | Usable without permission, but nobody has asked for it |
| Sophistication | 3 | Archive harvesting, language identification, soft-removal and drift detection |
| Feasibility | 4 | About 3 to 4 months, under $50 a month; CDX reliability is the risk |

## 12. What was not checked

- Docket comments on the DOJ RFI (API rate-limited).
- MPI, NILC and Dallas Express pages (HTTP 403); KFF Health News, The 19th, AAJC and UnidosUS not opened.
- OpenAlex (refused); Semantic Scholar, NIH RePORTER, NSF and USAspending not queried.
- Internet Archive terms of use text.
- The other 404 USA.gov Spanish URLs; any official announcement about that site.
- Late-2026 status of SSA, CDC, FEMA, USCIS and Interior Spanish sections beyond home-page checks (IRS, FEMA, CDC and USCIS Spanish home pages were live today).
- Welsh, Irish and Canadian commissioners' monitoring methods in detail.
- Whether contractor translations carry third-party copyright.

## 13. Search log

**WebSearch (7 of 7, none refused):** (1) tracker of removed Spanish-language federal pages 2025-2026; (2) archive or mirror of removed translated documents, LEP.gov; (3) "language access" tracker by MPI, Advancing Justice, UnidosUS, NILC; (4) LEP.gov archived copies, "I Speak" cards, taglines; (5) "Federal Language Access Tracker" EO 14224; (6) "USAGov en Español" removed or redirected November 2026; (7) French: Commissariat aux langues officielles, sites Web, vérification automatisée.

**Firecrawl search (4 of 4):** (1) Spanish: páginas en español eliminadas sitios web federales, archivo, rastreador; (2) recovered archived translated federal forms database; (3) language access data rescue, LEP.gov mirror; (4) exact title "Federal Language Access Tracker".

**GitHub (14):** repositories: federal website spanish removed; language access tracker federal; web-monitoring edgi; espanol gov removed pages wayback; lep.gov; language access archive federal translated; federal government website changes tracker 2025; wayback cdx language detection gov; end of term archive language identification; multilingual government documents corpus; removed government pages spanish wayback tracker; language access federal tracker executive order 14224; gov website language coverage index. Code: "usa.gov/es" wayback.

**Hacker News (6):** spanish federal website removed; language access executive order english; LEP.gov; federal web pages removed tracker; whitehouse.gov español; government website translations removed. No relevant stories.

**Scholarly:** OpenAlex 5 queries, all refused (rate limit); arXiv 4 queries, zero results; Crossref 2 queries.

**Other APIs:** Federal Register (2 searches, 1 document); Wikipedia search in French, Welsh, Spanish, English (4); Wayback CDX (about 19 queries; 9 prefix queries failed) and availability API (6); DAP; Site Scanning; regulations.gov (refused).

**Refusals recorded:** WebFetch 403 on federalnewsnetwork.com (plain curl returned 200), dallasexpress.com, nilc.org, migrationpolicy.org; curl 403 on ssa.gov and hhs.gov; restoredcdc.org no connection; CDX 504s; regulations.gov and OpenAlex rate limits.
