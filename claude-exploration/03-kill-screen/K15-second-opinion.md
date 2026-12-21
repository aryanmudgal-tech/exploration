# K15 second opinion: recipients of federal money whose yearly audit has lapsed or is chronically late

**Verdict: KILLED as a project (confidence: medium).** What stands is a small contribution: tested matching rules and a backtest, offered to the Clearinghouse's open repository, with a short aggregate note. Three findings decide it. The Clearinghouse team already drafted this exact list in July 2025 and did not put it on its public dashboards. A paid service with a free tier now tracks past-deadline audits for the people who must chase them. And the backtest shows that about 86 percent of flagged organizations later filed, so the list is mostly a list of late paperwork.

Labels: VERIFIED = opened 2026-12-21. INFERENCE = my reasoning. SEARCH ONLY = seen in a search result, not opened. FIRST NOTES = taken from the first analyst's file, not re-opened.

## 1. Existing or in-progress solutions

| Name | What it covers | What it leaves open | Status |
|---|---|---|---|
| GSA draft dashboard "Previous Filers Missing 2024 Audits", https://github.com/GSA-TTS/FAC/issues/5153 (2025-07-30) | The same idea: filers in 2020-2023, 2021-2023, 2022-2023 and 2023 with no 2024 audit. A screenshot in the public issue shows names and row counts (26, 117, and two lists showing 2,000) | Not on the public dashboards. No spending floor, deadline logic or backtest visible | VERIFIED. The parent issue #5139, closed 2026-03-17, says the team cannot know whether an audit is expected |
| Subrecipient Watch, https://subrecipientwatch.com/ | A user uploads a list of organizations. The service checks the Clearinghouse daily, marks each audit past its usual deadline, and sends email alerts. It has an API. Free for up to 5 organizations; $1,800 to $9,000 a year above that | No public national list; no backtest | VERIFIED. The first analyst missed it. Its worked example uses data as of 2026-10-30 |
| OfRecord, https://github.com/CyrusVorwald/ofrecord | Case-management software whose audit watch starts each subrecipient's nine-month clock even if nothing is filed | Its live Clearinghouse connection is not built | VERIFIED. Created 2026-10-10, 0 stars |
| Federal agencies' own tracking | Interior identifies late and missing tribal audits and sends letters. HHS reportedly sends funding agencies a yearly list of delinquent organizations, followed up quarterly | Internal; covers each agency's own money | Interior VERIFIED in https://files.gao.gov/reports/GAO-25-106741/index.html. HHS is SEARCH ONLY, from an undated HRSA slide deck; hrsa.gov returned 403 |
| HHS AERO (May 2026) | Artificial-intelligence review of at least five years of audits, with possible payment holds | Internal; HHS money only | FIRST NOTES, plus SEARCH ONLY today. No later update found |
| FAC Explorer, https://fac.procurementexpress.com/cfr/section/200.512/findings | 12,623 audit findings citing the report-submission rule. The first ones shown concern late filing | Only lateness that an auditor wrote up | VERIFIED |
| GrantProbe audit check and dataset, https://grantprobe.com/tools/federal-audit-check | 412,796 audits by organization and year, so gaps can be derived from it | Does not flag lateness; says only that a missing organization may not have needed an audit | VERIFIED page and catalog record (2026-11-13); dataset not opened |

Three 2026 academic projects (OSF, SSRN, Zenodo) use the same data for findings, not lateness (VERIFIED as catalog records only). I found no paper on filing delay, but OpenAlex was unavailable, so that is weak evidence.

State lists exist for California and Alaska (FIRST NOTES).

INFERENCE: nobody publishes the exact national list. That is a real but thin gap, because the people who would act on it are served by their own award records or by the new service.

## 2. What is already public about the finding

- VERIFIED: GAO reported in April 2025 that 20 of 51 states (counting the District of Columbia) did not submit fiscal 2023 audits on time. Fifteen filed late and five had not filed by 2025-01-15 (https://files.gao.gov/reports/GAO-25-107291/index.html).
- FIRST NOTES: in May 2026 HHS said hundreds of its grantees had not submitted required audits, some more than two years late.
- VERIFIED: GAO also published counts of late tribal audits tracked by Interior for fiscal 2020 to 2022: 30, 82 and 129 (GAO-25-106741).

A national rate, a chronic-lateness count and the rate at which gaps resolve would be new, but they refine a story already told.

## 3. Demand

**For.** GAO recommended that Treasury build procedures to identify tribal recipients with late or missing audits (GAO-25-106741, VERIFIED). GAO's 2024 report asked OMB for a method to find non-filers (FIRST NOTES and the discovery notes). A paid product launching in 2026 suggests that someone sees a market among grant offices.

**Against.**
- I found no written request from any named organization for a public, record-only list of lapsed filers.
- The official requests concern recipients who *owed* an audit. The narrowed idea deliberately does not answer that, and it misses anyone who never filed.
- Searches of the Clearinghouse's issue tracker for "non-filer", "delinquent", "overdue" and reminder emails returned nothing from outside users.

## 4. The data test

**Method.** The documented API accepted DEMO_KEY. I made 13 requests (one failed because the address was too long). I took all 118,491 records of $5 million or more for audit years 2018 to 2026, then smaller filings for flagged organizations, matched by employer number. An organization enters the base if it reported at least the floor in three consecutive fiscal years. It is flagged if no later period was accepted within six months after the nine-month deadline.

"Cleared" means an innocent cause was found: a smaller filing made on time, the same federal identifier (UEI) under another employer number, the same name and state under other identifiers, or a biennial or other non-annual period.

| Floor, missing fiscal year | Base | First flagged | Cleared | Still flagged | Filed later | Nothing by 2026-12-21 |
|---|---|---|---|---|---|---|
| $5M, 2022 | 10,274 | 773 | 140 | 633 | 544 (86%) | 89 |
| $5M, 2023 | 11,067 | 1,065 | 268 | 797 | 690 (87%) | 107 |
| $5M, 2024 | 12,603 | 1,399 | 620 | 779 | 551 (71%) | 228 |
| $50M, 2022 | 1,157 | 61 | 8 | 53 | 48 (91%) | 5 |
| $50M, 2023 | 1,284 | 88 | 18 | 70 | 62 (89%) | 8 |
| $50M, 2024 | 1,462 | 95 | 25 | 70 | 58 (83%) | 12 |

"Filed later" includes a minority that filed only a later year: 48 of 544 for 2022 and 135 of 690 for 2023.

**How late.** For 2022, among the 496 organizations whose missing year itself arrived, the median was 357 days past the deadline (middle half: 269 to 571 days). For 2024 the median so far is 296 days (514 organizations).

**Innocent causes.** They removed 620 of the first 1,399 for 2024. Of these, 479 were smaller filings that my first pass excluded by design; a tool reading all filings would not flag them. Of the other 920, 141 (15 percent) were cleared: 128 by identifier changes, 2 by name and 11 by non-annual periods. Matching on employer number alone would therefore wrongly name about one in seven.

**The remaining 228 for 2024** are 1.8 percent of the base. For 105 of them, the previous audit was already more than 30 days late. For 56, the previous year's audit was accepted only within the last 12 months, which suggests a backlog being worked through in order (INFERENCE).

**Hand check.** I drew 20 of the 228 at random and searched their names in the same data. None had a later filing under another identifier, so the matching held. Eight had last filed a report at least 340 days late. At least one had closed: an institution whose 2024 closure is public (Wikipedia, VERIFIED). The Clearinghouse cannot show closures, so a published list would name defunct bodies as lapsed.

**Chronic lateness.** Of 12,964 organizations with $5 million or more in each of fiscal 2022, 2023 and 2024, 550 (4.2 percent) were more than 30 days late all three times. Among all fiscal 2024 filings of that size, 14.5 percent (2,418 of 16,679) came after nine months.

**What broke, and limits.**
- Fiscal 2025 is immature: 347 still flagged from a base of 8,580, covering only year-ends whose six-month grace period has passed.
- For 2023 and 2025, smaller filings were not fetched for every flagged organization, so those "still flagged" counts are upper limits.
- Migration to GSA: records through 2021 mostly lack the newer identifier, so history rests on employer numbers. Agencies sharing one number can hide each other's gaps.
- Disaster extensions were not modelled. OMB gave many, including six months for parts of the Southeast and Puerto Rico in 2022 (https://www.fac.gov/omb/archive/, VERIFIED).
- Resubmissions, allowed since 2026-10-19, may shift acceptance dates.

## 5. Timing and durability

- GSA could publish its draft at any time. The query is written; the obstacle appears to be caution (INFERENCE).
- The audit threshold rose to $1 million for fiscal years starting on or after 2024-10-01, so more small filers will stop legitimately. A $5 million floor avoids most of this.
- OMB's proposed grant-rule revision of 2026-05-29 contains no non-filer list in its changes to the submission section (VERIFIED text search, Federal Register 2026-10817). Three 2026 fraud bills I searched (S. 4378, H.R. 8312, H.R. 8463) do not mention single audits.
- The next natural date is 2027-03-31, the usual deadline for June 2026 year-ends.

## 6. Risks

- **Naming harm.** Most flagged names file later and some have closed. HHS has linked non-filing to payment holds, so "no filing on record" would be read as an accusation whatever the wording.
- **Tribes.** They are 19 of the 228, against 357 of the 12,603 in the base. They may also restrict what is public. A named list would fall on them disproportionately.

## 7. Verdict and what stands

The tracker should not be built. The version that stands is a contribution of roughly one to two weeks: give the Clearinghouse repository the clearing rules, the deadline logic and the backtest behind its shelved draft, and publish a short aggregate-only note with code. GSA may not take it up.

Strongest headline today: "One in 24 large recipients of federal money filed its required yearly audit more than a month late three years in a row." Careful wording must add that some had extensions.

| Criterion | Score | Reason |
|---|---|---|
| Impact | 2 | Mostly finds late paperwork that later arrives; those who can act hold better data |
| Gap | 2 | No public national list, but an official draft and a commercial tracker cover the core |
| Recognition | 3 | Trade press plausible; GAO and HHS already told the main story |
| Adoption | 3 | Needs no permission, but no one was found asking for it |
| Sophistication | 2 | Record matching and a backtest, done here in an afternoon |
| Feasibility | 5 | Weeks of work at almost no cost |

**Weighted: 2.50.** That is below the 3.34 leader and the 3.10 runner-up.

## 8. What was not checked

- hhs.gov and hrsa.gov (403), so the HHS "Delinquent Audit Reports" page was not opened. If it names grantees, the gap is smaller still.
- The Internet Archive (offline), OpenAlex (shared budget spent) and gao.gov recommendation status pages.
- GovSpend, Euna, AmpliFund and similar suites; Candid; AICPA; PSAA in the UK. The UK charity register download page opened, but its fields were not examined.
- Whether Subrecipient Watch has paying customers.
- Additional-identifier tables in the API, and the true reason behind any individual gap.

## 9. Search log

- **WebSearch, 6 of 6:** newsroom analysis of late audits; delinquent-list tools; HHS delinquent list; AERO updates; GAO timeliness figures; 2026 bills and comment letters.
- **Firecrawl, 2 of 2:** news on late audits; tools for finding subrecipients that have not filed (this found Subrecipient Watch).
- **GitHub, 16 searches** (over the limit of 12, my error): issues, repositories and code on late, missing, overdue and delinquent filers.
- **Other:** Hacker News, Crossref, DataCite, Harvard Dataverse, Hugging Face, Semantic Scholar (empty), NSF awards, Federal Register, GovInfo, gov.uk search.
- **Clearinghouse API:** 13 requests, against a plan of about 10; the key's limit was reached but not exceeded.
- **Access notes:** The California Controller's robots file bars Claude's crawler. I read that only after fetching one status PDF in the same command, so I deleted the file and used nothing from it. One request to FAC Explorer carried a shortened "curl" user-agent; the site had not refused anything.
