# Kill-screen summary

Date: 2026-12-18. 28 shortlisted ideas were each given to one adversarial analyst whose job was to find the reason the idea should not be built: an existing solution, a data or legal barrier, missing demand, or an imminent official fix. Analysts used public sources only and treated any refused request as an access limitation.

**Result: 0 survived as framed, 20 survive only as a narrower wedge (WOUNDED), 8 were killed.**

Scores are the analysts' re-scores of the surviving wedge (not the original idea) on the mission rubric: impact 25, gap 25, recognition 25, adoption 10, sophistication 10, feasibility 5. Different analysts calibrate differently, so differences of a few tenths are noise. Evidence and search logs are in the per-idea files.

| K | Idea | Verdict | Confidence | Score | I/G/R/A/S/F | One line |
|---|---|---|---|---|---|---|
| [K02](K02-prea-audit-corpus.md) | Prison-rape (PREA) audit corpus: structured dataset and auditor-consistency analysis | WOUNDED | medium | 3.75 | 4/4/4/3/2/5 | No one publishes a structured corpus of PREA audits and the data is openly downloadable and machine-generated, but named auditor-consistency analysis is statistically weak and accusation-prone; a dataset-first wedge survives. |
| [K04](K04-judges-conflict-crosscheck.md) | Continuous cross-check of federal judges' holdings against parties in their cases | WOUNDED | medium | 3.60 | 3/4/4/3/4/3 | Nobody publishes the cross-check, but the open data layer stops at 2020, the judiciary's portal blocks automation with a CAPTCHA and per-session registration, and per-judge flags are accusatory; only a periodic, human-reviewed version is buildable solo. |
| [K27](K27-non-english-content-removal.md) | Record of non-English federal web content removed, with recovered translations | WOUNDED | medium | 3.55 | 3/4/4/3/3/4 | A free, maintained policy tracker already exists and the recovered-translations library is risky with no evidenced demand, but a removal-only, URL-level evidence ledger built from Wayback captures is uncovered and found an apparently unreported 410-page removal in a short test. |
| [K01](K01-emergency-alert-accountability.md) | Emergency-alert accountability: alert timelines, message-quality audit and readiness atlas from the public IPAWS archive | WOUNDED | medium | 3.45 | 3/3/4/4/3/5 | The archive is no longer untouched: a maintained free corpus (WarnText, Nov 2026) already cleans, threads and content-codes every non-weather IPAWS alert; only a public usage atlas plus event-timeline layer remains open. |
| [K13](K13-device-report-quality-scorecard.md) | Device adverse-event reporting-quality scorecard (late, batched, misclassified reports) and recall ageing | WOUNDED | medium | 3.30 | 3/4/3/3/3/4 | No tool publishes lateness of FDA device adverse-event reports and the data are public, but a 2025 BMJ paper already took the headline and named ranking, a firm scorecard plus death reclassification risks unfair accusations, and no user has asked for it; a narrower burst monitor survives. |
| [K08](K08-government-ai-verification.md) | Independent verification of government AI: chatbot census and testing; AI found in contracts but missing from inventories | WOUNDED | medium | 3.20 | 3/4/3/3/2/4 | The contracts-versus-inventory diff and automated chatbot testing do not hold up, but a no-conversation census of public-facing U.S. government chatbots (first-screen disclosure plus inventory cross-check) is an open, lawful, small wedge. |
| [K20](K20-fcc-relabeled-devices.md) | Detecting relabeled devices and banned components in FCC equipment authorizations | WOUNDED | medium | 3.10 | 3/3/3/4/3/3 | Exhibit-forensics at scale is not collectable within access rules and the proven sectors have incumbents; only a metadata-only cross-sector "device family" graph survives, on a fragile data source. |
| [K23](K23-guestworker-certification-enforcement-link.md) | Linking H-2A/H-2B certifications to violations and debarments, including successor entities | WOUNDED | medium | 3.05 | 3/3/3/3/3/4 | The certification-to-violation join is repeatedly published prior art, the successor-entity story ran in 2023 and a free live site already covers H-2B; only a thin, maintained H-2A-only screen remains. |
| [K12](K12-bva-outcome-analytics.md) | Board of Veterans' Appeals outcome analytics: judge-level consistency and remand reasons | WOUNDED | medium | 3.05 | 3/3/3/2/4/4 | The product as framed is dead: a free, maintained site (CaseScribe VA Law Explorer) already publishes grant, denial and remand rates for 244 Veterans Law Judges with same-condition comparisons, reasons and similar-case search; only a thin one-off open consistency audit remains. |
| [K24](K24-injury-reporting-gaps.md) | Workplace-injury reporting gaps: probable non-filers and searchable case narratives | WOUNDED | medium | 3.05 | 3/3/3/3/3/4 | A named "probable non-filer" list cannot be substantiated from public data and the lookup/benchmark half is being commoditized; a narrower wedge (entity-resolved filing-continuity panel, aggregate coverage estimate updating GAO, guarded narrative search) survives. |
| [K15](K15-single-audit-intelligence.md) | Single-audit intelligence: repeat severe findings and never-filed audits | WOUNDED | medium | 3.00 | 3/3/3/3/2/5 | As framed it should not be built: GSA already ships a free public repeat-findings tracker on fac.gov, HHS launched an AI review of five years of single audits (including non-filers) in May 2026, and "never filed" cannot be substantiated from public data; only a thin lapsed-filer wedge remains. |
| [K22](K22-dam-risk-screening.md) | National dam risk screening: satellite deformation and downstream hazard creep | WOUNDED | medium | 3.00 | 3/3/3/2/4/3 | Drop the satellite-deformation half (free NASA/ASF per-point portal exists, academics are ahead, validity on small earthen dams is poor, a named owner already disputed an expert finding); a hazard-creep triage list for non-high-hazard dams survives as a narrower wedge. |
| [K26](K26-federal-data-change-monitor.md) | Automated monitor of silent changes in federal statistical and health data releases | WOUNDED | medium | 3.00 | 3/3/3/3/2/5 | The broad monitor is already being built by Harvard LIL's funded Public Data Project with dataindex.us (diff engine Binoc shipped) and ASA published the response-rate panel; only a thin, low-sophistication wedge (a live CDC cadence-adherence ledger) remains. Close to KILLED. |
| [K28](K28-fire-apparatus-price-index.md) | Open prices-paid and lead-time index for fire apparatus from council records | WOUNDED | medium | 3.00 | 3/3/3/3/2/5 | A council-records fire-truck price index has already been published as a snapshot by a commercial meeting indexer and cannot be collected competitively by one person; a small like-for-like index from public cooperative-contract award packets survives. |
| [K07](K07-public-records-compliance-index.md) | State and local public-records compliance index and cross-portal search | WOUNDED | medium | 2.95 | 3/3/3/3/2/4 | Harvesting vendor portals to rank agencies on "compliance" breaks on vendor terms, agency-controlled visibility and accusation risk; only a small observatory built from officially published request logs survives. |
| [K10](K10-sewage-overflow-record.md) | National sewage-overflow record | WOUNDED | medium | 2.95 | 3/3/3/3/2/4 | A true national record cannot be built from public data and the map of EPA's federal file already exists; a narrower, time-limited wedge survives: harmonize the state-portal layer EPA lacks and publish a measured reporting-gap audit. |
| [K18](K18-agreements-and-mandated-reports-ledger.md) | Ledger of announced versus published U.S. international agreements; mandated reports to Congress | WOUNDED | medium | 2.95 | 3/3/3/3/2/4 | Mandated-reports half is killed by an existing open project; the agreements half is covered domain by domain by four NGO trackers and State has resumed posting, leaving only a narrow cross-domain posting-clock and cross-walk wedge. |
| [K03](K03-aircraft-proximity-index.md) | Open aircraft close-proximity encounter index from public ADS-B data | WOUNDED | medium | 2.85 | 3/2/3/3/4/3 | Close to killed: an active open-source index on the same data already exists, and on 16 Dec 2026 Congress cleared a bill ordering FAA to define and publish close-proximity encounter data within 6 months of enactment; only a thin one-off study wedge remains. |
| [K16](K16-scam-pac-screen.md) | Scam-PAC spending-integrity screen from FEC filings | WOUNDED | medium | 2.80 | 3/2/3/3/3/4 | The claimed gap is false: OpenSecrets, a Princeton paper, a Stanford investigation with a public replication archive and a student project have all screened PACs this way; only a thin, legally exposed wedge (a live both-party table) remains. |
| [K09](K09-provider-directory-audit.md) | Independent accuracy audit of Medicare Advantage and payer provider directories | KILLED | medium | 2.75 | 3/2/3/3/3/3 | Two existing efforts (the actively maintained open-source AINPI audit and Defacto Health's free 124-payer accuracy report) already do most of the core job on the same public data, and true accuracy cannot be measured without phone calls or restricted claims. |
| [K25](K25-medicaid-managed-care-database.md) | Linked public database of Medicaid managed-care plan performance | WOUNDED | medium | 2.75 | 3/3/2/3/2/5 | The PDF-extraction premise is dead: CMS has published MCPAR data as analysis-ready CSV public use files with an API since 30 April 2026; only a thin plan-crosswalk and linkage wedge survives. |
| [K19](K19-datacenter-onsite-power.md) | Detecting unpermitted on-site power at data centers from permits and imagery | KILLED | high | 2.70 | 3/2/3/2/4/2 | Incumbents with tasked 30 cm imagery, drones, archived permits and lawyers already match observed on-site power to permits site by site; free imagery cannot see the equipment in time, and "unpermitted" is a litigated legal conclusion. |
| [K11](K11-boil-water-advisory-record.md) | National record of boil-water advisories | KILLED | medium | 2.60 | 3/2/3/2/2/4 | A funded nonprofit (EPIC) already collects and PWSID-links every reachable state advisory list in a free open-source national tool, a Virginia Tech lab is building the news-based national database, and a truly national record is not obtainable from public sources. |
| [K17](K17-state-campaign-finance-successor.md) | Open successor to the 50-state campaign-finance database | KILLED | high | 2.30 | 3/2/2/2/3/1 | The 50-state layer is not disappearing: OpenSecrets is moving it to its main site and a $15/month product, a free Berkeley-hosted tool already searches itemised records for 48 states, and better-resourced open rebuilds show one part-time person cannot keep 50 collectors current. |
| [K06](K06-fabricated-citation-audit.md) | Population-scale audit of fabricated citations and quotations in court opinions, filings and government documents | KILLED | medium | 2.20 | 2/2/2/2/4/2 | The opinion-level audit has already been run on the same open data and came back empty and nearly blind; filings belong to three university labs and name private individuals; the government-document half found nothing in two pilots and overlaps a commercial investigations team. |
| [K21](K21-scam-victim-forfeiture-tracing.md) | Tracing aid linking scam victims' crypto payments to federal forfeiture addresses | KILLED | high | 2.15 | 2/2/2/2/3/3 | The victim-to-seized-address link is either absent on-chain (127,271 BTC case) or hidden inside exchange accounts (the $225M USDT case, where the FBI already runs its own address-matching intake form), and generic victim trace reports already exist. |
| [K05](K05-namus-candidate-ranking.md) | Validated candidate ranking between missing-person and unidentified-remains cases | KILLED | high | 2.05 | 2/2/2/1/3/3 | Candidate ranking already reaches professionals through NCIC's daily scored cross-search and NamUs's in-app comparison, volunteers have a crowd of free twin tools (one launched 2026-12-15), and the binding constraint is record coverage and confirmation capacity, not candidate generation. |
| [K14](K14-cfpb-complaint-monitor.md) | CFPB complaint narratives archive plus surge and responsiveness monitor | KILLED | high | 1.90 | 2/1/2/2/2/5 | Every part of the idea already exists free and maintained (live trend and weekly-monitor sites, size-adjusted responsiveness rankings, archive search packages), and the headline finding was already published by ProPublica and the CFPB. |

## Per-idea detail

### K02: Prison-rape (PREA) audit corpus: structured dataset and auditor-consistency analysis

**WOUNDED** (medium confidence), score 3.75.

**Main reason.** Not killed: 13 GitHub searches, about 15 scholarly queries and newsroom checks found only the official directory (no analysis), a 2017 hand count by Prison Policy Initiative, and a November 2026 preprint on ICE audits. Wounded: in an 84-report sample, 81 of 83 parsed final reports show zero unmet standards, so auditor "consistency" has almost no outcome variance; auditor effects are confounded with agency and contractor; extraction is regex-level; nobody has explicitly asked for the dataset.

**Existing solutions that matter most.**
- [National PREA Resource Center Directory of PREA Audits](https://www.prearesourcecenter.org/audit/directory) (government; opened): Search, state-filtered CSV export and ZIP of final report PDFs for 4,085 audits initiated since 2022-06-30; auditor, dates, facility, contractor.
- [DOJ PREA Management Office Audit Oversight Program (Auditor Handbook v2.1)](https://bja.ojp.gov/doc/prea-auditor-handbook.pdf) (government; opened): Internal data-driven assessment of auditors, peer review, disciplinary review, decertification list with reasons.
- [GAO-26-107343 Federal Prisons sexual abuse report](https://www.gao.gov/products/gao-26-107343) (government; opened): Diagnosis for federal prisons: audits passed facilities with widespread abuse; contract conflicts with Handbook; seven recommendations.
- [Prison Policy Initiative 2017 audit tabulation](https://www.prisonpolicy.org/blog/2017/11/08/transgender/) (nonprofit; opened): Manual review of over 500 audits in 21 states; only 3 facilities failed.
- [Research Square preprint on ICE PREA audits (doi 10.21203/rs.3.rs-11651196/v1)](https://doi.org/10.21203/rs.3.rs-11651196/v1) (academic; opened): 230 audits of 118 immigration detention facilities; deficiencies linked to allegation rates.
- [Urban Institute OVW-funded PREA secondary analysis (award 15JOVW24GG01525MUMU)](https://www.usaspending.gov/) (academic; opened): Survey and interview data including PREA auditors; how compliance varies by facility size and type.
- [ProPublica / The Marshall Project and The Intercept reporting on PREA audits](https://theintercept.com/2026/09/29/ice-private-prison-mtc-marana-sexual-abuse-arizona/) (journalism; opened): Case-by-case checks of single audits against other records; quotes on audit flaws.
- [UCLA capstone 'Auditing Audits'](https://escholarship.org/uc/item/8964x6t9) (academic; search result only): Nine audits in three states compared for robustness.

**Surviving wedge.** An open, archived, versioned dataset of every final PREA audit report since mid-2022 (about 3,500), extracting fields the reports already state: standards exceeded/met/not met, corrective action, onsite days, population, interview sample sizes, 12-month allegation and investigation-outcome tables, and who paid. Analyses limited to facility-level allegation tables and objective checks against the Auditor Handbook's numeric minimums, reported in aggregate. Auditor name is a neutral field; no named rankings.

**Strongest headline the analyst could support.** Ten auditors conducted more than a third of the nation's 3,536 completed prison-rape audits since 2022; in a five-state sample, 81 of 83 final reports found every standard met.

**Key assumption.** That the non-pass/fail fields (corrective action, interview counts against Handbook minimums, stated allegation and investigation counts) carry enough real signal to produce findings reporters and oversight staff would act on, and that at least one newsroom or advocacy group would adopt a dataset from an unaffiliated developer.

**Not checked.** The Marshall Project archive (403), MuckRock (403), ICPSR/NACJD, Urban Institute outputs, the UCLA paper text, the 2022 Senate subcommittee report, large-state ZIP exports, XLSX export, agency-level audits, HMIP and CPT data in depth, commercial products in depth. No professional was contacted. The 84-report sample covers five small states and the parsers are unvalidated.

### K04: Continuous cross-check of federal judges' holdings against parties in their cases

**WOUNDED** (medium confidence), score 3.60.

**Main reason.** CourtListener's disclosure bulk file (parsed today) has 2,254 reports for 2019, 1,759 for 2020, 14 for 2021, 12 for 2022 and none later; last row created 2023-08-31. Reports filed since 2022 sit only on pub.jefs.uscourts.gov, which requires name and address each session and loads reCAPTCHA. Free Law Project's own scraper plan has been open and unfunded since 2024. "Continuous" is not achievable without defeating an access control, and named flags need per-item review.

**Existing solutions that matter most.**
- [Free Law Project / CourtListener financial disclosure database](https://wiki.free.law/c/courtlistener/help/data-coverage/judicial-financial-disclosures) (nonprofit / open-source data; opened): Structured disclosures and 1.9 million investment rows, effectively 2003-2020; bulk CSV and API. Data layer only, no case matching.
- [Fix the Court](https://fixthecourt.com/2026/12/widespread-judicial-ownership-of-nvidia-underscores-need-to-include-third-branch-in-any-federal-stock-ban-bill/) (nonprofit watchdog; opened): Hand analysis of 2025 reports: 199 judges listing Nvidia, 50 judges' transaction reports, posting-compliance counts, circuit-judge report database for 2021-2025.
- [Judiciary mandatory automated conflict screening (Guide to Judiciary Policy Vol. 2C Ch. 4)](https://www.uscourts.gov/file/35739/download) (government system; opened): CM/ECF screening of new matters against each judge's own financial recusal list; annual chief-judge reports to circuit councils.
- [Judiciary disclosure portal (JEFS)](https://pub.jefs.uscourts.gov/) (government system; opened): PDF reports filed 2022 onward, including transaction reports, free of charge.
- [Civil Rule 7.1 amendment (indirect 10% owners must be disclosed)](https://www.uscourts.gov/forms-rules/pending-rules-and-forms-amendments) (government rule change; opened): Requires parties to disclose publicly held grandparent owners, improving courts' internal screening inputs.
- [Wall Street Journal 2021 investigation](https://www.abajournal.com/news/article/131-federal-judges-oversaw-cases-involving-companies-in-which-they-or-their-families-owned-stock) (investigative journalism; opened): One-off match of 2010-2018 disclosures to civil dockets: 131 judges, 685 cases; three reporters, about a year.
- [Harit, Parupati, Pinto, Sadka, Journal of Accounting and Economics 2026](https://doi.org/10.1016/j.jacceco.2026.101949) (academic paper; search result only): Research-scale link between judges' disclosed holdings and case outcomes; one-off.
- [Floodlight / WWNO / Type Investigations (in The Nation)](https://www.thenation.com/article/environment/judges-louisiana-oil-conflict-of-interest/) (investigative journalism; opened): Manual review: 12 of 46 judges in Louisiana coastal cases had ties to defendants; article says almost none appear to have broken rules.

**Surviving wedge.** A twice-yearly reproducible audit, not a monitor: hand-collect portal reports after the August and November posting deadlines, parse them into an open structured dataset for 2021-2025, match individually named securities to captioned parties using CourtListener bulk dockets, and publish only aggregates plus a neutral holdings lookup. Named case overlaps go out only after manual docket verification and a request for comment, ideally through a watchdog or newsroom.

**Strongest headline the analyst could support.** Substantiable now: "The only open, structured database of federal judges' holdings stops at 2020; everything since is PDFs behind a registration form." Only after building and verifying: "Five years after 131 judges were found hearing cases involving their own stocks, a reproducible check of 2022-2025 filings finds N" (N unknown, possibly small).

**Key assumption.** Hand-collected portal reports can lawfully be parsed and republished as structured data, as Free Law Project did for earlier years, and a watchdog or newsroom will review named findings before release. Also assumes enough clear post-2022 overlaps exist to be worth reporting.

**Not checked.** Portal search, full-text search and batch limits (registration not submitted). "Judicial Integrity Tracker" page (502, no archive). Content of the 2026 accounting paper (403). GAO, Capitol Trades, ProPublica Supreme Connections (403). Lex Machina, Docket Alarm, Trellis. Private newsroom or Free Law Project matchers. Assigned-judge coverage across the full dockets file; FJC fields; SEC Exhibit 21. The holdings-to-cases join. CourtListener data licence.

### K27: Record of non-English federal web content removed, with recovered translations

**WOUNDED** (medium confidence), score 3.55.

**Main reason.** Access Multilingual Services publishes a free tracker (updated 2026-12-15, CC BY CSV) covering post-EO 14224 changes agency by agency, but it is manual and Federal Register-based with only 3 website entries. Publishing an index of non-English pages still online would hand agencies a removal list, since DOJ guidance encourages removal. Rehosting outdated translations risks harm, and no source shows frontline groups asking for it. No one publishes a dated URL-level record of removals.

**Existing solutions that matter most.**
- [Access Multilingual Services - Federal Language Access Tracker](https://accessmultilingual.com/resources/language-access-toolkit/federal-language-access-tracker) (commercial (free resource); opened): Policy-level timeline of 50 entries, agency LEP guidance status, bills, state actions; CC BY 4.0 CSVs; 3 website-removal entries (LEP.gov, EAC form, Vote.gov) citing Internet Archive copies; also 95 new I Speak cards
- [EDGI Federal Environmental Web Tracker](https://edgi-govdata-archiving.github.io/web-tracker/tabular) (nonprofit; opened): Curated before/after record of environmental federal page changes; three entries mention Spanish items
- [TIGTA report 2026-4S0-037 on IRS implementation of EO 14224](https://www.tigta.gov/sites/default/files/reports/2026-07/20264S0037fr.pdf) (government (inspector general); opened): IRS inventory: 1,677 non-English documents as of Oct 2025, 95 in 13 languages no longer supported; languages cut from 20 to 7
- [U.S. Commission on Civil Rights language access briefing report](https://www.usccr.gov/files/2026-05/language-access-report.pdf) (government (independent commission); opened): Hand-checked record of specific removals at USDA FNS and HHS; quotes a consultant on vanished poster translations
- [NPR reporting on EAC translated voter registration forms](https://www.wlrn.org/national-politics/2026-12-16/a-trump-order-led-to-an-english-only-federal-voter-registration-form-and-a-lawsuit) (journalism; opened): One agency's removals dated by hand from Wayback captures; LULAC lawsuit
- [Internet Archive Wayback Machine and CDX API](https://web.archive.org/cdx/search/cdx) (nonprofit infrastructure; opened): Holds the removed pages and capture timelines; free, no key
- [Sunlight Foundation Web Integrity Project](https://sunlightfoundation.com/web-integrity-project/) (nonprofit (dead predecessor); opened): Monitored and reported federal web removals from 2016
- [ncflaorg/hhs.gov.lep](https://github.com/ncflaorg/hhs.gov.lep) (independent developer; opened): Static mirror of HHS LEP pages; no README, 0 stars; sibling lep.gov repo is empty

**Surviving wedge.** A removal-only evidence ledger for 10 to 15 fixed high-stakes federal sites (USA.gov, HUD, EAC, Vote.gov, SSA, IRS, USCIS, FEMA, CDC, FNS, LEP.gov, Interior). Each entry: URL, detected language, last capture with non-English content, first capture redirected, errored or turned English, links to both Wayback captures, and whether the English counterpart changed since. No list of pages still online, no rehosted translations, no statements of motive.

**Strongest headline the analyst could support.** The federal government's Spanish-language portal, with at least 410 pages archived this autumn, began redirecting to English between November 8 and 14, 2026. Caveats: 6 of 410 URLs checked live; one search found no prior press report or announcement.

**Key assumption.** That reporters, litigators and oversight staff who now check Wayback captures one URL at a time would adopt a systematic ledger from an unaffiliated developer, and that hand verification can keep false positives (redesigns, moved pages, bot blocks) near zero.

**Not checked.** DOJ docket comments (regulations.gov API rate-limited). MPI, NILC and Dallas Express pages (HTTP 403). KFF Health News, The 19th, AAJC, UnidosUS not opened. OpenAlex refused; Semantic Scholar, NIH, NSF, USAspending not queried. Internet Archive terms text not readable today. Only 6 of 410 USA.gov Spanish URLs checked live; no official announcement searched beyond one query. Late-2026 SSA comparison timed out. Welsh, Irish and Canadian commissioner methods not read in detail.

### K01: Emergency-alert accountability: alert timelines, message-quality audit and readiness atlas from the public IPAWS archive

**WOUNDED** (medium confidence), score 3.45.

**Main reason.** The scouts' "no open tool" finding was wrong: GitHub code search returns 426 hits for the dataset name, and WarnText (Texas Tech, weekly updates, v0.2.3 on 2026-12-14) delivers the corpus and validated time/location codes. A second academic audit is registered on OSF. Timelines are a one-call query national newsrooms already run by hand; the atlas is a join I reproduced in minutes; delivery measurement is impossible from public data. No stated demand for a tool was found.

**Existing solutions that matter most.**
- [WarnText (Texas Tech)](https://huggingface.co/datasets/obadakr/warntext) (academic dataset and open-source code; opened): All non-NWS IPAWS messages: 35,153 real alerts from 1,269 authorities, 49,533 tests; linked updates/cancels; authority IDs; rule-based content codes (time, location validated); privacy withholding
- [FEMA List of Alerting Agencies and Organizations](https://www.fema.gov/emergency-managers/practitioners/integrated-public-alert-warning-system/public-safety-officials/alerting-authorities/agencies-organizations) (government; opened): Map and table of 2,230 authorized alerting authorities with ID, name, state, region, type
- [OpenFEMA IPAWS Archived Alerts v1](https://www.fema.gov/api/open/v1/IpawsArchivedAlerts) (government; opened): Raw CAP archive, 4.89M records, 24-hour delay, keyless
- [NBC 5 Investigates / NBC News, CBS News, ProPublica](https://www.propublica.org/article/ipaws-emergency-alerts-local-official-failures) (newsrooms; opened): Hand-built event reconstructions (Kerr County, Helene, 15 disasters) and Texas authorization gaps
- [OSF registration: Audit of WEA content outside FCC multilingual templates](https://osf.io/h5472/overview) (academic; opened): Planned hand coding plus classifier over the full archive by originator level, alert type, language
- [International Deaf Emergency archive audit (ideafe/three-senses)](https://github.com/ideafe/three-senses) (nonprofit / open source; opened): One-year audit of attached media and Spanish blocks across 16,508 archived messages, re-run Nov 2026
- [The Warn Room and University at Albany content analyses](https://www.thewarnroom.com/) (academic / consulting; opened): Warning Lexicon, 6,080 hand-coded WEAs (corpus not shared), paid message assessments and training
- [usv240/countersign](https://github.com/usv240/countersign) (independent hackathon project; opened): Minute-by-minute timelines for three events (Hawaii 2018, Los Angeles 2025, Kerr County 2025) from the archive

**Surviving wedge.** A public, journalist-facing IPAWS usage atlas and timeline site: join FEMA's 2,230 listed authorities to actual archive use (ever sent, last sent, wireless or not, Spanish, test-only), resolve each to jurisdiction and population, and generate citable county/date timelines combining local IPAWS alerts with NWS warnings from IEM. Reuse WarnText's validated codes instead of building a rival message scorer; drop delivery measurement. Every page states IPAWS is not the only warning channel.

**Strongest headline the analyst could support.** Of 2,230 agencies FEMA lists as authorized to send alerts through its national system, 986 have no real alert in the public archive (911 have no archived message at all); in 2019 GAO found fewer than one in five had ever sent a phone alert. Caveats: new joiners, states alerting on behalf of locals, and places with no emergency.

**Key assumption.** That reporters, auditors and state coordinators who now rebuild alert records by hand would switch to an unaffiliated developer's atlas and timeline pages, and that the authority-to-jurisdiction mapping can be made accurate enough that "no alert on record" is never read as an unfair accusation.

**Not checked.** Full text of the Albany papers; the California State Auditor report itself; FEMA's login-only IPAWS User Portal; vendor products behind logins; FCC docket comments; private newsroom pipelines; WarnText's test/real classification rule; population-exposure and IEM joins; Canada, Australia and UK evaluations; the third-party claim that OpenFEMA blocks some data-centre IPs. gao.gov and preventionweb.net refused automated requests (403).

### K13: Device adverse-event reporting-quality scorecard (late, batched, misclassified reports) and recall ageing

**WOUNDED** (medium confidence), score 3.30.

**Main reason.** As framed, the scorecard mostly updates Everhart et al. (BMJ 2025, public Stata code, ten manufacturers named). Raw lateness cannot separate concealment from remediation: one named firm told MedTech Dive its late reports came from a retrospective review after an inspection. Language-model "misfiled death" labels per firm would be accusations without clinical adjudication. Cohort-based live lateness is right-censored. No hospital, newsroom or agency was found requesting a continuous tool.

**Existing solutions that matter most.**
- [Everhart et al., BMJ 2025, with Mendeley data and code](https://pmc.ncbi.nlm.nih.gov/articles/PMC11898541/) (academic; opened): One-off lateness analysis of 4.43M manufacturer reports, Sept 2019 to Dec 2022; names top ten manufacturers by late reports; documents bunching; Stata code CC BY 4.0
- [BMJ summary-report study (doi 10.1136/bmj-2026-100812)](https://bmjgroup.com/medical-device-adverse-event-reports-are-often-incomplete-inaccurate-and-delayed/) (academic; opened): 6,308 summary reports July 2019 to June 2025; 55% past the 30-day deadline; completeness errors
- [Device Events](https://www.deviceevents.com/software-features/) (commercial; opened): Paid MAUDE search, keyword metrics, trend charts, monthly email alerts
- [Atlas Compliance](https://www.atlas-compliance.ai/blog/fda-maude-database) (commercial; opened): Paid Form 483 and inspection database; counts inspection citations of reporting rules by facility
- [ClearDocket](https://cleardocket.paran.app/) (independent developer; opened): 510(k), recalls and 12-month MAUDE count surges; free tier and paid plans
- [FDA AEMS and openFDA device event](https://www.fda.gov/safety/fda-adverse-event-monitoring-system-aems) (government; opened): Raw reports, consolidated dashboard, faster publication
- [GAO-26-107619 recall report](https://files.gao.gov/reports/GAO-26-107619/index.html) (government; opened): One-time recall ageing statistics FY2020-2024; both recommendations still open
- [ICIJ International Medical Devices Database](https://medicaldevices.icij.org/) (journalism; opened): 120,000+ recalls and safety notices worldwide

**Surviving wedge.** A receipt-month "old-report burst" monitor: per month and product code, how many manufacturer reports reached FDA more than 30 and more than 180 days after the awareness date the manufacturer supplied, with burst detection, missing-date share and a join to recall records. Device and reporting-site level, firm explanations linked, no league table, no "violation" wording, no language-model death reclassification in version one. Recall ageing kept as a minor module framed as FDA backlog.

**Strongest headline the analyst could support.** FDA received more than 366,000 device problem reports in the first 11 months of 2026 that manufacturers' own dates show they had known about for at least six months (openFDA counts, needs bulk-file replication and caveats).

**Key assumption.** That reporters, researchers or oversight staff will actually use a continuously updated burst monitor, and that openFDA or MAUDE bulk feeds with awareness dates survive the AEMS migration.

**Not checked.** AEMS dashboard itself; FDA warning-letter database and the cited October 2026 letter at source; BMJ appendix and Stata code in detail; how follow-up reports change awareness dates; FDA malfunction summary reporting rules and eligible codes; Device Events, Basil, Redica, Rimsys, ECRI behind logins; TGA DAEN, MHRA, Health Canada fields; any further GAO work on report timeliness; bulk-file replication of API counts. OpenAlex was rate-limited (Europe PMC used instead).

### K08: Independent verification of government AI: chatbot census and testing; AI found in contracts but missing from inventories

**WOUNDED** (medium confidence), score 3.20.

**Main reason.** Contracts half: real-data test on Texas purchases showed sparse, noisy signals (zero hits for most AI brands, 3,466 false positives for "Otter"), only two states publish inventories as data, exemptions make "missing" unprovable, and Algorithm Tips (leads for journalists) died in 2022. Testing half: terms-of-use grey zone, legal ground truth beyond a solo engineer, and Stanford RegLab, Duke and a UC Irvine team already audit chatbots. No maintained U.S. chatbot census was found.

**Existing solutions that matter most.**
- [Stanford RegLab: 'Evaluation as Due Process' (Admin. L. Rev. 77:4, Nov 2025)](https://dho.stanford.edu/wp-content/uploads/ALR.pdf) (academic; opened): Found unemployment-insurance chatbots in 25 states, audited them by hand in Aug 2024 and Jul 2025 with three questions; 14 of 25 helpful on the simplest; five used generative AI
- [GovChat (ICML 2026 AI for Law workshop)](https://icml.cc/virtual/2026/80664) (academic; opened): Catalogue of generative-AI chatbot deployments at 53 federal agencies, 50 states, 77 local governments; 3,216 chat threads from records requests
- [UC Irvine-led city chatbot evaluation protocols and tools](https://research.uci.edu/?p=35282) (academic; search result only): Per search summary: evaluation protocols, tools and a public report for Southern California city chatbots
- [Codint 'Chatbot bij gemeenten' (Netherlands)](https://codint.nl/onderzoek/chatbot-gemeenten/) (non-US analogue; opened): All 342 Dutch municipalities checked in one day: 37 had a chatbot, 20 of 37 in the Algorithm Register, first-screen disclosure scored, no conversations
- [EPIC Outsourced & Automated](https://epic.org/outsourced-automated/) (nonprofit; opened): 621 state AI contracts from records requests in 27 states and D.C. plus contract databases
- [EFF Atlas of Surveillance](https://www.atlasofsurveillance.org) (nonprofit; opened): Police technology by agency from procurement, news and records; the law-enforcement slice of 'AI found outside inventories'
- [Algorithm Tips (Northwestern Computational Journalism Lab)](http://algorithmtips.org) (dead predecessor; opened): Curated database of government algorithm leads for journalists, NSF-supported
- [GSA Site Scanning](https://api.gsa.gov/technology/site-scanning/data/site-scanning-latest.csv) (government; opened): Daily federal site scans with third-party domains; federal chat-widget census derivable in minutes

**Surviving wedge.** A recurring census of chatbots on the roughly 17,000 .gov domains: detect chat widgets by vendor fingerprint, record the first screen without sending any message (bot or AI disclosure, route to a human, disclaimers, languages), track appearance and removal, and cross-check each observed chatbot against federal, state or city AI inventories where they exist. Conversation testing is left to reporters and researchers, who gain a sampling frame.

**Strongest headline the analyst could support.** "N of 17,000 U.S. government websites now greet residents with a chatbot; only X% say it is AI on the first screen and Y% appear in any public AI inventory." (Dutch equivalent, published 2026-12-07: 37 of 342 municipalities, 54% registered.)

**Key assumption.** That a list of where government chatbots exist, with first-screen facts and inventory matches, is valuable enough on its own for reporters, auditors and researchers to use, even though it says nothing about whether the answers are right.

**Not checked.** UC Irvine project page, MuckRock, Tech Inquiry, Pavilion, Civic IQ live pages and NYC terms (403 or no connection); GovSpend, GovWin, Starbridge; NCSC, NASCIO and GovAI Coalition libraries; New York Open Book; Texas and other unpublished inventories; EPIC's Airtable; the full GovChat paper; chatbot vendor terms. No state or local site was crawled and no chatbot was messaged.

### K20: Detecting relabeled devices and banned components in FCC equipment authorizations

**WOUNDED** (medium confidence), score 3.10.

**Main reason.** Every route to exhibit files (FCC EAS, FCC API, fccid.io document pages, fcc.report) returned 403 to plain scripted requests on 2026-12-18; no bulk file exists (FCC open data holds only grantee registrations, ending 2021). The one working outsider tool imitates a browser to pass the FCC bot wall. Drones and video surveillance, where relabel detection produced enforcement, are already covered by an individual's repo, DroneXL, IPVM and FCC staff. Location-based bans reduce the value of brand-relabel detection.

**Existing solutions that matter most.**
- [FCC enforcement by hand (PSHSB, OET, Enforcement Bureau)](https://docs.fcc.gov/public/attachments/DA-26-742A1.txt) (government; opened): Case-by-case relabel and copied-test-report detection: DA 26-742 names white-labeled FCC IDs; 2026 releases found 33 FCC IDs and 40 products with copied test reports
- [FCC 26-50 Third FNPRM (white labeling, HBOM/SBOM, EAS modernization)](https://docs.fcc.gov/public/attachments/FCC-26-50A1.txt) (government (proposed rule); opened): Proposes disclosure of all producers, electrically identical products and brand names, bills of materials, and a modern EAS database
- [FCCID.io mirror and Developer API](https://api.fccid.io/) (independent mirror / commercial API; opened): 642,031 application records current to 2026-12-18; exhibits browsable; contact-derived related domains; marketplace screening API from $0 to $600 a month
- [KonradIT/dji-front-companies](https://github.com/KonradIT/dji-front-companies) (open-source / hobby; opened): Daily frequency-fingerprint scan of EAS for one drone maker's relabels; cited in FCC DA 26-742; covered by The Verge and PCMag per README
- [IPVM OEM directories and relabel investigations](https://ipvm.com/section/oeming-relabelling) (commercial trade publication; search result only): Hand-built OEM maps for Hikvision, Dahua, Uniview using FCC change-of-ID filings
- [DroneXL FCC filing coverage](https://dronexl.co/2025/10/29/drone-detective-bot-tracks-dji-linked-companies/) (trade journalism; opened): Ongoing reporting on drone relabels from FCC filings; cited repeatedly by the FCC
- [FCC EAS search, GetFCCIDList API and open data](https://opendata.fcc.gov/d/3b3k-34jp) (government; opened): Per-ID lookup; ID validation API; bulk grantee registrations (50,153 rows)
- [Restricted-party screening tools (commercial vendors and hobby repos)](https://github.com/Mattbusel/us-restricted-parties) (commercial / open-source; search result only): Entity-name screening against Covered List, Section 889, 1260H

**Surviving wedge.** A cross-sector "device family" index from authorization metadata only (no exhibit downloads): declared change-of-ID lineage with reverse lookup, shared applicant contact domains, addresses and filing agents, labs and certification bodies, and RF fingerprints (frequency pairs, emission designators), limited to Covered List equipment classes. Outputs are record-level facts with links to the filings, never claims of evasion. People are not indexed; domains and organizations are.

**Strongest headline the analyst could support.** One filing agent, dozens of brands: a public map of which 'different' wireless devices the FCC's own records tie together.

**Key assumption.** FCCID.io keeps serving FCC ID metadata pages to ordinary HTTP clients and tolerates a slow crawl, or the FCC grants allowlisted access to an individual. If neither holds, the wedge is KILLED too.

**Not checked.** IPVM paywalled pages (403); ECFS comment PDFs (403); internal FCC tooling; OpenAlex and Semantic Scholar (refused, so academic sweep is thin); China SRRC/CCC, Korea KC, Taiwan NCC records; Japan MIC API (403); commercial vendor product pages; fcc.report coverage and terms; the scout's Oct 27, 2026 law-firm alert was not re-opened; no contact made with FCC or FCCID.io about access.

### K23: Linking H-2A/H-2B certifications to violations and debarments, including successor entities

**WOUNDED** (medium confidence), score 3.05.

**Main reason.** Prior art is deep: BuzzFeed News (2015-16), a Dartmouth/legal-aid paper (2021), Investigate Midwest (2023: six of 33 banned businesses shared address, phone or owner with approved ones) and Visa Employer Watch (Oct 2026, live, H-1B/H-2B joined to WHD, OSHA and debarments). No maintained tool covers H-2A filings, so it is not killed. The debarment universe is about 45 entities, my cheap successor test found zero shared-attribute pairs, and accusation risk sits exactly where the novelty is.

**Existing solutions that matter most.**
- [Visa Employer Watch (hartmanjd/visa-employers-watch)](https://github.com/hartmanjd/visa-employers-watch) (open-source / independent developer; opened): Live free site joining H-1B and H-2B filings to 370,964 WHD cases, OSHA inspections and all DOL debarment lists; watchlist, CSV, API. Most of the H-2B half of the idea.
- [Investigate Midwest: banned H-2A employers can 'reinvent' themselves](https://investigatemidwest.org/2023/09/14/employers-banned-from-hiring-h-2a-workers-can-reinvent-themselves-to-hire-again/) (data journalism; opened): The successor-entity finding: of 33 banned businesses, six shared addresses, phones or owners with businesses approved during bans. Used WHISARD and H-2A disclosure FY2014-2023.
- [BuzzFeed News H-2 repos (The New American Slavery; The Pushovers)](https://github.com/BuzzFeedNews/2016-05-H-2-debarments-and-violations) (data journalism (dead predecessor); opened): Certification, WHISARD (FOIA) and debarment joins for H-2A and H-2B; violators certified again.
- [Johnson et al., DOL Summer Data Challenge paper and qss20_s21_proj](https://www.dol.gov/sites/dolgov/files/OASP/evaluation/pdf/Dartmouth%20College%20-%20Final%20SDC%20Paper.pdf) (academic; opened): Probabilistic match of H-2A certificates FY2014-2021 to WHD cases and legal-aid intake; predictive model; public code.
- [UHQ-Actual/H2A](https://github.com/UHQ-Actual/H2A) (independent developer; opened): H-2A disclosure risk flags plus WHD H-2A violation-history tables; static HTML report with data committed.
- [OFLC debarment list and internal screening](https://www.dol.gov/sites/dolgov/files/ETA/oflc/pdfs/Debarment_List.pdf) (government; opened): Public PDF of about 45 active H-2A debarments; GAO says DOL now cross-references debarments when screening applications (GAO-15-154 recommendation closed as implemented).
- [Canada: employers found non-compliant (TFW program)](https://www.canada.ca/en/immigration-refugees-citizenship/services/work-canada/employers-non-compliant.html) (non-U.S. government; opened): Machine-readable JSON of 1,601 non-compliant employers with legal and operating names, address, reason, penalty and status.
- [Good Jobs First Violation Tracker](https://violationtracker.goodjobsfirst.org/) (nonprofit / commercial bulk access; search result only): From memory: WHD cases above a penalty threshold with parent-company matching.

**Surviving wedge.** An H-2A-only, quarterly refreshed debarment and repeat-violator screen: use identifiers DOL publishes in the H-2A disclosure file (tax ID, phone, employer and housing address, agent) to list documented record overlaps between debarred entities and later-certified filers, attach name-plus-ZIP-linked WHD history to current labor contractors, and publish each link with source rows and neutral wording. Drop H-2B. Possibly best delivered as an H-2A contribution to Visa Employer Watch.

**Strongest headline the analyst could support.** An update of a story already told: how many of DOL's roughly 45 currently debarred H-2A employers share a tax ID, address or phone with a differently named employer certified during the ban. Alternative, weaker: employers with past H-2A violation cases were certified for about 95,000 positions in FY2026 (lawful, name-matched, partial data).

**Key assumption.** That a maintained, systematic H-2A screen is worth materially more to reporters and legal aid than the one-off manual analyses they already run, and that Visa Employer Watch does not simply add H-2A filings.

**Not checked.** Violation Tracker, EPI, Cato and PMC pages (refused or bot-checked); state contractor-licence systems; commercial compliance vendors; UK and PALM oversight; Polaris and Farmworker Justice data products; tax-ID availability in older H-2A files; the full WHD dataset (key required); whether Visa Employer Watch will be maintained; status of the legal-aid postings database.

### K12: Board of Veterans' Appeals outcome analytics: judge-level consistency and remand reasons

**WOUNDED** (medium confidence), score 3.05.

**Main reason.** CaseScribe VA Law Explorer (opened today; sitemap dated 2026-12-18) covers 940,000+ Board decisions from 2017 to 2026-04-30 with a page per judge, 242 condition pages, grant and denial reasons, a court-remand story and AI search, all free. It serves the same advocates the idea targeted. A paid Hugging Face dataset (821,117 decisions with judge and lane) and several 2026 one-off analyses add crowding. What nobody has published is the formal consistency study GAO recommended and the Board declined.

**Existing solutions that matter most.**
- [CaseScribe VA Law Explorer](https://casescribe.ai/explorer) (commercial (free tool); opened): 940,000+ decisions 2017 to 2026-04-30; 244 judge pages with grant/deny/remand rates, same-condition Board comparison, per-condition and per-year tables, reasons, similar-case AI search; most of the framed idea
- [williamTLmiller/bva-veterans-appeals-decisions (Hugging Face)](https://huggingface.co/datasets/williamTLmiller/bva-veterans-appeals-decisions) (commercial dataset; opened): Card describes a private paid release of 821,117 decisions and 2,058,699 issues (2019 to Aug 2026) with judge, lane, condition, outcome; public toy sample of 980 decisions
- [SocialCatalystLab/ape-papers apep_1316](https://github.com/SocialCatalystLab/ape-papers) (academic / automated research; opened): Judge-leniency paper on 11,422 FY2017-18 decisions, 106 judges; claims quasi-random assignment and strong judge effects
- [gohokies2005/bva-reversal-census](https://github.com/gohokies2005/bva-reversal-census) (open source; opened): Regex disposition labels for 295,756 decisions 2021 to 2025; 33.3% with at least one merits grant
- [opsarticaDev/bva-representation-pipeline](https://github.com/opsarticaDev/bva-representation-pipeline) (open source / academic replication; opened): 1.19M decisions 2010 to 2025; representation effects on outcomes
- [GAO-24-106156](https://www.gao.gov/products/gao-24-106156) (government mandate; opened): Recommended the Board study how to evaluate judges' decisional consistency; Board tracks court remands internally
- [Stanford (Ho, Handan-Nader, Ames, Marcus) quality-review study](https://law.stanford.edu/publications/quality-review-of-mass-adjudication-a-randomized-natural-experiment-at-the-board-of-veterans-appeals-2003-16/) (academic; search result only): Internal data on about 600,000 cases 2003 to 2016; GAO cites the authors on judge inconsistency
- [ratemyvso.net](https://ratemyvso.net/dc/bva-rep-outcomes) (independent; search result only): Search snippet: Board outcomes by representative type, 1992 to 2018

**Surviving wedge.** A one-off, reproducible audit of between-judge consistency in the post-2019 system: open public-domain issue-level dataset, mixed-effects model with condition, docket lane and year strata, uncertainty stated, no judge ranking, written for GAO, congressional staff, reporters and researchers. It is a study with a dataset, not a product, and its headline is partly pre-empted by CaseScribe's public judge pages.

**Strongest headline the analyst could support.** Among the Board's busiest judges, the share of issues sent back ranges from about a quarter to more than half for a similar mix of conditions, and the Board has declined GAO's request to study why. (Ten high-volume judge pages on CaseScribe showed remand rates of 26.5% to 56.6% against a same-condition Board figure near 47%; these are its unvalidated figures.)

**Key assumption.** That oversight readers want a rigorous, neutral consistency study enough to use one from an unaffiliated developer, and that within docket lane, year and condition strata case assignment is close enough to random for between-judge differences to be interpretable. Neither was confirmed.

**Not checked.** CaseScribe bulk export behind its free account (no account created); ratemyvso.net content (403); Westlaw and Lexis features; NOTUS quota story; VA OIG reports; appeals-court decision data; Reddit threads; FY2025 Board annual report; primary-source assignment rules; Australian, UK and German sources beyond one query. CaseScribe's figures are its own AI extraction and were not independently validated.

### K24: Workplace-injury reporting gaps: probable non-filers and searchable case narratives

**WOUNDED** (medium confidence), score 3.05.

**Main reason.** No public establishment register with employment size exists, so never-filers cannot be listed. OSHA's establishment_id breaks across years (40.3% of 2023 filers with 20+ employees have no same-ID record in 2024), and 26% of large filers that look "gone" reappear a year later, so name-level flags would often be wrong. Against Census CBP, large high-hazard establishments file at roughly 90-100%; the gap sits in 20-49 employee workplaces. Lookup and benchmarks already exist free (ModSignal, several repos).

**Existing solutions that matter most.**
- [OSHA ITA public data files (300A 2016-2025, case detail 2023-2025, BLS OIICS codes)](https://www.osha.gov/Establishment-Specific-Injury-and-Illness-Data) (government; opened): Raw establishment and case-level data with narratives and auto-coded injury codes; so NLP coding is not a gap
- [OSHA ITA Non-Responder Enforcement Program](https://www.osha.gov/memos/2026-03-23/injury-tracking-application-ita-non-responder-enforcement-program) (government; opened): Internal weekly match of open inspections against a possible 300A non-submitter list
- [ModSignal company OSHA lookup](https://modsignaldata.com/lookup/) (commercial; opened): Free no-login workplace lookup over 318,981 filings, 2023-2025 DART/TRIR, size-matched peer percentiles; paid briefs for brokers
- [GAO-21-122 coverage estimate](https://www.gao.gov/products/gao-21-122) (government; opened): Covered vs reporting establishments 2016-2018 using Census County Business Patterns (212,000 of 459,000 in 2018)
- [Zenodo late-filer analysis (Markovian Protocol)](https://doi.org/10.5281/zenodo.25052565) (independent; opened): Counts 2025 summaries created after the 2 March deadline (per record: 25,570 of 245,417, 10.4%), with script, CC BY 4.0
- [priyatham9/ehs-osha-analysis](https://github.com/priyatham9/ehs-osha-analysis) (open-source; opened): Pipeline and site over 2.8M 300A filings 2016-2024: implausibility screens, peer percentiles, denominator audit
- [Strategic Organizing Center annual warehouse injury analyses](https://www.cbsnews.com/news/amazon-worker-injuries-labor-union-analysis) (nonprofit; opened): In-house analyses of employer data submitted to OSHA, one employer and industry
- [OSHA Data Initiative establishment search (1996-2011)](https://www.osha.gov/ords/odi/establishment_search.html) (government (dead predecessor); opened): Name search of establishment injury rates for 1996-2011

**Surviving wedge.** "ITA filing continuity and coverage": (1) an entity-resolved panel of ITA filers 2016-2025, since OSHA's own ID breaks across years; (2) aggregate coverage ratios (filers divided by Census CBP establishments) by industry, size class and state, replicating GAO's 2016-2018 method; (3) per-company file facts only ("no matching record in the published file for year Z as of its cut-off"), with innocent explanations listed; (4) full-text narrative search with small establishments and exact dates suppressed.

**Strongest headline the analyst could support.** Large high-hazard workplaces almost all file federal injury summaries; among workplaces with 20 to 49 workers in construction trades, food plants and nursing homes, only about a third as many file as the Census counts (crude ratio, needs the full GAO method before publication).

**Key assumption.** That labor reporters, union researchers or auditors would actually use an outsider's continuity panel and coverage estimate, and that entity resolution can be made precise enough for file-fact statements about multi-establishment companies. Neither is evidenced yet.

**Not checked.** The September 2023 OIG audit and GAO's full method; the 2023 rule's preamble and public comments (likely source of stated demand); SOC, NELP, AFL-CIO and Good Jobs First pages directly (refused or search-result only); whether DOL inspection bulk files remain downloadable without a key; state-plan practices and state registries; full case-detail files (3 MB sample only); FOIA availability of OSHA's non-responder list; OpenAlex (refused, budget exhausted).

### K15: Single-audit intelligence: repeat severe findings and never-filed audits

**WOUNDED** (medium confidence), score 3.00.

**Main reason.** The repeat-findings half is covered by FAC Analytics (public Metabase dashboards on fac.gov with a Repeat Findings Tracker that reconstructs chains by UEI/EIN, findings filters, text search, CSV export), which GAO-27-108450 credits. The never-filed half needs expenditure data that is not public: only about 17,800 recipient rows had at least $1M in FY2024 prime grant obligations versus 40,000-plus filers a year, so naming probable non-filers would be an accusation built on weak inference.

**Existing solutions that matter most.**
- [FAC Analytics (GSA), incl. Repeat Findings Tracker](https://www.fac.gov/analytics/user-guide/) (government; opened): Public dashboards: repeat-finding discovery and chain reconstruction by Report ID/UEI/EIN, findings by material weakness/questioned costs/repeat, UEI-EIN crosswalk, pass-through findings, text search of findings and corrective action plans, CSV export
- [HHS AERO (Audit Enforcement and Risk Oversight)](https://www.hhs.gov/press-room/asfr-aero-audit-enforcement-risk-oversight-initiative.html) (government; search result only): AI review of five years of single-audit data for all 50 states; identified hundreds of grantees that had not submitted required audits; enforcement follow-through
- [GSA draft Late/Missing Filers dashboard (GSA-TTS/FAC issues 5153, 5139)](https://github.com/GSA-TTS/FAC/issues/5153) (government; opened): Draft list of prior submitters with no current-year submission; team notes it cannot know whether a filing is expected
- [FAC Explorer (ProcurementExpress)](https://fac.procurementexpress.com/) (commercial (free site); opened): Browse audits, findings with severity, repeat and finding-type filters, CFR-section analysis, corrective action plans, auditors, organizations, debarment checks
- [RichieSater/FederalGrantAssuranceLedger](https://github.com/RichieSater/FederalGrantAssuranceLedger) (independent open source; opened): Repeat chains (25,841 stated), corrective action plans, later USAspending obligations; explicitly treats absence from FAC as a coverage result
- [Excelsior-Argos/federal-grant-risk-screen](https://github.com/Excelsior-Argos/federal-grant-risk-screen) (independent open source; opened): Virginia subrecipient screen: audit on file and on time, findings on the agency's money, fills state risk forms
- [California State Controller single-audit status report](https://www.sco.ca.gov/Files-AUD/03-16-2026_SA_FY25.pdf) (state government; opened): Lists local governments with missing single-audit reporting packages, due dates and delinquent flag
- [ProPublica Nonprofit Explorer audits](https://projects.propublica.org/nonprofits/) (journalism nonprofit; search result only): Nonprofit pages show FAC audits and flag findings such as material weaknesses (FY2015 onward)

**Surviving wedge.** A public lapsed-and-late-filer tracker using only FAC's own records: entities that filed several consecutive years with reported federal expenditures well above the threshold and have no next audit on file N months past the nine-month deadline, plus chronic-lateness statistics and a backtest of how many flagged entities later filed. Claims limited to "no filing on record as of date X". Thin: low sophistication, and GSA holds an unpublished draft of the same query.

**Strongest headline the analyst could support.** Not yet substantiated: "N entities that reported more than $X in federal spending three years running have no audit on file M months past the deadline." Substantiable now, but already published by others: two-thirds of 2024 Medicaid single-audit findings against states were repeats.

**Key assumption.** That a material number of entities with multi-year filing histories well above the threshold have genuinely lapsed, and that GSA does not publish its existing draft Late/Missing Filers dashboard. Neither was measured today.

**Not checked.** No live FAC API query. Not opened (403/406 to curl, not retried by other means): gao.gov status table for GAO-24-106173, hhs.gov, propublica.org, singleaudit.org, alaska.gov, pandemicoversight.gov, oversight.gov HTML, oig.ed.gov. Internet Archive offline. PRAC 2026 status, Treasury OIG, GovSpend, Euna, AmpliFund, Thompson, Candid, AICPA GAQC, Truth in Accounting not checked. OpenAlex refused. I did not run a chain query in the FAC tracker.

### K22: National dam risk screening: satellite deformation and downstream hazard creep

**WOUNDED** (medium confidence), score 3.00.

**Main reason.** Per-dam InSAR flags from a non-geodesist would be indefensible claims about named dams: 85% of the 2,774 poor/unsatisfactory high-hazard dams are earthen, median length 180 m and height 9 m against 30 m pixels; an independent OPERA kill-test on levees was inconclusive (p=0.66); Virginia Tech's 41-dam result was disputed by an owner; ASF's Displacement Portal already gives officials free per-point time series. The hazard-creep half has public data, a visible signal and no public national triage list found.

**Existing solutions that matter most.**
- [ASF DAAC Displacement Portal (NASA OPERA DISP-S1)](https://displacement.asf.alaska.edu/) (government; opened): Free click-a-point displacement time series, linear fit, CSV export, velocity layer across the OPERA footprint; any engineer can look up a dam today
- [Virginia Tech national dam InSAR effort (Khorrami, Shirzaei; AGU IN42C-06)](https://news.agu.org/press-release/exposing-the-most-dangerous-dams-in-the-us/) (academic; opened): Sentinel-1 InSAR on 41 hydropower dams with Census/FEMA overlays; stated plan for a public national interactive map; Washington Post coverage
- [Singh et al., portfolio-scale OPERA DISP-S1 screening of dam failures (SSRN preprint)](https://doi.org/10.2139/ssrn.7072901) (academic; opened): Automated OPERA workflow on 10 North American failures; reports detection in 8 of 10; proposes extension to the full NID
- [FEMA DSS-WISE Lite (Univ. of Mississippi NCCHE)](https://dsswiseweb.ncche.olemiss.edu/) (government; opened): Free automated 2D dam-break modelling for FEMA, state dam safety offices and stakeholder agencies; the official tool for per-dam hazard work
- [zachdissington/insar-accountability-killtests](https://github.com/zachdissington/insar-accountability-killtests) (independent / open source (dead predecessor); opened): Same pattern tested: free InSAR versus official safety record. Tailings NO-GO; levees with OPERA DISP-S1 inconclusive (levee -16.5 vs regional -16.3 mm/yr, p=0.66); documents a false positive 850 m off the dam
- [Kravits et al. 2021, ML screening tool for dam hazard potential classification](https://doi.org/10.1061/(ASCE)WR.1943-5452.0001414) (academic; search result only): Geospatial and machine-learning screening of hazard class, aimed at state officials
- [kalchikee/dam-failure-explorer](https://github.com/kalchikee/dam-failure-explorer) (hobby project; opened): Public map of 16,805 high-hazard dams with composite score and crude Froehlich reach estimate
- [European Ground Motion Service](https://egms.land.copernicus.eu/) (non-US government; opened): Free continental InSAR explorer with time-series plots and CSV export; releases to 2020-2025; analogue of the ASF portal

**Surviving wedge.** Hazard-creep triage list only: for Low and Significant hazard dams, count structures and night population in a simplified downstream corridor (3DEP elevation plus USACE National Structure Inventory) and developed-land growth over time (Annual NLCD); publish per-state ranked "candidates for a hazard-classification review run", never "misclassified". Validate by backtest on hazard-class upgrades between archived NID snapshots. No per-dam deformation claims, no owner names.

**Strongest headline the analyst could support.** Substantiable today: "Public records show states raised the hazard class of about 600 dams in under three years, and lowered about 275." After a validated build: "N dams still classed low hazard have more than X homes built since 2000 in the valley directly below them." Not substantiable: any claim that a named dam is sinking.

**Key assumption.** That no agency or academic group already holds a usable national hazard-creep screening, and that understaffed state dam-safety programs would use an outsider's ranked list to order their own DSS-WISE Lite reviews. Both rest on a budget-limited search and on inference, not on any statement from a state engineer.

**Not checked.** AGU 2026 follow-up by Virginia Tech; full text of the Kravits paper and SSRN preprint; AP investigations, First Street, NRCS DamWatch, internal USACE/Reclamation/FERC InSAR use; internal state or FEMA hazard-creep screenings; actual OPERA pixel validity over embankments (needs login); Norway, Germany, Netherlands portals. OpenAlex was refused (shared budget exhausted); several NASA, GAO and congress.gov pages returned 403. Firecrawl budget was exceeded by one call in error.

### K26: Automated monitor of silent changes in federal statistical and health data releases

**WOUNDED** (medium confidence), score 3.00.

**Main reason.** Duplication. Binoc (harvard-lil, MIT, v0.3.0 on 2026-11-06) does format-aware dataset diffing with the stated objective of detecting and interpreting changes to federal statistical datasets, built in partnership with dataindex.us since October 2025 and funded by MacArthur and Rockefeller Brothers Fund. ASA's open response-rate spreadsheet (2026-11-17) covers 10 of 13 agencies. STAT, the Guardian, the Lancet and Annals have already published the headline findings. No hosted automated feed exists yet, so no kill rule is met cleanly.

**Existing solutions that matter most.**
- [Binoc (Harvard Library Innovation Lab, Public Data Project)](https://github.com/harvard-lil/binoc) (open-source / nonprofit; opened): Format-aware diff and changelog for dataset snapshots; draft agent skill classifying diffs by severity; partnered with dataindex.us; foundation-funded
- [dataindex.us (Federation of American Scientists)](https://dataindex.us/) (nonprofit; opened): Terminations Tracker (375 entries, CSV), Data Checkup for 120 collections, ICR change tracking, newsletters; owns the audience and press
- [ASA Response Rates Online Resource](https://www.amstat.org/policy-and-advocacy/assessing-the-health-of-the-principal-federal-statistical-agencies) (nonprofit / professional association; opened): Open spreadsheet of unit response rates and sources for surveys of 10 of 13 statistical agencies; ASA says it will maintain and expand it
- [STAT real-time change tracker for data.cdc.gov](https://www.statnews.com/2025/02/14/tracking-cdc-data-changes-trump-executive-order-targets-gender/) (data journalism; opened): Monitoring since 2025-01-31, full backup, counts of removals and row-level edits
- [Annals of Internal Medicine audit of paused CDC databases](https://doi.org/10.7326/annals-25-04022) (academic; search result only): Manual audit: 38 of 82 frequently updated CDC databases paused, using stated schedule plus 30-day grace
- [Tracking Census Dataset Changes (independent developer)](https://www.hrecht.com/census-api-datasets/) (independent project; opened): Daily automated check of 1,808 Census API endpoints; 126 added and 25 removed since July 2025
- [BEA Discontinued or Delayed Statistics inventory](https://www.bea.gov/data/discontinued-or-delayed-statistics) (government; opened): Agency's own table-level list of discontinued, delayed and no-longer-regular products with archive links
- [UK ONS Survey sample and response tracker / Office for Statistics Regulation](https://www.ons.gov.uk/economy/economicoutputandproductivity/output/articles/surveysampleandresponsetracker/latest) (non-U.S. government; opened): Statistical office publishes its own response tracker; statutory regulator handles compliance casework

**Surviving wedge.** A live, reproducible version of the Annals audit: for every data.cdc.gov dataset (and sibling HHS portals) that declares an update frequency, keep a prospective archive of catalog metadata, log each observed update, flag datasets overdue against their own schedule, and attach a human-reviewed status (ended programme, unexplained pause, resumed). Use Binoc for content changelogs. Publish as open data for dataindex.us, ASA and health reporters. Best delivered as a contribution to them rather than a rival site.

**Strongest headline the analyst could support.** "Of 112 CDC datasets that declare a daily-to-monthly update schedule, 48 are overdue: 11 were last updated in 2025-26 and 37 have been frozen for longer, with no notice saying why." Unreviewed count from the public catalog on 2026-12-18; at least one of the 11 looks like a finished historical series with stale metadata. It is a follow-up to the Annals audit, not a new story.

**Key assumption.** That dataindex.us and Harvard LIL do not ship a hosted cadence and change monitor for health datasets within the next few months, and that they or ASA would cite or ingest an outsider's reviewed ledger. Neither was verified; the dataindex.us home page already contains a commented-out section on tracking releases and planned release dates.

**Not checked.** Haver and Macrobond features; EDGI tracker page and GAO-26-107538 (both 403); BLS pages (403); full text of the Annals and Lancet papers; the Marcum paper on the Federal Data Catalog; Data Foundation, USAFacts; Eurostat, Statistics Canada; pending bills (GovInfo demo key rate-limited); OpenAlex (daily budget exhausted); private roadmaps of dataindex.us and LIL; cadence metadata on healthdata.gov and data.cms.gov; the SSRS user survey.

### K28: Open prices-paid and lead-time index for fire apparatus from council records

**WOUNDED** (medium confidence), score 3.00.

**Main reason.** Search results show Civic IQ published a council-records fire-apparatus brief on 2026-10-09 (802 items in 30 days, medians by type, median lead time 31 months, CC BY CSV); I could not open the page (HTTP 403). Its nationwide sweep yielded only about 55 unit prices a month, custom orders are not comparable, and Legistar refused automated access today. No public like-for-like series was found, so the idea is not killed.

**Existing solutions that matter most.**
- [Civic IQ fire apparatus data brief](https://civiciq.com/research/fire-apparatus-2026) (commercial; search result only): Per search summaries: council agendas, minutes and packets; 3,062 records classified; 802 items in 30 days across 47 states; median prices by apparatus type; median quoted lead time 31 months; aggregate CSV under CC BY 4.0
- ["Who Gets the Yield on a Fire Truck" blog post (jwatte.com)](https://jwatte.com/blog/who-gets-the-yield-fire-trucks-ambulances.md) (independent developer; opened): 13 purchases taken from council documents (2016 to 2025), three inflation-adjusted pairs, CPI and PPI comparison, litigation summary
- [BLS PPI series PCU3362113362117](https://api.bls.gov/publicAPI/v1/timeseries/data/PCU3362113362117) (government; opened): Official monthly producer price index for buses and firefighting vehicles built on purchased chassis
- [Florida Sheriffs Association fire and rescue contract award packets](https://flsheriffs.org/wp-content/uploads/2025/03/VEF19.0-Final-Award-Packet.pdf) (government / cooperative purchasing; opened): 2025 edition: 235 items with base price, 189 with lead time, by named make and model; 2020 bid tabulation available on the Internet Archive
- [FAMA Data & Research Committee statistics](https://www.fama.org/statistics/) (industry association; opened): Apparatus sales and order statistics distributed to member companies
- [MDL 3179 plaintiffs (In re Fire Apparatus Antitrust Litigation)](https://www.jpml.uscourts.gov/sites/jpml/files/MDL-3179-Transfer_Order-3-26.pdf) (litigation; opened): Complaint figures; would obtain manufacturer transaction data in discovery if motions to dismiss fail
- [GovSpend, Starbridge, Cloverleaf AI](https://www.govspend.com/) (commercial; opened): Subscription databases of purchase orders, meetings and budgets sold to government vendors
- [EU TED contract award notices (CPV 34144210 to 34144213)](https://api.ted.europa.eu/v3/notices/search) (non-U.S. government; opened): 3,774 award notices for firefighting vehicles since 2025-01-01 with structured value, currency and winner in many records

**Surviving wedge.** A like-for-like contract base-price and quoted-lead-time series for named apparatus models, built from public cooperative award packets and state price lists (FSA editions, Massachusetts FCAM/MAPC, South Carolina, Louisiana, others), deflated by CPI and set beside the BLS producer price series, plus a small hand-audited sample of council purchase records. Descriptive only, with no causal claims. It is small and closer to a data-journalism product than a durable tool.

**Strongest headline the analyst could support.** Contract base prices for the same ten ladder-truck models rose 59 to 78 percent between Florida's 2020 and 2025 cooperative bids, while the federal producer price index for the category barely moved. Caveats: 2020 figures are bids, base specifications were not compared, and the 2020 CPI value is unverified.

**Key assumption.** That enough vintages of public cooperative price lists exist to form a series. Only two FSA price editions (2020 bids, 2025 awards) were confirmed today, and base specifications may have changed between them. If earlier and intermediate editions cannot be found, the wedge shrinks to a single before-and-after comparison.

**Not checked.** The Civic IQ page itself (403) and whether it is updated; GovSpend, Deltek and Pavilion content; HGACBuy, NJ, BuyBoard, NASPO and GSA price lists; the FSA 2023 price packet and pre-2020 editions; FSA base-specification changes between editions; Legistar from another network; CivicClerk, Granicus, PrimeGov APIs; LocalView contents; FEMA grant vehicle awards; court docket; Congress.gov status; OpenAlex and Semantic Scholar (rate-limited). CPI March 2020 value is from memory.

### K07: State and local public-records compliance index and cross-portal search

**WOUNDED** (medium confidence), score 2.95.

**Main reason.** The framed idea needs sustained automated access to NextRequest portals through an undocumented endpoint, which CivicPlus's terms of use (2022-09-01, read via summary) prohibit. The published requests are a subset the agency itself chooses (six visibility levels plus embargo), so a "compliance index" is unsound and gives ranked agencies a reason to hide requests. GovQA's robots.txt disallows all crawlers. No pooled cross-jurisdiction log dataset exists, so a wedge on official open-data logs remains.

**Existing solutions that matter most.**
- [MuckRock state and agency statistics](https://www.muckrock.com/place/) (nonprofit; opened): Live average response days per state, per-agency response time, success rate, fee rate and overdue counts, for requests filed through MuckRock (e.g. 17,962 in California).
- [Washington JLARC public records reporting](https://leg.wa.gov/JLARC/reports/2025/PubRecordsData/default.html) (government; opened): Statutory 15-metric agency-level reporting with dashboards and Excel, 2018 to 2024; 236 agencies, 483,861 requests for 2024.
- [NYC OpenRecords FOIL Requests open dataset](https://data.cityofnewyork.us/d/kegn-anvq) (government; opened): Request-level log for 78 city agencies, 674,855 rows with submitted, due and closed dates and status, updated weekly.
- [Granicus GovQA PiPRIndex and benchmark reports](https://granicus.com/resource/2024-public-records-benchmark-report/) (commercial; search result only): Anonymised aggregate complexity index from roughly 500 GovQA customers.
- [GovSpend, Pursuit, Starbridge, NationGraph, PinPoint](https://www.technologyreview.com/2026/11/25/1149702/ai-is-straining-americas-open-records-systems/) (commercial; opened): Paid cross-jurisdiction search of records obtained by mass-filing requests, sold to sales teams.
- [Brechner FOI Project AI-request analysis](https://brechner.org/2026/11/02/scary-ai-crafted-requests-increasing-poorly-written/) (academic; opened): First measurement of AI-written requests (one federal agency, 223 log entries) with further research announced.
- [Carceral-Ecologies/LA_Public_Records](https://github.com/Carceral-Ecologies/LA_Public_Records) (open-source; opened): Time-to-close and outcome analysis of a 63,961-row export of the Los Angeles portal; documents changing public visibility.
- [biglocalnews/clean-scraper](https://github.com/biglocalnews/clean-scraper) (open-source; opened): Harvests police files from records portals for the CLEAN project.

**Surviving wedge.** An open request-log observatory using only logs governments publish themselves (NYC, Vermont, New Orleans, Chicago, Seattle, Texas OAG, Washington JLARC, Wisconsin DOJ): one normalised schema with names dropped at ingest, censoring-aware time-to-close and backlog-age statistics (no "compliance" grade), a census of which governments publish a machine-readable log, and a detector-free before/after-2023 text-shift measure. No vendor-portal harvesting and no cross-portal document search.

**Strongest headline the analyst could support.** New York City's own open data lists about 81,000 public-records requests as overdue and 34,000 open for more than two years.

**Key assumption.** That roughly ten officially published logs are enough coverage to interest researchers and reporters, and that a city-level finding from them (such as the NYC overdue counts) has not already been reported.

**Not checked.** The NextRequest JSON endpoint (undocumented, not called); CivicPlus terms in full text (403, summary only) and whether they are enforced; whether the report export works without an account; GovQA and JustFOIA beyond one robots.txt; MuckRock live site and API; Cuillier's papers; Granicus, IRG and WashCOG reports; bill texts of HB 1360 and SB 1159; prior press on NYC FOIL backlog; state mandates beyond Washington.

### K10: National sewage-overflow record

**WOUNDED** (medium confidence), score 2.95.

**Main reason.** Four problems hit the idea as framed. AP reports about half of states publish no overflow data, so "national" fails. An independent site (nationalsewerspills.com) already maps EPA's ECHO file weekly. EPA's own file is growing (147 reports in 2024Q4, 862 in 2026Q3; 24 jurisdictions) toward a stated December 2028 full implementation. No named professional was found asking for an outsider's roll-up. No tool harmonizes the state portals, which is why it is not killed.

**Existing solutions that matter most.**
- [EPA ECHO sewer overflow and bypass event download](https://echo.epa.gov/tools/data-downloads/sewer-overflow-download-summary) (government (federal); opened): Official national schema and file: 7,080 event rows, 24 jurisdictions, 708 permits, refreshed 2026-12-17; EPA calls it in development
- [National Sewer Spills](https://nationalsewerspills.com/) (commercial / independent; search result only): Independent map and explorer of the EPA ECHO overflow file, described in search snippets as updated weekly with data through Dec 8
- [Texas TCEQ Sanitary Sewer Overflows dataset](https://data.texas.gov/d/8kc5-95uk) (government (state); opened): 56,545 event rows 2010 to 2026-08-29 with volume, cause, county via Socrata API
- [Maryland Reported Sewer Overflows](https://opendata.maryland.gov/d/stgj-u72u) (government (state); opened): 3,694 rows 2023 to 2026-12-16 (older table 27,479 rows), Socrata API, public domain label
- [New York DEC Sewage Pollution Right to Know data](https://dec.ny.gov/environmental-protection/water/water-quality/sewage-pollution-right-to-know) (government (state); opened): 11.7 MB Excel workbook, 28 sheets covering 2021 to November 2026, with coordinates, cause and volume text
- [AMEND (Archive of Massachusetts ENvironmental Data)](https://openamend.org/) (independent developer / open source; opened): Open archive of Massachusetts sewage notification reports as a 5.2 MB CSV, refreshed 2026-12-18
- [Associated Press state-reporting review (March 2026)](https://wtop.com/national/2026/03/beyond-the-potomac-river-sewage-spills-threaten-cities-with-old-infrastructure-and-little-funds/) (data journalism; opened): One-off national review: about half of states do not publicly report overflows; deadline extended to 2028 for most states
- [sewagemap.co.uk and Top of the Poops (England and Wales)](https://www.sewagemap.co.uk/) (non-U.S. analogue; opened): Near real-time and annual storm-overflow maps built on mandated event-duration monitoring data; about fifteen further UK repos pushed in 2026

**Surviving wedge.** A state-portal layer and reporting-gap audit, not a national record. Ingest the states that publish event-level data but are nearly absent from EPA's file (verified: TX, MD, NC, NY, MA, CT; candidates: CA, IN, VT, FL, GA, WA), map them to EPA's Phase 2 event schema, publish versioned open files, and publish a measured comparison of EPA's file against state-published totals. Useful life is roughly until EPA's December 2028 target.

**Strongest headline the analyst could support.** EPA's national sewage-spill file lists 1,818 events for 2025; three state websites alone (Texas, Maryland, North Carolina) list 5,971. Caveat: rows are reports under differing state rules, not reconciled discharges.

**Key assumption.** That national reporters, NGOs or researchers will actually use a cross-state dataset from an unaffiliated developer during the two to three years before EPA's own file fills in; no direct evidence of this was found.

**Not checked.** Content of nationalsewerspills.com (robots.txt excludes AI agents; unknown whether it ingests state portals). EPA's Phase 2 dashboard and per-state deadlines. California flat files, Indiana zip, Connecticut Excel, Florida and Georgia data contents. About 30 other states' portals individually. 119th Congress bills (GovInfo query failed). An AOL-hosted article that returned 404. Commercial vendors were not opened.

### K18: Ledger of announced versus published U.S. international agreements; mandated reports to Congress

**WOUNDED** (medium confidence), score 2.95.

**Main reason.** Half B: tandemgov/cmr (pushed 2026-09-16, published via the Congressional Data Coalition) already parses the Clerk's list into 3,297 mandates and reconciles it with GPO filings. Half A: removals (Third Country Deportation Watch, Berkeley Reading Room), health (KFF, Public Citizen), minerals (Public Citizen map with four-level text status, updated December 2026) and trade (CFR) are tracked; State now posts monthly and added a search over 194 non-binding instruments. No cross-domain ledger was found.

**Existing solutions that matter most.**
- [tandemgov/cmr plus 'Who is complying with the CMRA?' deck](https://github.com/tandemgov/cmr) (open source / independent (Half B); opened): Deterministic parse of H. Doc. 119-4 into 3,297 mandates, matching to about 1,176 GPO CMR filings, overdue list, scoped compliance, audited precision. Does the core of Half B.
- [Public Citizen Global Trade Watch map of critical-minerals instruments](https://gtwaction.org/map-of-known-critical-minerals-related-instruments-since-2025/) (nonprofit; opened): 27 minerals deals with four evidence levels: U.S. released text; text public via partner; U.S. acknowledged, no text; announced by partner or press only
- [Third Country Deportation Watch (Human Rights First, Refugees International)](https://www.thirdcountrydeportationwatch.org/) (nonprofit; opened): Removal arrangements with at least 36 countries, links to texts, names six countries whose texts remain undisclosed
- [UC Berkeley Human Rights Center Reading Room](https://humanrights.berkeley.edu/the-reading-room.html) (academic; opened): Searchable, comparable full texts of third-country removal agreements 2025-2026
- [KFF health MOU tracker and Public Citizen health agreement texts table](https://www.kff.org/global-health-policy/kff-tracker-america-first-mou-bilateral-global-health-agreements/) (nonprofit; opened): Per-country health MOUs, which documents are public, texts by source (State, FOIA, other)
- [CFR Tracking Trump's Trade Deals](https://www.cfr.org/articles/tracking-trumps-trade-deals) (think tank; opened): Per trade deal: date announced and date text concluded or released; only deals with a written text
- [State Department Case Act Reporting pages](https://foia.state.gov/FOIALIBRARY/CaseAct2.aspx) (government; opened): Monthly non-binding instrument zips through November 2026; new search form by subject, dates, agency, country over 194 instruments; TIAS by year
- [Lawfare and CREW (Lawfare Institute v. Department of State)](https://www.lawfaremedia.org/article/why-we-re-suing-the-state-department-over-international-agreements) (nonprofit / litigation; opened): Cross-domain complaint naming more than a dozen undisclosed items; crowdsourcing further reports via a reader form

**Surviving wedge.** A neutral Case Act posting clock and cross-walk: date when each State Department Case Act file and TIAS entry first became publicly visible (Internet Archive capture records plus manual monthly downloads), report lag against entry-into-force dates, and cross-walk instruments named by the existing domain trackers against State's lists, linking out rather than duplicating. Wording limited to "not found on State's pages as of DATE"; no claim that anything is legally overdue.

**Strongest headline the analyst could support.** State Department legal-authority reports for agreements from spring 2025 did not appear in public web archives for seven to ten months (first Internet Archive capture 2026-02-07 for reports dated 2025-03-31 to 2025-06-30; capture date is an upper bound on posting date).

**Key assumption.** That a continuous, neutral measurement of State's posting lag and a cross-walk of other organisations' lists is something litigators, GAO or committee staff would actually cite, and that the gap does not close through the court case or State's catch-up before it launches.

**Not checked.** Live State pages beyond one fetch each; contents of legal-authority PDFs; GAO recommendation status page; the August 2026 opinion text; Castro-Keating bill; Senate minority report; HeinOnline and other paid libraries; Hathaway-Bradley-Goldsmith data files; Lawfare project listing (403); counterpart gazettes themselves; languages beyond Spanish and French; current GovInfo CMR counts and GPO timeliness table; TandemGov's plans for a public site.

### K03: Open aircraft close-proximity encounter index from public ADS-B data

**WOUNDED** (medium confidence), score 2.85.

**Main reason.** Two kill conditions are each mostly met. Airborne Hotspots (free, BSD-licensed code, adsb.lol data, 5,231 airports, active through Aug 2026) already publishes a nationwide encounter index. H.R. 7613 (ROTOR Act) Sec. 114, agreed by the House 413 to 9 on 16 Dec 2026, mandates an FAA definition and public encounter data in 6 months. Not fully killed because the bill was unsigned when checked, has no dedicated funding, and the incumbent excludes helicopter events and disclaims towered airports.

**Existing solutions that matter most.**
- [Airborne Hotspots (6061 Ventures LLC) / eastham/adsb_actions](https://airbornehotspots.org/) (open-source / independent developer; opened): Nationwide loss-of-separation map from adsb.lol data with replays, per-airport event rates (incl. 100 busiest towered airports), tail search, ForeFlight pack. Rule: 0.3 nm and 400 ft. Code BSD-2, data CC BY-NC.
- [ROTOR Act (H.R. 7613) Sec. 114 and 115](https://www.govinfo.gov/content/pkg/BILLS-119hr7613eas/html/BILLS-119hr7613eas.htm) (government mandate (dated); opened): FAA must set objective definitions of close proximity encounters and publish aggregated, de-identified encounter information with date and location within 6 months of enactment; event database and notification within 9 months.
- [NTSB recommendation A-26-37 (report AIR-26-02)](https://www.ntsb.gov/investigations/Pages/DCA25MA108.aspx) (government recommendation; opened): Asks FAA for an objective definition and a public database of close proximity encounters and locations.
- [FAA internal proximity analysis (ASIAS, PDARS, ARIA, AI hotspot tools)](https://www.faa.gov/newsroom/faa-statements-midair-collision-reagan-washington-national-airport) (government system (non-public); opened): FAA says it has used AI tools since Feb 2025 to find mixed helicopter and airplane hotspots; it suspended visual separation between helicopters and airplanes near busy airports in 2026.
- [ADS-B Exchange Recent Close Calls](https://www.adsbexchange.com/maps/interesting-map-activity/) (commercial; opened): Live list of aircraft pairs that recently came unusually close, with map links; labelled new for 2026.
- [Robust Analytics Risk Tracker / Aviation Safety Monitor](https://robust-analytics.com/) (commercial; opened): Buffer-encroachment safety-margin metrics for aircraft pairs in terminal areas at 26 airports; public articles.
- [UK Airprox Board](https://www.airproxboard.org.uk/reports-and-analysis/) (non-US government analogue; opened): Published reports, statistics and an interactive map of UK Airprox locations, with expert assessment.
- [Academic ADS-B proximity studies (Purdue 2024, RMC Canada 2025, Embry-Riddle 2025, MIT LL encounter models)](https://doi.org/10.1016/j.jsr.2024.09.004) (academic; search result only): One-airport or method papers on near-midair risk from surveillance data.

**Surviving wedge.** A one-off, reproducible before/after study, not a standing product: helicopter-versus-fixed-wing encounters at the 20 to 30 towered airports with charted helicopter routes, 2025 versus 2026, with a published definition and coverage normalisation, testing whether FAA's March 2026 order ending visual separation changed what open data shows. It doubles as an independent baseline against FAA's forthcoming statutory data. Aggregates only, no identifiers; best built on the incumbent's BSD code.

**Strongest headline the analyst could support.** Open flight-tracking data shows helicopter and airliner close passes at N large U.S. airports fell by X% (or did not fall) after FAA's March 2026 radar-separation order. Substantiable only with coverage normalisation and a clear caveat that open data misses non-broadcasting aircraft.

**Key assumption.** That FAA's statutory publication will be late or too thin to answer airport-level questions, and that the incumbent's author does not extend the existing tool to helicopter-versus-airliner encounters at towered airports first. If either fails, the wedge disappears.

**Not checked.** Presidential signature of H.R. 7613; NTSB CAROL status and FAA's written reply on A-26-37 (page returned no text); pages that refused requests (General Aviation News 403, a pilots' forum 403, AOL wire story 404, a local-news site 429, OpenSky 403); contents of FAA near-midair data, ASRS, CADORS, UK Airprox map, Eurocontrol tools, MITRE Teterboro work; Flightradar24, FlightAware, Cirium, PASSUR, GE products; a full historical archive run; newsroom methods.

### K16: Scam-PAC spending-integrity screen from FEC filings

**WOUNDED** (medium confidence), score 2.80.

**Main reason.** Four predecessors already operationalised the screen. The strongest (Bonica, Aug-Sept 2026) published a 662-committee indicator matrix with most K16 metrics, but only for Democratic-aligned committees and as a static snapshot. OpenSecrets ran the simple both-party screen for 2022 (86 committees). No live both-party table was found. Per Bonica and The Nation, legal letters preceded the NYT and The Bulwark not publishing his analysis. My own test: the flagged count halves (331 to 160) when the fundraising keyword list changes.

**Existing solutions that matter most.**
- [Bonica 'Hook and Squeeze' replication archive (Stanford)](https://github.com/abonica/spam_fundraising_replication_analysis) (open-source / academic / journalism; opened): 662-row PAC indicator matrix (fundraising cost per dollar, candidate-support share, vendor share, refund rate, donor age), 145 hand-coded and 316 rule-based committees, 50,000+ coded disbursements, R code
- [OpenSecrets scam-PAC screen and PAC expenditure coding](https://www.rawstory.com/richard-zeitlin-robert-piaro-scampacs/) (nonprofit; opened): 2022-cycle screen: 86 committees spending over $100k with at least 50% of itemised spending coded as fundraising; both parties; OpenSecrets codes all PAC expenditures
- [Zhao Li, 'Lemons in the Political Marketplace: A Big-Data Approach to Detect Scam PACs'](https://www.law.nyu.edu/sites/default/files/Zhao%20Li_Lemons%20in%20the%20Political%20Marketplace-1.pdf) (academic; opened): Random-forest classifier on 2010-2018 FEC data using spending categories, retiree share, donor, treasurer and vendor networks; 46 media-identified committees as training labels
- [sarahmathey/scam_pacs](https://github.com/sarahmathey/scam_pacs) (independent / student project; opened): 2024-cycle disbursement lines for 7,157 PACs (1.28M line items), payee-name clustering, PAC-payee network explorer for reporters
- [Campaign Legal Center, 'Pop-up Super PACs in the 2026 Election'](https://campaignlegal.org/sites/default/files/2026-12/Pop%20Up%20Super%20PACs%20in%20the%202026%20Election%20%282026.12.02%29.pdf) (nonprofit; opened): Manual tracing of 65 committees, about $77M, including shared and shell vendors
- [FEC bulk data, committee pages and OpenFEC API](https://www.fec.gov/data/browse-data/?tab=bulk-data) (government; opened): All raw inputs: per-committee totals, itemised disbursements, aggregates by recipient and purpose
- [ProPublica PAC Track](https://projects.propublica.org/pactrack) (journalism; opened): Super PAC spending database, now archived
- [State charity officials and AARP consumer guidance (NASCO, Minnesota AG, Colorado SOS)](https://ag.state.mn.us/Consumer/Publications/ScamPACs.asp) (government / nonprofit; opened): Tip sheets telling donors to check FEC and OpenSecrets themselves

**Surviving wedge.** An open, reproducible, continuously refreshed, both-party table of descriptive spending-composition and payee-concentration metrics for non-connected committees, with shared-treasurer and shared-payee links, focused on Republican-aligned and unaffiliated committees and the 2024 and 2026 cycles (no public indicator table found for these). No labels or scam ranking, documented classification rules, right of reply. Thin: methodologically derivative, and the best-equipped author appears to hold an all-committee pipeline already.

**Strongest headline the analyst could support.** In the 2026 cycle, 243 non-connected committees that each raised at least $250,000 from individuals passed less than a tenth of their spending on to candidates, parties or independent expenditures (caveat: the count includes lawful organising and advocacy groups).

**Key assumption.** That no maintained both-party committee-level table exists for 2024 and 2026. This rests on searches plus an unopened OpenSecrets site (403). If OpenSecrets publishes current per-committee fundraising shares or reruns its screen, or Bonica releases his all-committee metrics, the wedge closes and the verdict becomes KILLED.

**Not checked.** OpenSecrets pages and bulk data (403), including whether its 86-committee list is public; 119th Congress bill status; whether the Senate voted on the nominees after 2026-12-16; Reuters, Axios and CNN texts; Schedule E and raw e-filing address fields for officer-vendor matching; state-level PAC data; UK and Canadian third-party datasets in depth; OpenAlex and Semantic Scholar (rate-limited).

### K09: Independent accuracy audit of Medicare Advantage and payer provider directories

**KILLED** (medium confidence), score 2.75.

**Main reason.** AINPI (Apache-2.0, commits daily) already ingests the CMS directory export that now holds MA plan networks, cross-checks it against NPPES, LEIE, SAM and PECOS, harvests payer directories and engaged the rulemaking. Defacto's free report scores 124 payer directories with phone calibration. CMS's proposed rule says no CMS-maintained data source can verify any directory element. A statutory accuracy score starts in 2028, public in 2029.

**Existing solutions that matter most.**
- [AINPI (FHIR IQ)](https://github.com/FHIR-IQ/AINPI) (open source; opened): Open audit of the CMS National Provider Directory export: 24 published findings, cross-checks against NPPES, LEIE, SAM, PECOS and claims aggregates, payer FHIR directory harvester, payer-versus-directory-versus-NPPES comparison, analysis for CMS-4214-P, list of 138 MA bulk directory index URLs
- [Defacto Health National Provider Directory Accuracy Report (now H1)](https://defacto.health/2025/07/29/national-provider-directory-accuracy-july-2025-report/) (commercial, free report; opened): Accuracy scores for 124 payer directories from public APIs and machine-readable files, consensus algorithm calibrated with secret-shopper phone audits, 52 state sections, 59-page free PDF
- [REAL Health Providers Act rule CMS-4214-P (91 FR 66408)](https://www.federalregister.gov/documents/2026/10/20/2026-21420/) (government, mandated with dates; opened): Official per-plan letter-grade accuracy score from sampled analysis; CMS posts scores in a machine-readable file
- [CMS National Provider Directory bulk export](https://directory.cms.gov) (government dataset; opened): Public FHIR NDJSON with 8 resource types including InsurancePlan and PractitionerRole; 3.14 GB compressed, 42.2 GB raw
- [MedPAC directory versus encounter data analysis](https://www.medpac.gov/wp-content/uploads/2026/10/Tab-C-Physicians-in-MA-networks-Oct-2026.pdf) (government analysis; opened): Compares Ideon directory data with MA encounter data, the real ground truth for participation
- [GW Mullan Institute provider-directory-db](https://github.com/hltiunn/provider-directory-db) (academic, open data; opened): SQLite database of 540 payers' directory API endpoints with access tests; finds most require registration
- [ProviderTrust with Defacto, Provider Network Integrity report](https://providertrust.com/research-reports/provider-network-integrity-data-intelligence) (commercial report; opened): 144 payer directories checked against exclusion lists, licences and other primary sources
- [BMC Health Services Research 2024 and JAMA 2023 consistency studies](https://doi.org/10.1186/s12913-024-11269-5) (academic; opened): Cross-insurer consistency of address, phone and specialty for 449,282 physicians across 5 national insurers

**Surviving wedge.** None as a standalone project. The only uncovered slice is a contract-level (H-number) Medicare Advantage view of cross-source disagreement metrics for the 2027 and 2028 enrollment seasons, before CMS's plan-estimated grades appear in 2029. It would report disagreement, not accuracy, and is better delivered as a contribution to AINPI than as a competing build.

**Strongest headline the analyst could support.** In Medicare Advantage plans' own published directory files, X% of listed practice locations match no location the same clinician reports to Medicare. This is a disagreement statistic, not an error rate; the cross-insurer version was already published in JAMA in 2023.

**Key assumption.** That AINPI plus the Defacto report serve the same users (journalists, counselors, oversight staff, researchers) well enough that a separate per-contract scorecard would be a feature rather than a project. If H1 stops publishing and AINPI never adds plan-level output, the residual slice is larger than judged here.

**Not checked.** Ideon pricing; H1's plans for the Defacto report; full ProviderTrust report; original Washington Post article; Senate Finance 2023 and New York 2023 reports; individual vendor product pages; each payer's API terms and real rate limits; FHIR IQ's filed comment; Symphony status; marketplace and Transparency in Coverage files; whether the largest national MA organizations publish reachable bulk files; OIG 2025 report not re-opened.

### K25: Linked public database of Medicaid managed-care plan performance

**WOUNDED** (medium confidence), score 2.75.

**Main reason.** MACPAC's June 2026 chapter (endnote 7) confirms CMS published the first MCPAR public use file on 2026-04-30; I downloaded PY2023 and PY2024 (170k and 178k rows, public-domain label) plus a plan-level MLR file. The core dataset job is done by the responsible body. MACPAC still asks CMS to link the reports, and no linked database or parent rollup was found, but early users of the files already exist and the data's inconsistent state reporting caps what can be claimed.

**Existing solutions that matter most.**
- [CMS MCPAR Public Use Files (PY2023, PY2024)](https://data.medicaid.gov/dataset/66da70e7-228e-41aa-b041-6f9e433ff237) (government; opened): Plan-level appeals, grievances, fair hearings, sanctions, program integrity, overpayments and prior-authorization fields as long-format CSV with API, data dictionary and how-to page; annual updates
- [CMS MLR Summary Reports public use file](https://data.medicaid.gov/dataset/743f9f04-4473-41e2-9da2-9a89db65ee55) (government; opened): Plan-level medical loss ratios, member months and remittances; 2,783 rows, 46 states
- [KFF Medicaid Managed Care Tracker](https://www.kff.org/data-collections/medicaid-managed-care-tracker/) (nonprofit; opened): Plan-level enrollment with parent firm (2024, 42 states plus DC) and parent-firm financials; KFF says future analysis of MCPAR data is planned
- [sanjaybasu/dark-health-data (Hidden Health Data)](https://github.com/sanjaybasu/dark-health-data) (open-source / academic; opened): Open CC0 datasets extracted from Medicaid EQR technical reports, managed-care contracts (7 states) and Connecticut fair-hearing decisions; designed to link at plan level
- [Ramakrishnan and Tran, Am J Manag Care, May 2026](https://doi.org/10.37765/ajmc.2026.89914) (academic; opened): Analysis of sanctions in the 2023 reports: one-fourth not remediated, wide state variation
- [NHeLP sanctions and North Carolina MCPAR briefs](https://healthlaw.org/resource/revisiting-managed-care-sanctions/) (nonprofit; opened): Hand analysis of state sanction postings and MCPAR sanction reporting
- [DecisionPro (XenoDroid Inc.)](https://github.com/kg-modus-novus/DecisionPro) (commercial prototype; opened): Prototype for legislative analysts in Kentucky and Florida that already ingests the PY2024 MCPAR file into plan-period accountability records
- [HMA Information Services (HMAIS)](https://hmais.healthmanagement.com/) (commercial; search result only): Subscription market intelligence: plan enrollment, market share, financials, RFP documents and procurement tracking

**Surviving wedge.** A linkage layer on CMS's own files, not an extraction project: an open, reviewed plan-identity and parent-organization crosswalk joining MCPAR public use files across years, the MLR file and enrollment data; reporting-quality diagnostics (N/A fields, non-reconciling totals, zero-sanction states); and, where states post their own sanction records, a reconciliation against what they reported to CMS. No composite rankings of named insurers.

**Strongest headline the analyst could support.** Four states account for nearly half of all sanctions against Medicaid plans reported to CMS for 2024, eight jurisdictions reported none, and about a quarter of resolved appeals have no reported outcome (raw state-reported figures; a reporting-quality story, not a plan-conduct finding).

**Key assumption.** That CMS will not itself add stable plan identifiers, parent attribution or a public linked dashboard to its files in the next year or two, and that analysts would adopt an outsider's crosswalk rather than keep private ones.

**Not checked.** OpenAlex and Semantic Scholar (rate-limit refusals); site search at SHADAC, Commonwealth Fund, Urban and Mathematica (403); HMAIS content, NCQA ratings and terms, Milliman report; whether CMS's internal dashboard launched or CMS replied to MACPAC; USAspending; contents of the PDF zips; PY2025 public use file timing; state-posted sanction pages; EQR and network report availability; non-U.S. analogues beyond two searches. Firecrawl budget exceeded by one call (5 of 4).

### K19: Detecting unpermitted on-site power at data centers from permits and imagery

**KILLED** (high confidence), score 2.70.

**Main reason.** Three independent kill grounds, each from sources opened today. (1) Cleanview's behind-the-meter tracker holds satellite-dated status beside an archived air-permit link for 163 plants and has published an installed-before-permit finding; EIP publishes a free permit-status inventory of 130 plants; Floodlight, SELC and three academic groups cover operation detection. (2) Free sub-meter imagery at three test sites is from 2024-2025, before the reported 2026 equipment. (3) Permit status turns on contested exemptions.

**Existing solutions that matter most.**
- [Cleanview behind-the-meter tracker](https://cleanview.co/products/behind-the-meter-tracker) (commercial; opened): 163 data-center gas plants, 42,026 machines; status dated from satellite imagery (30 cm example) plus air_permit_url field; reported a Texas site installing turbines weeks before its permit (via aggregator)
- [Environmental Integrity Project inventory and Oil & Gas Watch](https://environmentalintegrity.org/news/ai-boom-drives-76-increase-in-proposed-gas-power-plants-for-data-centers-since-april/) (nonprofit; opened): Free xlsx of 130 proposed behind-the-meter gas plants with coordinates, permit number, permit status and dates; permit documents posted
- [Floodlight thermal-drone investigations](https://floodlightnews.org/new-jersey-data-center-federal-violation/) (investigative journalism; opened): Thermal drone confirmation of operating units versus permits at sites in Mississippi, Texas and New Jersey; Texas analysis of 38 minor-permitted data centers
- [Southern Environmental Law Center](https://www.selc.org/?s=turbines+data+center) (nonprofit law center; opened): Aerial and thermal imagery compared with permits at Memphis-area sites, plus litigation
- [Gauld et al., PNAS (MIT / Carbon Mapper)](https://doi.org/10.1073/pnas.2629795123) (academic; opened): Quantifies NOx from one data center's turbine fleet from space using TEMPO
- [Nikfarjam ESSOAr preprint](https://doi.org/10.22541/essoar.15013955/v1) (academic; opened): National design: Sentinel-2 deep learning dates construction at data-center campuses; TROPOMI and TEMPO NO2 set beside permit terms
- [SynMax Vulcan](https://blog.synmax.com/vulcan/vulcan-weekly-research-stargate-progress-860m-update-1) (commercial; opened): Satellite monitoring plus thermal drone passes to confirm which on-site generating units are running
- [Hobby permit trackers (texas-dc-tracker, permit-pipeline, data-center-generator-permits, datacenter-lens)](https://github.com/ericpeck05/texas-dc-tracker) (open source / independent; opened): TCEQ and Virginia air permits parsed to per-generator and per-turbine records; one adds satellite outlines for one county

**Surviving wedge.** None distinct. The nearest residue, an open multi-state extractor of minor-source and permit-by-rule generator registrations (the records ECHO misses), drops the imagery, is a different idea, and is already crowded by Business Insider's 1,240-site compilation, the Better Data Center Project and at least three 2026 hobby repositories.

**Strongest headline the analyst could support.** From free data only: "Federal air database lists 488 data-center facilities while state records show far more" (12 Texas rows versus at least 38 minor-permitted Texas sites per Floodlight). This is a data-quality note already implied by existing reporting, not a new finding.

**Key assumption.** That Cleanview's paid dataset really does populate satellite-dated status and air-permit links for most of its 163 plants as its data dictionary describes; the paid data itself was not inspected.

**Not checked.** Cleanview's paid data and sample files; the original Cleanview post on the Texas site (aggregator opened only); full text of the PNAS paper and the Business Insider investigation; Shelby County and Georgia portals in depth; Sierra Club, Earthjustice, Data Center Watch pages; Kayrros, Aterio, Planet products; Singapore; Semantic Scholar; OpenAlex (daily budget refused); no user interviews.

### K11: National record of boil-water advisories

**KILLED** (medium confidence), score 2.60.

**Main reason.** Two kill rules together. (1) EPIC's National Drinking Water Explorer (v1.1 July 2026, MIT code) already scrapes, standardizes, builds history and links PWSIDs for 14 states' advisory lists, for the same research/TA/regulator audience. (2) About 37 states publish no list; of 15 sources tried today, 5 were refused, unreachable, retired or closed by robots.txt; news scraping undercounts roughly ten-fold by a University of Michigan test, and Virginia Tech is already pursuing that route.

**Existing solutions that matter most.**
- [EPIC National Drinking Water Explorer (Environmental Policy Innovation Center)](https://www.policyinnovation.org/drinking-water-explorer-tool) (nonprofit; opened): Collects, standardizes and PWSID-links boil-water advisories from 14 states (OR, WV, NM, OH, RI, WA, MO, ME, AK, AR, FL, MA, LA, TX); per-system total, first and last advisory date; national/state download; MIT pipeline and front-end repos
- [Virginia Tech: Toward a National Database of Boil Water Advisories (Cook, Marston, Cohen), EGU26-7185, plus repo elidcook51/BoilWaterAdvisory](https://doi.org/10.5194/egusphere-egu26-7185) (academic; opened): The news half of the idea: GDELT discovery, web scraping, LLM extraction of location, duration, cause, dedupe; validated against Kentucky and Canadian ground truth
- [EPA Report to Congress EPA 810-R-24-003](https://in.gov/idem/cleanwater/files/dw_report_bwa_congress.pdf) (government; opened): One-time 2021 compilation, about 4,035 advisories from 20 state replies, state sites, Google and a news list; cause and system-size breakdown
- [TapWaterData boil-water advisory page](https://www.tapwaterdata.com/boil-water-advisory) (commercial; opened): Hourly live status from 7 state lists with ZIP lookup
- [WaterToday (watertoday.ca and five U.S. state sites)](https://watertoday.ca/) (commercial / non-U.S.; opened): Advisory pin maps for Canada and for New York, Georgia, Louisiana, Ohio, California
- [University of Michigan Graham Institute NewsBank advisory scraper](https://graham.umich.edu/system/files/pubs/Drinking-Water-Advisories.pdf) (academic (dead predecessor); opened): Scraped 18,462 advisory articles for Great Lakes states 2007-2019; documents roughly ten-fold undercount; cites Reynolds 2016 (20,978 alerts 2012-2014)
- [Canada CNPHI Drinking Water Advisories application / ECCC national indicator](https://www.canada.ca/en/environment-climate-change/services/environmental-indicators/boil-water-advisories.html) (non-U.S. government; opened): Shared real-time advisory application across participating jurisdictions; annual national indicator 2010-2023
- [Center for Accountability in Science 2021 news-derived list](https://accountablescience.com/about-us/) (advocacy (dead predecessor); opened): List of 2021 advisories from news articles, used by EPA

**Surviving wedge.** None worth a standalone project. Residual: an open event-level file (issue date, lift date, duration, cause, PWSID) for the roughly ten states with script-readable lists, plus a "listed as open over one year" view. EPIC already holds these rows and publishes only per-system summaries, so the wedge lasts only while EPIC withholds them; better offered as a contribution to EPIC's MIT repository or a one-off analysis.

**Strongest headline the analyst could support.** EPA's only national tally found about 4,000 boil-water advisories in a year; West Virginia's own public list shows more than 2,000 in the last twelve months (2,459 rows, 2,053 unique system-days), and Kentucky averaged about 2,150 a year from 2004 to 2020.

**Key assumption.** That EPIC keeps maintaining its advisory layer and Virginia Tech continues toward a release. EPIC's public task file shows advisory summaries last built February 2026 and several static state feeds; if both efforts stalled, the gap for an open multi-state event-level record would reopen.

**Not checked.** EPIC's release plans and state permission outcomes; Virginia Tech funding and timeline; Texas Drinking Water Watch (unreachable), Kentucky, Kansas and other state lists beyond EPIC's inventory; Congressional bills (GovInfo demo key rate-limited); OIG recommendation status; CDC, USGS, EWG, SimpleLab, AWWA pages individually; UK DWI, Norwegian and Dutch sources; dataset repositories beyond title searches; arXiv and Semantic Scholar returned empty, possibly throttled.

### K17: Open successor to the 50-state campaign-finance database

**KILLED** (high confidence), score 2.30.

**Main reason.** Three kill rules apply independently. (1) The Accountability Project (UC Berkeley Journalism) offers free itemised cross-state search: 48 states plus DC, 35 current through 2026, change log dated 2026-12-17. (2) The owner is shipping its own fix: OS Pro ($15/mo, state and federal contributions) plus a unified platform "launching in 2026"; 2025 income $4.4M. (3) A University of Chicago team with the same pipeline design reached 5 states in 3 years. The scout's claim that no open automation-first rebuild exists is false.

**Existing solutions that matter most.**
- [The Accountability Project (UC Berkeley School of Journalism; created by Investigative Reporting Workshop)](https://publicaccountability.org/) (nonprofit / journalism; opened): Free name and address search over state contribution and expenditure records for 48 states plus DC and PR; about 256M state contribution records; 35 states current through 2026; open cleaning scripts on GitHub
- [OS Pro (OpenSecrets)](https://www.ospro.org/) (commercial (nonprofit-run paid tier); opened): $15/mo or $120/yr; federal and state contributions of $200 and up, all 50 states, filters by donor, employer, occupation, recipient; export 500 records at a time
- [OpenSecrets.org state sections and donor lookup](https://www.opensecrets.org/states) (nonprofit; opened): Free top-level 50-state data: governors, legislatures, judicial officeholders, with industry coding; donor lookup at federal and state levels; annual report promises unified federal-state platform in 2026
- [Transparency USA](https://www.transparencyusa.org/) (nonprofit; opened): Free candidate, donor and payee views for 25 states; 137.64M transactions; 301,716 candidates and committees
- [Climate Cabinet Campaign Finance Tracker (University of Chicago Data Science Institute)](https://github.com/dsi-rse/climate-cabinet-campaign-finance-tracker) (open source / academic; opened): Open pipeline with the same design as the idea: collect, standardize, normalize, link (record linkage), classify; Parquet and DuckDB
- [Stanford DIME v4.0 (Bonica)](https://data.stanford.edu/dime) (academic dataset; opened): 850M+ contributions 1979-2024 with entity-resolved donor IDs, ODC-BY
- [Campaign Finance Explorer (independent developer)](https://state-campaign-finance.onconcourse.com/) (independent / hobby; opened): 51 jurisdictions, 225M records in a common schema with name normalisation, built from Accountability Project files, seven state bulk files and the FTM API
- [irworkshop/accountability_datacleaning](https://github.com/irworkshop/accountability_datacleaning) (open source; opened): Per-state R scripts and processing notes documenting source and cleaning for nearly every state (52 state folders)

**Surviving wedge.** None recommended. The only real residual gap is that no free API or openly licensed bulk file for cross-state itemised state contributions will exist from 2027-01-01. A wedge limited to states with public-domain bulk feeds (for example Washington) plus cross-state donor IDs would avoid terms problems, but its audience is mostly hobby developers; reporters and academics already have routes.

**Strongest headline the analyst could support.** "Free API and bulk access to 50-state campaign-finance data end Dec. 31; detailed state records move to a $15-a-month product whose state data currently stops at 2024." Substantiable from OpenSecrets' own pages, but it is a story about access terms and needs no new software.

**Key assumption.** That OpenSecrets continues to collect and publish state-level data after the FTM site closes, as its 2025 annual report and the FTM notice state. If it has stopped collecting after 2024, a gap in standardised, industry-coded 2026 state data would exist, though TAP and Transparency USA would still cover raw itemised records and the solo-feasibility problem would remain.

**Not checked.** Live OpenSecrets, Transparency USA and Ballotpedia pages (403; archive copies used). Whether OpenSecrets collects post-2024 state data. Sales-gated vendors (FiscalNote, Bloomberg Government, Aristotle, L2, KnowWho). Journalism listservs and social media reactions. OpenAlex (rate-limited). Per-state reuse laws. Whether TAP grants bulk files on request and its funding horizon. Dead predecessors recalled from memory were not re-verified.

### K06: Population-scale audit of fabricated citations and quotations in court opinions, filings and government documents

**KILLED** (medium confidence), score 2.20.

**Main reason.** A University of Auckland research-lab run (published 22 Oct 2026) screened 1,665,327 CourtListener opinions and 23.96M citations with a 2019-2022 placebo. 99.1% of unresolved citations had to be dropped because open data cannot adjudicate them (650,612 were Westlaw cites). It found no judge relying on a fake case, and kept only 4.8% of known incident orders. Modern fabrications sit where an outsider cannot verify.

**Existing solutions that matter most.**
- [UoA eResearch research-lab run: Fabricated citations in US court opinions](https://uoa-eresearch.github.io/citations/research-lab/runs/legal-phantom-citations-judicial-opinions/report.html) (academic; opened): Pre-registered existence screen of all CourtListener opinions 2019 to Sept 2026 with placebo period; verdict Inconclusive, no verified judicial reliance; 43 court-flagged opinions, 38 already in the Charlotin database
- [AI Hallucination Cases Database (Damien Charlotin) and PelAIkan checker](https://www.damiencharlotin.com/hallucinations/) (nonprofit/academic ledger; commercial checker; opened): 2,441 decisions (1,627 U.S.), CSV, CC BY 4.0, updated daily; the ledger of detected cases; owner also runs an automated reference checker
- [GPTZero Hallucination Check and Investigations series](https://gptzero.me/news/tag/investigations) (commercial; opened): Automated search pipeline over public reports plus human verification; published on MAHA report, Deloitte, EY, KPMG, PwC, Accenture (31 of 245 citations)
- [Princeton LePhantomCite and legal-hallucination-agent (Liu, Stammbach, Henderson)](https://blog.citp.princeton.edu/?p=19171) (academic; opened): Detection benchmark on 1,300 brief excerpts; reports over 1,000 filings with fabricated citations; verified against Westlaw
- [hallucite-org/hallucite (Cornell contact)](https://github.com/hallucite-org/hallucite) (open-source/academic; opened): Existence and name checks on real filings at scale using CourtListener bulk data, Leagle, SCOTUS and Oklahoma OSCN; GPU OCR on a compute cluster
- [Stanford RegLab PhantomDocket and ScoreMix](https://hai.stanford.edu/news/ai-might-be-flooding-state-court-houses-but-proving-it-is-another-matter) (academic; opened): Calibrated prevalence of AI-drafted complaints in four state courts; warns against pinpointing individual filings
- [Free Law Project Citation Lookup API, Eyecite, AI citator in development](https://free.law/2026/11/17/check-ai-legal-work/) (nonprofit/open-source; opened): Free existence checks against 18M+ citations; MCP connector; citator being built; state dockets from five states coming
- [Federal judiciary AI task force and circuit brief quality-control tools](https://www.pymnts.com/cpi-posts/us-judiciary-prepares-new-ai-guidance-for-federal-courts/) (government; opened): Advisory guidance expected around end of 2026; 9th, 5th and 6th Circuits use AI to flag procedural and formatting defects in briefs (per Reuters via CPI)

**Surviving wedge.** None. Two were considered and rejected: a quotation-fidelity audit of opinions against a pre-2022 baseline (untried, but no requester, inherent accusation risk, and a likely confound from the "cleaned up" quoting convention), and a monitor for court-flagged cases missing from the Charlotin ledger (5 of 43 missed; a few rows, not a project).

**Strongest headline the analyst could support.** Only nulls are substantiable today: "A screen of 1.67 million court opinions found no judge relying on a fake case, and could not see the ones already known" (already published by the Auckland run), and "About 950 DOIs in recent federal rules checked, none fake".

**Key assumption.** That the Auckland screen's failure reflects a structural limit of open case-law data (Westlaw cites, incomplete modern reporters) and not just a weak instrument. If a quotation and name-mismatch verifier on open data alone could reach useful recall and precision, the opinion audit would reopen.

**Not checked.** CourtListener API with a token; RECAP brief coverage; Westlaw, Lexis and vendor terms and products; whether GPTZero's pipeline systematically covers U.S. federal documents; free-text (non-DOI) references in agency reports; Overton and Retraction Watch policy features; full judiciary guidance text; ABA and Law360 pages (blocked or paywalled). The Auckland study is AI-agent labelled and not peer reviewed.

### K21: Tracing aid linking scam victims' crypto payments to federal forfeiture addresses

**KILLED** (high confidence), score 2.15.

**Main reason.** Usefulness depends on non-public data. The $225M complaint shows victim funds reached the seized addresses through 144 OKX accounts traced with exchange records; the seized bitcoin has been dormant since a December 2020 transfer. The E.D.N.Y. court (2026-09-25) required a trace into the seized asset itself, and a law-firm summary says a trace ending at an exchange was rejected on 2026-11-11. Remission turns on documented loss, not a wallet trace.

**Existing solutions that matter most.**
- [FBI IC3 intake form for the $225M USDT seizure](https://bt06182025.ic3.gov/) (government; opened): Victim enters the wallet address paid; page says they will be advised if they are a victim and notified how to petition. Uses the government's non-public address list.
- [FBI Operation Level Up](https://www.fbi.gov/how-we-can-help-you/victim-services/national-crimes-and-victim-resources/operation-level-up) (government; opened): Proactive notification: 8,103 crypto investment fraud victims notified as of December 2025
- [TraceBrief](https://tracebrief.io) (commercial / independent; opened): Victim-facing fund-movement report from a transaction ID: free check, EUR 49 PDF, 10 chains, up to 6 hops, licensed labels
- [Digital Defenders Group](https://digitaldefendersgroup.com/) (nonprofit; opened): Aggregates victim claims, forensic tracing, litigation briefs, counsel to intervene in forfeiture cases; publishes full $225M docket with search and MCP server
- [MetaSleuth (BlockSec)](https://metasleuth.io/) (commercial; opened): Fund-flow tracing platform with a free start
- [DOJ MLARS remission and restoration](https://www.justice.gov/criminal/criminal-mlars/victims) (government; opened): The legal route the court pointed victims to; page states more than $14B returned since 2000
- [Threat Disruption Center (DHS/DOJ with TRM Labs)](https://www.malwarebytes.com/blog/news/2026/11/us-launches-center-to-disrupt-scams-and-warn-victims-sooner) (government; opened): Government triage of victim reports, freezes and takedowns
- [UK High Court registration process, 61,000 BTC case](https://news.cnyes.com/news/id/6350445) (non-U.S. analogue; opened): Victims prove they invested in the underlying scheme; over 11,300 of 128,409 had applied by February 2026

**Surviving wedge.** None for the tracing idea. Residual observation only, unswept and unscored: an archive and deadline watch of crypto assets in forfeiture.gov notices. It is a collector, most addresses there are masked, the official search tool was not tested, and no demand evidence was found.

**Strongest headline the analyst could support.** "In one day's federal forfeiture notices most seized wallet addresses are masked; three printed in full received about $13.5M from 113 sender addresses while about $0.5M was seized." Descriptive only: senders are not shown to be victims.

**Key assumption.** That a public-chain trace from a victim's payment can reach addresses named in forfeiture filings. The complaint and court rulings opened today show it cannot in the two headline cases.

**Not checked.** PACER and CourtListener dockets directly; the E.D.N.Y. order itself (secondary sources only, one via a page summariser); CryptoSlate, Justia, FBI.gov, Arkham, Breadcrumbs, Scamwatch (refused); forfeiture.gov search tool and IC3 form behaviour (no submissions); congress.gov; AARP, state AG units, Singapore, Australia; Chainalysis and TRM victim offerings; academic literature beyond Crossref and arXiv titles (OpenAlex and Semantic Scholar refused); the hobbyist's inflow figures.

### K05: Validated candidate ranking between missing-person and unidentified-remains cases

**KILLED** (high confidence), score 2.05.

**Main reason.** Three kill rules hold. (1) Free official tools do the core job for the same users: NCIC compares each missing record daily against all unidentified records on 15 identifiers and sends scored candidate lists (up to 100 physical, 35 dental) to both agencies; NamUs has automatic comparison since 2009. (2) No professional demand found; at least eight hobby or newsroom twins exist, older ones died unadopted. (3) Validation needs resolved pairs that NamUs archives out of public view for privacy.

**Existing solutions that matter most.**
- [NCIC automatic cross-search (FBI)](https://wsp.wa.gov/wp-content/uploads/2026/08/Chapter-18-Missing-Person-File.pdf) (government; opened): Daily scored candidate lists between missing and unidentified files on 15 identifier pairs incl. scars/marks/tattoos, jewelry, dental; $.M messages to both agencies; 93,447 active missing records (end 2024)
- [NamUs automatic case comparison and analytical team](https://namus.nij.ojp.gov/about) (government; opened): In-app automatic comparisons for professional users since 2009; staff run potential comparisons, tattoo and facial searches with non-public data
- [Clutch Justice Michigan Doe Project](https://clutchjustice.com/2026/12/15/michigan-doe-project/) (journalism / open source; opened): Open scored ranking of Michigan unidentified vs nationwide missing cases incl. rarity-weighted feature terms; routes pairs to Doe Network panel
- [Doe Network Potential Match Panel](https://www.doenetwork.org/panel.php) (nonprofit; opened): Volunteer pair submissions screened against rule-outs and voted on before going to law enforcement
- [elawton1075/DoeNoMoe](https://github.com/elawton1075/DoeNoMoe) (hobby open source; opened): Automated NamUs MP/UP matching pipeline with 264 tests
- [Marius-Knipp/NamUs-Matching](https://github.com/Marius-Knipp/NamUs-Matching) (hobby open source; opened): Rule filters plus LLM scoring of clothing and feature text; one candidate reported to authorities
- [Reveal 'The Lost & The Found'](https://revealnews.org/article/the-code-for-cracking-cold-cases/) (journalism (dead predecessor); opened): 2015 newsroom tool over NamUs data for side-by-side matching with submit-possible-match
- [Intranet-Explorer/coldtrail-atlas, MississippiBrenn/Maria, BaesTheorem/missing-person](https://github.com/Intranet-Explorer/coldtrail-atlas) (hobby open source; opened): Lead finders and candidate ranking over NamUs and other public sources

**Surviving wedge.** None that meets the project's bar. The only residue is a one-off public retrospective benchmark that the many hobby matchers could be scored against. It would serve volunteers and researchers, not professionals, depends on reconstructing archived records NamUs withdraws for privacy, and would most likely show that text ranking adds little.

**Strongest headline the analyst could support.** No positive headline is substantiable without confirmations an outsider cannot obtain. The honest one is a data-quality finding: "Most federal missing-person files carry no clothing or distinguishing-feature description to match against" (from a small archived sample, needs full-data confirmation).

**Key assumption.** That candidate generation is not the binding constraint: NCIC holds 93,447 active missing records versus about 26,700 published in NamUs, so many true matches are absent from the public pool, and identifications come mainly from fingerprints, DNA and genetic genealogy. If NamUs's in-app comparison were far weaker than described and staff said they wanted outside ranking, the verdict would soften to a benchmark-first wedge.

**Not checked.** NamUs in-app comparison screen, exclusions lists and registration terms (login; AI agents disallowed). Live full-population fill rates (robots policy; archived samples only, not random). NCMEC, ViCAP, state clearinghouses, Websleuths, Unidentified Wiki, Charley Project, UK MPU and INTERPOL pages (refused or not opened). Whether any hobby tool produced a confirmed identification. FY2025 NamUs annual report. No professionals contacted. Firecrawl used 5 times, one over budget.

### K14: CFPB complaint narratives archive plus surge and responsiveness monitor

**KILLED** (high confidence), score 1.90.

**Main reason.** GitHub has 779 "cfpb complaints" repositories, 386 created since the August 2026 removal. Several are live and current: Grumble (daily pipeline, weekly review to mid-December, timeliness, normalization), Complaint Radar (size-adjusted relief and jumps), cfpb-complaints-analysis and an Apify actor (search over the 3.85M archived narratives). State enforcers use the CFPB's non-public channel; data desks self-serve. No professional would change behaviour for one more.

**Existing solutions that matter most.**
- [Grumble (grumble.mprathi.com)](https://grumble.mprathi.com) (independent / open source; opened): Daily pipeline on full CFPB file, trends since 2011 with credit bureaus separated, per-capita and per-deposit comparisons, forecast, weekly review, on-time share, downloads, in-browser SQL; MIT
- [Complaint Radar (grizz6)](https://complaint-radar-site.onrender.com) (independent / open source; opened): Size-adjusted bank complaint rankings (FDIC, HMDA), relief share by product, worsening-and-fixing-less view, unusual jumps, uses narrative archive
- [cfpb-complaints-analysis (PyPI + MCP server)](https://github.com/bnovarini/cfpb-complaints-analysis) (open source; opened): Parquet of live file joined to 3,851,415 archived narratives; narrative search, trends, company profiles; hosted endpoint
- [CFPB FOIA Reading Room narratives archive](https://www.consumerfinance.gov/foia-requests/foia-electronic-reading-room/cfpb-consumer-complaint-database-narratives-archive/) (government; opened): 21 zip exports (1.43 GB) of previously published narratives, 2011-12-01 to 2026-08-14; public domain per CFPB
- [CFPB annual reports (Consumer Response 2025; FCRA 611(e) Dec 2026)](https://files.consumerfinance.gov/f/documents/cfpb_fcra-611-e-report_2026-12.pdf) (government; opened): Official timeliness by product and credit-bureau relief rates and days to respond, with explanation of closure-category inconsistency
- [ProPublica complaint-data analysis](https://propublica.org/article/credit-report-mistakes-cfpb-experian-transunion) (journalism; opened): National story on falling relief rates at two credit bureaus from its own analysis of the database
- [Tensorust CFPB complaint spikes dataset](https://huggingface.co/datasets/tensorust/cfpb-complaint-spikes-sample) (commercial; opened): 4,962 companies with spike flags, growth, untimely and relief rates
- [Apify actor: CFPB Complaint Narratives](https://apify.com/j0401/cfpb-complaint-narratives) (commercial; opened): Hosted filtered search of the 3.85M archived narratives, pay per record

**Surviving wedge.** None worth scoring. The only piece not found finished is a reporter-friendly, citation-stable web search page over the frozen narrative archive run by a durable institution. That is a search box on a CFPB-hosted file whose final months are nearly empty (1 narrative in 667,140 August 2026 rows), with low sophistication, takedown obligations and a shrinking audience.

**Strongest headline the analyst could support.** "About half of this year's late or missing responses to federal consumer-finance complaints trace to five companies" (from a non-random partial sample; needs the full file and checks that the firms still operate). It is a one-off story, not a product.

**Key assumption.** That the free independent sites found today (notably Grumble and Complaint Radar) keep running, and that reporters and advocates without data skills are adequately served by them plus the CFPB's own files and reports.

**Not checked.** Complaint API (no response to plain requests); full-file yearly counts (download limit); correctness of the hosted MCP endpoint and Apify actor; PIRG site (HTTP 403), AFCA Datacube (403 bot wall), OBSI (404); OpenAlex (budget exhausted); Kaggle; Data Rescue Project and Harvard LIL holdings; ProPublica September story, NCLC statement and Senate letters not re-opened today.

