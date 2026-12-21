# D22 sceptic: pairs of official records that should agree

Date: 2026-12-21. Labels: VERIFIED (opened or computed today), EXCERPT (seen only in a search result), INFERENCE, SPECULATION.

**Result.** D22-01 (school restraint, state against federal) is WOUNDED: a short release stands. D22-02 (FCC towers against the FAA obstacle file) is KILLED. Neither is a main project.

## D22-01. School restraint and seclusion: WOUNDED

**Were the requests real?** Yes, but neither asks for this.
- Disability Rights California, 14 August 2023: the 735 of 993 figure and the call to identify underreporting are there. It compares the state data with older state data and mentions past federal zeros. It does not request a same-year federal comparison. VERIFIED: https://www.disabilityrightsca.org/custom-page/restraint-and-seclusion-in-california-schools-findings-and-recommendations-from-the
- GAO-20-345, April 2020: six recommendations, as described. VERIFIED: https://www.lcc.mn.gov/seclusion/11192025/GAO-Restraint-and-Seclusion-Report.pdf
- **What the scout missed.** The Education Department's fiscal 2025 budget document lists recommendations 1 to 4, the rules for zeros and implausible counts, as completed. Recommendation 5, finding why districts misreport, was still in progress. EXCERPT: https://www.ed.gov/sites/ed/files/about/overview/budget/budget25/justifications/bb-seoverview.pdf . Much of the second request has therefore been answered.

**Who already does it?** I found nobody publishing the state-federal comparison. The surrounding ground is more occupied than the scout reported.
- The Alliance Against Seclusion and Restraint launched a free explorer of the 2023-24 federal data by state, district and school, announced 16 September 2026. VERIFIED: https://ocr.endseclusion.org/ and https://endseclusion.org/2026/09/16/new-federal-data-show-more-than-400000-reported-incidents-of-restraint-and-seclusion-in-u-s-schools/ . Its landing page describes federal data only. The scout did not list it. It covers the "open district panel" on the federal side.
- Hearst Newspapers' 2022 series studied the federal data and sought data from all state education departments. EXCERPT: https://datadrivenreporting.medill.northwestern.edu/case-studies/hearstnewspaper . The Hearst sites bar AI readers, so whether it compared the two at district level is unknown. A person should read its methods article first.
- WFYI (Indiana, 2023) reported state counts that did not match school records, and state audits then found the same. VERIFIED: https://www.wfyi.org/education/2023-08-17/seclusion-restraint-indiana-students-audit-confirms-wfyi-investigation

**The headline is weaker than it sounds.** I reran the scout's comparison and measured the 170 districts that show zero in one record only (VERIFIED computation, 2021-22):

| Size of the non-zero side | California | Washington | Wisconsin | All |
|---|---|---|---|---|
| 1 or 2 incidents | 43 | 13 | 19 | 75 |
| 3 to 9 | 22 | 7 | 21 | 50 |
| 10 or more | 23 | 12 | 10 | 45 |

So 125 of 170 (74%) involve fewer than ten incidents. Only 45 of the 530 districts with any incident (8%) show a zero against ten or more. A late correction or one borderline event could explain a one-incident gap (INFERENCE). The defensible finding is about 45 districts in three states, before definitions and corrections are checked.

**An attack that failed.** I expected federal privacy noise to explain small gaps. The 2021-22 manual says random adjustment applies to student counts and that true zeros are protected. The test uses incident counts, so noise is an unlikely cause (INFERENCE). VERIFIED in a university-hosted copy: https://topofire.dbs.umt.edu/public_data/federal_public_datasets/Civil%20Rights%20Data%20Collection/2021-2022/Data%20File%20Users%20Manual%202021-22.pdf

**Data access.**
- Washington files download normally. The 2024-25 file masks the all-student incident total for 87 of 331 districts. The 2023-24 file shows "N < 3" for 23 of 325. VERIFIED: https://ospi.k12.wa.us/student-success/health-safety/school-safety-center/restraint-and-isolation
- The Wisconsin page loads. The one file link I tried returned 404. VERIFIED: https://dpi.wi.gov/sped/topics/seclusion-restraint
- California's file page returned a CAPTCHA to me. I stopped there. The scout had obtained the files earlier.
- Urban Institute's catalogue lists federal incident counts only to 2021-22. VERIFIED: https://educationdata.urban.org/api/v1/api-endpoints/ . The 2023-24 year needs the federal file, whose site bars AI crawlers; a person can download it.
- Masking is growing in the state files just as the federal years become current.

**Size.** SHORT_RELEASE. The comparison took the scout under an hour of machine time. The rest is definitions and careful wording. Extending it to school arrests is untested, and no request for that was cited.

**Has the story been told?** Underreporting has, repeatedly (GAO 2019 and 2020; NPR 2019 and 2024, EXCERPT). The two-answers angle appears untold, but only as a modest finding.

**Version that stands.** A four to six week release for 2021-22 and 2023-24, in states with usable district files. It lists only gaps of ten or more incidents, with a definitions table and stated innocent explanations. The state-side columns could be offered to the existing explorer rather than building a rival.

**Scores.** Impact 3: child safety, but an indirect path. Gap 3: the comparison is missing, while the federal panel, the audits and the main story exist. Recognition 3: state and trade press. Adoption 3: plausible users, but nobody found asking. Sophistication 2: joins and definitions. Feasibility 5. **Weighted 3.00.**

**Cheapest decisive test.** Repeat the comparison on 2023-24 and count districts with zero against ten or more in both years. If fewer than about 20 persist, stop. Read the Hearst methods article first.

## D22-02. FCC towers missing from the FAA obstacle file: KILLED

**Was the request real?** Real, but closed. The pilots' association document of 30 September 2002 says what the scout says. The same file marks the issue CLOSED in 2006, moved to another working group. The 2003 minutes say the FCC database was already being checked. The two example obstacles were added to the file by 2005, and the minutes describe the obstacles raised as under 200 feet. The scout tested only towers over 200 feet, so the test does not address the examples behind the request. The scout reported the age, not the closure. VERIFIED: https://www.faa.gov/air_traffic/flight_info/aeronav/acf/media/RDs/02-02-148_FAA_Approved_Obstacles_Not_in_Public_Obstacle_Data.pdf . No second request exists.

**Who already does it?**
- The FAA's obstacle office itself, by the minutes above.
- CellTowerFinder publishes pages comparing FAA and FCC towers, mainly in the opposite direction. EXCERPT: https://celltowerfinder.com/faa-towers/stats . The site returned a bot challenge, so I did not open it.

**Data.** I reused the scout's downloaded files and made no fresh request for either bulk file. A wider search shows 5 of the 448 towers do have an obstacle within one mile; the scout's search grid was slightly too small. Another check found that 100 of the 448 have an obstacle of nearly the same height within five miles. That is consistent with coordinate errors, but common tower heights would produce some matches by chance. VERIFIED computation.

**Size and story.** The two files agree for more than 99% of towers. No missing tower has been confirmed as standing. There is no story without imagery, and probably a small one with it.

**Version that stands.** None as a project. At most, a short list of imagery-confirmed errors sent to the FAA.

**Scores.** Impact 2, gap 2, recognition 2, adoption 2, sophistication 2, feasibility 5. **Weighted 2.15.**

**Cheapest decisive test.** Look at public aerial imagery for 30 random towers from the 443. If fewer than five are standing, drop it for good.

## Search log

- WebSearch: 7 of 7, one extended. Firecrawl search: 2 of 2. GitHub: 4 repository searches; none described this school comparison.
- OpenAlex returned nothing, possibly a spent daily quota. Crossref returned nothing relevant. One Hacker News query returned nothing useful.
- Federal Register: the August 2025 notice covers the 2025-26 and 2027-28 collections. I did not check whether restraint questions stay: https://www.federalregister.gov/documents/2025/08/07/2025-15038/agency-information-collection-activities-submission-to-the-office-of-management-and-budget-for
- Not opened because robots.txt bars AI readers: Hearst sites, Medill, NPR, The 74, WPR. Not opened because robots.txt returned 403: ed.gov, regulations.gov.
- Not checked: most state newsrooms, paywalled journals, and other states' files.
- To disclose: my one California page request set the user-agent explicitly to curl's own default name and version. It disguised nothing, and I did not retry after the CAPTCHA.
- Downloads: about 37 MB.
