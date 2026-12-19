# Did the translated hurricane bulletin preserve the warning?

**Start with an offline test suite for bilingual reviewers.** Live emergency alerts are out of scope. There is a public feedback window, but finding a buyer or recurring operational need is uncertain.

## 1–4 · Problem, evidence, workflow and bottleneck

Imagine an advisory cancels a watch for one coast while retaining it elsewhere. The temperatures, times and wind speeds could all survive translation, yet a reader could misunderstand which coast is covered. That is a **hypothetical test case**.

**Verified.** The [March 2026 NWS notice](https://www.weather.gov/media/notification/pdf_2026/pns24-13_updated_spanish_translated_cyclone_text_products_aab.pdf#page=1) solicits comments on experimental Spanish cyclone products through November 30, 2027. [Page 2](https://www.weather.gov/media/notification/pdf_2026/pns24-13_updated_spanish_translated_cyclone_text_products_aab.pdf#page=2) explains that these products use AI and not every one gets prepublication review. [GAO-26-107680](https://www.gao.gov/products/gao-26-107680) covers translation challenges and gaps in project planning. [The meteorological society](https://www.ametsoc.org/ams/about-ams/news/news-releases/piloting-bilingual-scientific-weather-resources-in-english-and-spanish/) describes the decisions bilingual broadcasters face. These sources do not establish a high rate of consequential translation mistakes.

The [Spanish NWS workflow](https://www.weather.gov/translate/about.html?lan=SPA) describes English issuance, automatic translation and distribution. A bilingual forecaster, broadcaster or emergency communicator may be the last person to notice a change in meaning. Verifying it requires identifying the same update, aligning the warning with its geography and judging whether phrasing is acceptable locally. Some products have human involvement. Do not attribute a specific phrase to an algorithm without further evidence.

**Real check.** I paired eight English/Spanish advisories across 2025 and 2026. All 40 summary-field comparisons agreed. In Jerry advisory 18 the [English text](https://www.nhc.noaa.gov/text/refresh/MIATCPAT5%2Bshtml/171739.shtml) says “trough”, the [Spanish headline](https://www.nhc.noaa.gov/text/refresh/MIATASAT5%2Bshtml/141154.shtml) renders “VAGANA” and the [NWS Miami dictionary](https://www.weather.gov/mfl/EngSpaDict) gives “vaguada”. That is a terminology question, possibly a typo. There is no demonstrated safety effect. [Replay and limitations](../checks/README.md).

## 5–7 · Product, customers and available data

**Hypothesis.** The National Hurricane Center translation team, NWS San Juan outreach staff, Spanish-language weather desks and emergency communications trainers could use a weekly list of examples for quality review and regression tests. The output is one aligned evidence sheet per suspect change.

Build an archive reader that compares the English and Spanish versions of the same public advisory. Convert phrases to records with a location, hazard, status, timing and source span. Distinguish starts, continuations, cancellations, partial cancellations and negations. First require matching storm, basin, advisory number including letter suffix, version and time. A missing counterpart is a coverage question. Never infer it was omitted from actual distribution.

| Source | Use and limitation |
|---|---|
| [NHC feeds](https://www.nhc.noaa.gov/mobile/rss.html) · [product identifiers](https://www.nhc.noaa.gov/outreach/presentations/6_NWS_Tropical_Cyclone_Product_Updates_2024_and_Beyond.pdf#page=6) | Collect current advisories. TCPAT and TASAT identify corresponding Atlantic product families, not a particular storm by themselves. Feed slots rotate. |
| [Hurricane archive](https://www.nhc.noaa.gov/data/) · [Melissa index](https://www.nhc.noaa.gov/archive/2025/MELISSA.shtml) | English advisory sequence and controls. Do not assume each historical Spanish counterpart is retained. |
| [Iowa Environmental Mesonet archive](https://mesonet.agron.iastate.edu/nws/text.php) · [API documentation](https://mesonet.agron.iastate.edu/api/1/docs) · [text finder](https://mesonet.agron.iastate.edu/wx/afos/) | Backfill candidate messages, preserve WMO and correction headers. The service warns about nonunique IDs. Historical Spanish coverage remains unverified. |
| [16 retrieved bulletin sources and values](../checks/weather.csv) | Eight convenience pairs. Several original pages rotate. Rebuild a dated archive before publishing a benchmark. |

## 8–9 · Competitive position

| Substitute | What this rules out |
|---|---|
| NWS | [Experimental translation system](https://www.weather.gov/media/translate/Translation_SDD.pdf#page=1), meteorologists and the existing feedback route already produce and review translations. Another translation service is a poor bet. |
| Commercial | [LILT](https://lilt.com/customer-stories/nws) describes adaptive NWS translation and [memoQ](https://docs.memoq.com/current/en/Concepts/concepts-quality-assurance-qa-warnings.html) checks numbers and terminology. A generic numeric checker loses to existing QA. Ask if LILT already tests the hazard and geography tuples. |
| Open source / individual developers | [rOpenSci's rrricanes](https://github.com/ropensci/rrricanes) ingests storm information. [Weblate](https://github.com/WeblateOrg/weblate/blob/main/docs/user/checks.rst) and [translation-checks](https://github.com/lightsoutfactory/translation-checks/blob/main/README.md) cover generic translation mistakes. Reuse the easy checks. |
| Academic | [¿Aviso o Alerta?](https://journals.ametsoc.org/view/journals/bams/103/12/BAMS-D-22-0050.1.xml) studies watch and warning wording. Its audience research is a reason to avoid declaring one regional synonym universally wrong. |
| Nonprofit / media | [AMS bilingual glossary work](https://www.ametsoc.org/ams/about-ams/news/news-releases/piloting-bilingual-scientific-weather-resources-in-english-and-spanish/) and [Climate Central en Español](https://www.climatecentral.org/climate-matters?lang=es) support communicators. They are adjacent resources and potential sources of review expertise. |
| International | [Canada's CAP weather alerts](https://eccc-msc.github.io/open-data/msc-data/alerts/readme_alerts_en/) show a structured alternative to interpreting prose. Where the underlying product already provides reliable structured fields, compare against those first. |

The unresolved question is whether a storm-specific checker can find consequential geographic or status errors that survive vendor QA. A typo and eight numerically clean pairs are far too little evidence to assume it can.

## 10 · Build and cost

**6–9 weeks at 8–10 hours/week, $0–30/month** for modest feed collection, text storage and a static historical viewer. Two weeks on matching versions, two on a deterministic parser for watch and warning sections, two on side-by-side annotations, then up to three weeks on bilingual adjudication and regression tests. A language model can propose links only after the rule-based baseline. Human translation expertise could cost more than hosting. No automated warning generation, release gate or live corrections.

## 11 · First five

Seek two bilingual broadcasters through the [AMS committee](https://www.ametsoc.org/ams/about-ams/news/news-releases/piloting-bilingual-scientific-weather-resources-in-english-and-spanish/), a Spanish-language reporter through Climate Central, a Puerto Rico emergency communications specialist and an NWS or NHC bilingual reviewer through the [public feedback route](https://www.weather.gov/media/notification/pdf_2026/pns24-13_updated_spanish_translated_cyclone_text_products_aab.pdf#page=2). Start with three archived examples and ask each to annotate one more. A survey submission alone is not adoption.

## 12–14 · Release, evidence and failure

Publish a bilingual benchmark showing confirmed discrepancies, correct translations and seeded test mutations in separate sections. Include valid cancellations, revised storm names and diverse regional wording. Report paired coverage across consecutive advisories, confirmed meaningful problems per 100 reviewed pairs, false alarms per analyst-hour, missed cases and independent bilingual agreement. Synthetic substitutions measure the parser only.

**Kill test.** Attempt 100 consecutive advisories across at least three storms. Stop the retrospective project if fewer than 80 pair unambiguously and forward capture would require waiting a season. If two bilingual reviewers find no action-changing examples or existing tools do as well, release a small negative result. Do not manufacture a safety story.
