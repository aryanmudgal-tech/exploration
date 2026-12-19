# Discovery notes: Healthcare administration and program integrity

Scout territory: D04, healthcare administration (insurance networks and coverage decisions, provider data, Medicare/Medicaid program integrity, price transparency, ownership and consolidation, facility oversight). Date of research: 2026-12-18.

**What I found and how I searched.** I started from acknowledgment sources (HHS OIG 2026 Top Management Challenges, OIG evaluations, GAO-25-107450, MACPAC June 2026 report chapter, CRS, Senate letters, CMS memos and Federal Register notices, KFF) and then checked data reality with curl, pdftotext and firecrawl against CMS/HHS endpoints. The territory is crowded: almost every seed lead already has commercial incumbents, and the 2026 federal open-data releases attracted hobbyist tools within days. The most interesting openings come from brand-new 2026 public data whose independent use is still thin: (1) Medicare Advantage plans now publish machine-readable provider directories at public URLs for Medicare Plan Finder; (2) Medicaid managed-care plan performance is reported to CMS in per-state PDFs that MACPAC says should be a linked public database, which nobody has built; (3) HHS published Medicare revocation and Medicaid provider-enrollment files that make cross-program "sanction leakage" checkable from outside for the first time. Limits of this pass: the shared web-search budget ran out at roughly my 60th tool call, so three own-discovery leads (state directed payments, medical-board discipline, 340B) were not researched, and several incumbent checks are first-pass only. Claims are labelled VERIFIED (I opened the source), INFERENCE, or SPECULATION. [OPENED] means I read the page or extracted the PDF text; [SEARCH-RESULT ONLY] means I saw only a search summary.

## Problems

### D04-01. Medicare Advantage provider directories are now public machine-readable files, but nobody independent measures their accuracy
- **Origin:** seed lead (ghost networks), with a new 2026 data angle found during research
- **Problem in plain terms:** People choosing a Medicare Advantage (MA) plan need to know which doctors are in network. Directories are often wrong. CMS put plan-supplied directory data into Medicare Plan Finder, but it validates only identifiers and whether an address geocodes, not whether the provider actually sees the plan's members at that location.
- **Concrete example:** VERIFIED: a November 2025 Senate letter describes the Plan Finder directory tool as listing some providers as both in and out of network and showing contradictory information across plan pages, citing Washington Post reporting of 2025-10-16. CMS allowed affected enrollees to switch plans within three months.
- **Who has acknowledged it:**
  - HHS OIG, OEI-02-23-00540 (issued 2025-10-02): many MA and Medicaid managed-care plans had limited behavioral-health networks, and inactive providers who mostly should not have been listed; recommends CMS use data to monitor MA networks and keep exploring a nationwide directory. https://oig.hhs.gov/reports/all/2025/many-medicare-advantage-and-medicaid-managed-care-plans-have-limited-behavioral-health-provider-networks-and-inactive-providers [OPENED]
  - Senators (Senate Budget Committee-hosted letter, 2025-11-04) to CMS Administrator on the rushed directory rollout. https://www.budget.senate.gov/imo/media/doc/ma_provider_directory_oversight_letter.pdf [OPENED, pdftotext]
  - CMS itself: office-hours Q&A (2026-09-16) says first-year submissions are not expected to be fully cleared of errors; NPPES is used to validate NPI, name and provider type, and a commercial geocoder validates addresses. https://www.cms.gov/files/document/mpf-provider-directory-implementation-office-hours-qa-09162026-final-pdf.pdf [OPENED, pdftotext]
  - Nextgov/FCW (2026-11-20): the 2025 display bug is fixed but underlying in-network data remain not fully accurate; CMS calls the National Provider Directory its long-term fix. https://www.nextgov.com/digital-government/2026/11/cms-fixed-2025-medicare-plan-finder-bug-data-gaps-remain/417387/ [OPENED via WebFetch]
  - OIG 2026 Top Management Challenges lists a report on inaccurate Medicaid managed-care provider directories among related work. https://www.oig.hhs.gov/documents/tmc/11981/2026_OIG_TMPCs.pdf [OPENED, pdftotext]
- **Still unresolved as of late 2026?** Yes. VERIFIED: CMS proposed on 2026-10-16 that MA plans verify directories at least every 90 days and report an accuracy score, implementing sections of the Consolidated Appropriations Act, 2026 (https://www.cms.gov/newsroom/press-releases/cms-proposes-reforms-strengthen-transparency-affordability-medicare-advantage-part-d [OPENED]). Trade-press summaries say requirements start in contract year 2028 and public scores in 2029 [SEARCH-RESULT ONLY]. INFERENCE: the scores appear to be plan-reported; the press release does not describe independent validation. So for at least two enrollment seasons there is no public accuracy measure.
- **How professionals handle it today:** Regulators and researchers run secret-shopper phone surveys on small samples (OIG, Senate Finance 2023, state AGs). Plans buy directory-cleaning services. SHIP counselors and brokers tell seniors to call the doctor's office. CMS runs a daily crawl-and-validate pipeline whose findings go only to plans through HPMS.
- **Why it remains unresolved:** Incentives (a large directory looks like a broad network), coordination (providers must answer attestation requests from dozens of payers), no ground truth short of phoning offices, and a regulator that checks format rather than truth.
- **Can software from an outsider help?** Partly. Software can crawl and compare directories at scale and flag listings that are implausible on public evidence (deactivated NPI, revoked Medicare enrollment, excluded provider, no Medicare billing, one clinician listed at dozens of addresses, a provider listed by a plan in a state where they hold no enrollment). It cannot confirm that a specific doctor accepts a specific plan; that still needs calls or claims.
- **Public data and access:**
  - MA plan directory files for Plan Finder: VERIFIED that CMS requires plans to publish JSON or FHIR-based JSON on a dedicated publicly accessible URL per contract, with an index file, crawled daily (CMS testing memo 2026-05-08, https://www.cms.gov/files/document/ma-provider-directory-testing-memo-05082026-final-pdf.pdf [OPENED]). Limits: up to 10,000 files per contract and 300 MB per file. Access limit: the URL list is maintained in HPMS (plan-only system); I did not find a public list of URLs. [NOT CHECKED: I did not fetch any plan's file.]
  - Draft technical guide (2025-11-07): https://www.cms.gov/files/document/mpf-ma-provider-directory-technical-guide-11072025-final-draft-pdf.pdf [CHECKED: downloaded, 897 lines of text; later versions are distributed via HPMS per a vendor blog, SEARCH-RESULT ONLY].
  - CMS National Provider Directory preview, https://directory.cms.gov [CHECKED: HTTP 200, JavaScript app]. A secondary analysis reports a 2026-04-09 release of about 27.2 million FHIR records as zstd-compressed NDJSON (about 2.8 GB), public domain, without payer network data yet (https://www.onhealthcare.tech/p/the-cms-national-provider-directory [OPENED via WebFetch]; figures not independently confirmed).
  - NPPES registry API, https://npiregistry.cms.hhs.gov/api/ [CHECKED: returned JSON for a test query, no key needed].
  - OIG exclusion list (LEIE) CSV, https://oig.hhs.gov/exclusions/downloadables/UPDATED.csv [CHECKED: HTTP 200, about 15.7 MB].
  - Revoked Medicare Providers and Suppliers, https://opendata.hhs.gov/datasets/medicare-revoked-providers-and-suppliers/ [CHECKED: page lists 252 KB ZIP, snapshot as of 2026-02-14].
  - Payer Provider Directory FHIR APIs (required since the 2020 interoperability rule) and marketplace machine-readable provider files [NOT CHECKED].
- **Existing solutions found (first pass):**
  - AINPI by FHIR IQ, https://ainpi.vercel.app and https://github.com/FHIR-IQ/AINPI [CHECKED: repo exists, 9 stars, pushed 2026-12-18]: open-source audit of National Provider Directory releases against NPPES, LEIE and SAM; has cross-checked an excluded-provider cohort against four payer FHIR directories. Does not appear to cover the MA Plan Finder files or score plans.
  - Commercial directory-accuracy vendors named in the seed lead (Quest Analytics, LexisNexis, Veda, CAQH, Defacto Health): sell to payers; no public scorecards found. [NOT CHECKED individually this session.]
  - CMS's own validation pipeline: format, NPI and address checks; results private to plans.
  - Academic audits (an AJMC study comparing NPPES, plan directories and exchange machine-readable files against phone interviews [SEARCH-RESULT ONLY]): one-off samples.
- **Gap hypothesis:** INFERENCE: nobody publishes an independent, plan-by-plan, reproducible plausibility score for MA directories built from the newly mandated public files, and CMS's own public scores are years away and likely self-reported.
- **Possible product angle:** A crawler plus evidence-linking pipeline that computes per-contract "implausible listing" rates from public evidence, with every flag traceable to a record, published before each open enrollment.
- **Who would use it:** Health reporters; SHIP counselors and Medicare Rights Center; Senate Finance/Budget oversight staff; state insurance regulators; KFF and academic network-adequacy researchers.
- **News hook:** Annual open enrollment (October to December); the 2025 rollout failure; the pending 2028 rule.
- **Biggest kill risk:** The contract-level URLs may not be discoverable without HPMS access, or plans may block non-CMS crawlers. Second risk: plausibility flags are not ground truth, and FHIR IQ or a vendor could extend to these files quickly.
- **Scores (1-5):** impact 4 (millions choose plans on this; documented harm) / gap 3 (AINPI and vendors nearby; no public plan scorecard) / recognition 5 (already national news) / adoption 4 (journalists and counselors need no permission) / sophistication 4 (large crawl, FHIR normalisation, entity resolution, evidence fusion) / feasibility 3 (URL discovery and data volume are real obstacles).

### D04-02. Medicaid managed-care plan performance data sit in scattered PDFs; MACPAC asked for a linked public database that does not exist
- **Origin:** own discovery
- **Problem in plain terms:** Private plans run Medicaid for most enrollees. States must report plan-level denials, appeals, grievances, sanctions and program-integrity activity to CMS each year, but the reports are per-state PDFs with inconsistent content, separate from quality and network reports. States, advocates and even CMS cannot easily compare one plan across states or see a parent company's record.
- **Concrete example:** VERIFIED: MACPAC's own analysis of the annual reports found that reporting of compliance actions against plans is inconsistent and incomplete, partly because definitions are unclear.
- **Who has acknowledged it:**
  - MACPAC, June 2026 Report to Congress, Chapter 3: recommendation 3.2 asks CMS to build a publicly available database on plan performance that links federally mandated reports; stakeholders reported difficulty accessing and using the data. https://www.macpac.gov/wp-content/uploads/2026/06/Chapter-3-State-and-Federal-Tools-for-Ensuring-Accountability-of-Medicaid-Managed-Care-Plans.pdf [OPENED, pdftotext]
  - KFF (February 2026): reports are posted on Medicaid.gov as PDFs; format and lags limit usefulness; cross-state comparison is hard; unclear how many states post them on their own sites. Managed care covers about 78% of beneficiaries and over $458 billion in FY2024 spending. https://www.kff.org/medicaid/medicaid-managed-care-reporting-and-transparency-managed-care-program-annual-reports/ [OPENED via WebFetch]
  - HHS OIG 2023 report on high prior-authorization denial rates and limited state oversight in Medicaid managed care; a search summary says the related recommendation remains open [SEARCH-RESULT ONLY]. https://oig.hhs.gov/reports/all/2023/high-rates-of-prior-authorization-denials-by-some-plans-and-limited-state-oversight-raise-concerns-about-access-to-care-in-medicaid-managed-care
  - GAO-24-106627 recommended CMS require reporting of denial counts and appeal outcomes [SEARCH-RESULT ONLY]. https://www.gao.gov/products/gao-24-106627
  - Georgetown CCF 2021 scan of 13 states and 56 plans found little public performance information [SEARCH-RESULT ONLY]. https://ccf.georgetown.edu/2021/09/09/scan-of-13-states-medicaid-managed-care-organizations-uncovers-need-for-more-transparency/
- **Still unresolved as of late 2026?** Yes. The MACPAC recommendation is from June 2026. KFF says CMS planned an internal appeals-and-grievance dashboard for oversight (not public). Prior-authorization denial fields became required in reports submitted from June 2026, so the richest data are only now arriving.
- **How professionals handle it today:** Analysts at MACPAC, KFF and Mathematica hand-read PDFs for specific studies. State procurement teams ask bidders to self-disclose past sanctions. Advocates file records requests.
- **Why it remains unresolved:** Nobody's job (CMS collects, does not publish structured data), PDF format, inconsistent state definitions, and little political demand from states or plans for comparability.
- **Can software from an outsider help?** Yes for assembly and linkage (extracting the structured template fields from PDFs, resolving plans to parent companies, joining to CMS-0057-F prior-authorization postings, enrollment and quality ratings). No for the underlying inconsistency of what states choose to report; the tool would have to expose missingness rather than hide it.
- **Public data and access:**
  - Managed Care Program Annual Reports on Medicaid.gov: PDFs for 2023 and 2024 report years per KFF. [NOT CHECKED: my guessed URL returned 403/404 to curl and WebFetch; the real landing page and file count need confirming.]
  - CMS-0057-F prior-authorization metrics posted by Medicaid plans on their own sites since 2026-03-31 (see D04-06).
  - State external quality review reports, medical-loss-ratio summaries, network adequacy reports: separate, some not posted centrally (KFF). [NOT CHECKED]
  - Medicaid managed care enrollment by plan (Medicaid.gov / KFF tracker). [NOT CHECKED]
- **Existing solutions found (first pass):**
  - KFF issue briefs and MCO tracker: narrative analysis and enrollment by parent firm; no plan-level linked performance database found.
  - MACPAC/Mathematica contract and report reviews: internal study datasets.
  - CMS internal dashboard (planned June 2026 per KFF): not public.
  - NCQA health plan ratings: quality measures only, not denials or sanctions. (SPECULATION from general knowledge; not checked this session.)
- **Gap hypothesis:** INFERENCE: the database MACPAC asked CMS to build can be approximated from public PDFs by an outsider, and no one has published one. It is unglamorous extraction work that policy shops have not staffed.
- **Possible product angle:** An open, versioned dataset and explorer of plan-year records (denials, appeals, overturns, grievances, sanctions, recoveries) with source-page provenance, parent-company rollups and explicit "not reported" flags.
- **Who would use it:** MACPAC and state Medicaid managed-care oversight staff; state procurement evaluators; Georgetown CCF, NHeLP and legal-aid advocates; health reporters covering large Medicaid insurers.
- **News hook:** Medicaid cuts and work-requirement rollout in 2027 raise scrutiny of plan conduct; first year of mandatory prior-authorization denial reporting.
- **Biggest kill risk:** CMS publishes its own database, or the underlying data are too inconsistent to support any comparison, making the product a careful catalogue of gaps.
- **Scores (1-5):** impact 4 (66M+ enrollees, core oversight function) / gap 4 (a federal advisory body says it does not exist; none found) / recognition 3 (policy press yes, national outlets only with a strong finding) / adoption 4 (analysts can use it immediately) / sophistication 3 (document extraction, entity resolution, careful data modelling) / feasibility 4 (public PDFs, bounded volume).

### D04-03. Providers barred from one program still enrolled or paid in another: checkable from public data for the first time
- **Origin:** own discovery
- **Problem in plain terms:** Federal law expects a provider kicked out of Medicare or one state's Medicaid for cause to be removed from other states' Medicaid programs. OIG has repeatedly found that this does not reliably happen. Until 2026 outsiders could not test it; new HHS releases make a first-order check possible.
- **Concrete example:** VERIFIED: OIG's 2020 evaluation found about 1,000 terminated providers (11% of all terminated providers) improperly enrolled in state Medicaid programs or associated with $50.3 million in payments after termination, and said incomplete state data probably understated the problem.
- **Who has acknowledged it:**
  - HHS OIG, OEI-03-19-00070 (2020-03-30). One recommendation (a method to recover the federal share of improper managed-care capitation payments) is still open and unimplemented per the OIG tracker. https://oig.hhs.gov/reports/all/2020/states-could-do-more-to-prevent-terminated-providers-from-serving-medicaid-beneficiaries [OPENED via WebFetch]
  - HHS OIG, OEI-06-12-00030 (2015): 12% of providers terminated for cause in 2011 kept participating in other states' Medicaid programs [SEARCH-RESULT ONLY]. https://oig.hhs.gov/reports/all/2015/providers-terminated-from-one-state-medicaid-program-continued-participating-in-other-states
  - HHS OIG 2026 Top Management Challenges: urges CMS to focus on enrollment screening and revalidation and on getting states and managed-care plans to identify and report suspected fraud. https://www.oig.hhs.gov/documents/tmc/11981/2026_OIG_TMPCs.pdf [OPENED]
  - CMS Federal Register notices (2026-04-06 and 2026-07-23) say the new releases are meant to support public engagement in identifying fraud, waste and abuse. https://public-inspection.federalregister.gov/2026-06618.pdf and https://public-inspection.federalregister.gov/2026-14947.pdf [OPENED, pdftotext]
- **Still unresolved as of late 2026?** Unclear to partly. I found no OIG follow-up after 2020, so the current rate is unknown; that is itself the gap. The open capitation-recovery recommendation suggests the managed-care side is not closed.
- **How professionals handle it today:** State program-integrity units screen against LEIE, SAM, a CMS termination-sharing database (not public, as far as I could tell) and each other's lists; managed-care plans and employers buy commercial exclusion screening. Journalists rarely test it because the data were closed.
- **Why it remains unresolved:** Coordination across 56 programs, providers enrolled only through managed-care networks, identity ambiguity (NPIs versus state IDs), and lagging T-MSIS data.
- **Can software from an outsider help?** Partly. An outsider can now join Medicare revocations, LEIE, state termination lists and Medicaid enrollment and spending history to find apparent leakage. Each hit still needs human verification (reinstatements, appeals, name collisions), and the Medicaid data end in December 2024.
- **Public data and access:**
  - Revoked Medicare Providers and Suppliers (PECOS; snapshot 2026-02-14; enrollment-by-NPI rows; 252 KB ZIP). https://opendata.hhs.gov/datasets/medicare-revoked-providers-and-suppliers/ [CHECKED via firecrawl]
  - Medicaid Provider Enrollment Segments (T-MSIS, 2018-2024; 292.69 MB ZIP; published 2026-07-24; NPI not always present). https://opendata.hhs.gov/datasets/medicaid-provider-enrollment-segments/ [CHECKED via firecrawl; not downloaded]
  - Medicaid Provider Spending by HCPCS (2018-2024; 3.5 GB ZIP) and by NDC. https://opendata.hhs.gov/datasets/medicaid-provider-spending/ [CHECKED: page live with download link on 2026-12-18; a trade report said the file was temporarily pulled in late February 2026, SEARCH-RESULT ONLY]
  - LEIE CSV [CHECKED, see D04-01]. State Medicaid termination/exclusion lists: many states publish them in differing formats [NOT CHECKED].
- **Existing solutions found (first pass):**
  - Commercial exclusion-screening vendors (for example ProviderTrust appeared in results): sell monitoring to plans and employers; no public cross-program analysis. [SEARCH-RESULT ONLY]
  - An individual analyst posted on X that 13 excluded providers in the Medicaid spending file kept billing after exclusion [SEARCH-RESULT ONLY, unreviewed claim]. https://x.com/SamirUnni/status/2022423707033935938
  - AINPI cross-checks exclusions against directories, not payments (see D04-01).
  - OpenMedicaid (see D04-07) uses LEIE only as training labels.
- **Gap hypothesis:** INFERENCE: nobody has published a careful, reproducible cross-program reconciliation (Medicare revocation, federal exclusion, state termination, Medicaid enrollment and payment) with identity-resolution rigor and case-level verification.
- **Possible product angle:** A reconciliation pipeline that produces a small, high-precision list of apparent post-sanction enrollments or payments, each with its evidence chain and known innocent explanations, offered first to OIG, state units and reporters rather than published as accusations.
- **Who would use it:** State Medicaid program-integrity units and Medicaid Fraud Control Units (as leads); HHS OIG evaluators; investigative reporters; congressional oversight staff.
- **News hook:** The administration's 2026 fraud "crackdown" and data releases; a test of whether those releases surface anything the government missed.
- **Biggest kill risk:** Naming real providers on stale or mismatched data creates defamation exposure; true positives may be few once reinstatements are removed; the government already has better, current data.
- **Scores (1-5):** impact 3 (tens of millions of dollars and patient-safety risk, not billions) / gap 3 (pieces done casually; no rigorous public version) / recognition 4 (clear headline if hits hold up) / adoption 3 (reporters yes; agencies have their own tools) / sophistication 3 (entity resolution, temporal logic) / feasibility 4 (small public files, cheap).

### D04-04. Nursing-home money flows to related parties are opaque, and CMS suspended the new ownership disclosure deadline
- **Origin:** seed lead
- **Problem in plain terms:** Many nursing homes pay affiliated companies (landlords, management, staffing) owned by the same people. Regulators and the public cannot easily see who ultimately controls a home or how much revenue leaves through these payments. A new federal disclosure form was meant to help; CMS suspended its deadline.
- **Concrete example:** VERIFIED (as described in the senators' letter): the New Jersey Office of the State Comptroller filed a complaint in January 2026 alleging that owners of two facilities diverted tens of millions of Medicaid dollars to affiliated firms; these are the Comptroller's allegations, not findings I verified.
- **Who has acknowledged it:**
  - Senators Booker, Wyden and Warren, letter to CMS (2026-06-03): CMS indefinitely suspended the 2026-01-01 deadline for the SNF attachment to Form CMS-855A; as of February 2026 just over half of facilities had reported; cites a 2026 NEJM perspective that related-party share of revenue rose from 16.6% (2011) to 19.6% (2023). https://www.booker.senate.gov/imo/media/doc/cms_to_nursing_homes.pdf [OPENED, pdftotext]
  - HHS OIG, A-07-21-02836 (2024-12-18): 3 of 14 sampled facilities did not properly disclose related parties; 7 of 14 overstated related-party costs by more than $1.7 million; Medicare contractors did not review related-party reporting; CMS did not concur with requiring that review (recommendation closed unimplemented). Facilities reported paying $65.4 billion to related parties for FY2015-2020 periods. https://oig.hhs.gov/reports/all/2024/some-selected-skilled-nursing-facilities-did-not-comply-with-medicare-requirements-for-reporting-related-party-costs [OPENED via WebFetch]
  - GAO-23-106163 and GAO-23-104813 on limits of CMS ownership data [SEARCH-RESULT ONLY]. https://www.gao.gov/products/gao-23-106163
  - Gandhi and Olenski, NBER working paper w32258, on hidden profits via related parties [SEARCH-RESULT ONLY]. https://www.nber.org/system/files/working_papers/w32258/w32258.pdf
- **Still unresolved as of late 2026?** Yes: disclosure deadline suspended (June 2026 letter); I found no reinstatement. OIG's oversight recommendation was rejected.
- **How professionals handle it today:** Academics use Illinois and California state filings and Medicare cost reports; state comptrollers and AGs subpoena records; advocates (Consumer Voice, LTCCC) publish reports from cost-report data; reporters trace LLCs by hand through state corporate registries and property records.
- **Why it remains unresolved:** Self-reported and unaudited data, single-purpose LLC layering, a paused federal mandate, and industry opposition.
- **Can software from an outsider help?** Partly. Entity resolution over public ownership files, cost reports, corporate registries and property records can reveal control networks and related-party payment totals. It cannot establish whether prices paid were inflated; that needs books the public cannot see.
- **Public data and access:**
  - Skilled Nursing Facility All Owners (monthly; catalog entry modified 2026-11-24), SNF Change of Ownership (quarterly), SNF Enrollments, SNF Cost Report (annual), Nursing Home Chain Performance Measures (monthly): https://data.cms.gov [CHECKED: all present in https://data.cms.gov/data.json, 3,582 catalog entries].
  - Raw HCRIS SNF cost reports including related-party worksheet: https://downloads.cms.gov/FILES/HCRIS/SNF10FY2024.ZIP [CHECKED: HTTP 200, about 96 MB, last modified 2026-10-05; contents not inspected].
  - California HCAI long-term-care financial data with related-party detail [SEARCH-RESULT ONLY]. https://hcai.ca.gov/data/cost-transparency/long-term-care-facility-financial-data/
- **Existing solutions found (first pass):**
  - Joshi, "Nursing home ownership crosswalk" (Dryad, published 2026-11-12): resolves 2,192 facilities in CA, AZ, FL and WA to 759 controlling owners with 11,995 free-source citations. https://datadryad.org/dataset/doi:10.5061/dryad.nvx0k6f7j [CHECKED via Dryad API]. Four states only; ownership, not money flows.
  - CMS affiliated-entity/chain files: CMS's own grouping; GAO says CMS data cannot readily identify private equity.
  - Consumer Voice and LTCCC reports; ProPublica Nursing Home Inspect (inspections and some ownership); academic datasets. Mostly static or not national at the ultimate-owner level.
- **Gap hypothesis:** INFERENCE: no national, open, continuously updated graph links ultimate controllers to related-party payment amounts per facility-year. The four-state Dryad crosswalk shows the approach is feasible for an individual and that someone is already on the ownership half.
- **Possible product angle:** Extend ownership resolution nationally and join it to cost-report related-party payments, staffing and deficiency data, with per-edge citations.
- **Who would use it:** State long-term-care ombudsmen, AG and comptroller investigators, Senate Finance/Aging staff, health-services researchers, local reporters.
- **News hook:** Suspended disclosure deadline; rollback of the federal staffing mandate; state enforcement actions.
- **Biggest kill risk:** The Dryad author or an academic group goes national first; cost-report related-party fields prove too incomplete to support money-flow claims.
- **Scores (1-5):** impact 4 / gap 3 (active partial incumbents) / recognition 4 / adoption 4 (reporters and ombudsmen can use it directly) / sophistication 4 (multi-registry entity resolution) / feasibility 3 (50 state registries, heavy verification).

### D04-05. No reliable public record of who owns physician practices
- **Origin:** seed lead (stealth consolidation)
- **Problem in plain terms:** Hospitals, insurers and private-equity firms buy physician practices in deals too small to be reported to antitrust agencies. Researchers and state regulators cannot measure who owns what.
- **Concrete example:** VERIFIED: GAO reports that tracking acquisitions can require time-consuming manual internet searches, and that deals below the Hart-Scott-Rodino threshold need not be reported, so agencies may never learn of them.
- **Who has acknowledged it:**
  - GAO-25-107450 (2025-09-22): no single source identifies which physicians work in consolidated practices; PECOS ownership data are self-reported and unverified; proprietary data blur management-company and private-equity relationships; little evidence on insurer or private-equity ownership effects. https://files.gao.gov/reports/GAO-25-107450/index.html [OPENED via WebFetch, first 100k characters]
  - State transaction-review laws (at least 15 states by mid-2025 per law-firm trackers) exist because of this blind spot [SEARCH-RESULT ONLY]. https://www.dlapiper.com/en/insights/publications/2025/06/states-impact-on-healthcare-transactions-and-private-equity-investment-2025
- **Still unresolved as of late 2026?** Yes, on the evidence found; GAO made no data-collection recommendation in the portion I read, and I found no new federal dataset.
- **How professionals handle it today:** Buy IQVIA OneKey, PitchBook or Levin data; infer from tax IDs in claims; survey physicians; state market-oversight offices read filed notices and press releases.
- **Why it remains unresolved:** No reporting mandate, management-services-organization structures that leave nominal physician ownership intact, expensive proprietary data, and no ground truth.
- **Can software from an outsider help?** Partly. Change detection on NPPES and Medicare enrollment/reassignment files, practice websites, state corporate filings and state transaction notices can surface candidate acquisitions. Management-company control is often invisible in any public source.
- **Public data and access:** NPPES weekly/monthly files and API [API CHECKED; bulk file listing page returned no links to my curl, NOT CHECKED]; Medicare Fee-For-Service Public Provider Enrollment (quarterly; in data.cms.gov catalog, CHECKED); Hospital/SNF/hospice/home-health owner files (CHECKED in catalog; no physician-practice owner file exists); state notices such as Oregon HCMO and Massachusetts HPC material change notices posted publicly [SEARCH-RESULT ONLY].
- **Existing solutions found (first pass):** IQVIA OneKey, Avalere/Physicians Advocacy Institute reports, PitchBook, Levin (commercial; named by GAO or search results); Private Equity Stakeholder Project trackers (SPECULATION from general knowledge, not checked this session); academic one-off datasets. I found no third-party aggregator of state transaction notices.
- **Gap hypothesis:** INFERENCE: an open, citation-backed practice-ownership change log does not exist because it is labor-intensive and commercially valuable.
- **Possible product angle:** An open "acquisition candidate" feed from NPPES/enrollment diffs and web evidence, validated against state-filed notices in the states that publish them.
- **Who would use it:** State health-care market oversight analysts, state AG antitrust units, FTC/DOJ staff, health economists.
- **News hook:** Insurer-owned physician groups and private-equity roll-ups remain bipartisan targets.
- **Biggest kill risk:** Low precision without proprietary deal data; a three-month solo build cannot reach credible national coverage.
- **Scores (1-5):** impact 4 / gap 3 / recognition 3 / adoption 3 / sophistication 5 / feasibility 2.

### D04-06. Prior-authorization metrics were posted in 2026, in inconsistent formats; aggregators already exist
- **Origin:** seed lead
- **Problem in plain terms:** Since 2026-03-31, Medicare Advantage, Medicaid, CHIP and federal-exchange payers must post annual prior-authorization statistics on their own websites. There is no central repository and the CMS template is optional, so comparison is hard.
- **Concrete example:** VERIFIED: individual plan PDFs exist (for example Security Health Plan and Peak Health postings surfaced in search); The Prior Auth Index notes that some reports do not state denominators.
- **Who has acknowledged it:** CMS rule and optional template (https://www.cms.gov/files/document/prior-authorization-metrics-reporting-overview-template.pdf [SEARCH-RESULT ONLY]); HHS OIG OEI-09-24-00331 (2026-06-08): 19 MA organizations denied 12% of skilled-nursing admission requests, 18% of denials were appealed and 95% of those overturned; recommends CMS regularly collect request-level data; recommendations open (https://oig.hhs.gov/reports/all/2026/medicare-advantage-organizations-overturned-nearly-all-appealed-prior-authorization-denials-for-skilled-nursing-facility-admission-raising-concerns-about-initial-denials/ [OPENED via WebFetch]).
- **Still unresolved as of late 2026?** Partly. Posting happened; standardisation did not. A proposed rule (CMS-0062-P) would add drug metrics later [SEARCH-RESULT ONLY].
- **How professionals handle it today:** Reporters and analysts open plan PDFs one by one; KFF analyses CMS's MA plan-level data annually.
- **Why it remains unresolved:** No mandated format or central submission; aggregate metrics hide service-level patterns.
- **Can software from an outsider help?** Partly, and it is already being done.
- **Public data and access:** Payer websites (PDF/HTML, annual). No central index from CMS found.
- **Existing solutions found (first pass):**
  - The Prior Auth Index, https://www.thepriorauth.com/metrics [OPENED via WebFetch]: free public database, 402 records at the time of reading, source links, notes on non-comparability; operator not identified on the page I read.
  - Dataplex "CMS Prior Authorization Compliance Intelligence Dataset" on Snowflake Marketplace, https://docs.dataplex-consulting.com/data-catalog/cms-prior-auth-compliance-dataset [OPENED via WebFetch]: registry of posting locations and extracted values with provenance hashes; paid, coverage growing.
- **Gap hypothesis:** Narrow. What is missing is a compliance census (who failed to post) and linkage to service-level denial evidence, which the public metrics do not contain.
- **Possible product angle:** Fold these postings into D04-02 for Medicaid plans rather than build a standalone tracker.
- **Who would use it:** Provider associations (AMA, AHA), reporters, state regulators.
- **News hook:** First year of mandated disclosure; OIG's 2026 findings on overturned denials.
- **Biggest kill risk:** Two incumbents already exist; the metrics are too aggregated to rank plans fairly.
- **Scores (1-5):** impact 4 / gap 2 / recognition 4 / adoption 4 / sophistication 2 / feasibility 4.

### D04-07. The 2026 Medicaid provider-spending release produced crowd "fraud flags" of unknown validity
- **Origin:** seed lead
- **Problem in plain terms:** HHS published provider-by-procedure-by-month Medicaid spending for 2018-2024 and invited the public to hunt for fraud. Tools appeared within days that flag thousands of providers using outlier rules. Experts warn the file lacks the context needed to tell fraud from policy differences.
- **Concrete example:** VERIFIED: OpenMedicaid says it flagged 1,860 providers billing $226.2 billion (over 20% of spending in the file), built in about two days after release; its only stated accuracy metric is an AUC of 0.7762 for a model trained on 514 excluded providers. https://www.openmedicaid.org/about [OPENED via WebFetch]
- **Who has acknowledged it:**
  - KFF (2026-02-20): no diagnoses, rates, enrollment or place of service; 10 of the 20 largest "providers" in CMS's example are government agencies; T-MSIS quality for 2024 is unusable in six states and of high concern in 16 more per CMS's own atlas. https://www.kff.org/medicaid/what-newly-released-medicaid-data-do-and-dont-tell-us/ [OPENED via WebFetch]
  - CMS Federal Register notice CMS-0064-N: the drug file may include counts and amounts from denied claims, and accuracy depends on state submissions. https://public-inspection.federalregister.gov/2026-14947.pdf [OPENED]
  - STAT (2026-03-27) on home-care fraud claims and what the data show [OPENED, paywalled beyond the opening]. https://www.statnews.com/2026/03/27/medicaid-hcbs-home-care-fraud-claims-lack-evidence/
- **Still unresolved as of late 2026?** Yes in the sense that I found no published evaluation of any crowd tool's precision, and no official feedback loop for tips.
- **How professionals handle it today:** State units and OIG use claim-level data with diagnoses and beneficiary detail; they do not depend on this file. Actuaries and trade groups have published caveated use-case notes (Milliman [SEARCH-RESULT ONLY]).
- **Why it remains unresolved:** Aggregated data, no labels, low cost of publishing flags, no accountability for false positives.
- **Can software from an outsider help?** Partly: a rigorous evaluation harness (back-testing flag rules against later exclusions, revocations and DOJ cases, with state-policy adjustments) would be a real contribution. Finding fraud itself from this file is weak.
- **Public data and access:** see D04-03 for the HHS files [CHECKED]; DQ Atlas at https://www.medicaid.gov/dq-atlas/welcome [NOT CHECKED].
- **Existing solutions found (first pass):** OpenMedicaid (TheDataProject.ai); assorted individual analyses on social media; consultancy explainers. None with validated precision found.
- **Gap hypothesis:** The gap is not another flagging site but a measured answer to "how often are these flags right?"
- **Possible product angle:** An open benchmark of anomaly methods on this file with time-split ground truth and documented false-positive classes.
- **Who would use it:** Reporters deciding whether to trust flags; program-integrity analysts; academic fraud-detection researchers.
- **News hook:** Tests the administration's premise that open data plus the crowd finds fraud.
- **Biggest kill risk:** Ground truth is sparse and delayed, so results may be inconclusive; the news value is a negative finding.
- **Scores (1-5):** impact 3 / gap 2 (flagging saturated; validation open) / recognition 3 / adoption 2 / sophistication 4 / feasibility 3.

### D04-08. Coverage-denial appeals succeed often but are rarely filed; external-review decisions are public in only a few states
- **Origin:** own discovery
- **Problem in plain terms:** When insurers deny care, few patients appeal, yet appeals are frequently won. Past independent-review decisions could show patients and clinicians which arguments work, but they are published by only some states, in separate systems.
- **Concrete example:** VERIFIED: OIG found 95% of appealed skilled-nursing prior-authorization denials in MA were overturned in June 2024, with only 18% appealed.
- **Who has acknowledged it:** HHS OIG OEI-09-24-00331 [OPENED]; KFF analysis of MA data as summarised by The Prior Auth Index (11.5% of denied requests appealed; 80.7% of appeals overturned) [SECONDARY, via WebFetch of thepriorauth.com search summary]; MACPAC 2024 recommendation to publish Medicaid denials and appeals data [SEARCH-RESULT ONLY].
- **Still unresolved as of late 2026?** Yes; appeal rates remain low in the latest figures found.
- **How professionals handle it today:** Hospital appeal staff and patient advocates draft letters case by case; some use AI letter-writing services.
- **Why it remains unresolved:** Patient burden, short deadlines, opaque criteria, fragmented regulators.
- **Can software from an outsider help?** Partly. A searchable, cross-state corpus of external-review decisions with outcomes by service and plan is feasible; it helps only where decisions are published.
- **Public data and access:** California DMHC Independent Medical Review determinations since 2001, CSV on the state open-data portal, metadata modified 2026-06-01 (https://data.chhs.ca.gov/dataset/b79b3447-4c10-4ae6-84e2-1076f83bb24e [CHECKED via CKAN API; file not downloaded]); New York DFS external appeals database, per-case web pages (https://www.dfs.ny.gov/public-appeal/search returned HTTP 403 to curl [CHECKED: scripted access blocked]); other states [NOT CHECKED].
- **Existing solutions found (first pass):** State search pages; AI appeal-letter startups and nonprofits exist (SPECULATION from general knowledge; I could not run this incumbent search after the search budget ran out).
- **Gap hypothesis:** Weak to moderate; needs a proper incumbent check.
- **Possible product angle:** Cross-state decision corpus with retrieval by diagnosis, service and insurer, plus overturn statistics.
- **Who would use it:** Legal-aid health advocates, hospital denial-management teams, state consumer-assistance programs, reporters.
- **News hook:** Sustained public anger over denials; AI used by insurers.
- **Biggest kill risk:** Existing appeal-assistance products already ingest these corpora; only two or three states have usable data.
- **Scores (1-5):** impact 4 / gap 2 / recognition 3 / adoption 4 / sophistication 3 / feasibility 4.

### D04-09. Assisted-living oversight has no federal data; state inspection records are fragmented
- **Origin:** own discovery
- **Problem in plain terms:** Assisted-living facilities are regulated by states with differing rules. There is no federal inspection database, and GAO found in 2018 that many states could not even count serious incidents.
- **Concrete example:** VERIFIED: senators asked GAO on 2025-03-31 to update its 2018 report, noting that roughly one in five residents uses Medicaid for services and about 40% have dementia diagnoses.
- **Who has acknowledged it:** Senators Warren, Gillibrand and Wyden letter to GAO (2025-03-31) (https://www.warren.senate.gov/wp-content/uploads/media/doc/letter_from_warren_gillibrand_wyden_to_gao_on_state_and_federal_oversight_of_assisted_living_facilities_participating_in_medicaid_1hllm8xpybtjb.pdf [OPENED, pdftotext]); GAO-18-179 and GAO-19-599 [SEARCH-RESULT ONLY].
- **Still unresolved as of late 2026?** Yes for the federal gap; I found no GAO update. Federal critical-incident reporting rules do not take effect until at least 2027 per a senators' letter [SEARCH-RESULT ONLY].
- **How professionals handle it today:** Ombudsmen and families search state licensing sites one at a time or file records requests.
- **Why it remains unresolved:** State-only jurisdiction, no Medicare payment hook, uneven online posting.
- **Can software from an outsider help?** Partly, and others already do it.
- **Public data and access:** State licensing/inspection portals (for example Virginia DSS search [SEARCH-RESULT ONLY]); formats vary; some states require records requests.
- **Existing solutions found (first pass):** CareLookout, https://carelookout.web.app [OPENED via WebFetch]: claims 319,000+ inspection reports for 41,000+ facilities in all 50 states with AI classification; operator and openness not stated. CarePrepare: describes itself as a national assisted-living regulatory database covering over 95% of units [SEARCH-RESULT ONLY]. ProPublica has a state-by-state regulations table.
- **Gap hypothesis:** Small: an open, auditable research dataset (rather than a consumer or industry product) may be missing, but collection cost is high.
- **Possible product angle:** None recommended as a first project.
- **Who would use it:** Ombudsmen, elder-law attorneys, reporters.
- **News hook:** Past national investigations into assisted-living deaths.
- **Biggest kill risk:** Two aggregators already claim national coverage; fifty scrapers to maintain.
- **Scores (1-5):** impact 4 / gap 2 / recognition 4 / adoption 3 / sophistication 3 / feasibility 2.

### D04-10. Medicaid work-requirement verification starts January 2027 and most states are not enforcing on time
- **Origin:** own discovery
- **Problem in plain terms:** The 2025 reconciliation law requires states to verify work or exemption status for many Medicaid adults from 2027-01-01. Eligibility systems, data matching and exemption logic are not ready in most states.
- **Concrete example:** VERIFIED: as of 2026-12-11, 31 states including D.C. chose CMS's hold-harmless option, delaying enforcement through 2027-06-30; 12 did not.
- **Who has acknowledged it:** KFF (2026-12-11) (https://www.kff.org/quick-insights/31-states-have-elected-to-delay-enforcing-medicaid-work-requirements-until-june-30-2027/ [OPENED via WebFetch]); CBPP on states needing more time, and KFF state survey on system changes and data matching [SEARCH-RESULT ONLY].
- **Still unresolved as of late 2026?** Yes, by the states' own elections.
- **How professionals handle it today:** State agencies contract eligibility-system vendors; CMS offers an open-source consent-based income verification tool; nonprofits publish toolkits.
- **Why it remains unresolved:** Short statutory timeline, late guidance, legacy systems, procurement.
- **Can software from an outsider help?** Mostly no. The work sits inside state eligibility systems and vendor contracts. Beneficiary-side screeners are possible but already supplied.
- **Public data and access:** Statute, CMS guidance, state notices; no operational data are public.
- **Existing solutions found (first pass):** Code for America implementation toolkit and service blueprint; Pennsylvania/Civilla interactive guide for community partners; CMS "Emmy" verification tool; CBPP vendor-landscape analysis [all SEARCH-RESULT ONLY].
- **Gap hypothesis:** None that an unaffiliated solo developer can fill credibly.
- **Possible product angle:** Possibly an independent monitor of disenrollment outcomes once states publish data in 2027; premature now.
- **Who would use it:** n/a at this stage.
- **News hook:** Very strong (national rollout in 2027), which is why it is recorded.
- **Biggest kill risk:** Needs state adoption; well-funded civic-tech organisations are already embedded.
- **Scores (1-5):** impact 5 / gap 2 / recognition 5 / adoption 1 / sophistication 2 / feasibility 3.

## Leads checked and dropped
- **No Surprises Act arbitration backlog:** largely resolved and heavily analysed. CMS figures cited in search results show closures roughly matching initiations by early 2026; a final operations rule issued in 2026; Georgetown CHIR, Harvard, Health Affairs and CRS (R49534, 2026-12-14) already analyse the public use files. Saturated analysis; no tool gap found. [SEARCH-RESULT ONLY]
- **Hospital and Transparency-in-Coverage price files:** saturated (Turquoise, Serif, DoltHub and others per the seed; CMS tightened hospital rules effective 2026 with new allowed-amount fields and attestation). Remaining issue is data quality inside files, which incumbents are better placed to tackle. [SEARCH-RESULT ONLY]
- **Medicare Advantage denials transparency (request-level):** real and acknowledged (OIG 2026 recommendations open), but the needed data are not public; not solvable from outside. Folded into D04-06/D04-08.
- **Medicaid Fraud Control Unit and managed-care fraud-referral capacity:** real (OIG 2025 and July 2026 reports on few or no referrals from plans [SEARCH-RESULT ONLY]) but an institutional and incentive problem inside states and plans; no public data; not software-solvable by an outsider.
- **Hospice and home-health enrollment fraud / ownership churn:** real and active (CMS six-month nationwide enrollment moratorium announced 2026-05-13, citing payment suspensions for about 800 Los Angeles hospices and agencies [OPENED]; CRS R49060 notes hospice counts rose from 4,840 in 2019 to 6,706 in 2024 [SEARCH-RESULT ONLY]). Dropped as a standalone because CMS is acting with better data and says it launched a public hospice scoring system; quarterly Hospice All Owners and Enrollments files exist (CHECKED in catalog) and could be added to D04-04's ownership graph.
- **CMS National Provider Directory data-quality audit on its own:** already done in the open by AINPI (FHIR IQ). Kept only as an input to D04-01.
- **State health-care transaction notice aggregation:** no aggregator found, but volumes are small (Oregon received 11 notices in 2023 per its annual report [SEARCH-RESULT ONLY]) and law firms track the laws. Folded into D04-05 as validation data.
- **Not researched (search budget exhausted):** state directed payments opacity; cross-state medical-board discipline data; 340B program transparency. These remain open hypotheses, not findings.

## Observations
- New federal data in 2026 is the main source of openings, and also of noise. HHS's portal (opendata.hhs.gov, branded with DOGE) listed exactly four datasets on 2026-12-18; each release was followed within days by hobbyist "fraud finder" sites. Any project on these files must compete on rigor and provenance, not speed.
- CMS increasingly mandates public machine-readable publishing by regulated entities (price files, prior-authorization metrics, MA directories) without building a central index or independent validation. The recurring unmet need is a census-plus-audit layer: who published, where, and does it survive cross-checks.
- Official bodies sometimes specify the missing artifact outright. MACPAC's June 2026 recommendation for a linked public managed-care performance database is the clearest case in this territory and the best-evidenced gap I found.
- Incumbents surfaced late and sideways: an open-source directory audit (AINPI) appeared in an unrelated search about NPI fraud, and a four-state nursing-home ownership crosswalk appeared only via a Dryad hit. Later stages should search GitHub, Dryad/Zenodo and Hugging Face directly for each idea.
- Defamation risk is structural here. Anything that names providers (D04-03, D04-04, D04-07) needs evidence chains and a review step; products aimed at plans or systems (D04-01, D04-02) carry less risk.
- Ownership is a cross-cutting theme (nursing homes, hospices, physician practices). A shared open entity-resolution layer would serve several problems, but ground truth is expensive and commercial vendors are entrenched.
- Tooling notes: WebFetch cannot read most PDFs here; curl plus pdftotext worked. data.cms.gov/data.json is a fast way to confirm dataset existence and freshness. Medicaid.gov and NY DFS returned 403 to scripted requests.

## Sources consulted
Opened (read page text or extracted PDF text):
- https://www.oig.hhs.gov/documents/tmc/11981/2026_OIG_TMPCs.pdf
- https://oig.hhs.gov/reports/all/2025/many-medicare-advantage-and-medicaid-managed-care-plans-have-limited-behavioral-health-provider-networks-and-inactive-providers
- https://oig.hhs.gov/reports/all/2024/some-selected-skilled-nursing-facilities-did-not-comply-with-medicare-requirements-for-reporting-related-party-costs
- https://oig.hhs.gov/reports/all/2020/states-could-do-more-to-prevent-terminated-providers-from-serving-medicaid-beneficiaries
- https://oig.hhs.gov/reports/all/2026/medicare-advantage-organizations-overturned-nearly-all-appealed-prior-authorization-denials-for-skilled-nursing-facility-admission-raising-concerns-about-initial-denials/
- https://files.gao.gov/reports/GAO-25-107450/index.html
- https://www.macpac.gov/wp-content/uploads/2026/06/Chapter-3-State-and-Federal-Tools-for-Ensuring-Accountability-of-Medicaid-Managed-Care-Plans.pdf
- https://www.kff.org/medicaid/medicaid-managed-care-reporting-and-transparency-managed-care-program-annual-reports/
- https://www.kff.org/medicaid/what-newly-released-medicaid-data-do-and-dont-tell-us/
- https://www.kff.org/quick-insights/31-states-have-elected-to-delay-enforcing-medicaid-work-requirements-until-june-30-2027/
- https://www.cms.gov/files/document/mpf-provider-directory-implementation-office-hours-qa-09162026-final-pdf.pdf
- https://www.cms.gov/files/document/ma-provider-directory-testing-memo-05082026-final-pdf.pdf
- https://www.cms.gov/files/document/mpf-ma-provider-directory-technical-guide-11072025-final-draft-pdf.pdf
- https://www.cms.gov/newsroom/press-releases/cms-proposes-reforms-strengthen-transparency-affordability-medicare-advantage-part-d
- https://www.cms.gov/newsroom/press-releases/cms-announces-aggressive-nationwide-crackdown-fraud-six-month-hospice-home-health-agency-enrollment
- https://public-inspection.federalregister.gov/2026-06618.pdf
- https://public-inspection.federalregister.gov/2026-14947.pdf
- https://www.budget.senate.gov/imo/media/doc/ma_provider_directory_oversight_letter.pdf
- https://www.booker.senate.gov/imo/media/doc/cms_to_nursing_homes.pdf
- https://www.warren.senate.gov/wp-content/uploads/media/doc/letter_from_warren_gillibrand_wyden_to_gao_on_state_and_federal_oversight_of_assisted_living_facilities_participating_in_medicaid_1hllm8xpybtjb.pdf
- https://www.nextgov.com/digital-government/2026/11/cms-fixed-2025-medicare-plan-finder-bug-data-gaps-remain/417387/
- https://www.statnews.com/2026/03/27/medicaid-hcbs-home-care-fraud-claims-lack-evidence/ (opening only; paywalled)
- https://www.onhealthcare.tech/p/the-cms-national-provider-directory
- https://www.thepriorauth.com/metrics
- https://docs.dataplex-consulting.com/data-catalog/cms-prior-auth-compliance-dataset
- https://www.openmedicaid.org/about
- https://ainpi.vercel.app/reports/2026-05-08-update
- https://carelookout.web.app/blog/most-common-assisted-living-violations
- https://opendata.hhs.gov/ and its four dataset pages (medicaid-provider-spending, medicaid-provider-spending-ndc, medicaid-provider-enrollment-segments, medicare-revoked-providers-and-suppliers)
Data endpoints checked:
- https://data.cms.gov/data.json
- https://directory.cms.gov/
- https://npiregistry.cms.hhs.gov/api/
- https://oig.hhs.gov/exclusions/downloadables/UPDATED.csv (headers)
- https://downloads.cms.gov/FILES/HCRIS/SNF10FY2024.ZIP (headers)
- https://datadryad.org/api/v2/search (dataset doi:10.5061/dryad.nvx0k6f7j)
- https://data.chhs.ca.gov/api/3/action/package_search (IMR determinations)
- https://api.github.com/repos/FHIR-IQ/AINPI
Attempted, not readable: https://asprcmsolutions.com/insights/cms-0057-f-payer-prior-auth-metrics-public-reporting-2026/ (403); a guessed Medicaid.gov MCPAR URL (403/404); https://www.dfs.ny.gov/public-appeal/search (403).
