# D24: New programmes starting in 2027 and useful tools whose keepers have gone

Date: 2026-12-21. Labels: VERIFIED means opened today at the URL given. SEARCH EXCERPT means read only in a search result. INFERENCE and SPECULATION are the author's own.

**Result in brief.** Three candidates survive, none of them clean. The strongest on paper (D24-03) was not tested, because the check stopped before its data files were opened. The other two have exact start dates in 2027 but are short releases, not main projects.

## How the search was run

The search for part 1 went through the Federal Register for final rules with 2027 dates, then read the rule text rather than summaries. The search for part 2 started from the federal data terminations tracker kept by dataindex.us (375 entries, last updated 5 October 2026), then checked each promising loss for a successor on GitHub, in the literature and in the press. About 30 leads were considered.

### D24-01. First public figures on Medicaid home-care waiting lists, delays and critical incidents (9 July 2027)

**Problem.** States may cap home-care waivers for disabled and older people, so people wait. There has been no required, comparable public record of how many wait, how long, or whether reports of harm are investigated on time.

**What becomes public, when, and in what form.** VERIFIED in the final rule (Federal Register document 2024-08363, 10 May 2024, https://www.federalregister.gov/documents/2024/05/10/2024-08363/medicaid-program-ensuring-access-to-medicaid-services):
- Section 441.311 requires each state to report yearly: the number of people on each waiver list, whether they are screened for eligibility, the average wait of new enrollees, the time from approval to first service, the share of authorized hours delivered, and the share of critical incidents investigated, resolved and corrected within the state's own time limits.
- Section 441.313 requires each state to post the results on one website, and requires CMS to post them too, beginning three years after 9 July 2024. Managed-care contracts follow at their first rating period after that date.
- No file format is prescribed in the passages read. INFERENCE: expect PDFs and web tables that differ by state.

**Written request and hand work.**
- VERIFIED: in the same rule, CMS reports that commenters said inconsistent state reporting makes it hard to form a clear picture of how many people wait and how many are eligible. CMS also says it had never required states to submit waiting-list information.
- VERIFIED: KFF collects the numbers by surveying state officials. Its 2026 note is based on its 24th survey, answered from April to August 2026. It counts almost 650,000 people on lists in 40 states, up about 7 percent, with an average wait of 34 months (https://www.kff.org/medicaid/a-look-at-waiting-lists-for-medicaid-home-and-community-based-services-from-2016-to-2026/).
- KFF also says it is unclear whether the 2027 reports will fix the comparability problem. That is the opening, and also the warning.

**Status in December 2026.** VERIFIED: a February 2026 CMS bulletin postpones enforcement of the related grievance-system duty to 31 December 2027 (https://www.medicaid.gov/federal-policy-guidance/downloads/cib02262026.pdf). CMS's own timeline still lists website transparency, incident results and waiting lists under 2027 (https://www.medicaid.gov/medicaid/downloads/high-level-timeline-view.pdf). No postponement of the website duty was found, but the search was limited.

**Existing solutions.** KFF's survey and State Health Facts tables are the incumbent for list size. Nobody was found preparing to collect the new incident and delay measures. GitHub showed only one-state California tools.

**Product and honest size.** A dated archive of every state's posting, a table with each state's definitions beside its numbers, and a list of what each state has not posted. This is a SHORT_RELEASE repeated yearly. It could grow if the waiver applications (enrolment limits, incident rules) were also extracted; that was not tested.

**First users.** State disability councils, protection and advocacy organizations, Medicaid researchers, health reporters. INFERENCE: none was found asking for this specific tool.

**Headline.** "States must now say how long disabled people wait for home care. Here is what they posted, and what they left out."

**Biggest risk.** CMS delays the duty, or posts a tidy national file itself, which the rule requires it to do. KFF could absorb the rest.

**Small test.** Not run; nothing is due until July 2027.

**Scores.** Impact 4 (large population, serious harm). Gap 3 (KFF covers list size; CMS must publish). Recognition 3. Adoption 4. Sophistication 3. Feasibility 4. Weighted 3.40.

### D24-02. Lot-by-lot heavy-metal results for prenatal vitamins (1 January 2027)

**Problem.** A California law makes brands publish arsenic, cadmium, lead and mercury results for every lot of prenatal multivitamin. The results will sit on separate brand sites in different units, and may be taken down after the product expires.

**What becomes public, when, and in what form.** VERIFIED in the Assembly committee analysis of SB 646 (hearing of 15 July 2025, https://aesm.assembly.ca.gov/media/871) and a law-firm summary of the enacted law (https://www.venable.com/insights/publications/2026/01/california-enacts-heavy-metal-testing-requirements): from 1 January 2027 brand owners must post each lot's levels with the supplement facts, without asking for a lot number, UPC or proof of purchase, and keep them up for the shelf life plus one month. The state health department gets results only on request. The enacted text itself was not opened (see access limitations).

**Written request and hand work.**
- VERIFIED: the committee analysis quotes a joint letter from the regional obstetricians' college, the Environmental Working Group and Unleaded Kids asking for this disclosure. They asked for the law, not for a combined table.
- VERIFIED: for the similar baby-food law, a 2026 paper extracted 1,362 products from nine manufacturers' sites in September 2025, because only nine of the 16 brands it checked gave results without a product code (https://doi.org/10.18332/pht/225400).
- VERIFIED: a September 2026 preprint describes harvesting 13,076 baby-food lots from 32 brands across "dozens of incompatible per-brand portals" (metadata at https://api.datacite.org/dois/10.5281/zenodo.22232399). Its author affiliations are private companies. It says its data archive is deposited separately and not yet active.

**Existing solutions.** The baby-food half is therefore largely taken. No combined prenatal table was found. Consumer Reports tested 17 prenatal products in 2026 (SEARCH EXCERPT).

**Small test (VERIFIED, run today on three brands).**
- New Chapter posts a three-page PDF created 23 April 2026. It holds 164 lots of 12 products, in parts per million, but only 43 distinct sets of results. Many lots share one test, so lots cannot be treated as independent samples.
- SmartyPants posts 63 lots in page tables, also in parts per million.
- FullWell posts one PDF per lot, in micrograms per capsule and per daily serving.
- Parts per million cannot be compared with micrograms per serving unless the serving weight is known. Joining product labels is the real work.
- Nature Made currently offers a lookup by lot or product. Its page says results stay until one month after expiry.

**Product and honest size.** A dated archive plus a unit-converted table with detection limits and shared tests marked. SHORT_RELEASE with light upkeep.

**First users.** Prenatal-care clinicians, supplement researchers, consumer groups, state enforcement staff.

**Headline.** "Prenatal vitamin makers must now publish metal results. We put them in one table."

**Biggest risk.** Causing needless alarm. VERIFIED: a 2025 study of 47 products found measurable lead in 68 percent, but none above the pharmacopeia limits (https://doi.org/10.1016/j.ajcnut.2025.04.013). A trade group's handout warns that patients may stop taking supplements. A careless ranking could do harm, so the table would need a clinician's review. The law's sponsors could also publish their own table within weeks.

**Scores.** Impact 3. Gap 3. Recognition 4. Adoption 3. Sophistication 3. Feasibility 5. Weighted 3.35.

### D24-03. EPA's neighbourhood cancer-risk estimates for air pollution, dropped in 2026

**Problem.** VERIFIED: EPA published national estimates of cancer risk from toxic air pollutants from 2002. The latest release, for 2021, has emissions and concentrations but no risk estimates. EPA's page still says the programme provides risk analyses every year (https://www.epa.gov/AirToxScreen, updated 30 November 2026).

**Written request and users.**
- VERIFIED: the Federation of American Scientists described the loss on 17 August 2026 and named a user, New Jersey's permit-review mapping tool (https://fas.org/publication/cancer-risk-still-there-even-if-data-isnt/).
- VERIFIED: Grist, republished by Government Executive in August 2026, quotes researchers and advocates at the Union of Concerned Scientists, Air Alliance Houston and Moms Clean Air Force who use the estimates and say the public will struggle without them (https://www.govexec.com/management/2026/08/epas-cancer-risk-data-has-gone-dark/415473/). EPA did not explain the omission to the reporter.
- VERIFIED: a 14 December 2026 report says a sister product, the Risk-Screening Environmental Indicators model, has not been updated since 2024 and that EPA has no immediate plan to publish the 2023 and 2024 scores, citing unnamed people (https://www.insurancejournal.com/news/national/2026/12/14/895696.htm).

**Existing solutions.** One GitHub project (jp-signum/air-tox-screen, created 8 September 2026, last change 16 September, no stars) says it archives the 2017 to 2020 assessments and plans an open rebuild. Its description does not mention 2021 risk estimates. No other successor was found, but the check was short. Public Environmental Data Partners and Fulton Ring have rebuilt other lost tools and are the likeliest to take this up.

**Product and honest size.** Possibly a MAIN_PROJECT: a documented, independently reviewed continuation of the public estimates. INFERENCE: it would need an air-toxics scientist as reviewer from the start, because the numbers describe health risk near named places.

**First users.** State environmental agencies, community groups, environmental health researchers, reporters.

**Headline.** "EPA stopped publishing cancer risk from air pollution. An open version is back." The loss itself has already been reported.

**Biggest risk.** A larger group gets there first, EPA resumes, or a solo developer's figures are not trusted.

**Small test.** NOT RUN. The 2021 files, their size, their terms of use and the feasibility of continuing the estimates were not examined. The scores are provisional.

**Scores.** Impact 4. Gap 3. Recognition 4. Adoption 4. Sophistication 4. Feasibility 3. Weighted 3.70, low confidence.

## Leads looked at and dropped

| Lead | Reason |
|---|---|
| Coal-ash facility evaluation reports, due on utility websites by 9 February 2027 | Exact date confirmed (rule 2026-02599), but EPA proposed on 13 April 2026 to rescind the whole requirement (2026-07061). Two nonprofits already keep a database of utility filings. Watch list. |
| Yearly state drinking-water monitoring data sent to EPA from 2027 | Confirmed in rule 2024-10919. No commitment to publish the data was found in the passages read. Watch list. |
| New fire-incident system (NERIS) replacing NFIRS | Public incident layers exist, and an open dashboard already joins them to 1980–2025 history. |
| HospitalInspections.org | Alive; last updated February 2026, funded by a journalists' association. |
| Hospital accreditor oversight rule | Only accreditors' correction plans become public; survey reports do not. |
| AHRQ Compendium of U.S. Health Systems | Not shown to be orphaned: files were added in September 2025 (SEARCH EXCERPT). 2016–2023 is archived. |
| HIFLD infrastructure layers | Rebuilt by Fulton Ring and Public Environmental Data Partners. |
| Billion-dollar disasters; Future Risk Index | Rebuilt by Climate Central and Fulton Ring. |
| FPDS contract search | Commercial and official replacements exist (SEARCH EXCERPT). |
| FEMA field-assessment system | Internal system; not reachable from outside. |
| ERIC education index | Contract problem at a library service, not a gap one person can fill. |
| Demographic and Health Surveys | Outside funding found by the former contractor. |
| Drug Abuse Warning Network | Ended; it needs hospital records. |
| Pregnancy survey (PRAMS) | States still collect; combining them needs restricted data. |
| Federal officer misconduct database | Closed; records were never public. |
| Agricultural Labor Survey; food-security supplement; school surveys | Primary surveys; one person cannot replace them. |
| Consumer complaint narratives | Already killed as K14. |
| Unemployment claims data rule | Data goes to federal officials, not the public. |
| Event-contract reporting to the CFTC, effective 29 January 2027 | Appears to be reporting to the regulator (title only read). |
| No Surprises Act arbitration registry | Built for disputing parties; public access was only raised for comment in the passage read. |
| Baby-food metal results | A 13,076-lot preprint already exists. |
| Home-care grievance systems | Enforcement postponed to the end of 2027. |
| LTCFocus; SkyTruth Alerts; OpioidSettlementTracker | Site rules exclude AI crawlers; not opened, status unknown. |

## Access limitations

- The check on D24-03 stopped early: a safety filter interrupted the session at that point, and that line of work was not resumed.
- LegiScan and CalMatters Digital Democracy returned browser challenges, and California's legislative site disallows crawling, so the enacted SB 646 text was not read.
- Consumer Reports advocacy, the Environmental Working Group and GAO refused requests (403 or access denied).
- AHRQ's compendium page returned a 202 status with no content.
- Zenodo's rules disallow its API path. Two API requests were sent in the same step that first read those rules, and one of them returned search results. No further API requests were made; a later page request timed out. The preprint was read only as DataCite metadata.
- Hacker News queries returned nothing usable.

## Search log

- Web search: 9 of 11 calls. Firecrawl search: 3 of 4 calls, no scraping. GitHub: about 23 calls.
- Federal Register API: about 25 queries; eight documents fetched as full text and searched by keyword, not read end to end.
- Other sources: OpenAlex, Europe PMC, DataCite, Internet Archive CDX, dataindex.us, and the pages cited above.
- Not searched: state statutes other than SB 646, court and corrections programmes starting in 2027, the unified agenda itself, and orphaned tools outside the federal tracker. Coverage of older, local and specialist tools is thin.
