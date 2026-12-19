# Discovery notes: AI safety and government technology

Scout territory: government use of AI, public-facing digital services, accessibility, identity and fraud in benefit systems, legacy systems, AI oversight capacity.
Date: 2026-12-18. Status: IN PROGRESS (partial save; research still running).

Method note: the shared web-search budget for this run was exhausted for most of the session, so discovery leaned on directly opening primary sources (GAO, Federal Register, section508.gov, GitHub, agency data endpoints) and a small number of searches. Search-only items are marked [SEARCH-RESULT ONLY].

## Early verified facts (to be folded into problems below)

- VERIFIED: DOJ interim final rule published 2026-04-20 (FR Doc. 2026-07663) extends ADA Title II web/mobile compliance dates by one year: entities of 50,000+ population to April 26, 2027; smaller entities and special districts to April 26, 2028. WCAG 2.1 AA standard unchanged. Comment deadline June 22, 2026. https://www.govinfo.gov/content/pkg/FR-2026-04-20/html/2026-07663.htm [OPENED via curl]
- VERIFIED: FY2026 Governmentwide Section 508 Assessment (published 2026-12-11): on average only about 40% of top-viewed public web pages and 41% of top-viewed public electronic documents fully conform; conformance index fell from 1.96 to 1.76 on a 0-5 scale. https://www.section508.gov/manage/section-508-assessment/2026/reading/ [OPENED via WebFetch; numbers to be re-confirmed with curl]
- VERIFIED: OMB's 2025 consolidated federal AI use case inventory repo exists (ombegov/2025-Federal-Agency-AI-Use-Case-Inventory): 3,611 individually reported use cases, 445 high-impact, 56 agency submissions as of 2026-04-13. https://github.com/ombegov/2025-Federal-Agency-AI-Use-Case-Inventory [OPENED via GitHub API]
- VERIFIED: WebAIM Million 2026 covers home pages only (no PDFs); 95.9% of home pages had detectable WCAG failures. https://webaim.org/projects/million/ [OPENED]
- VERIFIED: Alaska court system probate chatbot (AVA): planned three months, ran over a year; test set cut from 91 to 16 questions because human review was too slow. NBC News, 2026-01-03. https://www.nbcnews.com/tech/tech-news/alaskas-court-system-built-ai-chatbot-didnt-go-smoothly-rcna235985 [OPENED]
