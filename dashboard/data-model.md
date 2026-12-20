# Dashboard Data Model (Module 6)

Power BI mein ye 4 tables import hongi (CSV se, ya SQLite se — dono ka
data ek hi hai). Koi table jodna (relationship) zaroori nahi hai kyunki
har visual ek hi table se banta hai; saal/period filter ke liye chhoti
dimension tables neeche di hain.

## Tables
| Table | Source file | Grain | Key columns |
|---|---|---|---|
| SupplierShares | data/supplier_shares.csv | 1 row = period × supplier | period, supplier, share_of_india_imports_pct |
| ImportPosition | data/india_import_position.csv | 1 row = period | period, global_import_share_pct, global_rank |
| ExportsProduction | data/exports_production.csv | 1 row = financial year | financial_year, defence_exports_crore, indigenous_production_crore |
| Budget | data/defence_budget.csv | 1 row = financial year | financial_year, total_budget_crore, capital_outlay_crore |

## Dimension tables (Power BI mein "Enter data" se banao)
- **DimPeriod**: 2011-15, 2016-20, 2021-25 → SupplierShares[period] aur
  ImportPosition[period] se relationship (one-to-many, single direction).
- **DimYear**: 2013-14 … 2026-27 → ExportsProduction[financial_year] aur
  Budget[financial_year] se relationship.

## Visual → data mapping (Midnight Cyan layout)
| Visual | Table / measure |
|---|---|
| KPI: Import Rank #2 | ImportPosition latest global_rank |
| KPI: Russia 40% (was 70%) | DAX: Russia Share Latest / Russia Share First |
| KPI: Exports ₹38,424 Cr | DAX: Exports Latest |
| KPI: Production ₹1.78 Lakh Cr | DAX: Production Latest |
| HERO dotted world map + arcs | SupplierShares latest period (Russia 40, France 29, Israel 15). USA ka verified share nahi hai — map par USA label mat lagana |
| Dependence Shift bars | SupplierShares, supplier = Russia, period-wise |
| Exports vs Production chart | ExportsProduction dono series |
| Category bars (mock mein tha) | **Data nahi hai** — verified category breakdown nahi mila, is panel ki jagah Capital Share of Budget chart lagao (Budget table) |
| Footer | "Sources: SIPRI, MoD/PIB · Last refreshed: <date>" |

## Refresh
Defence data saal mein ek-do baar badalta hai (SIPRI March, Budget Feb,
MoD releases). Power BI Service mein scheduled refresh lagao aur footer
mein last-refreshed date dikhao — "live" ka matlab yahi hai, roz ka jhooth
nahi.
