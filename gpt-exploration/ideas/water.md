# Can a reviewer trace a school water retest to the right outlet?

**Recommendation · run the weekend test.** Start in New York. One engineer can work from posted reports, a regional service agency can use the output across districts, and there is an inexpensive way to discover that nobody needs it.

## 1–4 · Problem, evidence, current work and bottleneck

**Verified.** One retest in a New York district has a short code ending in 48. Two earlier samples have that code with different qualifiers for sink and spray. The [initial table](https://files.smartsites.parentsquare.com/4520/2025_lead_table_cva_1.pdf) and [follow-up](https://files.smartsites.parentsquare.com/4520/2025_lead_table_retest.pdf) make the issue visible. The [district](https://cvalleycsd.org/309230_2) reports that the drinking outlets it retested were below the threshold. The ambiguity is about tracing identifiers across documents. It says nothing adverse about the district's handling of water.

The [New York State Comptroller's December 2025 audit](https://www.osc.ny.gov/local-government/audits/school-district/2025/12/31/school-districts-lead-water-testing-and-reporting-2025-ms-2) examined selected locations across 21 districts. Of 6,431 outlets identified, 418 could not be matched to a district result because records were unavailable. A separate 1,867 were unsampled or improperly exempted. Only one district had a complete sampling plan. This is a selected audit, not a statewide estimate. The pilot district was selected independently. Its four exceptions are a different measure from those 418.

[NY Health Department instructions](https://www.health.ny.gov/environmental/water/drinking/lead/docs/sampling_plan_template_instructions) call for matching school outlet IDs on the sampling and remedial plans. [Its process guide](https://www.health.ny.gov/environmental/water/drinking/lead/docs/sampling_remediation_overview.htm) distinguishes applicable outlets, restrictions and actions. Staff inventory fixtures, arrange sampling, reconcile lab IDs and local IDs, record responses and report. A [Buffalo report](https://www.westminsterccs.org/wp-content/uploads/2025/12/2025-Lead-Testing-Report.pdf#page=15) illustrates why a blank retest field cannot mean the same thing for signage and replacement. The [official district guidance](https://www.health.ny.gov/environmental/water/drinking/lead/lead_testing_of_school_drinking_water.htm) governs decisions.

**Inference.** Each district or contractor may understand its own codes. An outside reviewer reconstructing old records after a lab, staff or format change may spend hours recovering that context. We have evidence of failures and ambiguous records, no measurement yet of avoidable hours. Missing physical outlets require a walkthrough. Software cannot see them.

## 5–7 · Product, users and inputs

**Hypothesis.** A BOCES health and safety specialist or a district facilities director would take a printed exception list to the next review. For a second audience, a reporter could use it to ask a specific, fair question. County environmental health staff are potential validators. Start with the cross-district reviewer because the same skill is used repeatedly.

Build a local importer for posted sampling tables, lab result PDFs and remediation updates. For each proposed link show the two original rows, document dates, page links, reason and a place to record reviewer disposition. Export a CSV and a one-page question sheet. A useful item reads “Which outlet does retest container 70393869004 refer to? The earlier table distinguishes sink from spray.” An answer can confirm an alias, split a fixture or leave it unresolved. No inferred health status, public school score, map of rooms or automated compliance judgment.

| Public input | Use and limits |
|---|---|
| [2023–25 school data](https://health.data.ny.gov/Health/Lead-Testing-in-School-Drinking-Water-Sampling-and/rygk-rhum) · [JSON](https://health.data.ny.gov/resource/rygk-rhum.json?$limit=5) | Pick schools by BEDS identifier. School-level reporting is insufficient to link outlets. Socrata may throttle anonymous queries. |
| [2026–28 dataset](https://health.data.ny.gov/Health/Lead-Testing-in-School-Drinking-Water-Sampling-Inf/g9uy-32jy/about_data) · [JSON](https://health.data.ny.gov/resource/g9uy-32jy.json?$limit=5) | Monitor which schools have reported. The period is still in progress. Test schema independently. API examples are access routes, the pilot uses the PDF tables. |
| [Central Valley](https://cvalleycsd.org/309230_2) · [Victor](https://www.victorschools.org/departments/facilities-and-operations/vps-lead-testing-results) · [Homer](https://www.homercentral.org/cms/lib/NY50000631/Centricity/Domain/51/Homer%20Elementary%20-%20Parent_Staff%20Notification%20Letter.pdf#page=3) · [Westminster](https://www.westminsterccs.org/wp-content/uploads/2025/12/2025-Lead-Testing-Report.pdf#page=15) · [Orleans/Niagara](https://www.onboces.org/page/lead-in-drinking-water-test-results) | Examples of detailed public posts. Some contain plans or a single sampling round only. No uniform naming scheme. Do not obtain credentials or ingest private building plans. |

## 8–9 · Substitutes and the narrow case for switching

| Category | What already exists and what to test |
|---|---|
| Public infrastructure | [NY templates](https://www.health.ny.gov/environmental/water/drinking/lead/docs/sampling_plan_template_instructions), [state reporting](https://healthweb-back.health.ny.gov/environmental/water/drinking/lead/docs/hcs_smart_access_2026.pdf#page=21), [Massachusetts results](https://www.mass.gov/info-details/lead-and-copper-in-school-drinking-water-sampling-results). A well-maintained Excel key can solve the issue locally. Compare with Power Query plus the actual lab's crosswalk. |
| Commercial | [120Water's Indiana school program](https://www.120water.com/customer-stories/indianas-standardized-lead-sampling-in-schools-program) operated at scale. [OxMaint](https://oxmaint.ai/industries/education/lead-school-drinking-water-testing-cmms-remediation-tracking) advertises outlet tracking through retest. [TruePani](https://www.truepani.com/drinkingwatersampling) offers sampling services. Existing customers may already have the complete history. Ask for a demonstration using two legacy files and no original project setup. |
| Open source and independent teams | [City Bureau](https://github.com/City-Bureau/get-the-lead-out) already extracted lead results from Chicago school PDFs. The [Erdős team](https://github.com/Erdos-Projects/fall-2025-Lead-Testing-in-Schools) modeled New York school risk. PDF extraction alone is old work. |
| Academic | [Seven-state study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9528654/) analyzed initial measurements and program variation. Useful for sampling design. It does not validate our linkage rules. |
| Nonprofit and investigative | [NYPIRG](https://www.nypirg.org/lead-in-schools/) already maps state data and [Investigative Post](https://investigativepost.org/2026/09/17/nearly-half-of-schools-have-lead-contaminated-water/) has covered the issue. A statewide map would repeat existing work. Ask what follow-up they could not document. |
| Outside the U.S. | [Québec's French-language sampling files and corrective measures](https://www.quebec.ca/education/prescolaire-primaire-et-secondaire/administration-encadrements/infrastructures-scolaires/plomb-eau-ecoles) and [Ontario's guidance](https://www.ontario.ca/page/identify-control-excess-lead-drinking-water-schools-child-care-centres) show how standardization can remove some of the problem. Keep jurisdiction-specific rules separate. |

The potential advantage is **retrospective reconciliation of independently published, differently formatted files without requiring a new district system**. The audit does not prove this is the dominant source of missing records. If a service provider already produces these packets, contribute an importer or stop.

## 10 · Engineering and budget

At 8–10 hours per week, budget **6–8 weeks** for two document families, not statewide coverage. Weeks 1–2 build a source manifest, PDF layout extraction with cell coordinates, and table totals checked against the source. Weeks 3–4 use SQLite to partition by school, building and cycle, then match documented keys, preserve qualifiers and rank ambiguous alternatives. Use human-approved alias tables only. Weeks 5–6 build a local two-pane evidence viewer and export. Use the remaining time to test a held-out contractor format and collect corrections. Local OCR for scanned pages, with manual review of low-confidence cells. No paid model needed.

Assume hundreds of documents, a laptop and static distribution. **$0–25/month** for storage and a small hosted demo, excluding labor. Do not distribute full reports without checking reuse rights.

## 11 · Five first users

Request one 20-minute review from each of two safety specialists at [Erie 1 BOCES](https://www.e1b.org/our-services/management-services/health-safety-and-risk-management) and [Orleans/Niagara BOCES](https://www.onboces.org/page/safety-risk), two district directors through the [Niagara Frontier facilities chapter](https://nysschoolfacilities.org/niagara-frontier/), and one [NYPIRG analyst](https://www.nypirg.org/lead-in-schools/). Bring their public files already processed. Count a user only after they check a second packet or use an export in work. These are outreach targets, with no commitments. If only journalists engage, evaluate a one-off investigation separately.

## 12–14 · Public proof, measures and reasons to stop

Publish a redacted, reproducible sample showing which data formats break linkage and which small reporting changes prevent ambiguity. Include a versioned measurement protocol and a correction log. Let districts respond to any named case before publication. A headline can use counts of documents and independently confirmed links. It cannot imply exposure, missing tests or unsafe water.

Measure minutes per reviewed packet versus a spreadsheet, percentage of links confirmed correct, abstentions, coverage of eligible districts, and reviewer-accepted corrections. Report counts alongside percentages. Test across contractors and hold out entire districts. Longer term count verified record corrections and repeated use. Avoid extrapolating avoided poisonings.

**Stop** if the second document rarely exists, reporters are the only people who struggle, IDs already reconcile in the working spreadsheet, or the packet changes no action. See the [real replay](../pilot/README.md) and [48-hour decision](../experiment.md).
