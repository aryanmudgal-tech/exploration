# K23 second opinion: H-2A debarment and repeat-violator screen

**Verdict: KILLED as a project (confidence: high on the overlap screen and the incumbent, medium on demand).** Two of the three parts now exist on a live, maintained site the first review missed. The third part, record overlaps between debarred entities and later filers, showed no measurable signal: debarred employers share identifiers with other certified employers about as often as comparable employers that were never debarred.

Research date: 2026-12-21. VERIFIED = opened or computed today; INFERENCE = reasoned from verified facts; SPECULATION = unverified. No debarred party is named here; counts only.

## 1. Existing or in-progress solutions

| Name | What it covers | Leaves open | Last activity | Opened |
|---|---|---|---|---|
| **PERM Tracker**, https://permtracker.app (pages: /wage-violations, /debarments, /seasonal-cases) | VERIFIED: every concluded Wage and Hour case under H-1B, H-2A and H-2B (H-2A back wages shown: $55,967,705); all DOL debarment lists, with 52 H-2A bars in force; live H-2A filings. An H-2A grower's page I opened showed 208 H-2A filings beside its Wage and Hour case, back wages and penalties. The site says employer pages carry a notice when a name matches a debarment list. It advertises a free API, an MCP server and open datasets | Matches on legal name. Says DOL publishes no employer number, although H-2A files have carried the tax ID since FY2024. No overlap screen | Changelog entry dated 2026-12-21; debarment source listed as daily; seasonal filings joined 2026-10-01 | Yes |
| Visa Employer Watch, https://github.com/hartmanjd/visa-employers-watch | VERIFIED: H-1B and H-2B filings, Wage and Hour cases, OSHA, and debarment lists including H-2A | **Still no H-2A filings.** | Last push 2026-10-20; 0 stars; site returned 200 | Yes |
| UHQ-Actual/H2A (GitHub) | H-2A disclosure data joined to violation history | Static, no debarments | 2026-07-30 | Repository record only today |
| h2a_aewr_paper, https://github.com/ChurnKenLee/h2a_aewr_paper | VERIFIED: active academic code linking H-2A businesses across FY2008 to FY2026, with tiers and review samples | Wage research, no enforcement | 2026-12-19 | Yes (linkage file) |
| Harmonized US H-2A disclosure data, https://doi.org/10.3886/E225441 | Cleaned FY2006 to FY2024 data by Hill and Javier | No enforcement | Record updated 2026-02-23 | Metadata |
| Investigate Midwest, https://investigatemidwest.org/2023/09/14/employers-banned-from-hiring-h-2a-workers-can-reinvent-themselves-to-hire-again/ | VERIFIED (saved copy): the overlap finding, by hand, with calls to businesses | Not maintained | 2023-09-14 | Yes |
| DOL and USCIS screening | VERIFIED: GAO-25-106389 describes a procedure for cross-referencing debarments with DHS data. USCIS form instructions say petitions from a debarred petitioner **or its successor in interest**, filed on or after 2025-01-17, must be denied (https://www.uscis.gov/sites/default/files/document/forms/i-129h2ainstr.pdf) | Internal | Current | Yes |

No dedicated nonprofit, union, academic or commercial overlap screen surfaced. That absence is a search result, not proof.

## 2. What is already public about the finding

VERIFIED: in September 2023 Investigate Midwest reported 33 banned businesses. Six shared an address, phone or owner with businesses approved during the bans, and one was approved under its own listed name. DOL itself warned in 2021 about debarred contractors using other names (search excerpt).

New here would be only an update and a comparison rate. The comparison rate weakens the story (section 4).

## 3. Demand

**For.** Farmworker Justice and co-signers told DOL on 2023-11-14 that debarred employers had evaded sanctions through simple name changes (section C, pages 78 to 79, https://freedomnetworkusa.org/app/uploads/2023/12/Farmworker-Justice-comments-Improving-Protections-for-H-2A-Workers.pdf). They asked for the rule change and training for certifying officers. Centro de los Derechos del Migrante's comment, dated 2025-09-02, supports keeping the duty on states to consult the debarment lists (https://cdmigrante.org/wp-content/uploads/2025/09/2025-08-07-H-2A-Rescission-Comment-FINAL-PDF.pdf). Both are VERIFIED.

**Against.** I found no written request for an outside screen, dataset or lookup tool. I read or searched five comment letters: the two above, the Economic Policy Institute (2023), and state attorneys general (2023 and 2025). I found no one documented as doing this matching by hand in 2025 or 2026. INFERENCE: people who only need a lookup now have PERM Tracker.

## 4. The data test

**Files.** DOL H-2A disclosure files FY2018 to FY2026, the debarment list as modified 2026-12-18, and the expired list (FY2014 onward). There were 172,085 application-employer records.

**Which identifiers exist** (share of records filled):

| Identifier | FY2018-19 | FY2020-23 | FY2024-26 |
|---|---|---|---|
| Employer tax ID | absent | **absent** | 100% |
| Employer phone | 100% | 100% | 100% |
| Employer street address | 99.8% | 99.7 to 99.9% | 99.8 to 99.9% |
| Contact email | absent | 80 to 85% | 88 to 89% |
| Housing address (first site) | absent | 95 to 99% | 99 to 100% |

The debarment lists give only name, type, town or state, dates and reason. A debarred entity must therefore first be found by name.

**Method.** I located each entity by exact or near name plus state and took its identifiers from filings decided before the ban. I then looked for differently named employers certified during the ban with the same tax ID, phone, street address or email. Values used by more than eight names were ignored. I repeated this 300 times with randomly drawn never-debarred employers matched on state, contractor status, recency and filing volume.

**Results.**
- Currently listed: 31 of 50 in-scope entities could be located. **Three of 31** had any link, and one of those links was to an employer first certified after the ban began. The list has 52 entries; two bars without a usable recent start date were left out.
- Current and expired bars together: 196 in scope, 113 located, 108 with a filing before the ban, 107 with a comparison pool.
- Tax ID: 26 of the 108 had any known tax ID, 15 of them from before the ban. **None** was shared with a differently named employer certified during the ban.

| Test (107 entities) | Debarred | Comparison average | 95% range |
|---|---|---|---|
| Any shared identifier | 20 | 16.6 | 10 to 24 |
| Link to an employer first certified after the ban | 10 | 7.8 | 3 to 13 |
| Two or more shared identifiers | 8 | 6.3 | 2 to 11 |
| Both of the last two | 4 | 2.7 | 0 to 6 |

- The background is noisy. In FY2026, 547 phone numbers and 402 addresses were shared by more than one tax ID, among 15,451 tax IDs.
- Housing addresses were excluded from the main test because unrelated contractors share labor camps.
- Six entities had an own-name or near-name certification dated inside the ban. At least some look like namesakes or trade-name matches. These are unreviewed leads, not findings.

**What broke.** My first version required an exact name and missed a published case over a single plural "s". After the fix the test recovers **all six** cases Investigate Midwest published, so weak recall on known cases does not explain the null. The first analyst's zero was too low: it used two years of filings and could locate only four entities.

**Limits.** The test cannot see evasion that uses fresh identifiers, or people who never filed under their own name; 83 of 196 entities were not located. With 107 entities, only a large excess (roughly eight or more) would have been detectable. The null means the screen does not separate debarred entities from ordinary ones. It does not show that evasion is absent.

## 5. Timing and durability

**Correction to the first review.** It said official successor fixes were receding. VERIFIED: the July 2025 proposal to rescind the 2024 rule expressly proposes to **retain** the streamlined successor-in-interest procedures (FR doc 2025-12315, page 28931). The regulatory agenda targeted a final rule for July 2026 (https://www.reginfo.gov/public/do/eAgendaViewRule?pubId=202510&RIN=1205-AC25). My Federal Register search found none. Together with the USCIS successor rule, official coverage is widening on paper.

Redundancy within 12 to 24 months is not a forecast: PERM Tracker already covers the lookup and history parts. The H-2A application form is also under revision (FR doc 2025-23127), so published fields could change (SPECULATION).

I found no dated event in the next six months that makes a launch timely. The next quarterly file is probably due around February 2027 (INFERENCE).

## 6. Risks

- **Accusation risk.** Roughly one in six ordinary employers would trip the same test. Publishing such links beside the word "debarred" would imply wrongdoing the data do not support, even with neutral wording.
- **Personal data.** Many filers are sole proprietors, and the most useful fields are personal contact details.
- **Small numbers.** Three current leads cannot sustain a quarterly product.

## 7. Verdict, size and scores

**KILLED.** What stands is a contribution of days:
1. Tell PERM Tracker or Visa Employer Watch that H-2A files carry employer tax IDs from FY2024, which would improve name-only matching.
2. Optionally publish the comparison method and null result as a short note, useful to a reporter tempted to repeat the 2023 count.

Strongest honest headline: "Banned H-2A employers share phones and addresses with other approved employers about as often as never-banned ones do." That is a caution, not a news story.

| Criterion | Score | Reason |
|---|---|---|
| Impact | 2 | Few leads, no better than background |
| Gap | 2 | Lookup and history served; the open part has little value |
| Recognition | 2 | Story ran in 2023; the update is a null |
| Adoption | 2 | No request found; a free alternative exists |
| Sophistication | 3 | Real entity matching with a control group |
| Feasibility | 5 | Core test took under a day |

Weighted: 2.25, below the leader's 3.34.

## 8. What was not checked

- Violation Tracker (403 to a plain request) and Texas RioGrande Legal Aid (robots.txt names AI crawlers, so not opened). AmericanHort's letter was not opened for the same reason.
- State contractor-licence systems, the federal farm labor contractor registers, and the full housing addendum files.
- The full Wage and Hour file (needs a registered key), so PERM Tracker's completeness and match accuracy were not audited. I opened one H-2A grower page there, not a labor contractor's.
- Whether the Data Liberation Project's December 2024 Wage and Hour request produced data.
- OpenAlex (daily quota exhausted) and Semantic Scholar (no output), so academic coverage is thin. No new non-U.S. search was run.
- The near-name matches were not reviewed by hand.

## 9. Search log

- WebSearch, 7 of 8: debarred contractors under new names; advocate comments on successors; newsroom analyses in 2026; violation lookup tools; legal-aid tracker; nonprofit and university trackers; status of the rescission rule.
- Firecrawl, 2 of 3: debarred but approved under another name; Investigate Midwest 2026. The second surfaced PERM Tracker.
- GitHub, 9 searches: six repository, two code, one issue; plus direct reads of repository records.
- Other: Federal Register API, reginfo.gov, Crossref, arXiv, Zenodo, Harvard Dataverse, Hugging Face, NSF awards, USAspending, data.gov, Hacker News.
- Access limits: DOL news release and GAO product page returned 403 today; for GAO I relied on the first analyst's saved copy.
- Downloads: about 153 MB. FY2025 and FY2026 files and the expired list were reused from the first review.
