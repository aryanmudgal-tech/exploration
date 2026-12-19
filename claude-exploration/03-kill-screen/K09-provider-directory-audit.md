# K09: Independent accuracy audit of Medicare Advantage and payer provider directories

**Verdict: KILLED (confidence: medium).** Two existing efforts already do most of the core job with the same public data: an actively maintained open-source audit (AINPI) and a free national accuracy report covering 124 payer directories (Defacto Health, now part of H1). What is left over is a feature, not a project, and the one thing that would make the output an "accuracy" audit (ground truth) is out of a solo outsider's reach.

Research date: 2026-12-18. Labels: VERIFIED = source opened today; INFERENCE = reasoned from verified facts; SPECULATION = guess. Sources are marked [OPENED] or [SEARCH-RESULT ONLY].

## 1. The idea as tested

Crawl the provider directories that Medicare Advantage (MA) plans and other payers must publish in machine-readable form, link each listing to public evidence (NPPES, the exclusion list, Medicare enrollment and billing files), and publish a plan-by-plan score of implausible or inconsistent listings before each open enrollment.

No standalone wedge survives. The only uncovered slice is a contract-level (H-number) view of consistency metrics for MA plans. INFERENCE: that is best delivered as a contribution to the existing open-source project, not as a competing build.

## 2. Sweep for existing solutions

### (a) Government systems

| Name | What it does | Last activity | Covers | Leaves open | Status |
|---|---|---|---|---|---|
| CMS National Provider Directory bulk export, https://directory.cms.gov | Public FHIR NDJSON, 8 resource types including InsurancePlan and PractitionerRole | Manifest generated 2026-12-10; 3.14 GB compressed, 42.2 GB raw | The raw data, including plan networks | No accuracy measure | [OPENED] VERIFIED |
| REAL Health Providers Act rule, CMS-4214-P, 91 FR 66408, https://www.federalregister.gov/documents/2026/10/20/2026-21420/ | MA plans must verify directories, estimate a letter-grade accuracy score from a sampled analysis, report it; CMS posts scores in a machine-readable file | Published 2026-10-20; comments closed 2026-12-15 | The official per-plan accuracy score | Starts contract year 2028; public posting in 2029; plan-estimated. CMS is only "considering" third-party certification | [OPENED] VERIFIED |
| CMS Online Provider Directory Review (2016 to 2018) | Phone audits of MA directories; round 3 found 48.74% of locations with at least one inaccuracy, range 4.63% to 93.02% by organization | Report dated 2018-11-28 | The ground-truth method | Discontinued as a public report | [OPENED] VERIFIED |
| HHS OIG OEI-05-24-00090 (and companion -00091), https://oig.hhs.gov/reports/all/2026/inaccurate-medicaid-managed-care-provider-directories-may-limit-enrollees-access-to-maternal-health-care/ | Evaluation of Medicaid managed-care directory accuracy for maternal care | Issued 2026-06-11; recommendation 26-E-05-027.01 "Open Unimplemented" | One-off audit | Not continuous | [OPENED] VERIFIED |
| MedPAC, "Comparing provider directories with encounter data", https://www.medpac.gov/wp-content/uploads/2026/10/Tab-C-Physicians-in-MA-networks-Oct-2026.pdf | Compares a purchased directory database (Ideon) with MA encounter data | 2026-10-08 | True ground truth for "does this physician see MA patients" | Uses restricted encounter data | [OPENED] VERIFIED |
| State regulators and attorneys general (New York settlements) | Secret-shopper investigations and penalties | 2025 to 2026 | Enforcement | Small samples | [SEARCH-RESULT ONLY] |
| California Symphony Provider Directory (IHA), https://www.iha.org/provider-directory-management/ | Statewide shared directory utility | Page live | Upstream data fix, one state | Not an audit | [OPENED], status not confirmed |
| ONC Lantern | Monitors provider EHR FHIR endpoints, not payer directories | URL redirects to a project page | Nothing relevant | n/a | [OPENED] redirect only |

### (b) Commercial

| Name | What it does | Last activity | Covers | Leaves open | Status |
|---|---|---|---|---|---|
| Defacto Health "National Provider Directory Accuracy Report", https://defacto.health/2025/07/29/national-provider-directory-accuracy-july-2025-report/ ; PDF at info.h1.com | Accuracy scores for 124 payer directories built from public directory APIs and machine-readable files, using a cross-payer consensus algorithm calibrated with secret-shopper phone audits; payer charts, 52 state sections, provider organizations linked to most errors; 59 pages, free | Report July 2025; PDF re-issued November 2026; the PDF states Defacto was acquired by H1 in September 2026; blog active to 2026-07-03 | Most of the core job, with phone calibration | Payer level, not MA contract level; no open code or data; future public editions unknown | [OPENED] VERIFIED |
| ProviderTrust with Defacto, "Provider Network Integrity", https://providertrust.com/research-reports/provider-network-integrity-data-intelligence | 144 payer directories checked against exclusion lists, licences and other primary sources | 2026 | The "public evidence" cross-check idea | Payers blinded (per search summary) | Landing page [OPENED]; full report [SEARCH-RESULT ONLY] |
| Ideon | Compiles MA directory data; MedPAC describes it as its directory source | 2026 | Normalised directory data for researchers | Paid | Named in MedPAC slides [OPENED] |
| HiLabs, Quest Analytics, LexisNexis, CAQH, Veda, Atlas Systems, HealthLink Dimensions | Sell directory cleaning and audit to payers | Active marketing in 2026 | Internal audits | No public scorecards found | [SEARCH-RESULT ONLY] |

### (c) Open source

| Name | What it does | Last activity | Covers | Leaves open | Status |
|---|---|---|---|---|---|
| AINPI (FHIR IQ), https://github.com/FHIR-IQ/AINPI , https://ainpi.dev | Apache-2.0 audit of the CMS directory export: 24 published findings, cross-checks against NPPES, LEIE, SAM, PECOS and claims aggregates; harvester for payer FHIR directories; seeded payer-versus-directory-versus-NPPES comparison with confidence intervals; an analysis of what the export can verify for CMS-4214-P; a list of 138 MA bulk directory index URLs found in the export, 117 answering | Commits on 2026-12-18 and -19; one main author with 605 contributions; 9 stars, 2 forks | The same data, the same evidence-linking method, the same rulemaking | No per-plan or per-contract score yet | [OPENED] VERIFIED |
| GW Mullan Institute, https://github.com/hltiunn/provider-directory-db | SQLite database of 540 payers' directory API endpoints with access tests (2026-06-11); reports that only a small minority return data without registration (its tables are internally inconsistent, so treat counts as approximate) | Pushed 2026-06-11 | Endpoint discovery and access audit | No accuracy analysis | [OPENED] VERIFIED |
| EndurantDevs/healthcare-mrf-api | Ingests CMS directory, NPPES, marketplace files into one API | Pushed 2026-12-19 | Data plumbing | No audit | [OPENED] |

### (d) Academic

| Work | Finding | Relevance |
|---|---|---|
| Butala et al., JAMA 2023 (doi 10.1001/jama.2023.0296) | Consistency of physician data across 5 national insurers' directories | Cross-directory consistency already published [OPENED via OpenAlex] |
| BMC Health Services Research 2024 (doi 10.1186/s12913-024-11269-5) | 449,282 physicians; address consistency 16.5% to 27.9% across insurers; the abstract reports minimal variation by insurer | Weakens any plan ranking built on consistency [OPENED] VERIFIED |
| JAMA Health Forum 2026 (doi 10.1001/jamahealthforum.2026.3746) | 5,822 secret-shopper calls; 61.3% non-evaluable; inaccuracies in 55.6% of evaluable calls | Ground truth still means phone calls [OPENED] VERIFIED |
| Health Services Research 2023 (doi 10.1111/1475-6773.14255) | Claims-based network measure from restricted Part D data | Needs restricted data [OPENED] |

### (e) Independent developers

| Name | Notes | Status |
|---|---|---|
| NadyKor15/plannet-directory-check | Read-only audit toolkit for six public payer directories; documents per-server quirks and an unstated daily quota on one server; 0 stars; pushed 2026-10-17 | [OPENED] |
| tiffpvrl/ghost-network-buster | AI voice agents that phone every listed therapist; 0 stars | Description only. Mass automated calls to clinics would be an ethical problem. |
| About eight 0-star "directory accuracy AI agent" repositories | Hackathon-style, synthetic data | Search listing only |

### (f) Nonprofits and journalism

| Name | Notes | Status |
|---|---|---|
| Washington Post (2025-10-16), Nextgov/FCW (2026-11-20), AARP, KFF explainer | Reported Plan Finder directory errors; no ongoing dataset or scorecard found | [SEARCH-RESULT ONLY] |
| ProPublica 2024 ghost-network series, NPR, Seattle Times | Mental-health focus, reporting not tooling | Hacker News listing only |
| Medicare Rights Center, LeadingAge, AMA, MedPAC | Filed comments or statements on the directory rule | MedPAC letter [OPENED]; others [SEARCH-RESULT ONLY] |

### (g) Non-U.S.

Empty. A German query (Arztsuche, Arztverzeichnis, Datenqualität) and a French query (annuaire santé, exactitude, RPPS) returned only unrelated results. An English query for Australia's National Health Services Directory and the NHS Directory of Services returned a landing page and no accuracy audit. INFERENCE: the problem is specific to systems where each insurer contracts its own network.

## 3. Why has nobody done this?

It has been done, twice, which is the finding. The remaining gap (per-contract MA scores) has clear reasons:

- **No ground truth without calls or restricted claims.** VERIFIED: the proposed rule says CMS "has not proposed any provider directory elements" that may be verified from "data sources maintained by CMS"; plans must use phone calls, attestations, internal data or claims. MedPAC needed encounter data. Defacto calibrated its algorithm with phone audits.
- **Public-evidence flags are rare.** See section 4: 0 of 7,819 clinicians in one contract's file were on the exclusion list. AINPI found 5 of 110 excluded Virginia providers in any of four payer directories. Phone audits find error rates near 50%. INFERENCE: a score built on such flags would understate the problem by two orders of magnitude and could make a poor directory look clean.
- **Data only just became public.** The directory export gained plan and network data in the 2026-10-07 release (per AINPI's finding, opened).
- **Dead or paused predecessors:** CMS's own public phone-audit reports stopped after 2018.

## 4. Data reality (opened today)

| Source | Result |
|---|---|
| https://directory.cms.gov/downloads/manifest.json | 302 to a time-limited storage link, then 200. Eight zstd NDJSON files, 3,141,261,020 bytes compressed, 42,218,776,492 raw; PractitionerRole alone 15.5 GB raw. No key. U.S. government work. |
| MA Plan Finder bulk index files (4 tried, URLs taken from the public export via AINPI) | All 200, no credentials. Indexes list 8 to 201 files. Three had Last-Modified of 2026-12-18 or -19. Sample file sizes by HEAD: 0.77 MB, 8.4 MB, 26 MB, 140 MB. |
| Payer FHIR APIs, one `PractitionerRole?_count=5` call each | 4 of 6 returned a Bundle with a working `next` link (reported totals: about 17.0 million estimated; 958,817; 10,000 cap; none). One returned 401, one 400 (requires a search parameter). No rate-limit headers. `lastUpdated` values within the previous six days. |
| robots.txt on 5 payer or vendor hosts | 403, 400, 503, 403, 502: no robots file retrievable. No terms-of-use page located for the bulk files. |
| OIG exclusion list CSV | 200, 15,666,672 bytes, 84,316 rows, 8,936 with an NPI. |
| regulations.gov docket CMS-2026-3533 (API, DEMO_KEY) | 3,857 comments across the docket's two rules. |

**Small real-data check.** One MA contract's bulk file set from a vendor CDN (56 files, 53 MB): 13,869 practitioner records, 7,819 distinct NPIs, all marked active, all stamped 2026-12-17. Exclusion-list matches: **0**. Role records listing 10 or more locations: 53 (0.4%); 20 or more: 5; maximum 78. No accepting-new-patients values present. INFERENCE: the phenomenon documented by phone audits is not visible through these public-evidence flags.

Access limits: large national payers were not confirmed among the 138 bulk indexes; some APIs need registration; full harvests are tens of millions of records per payer.

## 5. Legal, terms-of-use and ethical risks

- Directory files carry clinicians' names, practice addresses and phones. These are professional listings already public, but republishing per-clinician flags needs care. AINPI reports having had to de-identify a case and reports sensitive identifiers inside the federal export.
- Accusation risk is the main one. A per-plan "accuracy" grade without ground truth is not defensible; only "disagreement between sources" can be stated. A low flag rate could be misread as a clean bill of health.
- No explicit licence was found on plan-hosted files. Federal rules require public access, but volume limits are unstated and one hobby project reports an undocumented daily quota.
- Misuse: marketing lead lists from scraped directories; plans citing a favourable score.

## 6. Demand reality and first five users

Documented need: OIG recommendations (open), the Senate letter of 2025-11-04 (scout-opened), MedPAC's comment of 2026-12-15 (opened today), Medicare Rights Center comments (search result). All ask CMS or plans to act; none asks for an outside tool.

Plausible first five: (1) a Medicare Rights Center policy analyst; (2) a state SHIP programme director; (3) Senate Finance or Budget oversight staff; (4) a health reporter at a national outlet that covered Plan Finder; (5) a university network-adequacy researcher. What they do today: phone audits, purchased Ideon data, restricted encounter data, the Defacto report, or AINPI. No evidence was found that any of them would adopt a tool from an unaffiliated developer. INFERENCE: AINPI's 9 stars and 2 forks after 14 months of heavy work is a weak but real warning about visible uptake.

## 7. Still unresolved in December 2026?

Yes, the underlying problem is unresolved. But a fix is in statute with dates: requirements from contract year 2028, public scores posted in 2029 (VERIFIED in the rule text). The final rule is pending. That leaves two open-enrollment seasons (autumn 2027 and 2028) without an official score, and the official score will be estimated by the plans themselves.

## 8. Solo feasibility and cost

Data engineering is feasible: about 45 GB raw for the federal export plus plan files; DuckDB or a low-cost warehouse (AINPI reports under $1 a month for storage). Estimated 4 to 6 months to a credible per-contract consistency report at 10 to 15 hours a week, under $100 a month. Main risks: no validation set; per-payer server quirks; keeping pace with a maintainer who ships daily.

## 9. Recognition and strongest substantiable headline

Prior coverage is national (Washington Post 2025, ProPublica 2024, NPR). The strongest honest headline is a disagreement statistic: "In Medicare Advantage plans' own published files, X% of listed practice locations match no location the same clinician reports to Medicare." It cannot say "X% are wrong". JAMA 2023 already ran the cross-insurer version.

## 10. Verdict and reasoning

KILLED on the rule "a maintained free or affordable tool or dataset already does most of the core job for the same users":

1. AINPI is open, free, updated daily, uses the same federal export that now holds MA plan networks, already cross-checks it against the same public evidence, already harvests payer directories and has engaged the same rulemaking.
2. Defacto's free report already scores 124 payer directories nationally, with phone calibration a solo developer cannot replicate.
3. The method cannot deliver "accuracy" without calls or restricted claims; CMS says so in the rule, and the small real-data check agrees.
4. The official fix is dated (2028 and 2029).

Why only medium confidence: neither incumbent publishes a per-contract MA score, Defacto's last public edition is 17 months old and its future under new ownership is unknown, and the official scores are self-estimated. Someone could fill that slice, but the efficient route is a contribution to AINPI.

## 11. Re-scored rubric (the residual slice as it stands)

| Dimension | Score | Reason |
|---|---|---|
| impact | 3 | Large problem, but the output is a consistency proxy with no direct path to a better plan choice |
| gap | 2 | Two incumbents cover most; only a contract-level view is missing |
| recognition | 3 | Trade press likely; national coverage has already gone to earlier consistency studies |
| adoption | 3 | Usable without permission, but no named professional has asked for it |
| sophistication | 3 | Solid data engineering and entity resolution; no validated model |
| feasibility | 3 | About 5 months; low cost; validation is the blocker |

## 12. What was not checked

Ideon pricing; H1's plans for the Defacto report; the full ProviderTrust report; the original Washington Post article; the Senate Finance 2023 and New York 2023 reports; individual vendor product pages; each payer's API terms and true rate limits; the comment filed by FHIR IQ; Symphony's current status; marketplace and Transparency in Coverage files as alternative evidence; whether the largest national MA organizations publish openly reachable bulk files; the OIG 2025 report (opened by the scout, not re-opened).

## 13. Search log

- **WebSearch (6 of 7, none refused):** MA directory accuracy by plan using national directory data; REAL Health Providers Act CMS-4214 comments and certification; "ghost network" tracker or scorecard; newsroom analyses of Plan Finder directory data; state regulator audits, fines and lawsuits; Defacto "State of Provider Networks" 2026 and acquisition.
- **Firecrawl (4 of 4):** public benchmark reports by health plan and vendor names; German directory-quality query (country DE); French directory-quality query (country FR); Australia and UK directory accuracy audit.
- **GitHub (7 searches):** repositories "provider directory accuracy"; "ghost network provider directory"; "payer provider directory FHIR endpoints"; "national provider directory CMS NDH FHIR" (no results); "plan-net provider directory crawler OR harvest OR audit"; code "directory.cms.gov" ndjson (46 hits); code for bulk-manifest path strings (3 hits).
- **Hacker News (4):** provider directory ghost network; provider directory accuracy; national provider directory; ghost networks insurance.
- **OpenAlex (4 searches, 4 record lookups):** MA directory accuracy; ghost networks directory inaccuracy; FHIR directory accuracy claims validation; phantom networks Medicaid.
- **Federal Register API (3), regulations.gov API (7).**
- **Pages and files opened:** about 45, listed in the sections above.
