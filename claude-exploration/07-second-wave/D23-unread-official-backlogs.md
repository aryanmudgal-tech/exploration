# D23: Official backlogs of material that nobody can read in full, now readable with open models

Date: 2026-12-21. Two candidates. The first is worth a feasibility week. The second is weaker and is recorded mainly so that nobody has to look for it again.

## How the search was run

The search started from official statements that material was not read, extracted or geolocated, and then asked whether the files can be downloaded, who already does the work, and whether the text is legible. About 25 leads were considered. Most were dropped on one check or on judgement; the table says which. Two were tested on real files or records.

Evidence labels: VERIFIED means opened today. INFERENCE means reasoned from verified facts. SPECULATION is marked as such.

## Candidates

### D23-01. Open, checked record of where U.S. Navy ships were, 1956 to 1970 and partly later, from digitized deck logs

**Problem.** Veterans with cancers and other illnesses linked to Agent Orange can receive benefits without proving exposure individually, if their ship was in a qualifying place on the right dates. Since the PACT Act of 2022 those places include Guam and American Samoa waters (9 January 1962 to 31 July 1980), ships calling at Johnston Atoll, and ships calling at Sattahip, Thailand, as well as waters off Vietnam. The evidence is in handwritten and typed deck logs. The Department of Veterans Affairs (VA) holds an internal "Ship Locator Tool" with coordinates from the logs. I found no public copy.

**Written request or hand work.**

1. VERIFIED: VA's claims manual, M21-1 section VIII.i.1.D.2.b, dated 15 September 2025, says VA is adding more deck-log data to the tool for PACT Act locations. Claims that cannot be verified are to be held, not denied, until the updates are complete. Read at https://claimraven.com/m21-1/VIII.i.1.D, a private site that reproduces the text and says it last checked it on 2026-12-19. I did not open VA's own copy.
2. VERIFIED: the same section says the National Archives deck-log site has "limited functionality" for narrowing a search, and sends hard cases to a research team. An "ANCHORED" result requires staff to look at the log images.
3. VERIFIED: a nonprofit, Military-Veterans Advocacy, takes individual requests and reviews logs for location evidence (page dated 2026-02-24): https://militaryveteransadvocacy.org/deck-log-requests/
4. VERIFIED: four University of Virginia students typed coordinates for 24 ships by hand, called it slow and tedious, and wanted to cover about 700 more ships with machine learning (National Archives, 2019-06-20): https://www.archives.gov/news/articles/students-create-tool-to-help-navy-vietnam-vets
5. VERIFIED: a retired Navy radioman spent four years plotting logs by hand for a law firm's map (Navy Times, 2020-01-07): https://www.navytimes.com/news/pentagon-congress/2020/01/07/new-interactive-map-helps-blue-water-vietnam-veterans-locate-ship-positions/

None of these is a request to an outsider for an open dataset. They show the lack and the hand work.

**A documented quality problem.** VERIFIED: VA's inspector general (report 20-03938-208, 2 September 2021) found the tool had placed an aircraft carrier on land, and gave unlikely results for 14 other veterans in a sample of 120. The vendor may not correct what the log says. The same report estimated that 98 percent of exposure decisions were nevertheless right, so this must not be presented as a failing programme. VA agreed in principle and changed its guidance. https://www.oversight.gov/sites/default/files/oig-reports/VA/VAOIG-20-03938-208.pdf

**Status in December 2026.** The hold instruction still appears in the manual text. I found no announcement that the update is finished, no count of claims on hold, and no named contract (USAspending keyword search returned nothing). INFERENCE: VA could finish at any time, and an outsider would not know.

**Public data and access.**

- VERIFIED: the National Archives Catalog dataset on Amazon's open-data registry includes, for each deck-log image, the ship and month, a file address and machine-read text. Record Group 24, which contains the Navy logs, is 400 files and 79 GB. No key is needed. https://www.archives.gov/developer/national-archives-catalog-dataset
- VERIFIED, and the main obstacle: all eight image addresses I tried from that dataset returned "403 Access Denied". I did not try to get round this. The catalog website's robots.txt disallows all automated access. The documented API needs a key and allows 10,000 queries a month by default; I did not request one, so whether it gives lawful bulk access to images is unknown.
- VERIFIED: the Internet Archive holds a small part: about 6,000 captured file addresses from this series, and at least six ship collections uploaded in February 2025.
- VERIFIED: logs from 1971 on may contain personal information and are reviewed and redacted before release, on request (page last reviewed February 2022): https://www.archives.gov/research/military/logbooks/digitized-logs. In my sample only 10 of 237 ship-months were from 1971 or later. The Johnston Atoll window (1972 to 1977) is therefore mostly out of reach. Scanning stopped at 1978, so the last part of the Guam window is missing too.

**Existing solutions found.**

- VA's Ship Locator Tool: internal, coordinate based.
- Hill & Ponton law firm map: Vietnam zone only, typed by hand; about 1,700 logs plotted by January 2020. https://www.hillandponton.com/blue-water-navy-vietnam-map-with-ship-logs/
- Ship-name lookups by claim companies (Claim Raven, Oakridge Claims): these reformat VA's published list and do not contain tracks.
- VA's public list (July 2019 copy opened): named ships and dates, Vietnam only.
- A 2023 paper on 28,000 Pacific Fleet logbook images from 1941 to 1945, transcribed by volunteers for weather research (630,000 records): a different period, but a method precedent and a second audience. https://doi.org/10.1002/gdj3.222
- GitHub, Hugging Face and Hacker News: no open extraction project found. This was a handful of queries, not an exhaustive search.

**Product and honest size.** Two stages:

1. A port-call and place-name index built from the text already published, giving ship, date, place, the exact quotation and the Archives' record number. This is a release of about 8 to 10 weeks and needs no image access.
2. If images can be obtained lawfully: read the three daily position boxes with a handwriting model, turn them into tracks, use speed limits, port names and neighbouring days to flag errors, and publish error rates from a hand-read sample. This is the main project. It fails without image access.

Every result should link back to the official page, because VA decides on the log and not on an outsider's dataset. Names, service numbers, injuries and disciplinary entries appear in the logs and must be left out.

**First users.** Accredited veterans service officers, claims lawyers, Military-Veterans Advocacy, and marine-climate researchers.

**Headline a journalist could test.** "VA put sick sailors' claims on hold while it reads old ship logs. An engineer has indexed the public ones." INFERENCE: this needs a count of held claims, which I did not find.

**Biggest risk.** Image access. Next: VA already has most of the coordinates and may finish first.

**Small test (run today).** I read 31 partial slices of the 400 files (about 150 MB): 237 ship-months from 1956 to 1978, 18,894 images. The slices were not a random sample.

| Measure | Result |
|---|---|
| Sheets with a printed position box | 7,616 |
| Sheets where the published text yields any valid coordinate | 1,704 (22 percent; many blank boxes are ships in port) |
| Sheets where all three daily positions can be read | 35 |
| Consecutive same-day positions implying more than 35 knots | 53 of 200 |
| Ship-months, 1962 to 1978, whose text clearly shows a Guam port call | 7 of 178 |
| Coordinates near Guam recovered from the same text | 0 |

Two other text matches for Guam were false: a printing-office footer and a misread "April". Three points follow (INFERENCE):

- The published text is far too poor for tracks.
- It is good enough to find port calls.
- Moored ships leave the position boxes blank, so a coordinate-only method can miss port calls. How VA's tool handles this beyond the "ANCHORED" flag is not known.

I also looked at logs from the Internet Archive. On three at-sea sheets of one ship (December 1967) I could read all nine positions by eye at low resolution. Apple's built-in text recognition got roughly 6 of the 18 numbers right. No open vision-language model was tested, so accuracy with one is unknown. A rough extrapolation gives about 10 million images in the public dataset, against VA's figure of 29 million scanned; treat it as an order of magnitude.

**Scores.** Impact 4 (health benefits for ill veterans; the indirect path to a decision and VA's own tool keep it from 5). Gap 3 (VA has the core data internally; the open record is missing). Recognition 4. Adoption 4 (service officers already look for this). Sophistication 4. Feasibility 2 (images refused today). Weighted: 3.65. If images were available, feasibility would be 3 or 4. If VA announced completion, gap would fall to 2.

### D23-02. Locating the federal archive of closed and abandoned mine maps

**Problem.** Unmapped or misplaced old mine workings cause ground collapse and flooding of active mines. The National Mine Map Repository holds the maps, but most catalogue entries are old and many are not placed accurately.

**Written request or hand work.** VERIFIED: the Office of Surface Mining says the repository held over 319,000 images (31 TB) on 10 September 2025, that it continues to work on digitizing, georeferencing and public cloud download, and that images are available on request. https://www.osmre.gov/mmr. This is a statement of unfinished work, not a request for help. A second, foreign example: Britain's Mining Remediation Authority has 120,000 scanned plans that take specialists several hours each; with the Hartree Centre it cut a one-day job to under 12 minutes. https://www.hartree.stfc.ac.uk/wp-content/uploads/2026/07/Unlocking-historical-mine-records-with-automated-image-processing-1.pdf

**Status and public data.** VERIFIED through the agency's public map service (https://geodata.osmre.gov/arcgis/rest/services/NMMR/MineMap_Points/MapServer/0), queried today:

| Records | Count |
|---|---|
| All | 245,246 |
| Marked "LEGACY DATA" rather than "COMPLETE" | 193,441 |
| No location-confidence value | 125,926 |
| Marked low confidence | 17,236 |
| Remarks say coordinates were missing | 10,269 |
| Remarks say a county centre was used | 7,556 |
| Remarks say a state centre was used | 1,818 |

These are records, not mines, and the service holds points, not images.

**Existing solutions found.** Pennsylvania and other coal states run their own mine-map programmes. The federal CriticalMAAS programme and DIGMAPPER (https://arxiv.org/html/2506.16006v1, seen as a search result, not opened) address geologic maps. The British tool is not known to be public. No open tool for U.S. mine maps was found in a brief search.

**Product and honest size.** Software that reads the title block, scale and survey ties, proposes a position with an uncertainty radius, and is tested against high-confidence records. A main project with hard engineering.

**First users.** State abandoned-mine programmes and the repository itself; both would need to agree. **Headline.** "Thousands of federal mine records are pinned to the middle of a county." **Biggest risk.** No lawful bulk source of images was confirmed, and a wrong position could mislead a builder or homeowner.

**Small test.** Records only, as above. No map image was opened, so legibility is untested.

**Scores.** Impact 3, gap 3, recognition 3, adoption 2, sophistication 5, feasibility 2. Weighted: 3.05.

## Leads looked at and dropped

"Judgement" means dropped from general knowledge without opening a source today; those reasons are leads, not findings.

| Lead | Reason | Basis |
|---|---|---|
| IRS historical paper (estimated 1 billion pages) | Taxpayer records are not public | Opened TIGTA report, February 2026 |
| Nuclear Regulatory Commission permanent records | Internal scanning project; audit page returned no usable text | Search result only |
| Civil Rights Cold Case records | A review board is releasing cases; no unread-backlog statement found | Home page opened |
| Ohio underground mine maps | 45 percent were not georeferenced, but the paper is from about 2009 and reports the fix | Opened |
| Minnesota, Missouri, Utah, West Virginia mine maps | State programmes exist; merged into D23-02 | Search results only |
| Navy logbooks for weather research | Good second use of D23-01, not a separate project | Abstract opened |
| Navy muster rolls and personnel diaries | Private individuals' names; genealogy firms are likely users | Seen in the dataset |
| Navy casualty reports and personnel files | Privacy | Seen in the dataset |
| Rainfall and weather paper records | No current backlog statement found | One page tried |
| Coroner and medical examiner narratives | Active research; narratives generally not public | Search listing |
| California well completion reports | Site names AI crawlers in robots.txt, so not opened | robots.txt only |
| Other state drillers' logs | No written request found | Judgement |
| Federal Indian boarding school records | Tribal authority over sensitive records; not for an outsider alone | Judgement |
| Undocumented oil and gas wells from old maps | Already dropped in wave one (D08-05) | Longlist |
| Historical aerial photographs for landslides | No backlog statement found | Judgement |
| Local public-meeting video | Several existing projects | Judgement |
| Racial covenants in deeds | Established projects | Judgement |
| EPA pesticide incident narratives | No request found | Judgement |
| Workplace fatality narratives | Overlaps D15-01 and D18-05 | Longlist |
| Legacy toxicology studies | Confidentiality limits and existing federal curation | Judgement |
| Aviation safety reports | Unprocessed reports are not public | Judgement |
| Older accident investigation dockets | No current request found | Judgement |
| Freedmen's Bureau and similar records | Large volunteer projects exist | Judgement |
| Parole hearing transcripts | Academic group already works on them | Judgement |
| Paper streamflow charts | No written request found | Judgement |

## Access limitations

- National Archives image storage: 403 on every live address tried (eight). Not worked around. Legibility was checked on Internet Archive copies.
- catalog.archives.gov: robots.txt disallows everything; not opened.
- GovInfo search with the public demonstration key: rate limited each time, so hearings and committee reports were not searched. This is a real gap.
- The paper at doi 10.1002/gdj3.222: publisher returned 403; abstract read through Crossref.
- mmr.osmre.gov: the home page loaded with curl, but the browser rejected the site's certificate, so no map search was tried.
- Justia: challenge page; not used. Board of Veterans' Appeals decisions were not searched.
- psu.edu: robots.txt names AI crawlers. I fetched one article in the same command that read robots.txt, before seeing this. It is not used as evidence here.
- For several other sites robots.txt was read in the same command as the first page, not beforehand; I saw no rule against the pages used. I did not read a robots.txt for arcgis.com.
- OpenAlex and later GitHub queries sometimes returned nothing or a rate-limit message, so the search for prior work is incomplete.

## Search log

- WebSearch: 11 calls (10 standard, 1 extended). Topics: Navy deck logs and the VA tool (6), general audit backlogs (2), mine maps (2), VA budget and testimony (1).
- Firecrawl search: 4 calls, no scraping. Topics: VA tool, deck-log transcription, undigitized federal images, deck-log map tools.
- Free sources: Federal Register, GovInfo (refused), OpenAlex, Crossref, GitHub, Hugging Face, Hacker News, USAspending, ArcGIS Online, Internet Archive search and capture index, Amazon open-data registry.
- Documents opened: VA inspector general reports of 2021 and 2024, VA ship list, the M21-1 copy, National Archives pages, Treasury inspector general report, Hartree Centre case study, Ohio georeferencing paper.
- Downloads: about 193 MB, in the scratch folder only.
- Not done: no vision-language model run, no contact with any office, no key requested, no systematic pass through state auditors, patent, court or territorial records.

## Suggested next step

Before any building, settle one question: can deck-log images be obtained in bulk with an Archives API key or by asking the Archives? If not, only the text index remains, and it should be judged as a short release.
