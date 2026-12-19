# K27 second opinion: removal-only ledger of non-English federal web pages

**Verdict: NARROWER, close to KILLED (confidence: medium).** The first review's two supports both fail. Its headline (USA.gov's Spanish site redirected, "apparently unreported") was reported within days, is cited in a congressional letter, and is documented to the minute in GSA's own public source repository. Its gap claim ("nobody publishes a URL-level record") is weakened by an agency-by-agency inventory of deleted multilingual resources that a national legal nonprofit published on 2026-12-17. What still stands is a small, dated follow-on: exact removal dates and capture links for removals after May 2026, offered to the organizations that already own this subject.

All checks ran on 2026-12-18 (US time; some timestamps are 2026-12-19 UTC). VERIFIED = opened today, URL given. INFERENCE = reasoned from verified facts. SPECULATION = unverified. SEARCH-RESULT ONLY = seen in search snippets, page not opened.

## 1. New existing or in-progress solutions

| Name | URL | What it does | Last activity | Covers | Leaves open | Opened? |
|---|---|---|---|---|---|---|
| **NILC report on deleted multilingual federal resources** (article "The Trump Administration Has Erased Thousands of Multilingual Government Resources"; data compiled by master's students at George Washington University) | https://www.nilc.org/articles/the-trump-administration-has-erased-thousands-of-multilingual-government-resources/ | Search summaries state: 5,144 resources in 123 languages at the end of the prior administration; 1,984 deleted as of May 2026; HUD removed all; Education 84%; DHS 21% (FEMA 170 of 512 documents) | Published 2026-12-17 | The core question of the wedge (what was removed, by agency, counted) for selected agencies | INFERENCE: snapshot ends May 2026, so it predates the November 2026 wave; unknown whether a URL list or removal dates are published; unknown update plan | **No.** HTTP 403 to WebFetch and curl; no Wayback copy; public feed empty. SEARCH-RESULT ONLY, two independent search tools. The quoted figures are not self-consistent (1,984 of 5,144 is 38.6%, the summary also says "at least 40%") |
| **GSA public repository usagov/usagov-2021, pull request 2942** | https://github.com/usagov/usagov-2021/pull/2942 | Official change record: "implements the 2026-11-10 directive to redirect all Spanish-language pages"; generated map of 654 Spanish paths; 302 chosen because it "keeps the change reversible"; Spanish content stays in the CMS | Created 2026-11-10 21:57 UTC, merged 23:50 UTC | A complete, official, page-level record for USA.gov, better than any archive-derived entry | Other agencies do not publish equivalent records (INFERENCE; only GSA checked) | VERIFIED via GitHub API |
| **USA.gov published-pages inventory** | https://www.usa.gov/ppr/published-pages.csv | Official CSV of CMS pages with a language column: 950 English, 654 "USAGov en Español" | HTTP 200 today | Ground truth for the USA.gov entry | One site | VERIFIED (downloaded, counted) |
| Congressional comment letter, 54 House members | https://chu.house.gov/media-center/press-releases/reps-chu-meng-and-vargas-urge-doj-rescind-harmful-english-only-guidance | Lists web removals at HUD, SBA, CFPB, IRS social accounts, Recreation.gov and USA.gov en Español, each footnoted to press or letters | 2026-12-15 | Hand-compiled list of site-level removals | No URLs, counts or dates; one item is "reportedly" | VERIFIED (release and PDF) |
| LULAC and National Partnership for New Americans v. DOJ | Democracy Docket, https://www.democracydocket.com/news-alerts/federal-voting-agency-removed-all-non-english-voting-forms-on-orders-from-trump-doj/ | 72-page complaint cataloguing EAC, Vote.gov and DoD voting-assistance removals with dates | Filed 2026-12-14 | Litigation-grade record for voting resources | Other agencies; complaint not opened | Article VERIFIED; complaint not opened |
| Access Multilingual Services tracker (re-checked) | https://accessmultilingual.com/data/federal-language-access-tracker-timeline.csv | 50 rows, 3 of type "Website", each with Internet Archive copies; "Spotted a change we missed? Email us" | Updated 2026-12-15 | Site-level website events by hand | Still no USA.gov row | VERIFIED (CSV parsed) |
| Sunlight Web Integrity Project, 2019 report on Spanish CDC HIV pages | https://sunlightfoundation.com/2019/06/18/110942/ | The same method as the wedge (before/after Wayback snapshots, diffing): at least 15 Spanish pages removed | 2019-06-18; project closed 2020 | Precedent, not a competitor | n/a | VERIFIED |
| Plataforma per la Llengua, InformeCAT (Spain) | https://www.diarilaveu.cat/llengua/el-42-4-de-les-pagines-web-de-ladministracio-de-lestat-diferencien-catala-i-valencia-111756/ | NGO's recurring manual audit of Spanish state websites for Catalan availability (28.7% with some Catalan content in 2021) | Article 2022-12-05; a 2026 edition appears in search results | Non-U.S. analogue of a coverage audit, not a removal ledger | n/a | Article VERIFIED |

Nothing found in the other categories. GitHub (14 repository searches): no removal ledger; nearest is mgifford/daily-dap, which benchmarks accessibility of high-traffic federal pages (VERIFIED, README). Academic: Crossref 4 queries, Zenodo 2, DataCite 1, Hugging Face 2, OSF 1, NSF awards 2, NIH RePORTER 1: no dataset, paper or award on removed non-English federal content. GovInfo: 0 hits for hearings or reports combining the order with website removals since June 2026. No commercial product beyond the tracker above.

## 2. What is already public about the headline finding

The first review's headline was: USA.gov's Spanish portal, "at least 410 pages", began redirecting between 8 and 14 November 2026, apparently unreported.

- **Reported.** PJ Media, 2026-11-13: GSA "shut down the Spanish version of USA.gov" and it "now redirects to the English version" (VERIFIED, https://pjmedia.com/matt-margolis/2026/11/13/i-totally-voted-for-this-trump-moves-to-make-federal-agencies-english-only-n4959320). News247Plus, 2026-11-14, same facts (VERIFIED, https://www.news247plus.com/news/Politics/the-spanish-loses-weight-in-the-trump-administration-millions-of-immigrants-could-be-affected-64339). The congressional letter of 2026-12-15 says GSA "reportedly shut down USA.Gov en Español", footnoted to a 2026-11-12 newspaper article that I could not locate (VERIFIED letter; source article not opened).
- **Officially documented.** The site footer states that it "complies with Executive Order 14224" (VERIFIED, https://www.usa.gov/). The public pull request above gives the directive date, the page count and the mechanism.
- **The count was low.** The official inventory lists 654 Spanish pages, not 410. With a wider window (1 May to 10 November 2026) one Wayback query returned HTTP 200 captures for 621 of the 654 official paths, 95.0% (VERIFIED, my query and comparison).
- **Dates confirmed.** Last 200 capture of usa.gov/es/ 2026-11-08 20:23 UTC, first 302 2026-11-14 15:01 UTC (VERIFIED, CDX), consistent with the merge on 2026-11-10.
- **Spanish-language search:** one WebSearch in Spanish returned only January 2025 White House coverage.

**What would be new:** only detail. The 654 figure, the same-day directive and merge, the "reversible" 302 design and the retention of Spanish content in the CMS did not appear in the two articles I opened. I ran few news searches, so novelty is unproven (SPECULATION). It is one story, findable by any reporter in a public repository, and needs no ledger.

## 3. Demand

**(a) Done by hand in 2025 to 2026 (VERIFIED unless marked):** NPR's voting correspondent, 2026-12-16, dated the EAC removals from Wayback captures and linked six of them (https://www.npr.org/2026/12/16/nx-s1-6080202/federal-voter-registration-form-multilingual-support). Democracy Docket, 2026-12-15, linked a 2026-11-13 capture. The commercial tracker's research team built three website rows from archive copies. Congressional staff compiled the list in the 2026-12-15 letter. NILC with graduate students inventoried 5,144 resources (SEARCH-RESULT ONLY). TIGTA and USCCR staff did the same for IRS and USDA (first review).

**(b) Explicit requests:** none found for a ledger, tool or dataset. The letter asks DOJ to rescind guidance and restore materials, not for an inventory. Medill's 2025-11 article quotes MPI and NHeLP analysts; neither asks for a record (VERIFIED). The 221 docket comments on DOJ-OLP-2026-0199 could not be read (API refused three times across both reviews).

**(c) Signs users already have what they need:** every natural user now has an institutional source: NILC's own dataset, the tracker's own research staff, counsel's complaint, and reporters who open the Wayback Machine directly. Dates differ slightly between sources for the EAC change (13, 16 and "late" November), which is the one place a precise ledger adds something (INFERENCE).

**(d) Precedents:** Adopted: Grant Witness, begun by individuals, now tracks grant terminations across agencies and is live (VERIFIED site, https://grant-witness.us/; its adoption by reporters is background knowledge, not checked today). Died: Sunlight's Web Integrity Project (staffed, closed 2020); two volunteer mirror repositories of LEP pages, empty or untouched since January 2026 (first review). INFERENCE: the adopted precedent counted something nobody else counted; here a funded organization has just published the count.

**First five users (INFERENCE):**
1. NILC, the policy author of the 2026-12-17 report: an update covering June 2026 onward. Needs per-URL capture links, a written method and a measured false-positive rate.
2. Access Multilingual Services research team: website rows they missed (USA.gov is still absent). Needs CC BY data and archive links.
3. NPR and Democracy Docket voting reporters: exact dates for EAC and Vote.gov. Needs raw capture pairs and conservative wording.
4. Counsel in the LULAC case: removal dates across agencies. Likely to rely on Internet Archive affidavits rather than a third party's table.
5. Staff of the congressional caucus behind the letter, or the MPI analyst quoted in most coverage: sourced items to replace "reportedly". Needs agency-neutral phrasing.

## 4. Timing and durability

- **Redundancy within 12 to 24 months:** partly already happened. NILC may update; the tracker can add a row in an hour; the lawsuit's record may surface DOJ's survey of agencies (Democracy Docket: 53 queried, 20 responded). No official inventory is planned (INFERENCE; GAO search refused with 403). S. 4985 has not moved (first review).
- **The phenomenon may be front-loaded.** Live today in Spanish: IRS, FEMA, CDC, USCIS and Ready.gov Spanish home pages (VERIFIED, language check on fetched pages). DOJ's guidance lists emergencies and public health as areas where multilingual assistance "may be necessary" (VERIFIED, 91 FR 72923). Half of the wedge's fixed site list may yield few entries (INFERENCE).
- **The fixed list is off target.** Sources name SBA (sba.gov/es returns 404 today), CFPB (consumerfinance.gov/es/ redirects to the home page today), Recreation.gov and DoD voting assistance; none is on the wedge's list (VERIFIED status codes; letter).
- **Upstream risk:** the Internet Archive CDX endpoint returned a "Temporarily Offline" page shortly before 03:16 UTC on 2026-12-19 and worked again within about five minutes (VERIFIED). ssa.gov, vote.gov, ftc.gov and usda.gov return 403 to plain requests (VERIFIED), so live confirmation depends on the archive. GSA's repository and CSV could be made private (SPECULATION).
- **Hooks in the next 6 months:** comment deadline 2027-01-11 (too soon); USA.gov notice that phone and chat support end 2026-12-29 (VERIFIED, home page); second anniversary of the order, 2027-03-01; tax season (IRS Spanish still live); early motions in the LULAC case (dates unknown).

## 5. Risks to the developer

- **False positives.** fns.usda.gov/es now redirects to a renamed domain, fna.usda.gov/es (VERIFIED): a move that a naive ledger would score as removal. medicare.gov/es returns 200 with English-only static HTML (VERIFIED), probably client-rendered. Mitigation: hand review and a "moved, not removed" class.
- **Misreading.** Counts of "pages" will be compared with NILC's "resources" and with official figures; a mismatch invites dispute. USA.gov's redirects are 302 and the content is retained, so "removed" needs careful wording. Mitigation: state observations only, cite official records where they exist.
- **Terms of use.** The Internet Archive terms page could not be read (JavaScript stub by curl, WebFetch and archived copy). Keep query volume low, link rather than rehost.
- **Political sensitivity.** A contested policy, an active lawsuit and partisan coverage on both sides. A neutral ledger will still be read as advocacy. Mitigation: no motive statements, no list of pages still online, publish method and errors.
- **Legal exposure:** low; agencies and DOJ describe the removals themselves.

## 6. Pre-mortem

1. **Funded organizations own the subject (about 40%).** NILC updates its inventory, the tracker adds website rows, reporters cite them. Early signal: a sample sent to those teams draws no reply within four weeks, or the reply is "we have this".
2. **Little left to record (about 25%).** After November 2026 the remaining sites keep Spanish under the mission exceptions. Early signal: fewer than about five new removal events a month across the list in the first two months.
3. **Upkeep and accuracy (about 25%).** Soft removals, domain renames, bot blocks and archive outages make weekly hand verification unsustainable; one visible false positive ends trust. Early signal: review time above three hours a week or more than one in ten candidates wrong in a pilot.

## 7. Verdict, version that stands, scores

**NARROWER, close to KILLED.** Not killed outright because (INFERENCE) the NILC snapshot ends in May 2026, the tracker is hand-built and misses publicly reported website events, and sources disagree on dates. The method works: 95% recall against official ground truth on one site.

**Version that stands:** not a standalone 10 to 15 site ledger. A two-to-four-week, open, reproducible "date of removal" table for removals from June 2026 onward (USA.gov from the official record; EAC, Vote.gov, SBA, CFPB and others from capture pairs), built only after reading the NILC report and confirming it has no URL-level dates and no update plan. If NILC publishes URLs and plans updates, stop.

| Criterion | Score | Reason |
|---|---|---|
| Impact | 2 | Adds dates and links to removals already established by agencies, DOJ, press, NILC and a lawsuit |
| Gap | 2 | Inventory, tracker, complaint and an official change record exist; the open part is post-May 2026 dating |
| Recognition | 2 | The headline is public; the "thousands erased" story ran on 2026-12-17 |
| Adoption | 3 | Usable without permission, but needs a champion at an organization that already has its own data |
| Sophistication | 2 | Archive harvest, language identification, change-point detection, hand review |
| Feasibility | 4 | One CDX query matched 621 of 654 official paths; cost stays under $50 a month |

## 8. Not checked

- The NILC report itself (403): method, agency list, whether data is downloadable, update plan. This is the largest uncertainty.
- The LULAC complaint; the newspaper article cited in the letter's footnote 16.
- Docket comments (API rate limit); GAO (403); MuckRock (403); OpenAlex (budget exhausted; its error message suggested registering an email address for a key, not done); Semantic Scholar (429); GDELT (rate limited on three attempts).
- Internet Archive terms of use.
- Late-2026 status of SSA (403) and of individual pages below the Spanish home pages of IRS, FEMA, CDC and USCIS.
- Whether other agencies keep public source repositories like GSA's.
- Copyright status of contractor translations; Welsh, Irish and Canadian commissioners' methods; USAspending.

## 9. Search log

**WebSearch (9 of 9; 2 extended):** USA.gov Spanish site taken down November 2026; same in Spanish; (extended) Wayback analysis counting removed translated federal pages; advocacy and newsroom domains restricted query for a removal tracker; (extended) NILC report title with figures; "Erosion of Federal Multilingual Resources"; the newspaper article cited for USA.gov; French query on automated monitoring of removed translated government pages; GWU capstone and NILC.

**Firecrawl search (5 of 5, no scrape):** Web Integrity Project and Spanish removals 2026; NILC figures; NILC and GWU coverage (no results); exact NILC title; Catalan query on Plataforma per la Llengua's state-website audits (country ES).

**GitHub (14 searches):** wayback removed pages gov; federal website changes wayback diff; language access removal ledger; spanish government pages removed archive; gov redirect tracker; multilingual federal web content archive; usa.gov es redirect; language access tracker; multilingual federal resources; 14224 english official language; wayback gov pages removed; federal website monitoring; vote.gov; web-monitoring language detection. Plus direct API reads of usagov repositories, commits and pull request 2942.

**Other:** Hacker News 7 queries (nothing relevant); Crossref 4; Semantic Scholar 2 (refused); OpenAlex 5 (refused); Zenodo 2; DataCite 1; Hugging Face 2; OSF 1; NSF 2; NIH RePORTER 1; GovInfo 1; Federal Register 2; regulations.gov 2 (refused); Wikipedia 4; Wayback CDX 5 and availability 4; live header and language checks on 22 federal URLs; WebFetch of PJ Media, News247Plus, Democracy Docket, Medill, Sunlight, La Veu; curl of NPR, the House release and letter PDF, the GSA directive page, the tracker page and CSV.

**Refusals recorded:** nilc.org article and API (403), gao.gov search (403), muckrock.com API (403), ssa.gov, vote.gov, ftc.gov, usda.gov (403), regulations.gov and OpenAlex (rate limits), Semantic Scholar (429), GDELT (rate limit), Internet Archive (brief outage; terms page unreadable), NPR via WebFetch (timeout; plain curl returned 200).
