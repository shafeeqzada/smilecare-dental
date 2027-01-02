# SmileCare Assumptions

All data is simulated. No real patient data or market research is used.

## Services (PKR, per patient)
| Service | Normal price | Cost | Reason |
|---|---|---|---|
| Cleaning | 4,000 | 900 | Quick and simple |
| Filling | 5,000 | 1,200 | Needs filling material |
| Root Canal | 18,000 | 4,500 | Longer, more skill |
| Braces | 150,000 | 55,000 | Brackets and lab work |
| Whitening | 20,000 | 6,000 | Cosmetic service |

## Branches (per month)
| Branch | Rent | Salaries | Capacity (patients) | Reason |
|---|---|---|---|---|
| Clifton | 400,000 | 1,100,000 | 260 | Largest branch |
| Gulshan | 300,000 | 900,000 | 220 | Medium branch |
| North Nazimabad | 200,000 | 700,000 | 180 | Smallest branch |

## How the data is generated
- Prices vary up to 15% around the normal price each month.
- Patients respond to price using assumed elasticities: Cleaning -0.8, Filling -0.5, Root Canal -0.3, Braces -1.2, Whitening -1.5.
- Normal-price patients: Cleaning 45, Filling 35, Root Canal 20, Braces 8, Whitening 15 (+/-10% noise).
- Three bad rows are added on purpose (missing value, negative price, duplicate).

## Simplifications
- Service costs, rent and salaries stay the same for 2 years.
- All branches have the same patient demand.
- Capacity is only recorded. It does not limit patient numbers.