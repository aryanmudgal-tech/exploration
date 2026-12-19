# Discovery notes: Government accountability and transparency

Scout territory: FOIA and state public-records systems, ethics and financial disclosures, lobbying and influence, campaign finance and political advertising, preservation of public data, inspectors general, legislative transparency. Date: 2026-12-18.

STATUS: WORK IN PROGRESS (partial save). Sections below are being filled in.

Method limitation (important): the shared web-search budget for this run was already exhausted when this scout started, so no general web searches could be run. All evidence below comes from primary-source URLs opened directly (WebFetch or curl) and from live checks of datasets and APIs. Incumbent checks therefore rely on known projects opened by URL plus GitHub repository search, and are weaker than a search-engine sweep would be.

## Early verified data checks (to be folded into problems)

- VERIFIED: NextRequest portals answer an unauthenticated JSON endpoint `/client/requests?page_number=N` with `total_count`, request date, due date, state, department, request text and a `requester_name` field. Checked 2026-12-18: San Francisco 16,818 requests; Los Angeles 68,452; Oakland 122,425; San Diego 46,182; New Orleans 10,375; BART 3,651.
- VERIFIED: requester names were null on the first 100 rows for SF, LA, Oakland, San Diego, but populated on 100 of 100 rows for New Orleans and BART.
- VERIFIED: GitHub has only small NextRequest/GovQA tools (danem/foiatool, 5 stars, last push 2024-09; datamade/govqa-py; biglocalnews/clean-scraper, 11 stars, police files only).
- VERIFIED: two independent FCC political-file projects already exist on GitHub: sh-patterson/fcc-opif-extractor (pushed 2026-12-01) and r0shi/adfall (ran through the 2026 midterms, mothballed 2026-12-10).
- VERIFIED: OpenSecrets API discontinued as of April 15, 2025 (https://www.opensecrets.org/api).
- VERIFIED: OpenOMB (Protect Democracy) mirrors OMB apportionments daily, FY2022 to present (https://openomb.org/about).
- VERIFIED: Oversight.gov is online on 2026-12-18 and now hosts CIGIE itself, with federal reports, state and local reports, open recommendations and IG vacancies.
