# K02 second opinion: open structured dataset of PREA audit reports

**Verdict: NARROWER, confidence medium.** No public structured dataset of the audit corpus was found in a second, differently-aimed sweep, and the data access works at large-state scale. But three parts of the wedge do not stand as written: (1) the "onsite days by contractor" result has already been produced by DOJ and published by GAO; (2) the Auditor Handbook has numeric minimums for interviews only, not for onsite days; (3) the allegation tables are a once-in-three-years snapshot typed in by the auditor, not a "series". Demand is still inferred, not stated.

Research date: 2026-12-18. Labels: VERIFIED = opened today (URL given); INFERENCE; SPECULATION; BACKGROUND = prior knowledge, not opened today.

## 1. New existing or in-progress solutions

| Name / URL | What it does | Last activity | Covers | Leaves open | Opened |
|---|---|---|---|---|---|
| DOJ PREA Management Office review of "over 1,000 audit reports submitted by 127 auditors from early 2022 to early 2023", reported in GAO-26-107343, https://files.gao.gov/reports/GAO-26-107343/index.html (text and footnote 54) | Internal corpus review. GAO reports its finding that auditors of one named audit contractor (412 of the audits) "were three times more likely to spend an inadequate number of days onsite" than other auditors at non-BOP facilities | Memo Feb 2024; published by GAO 2026-05-05 | The wedge's analysis 2 (onsite days by contractor arrangement), one year of data | Data, method and threshold unpublished; no update for 2023-2026; nothing on interviews or allegation tables | Yes |
| DOJ OJP sources-sought notice "PREA Audit Function" (ID PREA_Services), https://www.highergov.com/contract-opportunity/prison-rape-elimination-act-prea-audit-function-prea-services-r-cdf8e/ | Market research for a contractor to run the audit function; the aggregator's summary says the contractor will "collect and analyze audit data using software to identify patterns and trends" | Posted 2026-05-20, responses due 2026-06-10 | Signals funded internal analytics | Nothing says results will be public; RFI and draft SOW attachments not opened | Yes (aggregator page only) |
| Abt Global, PREA Online Audit System, https://www.abtglobal.com/projects/prea-audit-system-provides-tool-for-auditors-to-conduct-sexual-safety-audits | Builds and maintains the system that generates the reports; page mentions an export of audit responses and tracking "key performance indicators for auditors" | Undated page | DOJ already holds the structured data the wedge would re-extract | Internal only | Yes (WebFetch summary) |
| OMB 1105-0095 notice, Federal Register 2026-22816, https://www.federalregister.gov/documents/full_text/text/2026/11/09/2026-22816.txt | Paperwork Reduction Act reinstatement for the Online Audit System | 2026-11-09; comments to 2027-01-08 | Confirms the system continues | No public-data commitment | Yes |
| Research Square preprint on ICE audits, https://www.researchsquare.com/article/rs-11651196/v1 | 230 ICE audits hand-extracted by several co-authors | 2026-11-25; reviews received 2026-12-10 | Method, separate DHS regime | Data availability statement points only to ICE's FOIA library; no dataset; DOJ regime untouched | Yes |
| Just Detention International advocates' guide, https://justdetention.org/wp-content/uploads/2024/08/Guide-Advocacy-and-the-PREA-Audit.pdf | Tells advocates to use the directory; says "many audits have fallen short" | 2024 | Shows the natural advocacy user already knows the directory | No data work | Yes |
| "Exploring Prison Safety: Insights From Two Decades of HM Inspectorate of Prisons Surveys", doi 10.1111/hojo.70048 | UK academics analysing an inspectorate's corpus | 2026-06-26 | Non-U.S. analogue: such corpora get analysed when an inspectorate releases data | Not U.S. | Title only (Crossref) |
| NICAR 2026 panel "Accessing data on deaths in custody", https://schedules.ire.org/nicar-2026/nicar-2026-schedule.json | Funded groups (named in the abstract) cover deaths-in-custody data | 2026-03 | Adjacent field is crowded | No PREA-audit session in the 2026 or (partial) 2027 schedules | Yes |

Nothing found in the other categories. Open source: 11 further GitHub searches (new strings such as the ZIP export parameter and the allegation-table heading), zero relevant. Datasets: OSF, Figshare, Dataverse, Hugging Face, zero relevant. Grants: NSF and NIH award searches zero; USAspending shows only state compliance grants and the PRC agreement. Commercial: one search found no analytics or benchmarking product; DOJ's own page says third-party software cannot replace the official instrument (search-result summary only). Independent developers: Hacker News zero. Non-U.S.: German and Spanish Firecrawl searches for outsider-built datasets of torture-prevention visit reports returned nothing relevant. Data Liberation Project lists a prison book-ban dataset (Oct 2026) but nothing on PREA (VERIFIED, https://www.data-liberation-project.org/datasets/).

## 2. What is already public about the headline finding

The first analyst's headline was auditor concentration plus "81 of 83 reports found every standard met".

- **Near-universal passing is public.** Prison Policy Initiative, 2017: "over 500" audits, "only 3 facilities" failed (VERIFIED, https://www.prisonpolicy.org/blog/2017/11/08/transgender/). GAO, May 2026: BOP officials reported 101 audits in the last cycle, four facilities compliant only after corrective action; Dublin and Coleman audits showed 100 percent compliance (VERIFIED, GAO URL above). ProPublica/The Marshall Project, Nov 2026, cite a "flawless audit" at one facility (search-result excerpt only).
- **Concentration is public in substance.** GAO reports 412 of 1,000-plus audits in one year went through one contractor's auditors (VERIFIED). "Ten auditors did a third" is a variant, not a discovery.
- **Onsite time by contractor is public** (table above).
- **What would be new:** reproducible corpus-wide counts for 2022-2026; the list and share of final reports with standards not met; the share stating zero allegations; auditors' own answers on whether interview minimums were met. My independent check on 166 reports (Oregon 37, California 129; rough regex, not validated): 12 of 163 OAS-template reports list at least one standard not met in the final report (summary counts matched per-standard determinations in the four I checked); 81 of 166 carry an interim-report date; 45 of 160 state zero sexual abuse allegations; in 7 of 150 the auditor's "Yes" to "able to conduct the minimum number of random interviews" is marked unselected. INFERENCE: the variance is larger than the first analyst's five-small-state sample suggested, which helps the wedge. No Spanish-language reporting is relevant to this U.S. federal topic; none searched for the headline.

## 3. Demand

**For.** (a) Hand work in 2025-2026: the ICE preprint team (several extractors, VERIFIED); GAO reviewed audit reports for four facilities and BOP's cycle totals (VERIFIED); The Intercept/LOOKOUT single-audit cross-check (first analyst, not re-opened); DOJ's own 1,000-report review (2023-24). (b) Requests: GAO recommendations 4 and 5 ask BOP to analyse and publish uniform facility-level data; DOJ concurred (VERIFIED). JDI's 2024 Senate testimony reportedly called audits "unreliable" and data collection inadequate (SEARCH-RESULT ONLY; the PDF returned 404).

**Against.** (b) Two sweeps found no professional asking for a structured audit dataset: no issue tracker, job ad, conference abstract or letter. (c) DOJ already has the structured data and auditor KPIs. Reporters can already download any state's reports in seconds (California: 129 PDFs, 87 MB, 29 seconds, VERIFIED today). INFERENCE: newsrooms would re-verify every number against the PDFs, so the dataset saves them triage time, not verification time. (d) Precedents: individually built custody and policing datasets that are still live include Texas Justice Initiative and Fatal Encounters (sites load, VERIFIED; professional adoption is BACKGROUND). The only prior PREA tabulation (PPI 2017) was a one-off; the 2019 UCLA capstone covered nine audits.

**First five users.**
1. ProPublica / The Marshall Project reporters on the federal prison abuse series: fast lookup of every audit of a facility and how unusual it is. Need: page-level source link per number, published error rate.
2. The Intercept and local partners covering privately operated prisons: stated allegation counts across one operator's facilities. Need: per-field provenance.
3. Just Detention International policy staff: state summaries for comments and advocate training. Need: no survivor-identifying detail, neutral wording.
4. The ICE-preprint authors or similar academic teams: analysis-ready file to extend their model to DOJ-regime facilities. Need: codebook, versioned release with DOI, validation sample.
5. GAO's justice team or Senate Judiciary staff tracking the seven open recommendations: an outside replication of the days-onsite finding. SPECULATION that they would use it; they would need to check it against their own access.

## 4. Timing and durability

- **Official redundancy:** the proposed rule of 2026-12-03 amends definitions, cross-sex search, training, screening and incident-review sections; its amendatory instructions do not touch the audit sections (VERIFIED, https://www.federalregister.gov/documents/full_text/text/2026/12/03/2026-24581.txt). No GAO recommendation requires publishing audit analytics. INFERENCE: low chance (roughly 10 to 15 percent) of an official public structured dataset within 24 months. A funded newsroom could build this in weeks if it chose to; none was found doing so.
- **Upstream risk:** the PRC cooperative agreement (15PBJA23GK02262PREA) runs to 2027-03-31, with a $1.4 million action on 2026-05-29 (VERIFIED, USAspending API). Together with the May 2026 sources-sought notice, INFERENCE: the directory's operator or URLs may change in 2027. Archiving now has real value; a live pipeline is fragile.
- **Hooks in the next six months:** proposed-rule comments close 2027-01-04; the OAS paperwork notice closes 2027-01-08 and invites comment on the collection's "practical utility" and use of technology; agreement end 2027-03-31; NICAR 2027 runs 2027-03-11 to 03-14 (VERIFIED, schedule JSON).

## 5. Risks to the developer

- **Legal / terms:** robots.txt does not disallow /audit/ (VERIFIED); no posted terms. Publish extracted facts with links; keep request volume to the 56 state exports.
- **Personal data:** reports contain e-mail addresses of auditors and facility staff (VERIFIED in a sample report). Strip them from the structured data.
- **Accusation risk:** any "inadequate" label on a named auditor or firm. Reduce by reporting the Handbook's own interview minimums and the auditor's own yes/no answers, in aggregate, with denominators and no rankings.
- **Political sensitivity:** per-standard results on the provisions the proposed rule rewrites; a March 2026 House letter says DOJ told auditors to disregard some of them (SEARCH-RESULT ONLY). Keep those fields descriptive.
- **Misreading:** "100 percent compliant" used as proof of safety; allegation counts read as abuse rates; zero allegations read as no abuse; small facilities making incidents recognisable. Needs a prominent method note and count suppression rules.
- **Parser error on a named facility:** my first population regex silently captured "12" from "past 12 months". Needs a hand-validated sample before release.

## 6. Pre-mortem

1. **No one adopts it (45%).** Reporters keep reading single PDFs; advocates are consumed by the rule change. Early signal: a five-state sample shown to the five user types draws no specific question within four weeks.
2. **No new finding, no coverage (25%).** "Audits almost always pass" and the contractor finding are already in GAO and the press. Early signal: full-corpus numbers match the samples and no pattern survives controls for facility type and size.
3. **Data or interpretation failure, or upstream break (20%).** A wrong number for a named facility, or the directory changes after March 2027. Early signal: numeric-field error rate above 2 percent in validation; export URLs or template change in spring 2027.

## 7. Verdict and the version that stands

**NARROWER.** Corrections to the wedge:
- Drop "objective checks against the Handbook's numeric minimums (onsite days)". Handbook v2.1 sets minimum interview counts by population band (for example at least 40 for 1,001-2,500) but gives only "estimated time" in hours for interviews (VERIFIED, https://bja.ojp.gov/doc/prea-auditor-handbook.pdf). Onsite days can be described, not scored.
- Call the allegation tables what they are: one 12-month snapshot per facility per audit, entered by the auditor.
- Treat "who paid" as unproven: the selected option is not in the PDF text layer for that question (VERIFIED on a sample; other questions carry hidden "Selected"/"Unelected" labels).
- Coverage is audited facilities only: California has 166 directory audits in four years, and jails are 615 of about 4,050 rows. About 2 percent of reports use an older non-OAS template; about 4 percent of "Completed" audits had no PDF in the California ZIP.

**Version that stands:** archive every final report now (before March 2027), and release a validated, versioned dataset of per-standard determinations, corrective-action indicator, population, interview counts against the Handbook minimums plus the auditor's own answers, and the allegation and outcome snapshot tables. Lead with a transparent extension of DOJ's unpublished 2022-23 review to 2022-2026, in aggregate by contracting arrangement. Time-box four weeks to a five-state sample and stop unless one named professional engages.

**Scores:** impact 3 (context for reporters and researchers; indirect path to decisions). gap 4 (two sweeps, no public dataset; DOJ holds it internally and one finding is published). recognition 3 (specialist press likely; national coverage needs a newsroom partner because the main findings are known). adoption 3 (no permission needed; no stated request). sophistication 2 (template parsing with validation; facility matching across cycles). feasibility 5 (large-state export verified; under $20 a month).

## 8. Not checked

The Marshall Project archive (403), DocumentCloud/MuckRock (403), ICPSR/NACJD (bot challenge, so whether Survey of Sexual Victimization files are public at facility level is unresolved), urban.org (403, Urban Institute outputs not located), the 2022 Senate report, the sources-sought attachments on SAM.gov, the ProPublica and Intercept articles in full, Internet Archive coverage of report PDFs (service went offline mid-check), OpenAlex (shared daily budget exhausted), Semantic Scholar (429), GovInfo (rate limit, so pending bills and hearings are unverified), agency-audit records, the remaining 52 state ZIPs. My parsers are unvalidated and cover two states. No one was contacted.

## 9. Search log

- **WebSearch (9, 2 extended):** bulk analysis of final audit reports; auditor concentration journalism; pass-rate analyses (official domains blocked); citations of the directory; JDI requests on audit transparency; ProPublica/Marshall Project Nov 2026; named data organisations and PREA audit datasets; commercial audit analytics; 2026 bills, hearings and DOJ response.
- **Firecrawl (5):** hand reviews of hundreds of audits; newsroom pass-rate analyses; site-restricted newsroom query; German (--country DE) and Spanish (--country ES) inspection-report datasets.
- **GitHub (11):** repositories: PREA audit reports dataset; prearesourcecenter; PREA compliance audit extraction pdf; prison rape elimination act audit reports parse; prea audits created after 2025-06-01; prison audit reports nlp; PREA sexual abuse prison data; ICE detention PREA audit. Code: "format=audit_zip"; "audit/directory" prearesourcecenter; "Total number of sexual abuse allegations" audit.
- **Scholarly:** Crossref (6), Europe PMC (1), arXiv (1), Semantic Scholar (3, two refused), OpenAlex (refused).
- **Other APIs:** Hacker News (3), NSF awards (2), NIH RePORTER (2), USAspending (7), Federal Register (3), OSF, Figshare, Dataverse, Hugging Face (2), Wayback CDX (3), IRE schedule files (3).
- **Pages and files read:** PRC home, about, audit assignment system, directory, robots.txt; GAO-26-107343 full text; two Federal Register documents; BJS SSV page; JDI guide; ICE preprint; HigherGov notice; Abt project page; PPI 2017 post; Auditor Handbook v2.1; Data Liberation Project; Texas Justice Initiative; Fatal Encounters.
- **Data pulled:** 4 state CSV exports, 1 XLSX export, 2 report ZIPs (108 MB, 166 PDFs), parsed locally.
