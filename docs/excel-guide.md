# Excel Guide (Module 5)

Workbook script se banti hai: `python3 src/build_excel.py`
→ `defence_analytics.xlsx` (binary hai, repo mein nahi jaati; script hi
proof hai, kabhi bhi dobara bana lo).

## Sheets
| Sheet | Kya hai |
|---|---|
| README | Workbook ka parichay, TIV wali chetaavni |
| SupplierShares | `data/supplier_shares.csv` as-is, source URL ke saath |
| ExportsProduction | Exports + production FY2013–14 → FY2025–26 |
| Budget | Total budget + capital outlay FY2023–24 → FY2026–27 |
| Summary | Formula-driven KPIs (neeche) |
| Charts | Native Excel line + bar chart, raw sheets se linked |

## Summary formulas (type kiye number nahi, sab linked)
- Russia share 2011–15 / 2021–25: `=SupplierShares!C2`, `=SupplierShares!C6`
- Exports pehla/aakhri saal: `=ExportsProduction!B2`, `=ExportsProduction!B13`
- Exports growth (×): `=B5/B4` → 56.0×
- Exports % of production: `=100*B5/B7` → 21.6%
- Capital share of budget: `=100*Budget!C5/Budget!B5` → 27.9%

Raw data badlo to Summary aur Charts khud badal jayenge — yahi Excel proof
hai jo interview mein dikhana hai. Pivot banana ho to SupplierShares par
Insert → PivotTable: Rows = period, Columns = supplier,
Values = share_of_india_imports_pct (wahi table jo
`data/derived/supplier_share_pivot.csv` mein hai).
