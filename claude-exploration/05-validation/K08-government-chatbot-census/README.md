# K08 validation: census of public-facing chatbots on U.S. government websites

Independent re-derivation and stress test of the numbers behind the "chatbot census" wedge.
All work done on 2026-12-18. Evidence labels: **VERIFIED** = source opened or computed today (URL given);
**INFERENCE** = reasoned from verified facts; **SPECULATION** = untested.

Nothing here is an accusation against any body or company. Statements are limited to what a public
page or public file contained on the date given. No chatbot was sent a message. No widget was opened or
clicked. No local government is named anywhere in this folder; only aggregates are stored.

## 1. What was computed

1. Replication of five reported numbers (registry size, GSA file size, federal chat-vendor count,
   federal AI inventory counts, Dutch municipal census).
2. A pilot of the proposed method on a simple random sample of 300 state, county and city `.gov`
   domains: one robots.txt check and one home-page GET per domain, no rendering, no interaction.
3. A calibration of the "plain fetch" blind spot against GSA's rendered scan of federal sites.
4. Tests of six expert objections against the data.

## 2. Data sources (all accessed 2026-12-18)

| Source | URL | Note |
|---|---|---|
| CISA .gov registry, `current-full.csv` | https://raw.githubusercontent.com/cisagov/dotgov-data/main/current-full.csv | 1.46 MB; latest commit 2026-12-18T13:45Z |
| GSA Site Scanning bulk file | https://api.gsa.gov/technology/site-scanning/data/site-scanning-latest.csv | 42.5 MB; scan dates 2026-12-16 and 2026-12-18 |
| GSA Site Scanning documentation | https://github.com/GSA/site-scanning-documentation (data dictionary, `pages/scan_steps.md`, `about/about-the-program.md`) | repo pushed 2026-10-06 |
| OMB 2025 federal AI use case inventory | https://github.com/ombegov/2025-Federal-Agency-AI-Use-Case-Inventory (`Data/2025_individually_reported_AI_use_cases.csv`) | 3.1 MB; repo pushed 2026-05-14 |
| Dutch municipal chatbot census (Codint) | https://codint.nl/onderzoek/chatbot-gemeenten/ | published 2026-12-07, measured 2026-12-04 |
| Stanford RegLab, "Evaluation as Due Process", Admin. L. Rev. 77:4 | https://dho.stanford.edu/wp-content/uploads/ALR.pdf | PDF text read |
| Stanford HAI/RegLab issue brief | https://hai.stanford.edu/assets/files/hai-reglab-issue-brief-blueprint-for-evaluating-ai-public-administration.pdf | PDF text read |
| UC Irvine announcement (city chatbot evaluation) | https://research.uci.edu/?p=35282 | **HTTP 403 to a plain request; no Internet Archive copy.** Text read from an aggregator copy: https://news.spill.org/en/article/uc-irvine-led-research-team-to-develop-evaluation-protocols-tools-for-city-chatbots-263 |
| HTTP Archive technology API, category "Live chat" | https://cdn.httparchive.org/v1/technologies?category=Live%20chat | used only to confirm that a rendered-crawl detection list exists |
| Socrata open-data catalogue search "artificial intelligence inventory" | https://api.us.socrata.com/api/catalog/v1?q=artificial%20intelligence%20inventory&only=datasets | 4 datasets returned |
| A vendor's public home page (to classify what its widget is) | https://textmygov.com/ | describes itself as a text-message platform |

Not obtained: OpenAlex (shared free budget exhausted, "Rate limit exceeded"); Rutgers policy-lab page on a
SNAP chatbot audit (HTTP 406, seen in search results only).

## 3. Method

### 3.1 Replication
- Registry: row count and counts by `Domain type` (`scripts/01_registry_and_gsa.py`).
- GSA: row count; the fields `third_party_service_domains` and `third_party_service_urls` (both lists)
  matched against `scripts/vendors.json` (64 a-priori vendor signature groups, case-insensitive regex).
  A site counts if any pattern matches either field. Counted by `base_domain` (final URL) and `agency`.
  Sensitivity: strict (strong vendor signature), plus weak signatures (vendor code that also serves
  non-chat products), plus self-hosted or generic hostnames containing "chat"/"chatbot".
- OMB inventory: regex `chat[\s-]?bots?\b|virtual\s+(assistant|agent)s?\b|conversational` over all
  fields of each row; narrower and wider variants also reported (`scripts/02_omb_inventory.py`).
- Dutch census, Stanford, UC Irvine: pages or PDFs fetched and read; figures quoted from the text.

### 3.2 Pilot (state, county, city)
- Frame: registry rows with `Domain type` in {City, County, State or territory}: 14,374 domains.
- Sample: 300, simple random, Python `random.Random(20261218).shuffle` of the sorted frame, first 300
  (212 city, 63 county, 25 state or territory).
- Request: honest non-browser User-Agent with a bot token; robots.txt fetched and obeyed for every host
  touched, including redirect targets; 401/403 on robots.txt treated as a refusal and the site skipped;
  one home-page GET (redirect hops followed, max 5); candidates tried in order `https://d/`,
  `https://www.d/`, `http://d/`, `http://www.d/` until a host answers; refusals recorded, never retried.
  No cookies, no JavaScript, no contact page, no interaction (`scripts/03_pilot_fetch.py`).
- Detection (`scripts/04_detect.py`): a signature counts only inside executable embeds (`<script>`,
  `<iframe>`, `<link>` tags, inline script bodies, custom chat elements). Vendor names in visible text
  or ordinary links do not count.
- Confidence intervals: Wilson 95%.

### 3.3 Blind-spot calibration (federal)
GSA loads each federal site in headless Chrome (Puppeteer) and records every outbound request
(VERIFIED, `pages/scan_steps.md`). For each registered `.gov` base domain where that rendered scan saw
a strong vendor signature or a self-hosted chat host, one such URL was fetched once without rendering
and checked for the same signature in the raw HTML (`scripts/06_build_fed_calib_list.py`,
`scripts/05_federal_blindspot.py`). 30 sites listed, 27 returned HTML (2 refused on robots.txt, 1
disallowed).

## 4. Results

### 4.1 Replication

| Claim | Status | Number obtained | Definition |
|---|---|---|---|
| CISA registry lists 17,277 domains | REPRODUCED | 17,277 (9,805 city; 3,069 county; 1,500 state or territory; 1,179 special district; 1,169 federal executive) | rows = distinct domain names |
| GSA bulk file has 29,760 rows | REPRODUCED | 29,760 rows; 12,021 with `live=true`; 17,665 primary scans completed; 11,154 with a non-empty third-party list | one row per scanned site URL |
| 34 federal base domains at 19 agencies load chat-vendor code | PARTLY | 22 base domains / 15 agencies (strict vendor signature); 26 / 17 (plus weak signatures); 33 / 19 (strict plus self-hosted or generic "chat" hostnames); 37 / 20 (all) | the count is a function of the definition; one first-pass match was a false positive (a content-management asset host of a company that also sells chat) and was removed |
| Federal AI inventory: 3,611 rows, 229 mention chatbots | REPRODUCED | 3,611 rows, 41 agencies; 229 rows match the broad regex over all fields (189 for "chatbot" alone; 300 with any "chat" word) | of the 223 matching in name/description fields, 64 are marked Deployed, 95 Pre-deployment, 39 Pilot, 16 Retired |
| Dutch census: 37 of 342 municipalities, 54% registered | REPRODUCED | 37 of 342 (11%); 20 of 37 (54%) in the national Algorithm Register; 35 of 37 say bot/assistant on the first screen; 10 of 37 show a route to a person; 8 of 37 mention AI | home page and contact page, headless browser, chat button clicked, no conversation |

### 4.2 Pilot: 300 state, county and city `.gov` domains, 2026-12-18

| Outcome | Domains |
|---|---|
| Home page returned as HTML | 229 |
| No response (34 of them DNS failures: no website on the domain) | 41 |
| robots.txt request refused (401/403) | 15 |
| robots.txt disallows the generic agent | 6 |
| Home page refused (401/403) | 5 |
| Other HTTP error | 4 |

Of the 229 HTML pages, 23 had under 400 characters of visible text (redirect stubs, placeholder
pages, JavaScript shells), leaving 206 content pages. 18 of 229 ended on a host outside the sampled
domain.

| Static-HTML finding (n = 229 home pages) | k | Share | Wilson 95% |
|---|---|---|---|
| Any strong signature from the a-priori list | 16 | 7.0% | 4.4 to 11.1% |
| ...of which an in-page web chat (excludes text-message prompt widget) | 3 | 1.3% | 0.5 to 3.8% |
| Any strong signature after adding 4 signatures discovered by reading the pilot pages | 20 | 8.7% | 5.7 to 13.1% |
| **In-page web-chat vendor code (strong, a-priori plus discovered)** | **7** | **3.1%** | **1.5 to 6.2%** |
| ...from vendors that market an AI chatbot as the product | 5 | 2.2% | 0.9 to 5.0% |
| Text-message prompt widget (invites the visitor to text keywords; not an in-page chatbot) | 13 | 5.7% | 3.4 to 9.5% |
| Weak signatures (site-builder native chat app 6, help-desk widget 1): pages with a weak hit and no strong hit | 5 | 2.2% | 0.9 to 5.0% |
| Platform chat configuration present in HTML but flagged disabled (2) or state unknown (3) | 5 | | |
| Tag-manager container present | 61 | 26.6% | 21.3 to 32.7% |
| Tag-manager container present and no vendor signature | 57 | 24.9% | 19.7 to 30.9% |
| First-screen wording (AI, bot, human) visible in static HTML for a strong hit | 0 of 20 | | |

Scaled to the 14,374-domain frame as a static lower bound (per sampled domain, k of 300): web-chat
vendor code on about 335 domains (95% interval 163 to 681); AI-chatbot-vendor code on about 240 (103
to 552); text-message prompt widget on about 623 (366 to 1,045). INFERENCE from a single 300-domain
sample.

### 4.3 Blind spot

- VERIFIED (computed): of 27 federal pages where GSA's rendered scan saw chat code, the same signature
  was in the raw HTML of 20: static recall 74% (Wilson 95%: 55 to 87%), i.e. a plain fetch undercounts
  by a factor of about 1.35 (1.15 to 1.81). 4 of the 7 invisible cases had a tag-manager container in
  the HTML.
- VERIFIED (computed): the a-priori list of 64 vendor groups found 3 of the 7 in-page web-chat hits;
  the other 4 came from vendors or plugins that were found only by reading generic "chat" strings.
  Unknown vendors are a second undercount that a rendered crawl does not fix.
- VERIFIED (computed): 26 of 300 sampled domains (8.7%) could not be read at all under the rules
  (robots.txt refused or disallowing, or 401/403). The Dutch census reports that hand checks of 8
  sites that blocked its headless browser found 3 more chatbots (VERIFIED, Codint page), so blocked
  sites are probably not a random subset (INFERENCE).
- Upper bound from tag managers: 57 of 229 pages load a tag-manager container and show no vendor code;
  a widget could be injected on any of them, so the static figure cannot exclude a true rate several
  times higher. The federal calibration suggests the realistic factor is nearer 1.2 to 1.8 (INFERENCE).
- Cost of rendering (INFERENCE, not measured): the static pilot took 151 s and 39.9 MB for 300
  domains with 12 threads; the full registry is about 2.3 GB and 2 to 3 hours. A headless-browser pass
  at 10 to 20 s per page for 17,277 domains times two pages is roughly 100 to 200 browser-hours
  single-threaded, or one to two days on one small 4-core machine: a few dollars of compute per run.
  The cost that matters is engineering time for per-vendor launcher handling and hand validation.
  For scale, GSA documents its own federal scanner at $420,000 and 1.5 FTE a year (VERIFIED,
  `about/about-the-program.md`).

### 4.4 AI chatbot versus live chat versus FAQ widget

- VERIFIED (computed): 0 of 20 strong hits exposed first-screen wording in static HTML. The greeting,
  disclosure and hand-off text load from the vendor after rendering, usually after the launcher is
  clicked.
- VERIFIED (computed): federal strong hits by vendor class: 15 base domains on contact-centre
  platforms that run bots and human agents through the same loader, 8 on bot-first vendors, 1 hybrid
  (two domains carry two classes each). The loader does not reveal which is in use.
- VERIFIED (Stanford article, section on the 25-state audit): the authors say they recognised
  generative AI from an explicit disclaimer in two states, from the absence of preset topics in two
  more, and in all five from how the bot handled harder questions. So two of five generative bots were
  identifiable from a disclaimer; the others needed interface inspection or a conversation.
- VERIFIED (Codint): 8 of 37 Dutch municipal chatbots mention AI on the first screen; 32 further
  municipalities loaded chat software with no bot visible, mostly staff live chat that was closed at
  the Friday-evening measurement time.
- Conclusion (INFERENCE): presence of vendor code can be told from a page load; "chatbot" needs a
  rendered first screen; "AI" can be told without a message only where the first screen or the
  government's own page says so. Otherwise the honest label is "automation type not stated".

### 4.5 What GSA Site Scanning already publishes

- VERIFIED: per scanned federal site URL (one home page per hostname), `third_party_service_domains`,
  `third_party_service_urls`, `third_party_service_count` and `cookie_domains`, captured in headless
  Chrome, refreshed daily, with a bulk CSV and an API. No field labels chat or chatbot services; a
  "library of customer service, analytics third party services" appears only in a list of candidate
  scan ideas (`pages/candidate-scans.md`).
- VERIFIED: the program describes itself as scanning "public federal websites"; policies supported are
  21st Century IDEA and OMB M-23-22; the documentation repository contains a draft wind-down plan.
- INFERENCE: nothing found suggests GSA plans to scan state or local sites, and its stated mandate is
  federal. The scanning engine is open source, so the method is reusable by anyone; the federal slice
  of a chatbot census is a short script over GSA's file, not a project.
- VERIFIED (computed): of 22 federal base domains with a strong hit, the hit is on the apex or `www`
  home page for 9 and only on a subdomain site for 13. GSA sees those because it scans hostnames; a
  census of registered domains' home pages would not.

### 4.6 Other work

- Codint (Netherlands), VERIFIED: one-day national census, home and contact page, headless browser,
  chat opened without conversing, two runs (with and without cookie refusal), 31 municipalities hand
  checked. States it is a single observation; no plan to repeat is stated.
- Stanford RegLab, VERIFIED: found unemployment-insurance chatbots in 25 states through targeted
  web searches of state sites and benefit portals; audited in August 2024 and July 2025 with three questions; 14 of 25 answered the
  simplest one helpfully; five states appeared to use generative AI; notes one state's bot disappeared
  between audits. The November 2026 brief recommends independent third-party evaluation as a
  procurement condition and post-deployment monitoring; it does not announce a census.
- UC Irvine, VERIFIED from an aggregator copy of the 2026-06-01 announcement (original returned 403):
  funding from the Social Science Research Council; three convening days with city technology
  staff from Los Angeles and Orange counties starting June 2026; a public report and shared
  evaluation protocols and tools are promised. Grant size and end date were seen in a search summary
  only. No census is described.
- HTTP Archive, VERIFIED: its public technology list has a "Live chat" category (94 products listed)
  detected in a monthly rendered crawl. INFERENCE: a free query against that dataset would give
  rendered detection for the higher-traffic `.gov` sites, but not for small sites or government-niche
  vendors, which is where most pilot hits were.

## 5. Objections tested

| # | Objection | Verdict | Evidence |
|---|---|---|---|
| 1 | A chat widget is not a chatbot, and a chatbot is not AI | FATAL to any fingerprint-only headline | 13 of 20 pilot hits are a text-message prompt, not a chatbot; 15 of 22 federal domains use contact-centre loaders that serve bots and humans alike; 0 of 20 show first-screen wording in HTML; in the Dutch data 32 sites loaded chat software with no bot against 37 with one |
| 2 | `.gov` domains are not governments, and a home page is not a website | NEEDS_CAVEAT | 41 of 300 domains have no site; 1,500 state domains map to 56 state codes and 800 organization names; 13 of 22 federal hits sit only on subdomains; Stanford found benefit chatbots on program portals |
| 3 | The detector undercounts and overcounts (rendering, blocking, unknown vendors, dormant code) | NEEDS_CAVEAT | static recall 74% (55 to 87%); 8.7% of domains unreadable; a-priori list found 3 of 7; 5 pages carry platform chat config that is disabled or of unknown state; one federal false positive |
| 4 | Absence from an AI inventory proves nothing | FATAL for state and local; NEEDS_CAVEAT federally | the federal inventory has no website field; 4 of 15 agencies with chat code are not in the 41-agency inventory at all; an open-data catalogue search returns AI inventories for two states; rule-based bots may be legitimately out of scope; the Dutch 54% is against a voluntary register |
| 5 | A first-screen audit is a snapshot of one moment and one click | NEEDS_CAVEAT | the Dutch census measured on a Friday evening and says so; routes to a person can appear later; two bots disclosed only in screen-reader code; this pilot could not observe any first screen without interaction |
| 6 | GSA already publishes this | FAILS for state and local; holds for federal | GSA's fields cover federal sites only and label nothing as chat; state, county and city sites are outside its documented scope |

## 6. Definitions a first public version would need

- **Unit**: a registered `.gov` domain in a dated registry snapshot; never "a government".
- **Denominator**: domains that returned an HTML content page; domains with no site, refused requests
  and robots.txt exclusions reported separately, never folded into "no chatbot".
- **Chat-vendor code present**: an executable embed matching a published, versioned signature list,
  with strong and weak tiers and four classes (bot-first vendor, contact-centre platform, human live
  chat, text-message prompt).
- **Chatbot**: only where a rendered first screen shows an automated assistant, with a hand-validated
  sample and a published error rate. Staff live chat, messaging-app buttons, text-message prompts and
  feedback buttons excluded.
- **AI**: only where the first screen, the government's page or its inventory says so; otherwise
  "automation type not stated".
- **Inventory match**: "no entry found by keyword in inventory X, version Y, on date Z", and only for
  jurisdictions that publish an inventory. Never "unreported" or "missing".
- **Coverage statement**: home page (and contact page if added) only, a lower bound, with the measured
  static-versus-rendered recall and the share of unreadable sites printed next to every headline.

## 7. Strongest finding supported today

On 2026-12-18, in a simple random sample of 300 of the 14,374 state, county and city `.gov` domains,
229 returned an HTML home page to a single polite request; 7 of those (3.1%, 95% interval 1.5 to 6.2%)
embedded in-page web-chat vendor code, 5 of them from vendors that sell an AI chatbot, and 13 (5.7%)
embedded a text-message prompt widget that is not an in-page chatbot. Caveat: this is static HTML of
home pages only, with a vendor list known to be incomplete and a measured static recall of about 74%
on federal sites, so it is a lower bound on vendor code and says nothing about whether any bot uses AI,
what it discloses or whether it is in an inventory.

## 8. Feasibility notes

- Volumes are small: 1.5 MB registry, 42.5 MB GSA file, 3.1 MB inventory, about 2.3 GB for a full
  static pass.
- Parsing the public files was reliable. GSA list fields are JSON strings. The regex pass over the 42.5 MB
  file takes under a minute.
- What broke: a vendor-name pattern matched a company's unrelated asset host; a pattern matched news
  links until matching was restricted to executable embeds; JSON-escaped slashes hid a site-builder
  chat app; one platform ships chat configuration on every page with the feature switched off; one
  domain consumed 120 s in timeouts; two scholarly or university pages refused plain requests.
- Hardest step: not crawling but classification. Deciding what a hit is (text prompt, staff chat,
  scripted bot, generative bot) took most of the time and cannot be automated from HTML.
- Ongoing burden: the vendor list needs continual discovery (government-niche vendors, CMS plugins,
  self-built bots); a rendered first-screen pass needs per-vendor launcher code that breaks when
  vendors change markup; each run needs a hand-validated sample before anything is published.

## 9. How to re-run

```
mkdir dl out
curl -sL -o dl/current-full.csv https://raw.githubusercontent.com/cisagov/dotgov-data/main/current-full.csv
curl -sL -o dl/site-scanning-latest.csv https://api.gsa.gov/technology/site-scanning/data/site-scanning-latest.csv
curl -sL -o dl/omb_individual.csv https://raw.githubusercontent.com/ombegov/2025-Federal-Agency-AI-Use-Case-Inventory/main/Data/2025_individually_reported_AI_use_cases.csv
python3 -I scripts/01_registry_and_gsa.py dl out
python3 -I scripts/02_omb_inventory.py dl out
python3 -I scripts/03_pilot_fetch.py sample dl 300 20261218
python3 -I scripts/03_pilot_fetch.py fetch dl/pilot_sample.csv dl/html_pilot dl/pilot_results.csv
python3 -I scripts/04_detect.py dl/pilot_sample.csv dl/pilot_results.csv dl/html_pilot out/pilot_summary.json dl/pilot_rows.csv
python3 -I scripts/06_build_fed_calib_list.py dl
python3 -I scripts/03_pilot_fetch.py fetch dl/fed_calib_list_gov.csv dl/html_fed dl/fed_calib_results.csv
python3 -I scripts/05_federal_blindspot.py dl/fed_calib_list_gov.csv dl/fed_calib_results.csv dl/html_fed out/federal_blindspot.json
python3 -I scripts/07_stress_tests.py dl out
```

Python 3 standard library only. Row-level files (sampled domains, fetched HTML, per-site matches) are
written to `dl/` and are deliberately not part of this folder. Re-running the fetch on another day
will give different counts: sites change, and the registry and GSA files are refreshed daily.

## 10. Files

- `scripts/vendors.json`: signature list (64 a-priori vendor groups, 4 discovered in the pilot and
  flagged as such, tag-manager patterns, platform-config markers).
- `scripts/01` to `07`: as above.
- `outputs/registry_counts.json`, `gsa_summary.json`, `gsa_vendor_counts.csv`,
  `omb_inventory_counts.json`, `pilot_summary.json`, `federal_blindspot.json`, `stress_tests.json`:
  aggregates only.

## 11. Limits of this validation

One sample of 300, one day, one request per domain. No rendering, so no first screen was seen and the
disclosure half of the wedge was not piloted. The federal calibration has 27 sites and is selected on
sites where a rendered scan already found chat code. Vendor classes come from how each vendor markets
its product, not from inspection of any deployment. State inventories were checked only through one
open-data catalogue search. Special districts, tribal governments, school districts and governments
that do not use `.gov` are outside the frame.
