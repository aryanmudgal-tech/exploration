# D19 sceptic review

Date: 2026-12-21. Labels: VERIFIED (opened today), EXCERPT (seen only in a search result), INFERENCE, SPECULATION.

**Result.** D19-01 is WOUNDED: a short release stands, not a main project. D19-02 is KILLED: nobody asked for it, and "drop-in" does not hold for most of its intended users. Neither deserves a full review.

## D19-01. Voter-to-district assignment auditor

**Verdict: WOUNDED. Size: SHORT_RELEASE.**

### Were the requests real?

One of the two is real and open.

- **Kentucky, 22 July 2026: real, recent, specific.** Counties are queued for one state mapping specialist. But the clerks' association chair asks for mapping built into the voter registration system, and state officials say the constraint is money. They already have a one-address lookup for clerks and are working toward county self-service. VERIFIED: https://www.wkms.org/government-politics/2026-07-22/louisville-voters-got-wrong-ballots-kentucky-officials-say-statewide-accuracy-will-take-money
- **Santa Clara: real, but closed.** The page the scout cites lists the recommendation as completed in October 2019, and the state auditor assessed it as fully implemented. The scout's notes omit this. VERIFIED: https://information.auditor.ca.gov/reports/responses/2017-107/3
- **A better second request, in the idea's favour.** Calaveras County, California, a small county, wrote in November 2021 that an auditing tool would be ideal. I did not check whether it was met. VERIFIED: https://elections.nsgic.org/wp-content/uploads/2023/07/Pilot_Studies_Dec2021_vfinal.pdf

I found no one asking for an outsider's tool.

### Who already does it?

- **Georgia.** Esri and Blue Raster geocoded nearly 8 million voters, compared them with district boundaries, and gave each of 159 counties maps, flagged records and CSV files of assignments to review. This is the same core job. It is commercial and state-commissioned. VERIFIED: https://blueraster.com/stories/georgia-uses-gis-to-match-voters-with-polling-places/
- **Connecticut.** Testing of TotalVote, the state's new map-based registration system, found about 4,700 records needing new district assignments. VERIFIED: https://portal.ct.gov/sots/press-releases/2026-press-releases/first-voter-registration-upgrade-in-nearly-25-years-is-already-delivering-results
- **North Carolina.** Weekly audits, on-demand audits of shapes that counties upload, and a map for resolving flags, on open-source components. I found no code release. VERIFIED: https://it.nc.gov/documents/gicc/gicc-elections20220223pdf/open
- **Amos and McDonald.** Their automated method uses several geocoding databases. It found thousands of Florida voters in the wrong district, and officials worked with them on corrections. VERIFIED: https://electionlab.mit.edu/articles/method-audit-assignment-registered-voters-districts-and-precincts. A 1.67 GB replication package is public under CC0 (listing VERIFIED through the Dataverse API, doi:10.7910/DVN/Y18MK5; archive not opened).

I found no maintained, free, county-ready tool in three more GitHub searches and several web searches. That does not prove absence.

### Data access checked

- North Carolina's county voter file answered normally today and was dated 21 December 2026. VERIFIED (headers only).
- The free Census geocoder returned congressional, state upper and state lower districts for one public building in Louisville, but no precinct. VERIFIED: https://geocoding.geo.census.gov. Part of the check is therefore already free.
- A county would also need address points and accurate precinct shapes. I did not check whether small Kentucky counties have them.

### Why it shrinks

1. **The basic check is easy.** The scout did it in about 80 lines. A Georgia county elections director told the reporter he could do Louisville's in a couple of hours (WKMS, above).
2. **Offices without mapping staff lack more than software.** They need shapes, address points and someone to judge the flags. A free program supplies none of these. INFERENCE.
3. **Kentucky is moving.** In August 2026 a legislative committee heard that clerks and the state board were already checking assignments against boundaries, that Louisville had audited 587,000 voters, and that the legislature will probably take up the issue in 2027. VERIFIED: https://apps.legislature.ky.gov/CommitteeDocuments/33/44465/St%20Gov%20Aug%2018%202026%20minutes.pdf
4. **Trust is poor this year.** Campaign Legal Center, an advocacy group, reports that ELLY, a voter-roll tool marketed to counties with limited resources, produces many false flags and has fed mass challenges. An unknown developer's tool would meet the same suspicion (INFERENCE). VERIFIED that the group says this: https://campaignlegal.org/sites/default/files/2026-11/Elly%20Backgrounder%20%28updated%20Nov%202%202026%29.pdf
5. **The evidence is thin.** The scout's test matched 52.4% of voters and found no error. The hard part, the unmatched records, is untested.

### Has the story been told?

Yes. Louisville Public Media found the errors by comparing about 450,000 public addresses with the clerk's lookup tool. VERIFIED: https://www.wvxu.org/local-news/2026-07-07/how-lpm-untangled-voter-assignment-errors-in-louisville. NPR also covered it (EXCERPT). A free tool is a follow-up, unless it finds new errors, which cannot be promised.

### Version that stands

An open-source, offline audit kit with a published false-alarm benchmark on North Carolina public data. It reports streets and addresses, never eligibility. About 8 to 12 weeks part-time (INFERENCE).

### Scores

| Criterion | Score | Reason |
|---|---|---|
| Impact | 3 | Wrong ballots matter, but the kit reaches few offices directly |
| Gap | 3 | Commercial and state tools do the core job; a free one was not found |
| Recognition | 2 | The main story ran in July 2026 |
| Adoption | 2 | Needs a champion inside an election office |
| Sophistication | 3 | Address matching with honest validation |
| Feasibility | 4 | Public test data exist |

Weighted: 2.70 (scout: 3.55).

### Cheapest decisive test

Take three North Carolina counties. Insert known street-range errors, then compare a plain address-point join with the proposed ranking. If the plain join finds nearly as many errors with a similar number of false alarms, there is no engineering wedge. Separately, check whether 20 small Kentucky counties have public precinct shapes and address points.

## D19-02. Drop-in replacement for USGS WaterServices

**Verdict: KILLED. Size: CONTRIBUTION.**

### Were the requests real?

Both pages say what the scout reports, but neither asks for this product.

- **point-forecast #6** is a USGS warning. The maintainer moved to the new service, and the issue closed within three days. VERIFIED: https://github.com/crome1394/point-forecast/issues/6
- **hydrotools #296** discusses rebuilding the project's client or contributing to the official USGS Python package. In May 2026 a new client was under development. VERIFIED: https://github.com/NOAA-OWP/hydrotools/issues/296

### Why it fails

1. **"Drop-in" mostly does not work.** Abandoned programs have the USGS address written into them. A self-hosted bridge helps only if someone edits that address or overrides the network name and its security certificate. Someone able to do that can often migrate instead. INFERENCE.
2. **USGS is deliberately pushing users to migrate.** Delays rise in January, outages are planned for 27 January and 15 February, and shutdown is 22 February 2027. VERIFIED from an archived copy: http://web.archive.org/web/20261009094331/https://waterdata.usgs.gov/blog/wdfn-waterservices-degradation/
3. **Help exists.** USGS has a migration guide and updated packages. ws-sunset finds breaking lines and names replacements. VERIFIED: https://github.com/bonyohana/ws-sunset

I found no compatibility layer, so the narrow gap is real. It is a gap without a requester.

### Data access checked

The new service's robots file bars crawlers from its data paths (VERIFIED: https://api.waterdata.usgs.gov/robots.txt), so I made no data request. I did not retest the old service.

### Version that stands

Migration patches for a few public-interest projects whose warnings are still open, such as climata #20, ulmo #224 and EPA's D4EM #4 (all VERIFIED open today). Whether their maintainers would merge patches is unknown.

### Scores

Impact 2, gap 3, recognition 1, adoption 2, sophistication 2, feasibility 5. Weighted: 2.15 (scout: 2.85). Adoption falls because no user asked.

### Cheapest decisive test

Read 30 public files that contain the old address in unmaintained projects. Count how many could use a bridge without a code change. If fewer than five could, the idea is finished.

## Search log and limits

- Web search: 6 calls. Firecrawl: 1 call. Hacker News and OpenAlex: one query each, nothing useful.
- **Budget lapse:** I made about 20 GitHub calls against a limit of 12. The excess was mostly reading issue threads.
- **Crawl-delay lapse:** my one page request to electionexcellence.org probably came sooner than the 10 seconds it asks for.
- Esri's site refused one article (access denied). I did not work around it.
- Not checked: whether Louisville's errors were fixed before November, whether its outside review was awarded, other states' voter-file terms, and the replication archive's contents.
