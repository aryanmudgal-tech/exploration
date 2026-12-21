# K30: Scenario estimates of small-area statistics lost under the Commerce Department's ban on noise infusion

**Verdict: KILLED as a project (confidence: high for the business-data version, medium for the 2030 Census version).** The Census Bureau lists the 2024 County Business Patterns, the main noise-protected county table, for release on January 28, 2027. That is 38 days after this note, and it will replace any scenario with the real answer. The two post-order releases I found do not show the feared losses, by the agencies' own accounts. What is left is a before-and-after count that takes a few weeks at most.

Research date: 2026-12-21. Labels: VERIFIED = opened today, URL given. EXCERPT = seen only in search results. INFERENCE and SPECULATION are my own reasoning.

## 1. The idea as tested

Department Administrative Order 216-26 (June 4, 2026) bars the Census Bureau and the Bureau of Economic Analysis (BEA) from using noise infusion. Coarsening is the preferred method and suppression the last resort. The idea was a simulator that applies primary and complementary suppression to published tables and shows which places and cells would go dark.

The order's ranking matters. A suppression simulator models the method the order allows only "as a last resort", according to the Census Bureau's policy handbook (VERIFIED: https://www2.census.gov/foia/ds_policies/ds025.pdf).

## 2. Existing solutions by category

I found no published place-by-place estimate. I did find several things that remove most of the reason to build one.

| Category | Name and URL | What it covers | What it leaves open | Status |
|---|---|---|---|---|
| Government | 2024 County Business Patterns, due 1/28/2027. https://www.census.gov/data/what-is-data-census-gov/upcoming-releases.html | The real post-order county-by-industry table | The method is not yet described | VERIFIED, page revised Dec 15, 2026 |
| Government | American Community Survey (ACS) 2025 1-year release rules. https://www.census.gov/programs-surveys/acs/technical-documentation/user-notes/2026-06.html | The Bureau's own count of the effect | 5-year tract data | VERIFIED, Oct 28, 2026 |
| Government | 2030 Census demonstration product, mid-2027. https://www.census.gov/newsroom/blogs/director/2026/08/understanding-the-new-disclosure-avoidance-policy.html | Decennial trade-offs, open to public feedback | Six or more months away | VERIFIED, Aug 17, 2026 |
| Government | County Business Patterns 2006 file. https://www2.census.gov/programs-surveys/cbp/datasets/2006/ | Actual cell-by-cell withholding for every U.S. county before noise began in 2007 | Old industry mix | VERIFIED, downloaded |
| Nonprofit | Population Reference Bureau, Disclosure Avoidance Explorer. https://fdf.connectedcommunity.org/blogs/disclosure-avoidance-explorer | Interactive comparison of six methods | Uses one hypothetical table and says it is not a prediction | VERIFIED, July 2026 |
| Nonprofit | Association of Public Data Users explainer. https://apdu.org/wp-content/uploads/2026/08/2026-08-DAO-Explainer.pdf | Products and places at risk | No simulated loss | VERIFIED, Aug 2026 |
| Newsroom | Talking Points Memo. https://talkingpointsmemo.com/news/right-wing-groups-just-got-a-big-win-on-the-census | Lars Vilhuber's recollection that suppression would leave about 10% of the Quarterly Workforce Indicators | One recalled figure, with no paper cited | VERIFIED, July 13, 2026 |
| Academic | Eckert, Fort, Schott and Yang, County Business Patterns imputation. https://doi.org/10.3386/w26632 | 1975 to 2016 county panel. Reports that most county-industry employment cells were suppressed | Not a scenario tool | Abstract VERIFIED through OpenAlex |
| Open source | sdcTable 0.34.1 (Nov 12, 2026), GaussSuppression 1.3.4 (Nov 30, 2026), tau-Argus (pushed Dec 18, 2026) | The hard part: complementary suppression | U.S. table preparation | VERIFIED through the CRAN mirror and GitHub APIs |
| Independent | SlateGitOrg/cell-suppression-audit on GitHub (Dec 12, 2026) | School tables with an attack-based audit | Not Census data | Listing seen, code not read |
| Commercial | Lightcast (formerly EMSI), Chmura JobsEQ | Sell estimates for suppressed employment cells | Paid | EXCERPT |
| Non-U.S. | sdcTable, tau-Argus and Statistics Norway's GaussSuppression | European agencies already maintain suppression tools | No U.S. scenario | VERIFIED as above |

**Likely builders checked:**

- *Census Bureau:* dated releases, as above.
- *BEA:* already implementing (section 7).
- *IPUMS:* says it has not yet built a resource page on the order (VERIFIED: https://www.ipums.org/changes-to-census-bureau-data-products).
- *Population Reference Bureau and Association of Public Data Users:* explanatory material only.
- *DataIndex:* a request, no estimate.
- *Brookings, Peterson Institute, Georgetown Center for Children and Families, North Carolina State Data Center, The Census Project:* commentary, no simulation of their own.
- *Urban Institute and American Statistical Association:* nothing surfaced in searches; their sites were not searched directly.
- *Tax Policy Center:* refused my request (403).

## 3. Why has nobody done this?

- **The rules are unknown.** True, and important. The Bureau says it is still evaluating alternatives for County Business Patterns (VERIFIED: https://www.census.gov/programs-surveys/cbp/technical-documentation/methodology.html).
- **It is too hard.** False. My test took one short script, and free packages do it properly.
- **The answer is already roughly known.** Largely true for business data, because the 2006 file records it.
- **The people who care are waiting for official output.** INFERENCE, supported by the dated releases above.
- **The confidential inputs are missing.** True for people and households. The published 2020 Census counts already contain noise, so applying a threshold to them measures noise as well as risk.

## 4. The data test

**Data.** County Business Patterns county files for 2006 (real suppression) and 2016 (noise-protected, but still listing cells with one or two establishments). The main state is North Carolina: 100 counties plus a statewide-unallocated row, 79,549 county-by-industry cells in 2016.

**Rules.**

- *Mild:* withhold cells with fewer than three establishments. This has been the product's publication minimum since 2017.
- *Middle:* mild, plus cells where one establishment exceeds 80% of employment. Headwaters Economics describes this as the rule for the Quarterly Census of Employment and Wages (VERIFIED: https://headwaterseconomics.org/wp-content/uploads/QCEW_Documentation.pdf).
- *Strict:* mild, plus cells where the two largest exceed 80%. This is my own illustrative setting. The Bureau has named the type of rule it used, but I found no published parameters.
- *Complementary step:* a simple heuristic that hides the smallest remaining sibling whenever a single hidden cell could be recovered by subtraction, by industry and by county.

Establishment sizes came from size-class midpoints.

**North Carolina, 2016, after the complementary step**

| Scenario | All cells withheld | Six-digit cells withheld | Employment in withheld six-digit cells | Cells with 3+ establishments withheld |
|---|---|---|---|---|
| Mild | 45,875 / 79,549 (57.7%) | 19,941 / 29,873 (66.8%) | 24.2% | 7,671 / 41,345 (18.6%) |
| Middle | 47,584 / 79,549 (59.8%) | 20,443 / 29,873 (68.4%) | 28.4% | 9,380 / 41,345 (22.7%) |
| Strict | 54,032 / 79,549 (67.9%) | 22,612 / 29,873 (75.7%) | 35.8% | 15,828 / 41,345 (38.3%) |

**The last column is the honest one.** Cells with one or two establishments have been missing from the published product since 2017, so counting them as losses from the 2026 order would be wrong. The headline figure drops from 58-68% to 19-38%.

**Check against history.** In 2006 the Bureau actually withheld employment in:

- 56,298 of 83,092 North Carolina cells (67.8%), including 16,525 of 43,319 cells with three or more establishments (38.1%);
- 1,499,758 of 2,200,313 U.S. cells (68.2%), including 423,837 of 1,124,392 cells with three or more establishments (37.7%).

The strict scenario lands very close for North Carolina. I ran five rule settings and this was the closest, so the match is partly selection. Applied to the 2006 file itself, the strict rule agreed with the real flags on 71,913 of 83,092 cells (86.5%).

The same setting did less well elsewhere, measured on cells with three or more establishments: Kansas 44.0% simulated for 2016 against 44.8% actual in 2006, and Wyoming 42.9% against 52.1%.

A Bureau of Labor Statistics page puts suppression at about 60% of the most detailed county-by-industry cells in its own employment census (EXCERPT; the page returned 403).

**What the test shows.** The simulator adds little. Reading one column of a free 2006 file gives nearly the same answer, using the Bureau's real rules instead of guessed ones.

**What broke.** Midpoints decide which small cells look dominated. The heuristic does not test whether hidden values can be bounded closely, so it understates complementary suppression. No coarsening was modelled, although coarsening is the preferred method.

## 5. Risks

- **Being wrong in public within weeks.** A forecast published now would be checked against the January 28 release.
- **Misleading precision.** A place lookup saying "your county goes dark" would rest on guessed rules.
- **Legal.** Low. The files are public. Reconstructing suppressed values about identifiable businesses should be avoided.
- **Political framing.** The record is mixed, and a tool that shows only losses would omit the Bureau's reported gains.

## 6. Demand and first five users

**Written requests found**

- DataIndex, June 11, 2026: the agencies should publish an implementation plan that says how much data may be suppressed or coarsened (VERIFIED: https://dataindex.us/newsletter/article/5ed3272e-9a35-4f38-881b-c62ad45d6a56).
- Five associations (APC, APDU, COPAFS, ICPSR, PAA), June 17, 2026: rescind the order, or publish a plan and take public comment (VERIFIED: https://apdu.org/joint-statement-on-commerces-disclosure-avoidance-for-statistical-products/).
- The Census Project sign-on letter, September 4, 2026: resolve the ACS delay (VERIFIED: https://thecensusproject.org/wp-content/uploads/2026/09/Census-Project-Letter-Re-DAO-and-ACS-9-4-2026.pdf).

All three are addressed to the government. None asks an outsider for a scenario model.

**First five plausible users (INFERENCE):** state data center coordinators, the Association of Public Data Users, the Population Reference Bureau's data forum, regional planning agencies, and a data reporter. One regional agency, SANDAG, already has a code comment saying the order needs review before its employment query is used for 2026 onward (VERIFIED in its public GitHub repository). I found nobody producing loss estimates by hand, and no decision that would turn on an unofficial one.

## 7. Still unresolved in December 2026?

The policy stands. I found no rescission, court ruling or Federal Register implementation plan, but my search for October to December news was thin. The uncertainty is being settled product by product:

- **BEA foreign investment release, June 10, 2026:** the agency says it used coarsening and neither suppression nor noise, and that this lets it publish more (VERIFIED: https://www.bea.gov/news/2026/new-foreign-direct-investment-united-states-2025). I did not check that claim against the tables.
- **ACS 1-year, released October 29, 2026:** after an indefinite delay, the Bureau reports nearly 38,000 more detailed tables, up 0.4%, because it also dropped older release rules. It says swapping was never essential to protecting 1-year tables, so this result does not carry over to tract data.
- **Workforce Indicators and related products:** noise continues where state agreements require it, until those agreements are updated.
- **County Business Patterns:** 2024 data due January 28, 2027. The 2023 data came out on June 26, 2025. I found no official reason for the later date.
- **ACS 5-year:** date still to be determined. The Census Project reports that the first 5-year release entirely free of noise will be 2029 (VERIFIED: https://thecensusproject.org/2026/08/13/standard-deviations-how-will-methodology-restrictions-affect-demographic-and-economic-data/).
- **2030 Census:** demonstration product in mid-2027. The Census Project expects less redistricting detail. This is the part that is truly open.

## 8. Feasibility and cost

The business-data version is easy: two to four weeks part-time and under $20 a month. A credible decennial version is not realistic for one person before mid-2027. It would need a synthetic population, a guess at an undecided table design, and defence against specialist demographers who will soon have an official simulated file to work from.

## 9. Recognition and strongest headline

The policy story has been covered by NPR, Talking Points Memo and 404 Media (the first and last are EXCERPT only). The strongest headline supportable today is historical:

> "Before the Census Bureau used statistical noise, it withheld employment figures for 68% of county-by-industry cells"

It is accurate, but it is old data, and most of those cells are already absent under the 2017 rule. A better story will exist on January 28, and any data reporter can write it by comparing two files.

## 10. Verdict, the version that stands, its size

**KILLED.** Three kill tests are met:

1. The responsible agency has dated releases that answer the question.
2. Free maintained software and a free historical file already do most of the core job.
3. No professional was found whose decision would change because of an unofficial scenario.

**What stands:** a short, reproducible note after January 28, 2027 comparing 2023 and 2024 County Business Patterns cell by cell, with 2006 as the reference. Size: a short release of one to three weeks, best offered to DataIndex or the Association of Public Data Users.

**What would reopen it:** the mid-2027 demonstration files, if they show heavy tract or tribal-area losses and no established group publishes a place lookup.

## 11. Scores (for the version that stands)

| Criterion | Score | Reason |
|---|---|---|
| Impact | 2 | Describes a change; does not alter it |
| Gap | 2 | Official data arrive in 38 days and the 2006 file already gives a benchmark |
| Recognition | 2 | National story already told; a follow-up is trade press at best |
| Adoption | 2 | Requests are aimed at the agencies |
| Sophistication | 2 | A file comparison; the optimisation problem falls away |
| Feasibility | 5 | Weeks, almost no cost |

Weighted: 2.15. This does not beat the current leader at 3.34.

## 12. What was not checked

- The order's own text (commerce.gov returned 403); I relied on the Bureau's handbook, its director's blog and search excerpts.
- Any suppression scenario for ACS or decennial tables.
- Workforce Indicators and BLS employment files (data.bls.gov disallows automated access, so nothing was downloaded).
- The Congressional Research Service two-pager (IF13358) and any related bill; the Congress API was rate-limited.
- Whether the January 28 date will hold, or which method it will use.
- The 10% Workforce Indicators figure at its source. A 2012 Census working paper I searched reports 16% (Maryland) and 24% (Illinois) of detailed cells suppressed even with noise, but not the 10% figure.

**Process notes.** I requested four spreadsheets from apps.bea.gov in the same step that read its robots.txt, which turned out to disallow that folder. I deleted them and used nothing from them. I also opened one Data Foundation page before noticing that its robots.txt names ClaudeBot; it was deleted and is not relied on. For a few other sites the robots file was read in the same step as the page, or not read at all. NPR and State Health and Value Strategies were not opened because their robots files name AI crawlers.

## 13. Search log

- WebSearch, 8 calls (7 standard, 1 extended): policy and impact; ACS delay; Workforce Indicators suppression; County Business Patterns method; lawsuits and bills; simulated small-area losses (extended); BLS suppression rates; 2024 County Business Patterns timing.
- Firecrawl search, 3 calls: estimates of suppressed tracts and counties; BEA regional data; likely builders.
- GitHub, 7 searches: five repository, one issue, one code. Only one relevant new project appeared.
- OpenAlex, arXiv, Crossref, Zenodo, Harvard Dataverse, NSF awards, Federal Register, Hacker News: no estimate found. The GovInfo and GDELT queries returned nothing usable.
