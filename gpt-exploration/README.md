# Five public-interest software projects worth testing

**Decision memo · December 18, 2026**

29 problems screened · 24 eliminated · 5 candidates for validation · 0 verified customers

**Spend the next 48 hours testing whether device recall reviewers need help checking public notices.** The first deliverable is a one-page comparison. Building a search engine, a notification service or a hospital integration would put the work in a crowded market before anyone has asked for it.

[Review a real case](checks/reviewer-example.md) · [Run the 48-hour experiment](experiment.md) · [Open the 30-case sample](checks/validation-set.csv)

## Why this one

One [FDA epidural kit bulletin](https://www.fda.gov/medical-devices/medical-device-recalls-and-early-alerts/epidural-kit-correction-medical-action-industries-issues-correction-epidural-kits-containing-spectra) names lidocaine in the heading and sodium chloride in its action text. [Both linked database descriptions](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfres/res.cfm?event_id=99613&start_search=1) name sodium chloride. That creates a precise question a reviewer can resolve. We have no evidence of a clinical error or injury arising from that difference.

The harder engineering problem appears one step later. The bulletin contains 16 distinct model, device ID and lot combinations. The database contains all 16 plus 3 whose listed expiration predates the recall. A naive comparison would raise alarms over a difference with a plausible explanation. A good tool has to preserve timing, context and uncertainty. [Reproduce the comparison](checks/README.md).

I also traced 30 other bulletin pages to distinct device events and at least one public recall number each. Some pages needed a second lookup. That supports feasibility for a manual test. It says little about how often the comparisons would change someone's work. [FDA already tracks changes](https://www.fda.gov/safety/enforcement-reports/enforcement-report-history-feature) and [Oracle offers human curation](https://docs.oracle.com/en/cloud/saas/readiness/scm/25a/inv25a/25A-inventory-wn-f35140.htm). The critical assumption is that a public, evidence-linked check adds something for a professional using these systems.

## Ranking under the requested weights

Scores are judgments from 0 to 10. Totals are weighted points out of 100. Differences of a point or two have little meaning. Visibility measures the strength of a defensible public demonstration, not a forecast of media coverage. Each linked brief covers the problem, sources, alternatives, design, users, costs and failure conditions.

| Rank and brief | Impact 25% | Gap 25% | Solo 5% | Visibility 25% | Adoption 10% | Depth 10% | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 · [Device recall consistency](ideas/recalls.md) | 8.5 | 7.5 | 7 | 9 | 6 | 8.5 | **80.5** |
| 2 · [School water retest records](ideas/water.md) | 8 | 7 | 8 | 8 | 8 | 7.5 | **77** |
| 3 · [Bilingual hurricane advisories](ideas/weather.md) | 7 | 7.5 | 6.5 | 9 | 5.5 | 8 | **75.5** |
| 4 · [Federal audit references](ideas/audits.md) | 7.5 | 6.5 | 8 | 7.5 | 7.5 | 8 | **73.25** |
| 5 · [Reanalysis after a retraction](ideas/retractions.md) | 7 | 6 | 5.5 | 8 | 5 | 9 | **69.25** |

**How fragile is this ranking?** Moving 15 percentage points from visibility to adoption puts school water first at 77 and device notices at 76. A two-point downgrade in the device project's originality alone would cut its original score to 75.5. Find an actual user of an existing service and have them try the case before committing. [Scores](scores.csv) · [Method](METHOD.md)

## What would each project change?

| Candidate | Decision improved | Strongest reason to walk away | Part-time estimate |
|---|---|---|---|
| Device notices | Which apparent conflict merits a clarification request? | An isolated typo or an existing alert service may account for all the value. | 7–10 weeks, $0–35/month |
| School water | Which outlet identity should staff verify on a site visit? | Local staff may already have the key. No algorithm can discover an unlisted physical faucet. | 6–8 weeks, $0–25/month |
| Weather | Did a translation change who is covered by a warning, or its status? | Serious examples may be rare and bilingual review capacity is limited. | 6–9 weeks, $0–30/month |
| Single audits | Can a grants monitor verify the prior reference and response? | Newer data may have closed the gap or an existing vendor may already resolve it. | 5–8 weeks, $0–25/month |
| Retractions | Can an editor reproduce one affected pooled estimate before checking the change? | Missing raw tables, inaccessible project files and unsupported models may dominate. | 10–14 weeks, $0–40/month |

Estimates assume 8–10 hours a week, a laptop, a narrow historical dataset and modest demo hosting. They exclude labor, subscriptions and paid domain review.

## Findings that changed the recommendation

- **School water is the strongest local alternative.** In [five New York tables](pilot/README.md), 540 initial rows and 7 retests yielded zero unique literal label matches, three after removing whitespace and four needing review. The [district](https://cvalleycsd.org/309230_2) reports that its retested drinking outlets were below the threshold. These are documentation questions. Western New York regional safety specialists are practical first contacts.
- **Weather is a high-visibility bet with weak evidence of unmet need.** Five values matched in each of [eight English/Spanish advisory pairs](checks/weather.csv). A possible terminology issue is insufficient to claim that emergency guidance changed. Focus on geographic scope and cancellations if an expert will review them.
- **Grant oversight is a good independent replication project.** [Four Illinois reports](ideas/audits.md) explicitly carry the prior references. An ordinary timeline would duplicate them. Measure the number of actually broken recent references first.
- **Retractions are technically compelling and hard to sustain.** Published researchers have already repeated thousands of analyses. A tool must demonstrate useful verification on openly reusable cases and refuse unsupported ones.

## Decision rules

Run [the professional comparison](experiment.md) before writing a product. Continue for two more weeks only if data access holds up, two reviewers from different organizations ask for another batch, and the comparison yields new clarification requests or materially faster work without added errors. Publish a scoped negative result if an incumbent wins.

The conditional launch headline is **“I checked 30 FDA device recall notices against their database records. Here’s what matched, what differed, and what dates explained.”** Use it only after completing the comparisons. The current 30-case sample establishes linkage.

## Evidence and reproducibility

- [First 12 exclusions](screen/01-access.md) · [Next 12 exclusions and five questions advanced](screen/02-substitutes.md)
- [FDA and weather data, limitations and reproduction](checks/README.md) · [School data and reproduction](pilot/README.md)
- Evidence comes from public records, published studies, vendor descriptions and small historical tests. No interviews, paid product trials, external outreach or agency partnerships were assumed. No market search can prove exclusivity. Competitive coverage included Spanish, French and German sources where relevant.
- Use the linked original records for current information. Snapshot scripts are for research. A detected difference is a prompt for human review. Never infer harm, wrongdoing, compliance status or an operational safety decision from one.

From this folder, using Python 3.10 or later, run the frozen examples and their tests.

```sh
python3 -B checks/compare.py
python3 -B pilot/reconcile.py
python3 -B -m unittest discover -s checks
python3 -B -m unittest discover -s pilot
```
