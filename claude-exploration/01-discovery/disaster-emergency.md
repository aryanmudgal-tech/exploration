# Discovery notes: Disaster preparedness and emergency response

Scout territory: D06, disaster preparedness and emergency response. Date: 2026-12-18. Status: IN PROGRESS (skeleton saved early; problems are filled in below as research proceeds).

## Early data checks (kept so partial progress survives)

- VERIFIED: OpenFEMA `IpawsArchivedAlerts` v1 responds without a key. 4,888,880 records on 2026-12-18; newest record sent 2026-12-17T21:05Z (about one day of lag). Each record carries the full CAP XML (`originalMessage`), sender, cogId, `info` blocks and `searchGeometry`. URL: https://www.fema.gov/api/open/v1/IpawsArchivedAlerts [CHECKED]
- VERIFIED: OpenFEMA `DeclarationDenials` v1 responds without a key. 1,316 records; newest request dated 2026-11-20 with a status date of 2026-12-02. Fields include request date, status date, status (for example "Turndown"), programs requested (IA/PA/HM), incident type, tribal flag. URL: https://www.fema.gov/api/open/v1/DeclarationDenials [CHECKED]

## Problems

(to be filled)

## Leads checked and dropped

(to be filled)

## Observations

(to be filled)

## Sources consulted

(to be filled)
