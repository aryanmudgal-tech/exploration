# K28: Open prices-paid and lead-time index for fire apparatus from council records

**Verdict: WOUNDED (confidence: medium).** The idea as framed (a national index mined from council agenda packets) has lost its novelty to a commercial meeting indexer that published the same analysis in October 2026, has a collection problem a solo developer cannot win, and has a comparability problem; a narrower like-for-like index built from public cooperative-contract award packets survives, but it is small.

Evidence labels: VERIFIED = opened today (2026-12-18) with URL; INFERENCE = reasoned from verified facts; SPECULATION = unverified. Sources are marked [OPENED] or [SEARCH-RESULT ONLY].

## 1. The idea as tested (and the surviving wedge)

As framed (D01-09): extract price, builder, type, cooperative vehicle and quoted delivery time from council agenda items approving fire-apparatus purchases across U.S. jurisdictions, and publish "the first open price index for fire trucks".

**Surviving wedge:** a like-for-like *contract base-price and quoted-lead-time* series for named apparatus models, built from public cooperative-contract award packets and state price lists (Florida Sheriffs Association fire and rescue contract editions, Massachusetts FCAM/MAPC, South Carolina and Louisiana state contracts, others to be found), deflated by CPI and set beside the one official BLS producer price series, with a small hand-audited sample of council purchase records to show the gap between list and transaction prices. It reports prices; it does not attribute cause.

## 2. Sweep for existing solutions

### (a) Government systems

| Name / URL | What it does | Last activity | Covers | Leaves open | Status |
|---|---|---|---|---|---|
| BLS PPI series PCU3362113362117 ("buses and firefighting vehicles, complete, produced on purchased chassis"), https://api.bls.gov/publicAPI/v1/timeseries/data/PCU3362113362117 | Official monthly producer price index, Dec 2008 = 100 | March 2026 = 132.495; March 2024 = 130.847 | An official price series exists | Mixes buses and fire bodies; moved about 1.3 percent in two years, far from the prices cities report | [OPENED] API returned values |
| S.J.Res. 201 (119th Congress), https://www.govinfo.gov/content/pkg/BILLS-119sjres201is/html/BILLS-119sjres201is.htm | Would direct the FTC to investigate and report on the fire-truck industry | Introduced 2026-07-21; no later status found | Nothing yet | Not enacted | [OPENED] |
| National Fire Apparatus Assessment Act (Reps. Gillen and Tenney), https://www.firerescue1.com/fire-apparatus/bipartisan-bill-would-direct-usfa-to-study-rising-fire-truck-costs-delivery-delays | Would direct the U.S. Fire Administration to run "the first nationwide examination" of costs and delays and report to Congress | Article dated 2026-12-02; introduced, not enacted, not funded | Nothing yet | A one-off study if it passes | [OPENED] |
| Texas and Arizona attorney-general investigations | Civil investigative demands (Texas, February 2026); Arizona said in September 2026 it is investigating | 2026 | Non-public | No public data | Texas via IAFF article [OPENED]; Arizona [SEARCH-RESULT ONLY] |
| Cooperative and state contract price lists (FSA, MAPC/FCAM, South Carolina, Louisiana, Sourcewell) | Publish base prices or discount terms per contract | See section 4 | Raw material for the wedge | Nobody has joined them into a series (none found) | [OPENED] where noted in section 4 |

### (b) Commercial products

| Name / URL | What it does | Last activity | Covers | Leaves open | Status |
|---|---|---|---|---|---|
| Civic IQ data brief, https://civiciq.com/research/fire-apparatus-2026 | Search summaries say: published 2026-10-09 from an index of agendas, minutes and board packets; 3,062 records classified; 802 apparatus items in 30 days (2026-09-09 to 10-08) in 47 states, at least 235 agencies; median stated price $1.1M engine or pumper (25 prices), about $2.0M aerial (12), $607,500 tender (8), $378,445 brush truck (10); median quoted lead time 31 months (22 records); aggregate CSV under CC BY 4.0 | October 2026; individual "public project" pages dated December 2026 appear in search results | The core of the idea as framed, as a 30-day snapshot | No time series, no like-for-like control, small cells | [SEARCH-RESULT ONLY]: the page returned HTTP 403 (bot challenge) to curl and WebFetch; no Internet Archive copy |
| Civic IQ platform (same vendor) | Commercial pre-RFP platform for state and local sales; a vendor comparison page in search results lists a free tier and a $299 per month tier | November 2026 | Nationwide meeting collection the solo developer would have to rebuild | Sold to vendors, not fire chiefs | [SEARCH-RESULT ONLY] |
| GovSpend https://www.govspend.com/, Starbridge https://www.starbridge.ai/, Cloverleaf AI https://www.cloverleaf.ai/ | B2G sales intelligence: purchase orders, meetings, budgets | Live | Hold the underlying records behind subscriptions | No public fire-apparatus index found | [OPENED] home pages only; pricing not public |
| Pavilion | Cooperative contract search | n/a | Unknown | n/a | NOT OPENED (HTTP 403) |
| FAMA Data & Research Committee, https://www.fama.org/statistics/ | Collects and distributes apparatus sales and order statistics to member companies | Live | Industry volumes, members only | Not public; plaintiffs allege the association's data sharing is part of the conduct at issue (JPML order) | [OPENED] |

### (c) Open-source and (e) independent developers

| Name / URL | What it does | Last activity | Covers | Status |
|---|---|---|---|---|
| "Who Gets the Yield on a Fire Truck", https://jwatte.com/blog/who-gets-the-yield-fire-trucks-ambulances.md | Blog post: 13 purchases from council documents (2016 to 2025), three inflation-adjusted pairs, CPI and PPI comparison, litigation summary | 2026-11-27 | A hand-built miniature of the idea | [OPENED] |
| ThePricer fire-truck cost guide, https://www.thepricer.org/fire-truck-cost/ | Consumer price guide citing municipal purchases | 2026 | Anecdotes | [SEARCH-RESULT ONLY] |
| GitHub | Ten searches (repositories and code) found no fire-apparatus price project. Hits were station checklists, training simulators and unrelated agenda scrapers | n/a | Nothing | [OPENED] search results |
| Council Data Project https://councildataproject.org/, LocalView https://www.localview.net/ (Harvard Dataverse doi 10.7910/DVN/NJTBEM), MeetingBank, citymeetings.nyc | Open meeting search or transcript datasets | LocalView cites a 2026 dataset version | Possible inputs, not a price index | [OPENED] home pages only |

### (d) Academic

Crossref (four queries) and arXiv (one) returned no paper on U.S. fire-apparatus prices or consolidation. OpenAlex and Semantic Scholar refused (shared rate limits). INFERENCE: no academic dataset exists, but the check is thin.

### (f) Nonprofits, advocacy and newsrooms

| Name / URL | What it does | Status |
|---|---|---|
| American Economic Liberties Project and IAFF letter to DOJ and FTC, 2025-05-13, https://www.economicliberties.us/press-release/international-fire-fighters-union-economic-liberties-urge-doj-and-ftc-to-investigate-emergency-vehicle-monopoly-driving-costs-delays-and-safety-failures/ | Advocacy; AELP's "Data & Tools" page (https://www.economicliberties.us/data-tools/) lists merger and litigation trackers and no fire-truck dataset | [OPENED] both |
| IAFF explainers, https://www.iaff.org/news/fire-apparatus-crisis-sparks-investigations-lawsuits-over-soaring-prices-and-delays/ | Cites round figures; no dataset | [OPENED] |
| CPSE Center for Innovation Strategic Scan (January 2026), via https://www.firerescue1.com/innovation-hub/apparatus-purchasing-challenges-strategies-detailed-in-new-report | Survey of fire-chief perspectives and six recommendations; no price data described | [OPENED] article, not the report |
| Bloomberg (reprinted 2026-12-10, https://www.insurancejournal.com/news/national/2026/12/10/895201.htm), The Drive (2026-12-03), Stateline (2026-08-18, reprint at fireengineering.com), Governing | Reporting built on chief interviews, complaints and filings; none describes its own purchase dataset | [OPENED] except Governing |
| Plaintiffs in MDL 3179 | Complaint figures (for example, Ann Arbor's suit alleges nearly $20 billion paid above inflation since 2016, per Bloomberg); transaction data would come through discovery under court control | Not public |

### (g) Non-U.S.

| Finding | Status |
|---|---|
| EU TED open API (https://api.ted.europa.eu/v3/notices/search): 3,774 contract award notices since 2025-01-01 under CPV 34144210 to 34144213 (firefighting vehicles), with structured award value, currency and winner in many records (for example, German and Polish awards) | [OPENED] query run |
| Germany (search in German): states are moving to pooled purchases of standardised types (171 Bavarian municipalities for LF 10; first state-run purchases in Baden-Württemberg and Thuringia); no public price database surfaced | [SEARCH-RESULT ONLY] |
| France (search in French): central purchasing body UGAP lists standard base versions; local press quotes unit prices; no index surfaced | [SEARCH-RESULT ONLY] |

INFERENCE: abroad, standard vehicle types plus a central tender register make award prices comparable by construction. The U.S. lacks both, which is why comparability is the hard part here.

## 3. Why has nobody done this?

- **Somebody has, as marketing.** Civic IQ's October 2026 brief is this idea's first version, produced as a by-product of a commercial meeting index. No dead open predecessor was found.
- **Comparability.** Bloomberg quotes a union official: a truck that works for Washington does not work for Chicago. The Berkeley record below mixes engines, tractor-drawn aerials, tax, a prepay discount and lease financing in one item.
- **Thin yield.** Civic IQ's nationwide sweep reportedly produced about 55 unit prices and 22 lead times in a month. Rosenbauer's annual report (as cited by the blog above) puts the North American market near 4,500 vehicles a year. INFERENCE: council records expose a stated unit price for a minority of purchases.
- **Better data sits elsewhere.** Manufacturers, the trade association and (after discovery) litigants hold transaction data; none is public.
- **Sourcewell hides list prices.** See section 4.

## 4. Data reality (what was actually opened)

| Source | Result |
|---|---|
| Legistar Web API, https://webapi.legistar.com/v1/{client}/matters | HTTP 403 "Access Denied" (Akamai) for all 25 city clients tried with a plain client, and for *.legistar.com pages and robots.txt. fred.stlouisfed.org and download.bls.gov, also behind Akamai, refused the same way, so the block may be specific to this network or to non-browser clients. Not confirmed either way; no workaround attempted. Operational risk either way |
| Des Moines council communication 25-114, https://councildocs.dsm.city/communications/2025/25-114.pdf | 200, 196 KB, 2 pages, text layer. Seven ambulances at $430,196 each, Sourcewell. No lead time |
| Berkeley item, 2024-07-09 (berkeleyca.gov) | 200, 166 KB, 6 pages. Three engines and two tractor-drawn aerials, not-to-exceed $7,353,115, prepay discount $951,353, lead time "currently 48 months", HGACBuy |
| Delano, MN bundle (delanomn.gov DocumentCenter 5644) | 200, 995 KB, 19 pages. Pierce Velocity pumper $1,315,000, prepay discount $157,469, delivery 50 to 53 months, full option list |
| FSA25-VEF19.0 award packet, https://flsheriffs.org/wp-content/uploads/2025/03/VEF19.0-Final-Award-Packet.pdf | 200, 22.7 MB, 357 pages, text layer. Contract 2025-04-01 to 2027-03-31. Parsed 235 items with a base price each; 189 carry a lead-time field (for example 1,320 days for several E-ONE aerials, 1,400 days for Seagrave; Pierce rows are blank) |
| FSA20-VEF14.02 bid tabulation (March 2020), Internet Archive copy of flsheriffs.org/uploads/docs/FSA20-VEF14.02_FIRE_RESCUE_VEHICLES__OTHER_EQUIPMENT_BIDS_FOR_PUBLIC_BID_OPENING_AND_INSPECTION_.pdf | 200, 2.6 MB, 20 pages; 274 item rows. The FSA23-VEF17.0 file found in the archive is terms only; the 2023 price packet was not located |
| South Carolina state contract, Ferrara base models (January 2022), procurement.sc.gov | 200, 15 KB. Cinder 77-foot rear-mount $793,684 |
| MAPC/FCAM KME bid price form (2025-06-16), mapc.org | 200, 188 KB. Custom pumper $925,674; 103-foot rear-mount aerial $1,797,783 |
| Louisiana LaMAS price lists (doa.la.gov) | Two URLs from search results returned 404; other versions NOT OPENED |
| Sourcewell 082025-PMI (Pierce) pricing document, files.sourcewell.org | 200, 162 KB, dated 2026-01-12. Pricing is "5.50% discount off MSRP" with no price list, plus an escalation clause tied to BLS series WPUID6112 |
| BLS API v1 | CPI-U March 2025 = 319.799. The March 2020 value (about 258.1) is from memory and NOT VERIFIED today |

**Cheap test run today.** Ten rear-mount aerial models that carry the same name in the FSA 2020 bid tabulation and the FSA 2025 award packet:

| Model | 2020 bid | 2025 award | Change |
|---|---|---|---|
| E-ONE Typhoon 75-foot aluminum | $759,771 | $1,208,901 | +59.1% |
| E-ONE Typhoon 78-foot aluminum | $777,292 | $1,259,814 | +62.1% |
| E-ONE Cyclone II 100-foot | $886,275 | $1,428,181 | +61.1% |
| E-ONE Cyclone II 137-foot | $907,714 | $1,568,349 | +72.8% |
| Ferrara Cinder XD96 77-foot | $742,454 | $1,296,443 | +74.6% |
| Ferrara Inferno XD100 77-foot | $777,961 | $1,330,076 | +71.0% |
| Ferrara Inferno XD100 107-foot | $912,542 | $1,583,200 | +73.5% |
| Pierce Enforcer 75-foot steel | $722,275 | $1,286,932 | +78.2% |
| Pierce Enforcer 105-foot steel | $857,416 | $1,459,184 | +70.2% |
| Pierce Enforcer 107-foot steel | $831,932 | $1,416,945 | +70.3% |

Range +59 to +78 percent, median +70.6 percent, against roughly +24 percent for CPI-U (2020 value unverified). Caveats: the 2020 figures are bids (first non-zero price on each row), not confirmed awards; FSA base specifications may differ between editions and were not compared; these are contract base prices, not prices paid. INFERENCE: the phenomenon is visible in public list-price data, and the BLS series does not show it.

## 5. Legal, terms-of-use and ethical risks

- Council records and award packets are public records. Legistar's refusal of automated requests is an access risk, not a legal finding.
- Accusation risk is real: about 50 actions are pending and all defendants deny the claims (Bloomberg; JPML order). The output must be descriptive statistics with stated limits, with no causal or collusion language and no per-company "overcharge" figure.
- Misuse: a naive index of custom orders could be quoted as proof of price gouging or, by the other side, as proof that buyers add options. Publishing methods and raw records limits both.
- Personal data: staff names and signatures appear in packets; extract fields only.

## 6. Demand reality and first five users

- VERIFIED: S.J.Res. 201 rests on round figures (pumper $500,000 to nearly $1,000,000 from 2013 to 2023). The December 2026 House bill calls its proposed study the first nationwide examination. Neither cites a dataset.
- VERIFIED: the CPSE scan and a California Assembly hearing (2026-06-22, per https://www.counties.org/news-and-media-article/hearing-highlights-fire-apparatus-cost-and-delivery-crisis/) record chiefs describing price and delay problems. No source found has a chief or association asking for a price database; one targeted search found none.
- Evidence that unaffiliated work gets used: Bloomberg credits a lawyer's Substack post with starting the national story.
- First five users (INFERENCE): a reporter covering the litigation at Stateline or Bloomberg; staff of the S.J.Res. 201 sponsors; AELP researchers; IAFF government affairs; a city fleet or purchasing manager preparing a council item. Today they use dealer quotes, peer calls, complaint figures and trade-press averages.

## 7. Still unresolved in December 2026?

Yes. VERIFIED: MDL 3179 conditional transfer order 21 (2026-11-13) says 3 actions were transferred on 2026-04-03 and 44 more since (https://www.wpr.org/wp-content/uploads/2026/12/Multi-district-case-update.pdf). Bloomberg (2026-12-10) says the judge is set to decide motions to dismiss "in the coming months". No FTC or DOJ action was found. The USFA study bill is newly introduced. Manufacturers say they are cutting lead times (Terex aims for one year, per Bloomberg), so lead-time findings may date quickly.

## 8. Solo feasibility and cost

- As framed: nationwide collection from thousands of portals, against a commercial indexer already doing it; 6 or more months and still thin cells. Not competitive.
- Wedge: locate and parse perhaps 15 to 40 award packets and price lists (several vintages each), match models and base specifications by hand, add a 100-record audited council sample. About 2 to 3 months at 10 to 15 hours a week; under $50 a month. Main risks: too few vintages (only two FSA price editions confirmed), base-specification drift, and Sourcewell (the most-cited cooperative in the sampled records) publishing no list prices.

## 9. Recognition and the strongest substantiable headline

Prior coverage is heavy and national (Bloomberg, The Drive, Stateline, Governing, a Senate hearing). A substantiable headline: "Contract base prices for the same ten ladder-truck models rose 59 to 78 percent between Florida's 2020 and 2025 cooperative bids, while the federal producer price index for the category barely moved." Trade press and policy reporters would plausibly use it; national pickup is possible but would be one data point in a crowded story.

## 10. Verdict and reasoning

WOUNDED. Against the idea as framed: (1) the council-records analysis already exists as a free aggregate release from a vendor with nationwide collection, and independent writers have done small versions; (2) a solo developer cannot out-collect that vendor, and the main documented API refused automated access today; (3) custom orders are not comparable without specification control, and yields per month are small; (4) litigants will hold far better data. Not KILLED, because no public like-for-like series exists, the Civic IQ release is a snapshot rather than a maintained index (as far as search results show; the page could not be opened), and public award packets support a defensible series today. The wedge is small and closer to a data-journalism product than a durable tool.

## 11. Re-scored rubric (the wedge)

| Criterion | Score | Reason |
|---|---|---|
| Impact | 3 | Informs reporters, staff and purchasers; does not change market structure |
| Gap | 3 | Adjacent releases exist; the like-for-like list-price series was not found anywhere |
| Recognition | 3 | Trade and policy press likely; national only as a supporting figure |
| Adoption | 3 | Citable tomorrow; no professional was found asking for it |
| Sophistication | 2 | Document parsing and careful matching; little hard engineering |
| Feasibility | 5 | Two to three months, minimal cost |

## 12. What was not checked

The Civic IQ page itself (403); whether Civic IQ updates the brief; GovSpend, Deltek, Pavilion content behind logins; HGACBuy, NJ, Texas BuyBoard, NASPO and GSA schedule price lists; the FSA 2023 price packet and editions before 2020; FSA base-specification changes; Legistar access from another network; CivicClerk, Granicus and PrimeGov APIs; LocalView contents; FEMA Assistance to Firefighters Grant vehicle awards; the IAFC September 2026 guide and the CPSE report text; the court docket itself; Congress.gov status of both measures; the New York Times February 2025 article; OpenAlex and Semantic Scholar.

## 13. Search log

- WebSearch (7 run, 0 refused): price database or tracker; "we analyzed" purchase records; MDL 3179 status; price benchmarking tool, FAMA, IAFC; FTC status and USFA bill; GovSpend, Starbridge, Pursuit, Cloverleaf fire apparatus; cooperative base-price comparison over years; fire chiefs price transparency.
- Firecrawl search (4): Civic IQ data brief; German (Feuerwehrfahrzeuge Preissteigerung Beschaffung, country DE); French (prix camion de pompiers SDIS UGAP, country FR); fire truck price tracker or dashboard.
- GitHub (10): repositories "fire apparatus price", "fire truck prices council", "fire truck procurement", "fire apparatus dataset", "fire apparatus", a broad OR query, a dated in:readme query; code "VEF19.0", "fire apparatus" sourcewell, "pumper" legistar.
- Hacker News (4): fire truck price; fire apparatus; fire trucks private equity; fire engine cost.
- Scholarly: OpenAlex (4, all refused: shared daily budget exhausted); Crossref (4); Semantic Scholar (1, HTTP 429); arXiv (1).
- Direct: BLS API, TED API, GovInfo (bill text opened; search API rate-limited), Internet Archive availability and CDX, about 40 pages and files opened.
