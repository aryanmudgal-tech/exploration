# K12 second opinion: between-judge consistency at the Board of Veterans' Appeals

**Verdict: NARROWER (confidence medium-high).** The spread between judges is real, large and measurable from open data in about a day, and no formal post-2019 estimate was found. That same ease makes it a short release of weeks, not a main project. My weighted score is 3.10, below the current leader at 3.34.

All checks were made on 2026-12-21. Labels: VERIFIED (opened today), SEARCH-RESULT ONLY, INFERENCE, SPECULATION.

## 1. Existing or in-progress solutions

| Name | What it covers | What it leaves open | Opened? |
|---|---|---|---|
| CaseScribe VA Law Explorer, https://casescribe.ai/explorer/judges | Every judge with at least 200 decisions since 2018. Per the first review, each page gives grant, denial and remand rates beside a same-condition comparison. | No measure of overall spread or noise. None of the 100-plus story titles in its sitemap is about differences between judges. | Yes (index, stories, connector page, sitemap) |
| ratemyvso.net, /dc/recent-board-activity | Search excerpt describes the busiest judges of September 2026 with their grant rates. A second public source of judge-level rates, not known to the first review. | Not assessable | No (HTTP 403; not pursued) |
| Automated-research paper apep_1316, https://github.com/SocialCatalystLab/ape-papers (2026-04-02) | 11,422 decisions from FY2017-18, 106 judges. Reports a standard deviation of 0.095 in judge leniency and grant rates from 9.4% to 59.2%, and describes a "judge lottery". | Pre-reform cases, small sample. Its files record about 36 minutes of machine work. Not peer reviewed. | Yes |
| Hugging Face `srithetree/va-bva-decisions`, https://huggingface.co/datasets/srithetree/va-bva-decisions (2026-08-23) | 77,641 decisions from 2025, already split into judge, drafting attorney, docket number and disposition lines. Free, not gated. | No licence stated; one year; no analysis | Yes (used in section 4) |
| Hugging Face `williamTLmiller/bva-veterans-appeals-decisions` (2026-11-12) | Issue-level schema with judge and docket lane for 2019 to 2026. Public part is 980 decisions, CC-BY-NC-4.0. | The full version is private and licensed | Yes (card) |
| gohokies2005/bva-reversal-census; opsarticaDev/bva-representation-pipeline | Decision-level outcomes 2021-25 (derived labels CC0); representation study of 1.19 million decisions (MIT) | Neither README describes a judge analysis | Yes (READMEs, file lists) |
| Ames, Handan-Nader, Ho and Marcus, 72 Stanford Law Review 1 (2020) | Internal data. Finds no evidence that the effect of quality review differs from judge to judge. | A keyword search of the text found no estimate of spread in grant rates | Yes (PDF, searched) |

No grant, contract, thesis, preprint or newsroom project on post-2019 judge variation was found. Channels: NSF awards, USAspending, arXiv, Crossref, Zenodo, Dataverse, DataCite, OpenAlex, Hacker News, GitHub. This absence is INFERENCE from limited searches. One Australian query returned only general guidance on review bodies.

## 2. What is already public about the finding

- Judge-by-judge rates: public on CaseScribe. A reporter can already show that individual judges differ.
- "The judge you draw matters": already claimed in the April 2026 paper, on pre-reform cases.
- The Board does not study consistency: public since GAO's November 2023 report and hearing.
- **New, as far as I could find:** a spread estimate for the current system with chance removed, its persistence within conditions and docket lanes, evidence that judges do not receive the same case mix, and a separate estimate for the attorney who drafts the decision.

## 3. Demand

For:
- **GAO recommendation 4** (GAO-24-106156, https://www.gao.gov/products/gao-24-106156). Asks the Board to study how to evaluate consistency among judges. Still Open; latest note March 2025; the Board disagrees, citing judicial independence. VERIFIED.
- **GAO's hearing testimony**, 2023-11-29: said the Board knows little about its judges' consistency (https://www.govinfo.gov/content/pkg/CHRG-118hhrg54514/html/CHRG-118hhrg54514.htm). VERIFIED.
- **Partner at CCK Law, a former Veterans Law Judge**, 2026-05-08: says the consistency question needs study and asks for outcomes to be published by judge (https://cck-law.com/blog/seven-years-of-the-appeals-modernization-act-what-the-outcome-data-tell-us-and-what-they-dont/). VERIFIED.

Against:
- Each request is addressed to the Board or VA. Nobody was found asking an outsider for this.
- In the hearing exchange I read, GAO's witness steered a member toward root causes of remands, not judge spread. Pending bills do the same (section 5).
- GitHub issues, Hacker News and one community search showed no request. The Reddit results were about waiting times.
- Advocates cannot choose a judge, so the result does not change what they file. INFERENCE.
- Nobody was found who did this work by hand in 2025 or 2026.

## 4. The data test

**Input.** Ten blocks spread across the open 2025 file: 33,180 decisions, about 43% of it. All carry the "A" citation prefix used for the current appeals system. Issue outcomes came from the closing verb on each disposition line. Docket lane was inferred from phrases in the text.

**Parsing.** A judge name was found in 33,180 of 33,180 decisions and at least one disposition in 32,858 (99.0%), giving 87,181 issues. A lane was assigned to 86.5%; another 5.5% matched several lanes and 7.9% none. Eleven sub-blocks held at least 99.4% of the citation numbers in their range, so the file does not look selectively filtered. Against the original va.gov files, 30 of 30 random decisions matched on judge and 30 of 30 on the full list of dispositions. That small check does not cover condition or lane labels.

**Method.** Each decision counts once (the average over its issues), because issues in one decision move together. A method-of-moments random-effects estimate removes sampling noise. Adjustment covers claim type by condition, lane and quarter. Intervals resample judges. As a control, judge labels were shuffled within lane and quarter 200 times.

| Subset | Judges | Decisions | Mean remand share, SD between judges | Mean grant share, SD between judges |
|---|---|---|---|---|
| All, unadjusted | 136 | 32,129 | 31.8%, 8.1 points | 25.7%, 8.8 points |
| All, adjusted | 136 | 32,129 | 32.5%, **7.9** (6.5 to 8.8) | 25.4%, **8.6** (6.8 to 10.5) |
| Direct review lane only | 127 | 16,839 | 34.9%, 8.3 | 24.0%, 8.3 |
| No court-return wording, no acting judges | 128 | 30,056 | 31.9%, 8.0 | 25.5%, 8.6 |
| Service connection, psychiatric | 109 | 3,425 | 43.3%, 10.0 (7.1 to 12.2) | 29.5%, 11.4 (9.3 to 13.0) |
| Service connection, sleep apnea | 119 | 2,542 | 47.9%, 10.4 (7.3 to 13.4) | 25.1%, 11.5 (8.5 to 14.7) |

- **More than noise.** The largest spread in 200 shuffles was 1.6 points for remands and 1.5 for grants in the adjusted full sample.
- **Size.** After shrinking noisy judges toward the average, the middle 80% of judges run from about 22% to 40% remanded and 17% to 35% granted.
- **Stable.** Judges' rates in the first two quarters correlate with the last two at 0.75 (remand) and 0.83 (grant), for 125 judges.
- **Sensible control.** Hearing-loss and tinnitus ratings, which are largely mechanical, showed a grant spread of 4.3 points with an interval reaching zero (84 judges, 949 decisions).

**What broke.**

1. **Case mix is not equal across judges.** Within the same month and lane, the share of decisions containing a service-connection issue still varies between judges by 7.0 points (F = 5.8; largest value in 200 shuffles, 1.3). The assumption of near-random assignment is doubtful. Adjusting for what is visible barely changes the spread, but evidence strength, regional office and representation are not observed.
2. **The judge is not the only author.** Comparing decisions signed by one judge but drafted by different attorneys gives a spread of 7.1 points (remand) and 8.2 (grant). Comparing one attorney's drafts across different judges gives 9.6 and 10.6. Only 504 of 1,351 attorneys worked for more than one judge, so this is exploratory. INFERENCE: calling the whole gap a "judge effect" would be wrong.

**Implication.** The core result took one session. A careful version covering 2019 to 2026 needs the remaining years, validated labels and a crossed judge and attorney model. That is weeks of part-time work, not four months.

## 5. Timing and durability

- H.R. 9237 passed the House on 2026-11-11 (per https://zenodo.org/records/25021887). Its text would make the Board track trends in errors and in **specific members** whose decisions the court vacated, and report reasons for every remand (https://www.govinfo.gov/content/pkg/BILLS-119hr9237eh/html/BILLS-119hr9237eh.htm). VERIFIED. That is error tracking for internal use, not publication of judges' grant rates.
- The same Zenodo note says a Senate substitute was released on 2026-12-07 and had not been voted on. I did not check whether it keeps the quality section.
- H.R. 6698, reported 2026-10-06, would add remand factors to the annual report, not judge consistency (https://www.govinfo.gov/content/pkg/BILLS-119hr6698rh/html/BILLS-119hr6698rh.htm). VERIFIED.
- Bills not enacted before the current Congress ends in early January 2027 lapse. Reintroduction would be a modest news hook. INFERENCE.
- The Board's report page lists nothing newer than FY2024. A nominee to chair the Board had a Senate hearing in September 2026 (https://www.militarytimes.com/news/2026/09/24/nominees-voice-commitment-to-veterans-during-hearing-for-veterans-appeals-roles/). VERIFIED.
- **Redundancy risk:** low from government, high from CaseScribe, which holds the data and publishes stories often. It could post an equivalent chart at any time. INFERENCE.

## 6. Risks

- Readers will turn a spread into accusations against judges or attorneys. Publish no names, no ranking and no small cells; ship coded identifiers. Anyone can still recover names from citation numbers.
- A high or low rate is not evidence of error. GAO itself says some variation is expected.
- Politics: press coverage describes disputes over how Board judges are selected (SEARCH-RESULT ONLY), so the result may be used against the institution.
- The convenient 2025 file states no licence. A release should be rebuilt from va.gov originals.
- Decisions describe private medical histories. Release derived fields, not text.

## 7. Verdict and score

**What stands:** a short, reproducible research note with a coded issue-level table, estimating how much Board outcomes vary with the signing judge **and** the drafting attorney since 2019, net of chance and visible case mix. It must state that assignment is not shown to be random and that the gap is not a measure of error.

**Overturned from the first review:** the four-month estimate and the framing as an "audit of between-judge consistency". Consistency means like cases decided alike, and the public text cannot establish which cases are alike.

**Size: SHORT_RELEASE**, roughly three to six weeks at 10 to 15 hours a week (INFERENCE). No continuing use was identified.

**Strongest headline today:** "At the veterans' appeals board, some judges send back about one issue in five and others two in five, and chance does not explain it." It must carry the 2025 sample and case-mix caveats.

| Criterion | Score | Reason |
|---|---|---|
| Impact | 3 | Large program and an open GAO recommendation, but no direct path to a changed decision |
| Gap | 3 | Judge rates are public; spread, noise and attorney share are not |
| Recognition | 3 | Veterans' press plausible. National coverage is possible but the finding is partly pre-empted and heavily caveated |
| Adoption | 2 | No outside user found asking; needs a champion |
| Sophistication | 4 | Crossed hierarchical model with validation |
| Feasibility | 5 | Shown today at no cost |

Weighted total 3.10. If recognition were scored 4, the total would be 3.35, level with the leader. That is the one judgment that could change the ranking. It would not change the size.

## 8. What was not checked

- Years other than 2025; accuracy of condition and lane labels; regional office.
- ratemyvso.net content (403); any CaseScribe export behind an account.
- Current case-assignment rules from a primary source; Westlaw and Lexis features.
- The 2019 Journal of Law, Economics, and Organization article in full. VA inspector general coverage was one search only, with no Board consistency report found.
- OpenAlex keyword results from 2024 onward were mostly irrelevant, and later queries were refused when the shared free quota ran out.
- German, British and Canadian sources beyond the first review.

## 9. Search log

- WebSearch, 8, all standard: judge variation studies; tools by judge; 2026 hearings and quality; luck of the draw; H.R. 6698; the Stanford article; inspector general and GAO 2026; newsroom or preprint analyses.
- Firecrawl, 3: judge disparity on Reddit; inter-judge papers; Australian tribunal members.
- GitHub, 5 searches: three repository, one code, one issue. Plus direct repository reads.
- Hugging Face, 4 searches; Zenodo, Dataverse and DataCite, 3 each; OpenAlex, 4 answered, later ones refused; Crossref, 2; arXiv, 1; Semantic Scholar, 1 (empty); NSF, 2; USAspending, 1; Federal Register, 1; GovInfo search, 1 (empty); Hacker News, 2.
- Access notes: congress.gov names AI crawlers in robots.txt and was not opened; GovInfo copies were used. The GAO page was read through WebFetch before its robots.txt was requested, and that request returned 403. The Stanford Law Review PDF host asks for a 600-second crawl delay; its robots.txt and one PDF were fetched back to back, which did not honour the delay. No further requests were made there.
- Downloads: about 200 MB of decision data, plus statistical packages.
