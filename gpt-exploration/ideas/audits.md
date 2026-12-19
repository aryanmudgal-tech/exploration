# Can a grants reviewer verify a repeated audit finding across years?

**Best government-spending research candidate.** Try to reproduce an old GAO measurement on newer public records before building any interface. The most important outcome could be evidence that the problem has shrunk.

## 1–4 · Problem, evidence, workflow and bottleneck

**Verified.** A single audit examines an organization's finances and its handling of federal awards. When the same issue recurs it can receive a new number. The federal [filing instructions](https://www.fac.gov/audit-resources/sf-sac/federal-awards-audit-findings/) ask auditors to mark repeat findings and enter references to the previous audit. A reviewer following a recurrence needs to find the original language, see how it changed and locate the response. A reference to a nonexistent or differently numbered record interrupts that review.

[GAO's 2024 analysis, appendix IV, table 10](https://www.gao.gov/assets/d24106173.pdf#page=88) found 1,303 audits in 2016–21 with prior references it could not match. The table reports 3.3% among audits **with findings**, declining to 2.4% in 2021. These are historical results, with data and submission caveats. The [2025 TANF review](https://www.gao.gov/products/gao-25-107291) found 37 of 162 findings repeating for two years or longer. Repetition and broken links are distinct. [GAO's follow-up](https://www.gao.gov/products/gao-24-106173) describes improved FAC features, pilot analytics and planned form revisions. A current measurement is essential.

### A real control that should produce no alarm

I followed the provider-screening finding through Illinois's statewide reports. Each row below links to a different year's document.

| Fiscal year | Finding | Printed reference to previous audit |
|---|---|---|
| [2021](https://auditor.illinois.gov/Audit-Reports/Performance-Special-Multi/Statewide-Single-Audit/FY21-Single-Audit-Full.pdf#page=38) | 2021-006 | No similar previous finding reported |
| [2022](https://www.auditor.illinois.gov/Audit-Reports/Performance-Special-Multi/Statewide-Single-Audit/FY22-Single-Audit-Full.pdf#page=65) | 2022-015 | 2021-006 |
| [2023](https://auditor.illinois.gov/Audit-Reports/Performance-Special-Multi/Statewide-Single-Audit/FY23-Single-Audit-Full--09-22-25.pdf#page=86) | 2023-021 | 2022-015 |
| [2024](https://auditor.illinois.gov/Audit-Reports/Performance-Special-Multi/Statewide-Single-Audit/FY24-Single-Audit-Full.pdf#page=91) | 2024-020 | 2023-021 |

The 2024 report already prints the chain. A timeline would be redundant here. This is a manual positive control for citation linkage. It is neither an example of broken FAC data nor evidence of the issue's current status.

**Inference.** Normalization, migrations, version changes, entity reorganizations and programs sharing a finding may explain failed references. A missing predecessor does not prove inaction. An accepted corrective action plan cannot establish implementation.

## 5–7 · Product, people and sources

**Hypothesis.** A state pass-through grant monitor or independent audit quality reviewer wants an exception file for their portfolio. Given a published report identifier, return the prior citation, exact matching attempts, source page for both years, prior response and a reason for any abstention. Categories should include missing public period, multiple candidates, conflicting records, and confirmed chain. Do not infer fraud, monetary losses, or final resolution.

| Input | Limits |
|---|---|
| [FAC annual CSVs](https://www.fac.gov/data/download/current/) · [file dictionary](https://www.fac.gov/data/download/current-dictionary/) | Start with general, findings, federal awards, findings text and corrective action plans for 2022–25. Profile field values as well as names. Large full exports require chunked processing. |
| [API registration](https://www.fac.gov/api/) · [examples](https://www.fac.gov/api/examples/) · [endpoints](https://www.fac.gov/api/dictionary/) | Free Data.gov key. Daily workbooks and historical exports use different prior-reference field labels. Keep schema adapters by source. |
| [Daily submissions](https://www.fac.gov/status/findings/) · [report search](https://www.fac.gov/search-resources/results-guide/) · [migration context](https://www.fac.gov/data/) | The daily file excludes audits without findings and suppressed Tribal audits. Use the full general file for denominators. Never reconstruct suppressed information. Distinguish accepted dates, audit periods and resubmissions. |
| [State PDFs](https://www.auditor.illinois.gov/Audit-Reports/Performance-Special-Multi/Statewide-Single-Audit/FY24-Single-Audit-Full.pdf#page=90) | A second representation of the audit record, not independent verification of the underlying conduct. Many contain scanned pages or inconsistent page numbering. |

## 8–9 · What else already works?

| Substitute | Consequence |
|---|---|
| Federal | [FAC validations](https://www.fac.gov/data/reliability/validations/cross-validations/), advanced search, daily exports and [GAO's own matching test](https://www.gao.gov/assets/880/870852.pdf#page=70) cover much of the problem. Reproducing the historical rate alone is research, not a product. |
| Commercial | [Single Audit Intelligence](https://www.singleauditintel.com/single-audit/420840465) already shows prior references and [portfolio summaries](https://www.singleauditintel.com/portfolio). [Single Audit Resource Center](https://singleaudit.org/api/docs/validation_skill.php) explicitly advertises checking PDF versus form discrepancies. A generic form validator would duplicate it. |
| Public code and independent work | [18F FAC-Distiller](https://github.com/18F/FAC-Distiller) handles PDF extraction. [A developer's monitoring project](https://aligruett.github.io/NFPDashboard.html) tracks findings and management letters. These demonstrate both the workflow and competition. |
| Academic | [A longitudinal FAC study](https://journals.e-palli.com/home/index.php/ajhrpa/article/view/8434) analyzes persistence. Its unit is broader than reconstructing a specific broken citation. Do not claim to be first to study recurrence. |
| Nonprofit and journalism | [ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits) covers organizations and filings. Useful context for reporters, with a different unit of analysis. |
| International | [Australia's ANAO](https://www.anao.gov.au/work/performance-audit/agencies-implementation-performance-audit-recommendations) audits implementation of recommendations. This is a useful reminder that a traceable reference and implemented remediation are different facts. |

The possible gap is showing **which declared cross-year references fail on current public records, why, and exactly where a reviewer can verify a proposed repair**. Ask SARC and a real portfolio user to try the same failed-reference set. If they already handle these, publish the measurement and stop.

## 10 · Architecture and cost

**5–8 weeks, 8–10 hours/week, $0–25/month.** Weeks 1–2 ingest yearly CSVs into partitioned Parquet/DuckDB, profile nulls and accepted revisions. Weeks 3–4 link using entity identity, actual previous audit period and original citation, retaining raw values. Handle many-to-one finding/award rows. Weeks 5–6 extract just the relevant PDF pages. Up to two more weeks for validation and exports. Similarity can propose candidates only. Stable identifiers can change, so unresolved entities stay separate. Keep bulk files on local disk and publish small aggregated exhibits.

## 11 · Recruit five professionals

Bring one state sample to two audit quality reviewers via the [National State Auditors Association discussion group](https://www.nasact.org/single_audit_resources), two state or university pass-through monitors, including someone familiar with [New York's workflow](https://www.osc.ny.gov/state-agencies/gfo/chapter-ix/ix11c-single-audit-act-1984), and one nonprofit accountability reporter. Ask for a timed comparison against FAC and their current vendor. Count only those using it on an independent portfolio. HHS Administration for Children and Families staff are potential downstream users.

## 12–14 · Public evidence and stop rules

Publish the reproducible rate of unresolvable prior references by year with a denominator for all audits, audits with findings and eligible declared references separately. Sample 100 consecutive declared repeat references from each of two years. Compare exact joins with cautious repairs and hand-check every proposed repair against the report. Track precision, remaining unresolved fraction, minutes saved and corrections acknowledged.

If almost all references resolve already, if fewer than five recoverable cases appear in the 200-reference pilot, or if the only obstacles are inaccessible files, drop the product. If errors cluster around a form migration, publish a dated technical note instead. Never attach entire award amounts to a data inconsistency as money lost.
