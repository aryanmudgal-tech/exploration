# Discovery notes: Judicial systems, court backlogs and legal-system integrity

Scout territory: D02, courts and justice (federal and state courts, filing and decision integrity, public defense, judicial ethics, court data access, record clearing). Date: 2026-12-18.

**What I found and how I searched.** I started from acknowledgment sources (GAO, Senate Judiciary, the Supreme Court press office, NCSC, the federal judiciary's own pages, Pew, NIJ, state auditors, peer-reviewed and pre-print studies, and 2026 investigative reporting), then checked 2026 status, then probed data sources with curl. Ten problems are written up: five from the coordinator's seed list and five from my own source-driven discovery. The three with the best mix of documented need, open data and a visible gap are (a) no continuous cross-check of federal judges' disclosed holdings against their dockets, (b) no outside measurement of judge-level consistency at the Board of Veterans' Appeals even though every decision is a public text file and GAO's recommendation to study it is still open, and (c) no court-side or public-interest screening for fabricated citations, in filings and in judicial orders, despite a crowded market of lawyer-side checkers. Several important problems (guardianship data, Clean Slate implementation, default-judgment review, state court data) are real but mostly not solvable from outside the institution; I say so in each entry. **Limitation:** the shared web-search budget ran out at about my 70th tool call, so the incumbent checks for open-source citation checkers, judge-level sentencing tools and a few minor leads are incomplete and are flagged where relevant. Labels: VERIFIED = I opened a source that states it; INFERENCE = my reasoning; SPECULATION = untested. [OPENED] = page content retrieved; [SEARCH-RESULT ONLY] = seen only in search-result summaries.

## Problems

### D02-01. Fabricated citations in court filings and judicial orders: detection is accidental, not systematic
- **Origin:** seed lead
- **Problem in plain terms:** Generative-AI tools invent cases, quotations and holdings. These now appear in thousands of filings and in some judicial orders. Courts find them only when a judge, clerk or opposing lawyer happens to look a citation up. Nothing screens filings at intake, and nobody measures how many fabrications go unnoticed.
- **Concrete example:** Two federal district judges (S.D. Miss. and D.N.J.) told the Senate Judiciary chairman in October 2025 that staff use of generative AI produced orders with misquoted law and invented quotations; both orders had been pulled from the docket (VERIFIED, Senate Judiciary release below). An ABA appellate-practice piece describes six fabricated citations that survived several rounds of briefing until opposing counsel could not find the cases [SEARCH-RESULT ONLY: https://www.americanbar.org/groups/judicial/resources/appellate-issues/2026-fall/limits-appellate-scrutiny-age-ai].
- **Who has acknowledged it:**
  - Damien Charlotin's AI Hallucination Cases database: 2,441 decisions worldwide as of 17 December 2026; states it is not exhaustive. https://www.damiencharlotin.com/hallucinations/ [OPENED via curl]
  - UNC law library (June 2026): 1,058 U.S. cases in the Charlotin database (about 720 federal, 340 state; about 60% pro se); says the visible cases are only the ones where someone was caught and the court wrote about it, and that checking burdens court staff. "Handling Hallucinations: A Reflection on the Last Three Years", https://library.law.unc.edu/2026/06/handling-hallucinations-a-reflection/ [OPENED]
  - Princeton CITP (Liu, Stammbach, Henderson, 27 May 2026): proposes automated screening at or before filing; notes pro se guidance from courts does not address hallucinations. https://blog.citp.princeton.edu/?p=19171 [OPENED]
  - Senate Judiciary Committee chairman (23 Oct 2025): released two judges' admissions; said the judiciary needs permanent AI policies; the Administrative Office described its 31 July 2025 guidance as interim. https://www.judiciary.senate.gov/press/rep/releases/grassley-releases-judges-responses-owning-up-to-ai-use-calls-for-continued-oversight-and-regulation [OPENED]
  - Florida Supreme Court amended rules in May 2026 to require filers to verify that cited authorities exist (reported in the UNC post above). New York's model rule took effect 1 June 2026 [SEARCH-RESULT ONLY: https://www.illinoiscourts.gov/News/1665/Paste-in-Haste-The-Fallout-of-AI-Hallucinations-in-Court-Filings-and-the-New-ARDCs-Guide-to-Implementing-AI/news-detail/].
  - Bloomberg Law, "AI-Faked Cases Become Core Issue Irritating Overworked Judges" [SEARCH-RESULT ONLY: https://news.bloomberglaw.com/insurance/ai-faked-cases-become-core-issue-irritating-overworked-judges].
- **Still unresolved as of late 2026?** Yes. The Charlotin count kept rising through December 2026 (VERIFIED). I found no court-run intake screening pilot in two targeted searches; the federal judiciary's AI task force guidance was still advisory and pending in 2026 [SEARCH-RESULT ONLY: https://news.bgov.com/us-law-week/federal-judiciary-prepares-recommendations-on-courts-ai-usage].
- **How professionals handle it today:** Chambers staff and opposing counsel look citations up by hand in Westlaw or Lexis. Courts respond after the fact with show-cause orders, sanctions, certification rules and standing orders. Lawyers can buy pre-filing checkers. Self-represented litigants (the majority of offenders in the U.S. data) generally have no such tool.
- **Why it remains unresolved:** (1) Incentives: commercial tools are sold to the filer, not to the court receiving the filing. (2) Technical: existence checks are easy, but pincites, altered quotations and misstated holdings are hard; the Princeton benchmark reports 100% recall on non-existent cases but 18.2% on wrong pincites and about 83% overall with GPT-5 in an agentic setup (VERIFIED, CITP post). (3) Data: free case law lacks official pagination and complete coverage. (4) Nobody's job: clerks' offices do not review the substance of filings.
- **Can software from an outsider help?** Yes, with limits. Existence and name-mismatch checks can be done on open data today. A free tool for pro se filers or a public audit of opinions needs no permission. Court intake integration needs the court.
- **Public data and access:**
  - Charlotin CSV: https://www.damiencharlotin.com/hallucinations/hallucinations/download.csv ; about 2.3 MB; CC BY 4.0; updated 17 Dec 2026. [CHECKED: HTTP 200, licence and count read from page]
  - CourtListener citation-lookup API: https://www.courtlistener.com/help/api/rest/citation-lookup/ ; throttled to 60 valid citations per minute, 250 citations per request, 64,000 characters per request; built on the open-source Eyecite parser. [CHECKED: docs read; an unauthenticated POST returned 401, so a free account token is required]
  - CourtListener bulk data (S3): citations-2026-09-30.csv.bz2 is about 127 MB; quarterly snapshots. https://com-courtlistener-storage.s3-us-west-2.amazonaws.com/ (prefix bulk-data/) [CHECKED: bucket listing]
  - Princeton code and benchmark: github.com/princeton-polaris-lab/legal-hallucination-agent and huggingface.co/datasets/ai-law-society-lab/Legal_Phantom_Citation (links read from https://princeton-polaris-lab.github.io/legal-hallucination-webpage) [NOT CHECKED: repositories not loaded]
  - Federal briefs: partial free coverage through RECAP; full coverage needs PACER fees. [NOT CHECKED]
- **Existing solutions found (first pass):**
  - PelAIkan (Charlotin): automated reference checker; web, desktop and Word versions; demo on request. Not open. (https://www.damiencharlotin.com/hallucinations/ and ABA Journal profile [SEARCH-RESULT ONLY])
  - BriefCatch RealityCheck (March 2026), CiteSentinel (May 2026), CiteCheck AI, Clearbrief, CiteProof: commercial pre-filing checkers for lawyers. (https://thedailyrecord.com/2026/08/28/ai-hallucination-tech-tools/ [OPENED]; others [SEARCH-RESULT ONLY])
  - Westlaw and Lexis: flag unresolvable citations inside their own drafting tools; not court-side.
  - Princeton LePhantomCite and agent: open research benchmark and code; not a deployed service; evaluated on injected errors, not real filings.
  - Stanford RegLab PhantomDocket and ScoreMix (Nov 2026): estimate prevalence of AI-drafted complaints, not fabricated citations. https://hai.stanford.edu/news/ai-might-be-flooding-state-court-houses-but-proving-it-is-another-matter [OPENED]
  - Not completed: a search for open-source checkers on GitHub (search budget exhausted). Treat the open-source landscape as unverified.
- **Gap hypothesis:** The lawyer-side market is saturated. Two wedges look open: (A) a free, open, court-facing or pro se-facing checker that reports exactly what could and could not be verified; (B) a systematic audit of public judicial opinions and available briefs for citations that do not resolve and quotations that do not appear in the cited case, with a pre-2022 baseline to separate ordinary typos from fabrication. I found no one who has published (B). INFERENCE.
- **Possible product angle:** An open pipeline that runs every newly published opinion in CourtListener (and RECAP briefs where available) through citation extraction, resolution and quotation matching, publishes aggregate rates by court and year against a pre-LLM baseline, and sends individual findings to the court privately before any publication.
- **Who would use it:** Clerks of court and staff attorneys; self-help centers; legal-aid intake teams; researchers at Princeton CITP, Stanford RegLab and the Free Law Project; legal-affairs reporters at Bloomberg Law, Reuters and Law360.
- **News hook:** "How many fabricated citations are sitting undetected in court opinions?" has no published answer.
- **Biggest kill risk:** False positives. A typo is not a fabrication, and a public list naming judges or lawyers on the strength of an automated match would be an unsubstantiated accusation. The baseline and a private-notice step are essential. Second risk: Charlotin, Princeton or Free Law Project ship the same audit first; all three have the pieces.
- **Scores (1-5):** impact 4 (wasted judicial time, sanctions, tainted orders) / gap 3 (crowded for lawyers, open for courts and for measurement) / recognition 4 / adoption 3 (free use by pro se filers and reporters; court intake needs approval) / sophistication 4 (quotation and holding verification is hard) / feasibility 4 (existence-level audit on open data).

### D02-02. Federal judges' financial conflicts: nobody continuously cross-checks holdings against dockets
- **Origin:** seed lead
- **Problem in plain terms:** Federal law bars a judge from hearing a case involving a company in which the judge or close family holds stock. Disclosures are now online, but checking them against case assignments is still done by hand, one story at a time. The 2021 Wall Street Journal project was a one-off.
- **Concrete example:** In November 2026 a Maryland business newspaper reported, from its own reading of disclosure forms, that a federal judge had reported purchases of stock in a company linked to a litigant-adjacent figure while a related case was pending; a law professor quoted in the piece thought recusal was probably not required, and a watchdog disagreed (VERIFIED as to what the article reports: https://thedailyrecord.com/2026/11/24/judge-spacex-elon-musk-doge-maryland/ [OPENED]). The point for this note is the method: a reporter reading PDFs.
- **Who has acknowledged it:**
  - Supreme Court press release, 17 Feb 2026: the Court built software to run automated recusal checks against lists kept by each chambers, and changed its rules (effective 16 March 2026) so filers supply the needed information. https://www.supremecourt.gov/publicinfo/press/pressreleases/pr_02-17-26 [OPENED via curl]
  - Wall Street Journal (2021): 131 judges, 685 cases, found by matching disclosures to dockets with Free Law Project's help; only captioned parties were matched, so it likely undercounts [SEARCH-RESULT ONLY: https://free.law/2021/09/28/announcing-federal-financial-disclosures/ and https://www.abajournal.com/news/article/131-federal-judges-oversaw-cases-involving-companies-in-which-they-or-their-families-owned-stock].
  - Fix the Court (Aug 2026): the judiciary posted 1,184 annual reports, 49.6%, by the first statutory date, up from 26% a year earlier [SEARCH-RESULT ONLY: https://fixthecourt.com/2026/08/judiciary-posts-only-about-half-of-required-disclosures-by-statutory-deadline/ ; my curl returned no usable text].
  - The Nation (April 2026): a dozen judges hearing Louisiana oil cases had financial ties to defendants, mostly within the rules [SEARCH-RESULT ONLY: https://www.thenation.com/article/environment/judges-louisiana-oil-conflict-of-interest/].
  - ProPublica with Boston University (2024), as summarized by the ABA Journal: reviewed 1,200+ federal judges and state high-court justices; found dozens presiding where family members had financial links; rules are loose and unevenly enforced. https://abajournal.com/news/article/judges-often-preside-over-cases-with-ties-to-families-interests-new-investigation-finds [OPENED]
  - Judicial Conference civil rules committee (April 2026) advanced a disclosure-rule amendment meant to help judges spot financial interests [paywalled preview OPENED: https://news.bgov.com/us-law-week/judicial-panel-advances-proposal-on-judges-financial-recusals].
- **Still unresolved as of late 2026?** Partly. Disclosures are public and the Supreme Court now has internal software. Lower courts are said to use conflict-screening software [SEARCH-RESULT ONLY, SCOTUSblog]. No public, continuous, outside check exists that I could find, and 2026 stories still come from manual review.
- **How professionals handle it today:** Each chambers keeps a recusal list and court software compares it with party names. Reporters and watchdogs download PDFs from the judiciary's disclosure site and search dockets by hand. Free Law Project extracts disclosure data into a database.
- **Why it remains unresolved:** (1) Entity resolution: litigant names must be mapped to tickers, parents and subsidiaries; corporate disclosure statements are incomplete. (2) Lag: annual reports appear months after the year ends, and about half were late in 2026. (3) Disclosures give value ranges and do not always say whose asset it is. (4) Docket data costs money through PACER; free coverage is partial. (5) Nobody's job outside the judiciary.
- **Can software from an outsider help?** Yes. This is a public-data matching problem. It cannot be real-time because of disclosure lag, and it can only flag candidates for human review.
- **Public data and access:**
  - Judiciary disclosure database: https://pub.jefs.uscourts.gov/ [CHECKED: HTTP 200; search flow and terms not explored]
  - CourtListener disclosures: bulk CSV, quarterly, latest financial-disclosures-2026-09-30.csv.bz2 (earlier snapshots about 5.6 MB compressed); API v4 endpoints for disclosures and investments return 401 without a free token. [CHECKED: S3 listing and 401 response]. Coverage of the most recent filing years inside the snapshot was not verified.
  - Dockets and parties: CourtListener/RECAP (partial), FJC Integrated Database (case-level, no party names for most uses) [NOT CHECKED].
  - Corporate families: SEC EDGAR subsidiaries exhibits, GLEIF LEI relationships [NOT CHECKED].
- **Existing solutions found (first pass):**
  - Free Law Project disclosure database and API: the data layer; no ongoing conflict monitor found in a targeted search.
  - WSJ 2021 investigation: one-time; ended.
  - Fix the Court: tracks posting compliance and individual recusal lapses by hand. https://fixthecourt.com/fix/stocks-and-recusals/ [SEARCH-RESULT ONLY]
  - Supreme Court and lower-court internal software: not public; depends on each chambers' list.
- **Gap hypothesis:** The disclosure data and a large share of dockets are open, yet the join is not maintained by anyone. The hard, unbuilt part is corporate-family resolution plus careful evidence presentation. INFERENCE, medium confidence.
- **Possible product angle:** A standing pipeline that, each time disclosures or periodic transaction reports post, matches holdings to parties (including parents and subsidiaries) in that judge's open and recently closed cases, ranks candidates by strength of match, and gives reporters a reproducible evidence packet. Publication of any named case should follow human review and a request for comment.
- **Who would use it:** Fix the Court; Free Law Project; investigative desks (WSJ, ProPublica, Bloomberg Law, Reuters, local legal press); Senate and House Judiciary staff; litigants' counsel checking their own judge.
- **News hook:** Five years after the WSJ series, a repeatable answer to "is it still happening?"
- **Biggest kill risk:** Free Law Project or a newsroom already runs this privately; a later stage should ask them. Also legal nuance: fund holdings and some spousal arrangements do not require recusal, so naive matching overstates violations.
- **Scores (1-5):** impact 4 / gap 4 (data exists, monitor does not) / recognition 5 / adoption 4 (reporters and watchdogs need no permission) / sophistication 4 (entity resolution, temporal joins, uncertainty) / feasibility 3 (docket coverage and PACER cost are the constraint).

### D02-03. Board of Veterans' Appeals: judge-level consistency is unmeasured although every decision is public
- **Origin:** seed lead
- **Problem in plain terms:** The Board decides more than 100,000 veterans' benefit appeals a year. GAO found the Board does not study whether its judges decide similar cases consistently, and the Board declined to do so. The decisions are public text files signed by named judges, but no public tool shows outcome patterns by judge, issue or year.
- **Concrete example:** GAO reported that the veterans' court sent back roughly 80% of the Board decisions appealed to it over three fiscal years, often for inadequate explanation (VERIFIED, GAO page below).
- **Who has acknowledged it:**
  - GAO-24-106156 (fiscal year 2024 report; exact issue date not re-checked; status notes through July 2025): four recommendations; two closed; the recommendation to build an evidence-based plan is open; the recommendation to study judges' decisional consistency is open and the Board disagreed, citing judicial independence. https://www.gao.gov/products/gao-24-106156 [OPENED]
  - Stanford (Ho and co-authors, 2019): using internal data on about 600,000 cases, found the Board's quality-review program had no measurable effect and that its accuracy metric was very deferential [SEARCH-RESULT ONLY: https://law.stanford.edu/publications/quality-review-of-mass-adjudication-a-randomized-natural-experiment-at-the-board-of-veterans-appeals-2003-16/].
  - A union-commissioned survey reported by NOTUS: about 97% of Board attorneys said new production quotas raised the chance of errors [SEARCH-RESULT ONLY; the NOTUS link now redirects: https://www.notus.org/agencies/veterans-affairs-backlog-benefits]. Treat as a union-sourced claim.
  - CRS In Focus IF12680 (updated 9 Nov 2026): judge count rose from 92 to 132 between FY2018 and FY2024 to address pending appeals [SEARCH-RESULT ONLY: https://www.everycrsreport.com/files/2026-11-09_IF12680_3d215032c6e21c836a2ae1d79d6341ae8badf853.html].
- **Still unresolved as of late 2026?** Yes on consistency: GAO's page shows the recommendation open with the Board in disagreement (latest status note March 2025). I did not find a later change. VA announced record decision output using "innovative tools" (headline only retrieved).
- **How professionals handle it today:** Veterans' advocates search decisions by keyword on the Board's site or in commercial databases and rely on experience about what individual judges do. The Board samples draft decisions for internal quality review and tracks court remands.
- **Why it remains unresolved:** The Board views variation as an expected result of independent judging. Decisions are unstructured text with several issues per decision, each granted, denied or remanded. The agency's richer internal data are not public. No outside organization has taken on the job (INFERENCE from the incumbent search).
- **Can software from an outsider help?** Yes. Data are open and parseable. Limits: decisions are anonymized and carry few claimant covariates, so careful case-mix adjustment and humility about causation are needed.
- **Public data and access:**
  - Decision text files: pattern https://www.va.gov/vetappYY/FilesN/AYYnnnnnn.txt ; plain text, roughly 6 to 14 KB each; 2024, 2025 and 2026 files all returned HTTP 200; each ends with the judge's name and the drafting attorney. [CHECKED: fetched A24000001, A25000001, A26000001]
  - data.gov lists the decisions under CC0 [SEARCH-RESULT ONLY: https://catalog.data.gov/dataset/board-of-veterans-appeals-decisions].
  - Board annual reports (aggregate grant, remand, denial rates): https://department.va.gov/board-of-veterans-appeals/ [NOT CHECKED in detail]
  - Veterans' court (CAVC) outcomes for linking remands back to Board decisions [NOT CHECKED].
- **Existing solutions found (first pass):**
  - Board keyword search: no analytics.
  - A third-party "bva-corpus" connector claiming 34,000+ decisions [SEARCH-RESULT ONLY: https://glama.ai/mcp/connectors/com.veterans-rights/bva-corpus]; ownership and quality unverified; search, not consistency analysis.
  - Academic NLP on small samples (for example a Hofstra project on PTSD decisions) [SEARCH-RESULT ONLY: https://ceur-ws.org/Vol-3441/paper14.pdf].
  - Stanford's work used internal data ending 2016.
  - Precedent in other systems: TRAC-style judge reports for immigration and Social Security adjudicators exist; I found no equivalent for the Board in two searches.
- **Gap hypothesis:** An open, issue-level dataset of Board outcomes by judge, condition and year, with honest statistical treatment, does not appear to exist. GAO asked for the analysis and the agency refused, which explains the vacancy. INFERENCE.
- **Possible product angle:** Parse every decision since the 2019 appeals reform into issue-level records (condition, legal theory, disposition, judge, docket type, representation), measure between-judge variation after adjusting for case mix, and link to court remands to see which patterns the court later rejects. Publish methods and uncertainty; offer a similar-case finder for advocates as the practical tool.
- **Who would use it:** Accredited veterans service officers (DAV, VFW, American Legion); veterans-law clinics and firms; House and Senate Veterans' Affairs staff; GAO and VA OIG analysts; reporters at Military Times, NOTUS, Stars and Stripes.
- **News hook:** "Does a veteran's appeal depend on which judge signs it?" with the first open evidence either way.
- **Biggest kill risk:** If case assignment is not close to random, judge-level differences cannot be interpreted and the headline claim collapses; a later stage should check assignment rules first. Also possible: a commercial veterans-law analytics product exists that my searches missed.
- **Scores (1-5):** impact 4 / gap 4 / recognition 4 / adoption 4 (advocates can use a public site at once) / sophistication 4 (issue-level extraction, case-mix adjustment, linkage) / feasibility 4 (open text, modest volume).

### D02-04. Clean Slate record clearing: "automatic" is not automated
- **Origin:** seed lead
- **Problem in plain terms:** Many states passed laws to seal eligible criminal records without a petition. In practice the court record, the state repository and local police systems do not match, so most cases fall to manual research and backlogs build.
- **Concrete example:** A Utah state law-enforcement official told researchers that only about 14 to 15% of court expungement orders match a repository record programmatically; the rest need hand research (VERIFIED, slides below).
- **Who has acknowledged it:**
  - Chen, Lageson and Adams, "Algorithmic Justice: The Implementation of Automatic Criminal Record Sealing" (Law and Society Association 2026 slides; nine states; 2021 to 2026 interviews and surveys): automatic clearance needs substantial manual effort; missing dispositions, paper records and decades-old systems are the main obstacles. https://www.scu.edu/media/college-of-arts-and-sciences/political-science/record-clearance-research/LSA-2026-Clean-Slate-Implementation-slides.pdf [OPENED via pdftotext]
  - Delaware officials (June 2026): first automated batch cleared about 64,000 cases; backlog described as hundreds of thousands [SEARCH-RESULT ONLY: https://www.delawarepublic.org/politics-government/2026-06-03/delawares-new-automated-system-clears-thousands-of-backlogged-clean-slate-cases].
  - Implementation dates pushed out: Illinois automatic sealing set for 2029, Missouri for late 2027 [SEARCH-RESULT ONLY: https://checkr.com/policy-hub/illinois-amends-clean-slate-act].
- **Still unresolved as of late 2026?** Yes (2026 fieldwork and 2026 backlogs above).
- **How professionals handle it today:** Court IT staff write eligibility queries; repository staff research non-matches by hand, check state and FBI records, then notify local agencies, which often lack any automated step.
- **Why it remains unresolved:** Data quality (missing dispositions, no shared identifiers), unfunded mandates, legacy systems, complex eligibility rules.
- **Can software from an outsider help?** Partly at best. The matching happens inside non-public criminal history systems. An outsider cannot touch the data.
- **Public data and access:** State implementation reports and Clean Slate Initiative updates (https://www.cleanslateinitiative.org/) [NOT CHECKED]; individual-level criminal history data are not public.
- **Existing solutions found (first pass):** Code for America's Clear My Record work with states; Clean Slate Initiative technical assistance; state vendors; Paper Prisons research at Santa Clara. None verified in detail this round.
- **Gap hypothesis:** The gap is institutional capacity, not a missing product an outsider can ship. A narrow wedge might be open-source record-linkage tooling and synthetic test data for court-to-repository matching. SPECULATION.
- **Possible product angle:** Open benchmark and reference implementation for linking court dispositions to arrest records under realistic noise, built on synthetic data, offered to state IT teams and Code for America.
- **Who would use it:** State court and repository IT staff; Code for America; Clean Slate Initiative.
- **News hook:** Weak for a tool; strong for reporting on people whose "automatic" sealing never happened.
- **Biggest kill risk:** No adoption path without a state partner; incumbents already embedded.
- **Scores (1-5):** impact 4 / gap 2 / recognition 3 / adoption 1 / sophistication 3 / feasibility 2.

### D02-05. State court data: no timely national picture of caseloads or backlog
- **Origin:** seed lead
- **Problem in plain terms:** About 15 million civil cases a year and most criminal cases are in state courts, yet national statistics arrive late and incomplete because each state defines and releases data differently.
- **Concrete example:** NCSC's August 2026 early look at 2025 caseloads rested on about 20 states and territories and was labelled preliminary (VERIFIED).
- **Who has acknowledged it:**
  - NCSC (4 Aug 2026): civil filings rising faster than criminal for a fourth year; contract filings among reporting jurisdictions rose from about 762,000 (2021) to over 1.3 million (2025); clearance rates falling; data preliminary. https://www.ncsc.org/resources-courts/early-data-signals-increased-civil-filings-decreased-clearance-rates-2025 [OPENED]
  - Pew (2023 fact sheet and April 2025 brief): bulk access varies by state, often with fees and conditions [SEARCH-RESULT ONLY: https://www.pew.org/en/research-and-analysis/fact-sheets/2023/09/how-to-share-civil-justice-data-with-third-parties-to-improve-public-knowledge-over].
  - Stanford default-judgment paper (see D02-06) states that roughly 15 million civil cases are filed in state courts yearly.
- **Still unresolved as of late 2026?** Yes.
- **How professionals handle it today:** State court administrators submit annual counts to the Court Statistics Project; researchers negotiate bulk-data agreements state by state (Indiana and Minnesota, for example, restrict redistribution) or buy from commercial aggregators.
- **Why it remains unresolved:** Fifty court systems, local case management vendors, fees and redistribution limits, no federal mandate.
- **Can software from an outsider help?** Partly. Scraping at national scale collides with terms of use, fees and privacy rules.
- **Public data and access:** Court Statistics Project (https://www.courtstatistics.org/) [NOT CHECKED]; state bulk-data programs such as https://mncourts.gov/help-topics/court-statistics/bulk-data and https://www.in.gov/courts/iocs/statistics/bulk-data/ [SEARCH-RESULT ONLY].
- **Existing solutions found (first pass):** NCSC Court Statistics Project and data standards; Legal Services Corporation's Civil Court Data Initiative; Michigan's CJARS; Measures for Justice; Northwestern's SCALES (federal); commercial aggregators (Trellis, UniCourt, Docket Alarm). Named from prior knowledge and search-result snippets; none opened this round.
- **Gap hypothesis:** Real but crowded with well-funded institutional efforts; the binding constraint is access, not engineering.
- **Possible product angle:** None I would recommend as a solo project.
- **Who would use it:** Court administrators, Pew, NCSC, researchers.
- **News hook:** Low on its own.
- **Biggest kill risk:** Incumbents and access barriers.
- **Scores (1-5):** impact 3 / gap 2 / recognition 2 / adoption 2 / sophistication 3 / feasibility 2.

### D02-06. Debt-collection default judgments are entered with legal defects courts lack capacity to catch
- **Origin:** own discovery
- **Problem in plain terms:** Debt buyers file huge volumes of small lawsuits. Most defendants never respond, so the court enters judgment on the plaintiff's paperwork alone. Staff have minutes per file to check a dozen statutory requirements, and audits show many judgments should not have been entered as filed.
- **Concrete example:** In an audit of 100 debt-buyer cases granted default judgment in one California court, 37 had errors needing amendment, 4 warranted a reduced amount, and 4 had defects that should have barred judgment entirely, such as an expired limitations period (VERIFIED, paper below).
- **Who has acknowledged it:**
  - Worledge and co-authors (Stanford CS and Stanford Law's Rhode Center, 2026), "AI Assistance for Court Review of Default Judgments": Los Angeles Superior Court sends up to 30,000 such requests a year to staff; defendants respond in under 9% of California debt cases. https://clp.law.stanford.edu/wp-content/uploads/2026/05/AI-Assistance-for-Court-Review-of-Default-Judgments.pdf [OPENED, pages 1-3]
  - Pew (16 July 2026): debt filings at or near record levels in several states; research in California, Connecticut and Minnesota suggests courts may not thoroughly evaluate required documentation; over 70% of cases end in default; under 4% of defendants have lawyers [SEARCH-RESULT ONLY; page returned 403 to both fetch methods: https://www.pew.org/en/research-and-analysis/articles/2026/07/16/debt-collection-lawsuits-continue-to-flood-state-and-local-courts].
  - NCSC (Aug 2026): contract and small-claims filings account for nearly all recent civil growth (see D02-05).
- **Still unresolved as of late 2026?** Yes. The Stanford tool was evaluated with law students in a simulated setting; I found no confirmation of live deployment.
- **How professionals handle it today:** Court research attorneys and clerks read each default package (about 55 PDF pages on average in the Stanford sample) against a checklist, under heavy time pressure.
- **Why it remains unresolved:** Volume, no adversary to raise defects, thin staffing, scanned documents, and state-specific documentation rules.
- **Can software from an outsider help?** Partly. The Stanford team shows the technique works with court cooperation. An outsider lacks the case files in most states, since documents sit behind court portals with per-page fees or no remote access.
- **Public data and access:** Case documents: court-specific, usually fee-gated [NOT CHECKED]. Filing counts: Pew and NCSC aggregates. Princeton's Debt Collection Lab tracks filings in some jurisdictions [from prior knowledge; NOT CHECKED].
- **Existing solutions found (first pass):** Stanford "Default Assistant" (OCR plus retrieval plus cited LLM checks; assisted reviewers 5.6% more accurate and 25.9% faster; California statutes only); Stanford and Los Angeles court collaboration more broadly; defendant-side tools such as SoloSuit and Upsolve (from prior knowledge; not checked). I did not find an open-source release of the Stanford tool.
- **Gap hypothesis:** Outside California's statute and that one court, nothing comparable seems to exist, and no one audits entered judgments from the outside. But both require documents that are hard to obtain. INFERENCE.
- **Possible product angle:** In a state where filed documents are free online, an external audit of a random sample of entered default judgments against that state's documentation statute, published with methods; or an open rules-as-code checklist engine that courts and legal-aid groups in other states can adapt.
- **Who would use it:** Court research attorneys; state court administrators; legal-aid consumer units; state attorneys general consumer divisions; Pew's courts team; consumer reporters.
- **News hook:** "One in N default judgments in this court should not have been entered," replicated outside California.
- **Biggest kill risk:** Document access. Also the Stanford team is the obvious incumbent with court partnerships a solo developer lacks.
- **Scores (1-5):** impact 4 (wage garnishment on defective judgments at scale) / gap 3 / recognition 4 / adoption 2 / sophistication 4 / feasibility 2.

### D02-07. Competency-restoration waitlists: defendants held for months with no continuous national measurement
- **Origin:** own discovery
- **Problem in plain terms:** People found unfit to stand trial are supposed to be moved from jail to treatment. In most states they wait in jail for weeks to more than a year. Figures surface through lawsuits, audits and scattered state dashboards, with different definitions, so there is no current national picture.
- **Concrete example:** A federal judge in Austin ordered Texas in 2026 to admit such detainees within 21 days, phased over four years; average waits as of August 2025 were reported as 202 days for maximum-security beds and 178 days otherwise (VERIFIED as reported by Texas Public Radio).
- **Who has acknowledged it:**
  - NRI State Profiles, competency restoration (June 2026, spring 2025 survey): 32 responding states report a waitlist for adult restoration; among 24 states giving numbers, monthly averages ranged from 5 to 600 people. https://nri-inc.org/media/df0dzlmu/nri-2024-2025-state-profiles-report-competency-restoration_june2026.pdf [OPENED via pdftotext]
  - U.S. District Court, W.D. Tex. (reported 9 July 2026): waits beyond 21 days held unconstitutional in that case. https://www.tpr.org/news/2026-07-09/judge-orders-texas-to-admit-all-mentally-ill-jail-detainees-to-state-facilities-within-21-days [OPENED]
  - Texas State Auditor report 25-007: waitlist grew 247% from September 2018 to December 2023 [SEARCH-RESULT ONLY: https://sao.texas.gov/Reports/Main/25-007.pdf].
  - KFF Health News (2022) documented multi-state waits and consent decrees. https://kffhealthnews.org/news/article/incarcerated-people-mental-health-care-delays-trial-competency/ [OPENED]
  - Missouri, Oklahoma, Nevada, Alabama coverage in 2025 and 2026 [SEARCH-RESULT ONLY, e.g. https://www.kcur.org/politics-elections-and-government/2026-02-08/missouri-court-ordered-mental-health-jails and https://themarshallproject.org/2025/09/06/health-texas-florida-jail-prison].
- **Still unresolved as of late 2026?** Yes (2026 rulings and reports above).
- **How professionals handle it today:** Defenders and disability-rights lawyers litigate state by state; court monitors file periodic reports; a few states publish dashboards (Colorado's is required by consent decree; Washington files monthly Trueblood reports) [SEARCH-RESULT ONLY: https://cdhs.colorado.gov/ocfmh-transparency , https://www.dshs.wa.gov/sites/default/files/BHSIA/FMHS/Trueblood/2026Trueblood/Trueblood-Report-2026-03.pdf].
- **Why it remains unresolved:** The cause is bed and staff shortages, which software cannot fix. The measurement gap persists because no federal body collects the data and states disclose mainly when sued.
- **Can software from an outsider help?** Partly: measurement and comparability only.
- **Public data and access:** NRI survey PDFs (periodic); state dashboards and auditor data supplements (for example https://sao.texas.gov/Reports/DataSupplement/25-007Interactive.html [SEARCH-RESULT ONLY]); court-monitor reports on federal dockets (some free via RECAP); state public-records requests elsewhere.
- **Existing solutions found (first pass):** NRI periodic survey (not continuous, state-reported); NACDL state-law spreadsheet (statutes, not counts); journalism by The Marshall Project and KFF Health News; state dashboards. No continuous national tracker found in one targeted search.
- **Gap hypothesis:** A maintained, definition-harmonized national series does not exist. It is a data-collection and records-request job more than an engineering feat. INFERENCE.
- **Possible product angle:** A standing tracker that ingests dashboards, monitor reports and records-request responses, normalizes definitions (ordered versus admitted, evaluation versus restoration), and publishes state series with provenance.
- **Who would use it:** Disability-rights organizations (the protection and advocacy network); public defender offices; state legislative fiscal staff; reporters; NRI and NASMHPD researchers.
- **News hook:** First national month-by-month count of people jailed while awaiting court-ordered treatment.
- **Biggest kill risk:** It is closer to a reporting project than a demonstration of engineering depth, and it may overlap another scout's mental-health or corrections territory.
- **Scores (1-5):** impact 5 (liberty and deaths in custody) / gap 3 / recognition 4 / adoption 3 / sophistication 2 / feasibility 4.

### D02-08. Courts cannot measure the surge of AI-drafted filings
- **Origin:** own discovery
- **Problem in plain terms:** Self-represented people and some lawyers now draft complaints with chatbots. Courts sense more and longer filings but cannot quantify it, and off-the-shelf AI detectors behave erratically on legal text.
- **Concrete example:** Stanford researchers estimated that AI-assisted drafting in non-debt complaints rose from near zero in 2022 to 38% in Santa Clara County in 2026, and from 19% to 72% among self-represented filers there between 2024 and 2026; one detector flagged between 10% and 98% of the same complaints depending on settings (VERIFIED).
- **Who has acknowledged it:**
  - Stanford RegLab and HAI (Arifov, Spangher, Hennessy, Karan, Hariri, Ho; 19 Nov 2026): four counties in California and Oklahoma; built a benchmark from documented hallucination cases and a calibration method; call for court disclosure policies. https://hai.stanford.edu/news/ai-might-be-flooding-state-court-houses-but-proving-it-is-another-matter [OPENED]
  - NCSC (Aug 2026): civil filings up, clearance rates down (D02-05).
  - KQED reporting on AI-drafted Bay Area lawsuits [SEARCH-RESULT ONLY: https://www.kqed.org/news/12110636/ai-is-drafting-more-bay-area-lawsuits-especially-for-people-without-lawyers].
- **Still unresolved as of late 2026?** Yes; the first careful estimate is one month old and covers four counties.
- **How professionals handle it today:** Anecdote, local rules on disclosure, and ad hoc use of commercial detectors.
- **Why it remains unresolved:** Legal boilerplate confuses detectors; ground truth is scarce; state filings are hard to collect in bulk.
- **Can software from an outsider help?** Partly. The method is public research territory, but the leading team has it in hand and data collection is the bottleneck.
- **Public data and access:** County court portals (varied, often fee-gated) [NOT CHECKED]; Charlotin CSV for ground truth [CHECKED].
- **Existing solutions found (first pass):** Stanford RegLab PhantomDocket and ScoreMix; commercial AI-text detectors (unreliable here per Stanford).
- **Gap hypothesis:** Extending the estimate to more courts and to federal pro se filings (available in part through RECAP) is open, but it is a replication of an active lab's work. INFERENCE.
- **Possible product angle:** Apply calibrated prevalence estimation to federal pro se complaints by district and year using free RECAP documents.
- **Who would use it:** Court administrators, NCSC, the federal judiciary's AI task force, legal reporters.
- **News hook:** Moderate; Stanford already took the first headline.
- **Biggest kill risk:** The incumbent lab extends its own study.
- **Scores (1-5):** impact 3 / gap 2 / recognition 3 / adoption 2 / sophistication 4 / feasibility 2.

### D02-09. Adult guardianship: courts control lives and assets without basic counts
- **Origin:** own discovery
- **Problem in plain terms:** State probate courts place adults under guardians who control their money and care. Most states cannot reliably say how many such cases are open, let alone detect abuse patterns.
- **Concrete example:** The commonly cited figure of about 1.3 million adults and roughly $50 billion in assets is an estimate attributed to an NCSC researcher, not a count [SEARCH-RESULT ONLY: https://news.yahoo.com/estimated-1-3-million-adults-022349267.html].
- **Who has acknowledged it:**
  - NIJ-funded scan (Teaster, Wood, Hurme, Shealy; Sept 2022): a growing number of states can count cases, but differences across states prevent national estimates; better data systems and funding are needed. https://nij.ojp.gov/library/publications/scan-guardianship-abuse-and-fraud-data-landscape [OPENED]
  - Senate Special Committee on Aging guardianship report (data chapter) [SEARCH-RESULT ONLY: https://www.aging.senate.gov/download/guardianship-report?download=1].
  - Justice in Aging, guardianship data reform [SEARCH-RESULT ONLY: https://justiceinaging.org/guardianship-data-reform/].
- **Still unresolved as of late 2026?** Unclear to yes. I found no 2025 or 2026 national count or federal data program; newest national source opened is from 2022.
- **How professionals handle it today:** Paper or local case files; periodic guardian reports reviewed by hand, if at all; a few states run monitoring programs.
- **Why it remains unresolved:** County-level probate courts, sealed or sensitive files, no funding, no mandate.
- **Can software from an outsider help?** No, not without a court partner. The data are not public and often not digital.
- **Public data and access:** None at case level.
- **Existing solutions found (first pass):** NCSC guardianship data standards and state monitoring pilots (from the NIJ abstract; not examined).
- **Gap hypothesis:** A large acknowledged gap that is institutional. Recorded here so it is not rediscovered later as a product idea.
- **Possible product angle:** None recommended.
- **Who would use it:** State court administrators, adult protective services.
- **News hook:** Strong topic, but journalism-led.
- **Biggest kill risk:** No data.
- **Scores (1-5):** impact 4 / gap 4 (nothing adequate exists, because the data do not) / recognition 3 / adoption 1 / sophistication 2 / feasibility 1.

### D02-10. State judges' financial disclosures are scattered, hard to obtain and rarely audited
- **Origin:** own discovery
- **Problem in plain terms:** Most litigation is in state courts, but state judges' disclosure forms sit in different offices under different rules, sometimes request-by-name only, and compliance is weakly enforced. The federal-style database and docket cross-check does not exist for states.
- **Concrete example:** Colorado's judicial discipline commission reported in January 2025 that 48 judges had not properly filed required disclosures; it privately disciplined some and publicly disciplined none, and said it found no evidence of misreporting or of judges sitting on cases affecting their finances (VERIFIED as reported by the Gazette).
- **Who has acknowledged it:**
  - Colorado Commission on Judicial Discipline, via the Gazette (10 Jan 2025). https://gazette.com/2025/01/10/judicial-discipline-commission-compares-scotus-ethical-lapses-to-state-judges-disclosure-violations/ [OPENED]
  - Law360: New York required a separate request for each judge; reporters filed over 1,400 forms across nearly a year [SEARCH-RESULT ONLY: https://www.law360.com/pulse/articles/1859742 ; attribution to this URL is from a search summary and should be re-checked].
  - Law360 (July 2025) annual review of state supreme court justices' disclosures [SEARCH-RESULT ONLY: https://law360.com/articles/2370082].
  - ProPublica 2024 review covering state high-court justices (see D02-02).
- **Still unresolved as of late 2026?** Likely yes; I found no national database. Confidence is low because most evidence here is from search summaries.
- **How professionals handle it today:** Reporters file records requests judge by judge and read PDFs or paper.
- **Why it remains unresolved:** Fifty regimes, weak enforcement, no central publisher, forms that reveal little.
- **Can software from an outsider help?** Partly. Collection is mostly records-request labor; extraction and matching are tractable once documents exist.
- **Public data and access:** State ethics or secretary-of-state offices; formats and access vary [NOT CHECKED].
- **Existing solutions found (first pass):** Law360's annual survey (high courts only); the 2013 Center for Public Integrity state grading (from memory; not checked); Fix the Court comparisons of state forms.
- **Gap hypothesis:** A multi-state disclosure dataset for state appellate judges with docket matching is missing. The cost is collection, not code. INFERENCE, low confidence.
- **Possible product angle:** Start with states that post disclosures online for supreme and appellate judges, extract holdings with document AI, and match against published opinions' party names (free in CourtListener).
- **Who would use it:** State-house and legal reporters; state judicial conduct commissions; Brennan Center and Fix the Court.
- **News hook:** State-level sequel to the federal stock-conflict stories.
- **Biggest kill risk:** Collection effort overwhelms a part-time solo builder; disclosures may be too vague to support findings.
- **Scores (1-5):** impact 3 / gap 4 / recognition 3 / adoption 3 / sophistication 3 / feasibility 2.

## Leads checked and dropped
- **Immigration-detention habeas surge in district courts.** Real and severe (tens of thousands of petitions in 2026), but tracking is saturated: ProPublica habeas tracker, TRAC, Habeas Dockets, Bloomberg Law analyses. [SEARCH-RESULT ONLY: https://projects.propublica.org/habeas-tracker/ , https://news.bloomberglaw.com/litigation/immigration-detention-cases-weigh-on-courts-months-after-spike]
- **Executive-branch compliance with court orders.** Saturated: AP review (May 2026), Washington Post analysis, Just Security "presumption of regularity" tracker. [SEARCH-RESULT ONLY: https://www.justsecurity.org/120547/presumption-of-regularity/]
- **Public-defender digital-evidence overload (body-camera review).** Real, but JusticeText is established (about 40 offices per a 2024 Axios review; a Tennessee statewide rollout in 2026) and other vendors exist; evidence of time savings is mostly vendor-reported. A self-hosted open-source alternative is conceivable (a 2026 MIT-hosted paper argues for local deployment) but needs office IT adoption. Saturated at first pass. [SEARCH-RESULT ONLY: https://www.axios.com/2024/11/08/ai-justicetext-public-defenders-tool , https://napdvirtualtechexpo2026.sched.com/event/2EoUE]. The Berkeley tool inventory page returned 404.
- **PACER cost and CM/ECF.** After the 2025 intrusion, sealed filings were moved out of the electronic system; in June 2026 the judiciary approved a modernization estimated at $700 to $800 million through FY2030, including better PACER search. Not outsider-solvable; Free Law Project's RECAP is the incumbent for free access. [SEARCH-RESULT ONLY: https://www.uscourts.gov/data-news/judiciary-news/2026/06/26/judiciary-approves-funding-case-management-and-public-access-modernization]
- **Federal indigent-defense funding (CJA panel payments).** Payments were deferred from July 2025 and a second deferral was projected for mid-2026; whether it occurred was not confirmed. An appropriations problem, not a software problem. [SEARCH-RESULT ONLY: https://www.uscourts.gov/node/62349/]
- **State public-defender shortages (Oregon).** Oregon reported a 66% drop in unrepresented defendants between August 2025 and August 2026 after a state plan and a February 2026 state supreme court dismissal rule; the state already publishes counts. Partly improving; not a software gap. [SEARCH-RESULT ONLY: https://www.oregon.gov/opdc/general/pages/unrepresented.aspx]
- **Court-reporter shortage and missing transcripts.** Real (California's high court allowed electronic recording in August 2026), but the barrier was legal and labor-related and speech-to-text vendors are plentiful. [SEARCH-RESULT ONLY: https://newsroom.courts.ca.gov/news/california-supreme-court-orders-electronic-recording-when-court-reporters-unavailable]
- **Immigration-court capacity.** Judge ranks fell by roughly a quarter in a year per NPR; tracked by TRAC, NPR and Mobile Pathways; likely another scout's territory. [SEARCH-RESULT ONLY: https://www.npr.org/2026/02/23/g-s1-110911/trump-immigration-judges-dismissals-numbers]
- **Federal judicial-misconduct orders.** Orders are posted circuit by circuit in different formats with no unified dataset, but they are redacted, mostly dismissals, and I found no institutional source calling the scatter a problem. Low payoff; not written up. (One circuit URL from search returned 404, so link rot is also an issue.)
- **Civil Justice Reform Act six-month lists.** Public semiannual reports exist; one search found no documented, acknowledged problem beyond the reports themselves. Not pursued.
- **Sentencing data gaps.** State bills in 2026 (Vermont H.382; an ALEC model act) seek judge-level reporting, and court officials object that it is hard to produce. The incumbent check (JUSTFAIR, TRAC judge tools, Measures for Justice) was cut off by the search limit. Unresolved lead, not a verified problem. [SEARCH-RESULT ONLY: https://legislature.vermont.gov/Documents/2026/Docs/BILLS/H-0382/H-0382%20As%20Introduced.pdf]
- **Court debt, court-date reminders, sealed dockets, jury data, SSA adjudicator disparities.** Not reached, or one unproductive search (court debt). No finding either way.

## Observations
1. **Open text plus an institution that declines to analyze itself is the best pattern in this territory.** The Board of Veterans' Appeals (GAO recommendation open, agency disagrees, decisions downloadable) and federal judicial disclosures (data public, join not maintained) both fit. State-court problems mostly fail the data test.
2. **The fabricated-citation tool market filled up in 2026.** At least six commercial checkers launched or were promoted this year. Anything pitched as "a citation checker for lawyers" is dead on arrival. The court side, the pro se side and independent measurement are the open parts.
3. **Accusation risk is the main design constraint.** Conflicts and citation audits both produce candidate findings about named judges or lawyers. A credible project needs baselines, human review and a comment step before naming anyone.
4. **CourtListener is the hub.** Its API now requires a token even for reads (401 observed), bulk snapshots are quarterly, and citation lookup is rate-limited. Free Law Project is both the key dependency and the most likely incumbent for D02-01 and D02-02; contacting them early would settle two kill risks.
5. **Stanford (RegLab and the Rhode Center) and Princeton (CITP and the Polaris lab) are active in three of my ten problems** (default judgments, AI-drafted filings, citation verification). Their presence both validates the problems and narrows the room.
6. **Where the fix is beds, staff or appropriations, software only measures.** Competency restoration, defender funding, court reporters and guardianship are in this class.
7. **Search limit.** The shared search budget ended my incumbent checks early. Items most in need of a second look: open-source citation checkers, any private newsroom or Free Law Project conflict monitor, and commercial veterans-law analytics.

## Sources consulted
URLs whose content I actually retrieved (WebFetch, curl or PDF text extraction):
- https://blog.citp.princeton.edu/?p=19171
- https://princeton-polaris-lab.github.io/legal-hallucination-webpage
- https://library.law.unc.edu/2026/06/handling-hallucinations-a-reflection/
- https://www.damiencharlotin.com/hallucinations/ and https://www.damiencharlotin.com/hallucinations/hallucinations/download.csv (status and size only)
- https://www.courtlistener.com/help/api/rest/citation-lookup/
- https://www.courtlistener.com/api/rest/v4/ (financial-disclosures, investments, citation-lookup endpoints: 401 responses)
- https://com-courtlistener-storage.s3-us-west-2.amazonaws.com/ (bulk-data listing)
- https://pub.jefs.uscourts.gov/ (status only)
- https://www.judiciary.senate.gov/press/rep/releases/grassley-releases-judges-responses-owning-up-to-ai-use-calls-for-continued-oversight-and-regulation
- https://thedailyrecord.com/2026/08/28/ai-hallucination-tech-tools/
- https://thedailyrecord.com/2026/11/24/judge-spacex-elon-musk-doge-maryland/
- https://www.supremecourt.gov/publicinfo/press/pressreleases/pr_02-17-26
- https://news.bgov.com/us-law-week/judicial-panel-advances-proposal-on-judges-financial-recusals (preview only)
- https://abajournal.com/news/article/judges-often-preside-over-cases-with-ties-to-families-interests-new-investigation-finds
- https://gazette.com/2025/01/10/judicial-discipline-commission-compares-scotus-ethical-lapses-to-state-judges-disclosure-violations/
- https://www.gao.gov/products/gao-24-106156
- https://www.va.gov/vetapp24/Files1/A24000001.txt , https://www.va.gov/vetapp25/Files1/A25000001.txt , https://www.va.gov/vetapp26/Files1/A26000001.txt
- https://www.scu.edu/media/college-of-arts-and-sciences/political-science/record-clearance-research/LSA-2026-Clean-Slate-Implementation-slides.pdf
- https://www.ncsc.org/resources-courts/early-data-signals-increased-civil-filings-decreased-clearance-rates-2025
- https://clp.law.stanford.edu/wp-content/uploads/2026/05/AI-Assistance-for-Court-Review-of-Default-Judgments.pdf (pages 1-3)
- https://hai.stanford.edu/news/ai-might-be-flooding-state-court-houses-but-proving-it-is-another-matter
- https://nri-inc.org/media/df0dzlmu/nri-2024-2025-state-profiles-report-competency-restoration_june2026.pdf
- https://www.tpr.org/news/2026-07-09/judge-orders-texas-to-admit-all-mentally-ill-jail-detainees-to-state-facilities-within-21-days
- https://kffhealthnews.org/news/article/incarcerated-people-mental-health-care-delays-trial-competency/
- https://nij.ojp.gov/library/publications/scan-guardianship-abuse-and-fraud-data-landscape

Attempted but not readable (403, 404, redirect or image-only): news.stanford.edu/stories/2026/11/ai-use-court-filings; pew.org debt-collection article (16 July 2026); theregister.com article 5303589; notus.org BVA article; news.va.gov Board press release (headline only); law.berkeley.edu AI tools for defenders page; courts.ca.gov disposition_gap PDF (graphic only); fixthecourt.com August 2026 post (no text returned).
