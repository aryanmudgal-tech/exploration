# Discovery notes: Government efficiency, waste, procurement and spending

Scout territory: government efficiency and waste; federal and state procurement and spending; grants oversight; defense acquisition pricing; improper payments; audit follow-up. Date: 2026-12-18. STATUS: PRELIMINARY SAVE (research in progress; this file is overwritten with the full record at the end).

## Problems (preliminary stubs)

### D01-01. Single-audit findings are not used for subrecipient risk; repeat findings persist
- VERIFIED: GAO-27-108450 (2026-11-10) reviewed 96 single audits from the Federal Audit Clearinghouse and found recurring state deficiencies in subrecipient risk assessment, monitoring, management decisions and subaward reporting. https://www.gao.gov/products/gao-27-108450 [OPENED]
- VERIFIED: GAO-25-107315 (2025-03-26) analysed 3,680 single audit findings (2022-2024); about 36 percent tied to incomplete subaward reporting, weak subrecipient monitoring, or no eligibility vetting. https://www.gao.gov/products/gao-25-107315 [OPENED]
- VERIFIED (data): api.fac.gov/findings responds with DEMO_KEY; about 229,159 finding rows; fields include is_repeat_finding, is_material_weakness, is_questioned_costs, prior_finding_ref_numbers, auditee_uei. [CHECKED 2026-12-18]

### D01-02. Limitations-on-subcontracting ("pass-through") on set-aside contracts cannot be monitored
- VERIFIED: SBA OIG Report 26-19 (2026-09-30) consolidated eight OIG reports; recurring inability to interpret, monitor and enforce the rule; more than $107 billion a year in set-asides. https://www.oversight.gov/sites/default/files/documents/reports/2026-09/SBA%20OIG%20Report%2026-19%20-%20Consolidated%20OIG%20Findings%20on%20Subcontracting%20Limitation%20Concerns%20for%20Set-Aside%20Awards.pdf [OPENED, PDF text extracted]
- VERIFIED (data): USAspending API spending_by_award with subawards=true and set_aside_type_codes filter returns subaward rows for 8(a) contracts. [CHECKED 2026-12-18]

### D01-03. Sole-source spare-parts price history is scattered and contractor-facing
- VERIFIED: DIBBS rejects plain automated requests (WAF "Request Rejected"). [CHECKED 2026-12-18]
- Incumbents seen: HigherGov, CLEATUS, SAM Search, Haystack Gold (all vendor-facing).

(more to follow)
