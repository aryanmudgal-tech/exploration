# K20: Detecting relabeled devices and banned components in FCC equipment authorizations

**Verdict: WOUNDED (confidence: medium).** The idea as framed (large-scale photo and document forensics across FCC exhibits) fails on data access: every route to the exhibit files refused scripted requests on 2026-12-18, and the two sectors where relabel detection has already produced enforcement (drones, video surveillance) have active outside incumbents whose work the FCC itself cites. A narrower metadata-only wedge survives, with modest scores and a fragile data dependency.

Evidence labels: VERIFIED = opened today (2026-12-18) with URL; INFERENCE = reasoned from verified facts; SPECULATION = unverified. Sources are marked [OPENED] or [SEARCH-RESULT ONLY].

## 1. The idea as tested, and the surviving wedge

**As framed (D12-02):** an open index of FCC equipment authorizations with exhibit fingerprints (image and document similarity, OCR of chip markings from internal photos) plus an entity graph, to surface relabeled covered equipment and devices containing listed components, across all sectors.

**Surviving wedge:** a cross-sector "device family" index built from authorization *metadata only* (no exhibit downloads): declared change-of-ID lineage with reverse lookup (parent to all children), shared applicant contact domains, shared addresses and filing agents, test lab and certification body, and RF fingerprints (frequency ranges, emission designators, power). Every output is a checkable statement of record ("these N FCC IDs declare the same original FCC ID" or "were filed with the same contact domain"), linked to the public filing, never a claim that a company is evading a ban. Restricted to equipment classes touched by the Covered List.

## 2. Sweep for existing solutions

### (a) Government systems

| Name | What it does | Last activity | Covers | Leaves open | Opened? |
|---|---|---|---|---|---|
| FCC EAS search, https://apps.fcc.gov/oetcf/eas/reports/GenericSearch.cfm | Lookup by FCC ID, grantee, frequency; exhibits per application | Live | The raw record | No analytics, no reverse lookup, no bulk. FCC 26-50 para. 137-138: "there is no current means to swiftly identify the remaining electrically identical trade models" | Form returned HTTP 403 to a plain request today; text of FCC 26-50 [OPENED] |
| FCC "EAS Web API Services" (GetFCCIDList), https://apps.fcc.gov/OETLabServices/getFCCIDList | Validates an FCC ID or lists IDs under a grantee code (per FCC 26-50 para. 59 fn.) | Live per FCC | ID validation only; no exhibits | Returned 403 today. FCC 26-50 says the API "may be blocked from commercial data centers" and that high-volume users "may request approval for their IP addresses to be added to the FCC's allowlist" | Doc page 403; described in FCC 26-50 [OPENED] |
| FCC open data, https://opendata.fcc.gov/d/3b3k-34jp | Bulk grantee registrations | Rows end 2021-03-22 | 50,153 grantee codes, 10 fields | No grants, devices or exhibits; stale | [OPENED] via Socrata API |
| FCC enforcement by hand (PSHSB, OET, Enforcement Bureau, "Council on National Security") | DA 26-742 (July 17, 2026) proposes to bar named FCC IDs as white-labeled covered equipment, citing press, a GitHub repo, Reddit, Facebook and side-by-side FCC exhibits. June 9 and July 21, 2026 releases: OET found 33 FCC IDs, then 40 products, relying on copied test reports from two labs | 2026-12-02 (public notices still issuing in ET 21-232) | Case-by-case detection, already yielding revocations and proposed fines | Not systematic; depends on tips | https://docs.fcc.gov/public/attachments/DA-26-742A1.txt, DOC-422289A1.txt, DOC-423255A1.txt [OPENED] |
| FCC 26-50 Third FNPRM (adopted July 22, 2026) | Proposes signed producer lists, disclosure of all "electrically identical" products and brand names, HBOM/SBOM, and asks how to modernize EAS (section IV.O). Para. 60 directs OET to modernize EAS "as expeditiously as possible" | Comments closed Sept 2026 | Would absorb part of the idea if adopted | No date or funding found; disclosures may be confidential | https://docs.fcc.gov/public/attachments/FCC-26-50A1.txt [OPENED] |
| ET Docket 24-136 Second FNPRM (April 2026) | Also asks about "Data Analytics Capability and need for modern EAS database", citing an IPVM comment | 2026-04 | Same question, second docket | Proposal only | DOC-420714A1.txt [OPENED] |

### (b) Commercial products

| Name | What it does | Last activity | Covers | Leaves open | Opened? |
|---|---|---|---|---|---|
| FCCID.io API, https://api.fccid.io/ | "FCC ID lookup and marketplace screening API": /lookup, /validate, /frequency, /brand. Free 100 queries/month; $29, $99, $600 a month tiers | Terms dated 2026-11-03 | ID validation and candidate matching for marketplaces facing the 2027 display rule | Its own response marks `covered_equipment: not_assessed` and `product_association: not_verified`; no contacts, lineage or exhibit content in the schema | [OPENED] home, /compliance, /terms, /openapi.json |
| IPVM OEM directories (Hikvision, Dahua, Uniview) and relabel investigations, https://ipvm.com/section/oeming-relabelling | Hand-built OEM maps for video surveillance; uses FCC change-of-ID filings as evidence | 2024 directory updates seen in snippets | The video surveillance sector | Paywalled, manual, one sector | [SEARCH-RESULT ONLY]; ipvm.com returned 403. IPVM's June 5, 2024 letter to the FCC [OPENED] at s.ipvm.com says matching white-labeled products is possible but "impractical" in EAS |
| Restricted-party screening (Sayari, Kharon, Exiger and similar) | Entity-level lists | n/a | Company names | Not device-level; no FCC-exhibit product found in one search | [SEARCH-RESULT ONLY], not opened |

### (c) Open-source projects

| Name | What it does | Last activity | Covers | Leaves open | Opened? |
|---|---|---|---|---|---|
| KonradIT/dji-front-companies, https://github.com/KonradIT/dji-front-companies | Daily scan of EAS for one manufacturer's proprietary frequency pairs; table of 24+ FCC IDs across about 11 brands; research paper | Pushed 2026-12-13; 39 stars | Drone relabels for one company. Cited by name in FCC DA 26-742; README lists coverage in The Verge and PCMag and letters from a senator and a House committee | One company, one method. README says the research "concludes". Its scraper imitates a browser's TLS fingerprint to pass the FCC's bot wall | [OPENED] README and code |
| Small scrapers (fccid_downloader, pyFCC, fcc.io) | Per-ID PDF download helpers | 2020 to 2026 | Convenience | No analysis | [SEARCH-RESULT ONLY] |
| Entity-list screens (Mattbusel/us-restricted-parties and others) | Screen names against 1260H, Section 889, Covered List | 2026-12-18 | Names only | Not device-level | [SEARCH-RESULT ONLY] |

GitHub code search for the EAS endpoint returned 29 files; none is a cross-sector similarity or relabel detector.

### (d) Academic work

No paper or dataset found that uses FCC exhibits for relabel or component detection (arXiv, Crossref, two web searches). OpenAlex and Semantic Scholar refused requests today (shared budget exhausted, 429), so this category is under-searched. One lead: a 2022 blog series from the IoT Inspector project on IoT white-labeling [SEARCH-RESULT ONLY].

### (e) Independent developers and hobby projects

| Name | What it does | Last activity | Covers | Opened? |
|---|---|---|---|---|
| FCCID.io, https://fccid.io | Full mirror: 642,031 dated application records, "current through December 18, 2026"; exhibits; grantee pages; a "Related Domains" field derived from applicant contact emails; Japan Giteki search | Live | Lookup and browsing. For the FCC's own example in FCC 26-50 para. 136, the child grantee page shows the parent company's email domain and the declared original FCC ID. The parent page does not list the child (0 mentions): no reverse lookup | [OPENED] 10 pages |
| fcc.report, device.report | Mirrors | Live | Lookup | fcc.report returned a Cloudflare challenge (403) |
| Two third-party engineering notes (nepeat, shapetastic/radar) | Both record, in 2026, that no bulk grants source exists and that EAS returns 403 to non-browser clients | 2026-09 to 2026-10 | Corroborates section 4 | [OPENED] on GitHub |

### (f) Nonprofits, advocacy, journalism

| Name | What it does | Opened? |
|---|---|---|
| DroneXL "FCC filing" beat, https://dronexl.co | Ongoing reporting on drone relabels; cited repeatedly in DA 26-742 | One article [OPENED] |
| The Verge, PCMag, NYT (May 2024) | National coverage of relabeled drones traced through FCC filings | [SEARCH-RESULT ONLY] via repo README, HN and the IPVM letter |
| FDD comment (Aug 2026), https://www.fdd.org/wp-content/uploads/2026/08/FCC_EquipmentAuthorization_FDD.pdf | Urges closing white-labeling loopholes and HBOM/SBOM; a policy ask, not a tool | [OPENED] |
| Carnegie Endowment, Horizon Advisory, Foundation for American Innovation | Filed in ET 21-232 | Filer list [OPENED] via ECFS API; documents 403 |

### (g) Non-U.S.

Japan's MIC technical-conformity search returned 403 to a plain request; FCCID.io republishes it under /giteki/. One Chinese-language and one Japanese-language web search, plus two non-English GitHub searches, returned nothing relevant. INFERENCE: the EU has no central pre-market radio database to mine (self-declaration regime). China SRRC and Korea KC records were not reached.

## 3. Why has nobody done this (cross-sector, in the open)?

| Reason | Test | Result |
|---|---|---|
| Exhibits cannot be collected at scale by an ordinary script | Section 4 | Confirmed. This is the main reason |
| Someone did it, sector by sector | IPVM, one researcher's repo | Confirmed. The cases with a clear "true producer" are taken |
| The rules moved from "who made it" to "where was it made" | Covered List now bans foreign-produced drones, routers, inverters, robots by location | INFERENCE: brand-relabel detection matters less for those categories; production location is not readable from exhibit similarity |
| Legal risk | A covered company filed replies to IPVM in the docket in 2024 (ECFS list) | Real; findings are contested by well-resourced parties |
| No users | FCC cites outsider work in a public notice | Refuted: users exist |
| Dead predecessors | None found; the hobby repo "concluded" after its target was banned outright | n/a |

## 4. Data reality (opened 2026-12-18)

| Source | Result |
|---|---|
| https://apps.fcc.gov/robots.txt, /oetcf/eas/reports/GenericSearch.cfm, /eas/GetApplicationAttachment.html?id=..., /OETLabServices/getFCCIDList | All HTTP 403 "Access Denied" to a plain request. Not worked around |
| https://www.fcc.gov/ecfs/document/... (3 filings), www.fcc.gov/robots.txt | 403 |
| https://publicapi.fcc.gov/ecfs/filings (DEMO_KEY) | 200, JSON; used to list filers in ET 21-232 |
| https://docs.fcc.gov/public/attachments/*.txt | 200; FCC 26-50 is 413,613 bytes |
| https://opendata.fcc.gov/resource/3b3k-34jp.json | 200; 50,153 rows; max date_received 2021-03-22 |
| https://fccid.io/robots.txt | 200; generic agents allowed except listed paths; several named crawlers disallowed |
| https://fccid.io/{FCC ID} and /{grantee} | 200 to plain requests; HTML with grant metadata, contact fields, exhibit list with file names and sizes, confidentiality flags |
| https://fccid.io/{FCC ID}/Test-Report/... (exhibit pages) | 403 "security check", with the text "Need programmatic access? Explore the FCCID.io API". The API has no exhibit endpoint |
| https://fcc.report, https://gov.fccid.io, https://ipvm.com | 403 |
| Internet Archive CDX for fccid.io | Sparse: a January 2025 crawl holding a few PDFs per FCC ID (mostly manuals and letters) |

**Volume (VERIFIED, fccid.io/status):** 46,473 applications in 2025; 44,764 so far in 2026; median 810 a week. INFERENCE from two sample filings (about 15 public exhibits, 0.1 to 5.7 MB each): roughly 10 MB per application, so several hundred GB a year for exhibits.

**Small test on real data.** (1) Internet Archive CDX lists the user manual of the parent FCC ID and of the child FCC ID named in FCC 26-50 para. 136 with the same SHA-1 digest (`BD7NADNC...`): a byte-identical exhibit across two grantees is visible without downloading anything. That link is also declared in the record as a change of ID. (2) For one pair that the FCC's June 9, 2026 release says relied on identical test reports, the public metadata shows different grantees, different contact domains, and test-report sizes of 2.6 MB and 2.7 MB. Metadata alone does not reveal copied test data; the exhibit content is needed, and that is the part that is gated.

**Conclusion (INFERENCE):** the exhibit corpus is lawfully public but not practically collectable by an outsider who respects access controls. The only working outsider tool passes the FCC's bot wall by imitating a browser. The sanctioned alternative is an FCC allowlist request, whose scope (API only, or exhibits too) and availability to an individual are unverified.

## 5. Legal, terms-of-use and ethical risks

- **Accusation risk (high for the original idea, manageable for the wedge).** "Appears relabeled" is an inference. The FCC itself hedges ("appears to be", "tentatively conclude"). The wedge must publish only record-level facts with links.
- **Personal data.** Filings carry named individuals' contact names, email addresses and phone numbers (responsible party, lab contact). A graph keyed on people would republish and link personal data. Key on domains and organizations; do not index individuals.
- **Terms.** FCCID.io API terms (2026-11-03) forbid circumventing account limits or "publication restrictions". No bulk licence for site pages was found. FCC describes its own anti-scraping measures as deliberate.
- **Misuse.** Competitors could use flags to smear rivals; sellers could learn which signals to avoid.

## 6. Demand reality and first five users

Stated need (VERIFIED): FCC 26-50 paras. 136-138 and 172 (no means to find electrically identical siblings; new brand names "could stymie inspections"); IPVM letter of June 5, 2024; CCIA and eBay filings on the lack of bulk access and reverse lookup (as summarized in FCC 26-50 para. 59); FDD comment.

Evidence that outsiders' work is used (VERIFIED): DA 26-742 cites an individual's GitHub repository and trade-press articles as support for a proposed prohibition.

First five users (INFERENCE): (1) FCC OET and Enforcement Bureau staff working Covered List cases; (2) reporters on this beat at The Verge and DroneXL; (3) IPVM's government research team; (4) marketplace trust-and-safety teams preparing for the March 1 and June 1, 2027 FCC ID display dates; (5) product-security testers at consumer organizations who need all sibling brands of a vulnerable device. Today they search EAS or FCCID.io by hand, one ID at a time.

## 7. Still unresolved in December 2026?

Yes (VERIFIED via ECFS API listing to 2026-12-02 and Federal Register API): no order after FCC 26-50 in ET 21-232; white-labeling, HBOM/SBOM and EAS modernization remain proposals. The component rule was published 2026-09-11 (FR doc 2026-18535). The scout's Oct 27, 2026 law-firm alert on the first component-based action was not re-opened.

## 8. Solo feasibility and cost

- Original idea: not feasible within the access rules; storage and compute would be manageable, collection is not.
- Wedge: about 130,000 applications for 2024 to 2026; at one polite request every 4 seconds, about 6 days of crawling metadata pages, then weekly increments of about 1,000. Entity resolution on domains, addresses and agents; RF-fingerprint clustering. About 3 to 4 months to a public version; under $50 a month.
- Main risks: single-source dependency on a private mirror that could block crawling or ship the same feature; false links from shared compliance agents and shared labs (many unrelated small brands use the same agent); the high-value undeclared relabels mostly need exhibit evidence that the wedge cannot collect.

## 9. Recognition and the strongest substantiable headline

Prior coverage is strong and national for drones (The Verge several times, PCMag, NYT 2024). That story has been told. An honest headline for the wedge: "One filing agent, dozens of brands: a public map of which 'different' wireless devices the FCC's own records tie together." A headline of the form "banned gear still on sale under other names" is not substantiable from metadata alone.

## 10. Verdict and reasoning

WOUNDED. Kill tests: (1) existing tool does the core job: partly, by sector (IPVM; the drone repo; FCC staff), not cross-sector; (2) data: fails for exhibits, passes narrowly for metadata; (3) contract dependency: none, but an FCC allowlist or a mirror's tolerance is needed; (4) inherent accusation: avoidable with record-level framing; (5) users: exist; (6) fix shipping: proposed, undated; (7) solo: wedge only.

Key assumption: FCCID.io keeps serving FCC ID metadata pages to ordinary HTTP clients and tolerates a slow crawl, or the FCC grants allowlisted access. If neither holds, this is KILLED. The mirror's owner already shows contact-derived domains and launched a compliance API in late 2026; it could add reverse lineage quickly.

## 11. Re-scored rubric (the wedge)

| Criterion | Score | Reason |
|---|---|---|
| Impact | 3 | Lead generation for a niche; FCC already acts on the clearest cases |
| Gap | 3 | Sector incumbents and a full mirror exist; cross-sector reverse graph is missing |
| Recognition | 3 | National press covered this method for drones; a new-sector finding is needed and is uncertain from metadata |
| Adoption | 4 | No permission needed; FCC and reporters demonstrably use outsider work |
| Sophistication | 3 | Entity resolution and RF-fingerprint clustering; the computer-vision part is gone |
| Feasibility | 3 | About 4 months, low cost, but a fragile single data source |

## 12. What was not checked

IPVM's paywalled pages and any internal FCC tooling; ECFS comment PDFs (403), so who asked for analytics beyond the FCC's own summaries is incomplete; OpenAlex and Semantic Scholar (refused); China SRRC/CCC, Korea KC, Taiwan NCC; whether an FCC allowlist is open to individuals; whether FCCID.io permits bulk crawling (no contact made); commercial vendors' product pages; fcc.report's coverage and terms.

## 13. Search log

- **WebSearch (7 of 7, none refused):** white-label IoT study using FCC filings; IPVM FCC database tool and "electrically identical"; EAS modernization or AI detection announcement 2026; IPVM FCC ID relabel OEM directory; FCC internal photos research dataset; HBOM or white-labeling final rule Nov/Dec 2026; supply-chain intelligence vendors using FCC filings.
- **Firecrawl (4 of 4):** DJI shell companies FCC filings; FCC ID similarity search tool; Chinese: "FCC ID 贴牌 换壳 同一方案 内部照片 比对 查询 白牌 设备 真实制造商"; Japanese: "技適 FCC ID 内部写真 OEM 元 メーカー 特定 中身 同じ 製品 調べ方 ツール".
- **GitHub (14 searches):** repositories: fcc id scraper; fccid; fcc equipment authorization; fcc eas scraper; fcc equipment authorization scraper; fccid.io api; fcc internal photos; white label iot fcc; fcc covered list; 技適; SRRC 型号核准. Code: "GenericSearchResult.cfm"; "OETLabServices"; "ViewExhibitReport.cfm" similarity.
- **Hacker News (12):** FCC equipment authorization; fccid.io; fcc.report; white label FCC ID; IPVM relabel; FCC covered list; DJI shell companies; Skyrover DJI; Eken doorbell; white label doorbell Consumer Reports; relabeled Hikvision; Anzu DJI.
- **Scholarly:** OpenAlex x5 (refused: daily budget exhausted); Semantic Scholar x1 (429); arXiv x9 (no relevant entries); Crossref x4 (nothing relevant).
- **Other APIs:** Federal Register x1; ECFS x5; FCC Socrata x4; data.gov x1 (no usable result); Internet Archive CDX x7.
- **Refused requests (recorded, not worked around):** apps.fcc.gov (robots, search form, attachment, API, KDB page), www.fcc.gov (robots, 3 ECFS documents), fcc.report (2), gov.fccid.io, fccid.io exhibit pages (2), ipvm.com, tele.soumu.go.jp (2), fccid.co (520).
