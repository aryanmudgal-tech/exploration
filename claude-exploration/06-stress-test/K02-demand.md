# K02 stress test: would anyone actually use it?

Checked on 2026-12-21. **VERIFIED** means I opened the source today and give its address. **INFERENCE** means I reasoned from verified facts. **SPECULATION** means a guess. Unless a line says otherwise, I opened the page or file myself.

## The claim

"At least one named professional or organization would actually use this within 90 days of release: an open, downloadable, structured dataset of what final PREA audit reports for U.S. prisons, jails and juvenile facilities state (standards exceeded, met and not met, corrective action, allegation tables), across states."

The rule I was given: the claim stands only if public evidence shows that a named organization has done this work by hand, asked for it, or has a dated reason to need it. Working on the subject is not enough.

## Verdict

**Not refuted, with low confidence: two named organizations have already done a smaller version of this work themselves, but nobody has asked for the dataset, and use within 90 days is my inference.**

- **What passes the rule.** The Prison Policy Initiative compiled audit results across states in 2017. Kids Over Profits collects and parses the same counts today, for Florida youth facilities.
- **What does not pass.** I found no request from anyone, and no deadline that this dataset would serve. I found no user for the jail records or for the allegation tables as data.
- **The strongest case against my verdict.** The cross-state example is nine years old, and I found no repeat of it. The current example covers one state and three counts. A reader who wants an example that is both recent and cross-state should treat the claim as unproven.
- **My own odds (SPECULATION).** About even that one of the users named below uses some part within 90 days, if the author sends it to them in a form they already work with. About one in six if it is only published.

## What I found

### 1. Who used PREA audits, and how (all VERIFIED)

| Who and when | What they took from the audits | Scale | Meaning for the claim |
|---|---|---|---|
| [Prison Policy Initiative](https://www.prisonpolicy.org/blog/2017/11/08/transgender/), 2017-11-08 | Whether each state facility passed its latest audit. It says: "We reviewed the most recent available PREA audit report for each facility." | Over 500 audits in 21 states by its own account. Its table adds up to 573 passes in 576 audits, for the 19 states with a count (my addition). | For. This is the cross-state version, done once. |
| [Kids Over Profits](https://kidsoverprofits.org/open-data/), September to November 2026 | Audit date, facility name, and the numbers of standards exceeded, met and not met, read by script | 272 different audits, all from Florida's youth-justice list (my count from its [read API](https://kidsoverprofits.org/wp-content/themes/child/api/inspections-read.php?state=FL&lite=1)) | For. The work is current and the fields are the same. It covers one state. |
| [Preprint on immigration detention](https://doi.org/10.21203/rs.3.rs-11651196/v1), 2026-11-25 (figures from its abstract in the Europe PMC API) | Standards unmet before and after corrective action | 230 audits of 118 facilities | For the method only. These audits follow separate Homeland Security rules and would not be in this dataset. |
| [InvestigateWest](https://www.investigatewest.org/idahos-efforts-to-confront-prison-sexual-abuse-hampered-by-trump-cuts/), 2025-12-18 | Results and auditors' notes | The latest audits of Idaho's three women's prisons | Neutral. Three reports read for detail. |
| [ProPublica and The Marshall Project](https://www.propublica.org/article/federal-womens-prison-sexual-abuse-reform-dublin-bop), 2026-11-17 | Audit results | Two named federal facilities. Their own case dataset came from court records and interviews. | Neutral |
| [The Intercept and LOOKOUT](https://theintercept.com/2026/09/29/ice-private-prison-mtc-marana-sexual-abuse-arizona/), 2026-09-29 | The statement on allegations and the count of standards met | One prison | Neutral |
| [WyoFile on a lawsuit filing](https://wyofile.com/new-filings-in-wyoming-womens-prison-sexual-assault-lawsuit-point-to-secluded-off-camera-locations/), 2025-12-11 | Passages about cameras and one investigation | Two audits of one prison | Neutral |
| [GAO](https://files.gao.gov/reports/GAO-26-107343/index.html), 2026-05-05 | Audit reports, among other documents | Four federal facilities it visited | Neutral |

A 2025 undergraduate thesis at the University of Arkansas also used audits as data. I know it only from its [abstract](https://scholarworks.uark.edu/plscuht/43); the site refused the full text.

INFERENCE: reporters, lawyers and government auditors read a few reports for their detail. A table of counts could help them pick a facility, but it would not replace the reading. Only the pooled users in the first three rows needed what this dataset offers.

### 2. The closest current match: Kids Over Profits

It describes itself as a nonprofit that tracks residential programs for minors.

- **For (VERIFIED).** Its [public code](https://github.com/kidsoverprofits/Kids-Over-Profits) reads the three standards counts from Florida's audits (`api/lib-inspection-text-signals.php`). A GitHub code search for the audit template's count line found only this project.
- **For (VERIFIED).** It publishes a [researcher kit](https://kidsoverprofits.org/researcher-kit/) with blank templates, so that outside researchers can send it records, inspection reports included. The commit history dates the kit to 2026-10-26.
- **For (VERIFIED, my own matching).** The national directory's public export lists 847 completed audits of 643 juvenile facilities. Of those facilities, 239 (with 324 audits) have a profile of the same name in the same state on the Kids Over Profits site, and 209 of the 239 are outside Florida. I compared names after removing punctuation and small words. Where both sides gave a city, 219 of 235 agreed.
- **Against (VERIFIED).** Only three of its 5,295 facility profiles link a PREA audit: one each in Florida, Alabama and Colorado. One of the three links the national directory, so contributors know the directory exists. I found no plan to import it.
- INFERENCE: the fit is good, but the missing import is a warning. The reports have been free to take, and the site has not taken them.

### 3. The closest cross-state match: Prison Policy Initiative

- **For (VERIFIED).** The [2017 post](https://www.prisonpolicy.org/blog/2017/11/08/transgender/) ends with open research questions. One asks how audit compliance relates to policy and to actual practice.
- **For (VERIFIED).** It does reuse open data from small independent projects. Its [analysis of about 66,000 federal medical grievances](https://www.prisonpolicy.org/blog/2026/03/24/federal_grievance_system/) (2026-03-24) rests on a dataset released by the Data Liberation Project, and it is on the group's [list of its most important work of 2026](https://www.prisonpolicy.org/blog/2026/12/17/best_of_2026/).
- **Against (VERIFIED).** Its [data wishlist](https://www.prisonpolicy.org/blog/2024/12/19/data-wishlist/) of 2024-12-19 names 22 gaps, and none concerns PREA audits. A search of its blog for "PREA audit" returns only the 2017 post.

### 4. Did anyone ask for it? No (VERIFIED for each item)

- A [letter from four members of Congress](https://krishnamoorthi.house.gov/sites/evo-subsites/krishnamoorthi.house.gov/files/evo-media-document/prea-letter.pdf) (2026-03-31) asks three questions about the December 2025 memo to auditors. It does not ask for audit data.
- The [proposed PREA rule](https://www.federalregister.gov/documents/full_text/text/2026/12/03/2026-24581.txt) (2026-12-03) neither uses nor requests audit data. A search of its docket for "audit" returns 7 comments. I read all 7, and none asks for such data.
- The [GAO report](https://files.gao.gov/reports/GAO-26-107343/index.html) makes seven recommendations. The two about data concern the Bureau of Prisons' own facility-level data on allegations, not audit results.
- Searches of NIH and NSF awards for the Act's name return no projects. The Grants.gov notices I read fund compliance work and the federal resource center.
- The [Justice Department inspector general's list of ongoing work](https://oig.justice.gov/ongoing-work) has no PREA project. The Data Liberation Project's [list of records requests](https://www.data-liberation-project.org/requests/) has none either.
- Public-records request sites, which I saw only through search results, showed requests about single facilities and none for audits in bulk.

The nearest thing to a request came from inside the government. On 2026-05-20 the Office of Justice Programs [sought information from possible contractors](https://www.highergov.com/contract-opportunity/prison-rape-elimination-act-prea-audit-function-prea-services-r-cdf8e/) for running the audit function, including analysis of audit data for patterns (VERIFIED, but only in an aggregator's summary of the notice). INFERENCE: the need for analysis is real there, but the department already holds the data.

### 5. Signs that point the other way

- **Official users already have the data (VERIFIED).** GAO reports that the Justice Department's PREA Management Office reviewed over 1,000 audit reports, with findings sent in a February 2024 memo.
- **The headline counts hardly vary (VERIFIED).** In the Kids Over Profits data, 246 of the 272 audits have a readable "not met" count, and it is zero in all 246. In the 2017 table, 3 of 576 audits failed. This project's [own sample](../05-validation/K02-prea-audit-corpus/README.md) found zero unmet standards in 226 of 231 final reports, while 44 of 232 followed a corrective-action period.
- INFERENCE: corrective action is the field that carries information. I found nobody who extracts it from these audits, and nobody who asks for it.
- **People who needed a national figure used a simpler one (VERIFIED).** The [complaint in Poe v. U.S. Department of Justice](https://www.lowenstein.com/media/h2an4qga/poe-v-doj-complaint-5626.pdf) (2026-05-06) counts the states that certify full compliance, citing a Brennan Center report. It does not use audit results.
- **The allegation tables may be incomplete.** The Intercept and LOOKOUT report that one audit stated no allegations although other records they obtained showed some. That is their account, and I did not check it. INFERENCE: the tables show what a report states, not what happened, which limits their use as counts.

### 6. Base rate: what happened to comparable releases

| Release | Released by | First professional reuse I could document | Time to reuse |
|---|---|---|---|
| [Animal-welfare inspection reports](https://github.com/data-liberation-project/aphis-inspection-reports), parsed from PDFs, 2023-02-20 | Data Liberation Project, started by one independent journalist with volunteers, working with Big Local News | Two El Paso television stations, 2023-04-03, listed in the project's README | 42 days |
| [Federal inmate complaints](https://www.data-liberation-project.org/datasets/federal-inmate-complaints/), 2024-07-09 | The same project | The Prison Policy Initiative analysis of 2026-03-24 | 623 days |
| [ICE Detention Reports](https://austinkocher.substack.com/p/new-tool-detentionreportscom-provides), 2025-07-28 | A small private research firm, announced in an established researcher's newsletter | [Its makers reported](https://austinkocher.substack.com/p/detention-reports-updated-new-data) use by The Guardian and HuffPost on 2025-08-02 | 5 days |
| A tracker of warehouse purchases and a map of local agreements with ICE | A volunteer group, and one technology adviser | Recommended to reporters, with cautions, in a [Poynter article](https://www.poynter.org/reporting-editing/2026/immigration-data-tools-transparency-journalists-ice-enforcement/) of 2026-04-29 | Not measured |
| Two single-person prison datasets on GitHub, 2022 and 2025 (search "prison data scraper", created since 2020) | Individuals | None found. They have 4 stars and 0 stars, and no forks. | None |

This is not a measured rate. Successes are easier to find, because they list their own reuse.

INFERENCE on what separated them: the quick successes were updated often, covered a subject already in the news, and had someone with an audience to announce them. The Data Liberation Project says on its [about page](https://www.data-liberation-project.org/about/) that it takes its data to newsrooms instead of waiting to be found. The Poynter article tells reporters to check who runs a site, who pays for it and how it works before relying on it. K02 as planned has the methods page. It has no regular updates and no announcer, so 623 days is a more likely guide than 5.

### 7. Timing, January to June 2027

INFERENCE: ten weeks of work from early January gives a release in mid-March 2027 and a 90-day window that ends in mid-June.

| Date | Event (VERIFIED) | Does it create a need for this dataset? |
|---|---|---|
| 2027-01-04 | Comments close on the proposed rule | No. This falls before any release. |
| 2027-01-08 | Comments close on the department's [paperwork notice](https://www.federalregister.gov/documents/full_text/text/2026/11/09/2026-22816.txt) for audits | No |
| From 2027-01-11 | Idaho's [2027 legislative session](https://legislature.idaho.gov/sessioninfo/2027/). The legislature's evaluation office plans to report during it on staff sexual misconduct in women's prisons, and is now [in fieldwork](https://legislature.idaho.gov/ope/). The [request letter](https://legislature.idaho.gov/wp-content/uploads/OPE/Requests/2602%20PREA.pdf) asks how PREA auditors are chosen, whether the process is independent and rigorous, and how Idaho compares with other states. | Partly. This is the only dated need I found. The office's [scope sheet](https://legislature.idaho.gov/wp-content/uploads/OPE/Requests/2602%20Scope.pdf) does not mention audit data, and the report may be finished before a March release. |
| 2027-03-31 | The federal agreement that funds the operator of the national directory ends (USAspending, award 15PBJA23GK02262PREA) | No user follows from this, but the source of the reports may change. |
| No date found | Poe v. U.S. Department of Justice. The [litigation clearinghouse](https://clearinghouse.net/case/48137/) says the government had not answered as of June 2026. | No |

### 8. The three most plausible first users

| User and role | What they would use | Evidence that they do this kind of work | What speaks against it |
|---|---|---|---|
| **Kids Over Profits**, whoever edits its state inspection pages | One file per state in its published inspection template: facility, audit date, report link and text, and the standards counts for juvenile facilities | Sections 1 and 2 | It has not imported the free directory. |
| **Prison Policy Initiative**, research staff | One table by state: audits, facilities, any standard not met, and corrective action first. It would update the 2017 figures. | Sections 1 and 3 | Its wishlist leaves PREA audits out, and it has not repeated the count. |
| **The authors of the immigration-detention preprint**, health researchers | Standard-by-standard results before and after corrective action, to test their finding on prisons and jails | Section 1 | Their subject is immigration detention, and a new study would take longer than 90 days. |

The Idaho evaluation office comes next, for the reasons in section 7. That any of these four would want the dataset is INFERENCE. I contacted nobody.

## The version of the claim I would sign today

As of 2026-12-21, two named organizations have done a smaller version of this extraction themselves: the Prison Policy Initiative once, in 2017 (pass or fail for 576 prison audits in 19 states), and Kids Over Profits in autumn 2026 (dates and standards counts from 272 Florida youth-facility audits). It is plausible, but not shown, that one of them would use part of a cross-state dataset within 90 days if the author sends it to them in a form they already use. Nobody was found asking for it, and no user was found for the jail records or the allegation tables. The met and not-met counts alone say little, because nearly every final report shows none unmet.

## What would change this verdict

**Toward firm support**
- Either organization says in writing that it would load or cite the data.
- Kids Over Profits adds a second state's PREA audits on its own.
- A filed comment, a hearing statement or the Idaho report counts audits across facilities, or asks for such counts.
- A news story or paper extracts more than about 20 prison, jail or juvenile audits by hand and says so.

**Toward refuted**
- Both organizations decline, or do not answer a direct question within about three weeks.
- The Justice Department or its next contractor publishes audit findings as data.
- Kids Over Profits drops its PREA section.

The cheapest test is to prepare one more state's juvenile audits in the Kids Over Profits template (20 to 30 reports), offer them, and wait for the answer before building the rest.

## What I searched (all on 2026-12-21)

| Channel | Query or action | Looked at | Result |
|---|---|---|---|
| WebSearch 1 | "PREA audits" reviewed by reporters or researchers, dozens of reports, 2025 2026 | 20 links | No bulk review |
| WebSearch 2, four records-request sites | PREA audit reports, public records request, data | 10 links | Single-facility requests |
| WebSearch 3 | Congressional letter on the December 2025 memo | 14 links | The letter in section 4 |
| WebSearch 4 (extended) | State auditors or evaluators reviewing PREA audits, 2026 2027 | 9 links | Only individual audit reports |
| WebSearch 5 | Reuse of "50-a.org" or "detentionreports.com" | 18 links | Third row of section 6. Nothing on 50-a.org, so I left it out. |
| WebSearch 6 | Poe v. Department of Justice, ruling or hearing | 18 links | Case open, no date |
| WebSearch 7 | "PREA audits" reviewed, youth facilities or jails, statewide, 2025 2026 | 18 links | Only individual audit reports |
| Firecrawl 1 | "PREA audits" with "we reviewed", "an analysis of" or "compiled" | 6 results | Vendors and the preprint |
| Firecrawl 2 | Reuse of the federal inmate complaints data | 6 results | The 2026-03-24 analysis |
| GitHub, 10 searches | PREA terms, the audit template's count line, prison and jail datasets | Up to 50 each | Only Kids Over Profits parses these audits |
| OpenAlex, 9 full-text queries | "PREA audit" and related phrases since 2020 | 23 works for the main phrase | One preprint and one thesis use audits as data |
| Europe PMC, about 20 queries | PREA audits, and mentions of comparable datasets | Up to 6 each | One work on PREA audits: the preprint |
| Crossref, arXiv, DOAJ, OSF, Zenodo, Dataverse, DataCite, Hugging Face | PREA or prison terms | Up to 40 each | No dataset built from these audits |
| Hacker News, 9 queries | PREA audits and comparable datasets | Up to 10 each | Nothing relevant |
| GDELT news | "PREA audit" and "PREA audits" since 2025 | 45 stories in four answered queries | Single audits, or the December 2025 memo |
| Regulations.gov, docket DOJ-OAG-2026-0232 | "audit" | 7 of 7 comments read | No request for audit data |
| Grants.gov, NIH RePORTER, NSF, USAspending | "Prison Rape Elimination Act" or "PREA" | 30 notices, 0, 0, about 20 awards | Compliance grants and audit contracts |
| Pages of the organizations cited above, and the national directory's export | Read directly | About 40 pages, 4,051 directory rows | As cited |

## Access limitations

- CourtListener's API required an account (401), and GovInfo's shared free limit was used up. Court filings, opinions and hearing records that cite several audits are therefore mostly unchecked.
- GDELT refused most requests as too frequent, so news from the second half of 2026 is only partly covered. OpenAlex's free daily limit also ran out.
- These refused my request: GLAD Law, the ACM Digital Library, the University of Arkansas thesis file, MIT's repository, the Idaho newspaper site dnews.com and the Semantic Scholar API.
- MuckRock and DocumentCloud were seen only through search results. The contractor notice was read on an aggregator, not on SAM.gov.
- The robots files of The Intercept, Research Square and the Southern Poverty Law Center disallow Anthropic's crawlers by name. I had already fetched one page or file from each before I read that rule. I made no further requests to them. The preprint figures above come from the Europe PMC API, and the Law Center file was not relevant and is not used.
