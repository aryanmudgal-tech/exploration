# K20 second opinion: cross-sector "device family" index from FCC authorization metadata

**Verdict: KILLED as a project (confidence: medium).** Three of the four signals the index was meant to infer from did not work, or were already used, when tested on families the FCC itself has documented. The one signal that works, the declared change of ID, is a lookup table rather than a main project. No stable and lawful bulk source of it was found, and the FCC says it is rebuilding the database that would supply it.

Labels: VERIFIED = opened 2026-12-21, URL given. INFERENCE = my reasoning from verified facts. SPECULATION = untested.

## 1. Existing or in-progress solutions

| Name | What it covers | Last active | What it leaves open | Opened? |
|---|---|---|---|---|
| FCC modernization of its Equipment Authorization System (EAS), DA 26-1223, https://docs.fcc.gov/public/attachments/DA-26-1223A1.txt | The notice says OET is working to modernize EAS. When finished, platforms could check an FCC ID against model names in near real time, and OET will issue a public notice | 2026-11-13 | No date. Does not promise parent-to-child lookup or bulk files | Yes |
| FCCID.io and its API, https://api.fccid.io/ | Full mirror: 642,234 applications, current to 2026-12-21. Child pages print the declared original FCC ID and contact-derived domains | Live; API terms 2026-11-03 | No reverse lookup from parent to children. The API schema has no lineage field | Yes |
| "FCC Product Authorizations" research dataset, Zenodo, https://zenodo.org/records/16814360 (paper: https://arxiv.org/abs/2510.19377) | 347,181 applications, 1981 to 2023-08-11, CC BY 4.0, with address, test firm and frequency-and-power signature. **Missed by the first analyst** | Newest version 2026-07-07 | Only "Original Equipment" filings, so the relabel filings are absent. No contact domains or emission designators | Yes, downloaded |
| KonradIT/dji-front-companies, https://github.com/KonradIT/dji-front-companies | Radio-frequency fingerprints for one manufacturer's drones | 2026-12-13 | One maker. Its README says the frequency scan does not surface the related cameras | Yes |
| cyberthreatgurl/handheld-radio-tracker, https://github.com/cyberthreatgurl/handheld-radio-tracker | Extracts the original FCC ID from change-of-ID filings and records white-label links, for two-way radios | 2026-12-02 (created 2025-12-24) | One sector. **Also missed** | Yes, README and code |
| VulnCheck, "Chinese Implants in the Supply Chain", https://www.vulncheck.com/blog/zbt-darklantern-speakingstone | Hand-traced router brands to one hardware maker using FCC filings, trademarks, hardware address blocks and archived pages | 2026-08-27 | One maker, by hand | Yes |
| IPVM OEM directories, https://ipvm.com/reports/dahua-oem | Video surveillance relabels | 2024 editions seen | Paywalled, one sector | No, search excerpt only |

All rows marked "Yes" are VERIFIED. No academic paper on relabel detection from FCC records was found in OpenAlex, arXiv, Zenodo, DataCite, Dataverse or Hugging Face. Semantic Scholar and NSF returned nothing, which may be an API failure.

## 2. What is already public about the finding

- VERIFIED: the drone story is told; the repository's README lists coverage in The Verge and PCMag, a senator's letter and FCC enforcement.
- VERIFIED: the FCC published the two "copied test report" lists itself: 33 FCC IDs on 2026-06-09 (https://docs.fcc.gov/public/attachments/DOC-422289A1.txt) and 40 on 2026-07-21 (https://docs.fcc.gov/public/attachments/DOC-423255A1.txt).
- VERIFIED: the router white-label story was told by VulnCheck in August 2026.
- New would be a count of declared relabels across all sectors and a parent-to-children table. INFERENCE: change of ID is a lawful, routine procedure (47 CFR 2.933), so a count of it is not a scandal and is weak news.

## 3. Demand

**For**
- VERIFIED: IPVM's letter to the FCC, 2024-06-05, says the information needed to match white-labeled products to a manufacturer is present but that doing so is "impractical" (link in FCC 26-50, para. 216).
- VERIFIED: the FCC reports a CCIA comment that the interface lacks bulk access, reverse lookup and change notification (FCC 26-50, para. 59, https://docs.fcc.gov/public/attachments/FCC-26-50A1.txt). The comment itself was not opened.
- VERIFIED: the FCC says there is no current means to swiftly identify the remaining electrically identical models (para. 137).

**Against**
- These requests ask the FCC to fix its own system. No named organization was found asking for a third-party index.
- INFERENCE: the people who did this work in 2026 (VulnCheck, the drone researcher, FCC staff) relied on teardowns, firmware, schematics and test reports. VulnCheck's clearest link for one brand was a schematic title, which is exhibit content the wedge excludes.
- VERIFIED: marketplaces, the paying users, already have the FCC's own ID API and a commercial API from $29 a month. They need to match a listing to an ID, not to find siblings.

## 4. The data test

### Sources

| Source | Result |
|---|---|
| FCC open data, grantee registrations | Data last updated 2021-03-22 (catalog API). No bulk file of grants found |
| FCC documented API, `getFCCIDList` | A public description lists FCC ID, grantee, address, purpose and grant date, searchable by grantee prefix. An archived response from 2026-07-31 confirms those fields. Today it returned 403 to a plain request. FCC 26-50 says it works from home and office networks, may block data centers, and that high-volume users may ask to be allowlisted |
| FCCID.io API | Free 100 queries a month; $29 for 1,000, $99 for 10,000, $600 for 100,000. Bulk exports "require separate enterprise discussion" |
| FCCID.io pages | robots.txt allows generic agents. After 362 successful page reads (238 distinct pages) in about 12 minutes the site returned a 403, and I stopped. A news page had shown a security check earlier |
| fcc.report, device.report | 403 challenge pages |
| Zenodo dataset | The only stable, openly licensed bulk source. It ends August 2023 and leaves out relabel filings |

Everything in this table is VERIFIED. INFERENCE: the first analyst's stated kill condition was that the mirror stop tolerating a slow crawl and the FCC grant no allowlisted access. The first half is in doubt but not settled: my two workers together made about 30 requests a minute, twice the pace they planned, so the refusal may be a rate limit and a slower crawl is untested.

### Method

I parsed 238 distinct mirror pages, keeping no contact names, emails or phone numbers. Three listed IDs did not resolve.

- **Declared lineage:** 150 randomly ordered IDs, taken from the mirror's first sitemap file (grantee codes 2A222 to 2AD8U), last modified September 2021 to July 2023, and absent from the Zenodo originals.
- **Undeclared families:** 88 IDs from three FCC documents: the two copied-report lists, and the drone and camera group in DA 26-742 (https://docs.fcc.gov/public/attachments/DA-26-742A1.txt).

### Results

| Test | Result |
|---|---|
| Sampled IDs that declare an original FCC ID | 120 of 150 |
| Of those, original held by a different grantee | 114 of 120 |
| Original found in the Zenodo file | 116 of 120 |
| Same test lab as the original | 93 of 116 |
| Camera, router, robot or similar product, by keyword | 19 of 120 |
| **Shared contact domain, first copied-report list** | 0 of 25 cross-grantee pairs |
| **Shared contact domain, second copied-report list** | 6 of 26 pairs. All six come from two domains that appear to belong to compliance or U.S.-agent services (INFERENCE) |
| **Shared contact domain, DA 26-742 group** | 0 of 170 cross-grantee pairs |
| Identical frequency set, DA 26-742 group | 1 of 170 pairs |
| At least one shared non-standard frequency range, DA 26-742 group | Links 7 of 8 grantees; 0 matches among the 218 other pages. The eighth, a camera seller, uses ordinary Wi-Fi bands |
| Background: identical frequency set in random cross-grantee pairs | 1,538 of 11,149 (13.8%) |
| Background: shared domain in random cross-grantee pairs | 9 of 11,149. Six of the nine are two domains whose names indicate test labs |

The 120 of 150 figure is not a prevalence estimate, because the sample was drawn only from IDs with no original filing. In that sitemap file 1,353 of 13,751 IDs in the date window (9.8%) had none.

Within the Zenodo file, for the 116 originals found, a median of 154 grantees share the original's frequency-and-power signature (filings since 2020). Adding the test lab cuts this to 4.5.

### What broke

- **Contact domains** found none of the documented families and mostly surfaced service providers.
- **Test labs** match in the copied-report lists only because the FCC built each list around one lab. That is circular, not evidence.
- **Radio fingerprints** work for proprietary radio links, which is the published drone method. They do not separate ordinary Wi-Fi and Bluetooth products.
- **Emission designators** were parsed on only 8 of 150 sampled pages.
- **Declared lineage** works, because the filer states it.
- Not tested: addresses, filing agents, certification bodies, and whether a child shares its original's domain.

## 5. Timing and durability

- **Already adopted.** VERIFIED: under FCC 26-2 (91 FR, 2026-04-10, https://www.federalregister.gov/documents/full_text/text/2026/04/10/2026-06992.txt), holders of equipment certifications must file foreign-adversary control disclosures. DA 26-1364, released today (https://docs.fcc.gov/public/attachments/DA-26-1364A1.txt), places certifications in Schedule A and says the filing system, FARMS, opens in early 2027. Filings are due within 60 days, or 120 for small entities. The preview asks for holding company and affiliated registration numbers. FCC bureaus will decide what is published. This covers ownership, not device siblings, but it is stronger evidence than a shared domain.
- **Proposed only.** VERIFIED: FCC 26-50 Appendix B would require a signed list of every entity that produced a device, with producers' trade names, plus hardware and software bills of materials. Paragraphs 138 and 172 ask about disclosing electrically identical products and brand names, possibly confidentially. Reply comments arrived around 2026-09-28. No order was found.
- **Dated events.** VERIFIED: marketplace FCC ID display begins 2027-03-01 and 2027-06-01 (erratum, https://docs.fcc.gov/public/attachments/DOC-424161A1.txt).
- INFERENCE: the FCC could make this redundant within 12 to 24 months. FCCID.io could do so sooner, since it already displays the declared links.

## 6. Risks

- One private mirror supplies the core data, and it sells access.
- Shared agents and labs would create false families, linking unrelated companies to alleged evaders.
- The families people care about are the undeclared ones, which this design mostly cannot see.
- Filings contain personal contact details that must be stripped.

## 7. Verdict

**KILLED** as a cross-sector inferred index. **What still stands** is a parent-to-children table of declared changes of ID, with links to the filings and no inference. It is a few weeks of work at most and is best given away: as a feature request to FCCID.io, as a comment to the FCC on reverse lookup supported by the figures above, or as an addition to the open Zenodo dataset.

| Criterion | Score | Reason |
|---|---|---|
| Impact | 2 | Saves lookup time for a small niche; misses undeclared relabels |
| Gap | 2 | Only the reverse lookup is missing, and the mirror could add it |
| Recognition | 2 | The strong stories are already told; declared relabeling is lawful |
| Adoption | 3 | No permission needed to use it, but no one was found waiting for it |
| Sophistication | 2 | The clustering fails its test; what remains is parsing and a join |
| Feasibility | 2 | Cheap to build, but current data has no dependable lawful bulk source |

Weighted: **2.10**, against 3.34 for the leader.

Strongest headline supportable today: "In a sample of 150 FCC IDs with no original filing, 120 were declared copies of already certified devices."

## 8. What was not checked

- Whether a slower crawl of the mirror is tolerated, or what its enterprise export costs (no contact made).
- Whether the FCC allowlists individuals, and whether its API works from an ordinary browser.
- The text of the 2026 CCIA, eBay, Horizon Advisory and Foundation for American Innovation comments (the FCC comment site refused requests in the first review).
- IPVM's paid pages; the SentinelOne LABScon talk on Chinese cameras (bot check); NBER paper w34603 on Wi-Fi equipment (title only).
- Radio registries in China, Korea and Taiwan; Kaggle.
- Vendor product pages: one search surfaced no product that maps relabels through FCC filings, which is not proof.

## 9. Search log

- **WebSearch, 7 of 8 (one extended):** white-label order; vendor relabel tools; EAS modernization contract; 2026 white-label investigations; IPVM tracker; academic change-of-ID studies; think-tank and job-ad demand.
- **Firecrawl, 3 of 3:** reverse-lookup tool; rebranded-device database; the same in Chinese.
- **GitHub, 13 searches (one over the limit of 12):** FCC ID repositories from 2025 and 2026, covered-list and camera OEM tools, and two code searches.
- **Repositories and APIs:** OpenAlex, Zenodo, Dataverse, DataCite, Hugging Face, arXiv, Semantic Scholar, NSF, Hacker News, Federal Register, FCC comments, FCC open data, USAspending (no matching contract), Internet Archive. The data.gov address returned "Not Found".
- **Refused, not worked around:** apps.fcc.gov (robots.txt, API, API document), fcc.report, device.report, sentinelone.com, fccid.io (one news page, then one device page).
