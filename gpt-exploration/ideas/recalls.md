# Do the recall headline, instructions and database describe the same thing?

**First experiment.** Build an open, read-only checker for the people who verify and publish device recall information. The initial output is a short list of questions that a human can resolve. Never advise someone whether to use a device.

## 1–4 · Problem, evidence, current work and bottleneck

**Verified example.** In the version reviewed, a [Medical Action Industries epidural kit bulletin](https://www.fda.gov/medical-devices/medical-device-recalls-and-early-alerts/epidural-kit-correction-medical-action-industries-issues-correction-epidural-kits-containing-spectra) on FDA's site names lidocaine in the headline. Its action and reason sections discuss sodium chloride. FDA's [two database records for event 99613](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfres/res.cfm?event_id=99613&start_search=1) also describe sodium chloride. One person reading the headline and another searching a catalog could follow different terms. Only the wording and linked records are verified. We do not know whether anyone was confused, whether the publisher has since edited it or whether an actual safety incident resulted.

A second comparison shows why judgment matters. The bulletin table lists 16 model, identifier and lot combinations. [Record Z-3106](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfres/res.cfm?id=221992) and [record Z-3107](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfRes/res.cfm?id=221997) together list 19. The three extra lots were dated to expire before the firm's July 23, 2026 initiation. The date pattern could explain the difference. Treat it as context for the reviewer. [Inputs and calculation](../checks/README.md).

**Institutional evidence.** [GAO's 2026 review](https://www.gao.gov/products/gao-26-107619) identified weaknesses in recall oversight, including resource constraints. [Stakeholders described inconsistent communication](https://www.gao.gov/assets/gao-26-107619.pdf#page=33). The [Association for Health Care Resource & Materials Management](https://www.ahrmm.org/system/files/media/file/2021/10/UDI-Recall-Impact-Supporting-Information.pdf#page=24) documented inconsistent manufacturer communication and the burden of reconciling notices. [JAMA Internal Medicine](https://jamanetwork.com/journals/jamainternalmedicine/fullarticle/2804635) studied device identifiers in Class I notices. These sources establish a broader coordination problem. None estimates the rate of headline conflicts.

**Workflow.** A manufacturer contacts affected customers. FDA may publish an [early alert](https://www.fda.gov/medical-devices/medical-device-recalls-and-early-alerts/what-early-alert) and subsequently classify and update an event. Supply teams check the letter, identifiers, purchase and kit information, then coordinate a response. [ECRI](https://home.ecri.org/pages/vendor-notice-report) also accepts vendor notices from facilities. A public reviewer works with a subset of that trail. A hospital may already have better information than the public.

**Inference.** Different publication times, supplier and kit names, several recall numbers per event, and lists buried in attachments make text comparisons noisy. The first commercial question is whether a reviewer outside an existing system can save time or get a public clarification issued.

## 5–7 · What to build, for whom, and from what

**Hypothesis.** A device safety analyst, quality specialist or editor would use a weekly file showing exactly where two official representations disagree. Start with three checks.

1. Compare component identity in the title, action section and linked device description. Keep context and separate issues involving multiple components.
2. Compare the set of model, device identifier and lot triples between tables and database records. Carry dates and distinguish kit IDs from component IDs.
3. Distinguish an expanded product list from a classification change. A [December 17 guidewire update](https://www.fda.gov/medical-devices/medical-device-recalls-and-early-alerts/vascular-guidewire-recall-heraeus-medical-components-removes-vascular-guidewires) explicitly distinguished a change in scope from unchanged recommendations.

Each result contains the three text locations, stable IDs, observed dates, links, reason for review and a disposition field. Use states such as explained difference, clarification requested, corrected and insufficient evidence. Never declare a list complete. Disallow inference from a missing match.

| Input | Use and access |
|---|---|
| [FDA serious recalls and early alerts](https://www.fda.gov/medical-devices/medical-device-safety/medical-device-recalls-and-early-alerts) | HTML, linked tables, manufacturer material and timeline. Selected high-risk communications. Some links are mutable or point to PDFs. It is not a census of all recalls. |
| [CDRH event example](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfres/res.cfm?event_id=99613&start_search=1) · [30 pre-linked cases](../checks/validation-set.csv) | One event can contain multiple record numbers, sometimes across pages. Follow links to the record before extracting lots. A single number in the sample is a starting point. |
| [openFDA API](https://api.fda.gov/device/recall.json?limit=1) · [field definitions](https://open.fda.gov/fields/devicerecall_reference.pdf#page=1) · [bulk download](https://open.fda.gov/apis/device/recall/download/) | [Weekly updates](https://open.fda.gov/apis/device/recall/), old records may change. Use [a free key and published limits](https://open.fda.gov/apis/authentication/). Archive observations and never infer a manufacturer contact date from FDA publication. The pilot used the public webpages. API requests could not be verified in this workspace. |
| [AccessGUDID lookup](https://accessgudid.nlm.nih.gov/resources/developers/v3/device_lookup_api) | Cross-check a device identifier and model when present. It does not reveal a hospital's inventory, all component relationships or a complete lot list. |

## 8–9 · Competitive test

| Substitute | What it already does and why this matters |
|---|---|
| FDA | [Enforcement Report history](https://www.fda.gov/safety/enforcement-reports/enforcement-report-history-feature) shows changes to description, reason, code information and classification. Links to related recalls also exist on individual bulletins. Drop generic alerts, version tracking as a product, and simple supplier graphs. |
| Commercial | [Oracle Content Curation](https://docs.oracle.com/en/cloud/saas/readiness/scm/25a/inv25a/25A-inventory-wn-f35140.htm) explicitly verifies data, tracks updates and handles duplicates. [NotiSphere](https://www.notisphere.com/providers) handles supplier communications and acknowledgment. [SxanPro](https://www.sxanpro.com/press/sxanpro-and-notisphere-partner-to-remove-recalled-products-from-hospital-inventories) matches scanned products. [Symmetric](https://www.symmetrichealthsolutions.com/blog/class-i-recalls-6-steps-to-quickly-find-affected-components-before-they-reach-a-patient) describes tracing kit contents. These are strong substitutes inside hospitals. |
| Other developers and public code | [MedTech Watch](https://medtech.watch/guides/monitor-medical-device-recalls) describes record change monitoring. [OpenFDA Insights](https://github.com/sidscorp/openfda-insights) combines recall search and device identifiers. [ClinicaLister](https://www.clinicalister.com/data-sources/fda-device-recalls) monitors device-related changes. Search and an LLM summary add little. |
| Academic | The [UDI study](https://jamanetwork.com/journals/jamainternalmedicine/fullarticle/2804635) measures missing identifiers. [European researchers](https://pmc.ncbi.nlm.nih.gov/articles/PMC11618595/) have collected and classified safety notices across authorities. Replicating their aggregation has weak novelty. |
| Nonprofit and investigative | [ECRI's alert operation](https://home.ecri.org/blogs/ecri-news/fda-expanded-its-early-alert-pilot-communication-program-for-medical-devices) and [ICIJ's international database](https://medicaldevices.icij.org/p/the-database) cover surveillance and investigative search. Ask what checks they already perform privately. |
| International | [UK MHRA guidance](https://www.gov.uk/guidance/effective-field-safety-notices-fsns-guidance-for-manufacturers-of-medical-devices) covers notice content and tracing. [German BfArM example](https://www.bfarm.de/SharedDocs/Kundeninfos/DE/12/2024/25523-23_kundeninfo_de.pdf?__blob=publicationFile#page=2) illustrates a structured action format. Do not assume that foreign instructions or affected products equal the U.S. ones. |

The plausible advantage is a **publicly reproducible comparison across the bulletin, its own sections and the structured event**, including the source evidence and published correction outcome. I could not verify that an incumbent exposes that full workflow publicly. Private functionality may already be better. Ask an Oracle or ECRI user to replay the same cases before investing.

## 10 · Feasibility

Allow **7–10 weeks at 8–10 hours/week**, starting only after the [48-hour test](../experiment.md).

- Weeks 1–2. Python HTTP client with caching, HTML section extraction, timestamped originals, event and product reference tables in SQLite. Start with HTML. Keep cross-page dates separate.
- Weeks 3–5. Parse model and lot sets while preserving leading zeros, package levels and ranges. Store evidence as exact source spans. Use PDF table extraction for one common layout. Abstain on scans, negation, unclear scope and multiple unmatched components.
- Weeks 6–7. Add a side-by-side reviewer page, human dispositions, CSV export, version replay and regression cases. Never generate replacement instructions.
- Weeks 8–10 if warranted. Try a second product family and have independent reviewers label unseen events. Use static historical examples for demonstration. No patient data or hospital records.

For a few hundred pages per month, budget **$0–35/month** for scheduled jobs, private storage and a small demo. Laptop-only replay costs little. Paid subject-matter review, a commercial data license or 24/7 operations would change the economics.

## 11 · How to get five professionals to actually use it

Recruit two hospital recall coordinators through [AHRMM chapters](https://www.ahrmm.org/ahrmm-affiliated-chapters), one device identifier specialist through the [Learning UDI Community](https://www.ahrmm.org/resources/learning-udi-community), one manufacturer regulatory affairs reviewer via [RAPS New Jersey](https://www.raps.org/group/new-jersey-chapter.html), and one ECRI safety analyst. Prospects only. Approach 12–15 people with a historical, one-page comparison. Request a timed replay, ask what their incumbent already surfaced and offer a second packet in their preferred format. Count actual repeat use. Do not start with FDA procurement.

## 12–14 · Public release, outcomes and failure

Publish the parser, anonymized reviewer decisions, false positives, a before-and-after source comparison and a timeline of publisher-confirmed changes. Report any suspected discrepancy privately to the relevant publisher for verification before spotlighting it. Keep examples historical and preserve corrections. An independent researcher can use the corpus even if a hospital declines.

Track review minutes per event against the best existing workflow, proportion of flags warranting clarification, extraction coverage, missed material differences in a manually reviewed sample, reviewer disagreement, repeated use and acknowledged corrections. Report confidence limits once the sample supports them. Do not estimate prevented injuries.

**Stop** if the only repeatable result is publisher-specific typos, users find the differences trivial, the incumbent catches them sooner, or maintaining scope requires private supplier files. One credible discrepancy is enough for a discussion. A sustained product needs recurring demand.
