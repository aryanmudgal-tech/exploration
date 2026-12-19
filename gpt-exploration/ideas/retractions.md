# Which pooled result actually used the retracted study?

**Highest technical and methodological risk.** Start with open numerical tables for one statistical method. A useful research tool is plausible. Broad unattended reanalysis would be irresponsible.

## 1–4 · Problem, evidence, workflow and bottleneck

A journal withdraws a trial. A systematic review might mention it in background, exclude it, or use its data in only one of six pooled estimates. A citation alert cannot distinguish those situations. An editor needs to know exactly which result needs checking.

**Verified.** A [2025 JAMA Internal Medicine analysis](https://pubmed.ncbi.nlm.nih.gov/40163084/) recalculated 166 affected meta-analyses. Statistical significance changed in 18. In 160 the new estimate was within the original confidence interval. A [larger 2025 BMJ analysis](https://pubmed.ncbi.nlm.nih.gov/40268307/) replicated 3,902 meta-analyses. The studies use different samples and methods. Do not pool their rates or infer that the direction of clinical guidance changed.

[Cochrane's 2026 policy work](https://www.cochrane.org/about-us/news/cochrane-strengthens-systems-manage-retracted-publications-its-published-reviews) includes identification, editorial assessment, author updates and work on automated notification. [Its guidance](https://www.cochrane.org/sites/default/files/uploads/PDFs/Guidance%20document%20to%20accompany%20flowchart%20to%20determine%20significant%20impact%20of%20study%20or%20studies%20with%20an%20associated%20retraction%20on%20a%20Cochrane%20Review%20-%20Final%20%281%29.pdf#page=5) considers multiple dimensions of influence. Authors and editors must resolve study identity, check which outcomes used it, then recreate models. One trial may have several articles. A retraction can concern one publication. Do not generalize by author name or remove a whole trial automatically.

**Inference.** Reconstructing the analysis and verifying a faithful rerun can be more expensive than finding the retraction. Actual author workflow may already be fast if RevMan files are available. The most plausible beneficiary is a methods editor who must independently verify someone else's update.

## 5–7 · A narrow tool and accessible inputs

**Hypothesis.** A journal statistical editor or evidence synthesis team would accept a reproducible verification file. Given an openly reusable review table, a retraction notice and a reviewer-confirmed mapping to a study row, produce a dependency list and an executable R script. First reproduce the published pooled estimate and interval using the declared method and full precision where available. Only then show a separate sensitivity analysis excluding the confirmed data. Record versions and reasons for abstention.

Example output for a hypothetical five-trial result would list the two articles mapped to the affected trial, the one affected endpoint, whether the published interval reproduced to its printed precision, and the four-trial sensitivity estimate. The editor decides whether any text needs to change.

| Input | Use and access |
|---|---|
| [Crossref documentation](https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/) · [Retraction Watch CSV](https://gitlab.com/crossref/retraction-watch-data/-/raw/main/retraction_watch.csv?ref_type=heads&inline=false) · [REST example](https://api.crossref.org/v1/works?filter=update-type:retraction) | Read original DOI, notice DOI, type and dates. Updated on working days. Verify against the publisher. Corrections and expressions of concern are separate events and less completely covered. |
| [PMC OAI-PMH](https://pmc.ncbi.nlm.nih.gov/tools/oai/) · [developer access](https://pmc.ncbi.nlm.nih.gov/tools/developers/) | Use permitted full text and structured tables only. Open web access does not guarantee permission to redistribute figures or supplements. Many forest plots are images with rounded estimates. |
| [BMJ data statement](https://www.bmj.com/content/389/bmj-2024-082068.full.pdf#page=11) · [author-linked OSF project](https://osf.io/ukg3j/) · [JAMA supplements, especially eTable 5](https://jamanetwork.com/journals/jamainternalmedicine/fullarticle/2831911) | Leads for external comparisons. The BMJ paper points to OSF. The project files could not be inspected here. Verify license, granularity and study mappings before treating them as cases. |
| [metadat fixtures](https://github.com/wviechtb/metadat) · [RevMan data-package format](https://documentation.cochrane.org/revman-kb/data-package-user-guide-243761660.html) | Test numeric reproduction using public research fixtures. They need not contain a retracted trial. Cochrane data packages have access conditions and incomplete historical coverage. No assumed subscription. |

## 8–9 · The crowded parts

| Substitute | What is already solved |
|---|---|
| Government | [PubMed](https://pubmed.ncbi.nlm.nih.gov/help/) and [AHRQ's SRDR](https://www.ahrq.gov/cpi/about/otherwebsites/srdr.ahrq.gov/index.html) support publication metadata and systematic review data. Neither guarantees a computable, reusable outcome for each citation. |
| Commercial | [Scitility Argos](https://scitility.com/) advertises cascading retraction tracking. [RevMan](https://documentation.cochrane.org/revman-kb/export-data-228786748.html) can export analysis data for people with access. Ask an author to rerun their own review as the baseline. |
| Open source and individual developers | [Retraction Radar](https://github.com/HelenoPaiva/Retraction-Radar/blob/main/README.md), [Zotero](https://www.zotero.org/blog/retracted-item-notifications/), [metafor](https://github.com/wviechtb/metafor) and [meta](https://github.com/guido-s/meta/) cover reference checks or statistical reruns. The numerical operation alone is routine. |
| Academic and international | [Oxford's RetractoBot](https://www.retracted.net/) contacts authors. [The BMJ team](https://www.bmj.com/content/389/bmj-2024-082068) has already done a large-scale reanalysis. [INSPECT-SR](https://www.cochrane.org/about-us/news/new-tool-helps-researchers-spot-problematic-trials-they-distort-evidence) assesses trustworthiness. Avoid selling a known study design as a breakthrough. |
| Nonprofit and editorial work | [Cochrane](https://www.cochrane.org/about-us/news/cochrane-strengthens-systems-manage-retracted-publications-its-published-reviews) is actively integrating this workflow. Retraction Watch supplies the upstream data via Crossref. The organization best placed to build this may already be doing so. |

The only credible advantage is the open record of **which numerical row was affected, how it was verified and when the program refused to compute** for teams without the original project file. No proof yet that enough public tables exist or that editors want an external tool.

## 10 · Implementation

**10–14 weeks at 8–10 hours/week, $0–40/month** excluding statistical review. Weeks 1–3 link notices and parse licensed tables or CSVs, requiring a person to confirm the row. Weeks 4–7 implement one documented common-effect binary risk-ratio method in R using a trusted package, pin versions and independently reproduce known fixtures. Weeks 8–10 add traceable sensitivity reports. Reserve the rest for blinded checks and expert review.

Abstain on missing arm counts, unclear zero-cell corrections, multiple dependent arms, unreported methods, failure to reproduce the original or ambiguous article-to-trial links. Do not search across models until one matches. Never equate a p-value threshold with clinical importance.

## 11 · Five first users

Offer one replicated example to two methodologists at [Johns Hopkins' evidence center](https://publichealth.jhu.edu/evidence-based-practice-center) and [Brown CESH](https://cesh.sph.brown.edu/about), two statistical editors of open-access evidence journals, and a systematic review librarian. Ask each to compare against their actual method and nominate a second public case. A journal editor may prefer a versioned supplemental file to a separate application.

## 12–14 · Demonstration, impact and stopping

Publish a replication challenge with positive controls, unaffected background citations, a failed replication and an annotated audit trail. Measure eligible-table coverage, confirmed study-link precision, pre-exclusion reproduction to printed precision, unsupported-case abstention, reviewer minutes and verified editorial uses. Report both numerator and denominator.

**First gate.** Select 20 affected reviews consecutively from a published study list before opening their tables. Require at least five independently reusable, supported examples, four successful baseline reproductions and an expert willing to verify a second case. Drop the idea if access, missing methods or low editorial demand defeats the test. Do not publish an automated roll call of allegedly invalid papers.
