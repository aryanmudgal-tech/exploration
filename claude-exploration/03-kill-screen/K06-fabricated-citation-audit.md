# K06: Population-scale audit of fabricated citations and quotations in court opinions, filings and government documents

**Verdict: KILLED (confidence: medium).** The opinion-level audit has already been run on the same open data and came back empty and nearly blind; the filings audit is in the hands of three university labs and names private individuals; the government-document audit found nothing in two pilots and overlaps a funded commercial investigations team.

Research date: 2026-12-18. Evidence labels: VERIFIED (opened today, URL given), INFERENCE, SPECULATION. Sources are marked [OPENED] or [SEARCH-RESULT ONLY].

## 1. The idea as tested

An open pipeline that (1) extracts every citation from newly published court opinions in CourtListener and from available briefs, resolves each against open case law, and reports rates of non-resolving citations and unmatched quotations against a pre-2022 baseline; and (2) does the same for references in federal documents (Federal Register, agency reports) against Crossref, OpenAlex and Retraction Watch. Aggregates would be public; individual findings would go to the court or agency first.

No wedge survived. Section 10 lists the two narrower versions I considered and why neither holds.

## 2. Sweep for existing solutions

### (a) Government systems

| Name | What it does | Last activity | Covers / leaves open | Status |
|---|---|---|---|---|
| Federal judiciary AI task force | Advisory group; interim guidance July 2025 (not public); chair said final guidance may come "by as soon as the end of this year"; about 30 recommendations so far | 17 and 20 Sept 2026 | Policy for courts' own AI use. No citation audit or intake screen announced | [OPENED, first paragraphs only, rest paywalled] https://news.bgov.com/us-law-week/federal-judiciary-prepares-recommendations-on-courts-ai-usage ; [OPENED] https://www.pymnts.com/cpi-posts/us-judiciary-prepares-new-ai-guidance-for-federal-courts/ |
| 9th, 5th and 6th Circuit brief quality-control tools | AI used to flag briefs that fail procedural or formatting requirements, per Reuters as summarised by CPI/PYMNTS | Sept 2026 | Formatting, not citation existence. Shows clerks' offices can and do add automated checks themselves | [OPENED, secondary source] same PYMNTS URL |
| State rules (Florida verification rule, New York model rule) | Require filers to verify authorities | 2026 | Rules, not measurement | From discovery notes; not re-opened today |
| Agency pre-publication citation checks | None found | n/a | Empty | One web search, no result |

### (b) Commercial products

| Name | What it does | Covers / leaves open | Status |
|---|---|---|---|
| GPTZero Hallucination Check plus "Investigations" series | Company team runs "an automated search pipeline" over public reports, then a human verifies each flag; published pieces on the MAHA report, Deloitte, EY, KPMG (June 2026), PwC, Accenture (4 Nov 2026: 31 of 245 citations in three publications), UN speeches | Covers most of the government and institutional-report half of the idea, with press reach. Leaves open: no public ledger, no stated coverage of the Federal Register | [OPENED] https://gptzero.me/news/tag/investigations ; https://gptzero.me/news/investigations-accenture ; https://gptzero.me/news/investigations-kpmg |
| PelAIkan (Damien Charlotin) | Automated reference checker built on his database; demo on request | Per-document checker run by the person who owns the ledger. Not an open audit | [OPENED] https://www.damiencharlotin.com/hallucinations/ |
| BriefCatch RealityCheck, Clearbrief, Bloomberg Law Brief Analyzer, Westlaw and Lexis checkers, CiteSentinel | Pre-filing checkers sold to lawyers | Filer-side. None publishes a population audit | Sites returned HTTP 200 (BriefCatch, Clearbrief), Brief Analyzer seen in Bloomberg Law navigation; products not tested. Westlaw and Lexis not opened |

### (c) Open-source projects

| Name | What it does | Last activity | Status |
|---|---|---|---|
| Eyecite and CourtListener Citation Lookup API | Parses and resolves citations against 18 million plus; the docs call it "a guardrail to help prevent hallucinated citations" | Maintained | [OPENED] https://www.courtlistener.com/help/api/rest/citation-lookup/ |
| hallucite-org/hallucite | "Detecting hallucinated legal citations at scale" in real filings; README says Cornell contact, OCR moved to a GPU cluster "for high-scale processing"; local corpus from CourtListener bulk data, Leagle, SCOTUS and Oklahoma (OSCN) | Pushed 21 Oct 2026; 0 stars; no paper found | [OPENED] https://github.com/hallucite-org/hallucite |
| rlfordon/citation-verifier | Batch verification, name-mismatch diagnostics, notes on mining fakes from the Charlotin data | Pushed 17 Dec 2026; MIT | [OPENED one design note] https://github.com/rlfordon/citation-verifier |
| kirinccchang/citereview (cite.review) | Free web checker: CourtListener, Cornell LII, GovInfo, optional LLM support check | May 2026; AGPL; 22 stars | [OPENED README] |
| About 20 further checkers and MCP servers (courtlistener_citations_mcp, citation-safe-mcp, legalcite, LexCerta, citationguard, others) | Per-document existence checks | 2026 | [SEARCH-RESULT ONLY, GitHub API] |
| Science side: citegate (101 stars), RefExists, refcheck, CiteSentry, veracite, Hallucinator and others | Verify reference lists against Crossref, OpenAlex, PubMed | 2026 | [SEARCH-RESULT ONLY, GitHub API] |

### (d) Academic projects, datasets and papers

| Name | What it does | Relevance | Status |
|---|---|---|---|
| **University of Auckland eResearch "research lab" run: "Fabricated citations in US court opinions"** | Pre-registered screen of every opinion in the CourtListener 2026-09-30 snapshot filed 2019 to Sept 2026: 1,665,327 documents, 23.96 million citations, 2019 to 2022 placebo period. Published 22 Oct 2026 | **This is the opinion half of K06, already executed.** Result in section 3 | [OPENED] https://uoa-eresearch.github.io/citations/research-lab/runs/legal-phantom-citations-judicial-opinions/report.html (HTTP 200) and report.md in github.com/UoA-eResearch/citations |
| Princeton (Liu, Stammbach, Henderson), LePhantomCite | Benchmark of 1,300 brief excerpts with injected errors; "over 1,000 filings" identified "combined with other tracking efforts"; agent found more than ten citation typos in pre-LLM briefs | Owns the detection benchmark; has Westlaw access | [OPENED] https://blog.citp.princeton.edu/?p=19171 ; arXiv 2606.21155 |
| Stanford RegLab PhantomDocket and ScoreMix | Prevalence of AI-drafted complaints in four counties; warns detection is reliable for population prevalence, "not pinpointing which specific filings" | Owns filing-level prevalence | [OPENED] https://hai.stanford.edu/news/ai-might-be-flooding-state-court-houses-but-proving-it-is-another-matter |
| Verma, "Is this Citation on Point?" (arXiv 2608.12571); PARCEL (arXiv 2610.10971) | Models catch only 37 to 61% of wrong-pinpoint errors on opinions; prompting for page-level support raises false positives | The hard part of the idea is an open research problem | [OPENED abstracts] |
| Zhao et al., arXiv 2605.07723; Topaz et al., The Lancet, DOI 10.1016/s0140-6736(26)00603-3 | Audits of 111 million and 97 million scholarly references | The population-scale audit already exists for science | [OPENED abstract; Nature news summary] |
| Stanford CIS analysis of 114 lawyer cases | Secondary analysis of the Charlotin CSV | Shows the ledger is already mined | [OPENED] https://cyberlaw.stanford.edu/blog/2025/10/whos-submitting-ai-tainted-filings-in-court/ |

### (e) Independent developers

A Binghamton master's project (SanjithaP/AI-Hallucinated-Legal-Citations, pushed 6 Dec 2026) downloaded 835 documents from the Charlotin list and looked up 15,271 citations on CourtListener [OPENED README]. A GitHub code search for the Charlotin CSV path returned 19 files in about a dozen repositories, including dashboards and a course project [SEARCH-RESULT ONLY].

### (f) Nonprofits and journalism

| Name | What it does | Status |
|---|---|---|
| AI Hallucination Cases Database (Charlotin, HEC Paris) | 2,441 decisions, 1,627 U.S.; CSV, CC BY 4.0, "updated daily"; last update 17 Dec 2026 | [OPENED, CSV downloaded] |
| Free Law Project | 17 Nov 2026 post lists what catches each error type: Citation Lookup for fake cases, "a careful read" for misstated cases, a free AI citator in development. No audit announced | [OPENED] https://free.law/2026/11/17/check-ai-legal-work/ |
| Newsrooms (NOTUS, PolitiFact, 404 Media, Bloomberg Law, Reuters) | Case-by-case reporting | From discovery notes and search results |

### (g) Non-U.S.

| Name | Status |
|---|---|
| Charlotin database covers 30 plus jurisdictions (Canada 258, Australia 122, UK 91, Israel 61, Colombia 43, Brazil 41) | VERIFIED from CSV |
| Matthew Lee's UK tracker: 58 UK cases as of 22 March 2026 | [OPENED] https://naturalartificiallaw.substack.com/p/58-uk-cases-of-hallucinated-citations |
| sgcite (Singapore), yureong (Korea), Ipsa Verba (Turkey) checkers | [SEARCH-RESULT ONLY] |
| French and German searches | News reports of sanctioned lawyers only; no tracker or audit beyond Charlotin's [SEARCH-RESULT ONLY] |
| CanLII | Princeton post says it "does not allow automated agentic access" [OPENED, secondary] |

## 3. Why has nobody done this?

Somebody has, and the result explains the rest.

**The Auckland screen (VERIFIED, report opened).** Of 859,471 citations that neither resolved nor matched a name, 851,400 (99.1%) had to be dropped because the open corpus is not complete enough in that reporter volume to call a miss a fabrication. Westlaw citations alone were 650,612 candidates, of which 1 was kept; F.4th 9,252, kept 0. In a random sample of 300 of the 3,182 remaining opinions, 333 of 335 candidates traced to a real case or were not cases at all: court typos (14 volume or page slips), OCR damage, citation styles the parser misreads, and index gaps. The other two were in party filings that the corpus stores as opinions. No verified case of a judge relying on a nonexistent authority. The report's own assessment is that the instrument is "nearly blind where it matters": after the completeness filter only 42 of 869 known incident orders (4.8%) keep any candidate, and it flagged none of the fabricated citations in the known judicial incidents present in the corpus. Its verdict is "Inconclusive", with a recall-corrected upper bound of about 830 opinions that the data cannot rule out. Caveat: the study was run and labelled by an AI agent with one independent review; it is not peer reviewed.

Reasons tested:

- **No data: confirmed for the part that matters.** Recent fabrications land in Westlaw numbers and modern reporters that open data cannot adjudicate. Princeton makes the same point: pincite recall is 18.2% because official pagination is only in commercial databases.
- **Low base rate in opinions: supported.** The Charlotin CSV has 13 U.S. rows with a judge among the parties, out of 1,627 (my tabulation).
- **False positives dominate: confirmed.** Human typos and OCR errors are orders of magnitude more common than fabrications.
- **Courts are already catching filer fabrications at volume.** U.S. entries by quarter: 32 (2025 Q1), 71, 165, 265, 326 (2026 Q1), 308, 276 (2026 Q3). The screen found 43 opinions in which a court flags a nonexistent citation; 38 were already in the Charlotin database.
- **Someone tried: yes** (above), plus Cornell's hallucite in progress for filings.

## 4. Data reality (opened today)

| Source | Result |
|---|---|
| Charlotin CSV | HTTP 200, 2.32 MB, 2,441 rows, 19 columns, latest row 15 Dec 2026, CC BY 4.0; robots.txt allows all and signals search, AI input and training as permitted |
| CourtListener REST API | Root 200. Search and citation-lookup returned **401** without a token (account required). Throttles documented but shown as template placeholders in the page I fetched; the 17 Nov post gives 18 million citations |
| CourtListener robots.txt and /terms/ | **403** to a plain request. Recorded as an access limitation; not worked around. Terms not read |
| CourtListener bulk data (S3) | Listing 200. 2026-09-30 snapshot: opinions 55.3 GB compressed, opinion-clusters 2.47 GB, citation-map 533 MB, citations 127.5 MB, dockets 5.1 GB. Quarterly. **No RECAP document text under the bulk prefix**, so briefs need the authenticated API |
| Briefs | Federal: partial RECAP coverage, biased to documents someone bought; the rest behind PACER fees. State: mostly unavailable in bulk. NOT TESTED (needs a token) |
| Federal Register API | No key. 109 documents since 2026-06-01 contain "doi.org" |
| doi.org handle API | No key |

**Small real-data test (mine, today).** Newest 100 Federal Register documents containing "doi.org" (41 rules, 39 proposed rules, 20 notices): 574 unique DOI strings; 562 resolve; 12 do not, and all 12 look like extraction truncations (cut at a parenthesis or line wrap, or a trailing slash). **Zero apparent fabricated DOIs.** With the scout's pilot (386 resolved DOIs, zero), that is about 950 DOIs with no finding. Limit: this tests DOI existence only; a fabricated reference can carry a real DOI or none.

## 5. Legal, terms-of-use and ethical risks

- **Accusation risk is built in.** Every unit of output is tied to a named judge, lawyer or self-represented person. An automated "citation not found" is wrong far more often than right (section 3).
- **Vulnerable people.** 960 of 1,627 U.S. database entries (59%) are self-represented litigants, often in family, housing and benefits cases. A public scan of their filings exposes private individuals to sanctions motions.
- **Misuse.** A public flag list would be used by opposing parties as a sanctions-motion generator.
- **Terms.** Charlotin data is CC BY 4.0. CourtListener terms could not be read (403). Verification against Westlaw or Lexis at scale is not available to an outsider under ordinary subscriptions (INFERENCE; terms not opened).

## 6. Demand reality and first five users

Nobody I found has asked for an outside audit. Princeton asks courts to explore screening at filing; Free Law Project positions itself as the provider of "foundational data, tools, and tests"; the judiciary's task force is advisory and internal. Plausible first readers, none of whom would change a workflow: (1) the maintainer of the Charlotin database (a handful of missed cases); (2) Free Law Project data staff (corpus errors, for example party filings stored as opinions); (3) Princeton and Stanford researchers (a baseline); (4) legal reporters at Bloomberg Law, Reuters or 404 Media; (5) state court administrators at NCSC. Today they rely on the Charlotin ledger, reader tips and manual lookups.

## 7. Still unresolved in December 2026?

The underlying problem, yes: the ledger grew to 2,441 on 17 Dec 2026. The measurement gap for opinions is no longer "nobody has tried"; it is "tried, open data cannot answer it". Final federal guidance had not appeared in the sources I opened (latest: September 2026 statements). Free Law Project says dockets and filings from five state courts are coming "soon" and a free citator is in development.

## 8. Solo feasibility and cost

The existence-level screen is feasible (the Auckland run took 743 minutes on 26 workers) but is the part that yields nothing. The part that could yield something needs quotation and proposition checks on about a million misattribution candidates, where current models catch only 37 to 61% of pinpoint errors on opinions and agentic verification averages about 15 steps per excerpt, plus commercial-database access to confirm. Estimate: 5 to 8 months to a credible version, several hundred dollars a month in model and storage costs, and a result that is still a bound, not a count (INFERENCE).

## 9. Recognition and the strongest substantiable headline

Coverage of the problem is saturated (LA Times, 404 Media, Reuters, Bloomberg Law, Nature for the science version). The only headline public data supports today is a null: "A screen of 1.67 million opinions found no judge relying on a fake case, and could not see the ones already known", which is already published. For federal rules: "About 950 DOIs checked, none fake".

## 10. Verdict and reasoning

KILLED on three rules together:

1. **Data not practically available to an outsider for the core claim.** 99.1% of unresolved citations cannot be adjudicated on open data; modern fabrications sit exactly there.
2. **Existing work covers the core job.** The ledger of detected cases is maintained daily and openly licensed; the opinion screen has been run and published; filings are being worked by Princeton, Stanford and Cornell with compute and commercial-database access; institutional and government reports are swept by GPTZero.
3. **No identifiable professional would change what they do** on the strength of a recall-bounded aggregate, and anything more specific is an accusation against a named person resting on an instrument with single-digit recall.

Wedges considered and rejected: (i) a quotation-fidelity audit of opinions against a pre-2022 baseline: untried, but it keeps the accusation problem, has no requester, and the growing "(cleaned up)" quoting convention would confound any trend (SPECULATION on the last point); (ii) a monitor for court-flagged cases missing from the ledger: 5 of 43 missed is a contribution of a few rows, not a project.

## 11. Re-scored rubric

| Dimension | Score | Reason |
|---|---|---|
| impact | 2 | Aggregate bound with no direct path to a decision |
| gap | 2 | Ledger, opinion screen, labs and a commercial team cover each branch |
| recognition | 2 | Likeliest result is a null that is already published |
| adoption | 2 | No requester; readers, not users |
| sophistication | 4 | Quotation and support verification is hard |
| feasibility | 2 | Needs commercial case law and heavy model spend to say anything new |

## 12. What was not checked

CourtListener API behaviour with a token; RECAP brief coverage; Westlaw, Lexis and vendor terms; whether GPTZero's pipeline covers U.S. federal documents systematically; free-text (non-DOI) references in agency reports; Overton and Retraction Watch policy-citation features; whether hallucite or Princeton have unpublished filing-level results; the full text of the judiciary's guidance; ABA and Law360 pages (blocked or paywalled).

## 13. Search log

- **WebSearch (7 of 7, none refused):** audit of court opinions for hallucinated citations (extended); scans of thousands of filings for undetected fakes; tracker of government documents with fabricated citations; court clerk intake citation-screening pilot; Reuters on 9th/5th/6th Circuit AI quality control; "Hallucite" Cornell study (extended); Judicial Conference AI task force final guidance.
- **Firecrawl (4 of 4):** circuit courts AI brief screening; French: "fausses jurisprudences hallucinations IA ... recensement base de données" (FR); German: "halluzinierte Fundstellen KI Schriftsatz ... Datenbank" (DE); UK, Australia, Canada trackers.
- **GitHub (12 searches; first 2 rate-limited):** hallucinated citations legal; courtlistener hallucination (twice); legal citation checker hallucination courtlistener; fake case citations detector brief; eyecite verify citations; hallucinated legal citations; citation hallucination checker; hallucinated references verify crossref; legal-hallucination-agent OR LePhantomCite OR PhantomDocket; code: "hallucinations/download.csv"; code: "citation-lookup" "recap" hallucinat.
- **Hacker News (16 queries; 6 failed on a malformed filter and were rerun):** hallucinated citations court; fabricated citations audit; citation checker hallucination legal; hallucinated citations government report; AI hallucination court filings; fake citations judge AI; hallucination cases database; citation hallucination detector; courtlistener citation; fake case law checker.
- **Scholarly (OpenAlex 9, arXiv 7, Semantic Scholar 2, Crossref 1, NSF awards 2):** hallucinated citations judicial opinions prevalence; fabricated citations court filings audit; phantom citations legal briefs detection; nonexistent references government documents audit; hallucinated references prevalence large-scale; hallucite; hallucinated citations real-world legal filings at scale; invalid citations court filings RECAP; AI hallucinations federal court filings prevalence; arXiv: court AND "hallucinated citations", "court filings" AND hallucination AND citations, CourtListener, Charlotin, Federal Register; NSF: "hallucinated citations", "legal citations" hallucination (no relevant award).
- **Pages and files opened:** about 35 (listed inline above).
