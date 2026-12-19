# Discovery notes: National security and supply-chain resilience

Scout territory: export controls, foreign influence, critical-infrastructure security, the defense industrial base, critical minerals and pharmaceuticals, maritime and undersea infrastructure, cyber resilience of local governments. Date: 2026-12-18.

**What I found and how I searched.** The shared web-search budget was already exhausted when this scout started; only one search call succeeded during the whole session. Discovery therefore ran on direct reads of primary sources: GAO product pages (which carry recommendation-status comments dated into mid-2026), the Federal Register API (used as a discovery index for 2026 rules, RFIs and notices), agency data endpoints loaded with curl, and a handful of organization pages. This had one benefit and one cost. Benefit: every "acknowledged by" claim below that is marked [OPENED] comes from a primary document, and most are from 2026. Cost: the incumbent check is much thinner than the brief asked for. Where I name an incumbent from prior knowledge without opening it this session, it is marked [NOT OPENED, scout's prior knowledge]. Treat every "gap" score as provisional until the next stage runs the searches listed under Observations.

The strongest own-discovery finding is the FCC equipment-authorization problem (D12-02): in 2025-2026 the FCC expanded its Covered List from a few named companies to whole product categories (foreign-produced drones, routers, power inverters, robots) plus component-level bans, and its own July 2026 order asks how to detect relabeled equipment and how to modernize a database that outside researchers have asked it to open up. The seed leads mostly held up as real problems but several are now being worked on by the government itself (AFIDA portal and proposed rule, Section 117 dashboard) or sit in commercially saturated ground (export-control evasion, defense supplier mapping).

Label key: VERIFIED = I opened a source that states it. INFERENCE = my reasoning from verified facts. SPECULATION = plausible, untested.

## Problems

### D12-01. Foreign ownership of U.S. farmland: the federal record is self-reported, late and not independently verified
- **Origin:** seed lead
- **Problem in plain terms:** USDA's Agricultural Foreign Investment Disclosure Act (AFIDA) data is the only national record of foreign-held farmland. It depends on owners filing a form. GAO found the collection process flawed, the data not sufficiently verified, and errors in the published numbers. States that now restrict foreign land purchases, and CFIUS agencies reviewing land near sensitive sites, rely on it anyway.
- **Concrete example:** VERIFIED: GAO found the largest China-associated holding was counted twice in data through 2021. A fall-2023 USDA data match flagged 655 likely non-filers. (GAO-24-106337 product page.)
- **Who has acknowledged it:**
  - GAO, "Foreign Investments in U.S. Agricultural Land: Enhancing Efforts to Collect, Track, and Share Key Information Could Better Identify National Security Risks", GAO-24-106337, Jan 18, 2024, https://www.gao.gov/products/gao-24-106337 [OPENED]. Six recommendations; four still open per status comments dated June-August 2026.
  - USDA, proposed rule "Agricultural Foreign Investment Disclosure Act of 1978", 91 FR 38315, June 25, 2026, https://www.federalregister.gov/documents/2026/06/25/2026-12808/agricultural-foreign-investment-disclosure-act-of-1978 [OPENED, full text scanned]. USDA itself cites the GAO audit and a 2022 letter from 130 members of Congress, and proposes electronic filing, a geospatial map of each holding, more ownership detail and higher penalties.
  - USDA, reopening of comment period, Nov 27, 2026 (comments to Dec 11, 2026), https://www.federalregister.gov/documents/2026/11/27/2026-24143/agricultural-foreign-investment-disclosure-act-of-1978 [OPENED via API].
  - Earlier ANPRM: "AFIDA: Revisions to Reporting Requirements", Dec 29, 2025, https://www.federalregister.gov/documents/2025/12/29/2025-23830/agricultural-foreign-investment-disclosure-act-revisions-to-reporting-requirements [listed by FR API; not read].
- **Still unresolved as of late 2026?** Partly. VERIFIED: GAO status comments say that as of July-August 2026 there was no data-sharing agreement with DOD, the revised handbook had not been provided, verification procedures awaited the new regulations, and secondary-owner reporting covered only four countries. VERIFIED: USDA launched an online filing portal (press release dated Jan 22, 2026 is linked from the FSA page; portal at https://afida.landmark.usda.gov/, Login.gov). VERIFIED: the rule is still only proposed. VERIFIED: the newest annual report linked on the FSA annual-reports page covers holdings as of December 31, 2023. I could not confirm whether the public "internet database" Congress required exists yet; GAO said in July 2026 that it had not verified the portal.
- **How professionals handle it today:** VERIFIED (GAO): paper forms filed at county FSA offices, keyed in by staff, limited verification. INFERENCE: state agriculture departments and attorneys general enforcing state restrictions work from AFIDA extracts, county deed records and tips; reporters file records requests and clean the spreadsheets by hand.
- **Why it remains unresolved:** Funding (VERIFIED: USDA estimated $36.7 million for the full system and had received about $1 million for FY2024), a self-reporting design with no independent check, opaque ownership chains (LLCs, leases, tiers of parents), and a rulemaking that is not final.
- **Can software from an outsider help?** Partly. An outsider cannot fix collection, but could audit it: match published AFIDA holders against open parcel and corporate-parent data to find likely non-filers and stale or duplicate entries, state by state. That is what USDA's own one-off data match did. It cannot see leases or unrecorded interests, and false positives would be accusations, so output has to be framed as leads for verification.
- **Public data and access:**
  - AFIDA annual report through Dec 31, 2023 (PDF), https://www.fsa.usda.gov/sites/default/files/2024-12/AFIDAYR2023ReportwithPageNumbers.pdf [CHECKED: link present on FSA document page; file not downloaded].
  - AFIDA annual-reports index, https://www.fsa.usda.gov/programs-and-services/economic-and-policy-analysis/afida/annual-reports [CHECKED: HTTP 200 with browser user agent; reports 1978-2023 listed; no spreadsheet link found on the pages I parsed]. Holder-level spreadsheets have been posted in past years [NOT CHECKED this session].
  - Federal Register API for the rulemaking, https://www.federalregister.gov/api/v1/documents.json [CHECKED: works, no key].
  - County parcel data: free statewide in some states, otherwise commercial aggregators [NOT CHECKED].
  - GLEIF legal-entity parent relationships, SEC EDGAR subsidiary exhibits, state business registries [NOT CHECKED; scout's prior knowledge].
- **Existing solutions found (first pass):**
  - USDA AFIDA filing portal, https://afida.landmark.usda.gov/ : filing; public search capability unconfirmed.
  - Investigate Midwest reporting and data on AFIDA errors [NOT OPENED, scout's prior knowledge]: journalism, not a verification system.
  - National Agricultural Law Center tracker of state foreign-ownership laws [NOT OPENED, scout's prior knowledge]: law, not holdings.
  - Commercial parcel and entity-resolution vendors [NOT OPENED]: sell the ingredients, not the audit.
- **Gap hypothesis:** INFERENCE: nobody outside USDA publishes an independent, reproducible estimate of AFIDA's error and non-filing rate. The proposed geospatial requirement will not cover the existing stock of holdings for years.
- **Possible product angle:** An open "AFIDA audit" for a few states with free parcel data: entity resolution from deed/parcel owners to ultimate parents, comparison with AFIDA, a ranked list of discrepancies with evidence trails, and distance-to-sensitive-site calculations.
- **Who would use it:** State agriculture departments and attorney-general offices enforcing state land laws; congressional agriculture staff; GAO analysts; agricultural reporters; farm-policy nonprofits.
- **News hook:** Farmland ownership by foreign adversaries is a live bipartisan issue; a rule is pending; a measured non-filing rate would be new.
- **Biggest kill risk:** USDA's portal plus final rule may deliver a public database first; ownership chains may be unresolvable from open data; defamation risk from false matches; an existing newsroom dataset I could not check this session.
- **Scores (1-5):** impact 3 (policy salience high, direct harm diffuse) / gap 3 (government is mid-fix; independent audit absent as far as I could see) / recognition 4 / adoption 3 (state enforcers could use leads; they will want verification) / sophistication 4 (entity resolution plus geospatial) / feasibility 3 (state-by-state parcel access).

### D12-02. FCC "Covered List" enforcement: relabeled equipment and banned components are hard to spot in the equipment-authorization record
- **Origin:** own discovery
- **Problem in plain terms:** Every radio-emitting device sold in the U.S. needs an FCC equipment authorization. Since 2022 the FCC has refused authorization to equipment from listed companies, and in 2025-2026 it extended the ban to whole categories of foreign-produced devices and to devices containing listed companies' chips or modules. The ban is only as good as the FCC's ability to know who really made a device and what is inside it. Devices are relabeled, share an FCC ID across brand names, and the authorization database was not built for this kind of analysis.
- **Concrete example:** VERIFIED (Wiley alert, Oct 27, 2026): on Oct 22, 2026 the FCC's engineering office blocked a dashboard camera and a wireless video transmitter because they contained a HiSilicon (Huawei subsidiary) chip, enforcing a component restriction that took effect Oct 13, 2026. The same alert says there is no authoritative, complete list of entities whose components trigger the prohibition, and that the FCC's published subsidiary list is more than a year stale.
- **Who has acknowledged it:**
  - FCC, Third Report and Order and Third Further Notice, FCC 26-50, ET Docket 21-232, adopted July 22, 2026, https://docs.fcc.gov/public/attachments/FCC-26-50A1.txt [OPENED, text scanned]. Section IV.B "White Labeling" asks how to stop relabeled covered equipment from being authorized and whether the rules for "electrically identical" devices and change-of-ID are being abused. Section IV.O is titled "Data Analytics Capability and need for modern EAS database" and says many commenters urged modernization, citing a June 2024 IPVM submission.
  - Federal Register summary of the same proposal, Aug 7, 2026, https://www.federalregister.gov/documents/2026/08/07/2026-16197/protecting-against-national-security-threats-to-the-communications-supply-chain-through-the [OPENED]. Lists white labeling, hardware and software bills of materials, and database modernization among the proposals.
  - FCC Covered List page, https://www.fcc.gov/supplychain/coveredlist [OPENED via curl]. Shows category-wide entries: foreign-produced UAS and critical components (Dec 22, 2025, updated several times in 2026), foreign-produced routers (Mar 23, 2026), foreign-produced power inverters and advanced robotic devices (July 28, 2026).
  - Wiley Rein client alert, "Covered List Roundup...", Oct 27, 2026, https://www.wiley.law/alert-Covered-List-Roundup-FCC-Takes-Steps-to-Weed-Out-Equipment-with-Prohibited-Components-Grants-First-Robotics-Waiver [OPENED].
  - IPVM, NDAA-compliant video surveillance list, https://ipvm.com/reports/ndaa-compliant-list-2022 [SEARCH-RESULT ONLY; page returned 403]. Search snippet says relabeled Dahua/Hikvision products are also banned and many sellers do not disclose the relationship.
- **Still unresolved as of late 2026?** Yes. VERIFIED: the white-labeling, bill-of-materials and database measures are proposals (comments were due Sept 8 and Sept 21, 2026). The first component-based enforcement action was in October 2026.
- **How professionals handle it today:** INFERENCE from the order and the alert: applicants self-certify; certification bodies review paperwork; FCC staff act on specific devices after the fact; importers and retailers do their own supplier diligence; trade press investigates individual product lines by hand. I did not verify the internal FCC workflow.
- **Why it remains unresolved:** Technical difficulty (identity of the true producer is not a field in the record), a legacy database, a fast-growing rule set, self-certification incentives, and no complete list of covered subsidiaries and component makers.
- **Can software from an outsider help?** Partly, possibly substantially. The authorization record is public and includes, per device, grantee, test lab, and exhibits such as external and internal photos and test reports (some exhibits are confidential for a period or permanently). SPECULATION: similarity analysis across exhibits (shared circuit-board photos, duplicated test reports, chip markings read from internal photos, shared grantee addresses and agents) could surface likely relabels and devices containing listed chips. It cannot see confidential schematics or parts lists, and anything it flags is a lead, not a finding.
- **Public data and access:**
  - FCC Equipment Authorization System search, https://apps.fcc.gov/oetcf/eas/reports/GenericSearch.cfm [CHECKED: form loads, HTTP 200; a scripted POST to the results endpoint returned 403, so automated access needs care and may be blocked]. No bulk download that I could find; that absence is the subject of the IPVM comment the FCC cites.
  - FCC Covered List, https://www.fcc.gov/supplychain/coveredlist [CHECKED: HTML table, updated Dec 2, 2026].
  - FCC orders as text, https://docs.fcc.gov/public/attachments/FCC-26-50A1.txt [CHECKED: 413 KB].
  - Third-party mirrors of FCC ID records exist [NOT CHECKED; terms unknown].
- **Existing solutions found (first pass):**
  - IPVM (paid trade publication): manual relabel investigations and compliance lists for video surveillance; not cross-sector, not open [SEARCH-RESULT ONLY].
  - FCC EAS itself: lookup by FCC ID or grantee; no analytics.
  - Law-firm alerts and commercial restricted-party screening vendors: entity lists, not device-level evidence [NOT OPENED].
  - I could not run searches for academic or open-source work on FCC-exhibit similarity. This is the main unchecked risk.
- **Gap hypothesis:** INFERENCE: device-level, cross-sector detection of relabeling and banned components from public authorization exhibits does not exist in open form; the one visible incumbent covers one sector behind a paywall. The need grew sharply in 2026 because the ban now covers routers, drones, inverters and robots.
- **Possible product angle:** An open index of FCC authorizations with exhibit fingerprints (image and document similarity, OCR of chip markings), a graph linking FCC IDs, grantees, labs and brand names, and evidence pages a reporter or compliance officer can check by eye.
- **Who would use it:** Importers, retailers and marketplace compliance teams facing new FCC ID display duties; state and local procurement officers; reporters covering the Covered List; think-tank and congressional staff; possibly FCC and certification-body staff as a lead source.
- **News hook:** "Banned" equipment still on sale under other names, shown with photos from the FCC's own files, in the year the ban reached home routers and drones.
- **Biggest kill risk:** Access (scripted queries blocked; internal photos confidential for many devices); FCC modernizes its own database or mandates bills of materials; an existing tool I could not search for; legal exposure if a flagged company disputes a match.
- **Scores (1-5):** impact 4 / gap 3 (one sector-specific paid incumbent; open cross-sector tool not found, search incomplete) / recognition 4 / adoption 3 / sophistication 5 (large-scale image and document forensics, entity graph) / feasibility 3 (data access is the uncertainty).

### D12-03. Nobody has an inventory of foreign-made equipment already installed on the U.S. power grid
- **Origin:** own discovery
- **Problem in plain terms:** A 2026 executive order declared an emergency over foreign-adversary equipment in the bulk-power system. DOE now has to work out which equipment is covered, where it already sits, and how to find out who really owns a supplier. Its request for information asks the industry these questions directly, which shows the government does not hold the answers.
- **Concrete example:** VERIFIED: DOE's RFI asks what data sources or third-party services are used to identify foreign ownership or control of suppliers, how accurate and costly they are, and how to "identify, inventory, isolate, monitor, or replace" covered items (wording from the order as quoted in the RFI). The FCC separately added foreign-produced power inverters to its Covered List on July 28, 2026.
- **Who has acknowledged it:**
  - DOE, "Securing the United States Bulk-Power System", request for information, Sept 9, 2026, https://www.federalregister.gov/documents/2026/09/09/2026-18370/securing-the-united-states-bulk-power-system [OPENED, full text scanned]. Cites Executive Order 14421 of Aug 26, 2026. Sections cover existing equipment and mitigation, covered foreign entities, remote access and firmware practices.
  - FCC Covered List entry for foreign-produced power inverters, https://www.fcc.gov/supplychain/coveredlist [OPENED].
  - DOE proposed rule on distribution transformer standards, June 15, 2026 (context on transformer supply), https://www.federalregister.gov/documents/2026/06/15/2026-11971/energy-conservation-program-energy-conservation-standards-for-distribution-transformers [listed by FR API; not read].
- **Still unresolved as of late 2026?** Yes. VERIFIED: DOE was still gathering information in autumn 2026 (responses requested by Oct 9, 2026). No inventory rule located.
- **How professionals handle it today:** Not verified. INFERENCE: utilities hold their own asset registers; regulators see aggregate filings; market-share figures come from paid industry research.
- **Why it remains unresolved:** No reporting requirement for equipment origin; supplier ownership is opaque; equipment is spread over thousands of owners; definitions of "covered" are still being written.
- **Can software from an outsider help?** Partly, and only for the slices where public data names the manufacturer. SPECULATION: wind turbines (federal turbine database), distributed solar inverters (national lab dataset of installed systems), and possibly transformer import flows (trade statistics) could support state-level exposure estimates. Utility-scale inverters, relays and control systems are not in public data.
- **Public data and access:**
  - LBNL "Tracking the Sun" distributed-solar dataset, https://emp.lbl.gov/tracking-the-sun [NOT CHECKED: page returned 403 to both fetch methods; whether it still lists inverter manufacturer per system is from prior knowledge].
  - USGS/LBNL U.S. Wind Turbine Database API [NOT CHECKED: my test query returned an empty body].
  - EIA Form 860 generator data [NOT CHECKED].
  - Regulations.gov docket DOE-2026-HQ-2026-1123 (public comments on the RFI) [NOT CHECKED].
- **Existing solutions found (first pass):** None opened. Paid energy-market research firms and commercial supply-chain mappers are the obvious incumbents [NOT OPENED]. Incumbent check incomplete.
- **Gap hypothesis:** SPECULATION: an open, method-transparent estimate of installed foreign-adversary equipment by state and utility does not exist, and public comment files on the RFI would show who is asking for one.
- **Possible product angle:** Exposure atlas built only from public manufacturer-level datasets, with explicit coverage limits, plus structured extraction of the RFI comment docket.
- **Who would use it:** State energy offices and utility-commission staff, rural co-op associations, energy reporters, congressional staff.
- **News hook:** A declared national emergency over equipment nobody has counted.
- **Biggest kill risk:** Public data covers too small a share of the equipment to be meaningful; paid incumbents already sell this; DOE produces its own inventory.
- **Scores (1-5):** impact 4 / gap 3 (unverified) / recognition 4 / adoption 2 / sophistication 4 / feasibility 2.

### D12-04. Small governments and water utilities lost subsidized cyber support, and help is opt-in
- **Origin:** seed lead (MS-ISAC, water utilities)
- **Problem in plain terms:** Tens of thousands of small cities, counties, school districts and water systems have little or no security staff. The main shared-service body for them moved to paid membership when federal funding ended, the federal grant program reached its last funded year, and free federal scanning reaches only those who sign up.
- **Concrete example:** VERIFIED: CIS's FAQ says DHS funding ended after Sept 30, 2025 and MS-ISAC became fee-based on Oct 1, 2025, with budget-scaled tiers (prices not published). VERIFIED: CISA's grant page describes the FY2025 round ($91.7 million) as the program's fourth year of a four-year, $1 billion appropriation.
- **Who has acknowledged it:**
  - Center for Internet Security, MS-ISAC membership FAQ, https://www.cisecurity.org/ms-isac/ms-isac-membership-faq [OPENED]; MS-ISAC page, https://www.cisecurity.org/ms-isac [OPENED].
  - CISA, State and Local Cybersecurity Grant Program page, https://www.cisa.gov/cybergrants/slcgp [OPENED]. Silent on reauthorization.
  - GAO, "Critical Infrastructure Protection: EPA Urgently Needs a Strategy to Address Cybersecurity Risks to Water and Wastewater Systems", GAO-24-106744, Aug 1, 2024, https://www.gao.gov/products/gao-24-106744 [OPENED]. About 170,000 water systems; cyber improvements voluntary; EPA withdrew its 2023 assessment requirement after legal challenge. Two recommendations still open in 2026 (legal authorities; peer review of the self-assessment tool, planned for late 2026).
  - GAO High-Risk List (GAO-25-107743), "Ensuring the Cybersecurity of the Nation", https://files.gao.gov/reports/GAO-25-107743/index.html [OPENED, first part]: 764 related recommendations not fully implemented.
  - EPA Inspector General report on drinking-water system vulnerabilities (2024) [NOT OPENED: the old OIG URL now redirects to a generic page].
- **Still unresolved as of late 2026?** Yes for funding and authority. VERIFIED: fee model in place; water recommendations open. Not verified: how many members MS-ISAC lost, and whether Congress extended the grant program.
- **How professionals handle it today:** VERIFIED: CISA offers free vulnerability and web-application scanning to governments and critical infrastructure on request by email (https://www.cisa.gov/cyber-hygiene-services [OPENED]); CIS still publishes free benchmarks and advisories. INFERENCE: state "whole-of-state" programs, managed service providers and cyber insurance questionnaires fill the rest unevenly.
- **Why it remains unresolved:** Funding, no mandate for water systems, workforce shortage, and an opt-in model that misses the least capable organizations.
- **Can software from an outsider help?** Partly. Tools exist in abundance; the shortage is people and money. One measurable piece is public: which local governments use a .gov domain and basic email and web protections, since CISA publishes the registry. VERIFIED: the registry lists 9,805 city, 3,069 county, 1,179 special-district and 80 school-district domains (17,277 rows in total, Dec 18, 2026), against roughly 90,000 local governments nationally (that total is from prior knowledge, not opened).
- **Public data and access:**
  - CISA .gov registry, https://raw.githubusercontent.com/cisagov/dotgov-data/main/current-full.csv [CHECKED: 1.46 MB CSV with domain, type, organization, city, state, security contact].
  - CISA Known Exploited Vulnerabilities feed [NOT CHECKED].
  - EPA public water system inventory [NOT CHECKED].
- **Existing solutions found (first pass):** CISA Cyber Hygiene (free, opt-in) [OPENED]; CIS/MS-ISAC (now paid) [OPENED]; commercial security-rating vendors and nonprofit scan-notification services [NOT OPENED]. Searches for existing public scorecards of local-government domains could not be run.
- **Gap hypothesis:** INFERENCE, weak: a neutral, public, passive-measurement census of local-government and school-district web and email hygiene, usable by state CISOs to target outreach, may not exist. Many adjacent products do.
- **Possible product angle:** Passive (DNS and TLS only, no intrusive scanning) census joined to the Census of Governments, with state-level dashboards and a private notification channel.
- **Who would use it:** State CISOs and whole-of-state program staff, county IT associations, state municipal leagues, reporters.
- **News hook:** What happened to small-town cyber defense after the federal subsidy ended.
- **Biggest kill risk:** Saturation; naming-and-shaming harms the people it is meant to help; passive signals are weak proxies for real risk.
- **Scores (1-5):** impact 4 / gap 2 / recognition 3 / adoption 3 / sophistication 2 / feasibility 4.

### D12-05. No current public record of cyber incidents hitting schools and local governments
- **Origin:** own discovery
- **Problem in plain terms:** There is still no federal incident-reporting rule in force for critical infrastructure, and the best-known public tracker for school incidents stopped updating. Officials and reporters cannot say how many local governments or districts were hit this year without assembling it from news and vendor reports.
- **Concrete example:** VERIFIED: the K12 SIX incident map page says it covers 1,619 incidents from 2016 to 2022 and was last updated Feb 13, 2023; newer intelligence is a member benefit.
- **Who has acknowledged it:**
  - DHS/CISA, notice of revised town-hall schedule for the CIRCIA rulemaking, May 26, 2026, https://www.federalregister.gov/documents/2026/05/26/2026-10417/town-hall-meetings-to-provide-input-on-cyber-incident-reporting-for-critical-infrastructure-act [OPENED via API]. The proposed rule dates from April 4, 2024; in 2026 CISA was still taking input on scope and burden.
  - K12 Security Information eXchange, https://www.k12six.org/map [OPENED].
  - GAO-24-106744 (above) on water-sector incidents [OPENED].
- **Still unresolved as of late 2026?** Yes for the federal rule as of May 2026 (no final rule appeared in my Federal Register queries through Dec 18, 2026; INFERENCE). Even when final, reports to CISA are confidential, so a public record would still not exist.
- **How professionals handle it today:** INFERENCE: state CISOs learn of incidents by phone and news; reporters rely on vendor annual counts and leak-site monitoring; state breach-notification portals list some incidents.
- **Why it remains unresolved:** Nobody's job to publish; victims have incentives to stay quiet; reporting law not in force; public trackers depend on volunteer or vendor effort.
- **Can software from an outsider help?** Partly. An automated, sourced registry built from state breach-notification portals, local news, public meeting records and leak-site listings is feasible. Completeness will be unknowable and attribution errors are a risk.
- **Public data and access:** State attorney-general breach portals (several states) [NOT CHECKED]; local-news and meeting-minutes sources [NOT CHECKED]; K12 SIX historical map [CHECKED: not downloadable from the page].
- **Existing solutions found (first pass):** K12 SIX map (stale) [OPENED]. Vendor and research trackers of public-sector ransomware exist (several security firms, a university dataset, open leak-site monitors) [NOT OPENED, scout's prior knowledge]. I expect this space to be more crowded than I could confirm.
- **Gap hypothesis:** INFERENCE, weak: an open, continuously updated, per-incident dataset limited to U.S. local governments and school districts, with sources and outage duration, may be missing since the school tracker lapsed.
- **Possible product angle:** Source-linked incident registry with entity resolution to government units, service-outage duration extracted from public statements, and state rollups.
- **Who would use it:** State CISOs, school-technology associations, municipal insurers and risk pools, legislators' staff, reporters.
- **News hook:** The national incident-reporting law passed in 2022 is still not in force.
- **Biggest kill risk:** Existing commercial and volunteer trackers; low sophistication; legal sensitivity of naming victims.
- **Scores (1-5):** impact 3 / gap 2 / recognition 3 / adoption 4 / sophistication 2 / feasibility 4.

### D12-06. Police just received counter-drone powers, but drone activity data is fragmented and mostly free text
- **Origin:** own discovery (prompted by the seed mention of drone incursions)
- **Problem in plain terms:** A 2026 rule lets state and local police run counter-drone detection and mitigation after training. They still lack a real-time, networked feed of who is flying where, and the public record of sightings is a quarterly spreadsheet of narrative text.
- **Concrete example:** VERIFIED: the FAA's July-September 2026 sightings file has 568 rows and four columns (date, state, city, summary); each summary is an all-caps narrative naming the facility, aircraft type, altitude and which police agency was notified.
- **Who has acknowledged it:**
  - GAO, "Drones: Actions Needed to Better Support Remote Identification in the National Airspace", GAO-24-106158, June 6, 2024, https://www.gao.gov/products/gao-24-106158 [OPENED]. Two of four recommendations open: DHS's app for law enforcement (no update received by GAO as of Jan 2026) and FAA's path to real-time networked location data (tied to a beyond-line-of-sight rule not final as of May 2026).
  - DOJ and DHS, interim final rule "Counter-UAS Authority for State, Local, Tribal, and Territorial Law Enforcement and Correctional Agencies", July 6, 2026, https://www.federalregister.gov/documents/2026/07/06/2026-13609/counter-uas-authority-for-state-local-tribal-and-territorial-law-enforcement-and-correctional [OPENED via API]. Implements the SAFER SKIES Act.
  - DOT/FAA, proposed rule to let fixed-site facilities request drone flight restrictions (Section 2209), May 6, 2026, https://www.federalregister.gov/documents/2026/05/06/2026-08943/designation-restrict-the-operation-of-unmanned-aircraft-in-close-proximity-to-a-fixed-site-facility [OPENED via API].
  - FAA sightings page, https://www.faa.gov/uas/resources/public_records/uas_sightings_report [OPENED via curl]: more than 100 reports near airports each month.
- **Still unresolved as of late 2026?** Partly. VERIFIED: FAA built a registration-lookup interface for authorized users and briefed police in March 2026; real-time networked data remains open.
- **How professionals handle it today:** INFERENCE: agencies buy detection sensors, use the new FAA lookup for registration data, and read FAA spreadsheets or vendor reports for trends.
- **Why it remains unresolved:** Broadcast-only Remote ID has short range; network Remote ID was dropped from the original rule; privacy and spectrum limits; many agencies are new to the subject (GAO).
- **Can software from an outsider help?** Partly, on the historical and planning side only. Structuring a decade of FAA narratives (location, altitude, aircraft, evasive action, responding agency) and joining them to facility and airspace data is straightforward. Real-time detection needs hardware and legal authority.
- **Public data and access:** FAA sightings spreadsheets, quarterly, through Sept 2026, e.g. https://www.faa.gov/uas/resources/public_records/uas_sightings_report/FY26_Q4_UAS_Sightings.xlsx [CHECKED: 58 KB, downloaded and parsed]. Military-base incursion data is not public.
- **Existing solutions found (first pass):** FAA's own interface for authorized users (GAO) ; commercial detection networks and university analyses of the sightings data [NOT OPENED, scout's prior knowledge]. Search not run.
- **Gap hypothesis:** INFERENCE, weak: a clean, geocoded, open version of the sightings record probably exists only in scattered academic work. Value to newly authorized agencies is modest.
- **Possible product angle:** Structured, geocoded sightings database with per-airport and per-facility trend baselines for agencies writing counter-drone plans.
- **Who would use it:** Police aviation and emergency-management units preparing for the new authority, airport operations staff, reporters.
- **News hook:** Police counter-drone powers are new in 2026 and the first uses will draw scrutiny.
- **Biggest kill risk:** Thin problem (the hard part is sensors, not analysis); sightings are unverified pilot reports; prior academic datasets.
- **Scores (1-5):** impact 3 / gap 3 / recognition 3 / adoption 3 / sophistication 2 / feasibility 5.

### D12-07. Foreign-agent disclosures are public, but the substance is locked in PDFs (low confidence)
- **Origin:** own discovery
- **Problem in plain terms:** DOJ's Foreign Agents Registration Act site publishes who registered and for which foreign principal as structured data. What agents were paid, whom they contacted and what they distributed sits inside filed PDF statements. Anyone tracking foreign lobbying has to read them one by one or rely on a third party's manual coding.
- **Concrete example:** VERIFIED: the FARA API returns structured registrant records (a registration dated Dec 11, 2026 was the newest), and the bulk page offers four files: registrants, registrant documents, short forms, foreign principals. None of the four carries payment or contact detail (INFERENCE from file names and prior knowledge; I did not open the zip contents).
- **Who has acknowledged it:**
  - DOJ FARA bulk-data page, https://efile.fara.gov/ords/fara/f?p=API:BULKDATA [OPENED via curl].
  - Federal Register lists several DOJ information-collection revision notices that mention FARA, June 11 and April 10, 2026 (e.g. https://www.federalregister.gov/documents/2026/06/11/2026-11751/agency-information-collection-activities-proposed-ecollection-ecomments-requested-revision-of-a) [listed by FR API; not read].
  - Earlier acknowledgments (DOJ Inspector General audit of FARA enforcement, 2016; DOJ rulemaking on FARA regulations; 2025 changes in enforcement posture) are from prior knowledge and were NOT OPENED this session.
- **Still unresolved as of late 2026?** Unclear. The data format is as described; I could not check whether DOJ's 2026 form revisions add structured fields.
- **How professionals handle it today:** INFERENCE: reporters and researchers read PDFs; a nonprofit money-in-politics database and a subscription newsletter code some of it by hand.
- **Why it remains unresolved:** Legacy forms, many filed as scans; nobody's job at DOJ to structure them; nonprofit trackers have limited staff.
- **Can software from an outsider help?** Yes technically (document extraction is tractable); the question is whether incumbents already do it well enough.
- **Public data and access:** FARA API, https://efile.fara.gov/api/v1/Registrants/json/Active [CHECKED: JSON, no key]; bulk registrant-documents index, https://efile.fara.gov/bulk/zip/FARA_All_RegistrantDocs.csv.zip [CHECKED: 3.3 MB, last modified Dec 18, 2026].
- **Existing solutions found (first pass):** OpenSecrets Foreign Lobby Watch, https://www.opensecrets.org/fara [NOT OPENED: fetch tool is blocked from this domain]; a subscription foreign-lobbying newsletter and think-tank trackers [NOT OPENED, scout's prior knowledge].
- **Gap hypothesis:** SPECULATION: complete, current, machine-extracted contact-level data (who met which official, when, for whom) may not be openly available. The incumbent could not be inspected, so this may be wrong.
- **Possible product angle:** Extraction pipeline from supplemental statements to a contact-and-payment graph, with page-image evidence links and accuracy audits.
- **Who would use it:** Investigative reporters, congressional ethics and oversight staff, think-tank researchers.
- **News hook:** Foreign-influence enforcement has been in flux since 2025.
- **Biggest kill risk:** OpenSecrets already provides it; this is extraction work that many teams can do; weak evidence of a current struggle.
- **Scores (1-5):** impact 3 / gap 2 / recognition 4 / adoption 4 / sophistication 3 / feasibility 4.

### D12-08. Foreign influence operations and AI content farms: the known-site lists are closed, and federal monitoring shrank
- **Origin:** seed lead
- **Problem in plain terms:** Fake local-news sites and AI-generated content farms keep multiplying. The most complete list is held by a commercial rater and is not openly published. Several federal units that tracked foreign campaigns were closed or cut in 2025.
- **Concrete example:** VERIFIED: NewsGuard's tracking page, updated Dec 10, 2026, counts 6,032 AI content-farm news sites in 16 languages and says the domain list is available on request to institutions, not posted.
- **Who has acknowledged it:**
  - NewsGuard AI Tracking Center, https://www.newsguardtech.com/special-reports/ai-tracking-center/ [OPENED].
  - Information Laundromat (lead-generation tool for shared site infrastructure and content; logos of the Alliance for Securing Democracy, Institute for Strategic Dialogue, University of Amsterdam and a European media fund), https://informationlaundromat.com/ [OPENED]. Focus stated as Russian state media mirrors.
  - The 2025 closures (State Department counter-foreign-influence office, ODNI Foreign Malign Influence Center, FBI task force, CISA election-security work) are from prior knowledge; the State Department page returned 403 and nothing else was opened. Treat as NOT VERIFIED this session.
- **Still unresolved as of late 2026?** Yes on the evidence opened (site count still growing; list closed). Federal capability status not verified.
- **How professionals handle it today:** INFERENCE: newsroom verification desks and election officials rely on vendor alerts, a few research labs' reports, and ad hoc domain forensics.
- **Why it remains unresolved:** Platform data access narrowed, federal units closed, research groups under legal and funding pressure, and the cost of creating sites fell with generative AI.
- **Can software from an outsider help?** Partly. Detection of newly registered impostor news domains from certificate-transparency logs and site fingerprints is feasible; attribution to a foreign state is not something an outsider should claim.
- **Public data and access:** Certificate-transparency logs, DNS and page content [NOT CHECKED]; GDELT (used by the Laundromat) [NOT CHECKED].
- **Existing solutions found (first pass):** NewsGuard (commercial, gated list) [OPENED]; Information Laundromat (tool; maintenance status unclear) [OPENED]; research labs and threat-intelligence firms publishing campaign reports [NOT OPENED]. Search for open domain lists could not be run.
- **Gap hypothesis:** INFERENCE, weak: an open, evidence-linked, continuously updated list of AI-generated and impostor U.S. local-news sites may not exist.
- **Possible product angle:** Open registry of impostor and machine-generated local-news domains, each with reproducible evidence (shared infrastructure, generated-text artifacts, copied mastheads), and no state attribution.
- **Who would use it:** Local newsrooms, state election offices' communications staff, ad-tech brand-safety teams, academic researchers.
- **News hook:** Election-cycle impostor news with federal monitors gone.
- **Biggest kill risk:** Existing academic lists and commercial incumbents; misclassifying a real small outlet; adversarial evasion; politicization.
- **Scores (1-5):** impact 4 / gap 3 (unverified) / recognition 4 / adoption 4 / sophistication 4 / feasibility 3.

### D12-09. Foreign money to universities (Section 117): access improved in 2026; under-reporting is the remaining problem
- **Origin:** seed lead
- **Problem in plain terms:** Universities must report foreign gifts and contracts above a threshold. For years the data was hard to use. The Education Department now runs a public dashboard and a new filing portal, so the access problem is largely being solved by the government. Whether institutions report completely is still not independently checked.
- **Concrete example:** VERIFIED: https://www.foreignfundinghighered.gov/ serves a page titled "Section 117 Foreign Gift and Contract Public Transparency Dashboard"; its script bundle includes a spreadsheet-export library and a login flow.
- **Who has acknowledged it:**
  - Education Department, information-collection notice "Foreign Gifts and Contracts Disclosures", Apr 15, 2026, https://www.federalregister.gov/documents/2026/04/15/2026-07304/agency-information-collection-activities-comment-request-foreign-gifts-and-contracts-disclosures [OPENED]. Describes the move to a new, more user-friendly portal at the address above.
  - Follow-up notice June 29, 2026, https://www.federalregister.gov/documents/2026/06/29/2026-13078/agency-information-collection-activities-submission-to-the-office-of-management-and-budget-for [listed by FR API; not read].
- **Still unresolved as of late 2026?** Partly. Access: largely addressed. Completeness: not verified either way this session.
- **How professionals handle it today:** INFERENCE: compliance officers file through the portal; reporters and congressional staff download the data and compare against news and tax filings by hand.
- **Why it remains unresolved:** Self-reporting, definitional disputes, limited enforcement staff.
- **Can software from an outsider help?** Partly: cross-checking against other public records (grant databases, state-level disclosures, foreign funders' own announcements) is possible but the dashboard removes the easy win.
- **Public data and access:** Dashboard, https://www.foreignfundinghighered.gov/ [CHECKED: JavaScript app loads; data endpoints not identified; older ed.gov Section 117 page returned 403].
- **Existing solutions found (first pass):** The Department's dashboard [CHECKED]; think-tank and advocacy analyses [NOT OPENED].
- **Gap hypothesis:** Small. Possibly an independent completeness audit.
- **Possible product angle:** Under-reporting detector that reconciles Section 117 entries with other public funding records.
- **Who would use it:** Congressional education-committee staff, higher-education reporters, university compliance offices.
- **News hook:** Foreign funding of elite universities remains politically charged.
- **Biggest kill risk:** Government dashboard already covers the main need; matching external records is noisy.
- **Scores (1-5):** impact 3 / gap 2 / recognition 3 / adoption 3 / sophistication 3 / feasibility 4.

### D12-10. The Defense Department cannot see most of its foreign suppliers (real, but not an outsider's problem to solve)
- **Origin:** seed lead
- **Problem in plain terms:** DOD estimates more than 200,000 suppliers feed its programs. It has little visibility below the top tiers, and the public procurement database says almost nothing about where goods are made.
- **Concrete example:** VERIFIED: GAO reports that DOD's supplier-visibility efforts are uncoordinated and limited, and that requiring country-of-origin data by contract is untested.
- **Who has acknowledged it:** GAO, "Defense Industrial Base: Actions Needed to Address Risks Posed by Dependence on Foreign Suppliers", GAO-25-107283, July 24, 2025, https://www.gao.gov/products/gao-25-107283 [OPENED]. All three recommendations open; DOD comments dated July 2026 point to a new Supply Chain Risk Management Integration Cell with target dates in August-September 2026.
- **Still unresolved as of late 2026?** Yes per GAO status (open as of the latest comments).
- **How professionals handle it today:** VERIFIED (GAO): program-by-program data calls and separate tools. INFERENCE: commercial supply-chain mapping subscriptions.
- **Why it remains unresolved:** Suppliers resist disclosure, cost, no contractual requirement, no single owner inside DOD until recently.
- **Can software from an outsider help?** No, for the core problem. The needed data is contractor-held. Public procurement data lacks origin fields (GAO). Commercial incumbents with paid trade data already sell to DOD.
- **Public data and access:** USAspending and FPDS (no reliable origin data per GAO) [NOT CHECKED this session].
- **Existing solutions found (first pass):** Several well-funded commercial supply-chain intelligence firms [NOT OPENED, scout's prior knowledge]. A related oversight-side idea (spare-parts price history) is already in another scout's notes as D01-05.
- **Gap hypothesis:** None for an independent developer.
- **Possible product angle:** None recommended.
- **Who would use it:** Not applicable.
- **News hook:** Strong topic, no independent angle.
- **Biggest kill risk:** Needs contractor data and contracts.
- **Scores (1-5):** impact 5 / gap 1 / recognition 3 / adoption 1 / sophistication 4 / feasibility 1.

## Leads checked and dropped
- **AI-chip export-control evasion and smuggling:** Dropped as saturated and data-gated. VERIFIED: BIS issued an interim final rule on remote access to advanced semiconductors on Nov 19, 2026 that makes data centers, foundries and exporters do ownership due diligence on customers (https://www.federalregister.gov/documents/2026/11/19/2026-23529/addressing-remote-access-to-advanced-semiconductors). That is know-your-customer and ownership tracing, the core business of established firms; useful shipment-level trade data is paid. No distinct open-data role found. Searches for 2026 capacity findings on BIS could not be run.
- **GPS jamming and spoofing monitoring:** Dropped as already served. VERIFIED: GPSJam (https://gpsjam.org/about) has run since July 2022 on aircraft-reported navigation accuracy. Other spoofing trackers exist per prior knowledge [NOT OPENED].
- **Undersea-cable incidents:** Dropped; no outsider role identified. VERIFIED only that the FCC finalized further submarine-cable licensing rules on Nov 16, 2026 (https://www.federalregister.gov/documents/2026/11/16/2026-23255/review-of-submarine-cable-landing-license-rules-and-procedures-to-assess-evolving-national-security). Vessel-tracking firms cover incident monitoring [NOT OPENED].
- **Drone incursions near military bases:** No public data on base incursions; folded the civil-side piece into D12-06.
- **Counterfeit or obsolete defense parts (GIDEP):** Dropped; the reporting system is restricted to government and industry participants per prior knowledge (the site returned no readable content). No public data.
- **Shipbuilding and munitions bottlenecks:** Dropped; capacity and workforce problems, not software.
- **Sole-source spare-parts pricing:** Already covered by another scout (D01-05 in gov-spending-waste.md).
- **Pharmaceutical dependency mapping:** Already covered by another scout (D05-09 in public-health-data.md, which records a strong incumbent). New fact only: OMB issued an RFI on domestic and near-shore manufacturing of essential medicines on Sept 25, 2026 (https://www.federalregister.gov/documents/2026/09/25/2026-19646/request-for-information-domestic-and-near-shore-manufacturing-of-essential-medicines-on-the-aspr-86).
- **Critical-mineral dependency mapping:** Not researched in depth; dropped on prior knowledge that federal and international agencies and think tanks publish extensive mineral-dependency data and that bottlenecks are physical. Not verified this session.
- **Research security tooling for universities:** Dropped; an NSF-funded research-security center exists (https://www.secure-center.org/, title only loaded) and commercial screening tools serve this market per prior knowledge.
- **Semiconductor ban in federal procurement (FAR, effective Dec 23, 2027):** Noted (https://www.federalregister.gov/documents/2026/02/17/2026-03065/federal-acquisition-regulation-prohibition-on-certain-semiconductor-products-and-services). Corporate compliance problem served by commercial vendors; overlaps the component-identification part of D12-02.
- **Federal Internet-of-Things inventories (GAO-25-107179):** Real but internal to agencies; no outsider role.
- **HIFLD Open (public infrastructure map layers):** The public hub address returned 404 and the DHS page now describes only the restricted version. Shutdown details not verified; belongs to the disaster or infrastructure scouts.
- **Open-source software maintained from adversary countries, and the vulnerability-database backlog:** Could not open any source; not reported as problems.

## Observations
1. **Search budget.** Only one web search ran. Before any of these goes forward, the next stage should search for: open or academic tools doing FCC-exhibit similarity or relabel detection; newsroom or university AFIDA audits; the current state of OpenSecrets' foreign-lobbying data; public scorecards of local-government domain security; open lists of AI-generated local-news sites; any published inventory of foreign-made grid equipment.
2. **The territory is commercially saturated where a paying customer exists.** Export-control screening, supplier mapping, sanctions and ownership tracing are sold to banks, exporters and DOD by well-funded firms. Gaps appear only where the user is an oversight body, a small government, a newsroom or the general public.
3. **2026 produced a wave of "who is covered?" rules.** FCC category-wide Covered List entries (drones Dec 2025, routers Mar 2026, inverters and robots July 2026), the FCC component ban (effective Oct 13, 2026), DOE's bulk-power emergency order (Aug 26, 2026), the BIS remote-access rule (Nov 2026), the AFIDA proposal (June 2026), and police counter-drone authority (July 2026). Each one turns on identifying the real producer or owner behind a public filing. That is the recurring technical problem in this territory, and D12-02 is the instance with the richest public evidence.
4. **Government is closing some gaps itself.** AFIDA has a filing portal and a proposed geospatial requirement; Section 117 has a public dashboard; FAA built a registration lookup for police. Ideas that only improve access to these records are at risk.
5. **Source quality.** GAO product pages show recommendation status with comments dated into 2026 and are the fastest way to test "still unresolved". The Federal Register API needs no key and returns abstracts and full text. Several agency sites (usda.gov press pages, ed.gov, FCC search results, LBNL, GAO search and RSS) refuse scripted requests, which matters for any pipeline built on them.
6. **Accusation risk is structural here.** Most product angles flag a named company or landowner as possibly foreign-linked. Any build needs evidence pages and "lead, not finding" framing from the first version.

## Sources consulted
Opened and read (fetch tool or curl):
- https://www.gao.gov/products/gao-24-106337
- https://www.gao.gov/products/gao-24-106158
- https://www.gao.gov/products/gao-25-107283
- https://www.gao.gov/products/gao-24-106744
- https://www.gao.gov/products/gao-25-107179
- https://www.gao.gov/high-risk-list
- https://files.gao.gov/reports/GAO-25-107743/index.html (first 100,000 characters)
- https://www.fsa.usda.gov/resources/economic-policy-analysis/afida
- https://www.fsa.usda.gov/programs-and-services/economic-and-policy-analysis/afida/annual-reports
- https://www.fsa.usda.gov/documents/foreign-holdings-us-agricultural-land-december-31-2023
- https://www.federalregister.gov/documents/2026/06/25/2026-12808/agricultural-foreign-investment-disclosure-act-of-1978 (full text)
- https://www.federalregister.gov/documents/2026/11/27/2026-24143/agricultural-foreign-investment-disclosure-act-of-1978 (abstract)
- https://www.federalregister.gov/documents/2026/09/09/2026-18370/securing-the-united-states-bulk-power-system (full text)
- https://www.federalregister.gov/documents/2026/08/07/2026-16197/protecting-against-national-security-threats-to-the-communications-supply-chain-through-the (full text)
- https://www.federalregister.gov/documents/2026/07/06/2026-13609/counter-uas-authority-for-state-local-tribal-and-territorial-law-enforcement-and-correctional (abstract)
- https://www.federalregister.gov/documents/2026/05/06/2026-08943/designation-restrict-the-operation-of-unmanned-aircraft-in-close-proximity-to-a-fixed-site-facility (abstract)
- https://www.federalregister.gov/documents/2026/05/26/2026-10417/town-hall-meetings-to-provide-input-on-cyber-incident-reporting-for-critical-infrastructure-act (abstract)
- https://www.federalregister.gov/documents/2026/11/19/2026-23529/addressing-remote-access-to-advanced-semiconductors (abstract)
- https://www.federalregister.gov/documents/2026/04/15/2026-07304/agency-information-collection-activities-comment-request-foreign-gifts-and-contracts-disclosures (full text)
- https://www.federalregister.gov/documents/2026/09/25/2026-19646/request-for-information-domestic-and-near-shore-manufacturing-of-essential-medicines-on-the-aspr-86 (abstract)
- https://www.federalregister.gov/documents/2026/02/17/2026-03065/federal-acquisition-regulation-prohibition-on-certain-semiconductor-products-and-services (abstract)
- https://docs.fcc.gov/public/attachments/FCC-26-50A1.txt
- https://www.fcc.gov/supplychain/coveredlist
- https://apps.fcc.gov/oetcf/eas/reports/GenericSearch.cfm (form only)
- https://www.wiley.law/alert-Covered-List-Roundup-FCC-Takes-Steps-to-Weed-Out-Equipment-with-Prohibited-Components-Grants-First-Robotics-Waiver
- https://www.cisecurity.org/ms-isac
- https://www.cisecurity.org/ms-isac/ms-isac-membership-faq
- https://www.cisa.gov/cybergrants/slcgp
- https://www.cisa.gov/cyber-hygiene-services
- https://raw.githubusercontent.com/cisagov/dotgov-data/main/current-full.csv
- https://www.k12six.org/map
- https://www.faa.gov/uas/resources/public_records/uas_sightings_report
- https://www.faa.gov/uas/resources/public_records/uas_sightings_report/FY26_Q4_UAS_Sightings.xlsx
- https://efile.fara.gov/ords/fara/f?p=API:BULKDATA
- https://efile.fara.gov/api/v1/Registrants/json/Active
- https://www.foreignfundinghighered.gov/
- https://www.newsguardtech.com/special-reports/ai-tracking-center/
- https://informationlaundromat.com/
- https://gpsjam.org/about
- https://www.dhs.gov/gmo/hifld

Attempted, not readable (403, 404, timeout, blocked or empty): usda.gov press release and afida-compliance pages; sites.ed.gov/foreigngifts; projects.propublica.org/rx-inspector; opensecrets.org/fara; epaoig.gov report page; GAO search, topic listing and RSS; huntedlabs.com/blog; emp.lbl.gov/tracking-the-sun; ipvm.com report page; state.gov statement; hifld-geoplatform.hub.arcgis.com; nvd.nist.gov news page; secure-center.org and gidep.org (titles only).
