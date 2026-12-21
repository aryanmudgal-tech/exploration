# D23 sceptic: Navy deck logs and mine maps

Date: 2026-12-21. VERIFIED means opened today. INFERENCE means reasoned from verified facts.

**Result.** Both are wounded. The order of the two candidates reverses. The scout's main objection to the mine maps (no public images) is wrong, and the main objection to the deck logs (images refused) holds.

## D23-01. Navy deck logs: WOUNDED, short release only

**Requests.** Both pages say what the scout says, but neither asks an outsider for anything.

- VERIFIED: a private copy of VA's manual says data is still being added for PACT Act places and that unverifiable claims are held. https://claimraven.com/m21-1/VIII.i.1.D
- VERIFIED: the same page already gives colour codes in VA's tool for Guam waters, American Samoa waters and possible Thailand service. So the tool is built to return those places. How complete its data is remains unknown.
- VERIFIED: Military-Veterans Advocacy reviews logs on request and charges $50 per submission. The scout did not mention the fee. It sells this service; it does not ask for a dataset. https://militaryveteransadvocacy.org/deck-log-requests/
- VERIFIED: the student project dates from 2019. https://www.archives.gov/news/articles/students-create-tool-to-help-navy-vietnam-vets

**Who does it.** VA holds coordinates internally. The Hill & Ponton map covers the Vietnam zone and accepts coordinates submitted by the public. https://www.hillandponton.com/blue-water-navy-vietnam-map-with-ship-logs/ No open extraction project turned up on GitHub, arXiv or Crossref. That search was limited.

**Data.** VERIFIED: one more image address, for a 1966 ship log, returned 403. The Archives' API terms bar scraping and downloading everything through the API, and send bulk users to the Amazon dataset, which contains addresses and text rather than images. https://www.archives.gov/research/catalog/help/api The Archives also tells claimants to ask VA for 1956 to 1978 logs not yet online. https://www.archives.gov/research/military/logbooks/digitized-logs

INFERENCE: ship tracks, the only part with hard engineering, cannot be built today.

**What stands.** An index of port calls at Guam, American Samoa and Sattahip taken from published text, with quotations and record links. The scout's own sample found Guam port calls in 7 of 178 ship-months. VA still decides on the log itself.

**Story.** VA's scanning was covered in 2020. A new story needs a count of held claims, and none was found.

**Scores.** Impact 3, gap 2, recognition 3, adoption 3, sophistication 3, feasibility 4. Weighted: 2.80.

**Decisive test.** Ask the Archives whether bulk image access is allowed. Without it, hand-check 100 index hits and count how many ships are missing from VA's public list.

## D23-02. Mine maps: WOUNDED, but better than the scout thought

**Requests.** The scout cited a general statement of unfinished work. A more specific one exists. VERIFIED: an article inside the repository's public web map points readers to its "Low Confidence" points and says there are "thousands of mines waiting to be solved" by anyone interested. https://experience.arcgis.com/experience/d84e5b88af674f588645f153e2127910 This is a standing invitation, not a formal request, and its date was not found. The British paper is real, but that tool traces lines and extracts text. It does not claim to find where a map belongs. https://www.hartree.stfc.ac.uk/wp-content/uploads/2026/07/Unlocking-historical-mine-records-with-automated-image-processing-1.pdf

**Data.** VERIFIED: the same web map has offered self-service image downloads as a pilot since 2025. I drew 10 random single-image records placed at a county centre. All 10 had a public image. The repository warns that the pilot may change. I found no stated bulk allowance, so large downloads should be cleared with the agency first.

**Size of the problem.** VERIFIED from https://geodata.osmre.gov/arcgis/rest/services/NMMR/MineMap_Points/MapServer/0: 17,236 records are low confidence. Of these, 12,497 records (10,549 documents) sit at the centre of a large area. Another 125,926 have no confidence value, which does not mean they are wrong.

**Who does it.**

- MineAI on GitHub describes exactly this pipeline. VERIFIED: its georeferencing script only copies files and calls itself a placeholder, and its detector weights file is 30 bytes of dummy text. It does not cover the job. https://github.com/ashleyreagan/MineAI
- Federal map-reading work (USGS and DARPA) targets geologic maps. Seen in search results only.
- States are the real competition. I joined 61 low-confidence Ohio records that quote a state mine code to a hosted copy of an Ohio mine layer. 48 codes matched and 26 also agreed on mine name. INFERENCE: part of the federal backlog is already located by states and needs only a join. https://services1.arcgis.com/T9MouAPesmJkKH3A/arcgis/rest/services/AUM_MINES_view/FeatureServer

**Can the maps be placed?** I looked at eight of the ten images at reduced size.

- Two carry explicit ties: a township and section, or a surveyed monument.
- About four show a coal outcrop or highwall line but no coordinates.
- One gives township, landowners and a road.
- One is barely legible.

The agency describes matching outcrop shape to terrain by eye, and says a whole county is too large to search that way. INFERENCE: a computer search over elevation data is the real engineering problem. The 86,024 high-confidence records can test it, though they are probably easier maps.

**Impact limits.** The strongest news event does not fit neatly. VERIFIED: the federal report on the fatal November 2025 flooding at the Rolling Thunder Mine says the old map was inaccurate about how close the abandoned workings were. https://www.msha.gov/sites/default/files/Data_Reports/Fatals/Enforcement/2025/November%208%2C%202025%20-%20Final%20Report%20-%20Rolling%20Thunder%20Mine.pdf INFERENCE: placing maps better does not reveal unmapped workings. The project must not claim it would have prevented that death.

VERIFIED: GAO reports the parent agency's staff fell from 408 to 265 between 2024 and May 2026. https://files.gao.gov/reports/GAO-27-107499/index.html This makes outside help more useful and staff review less certain.

**What stands.** An open "mine map locator" in three steps:

1. Link unlocated federal records to state inventories.
2. Read township, section and place names from the images.
3. Match outcrop lines to terrain, giving ranked candidates with a stated error rate.

Output goes to the repository as research leads, never as safety advice. Steps 1 and 2 are a short release. Step 3 makes it a main project, and it is unproven.

**Story.** No coverage of the unlocated maps was found in a brief search. Trade or regional press is plausible.

**Scores.** Impact 3 (professional niche with a safety link), gap 3 (states cover part), recognition 3, adoption 3 (public invitation, but staff must accept results), sophistication 5, feasibility 3. Weighted: 3.20.

**Decisive test.** Take 100 high-confidence Appalachian maps with outcrop lines, hide their positions, trace the outcrops by hand, and search the county's elevation data. If the true site is in the top ten for fewer than about 30, only the short release remains. Separately, repeat the Ohio join for West Virginia, which has at least 5,576 low-confidence records.

## Search log

- WebSearch: 7 (6 standard, 1 extended). Firecrawl search: 1. GitHub: 12 calls.
- Also used: arXiv, Crossref, Hacker News, NSF awards, USAspending, ArcGIS item search. OpenAlex was out of budget, so academic coverage is incomplete.
- Downloads: about 107 MB, scratch folder only.
- Access notes: www.gao.gov and files.gao.gov refused their robots.txt; the GAO report page itself loaded. gis.ohiodnr.gov disallows all automation. I had requested two service listings in the same command that read that rule; no records were taken and I stopped. The hosted Ohio copy was used instead; its owner and currency were not verified. mmr.osmre.gov returned its home page instead of a robots file.
- The West Virginia count uses the coal-seam state prefix, so it is a minimum. The Ohio name match was a loose text comparison, not hand-checked.
- Not done: no terrain matching, no vision model, no contact with any office.
