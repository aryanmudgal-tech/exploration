# Discovery notes: Healthcare administration and program integrity

Scout territory: D04 healthcare administration. Date: 2026-12-18. STATUS: PARTIAL DRAFT (work in progress; will be overwritten with the full record).

## Working findings so far (to be expanded)

- Medicare Advantage provider directories: since CY2027 Medicare Plan Finder (live 2026-10-01), MA organizations must publish machine-readable or FHIR JSON provider directory files on publicly accessible contract-level URLs that CMS crawls daily (CMS testing memo 2026-05-08; office hours Q&A 2026-09-16). URL list is held in HPMS (not confirmed public). CMS validates only NPI/name/type against NPPES and address geocoding via Smarty. VERIFIED from CMS PDFs.
- CMS National Provider Directory preview released 2026-04-09 at https://directory.cms.gov (site responds 200). Plan network data not yet included per secondary source.
- Nursing-home ownership / related-party disclosure: CMS indefinitely suspended the 2026-01-01 deadline for the SNF attachment to Form 855A (Booker/Wyden/Warren letter 2026-06-03). VERIFIED.
- Prior-authorization metrics (CMS-0057-F): posted by 2026-03-31; aggregators already exist (The Prior Auth Index, Dataplex). Likely saturated.
- Medicaid provider spending release (2026-02): crowdsourced tools exist (OpenMedicaid etc.); quality contested.
- No Surprises Act IDR: backlog largely cleared, heavily analysed. Likely drop.
- Medicaid work requirements: civic-tech incumbents (Code for America, Civilla, CMS Emmy). Likely drop.
