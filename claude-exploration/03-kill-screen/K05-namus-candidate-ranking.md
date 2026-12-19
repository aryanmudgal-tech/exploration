# K05: Validated candidate ranking between missing-person and unidentified-remains cases

**Verdict: KILLED (confidence: high for the tool as framed, medium for the residual benchmark idea).** Candidate ranking already reaches the intended professional users through two free official systems (NCIC's daily scored cross-search and NamUs's in-app comparison), the volunteer side is saturated with free look-alike tools including one launched by a news outlet three days before this review, and the evidence points to record coverage and confirmation capacity, not candidate generation, as the binding constraint.

Research date: 2026-12-18. Labels: VERIFIED = source opened today; INFERENCE = reasoned from verified facts; SPECULATION = untested. [OPENED] / [SEARCH-RESULT ONLY] mark each source.

## 1. The idea as tested

Build an open, explainable system that ranks candidate pairs of NamUs missing-person (MP) and unidentified-person (UP) cases from public descriptive evidence (clothing, tattoos, scars, circumstances, images), validate it retrospectively against known identifications, then hand ranked lists to NamUs regional administrators, medical examiners and cold-case detectives. The companion angle from D11-02 is a coverage audit of how much of the long-term missing population is visible in NamUs.

No wedge survives at the bar set for this project. The only residue is a one-off retrospective benchmark for the hobby and volunteer ecosystem (section 10); it has no identified professional user and its ground truth is deliberately withdrawn from public view.

## 2. Sweep for existing solutions

### (a) Government systems

| Name | What it does | Coverage / last activity | Covers | Leaves open | Status |
|---|---|---|---|---|---|
| NCIC automatic cross-search (FBI) | Each new or modified missing record is compared daily against all unidentified records on 15 identifier pairs (birth year, sex, race, height, weight, eye, hair, dates, scars/marks/tattoos, fingerprint class, jewelry type, state, blood type, dental). Agencies on both sides receive a `$.M` message with scored candidates: up to 100 for the physical search, 35 for the dental search. | 93,447 active missing and 8,546 unidentified records at end of 2024. Manual revised July 2026. | Scored candidate ranking for law enforcement, on a missing file about 3.5 times the size of NamUs's | Free-text and image similarity; no published validation; only 8,546 unidentified records versus about 15,500 in NamUs | VERIFIED [OPENED] WA State Patrol ACCESS manual ch. 18 https://wsp.wa.gov/wp-content/uploads/2026/08/Chapter-18-Missing-Person-File.pdf ; DOJ TAP fact sheet https://www.justice.gov/tribal/page/file/1368691/dl ; FBI 2024 statistics https://www.fbi.gov/file-repository/cjis/2024-ncic-missing-and-unidentified-person-statistics.pdf |
| NamUs automatic case comparison | MP and UP databases "connected for automatic case comparisons" since 2009; "advanced searching and automatic matching tools" for users | Live; 24,173 professional and 49,077 public users (FY2025 infographic) | In-app candidate generation for the same professional users | Algorithm undocumented publicly; reported to use dates, geography and core demographics [SEARCH-RESULT ONLY] | VERIFIED existence [OPENED] https://namus.nij.ojp.gov/about ; overview booklet PDF [OPENED] |
| NamUs analytical team and Cold Case Advisory team | Staff run "potential comparisons" among cases on request; tattoo database search; facial comparison against the Defense Facial Comparison Tool via NCIS | FY2024: 261 analytical requests, 4 resolutions; 328 image requests, 3 identifications | Human-reviewed comparison with non-public data | Capacity: under a dozen staff for about 70,000 active cases | VERIFIED [OPENED] https://www.ojp.gov/pdffiles1/nij/310356.pdf ; https://nij.ojp.gov/topics/articles/advancing-justice-missing-and-unidentified-through-research |
| Billy's Law NCIC-to-NamUs transfer | Statute requires secure automatic transmission; FBI added NCIC routine use "SS" on 2026-05-13 to give NIJ/NamUs missing and unidentified records for case validation and reconciliation | Legal step taken May 2026; no delivery date found | Would enlarge NamUs's own comparison pool | Not built; no date | VERIFIED [OPENED] https://www.federalregister.gov/documents/2026/05/13/2026-09522/privacy-act-of-1974-systems-of-records |
| BJA Missing and Unidentified Human Remains grants | Funds agencies to inventory and enter cases, test DNA | FY2024 awards of about $0.5M to $0.9M each visible in USAspending | Backlog entry, not matching | n/a | VERIFIED [OPENED] USAspending API |
| State clearinghouses, NCMEC, FBI ViCAP | Not opened | | | | NOT CHECKED |

### (b) Commercial products

| Name | What it does | Status |
|---|---|---|
| Othram / DNASolves | Forensic genetic genealogy identifications announced with agencies; different method, same goal. VERIFIED [OPENED] https://dnasolves.com/ |
| Free-text MP/UP matching product | None found in any channel. INFERENCE: no buyer exists outside agencies already served by NCIC and NamUs. |
| Disaster-victim-identification suites (Plass Data, Bonaparte) | NOT CHECKED; from memory, agency-only. |

### (c) Open source and (e) hobby projects (same list; GitHub API, READMEs opened)

| Repo | What it does | Last push | Stars | Note |
|---|---|---|---|---|
| Clutch-Justice/michigan-doe-project | Scores Michigan UP cases against nationwide MP cases: hard exclusions, then 0 to 100 score with 30 points for shared distinguishing-feature terms weighted by rarity; routes results to the Doe Network panel | 2026-12-13 (launched 2026-12-15) | 0 | Closest twin; journalism-backed |
| elawton1075/DoeNoMoe | "Automated matching pipeline" for NamUs; 264 tests; weights tuned on one documented pair | 2026-12-14 | 0 | Active |
| Intranet-Explorer/coldtrail-atlas | Atlas over seven public sources with cross-source linking and a lead finder | 2026-12-18 | 0 | Active |
| MississippiBrenn/Maria | Probabilistic MP/UP matcher with "uniqueness" prioritisation | 2026-04-28 | 0 | |
| BaesTheorem/missing-person | Toolkit including "unidentified-person candidate ranking" | 2026-11-15 | 0 | |
| pferido/missing-to-unidentified-persons-match | Course project; finder tool for California | 2026-09-02 | 0 | |
| Marius-Knipp/NamUs-Matching | Rule filters plus LLM scoring of clothing and feature text; 50+50 hand-labelled pairs; one candidate reported to authorities | 2024-12-31 | 2 | Dormant |
| spartanhaden/CaseConnect | Text and image embeddings over NamUs | 2023-08-04 | 2 | Dormant, front end never built |
| meddulla/facematch; ymorsi7/FaceFinder-NamUS | Face matching MP versus UP | 2019; 2025-03 | 2; 2 | Dormant |
| kaylalopezinfo-del/clearname; untruesudo/CaseNet | 50-state cross-reference (README only); aggregation map | 2026-09; 2026-12-13 | 1; 0 | |
| Prepager/namus-scraper | Scraper reused by many of the above | 2023-08-14 | 6 | Code search for the NamUs case endpoint string returned 70 files |

VERIFIED: all rows [OPENED] via the GitHub API today. INFERENCE: at least eight independent attempts in the past 12 months; none reports measured recall against known identifications, none shows adoption by an agency.

### (d) Academic

| Source | Finding |
|---|---|
| OpenAlex phrase search "National Missing and Unidentified Persons System", 2015 onward: 23 works | Descriptive, policy, MMIW and forensic-method papers; no candidate-ranking or matching evaluation. VERIFIED [OPENED API] |
| MSUP (Universidad Autonoma del Estado de Mexico, 2020), https://doi.org/10.1007/978-3-030-60887-3_30 | Binary-vector Jaccard/Dice search for unidentified people; 0 citations; abstract not available. [OPENED metadata only] |
| "Unsolvable? Assessing the Accuracy of Missing Person Case Data" (2020 dissertation), https://nsuworks.nova.edu/fse_etd/256 | Compared 161 NamUs MP records with arrest reports on height, age, hair and eye colour, hypothesising inaccuracies. Relevant to any hard-filter design. [OPENED abstract] |
| NYC OCME identification framework (2024), https://doi.org/10.1093/fsr/owae039 | Over 80 long-term identifications in 7 years through holistic investigation including review of public NamUs postings. [OPENED abstract] |
| arXiv, Semantic Scholar, NSF awards | Zero relevant results. |

### (f) Nonprofits and journalism

| Name | What it does | Status |
|---|---|---|
| Doe Network Potential Match Panel | Volunteers submit pairs; a panel checks rule-outs and votes; only majority-approved pairs go to agencies, "making responsible use of limited law-enforcement resources" | Active, copyright 2026. VERIFIED [OPENED] https://www.doenetwork.org/panel.php |
| Reveal, "The Lost & The Found" (2015) | Newsroom tool over NamUs data for side-by-side matching with a submit-possible-match button | Dead: banner said data "no longer being updated"; last capture March 2022; host no longer resolves. VERIFIED [OPENED] https://revealnews.org/article/the-code-for-cracking-cold-cases/ and Wayback copy |
| Clutch Justice, Michigan Doe Project | See (c). Launch article 2026-12-15. VERIFIED [OPENED] https://clutchjustice.com/2026/12/15/michigan-doe-project/ |
| DNA Doe Project | "9 years, 260 cases, and 160+ names restored" by genetic genealogy. VERIFIED [OPENED] https://dnadoeproject.org/ |
| Websleuths, Unidentified Wiki, Charley Project, Reddit communities, NCMEC | NOT CHECKED directly; DoeNoMoe cites a Reddit thread as its rule source. |

### (g) Non-U.S.

| Name | Finding |
|---|---|
| Canada: RCMP NCMPUR and CivicTechTO/missing-persons (with CBC's The Fifth Estate) | NCMPUR runs the national MC/PUR database. The civic-tech tool scrapes the public site into one UI "so that they can more easily be matched"; last substantive commits October 2023. VERIFIED [OPENED] https://www.canadasmissing.ca/about-ausujet/index-eng.htm ; GitHub |
| Mexico (Spanish search) | The national search commission's "busqueda generalizada" unit, about ten people, cross-matches administrative databases at scale and reported tens of thousands of indications. The public RNPDNO site says it uses match-percentage algorithms for duplicate detection. VERIFIED [OPENED] https://adondevanlosdesaparecidos.org/2023/01/23/cruce-de-datos-la-clave-para-localizar-a-miles-de-personas-desaparecidas/ ; RNPDNO [SEARCH-RESULT ONLY] |
| Germany (German search) | No relevant result. |
| UK Missing Persons Unit, INTERPOL Identify Me / I-Familia, Australia | UK and INTERPOL pages refused or failed (000, 403); Australia's public site opened, no matching tool seen. Locate International (UK charity) lists unidentified cases [OPENED home page]. Otherwise NOT CHECKED. |

## 3. Why has nobody done this?

They have, repeatedly; the question is why none stuck.

- **Someone tried and it died.** VERIFIED: Reveal 2015 (dead), facematch 2019, CaseConnect 2023, NamUs-Matching 2024 (all dormant).
- **Professionals already receive scored candidates.** VERIFIED (section 2a).
- **Ground truth is withdrawn.** VERIFIED: resolved cases are archived and "not viewable or searchable" to protect privacy; about 88% of missing adults archived in FY2024 were found alive (FY2024 report). The official dataset sample I inspected contained only `Published` rows.
- **The match is often not in the pool.** VERIFIED: NCIC held 93,447 active missing records at end of 2024; NamUs publishes about 26,700. NamUs estimates more than 70,000 NCIC cases qualify for transfer. INFERENCE: for many NamUs unidentified cases the corresponding missing record is not in NamUs, so no ranking can surface it.
- **Confirmation, not suggestion, is scarce.** VERIFIED: FY2024 identifications came from fingerprints (102), DNA (17 manual plus 17 CODIS associations), odontology (8) and family recognition (over 50); NamUs reports about 50% success on 200 genetic-genealogy cases against 13 to 16% for CODIS. INFERENCE: more suggestions add load at the step where staff are fewest.

## 4. Data reality

| Source | Result |
|---|---|
| https://www.namus.gov/robots.txt | 200. Generic agents allowed with `search=yes, ai-train=yes, use=reference`; named AI-agent user-agents (Claude-User, ChatGPT-User, FireCrawl and others) disallowed. I made no requests to case pages or the app on this host. |
| https://namus.nij.ojp.gov/robots.txt and sitemap | 200. No AI-agent block; `/case/` not disallowed. 41 sitemap pages list 81,402 URLs including 20,565 MP, 13,681 UP and 11,256 unclaimed case pages. Case pages are templates filled by script. |
| OJP dataset API, `https://api.ojp.gov/ojpdataset/v1/ffvt-bfb5.json` | Referenced in the public case-page script. Its robots.txt carries the same AI-agent block, so I did not query it. Two Internet Archive captures (2025-12-03 and 2026-07-23) each hold 1,000 rows with 71 to 72 fields, including circumstances, clothing and accessories, distinctive physical features, images, investigating agencies, created and modified timestamps (latest 2026-07-15), lifecycle status. No documentation page, licence text or rate limit found. Samples deleted after measuring. |
| CSV export | "All registered users" can export public case data, 10,000 cases per export (FAQ and user guide [OPENED]). Needs an account. |
| Reuse policy | NamUs content "is not copyrighted" in general; no endorsement may be implied. https://namus.nij.ojp.gov/reuse-policy [OPENED] |

**Small real-data check** (field lengths only, archived 1,000-row sample of 2025-12-03; 547 MP, 270 UP; not a random sample). Share of records with at least 40 characters of text: clothing 44% of MP and 54% of UP; distinctive features 38% of MP and 29% of UP. INFERENCE: if the sides were independent, roughly 24% of pairs would have usable clothing text on both sides and about 11% usable feature text on both. Median clothing and feature text length on MP records was 2 characters (empty). The descriptive signal the idea depends on is absent for most pairs.

## 5. Legal, terms-of-use and ethical risks

- Access: lawful through the CSV export or the dataset API with an ordinary script; an AI-agent pipeline would breach the stated robots policy on two hosts (VERIFIED).
- Privacy: a benchmark needs archived records that NamUs removes from view on resolution, and offers to expedite removal from search engines (FAQ, VERIFIED). Rebuilding them from old third-party scrapes would republish data about people mostly found alive.
- Harm: false leads cost investigators time and can reach families. Doe Network gates submissions for this reason (VERIFIED). Graphic post-mortem images are in the data.
- Accusation risk: low if output is framed as hypotheses and never published per pair. Publishing ranked pairs would be indefensible.

## 6. Demand reality and first five users

- No statement found from any regional administrator, medical examiner, coroner or detective asking for externally ranked candidates (seven web searches, NIJ pages, FY2024 report, forensic-organisation white paper).
- What they ask for instead: sustained funding (Consortium of Forensic Science Organizations white paper, August 2026, http://thecfso.org/wp-content/uploads/2026/08/NamUs-White-Paper.pdf [OPENED]) and the NCIC transfer (FY2024 report).
- Intake exists: NamUs web form with "Tips Submissions"; staff review "all investigative tips and leads" (VERIFIED). That is a channel, not demand.
- First five users, concretely: none identifiable among professionals. The realistic users are volunteers: Doe Network panel members, Michigan Doe Project contributors, Reddit communities. They already have free tools as of this month.

## 7. Still unresolved in December 2026?

- The underlying problem remains: 15,513 unidentified and 26,626 missing published cases in June 2026 (bi-annual report [OPENED]).
- The NCIC transfer is still not delivered, but the May 2026 Privacy Act notice is concrete movement (VERIFIED).
- Programme stability: the five-year support order ended 2026-09-30; a successor order (about $4.26M, to 2027-09-29) and a "NIJ-NAMUS BRIDGE" order (about $2.02M, 2026-11-20 to 2027-02-23) appear in USAspending (VERIFIED). INFERENCE: the programme is mid-transition, a poor moment to seek attention for an outside tool.
- GAO-16-515 recommendations: closed as implemented (WebFetch summary of the GAO page; direct curl refused with 403).

## 8. Solo feasibility and cost

A ranking prototype is easy: 4 to 8 weeks, under $50 a month. That is why so many exist. The hard part is the benchmark: assembling several hundred verified pre-identification pairs by hand from public announcements, perhaps 3 to 5 months, with unresolved privacy questions. Maintenance depends on an undocumented dataset endpoint.

## 9. Recognition and the strongest substantiable headline

Prior coverage is long-standing (Reveal 2015; Pacific Standard and Time on web sleuths [SEARCH-RESULT ONLY]; Clutch Justice December 2026). The headline the notes hoped for, "how many of these 15,000 could already be matched from public information", cannot be substantiated without confirmations an outsider cannot obtain. The honest headline available is negative: "Most federal missing-person files carry no clothing or feature description to match against", which is a data-quality story, not a tool.

## 10. Verdict and reasoning

KILLED on three rules.

1. **Existing free tools cover the core job for the same users.** NCIC delivers scored candidate lists daily to the agencies on both sides; NamUs runs in-app comparisons. Volunteers have the Doe Network panel and several maintained open tools with the same design.
2. **No identifiable professional would change what they do.** No demand evidence; staff capacity and forensic confirmation are the scarce resources; predecessors died without adoption.
3. **The defining feature, validation, depends on data that is withdrawn by policy.**

Residue, not a surviving wedge: a public retrospective benchmark that the hobby tools could be scored against. It would serve volunteers and researchers, not the professionals this project is meant to reach, and its likely finding is that text ranking adds little.

The D11-02 coverage audit does not rescue it: the FBI's public NCIC statistics for 2024 contain no state tables (VERIFIED by text search of the PDF), so sub-national denominators are not public.

## 11. Re-scored rubric

| Criterion | Score | Reason |
|---|---|---|
| impact | 2 | Extra candidates enter a queue limited by review and forensic capacity |
| gap | 2 | Official scored cross-search plus a crowd of free twins; only validation is missing |
| recognition | 2 | Story told in 2015 and again on 2026-12-15; no substantiable finding |
| adoption | 1 | Professionals already have in-system candidates; an outsider's list needs a champion |
| sophistication | 3 | Record linkage with sparse text; the hard part is ground truth, not modelling |
| feasibility | 3 | Prototype trivial; validated version about 6 months and privacy-constrained |

## 12. What was not checked

- NamUs's in-app comparison screen, exclusions lists and terms shown at registration (login required; AI agents disallowed on www.namus.gov).
- Live counts and full-population fill rates from the dataset API (robots policy); my figures come from two 1,000-row archived samples.
- NCMEC, ViCAP, state clearinghouses, Websleuths, Unidentified Wiki, Charley Project, UK and INTERPOL pages.
- Whether any hobby project has produced a confirmed identification.
- The FY2025 NamUs annual report (only the infographic is published) and any 2026 statement on transfer timing.
- No professional was contacted, by rule.

## 13. Search log

- **WebSearch (7 of 7, none refused):** NamUs comparisons tab and exclusions; AI tool matching MP to UP 2025-2026; Billy's Law transfer status 2026; NCIC cross-match `$.M`; share of Does never reported missing; NamUs exclusions and web-sleuth tip burden; NamUs 2026 recompete or AI matching.
- **Firecrawl (5 calls, one over the budget of 4; no scraping):** English matching-tool query; Spanish (MX) automated cross-matching; German (DE) Vermisste/unbekannte Tote; NamUs AI matching 2026; Spanish (MX) civil-society cross-matching.
- **GitHub (10 searches):** repositories: namus; missing persons unidentified matching; unidentified remains; doe network scraper; missing persons unidentified bodies match; Reveal lost and found (2); gratefuldoe/namus match. Code: "ffvt-bfb5" (0 hits); "CaseSets/NamUs" (70 hits). Plus repository and README reads.
- **Hacker News (5):** NamUs; missing persons unidentified remains; unidentified bodies match; Doe Network; genetic genealogy unidentified. Nothing relevant.
- **Scholarly:** OpenAlex (about 10 queries and DOI lookups), Crossref (1), arXiv (1, no results), Semantic Scholar (1, empty response, possibly rate-limited), NSF awards (1, no results).
- **Other APIs:** USAspending (2), Federal Register (2), data.gov catalog (2, "Not Found"), Internet Archive availability/CDX (4, one "temporarily offline").
- **Refusals recorded:** gao.gov PDF 403; interpol.int 403; UK Missing Persons Unit no response; FBI 2025 statistics 503; data.ojp.usdoj.gov does not resolve; api.ojp.gov and www.namus.gov disallow AI agents in robots.txt (respected).
- **Pages opened:** about 45.
