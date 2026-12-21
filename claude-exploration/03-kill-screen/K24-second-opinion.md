# K24 second opinion: coverage and filing continuity of employers' federal injury reports

**Verdict: NARROWER (confidence: medium-high).** Only a short release stands: a reproducible update of GAO's 2018 coverage share. A live site the first review missed, OpenInjury, already advertises year-by-year worksite and employer records and a comparison of filers with Census counts. The updated share is new as far as I found, but it took one session to compute, it says "somewhat better, still incomplete", and one retail chain's filings move it by nearly three points.

Checked 2026-12-21. VERIFIED = opened today. VERIFIED-WF = opened through a page-summarizing tool. EXCERPT = search excerpt or third-party listing only.

## 1. Existing or in-progress solutions

| Name | What it covers | What it leaves open | Status |
|---|---|---|---|
| OpenInjury (openinjury.org) | Its published tool list describes: each worksite's filed summary by year; employer totals by tax ID and year; parent-company links from GLEIF and SEC records; inspections; paid bulk files; and a coverage tool showing who must report, how many worksites filed, and how that compares with all establishments in Census County Business Patterns, nationally or by state | The listing says "all establishments", so it may not use GAO's narrower "required to file" denominator. No size-class split or narrative search is described. It says it returns no severe-injury report text | EXCERPT for the site. Tool list VERIFIED in a third-party repository (github.com/yunusarda-sudo/mcp-benchmark, file first committed 2026-11-24). Numbers not seen |
| OSHA annual ITA summaries (2023 and 2024 data) | Official counts: 392,735 establishments filed for 2024 as of 2025-05-31, with sectors and a yearly chart. States that non-compliance makes the data incomplete | No coverage rate | VERIFIED: https://www.osha.gov/sites/default/files/OSHA_2024_Work-Related_Injury_and_Illness_Summary.pdf |
| priyatham9/ehs-osha-analysis | 2016 to 2024 pipeline, including a published establishment-linkage audit: 1,238,236 IDs, 50.3 percent seen in one year only | No substitute key tested; no coverage ratio | VERIFIED: https://github.com/priyatham9/ehs-osha-analysis |
| SafetyRecord (safetyrecord.org) | Form 300A counts for 2016 to 2025 by industry | Unknown whether coverage is estimated | EXCERPT |
| OSHA Lookup | 71,628 selected establishments from the 2024 file | One year only | VERIFIED: https://oshalookup.org/ |
| chefomid/Server_risk_intel | Company search by tax ID over summaries and case details, created 2026-12-19 | Self-hosted, no coverage estimate | VERIFIED: README on GitHub |
| Harvard Dataverse FS6GAZ (2026-04-26) | Harmonizes OSHA case details with three other public injury sources | Not establishment continuity | VERIFIED: https://doi.org/10.7910/DVN/FS6GAZ |

ModSignal and the Zenodo late-filing record are covered in the first review. INFERENCE: at least four public lookups over this file now exist or appeared in 2026, so the field is filling monthly.

**Correction to the first review.** It said the 2022 file shares no establishment IDs with 2023. In the archived final 2022 file I found 197,342 shared IDs, 56.9 percent of 346,799 (VERIFIED), and the ehs-osha-analysis audit reports the same number. The ID is leaky every year (56 to 58 percent carry over in the pairs from 2022 to 2025), but there is no clean break. That weakens the stated reason for part 1.

## 2. What is already public about the finding

- GAO, January 2021: 35, 42 and 46 percent of covered establishments filed for 2016, 2017 and 2018. VERIFIED (archived PDF of GAO-21-122).
- A news article republished by Government Executive in August 2020 already ran the "many workplaces flouted the rule" story, using figures from a Public Citizen lawsuit. EXCERPT.
- Labor Department Inspector General, September 2023: 59 percent failed to file on average for 2016 to 2020. The report also lists OSHA's own potential non-responders: 223,694 for 2018, 262,265 for 2020 and **260,009 for 2021**. VERIFIED: https://www.oig.dol.gov/public/reports/oa/2023/19-23-013-10-105.pdf
- The Inspector General repeated the 59 percent figure in November 2026. VERIFIED: https://www.oig.dol.gov/public/DOL-OIG%202026%20Top%20Management%20and%20Performance%20Challenges.pdf
- OSHA's 2023 rule gives the main denominator: about 463,000 establishments with 20 to 249 employees in listed industries. VERIFIED: https://www.govinfo.gov/content/pkg/FR-2023-07-21/html/2023-15091.htm

**What would be new:** a GAO-method share for 2023 to 2025. I found no published one. OpenInjury may show something close; I could not check.

## 3. Demand

**For.**
- Three members of the House requested the GAO report. VERIFIED.
- In comments summarized in the July 2023 rule, the National Safety Council urged OSHA to improve reporting compliance. UnidosUS, Farmworker Justice and Texas RioGrande Legal Aid asked OSHA to publish the data in a searchable form, by detailed industry and hazard. VERIFIED (rule text above).

**Against.**
- Those requests were addressed to OSHA, not to outsiders. OSHA promised a searchable database in the same rule; its data page still offers file downloads (VERIFIED-WF).
- GAO closed its recommendation as implemented. VERIFIED-WF.
- I found no organization asking for an updated coverage share, a continuity panel or a third-party tool, and nobody doing the calculation by hand in 2025 or 2026.
- OSHA has something better for enforcement: an establishment list matched to filings (GAO reported purchased lists under contract to June 2025; I did not check the current source). Its 2026 memo keeps the resulting matches internal (VERIFIED-WF).

## 4. The data test

**Method.** I followed GAO's Appendix I. The denominator is Census County Business Patterns: establishments with 20 to 249 employees in the industries listed in 29 CFR 1904 Subpart E, plus those with 250 or more outside the exempt list. The numerator is OSHA's public summary files, minus out-of-scope sizes and industries, territories, most government sites, and industries the Census does not count. I used the size category stated in the filing, and mapped 2022 industry codes back to 2017 codes.

**Replication for 2018 (VERIFIED arithmetic).**

| | GAO | Rebuilt | Difference |
|---|---|---|---|
| Covered establishments | 459,000 | 461,763 | +0.6% |
| Of which non-construction | 394,258 | 394,771 | +0.1% |
| Filed | 212,000 | 204,228 | -3.7% |
| Share | 46% | 44.2% | about -2 points |

This passes the 10 percent test.

**Update.** The Census has not posted 2024 counts, so all three years use 2023 counts.

| Filing year | Filed / covered | Share |
|---|---|---|
| 2023 | 259,405 / 477,385 | 54.3% |
| 2024 | 261,148 / 477,385 | 54.7% |
| 2025 (submissions to 2026-08-31) | 244,427 / 477,385 | 51.2% |

| Size (employees) | 2018 | 2024 | 2025 |
|---|---|---|---|
| 20-49 | 34% | 41% | 37% |
| 50-99 | 49% | 60% | 56% |
| 100-249 | 62% | 77% | 75% |
| 250 or more | 68% | 85% | 87% |

| Industry | 2018 | 2024 | 2025 |
|---|---|---|---|
| Wholesale | 26% | 34% | 33% |
| Construction | 36% | 43% | 43% |
| Health and social care | 42% | 53% | 55% |
| Manufacturing | 52% | 62% | 61% |
| Transport and warehousing | 56% | 65% | 64% |
| Retail (listed types) | 60% | 82% | 62% |
| Utilities | 73% | 73% | 79% |

**What broke.**

- **One chain drives the apparent 2025 fall.** Records under one retail company name number 13,065 in scope for 2024 and 24 for 2025. Without it, 2024 is 52.0 percent and 2025 is 51.2 percent. The files cannot say why: a sale, a different filing name, a change in declared size, late filing or no filing would look alike. A "compliance is falling" headline would be wrong.
- **Industry codes changed.** Before mapping 2022 codes, large retail showed a false collapse from 80 to 31 percent.
- **Definitions matter.** Using average employment instead of declared size gives 53.2 percent for 2024 and 49.4 for 2025. Dropping repeated address-and-industry pairs gives 52.3 and 49.1.
- **The denominator is soft.** Agriculture exceeds 100 percent. The Census counts staff in one March week; the rule uses the yearly peak. GAO itself says these ratios cannot establish legal compliance.
- **The file cut-off matters little.** Only 1,254 in-scope records for 2024 arrived after 31 August.

INFERENCE: the honest statement is "roughly half to 55 percent, up from about 46 percent in 2018, with large sites near 85 percent and the smallest covered group near 40 percent."

## 5. Timing and durability

- 2025 summaries were due 2 March 2026 (VERIFIED-WF). The same rule implies 2 March 2027 for 2026 data, a natural launch date (INFERENCE).
- The Inspector General's November 2026 reuse of 2016 to 2020 figures makes an update timely now.
- Redundancy risk is high: OSHA already publishes an annual summary and holds a better denominator, and OpenInjury already pairs filers with Census counts. Either could add the exact ratio quickly. INFERENCE.

## 6. Risks

- **Accusation.** A company's absence from a file is not proof of a violation; the chain above shows how misleading a continuity flag could be. No company-level flags should be published.
- **Privacy.** Narrative search still carries the re-identification risk described in the first review, and suppressing small sites removes much of its value.
- **Access.** osha.gov refuses scripted requests (403), so files came from the Internet Archive.

## 7. Verdict, size and scores

| Part | Result |
|---|---|
| 1. Linked panel | A useful method note. Linkage audit, tax-ID and parent roll-ups exist elsewhere |
| 2. Coverage ratios | Stands as a one-off update with code; a Census comparison already exists at OpenInjury |
| 3. Company file facts | Drop: covered by OpenInjury and hazardous |
| 4. Narrative search | Drop: privacy cost, and no user found for an outside tool |

**What stands:** an open, tested notebook that rebuilds GAO's 2018 figure, publishes 2016 to 2025 shares by size, industry and state with sensitivity ranges, and documents the industry-code and single-chain traps. **Size: a short release of one to three weeks**, refreshed once a year. It could equally be offered to an existing open project.

**Strongest headline today:** "About half of workplaces required to send OSHA injury summaries appear in its files, up modestly from 2018; the watchdog still cites 2016 to 2020 data."

| Criterion | Score | Reason |
|---|---|---|
| Impact | 2 | Corrects a stale statistic; no direct path to a safety decision |
| Gap | 2 | Lookup, linkage audit and a Census comparison exist; the exact ratio remains |
| Recognition | 3 | Trade press plausible; the story was told in 2020, 2021 and 2023 |
| Adoption | 2 | No requester found |
| Sophistication | 2 | Careful arithmetic; entity resolution is no longer needed for what stands |
| Feasibility | 5 | The core was completed today |

Weighted total: **2.40**, below the leader's 3.34.

## 8. What was not checked

- OpenInjury's and SafetyRecord's own pages. OpenInjury's robots.txt excludes Anthropic crawlers; SafetyRecord's prohibits automated scraping. **A person should open OpenInjury's coverage page by hand; it could remove the last wedge.**
- State-level shares, and the years 2016, 2017 and 2019 to 2022, were not computed.
- The Government Executive article (its robots.txt names an AI crawler), the full 2023 rule docket, and pages of AFL-CIO, the Strategic Organizing Center and NELP.
- Whether the Inspector General plans a follow-up audit.
- OpenAlex (budget exhausted) and Semantic Scholar (rate limited), so the academic sweep is thin. No non-English searches were run in this pass.

## 9. Search log

- **WebSearch (7 of 8):** compliance rate 2023 to 2025; 2026 study with Census data; newsroom or union analysis; OpenInjury twice; advocacy letters; 2025 to 2026 news.
- **Firecrawl (4 searches, one over the limit of 3):** OpenInjury twice; noncompliance rate; SafetyRecord.
- **GitHub (8 searches):** repositories on ITA, 300A panel or coverage, entity resolution, OpenInjury, SafetyRecord; code for Census plus 300A and for openinjury.org; issues on establishment IDs.
- **APIs:** Crossref, Zenodo, Dataverse, Hugging Face, NSF, NIH RePORTER (0 hits for "Injury Tracking Application"), Federal Register (no rule change since the 2025-07-01 withdrawal), Hacker News (nothing relevant).
- **Data (about 200 MB):** archived OSHA files for 2018, 2022, 2023, 2024 and 2025; Census files for 2018 and 2023; industry lists from the Code of Federal Regulations on GovInfo.
- **Refused:** osha.gov and gao.gov by curl (403). OSHA pages were read with the fetch tool, and GAO's report from the Internet Archive.
- **Procedure lapses:** two requests were sent in the same command as the robots.txt check, before its rules were read: one to an eCFR path that its robots.txt disallows (returned 406) and one to OpenInjury's home page (returned 403). Neither yielded content and neither was repeated.
