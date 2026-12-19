# K19: Detecting unpermitted on-site power at data centers from permits and imagery

**Verdict: KILLED. Confidence: high.** Better-resourced incumbents (a commercial tracker with tasked 30 cm imagery and archived air permits, a free nonprofit permit inventory, a nonprofit newsroom flying thermal drones, law centers, and three academic satellite groups) already match imagery to permits site by site; the free imagery an outsider can afford cannot see the equipment in time; and "unpermitted" is a contested legal conclusion, not an observable fact.

All checks below were made on 2026-12-18. Labels: VERIFIED (source opened today), INFERENCE, SPECULATION. Sources are marked [OPENED] or [SEARCH-RESULT ONLY].

## 1. The idea as tested (and the surviving wedge, if any)

As framed (from discovery note D08-02): for each known U.S. data-center site, extract permitted combustion units from state air-permit documents, count turbines and generators in recent imagery, test for thermal or exhaust signatures of operation, and publish a ranked list of discrepancies.

Three things must hold for that to work for a part-time outsider: (1) nobody already does the permitted-versus-observed comparison; (2) free or cheap imagery shows the equipment soon enough; (3) a "discrepancy" can be published without being an accusation. None of the three held up.

Surviving wedge: none that is distinct. The nearest residue (an open multi-state extractor of minor-source and permit-by-rule generator registrations, the records the federal database misses) is a different idea without imagery, and it is already crowded (section 2e, 2f).

## 2. Sweep for existing solutions

### (a) Government systems

| Name | URL | What it does | Last activity | Covers | Leaves open | Opened? |
|---|---|---|---|---|---|---|
| EPA ECHO / ICIS-Air | https://echodata.epa.gov/echo/air_rest_services.get_facilities | Federal air-facility registry with compliance history | Live | 488 facilities with NAICS 518210 nationally | Minor sources mostly absent: 12 Texas rows versus "at least 38" Texas data centers with minor permits since 2024 per Floodlight | [OPENED] query run |
| EPA "Clean Air Act Resources for Data Centers" | https://www.epa.gov/stationary-sources-air-pollution/clean-air-act-resources-data-centers | Guidance page; notes DOE 202(c) orders treat backup-engine runs as emergency use | 2026 | Policy, no inventory | No tracking of equipment | [OPENED] |
| Virginia DEQ issued air permits for data centers | https://www.deq.virginia.gov/permits/air/issued-air-permits-for-data-centers | State list of data-center air permits (194 permits per a hobby repo README) | 2026 | Virginia permit side | No observation; page refused automated request (403) | [403 today]; described via repo README [OPENED] |
| EPA OIG FY2027 Top Management Challenges (27-N-0009) | https://www.epa.gov/system/files/documents/2026-12/_epaoig_20261208-27-n-0009_cert.pdf | One sentence naming data-center power permitting as a strain on state programs | 2026-12-08 | Acknowledges problem | No recommendation, no funded fix | [OPENED] |

No federal or state system matching imagery to permits was found. INFERENCE: none is funded or dated.

### (b) Commercial products

| Name | URL | What it does | Last activity | Covers | Leaves open | Opened? |
|---|---|---|---|---|---|---|
| Cleanview behind-the-meter tracker | https://cleanview.co/products/behind-the-meter-tracker | 163 plants, 42,026 machines by maker and model; status (Announced, Permitted, Under Construction, Operating) dated from satellite imagery reviewed by an analyst; `air_permit_url` field links an archived permit, blank until permitted. Example image is Pleiades Neo at 30 cm, 2026-08-22 | Live, Dec 2026 | Most of the core join: observed status beside permit status, nationally | Not sold as a compliance tool; $9,000 a year (API +$5,000); gas plants only, not diesel backup fleets | [OPENED] product, pricing, data dictionary |
| Cleanview reporting | https://huggingnews.com/business/satellite-images-show-spacex-began-installing-texas-data-center-turbines-aeb0fa81 (aggregator) | Reported 2026-11-18/19: Cleanview's analysis of satellite images suggests turbine installation at a Texas site began weeks before the state air permit of Nov. 16 | 2026-11 | Exactly the K19 output, for one site | Case by case, not a public ranked list | Aggregator [OPENED]; original post not opened |
| SynMax Vulcan | https://blog.synmax.com/vulcan/vulcan-weekly-research-stargate-progress-860m-update-1 | Subscriber research combining satellite monitoring with thermal drone passes to confirm which on-site units run | 2025-12-10 post; 2026 items [SEARCH-RESULT ONLY] | Operation detection at named sites | Investor product; no permit comparison published | [OPENED] |
| SemiAnalysis data-center model | cited in https://fas.org/publication/tracking-hyperscale/ | Paid satellite-based model of data-center activity | 2026 | Construction tracking | Not public | Via FAS [OPENED] |
| DataCenterMap, Baxtel | n/a | Location directories | n/a | Sites only | No permits, no imagery analysis | [NOT OPENED] |

### (c) Open-source projects

| Repo | Stars / last push | What it does | Opened? |
|---|---|---|---|
| jsbangsund/data-center-generator-permits | 3 / 2026-03-04 | Virginia generator data extracted from air permits; backs a Better Data Center Project report | [OPENED] README |
| AnoopIbrampur/permit-pipeline | 0 / 2026-12-13 | Virginia permits to per-generator records with held-out evaluation; 47 of 194 permits, 5,370 generators | [OPENED] README |
| ericpeck05/texas-dc-tracker | 0 / 2026-11-11 | TCEQ air permits (generator and turbine counts), Comptroller registry, PUC dockets; 322 sites | [OPENED] README |
| Polarbear314/datacenter-lens | 0 / 2026-11-11 | Satellite map plus public records, Loudoun County; labels generators | [OPENED] README |
| bussetech/kdc, sudosilo/datacenter-osint, several "compute atlas" repos | 0 to 1 / Nov-Dec 2026 | Project mappers | README or listing only |

None compares observed with permitted equipment. INFERENCE: at least five solo permit or imagery trackers were started in 2026 and none shows traction; a sixth would not stand out.

### (d) Academic

| Work | DOI / URL | What it does | Date | Opened? |
|---|---|---|---|---|
| Gauld, Varon, Balasus, Cusworth, PNAS | 10.1073/pnas.2629795123 | Quantifies data-center NOx emissions from space (TEMPO) at one site | 2026-12-08 | Crossref record [OPENED]; press coverage [OPENED] |
| Nikfarjam, ESSOAr preprint | 10.22541/essoar.15013955/v1 | National design: Sentinel-2 deep learning dates clearing and completion at data-center campuses; TROPOMI and TEMPO NO2 difference-in-differences; NOx inversion set beside permit terms. Abstract states the permitted permanent-turbine level at the PNAS site would be undetectable | 2026-12-14 | Abstract [OPENED] |
| Qiang et al., arXiv 2611.06115 | https://arxiv.org/abs/2611.06115 | Two satellites show an NO2 hotspot from one temporary turbine fleet | 2026-11-04 | Abstract [OPENED] |
| Chu, SSRN | 10.2139/ssrn.7663041 | Point-in-time dataset: sites, dated air permits with backup-generator capacity, monthly satellite measurements, 49 listed companies | 2026 | Abstract [OPENED] |
| Hallaji et al., ESSOAr | 10.22541/essoar.15012615/v1 | Modelled air impact of generators at 132 Northern Virginia data centers | 2026-11-23 | Abstract [OPENED] |
| Epoch AI data centers hub | https://epoch.ai/data/data-centers | 101 sites from high-resolution imagery and permits, CC BY, updated 2026-12-14 | Live | [OPENED]; CSV has no generation or permit-status field |

### (e) Independent developers

Data Center Census (https://datacentercensus.com/, CC BY 4.0, 218 projects, updated 2026-12-18) [OPENED]: has a "Backup generators & air permits" column and notes such as no Notice of Intent filed for a named Utah project as of a stated date. Also Savrn "Projects on Record" [OPENED, page only], KXAN Texas tracker [SEARCH-RESULT ONLY], and the repos in (c).

### (f) Nonprofits and newsrooms

| Name | URL | What it does | Last activity | Opened? |
|---|---|---|---|---|
| Environmental Integrity Project inventory and Oil & Gas Watch | https://environmentalintegrity.org/news/ai-boom-drives-76-increase-in-proposed-gas-power-plants-for-data-centers-since-april/ | Free spreadsheet of 130 proposed behind-the-meter gas plants with coordinates, permit number, permit status, application, draft and final dates; permit documents posted | 2026-12-16 | [OPENED]; xlsx profiled |
| Floodlight | https://floodlightnews.org/new-jersey-data-center-federal-violation/ | Thermal-drone investigations at sites in Mississippi (Feb 2026), Texas and New Jersey (Aug 2026); Texas permit analysis of 38 sites | 2026-08-27 | [OPENED] |
| Southern Environmental Law Center | https://www.selc.org/?s=turbines+data+center | Aerial and thermal images compared with permits at Memphis-area sites; litigation | 2026 | Search page [OPENED] |
| Business Insider | syndicated copy | Compiled backup-generator permits for 1,240 data centers | 2025 | [SEARCH-RESULT ONLY] |
| Better Data Center Project | https://betterdatacenterproject.com/resources/diesel-generator-report/ | Diesel generator report with permit data | 2026-03 | PDF [OPENED] |
| FracTracker Open U.S. Data Centers Tracker | https://fractracker.org/data-centers/ | 1,700+ sites mapped from records and permits | 2026 | [OPENED] |
| Global Energy Monitor gas plant tracker | https://globalenergymonitor.org/projects/global-oil-gas-plant-tracker | Units of 50 MW and above; reports 189 GW tied to data centers | 2026 | [OPENED] |
| Sierra Club Virginia generator survey | sierraclub.org | Diesel-generator permit map | 2026-05 | [SEARCH-RESULT ONLY] |

### (g) Non-U.S.

Ireland: the EPA licenses data-centre generator fleets above 50 MWth under Industrial Emissions licences; licence PDFs are public, though the LEAP portal returned 403 today [SEARCH-RESULT ONLY for content]. Germany: regional authorities permit emergency generators under the BImSchG (example: RP Darmstadt press notice) [SEARCH-RESULT ONLY]. Netherlands: parliamentary questions, no tool. UK: University of Surrey researchers urged satellite evidence in data-centre approvals (2026-10-01) [OPENED]. German and Dutch searches found no imagery-versus-permit tool. INFERENCE: licensing thresholds abroad make the U.S. "portable unit" dispute less common.

## 3. Why has nobody done this?

- **Someone has, in the form that works.** Site-by-site, with tasked imagery, drones, records requests and lawyers. VERIFIED above.
- **A ranked public list is a liability.** In the flagship case, the operator's court answer says the state regulator told it in writing the trailer-mounted units were exempt, and it denies needing permits (American Buildout, 2026-11-16) [OPENED]. Whether equipment is "unpermitted" is being litigated. INFERENCE: this is why the organizations holding the data publish case by case.
- **Free imagery is too slow or too coarse.** See section 4.
- **Permit records are fragmented.** Exemption letters and permit-by-rule registrations often surface only through records requests (INFERENCE from the Floodlight and SELC accounts).
- Dead predecessors: none found; the field is young and crowded rather than abandoned.

## 4. Data reality (what was opened)

| Source | Result |
|---|---|
| ECHO air REST service, NAICS 518210 | HTTP 200, JSON, no key. 488 facilities; 409 operating; 138 in Virginia, 12 in Texas; 61 major, 68 synthetic minor, 168 "80% synthetic minor", 155 minor; 20 with current violations |
| EIP inventory xlsx (132 KB) | 130 plants. Proposed with no application: 45; application pending: 26; draft issued: 11; final issued: 36; under construction with final permit: 6; other or mixed: 6. The schema defines "under construction" as already permitted and has no operating status, so it cannot express building ahead of a permit |
| NAIP via Planetary Computer STAC | Latest free sub-meter aerial imagery at three sites where 2026 reports described unpermitted units: 2025-08-17 (Mississippi), 2024-09-30 (Texas), 2025-08-04 (New Jersey). All predate the reported 2026 equipment counts |
| Sentinel-2 L2A, same catalog | 19 to 54 low-cloud scenes per site between 2026-09-01 and 2026-12-18; 10 m pixels. INFERENCE: enough to date clearing and pads, not to count trailer-sized units |
| Landsat C2 L2 | 4 to 23 low-cloud scenes per site; 100 m thermal. INFERENCE: not a per-unit operating signal |
| TCEQ permit search, Central Registry, Records Online | HTTP 522 on all three hosts, twice. Access limitation today |
| Virginia DEQ data-center permit page and robots.txt | HTTP 403 |
| MDEQ enSearch | HTTP 200, form-based |
| Oil & Gas Watch robots.txt | Allows crawling; content signals: search yes, AI training no |
| Cleanview robots.txt | Allows public pages; data behind paid login |
| SkyFi pricing page | Archive imagery "starting at $15", high-resolution tasking "starting at $200" |
| Data Center Census projects.json (1.8 MB) | 218 projects, CC BY 4.0 |

## 5. Legal, terms-of-use and ethical risks

- **Accusation risk is structural.** Permit status turns on state exemptions for portable units, the January 2026 turbine rule's temporary-use subcategory (Federal Register 2026-00677, effective 2026-01-15) [OPENED abstract], minor versus major classification, and aggregation. A missing record in a portal is not proof of a missing authorization.
- A defensible framing exists ("equipment visible on date X; no permit record located in source Y as of date Z"), but its false-positive rate depends on permit completeness the outsider cannot guarantee.
- Named corporations with active litigation are the subjects; error costs are high.
- Imagery licences restrict redistribution of commercial scenes. No personal data involved.

## 6. Demand reality and first five users

Named need: Floodlight reports regulators cannot keep pace; the EPA OIG flags state capacity. But the candidate users (EIP, SELC, Earthjustice, Floodlight, Sierra Club) are the incumbents. INFERENCE: their constraint is legal proof and enforcement capacity, not locating candidate sites; residents' complaints and permit dockets already surface those. No request for an outside tool was found. State permit engineers would not act on an outsider's satellite flag (SPECULATION). First five users cannot be named with evidence.

## 7. Still unresolved in December 2026?

Yes, the underlying problem is live: federal suit over the Mississippi turbines ongoing (answer filed 2026-11-13); EPA's "begin actual construction" proposal (2026-05-13) has no final rule in the Federal Register as of 2026-12-17, and if finalized would make pre-permit pads and structures lawful; Congress passed a permitting bill on 2026-12-01 per EIP; Texas resumed data-center air permitting on 2026-11-16 per EIP. The rules that define a "discrepancy" are moving.

## 8. Solo feasibility and cost

Risks: unit counting needs 30 to 50 cm imagery; operation detection from free sensors only works at gigawatt scale; permit parsing across roughly 50 state and local portals; legal review of every flag. Estimate: 6 to 9 months to a first version on about 130 sites; imagery for quarterly refresh plausibly $300 to $1,000 or more a month (INFERENCE from the pricing page). Exceeds the stated budget.

## 9. Recognition and the strongest substantiable headline

Coverage is saturated (New York Times, Guardian, Politico, Reuters, TechCrunch, Ars Technica in 2025 and 2026). Strongest honest headline from free data: "Federal air database lists 488 data-center facilities while state records show far more." That is a data-quality note, already implied by existing reporting.

## 10. Verdict and reasoning

KILLED on three independent grounds: (1) the core comparison is already performed by maintained products and organizations serving the same users, one of them free on the permit side; (2) timely imagery of sufficient resolution is not practically available within the budget; (3) the output is a legal conclusion in dispute, so an automated list is an accusation unless reduced to a neutral timeline that incumbents already produce.

## 11. Re-scored rubric

- impact 3: real stakes, small marginal contribution.
- gap 2: saturated; only a public ranked list is missing, for good reason.
- recognition 3: topic is national, an outsider's weaker evidence is not.
- adoption 2: likely users are the incumbents.
- sophistication 4: detection plus permit extraction is hard.
- feasibility 2: imagery cost and legal review exceed a part-time budget.

## 12. What was not checked

Cleanview's paid data and sample files; the original Cleanview post on the Texas site; full text of the PNAS paper and Business Insider investigation; Shelby County and Georgia portals in depth; Sierra Club, Earthjustice and Data Center Watch pages; Kayrros, Aterio, Planet products; Singapore; direct user interviews (no contact permitted); Semantic Scholar.

## 13. Search log

- WebSearch (7 of 7, none refused): unpermitted turbines imagery tracker; Floodlight Texas minor permits; EPA begin-construction rule status; Business Insider permit database; commercial satellite monitoring products; Ireland EPA data-centre licences; nationwide imagery-before-permit analyses (extended).
- Firecrawl (4 of 4): German long query (noise); Dutch query; German short query; English "permitted versus observed" tool (no results).
- GitHub repository search (9): gas turbine permit tracker; satellite detection generators; datacenter air permit (all empty); data center tracker permits; datacenter satellite imagery; air permits generators; compute atlas; epoch satellite; TROPOMI NO2 (last two empty).
- Hacker News (8 successful, 4 failed on a malformed filter).
- Scholarly: OpenAlex 5 calls refused (shared daily budget exhausted); Crossref 7 queries plus 4 DOI lookups; arXiv 2.
- Federal Register API 3; ECHO API 2; Planetary Computer STAC 9.
- Pages and files opened: about 50.
