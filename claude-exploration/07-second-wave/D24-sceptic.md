# D24 sceptic's review

Date: 2026-12-21. Labels: VERIFIED means opened today at the URL given. INFERENCE and SPECULATION are the author's own. One candidate stands, one is wounded, one is killed.

## D24-03. EPA's neighbourhood cancer-risk estimates. Verdict: STANDING

**Were the requests real.** Both, and both opened today. The Federation of American Scientists piece of 17 August 2026 states that for the 2021 release only raw emissions and concentration data are downloadable, that this is the first year in nearly 25 that risk estimates were omitted, and that there was no public notice or comment. It names New Jersey's EJMAP permit-review tool as a user (https://fas.org/publication/cancer-risk-still-there-even-if-data-isnt/). The Grist piece republished by Government Executive quotes a researcher at the Union of Concerned Scientists, a research and policy director at Air Alliance Houston and a public health manager at Moms Clean Air Force, all describing their use of the estimates; an EPA spokesperson said only that emissions and concentration data will continue to be posted and did not address the risk figures (https://www.govexec.com/management/2026/08/epas-cancer-risk-data-has-gone-dark/415473/). VERIFIED: EPA's own page still describes AirToxScreen as providing updated data and risk analyses annually (https://www.epa.gov/AirToxScreen, read today).

**Who already does it.** Still only one repository: jp-signum/air-tox-screen, created 8 September 2026, last pushed 16 September, zero stars. VERIFIED from its README: it archives the 2017 to 2020 assessments and says the 2020 tool is the data source; it does not mention 2021 or recomputing risk. GitHub searches on airtoxscreen, air toxics risk screening and NATA returned only a Bay Area permit calculator and a 2021 Oregon map of 2014 NATA data. One web search found no published independent 2021 risk figures. INFERENCE: Public Environmental Data Partners and similar groups remain the real competitive risk, as the Grist piece notes that organisations have recreated other lost EPA tools.

**Data access checked, and this is the finding the scout missed.** VERIFIED today: the 2021 inputs are fully public on EPA's own file server, which serves no robots.txt (404), at https://gaftp.epa.gov/Air/Multipollutant_Platform/2021/. It holds block-level ambient *and exposure* concentration summaries, thirteen regional xlsx files each of 254 MB to 932 MB per measure; per-pollutant files by region; emission summaries; and a Supplemental_Data_Documentation folder with the 2021 technical support document, a 29 MB exposure-factors file and a HAPEM8 memo. The README states that rows are blocks and columns are pollutants. The 2020 assessment publishes both the same exposure concentrations and EPA's own risk results at https://gaftp.epa.gov/rtrmodeling_public/AirToxScreen/2020/. INFERENCE, and the reason this survives: a builder can reproduce EPA's published 2020 risk numbers from EPA's published 2020 exposure concentrations, show agreement, and then apply the identical pipeline to 2021. That converts "a solo developer's health figures are not trusted" from the fatal objection into a validation exercise with a published answer key. NOT VERIFIED: that EPA's dose-response values for 2021 are posted as a machine-readable table; the 2020 results page did not link one, and the values are believed to sit in the technical support document, which was not opened.

**Size.** Roughly 10 GB of very large xlsx across two years, 180 pollutants and about 8 million blocks, plus a validation pass and a reviewer. That is real data engineering, not a count. It is also, at bottom, a join and a multiplication against a lookup table, so the write-up must lead with the validation, not the arithmetic. Honest size: MAIN_PROJECT at the low end.

**Has the story been told.** The loss has, twice. The restoration is a second, smaller story.

**The version that stands.** A validated, independently reviewed reconstruction of block-level cancer risk for 2021, published with the 2020 reproduction as evidence, as open data plus a simple lookup, with a named air-toxics reviewer and prominent limitations.

**Scores.** Impact 4, gap 4, recognition 3, adoption 4, sophistication 4, feasibility 3. Weighted 3.70. Recognition cut from the scout's 4 because the loss itself is already reported.

**Cheapest decisive test.** Download one region's 2020 exposure-concentration file and the matching 2020 cancer-risk file, extract the dose-response values from the technical support document, and check whether a recomputation reproduces EPA's published risk for that region. One weekend. If it reproduces, the project is credible; if it does not, the project is dead.

## D24-01. Medicaid home-care waiting lists. Verdict: KILLED

**Were the requests real.** Partly. VERIFIED in the rule text that commenters said inconsistent state reporting obscures how many people wait, and VERIFIED that KFF's 2026 note, from its 24th survey answered April to August 2026, says it is unclear whether the 2027 reporting will address the comparability problems it lists. But nobody asks for this tool.

**What kills it.** VERIFIED in the rule text (https://www.federalregister.gov/documents/2024/05/10/2024-08363/medicaid-program-ensuring-access-to-medicaid-services): 441.313(b) obliges CMS itself to publish the same results on its own website, and 441.311(d) requires states to report "in the form and manner, and at a time, specified by CMS". VERIFIED in the same text: CMS says it will put the reporting template out for comment under the Paperwork Reduction Act. So the premise of fifty incomparable postings is an assumption about a template that does not exist yet. VERIFIED: the reporting duty starts 9 July 2027, and CMS has already pushed two neighbouring duties back, the fee-for-service grievance system to 31 December 2027 (https://www.medicaid.gov/federal-policy-guidance/downloads/cib02262026.pdf) and interested-parties groups to 2029. Nothing is available in bulk today, nothing can be tested, and the first data is seven months away. A proposed rule of 10 November 2026 on cutting administrative requirements was checked and does not touch 441.311 or 441.313.

**Size.** NONE as a project to start now. Scores for the archive-and-compare version: impact 4, gap 2, recognition 2, adoption 3, sophistication 2, feasibility 3. Weighted 2.65.

**Cheapest decisive test.** Watch for the Paperwork Reduction Act notice carrying the reporting template. If it prescribes one format, the idea is gone; if it leaves definitions to states, revisit in late 2027.

## D24-02. Prenatal vitamin lot results. Verdict: WOUNDED

**Were the requests real.** VERIFIED: the Assembly analysis of SB 646 quotes a joint argument in support from the American College of Obstetricians and Gynecologists District IX, the Environmental Working Group and Unleaded Kids, and confirms that results must be public without a UPC, lot number or proof of purchase, and that nutrient levels must appear on the same page (https://aesm.assembly.ca.gov/media/871). They asked for the law, which passed. That is not a request for a table.

**Who already does it.** The playbook exists and belongs to others. VERIFIED: the baby-food paper extracted 1,362 products from the nine of sixteen brands whose results were reachable without a product code (https://www.publichealthtoxicology.com/Risk-interpretation-of-arsenic-lead-cadmium-and-mercury-reported-in-US-baby-foods,225400,0,2.html), and the September 2026 preprint harvested 13,076 lots from 32 brands and partitioned lead variance within and between products (https://api.datacite.org/dois/10.5281/zenodo.22232399). Consumer Reports tested 17 prenatal products in 2026 with its own laboratory. INFERENCE: the teams that built the baby-food datasets are better placed than a solo developer to repeat the exercise for prenatals, and have said why lot-level variance matters.

**Likely finding.** Probably null. A 2025 study of 47 products found measurable lead in 68 percent but none above pharmacopeia limits; Consumer Reports reported trace metals in three of seventeen. A null result is honest and unremarkable.

**The version that stands.** A dated archive and unit-converted lot-level table for California-covered prenatal multivitamins, with detection limits and shared test certificates marked, released as open data with a clinician's note, and no ranking. A few weeks, not months: CONTRIBUTION.

**Scores.** Impact 2, gap 2, recognition 3, adoption 3, sophistication 2, feasibility 5. Weighted 2.50.

**Cheapest decisive test.** In mid-January 2027, check twenty brands for a public page. If fewer than half post without a lot number, the table is too incomplete to publish; if the baby-food authors announce a prenatal extension, stop.

## Search log

Web search 5 of 7 calls, Firecrawl 0 of 2, GitHub 5 of 12. Opened with curl and read as text: the FAS and Grist/GovExec articles, EPA's AirToxScreen, methods, 2020 results and 2021 platform pages, four EPA file-server directory listings and the 2021 README, the 2024 access rule full text, the 10 November 2026 proposed rule full text, the April 2026 quality measure notice, the February 2026 CMS bulletin, the CMS detailed timeline, the KFF 2026 waiting-list note, the SB 646 committee analysis, the baby-food paper and the preprint's DataCite metadata. Robots.txt read first for every site; gaftp.epa.gov serves none. Access limitations: a law-firm summary of SB 646 returned a 403 and was not read; reginfo.gov returned a redirect and the Paperwork Reduction Act docket was not searched; EPA's dose-response values were not located today. Downloads about 7 MB.
