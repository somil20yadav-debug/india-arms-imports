# India Defence Import-Export Analytics

How dependent is India on imported defence equipment, which countries supply
it — and how fast are domestic production and exports catching up?

This project answers that with public data only (SIPRI, Ministry of Defence /
PIB, Union Budget), building toward SQL analysis, an Excel workbook and a
dashboard. Every data row carries its source name and URL; numbers that could
not be verified are not in the data.

## Early signals in the data (Module 1)

- Russia's share of India's major arms imports fell **70% (2011–15) → 51%
  (2016–20) → 40% (2021–25)**; France (29%) and Israel (15%) gained ground.
- India remains the world's **2nd largest arms importer** (8.2% of global
  imports, 2021–25), even as import volume dipped 4%.
- Defence exports grew **₹686 crore (2013–14) → ₹38,424 crore (2025–26)**,
  about 56×, while indigenous production reached **₹1.78 lakh crore**.

## Status

- [x] Module 1 — Data collection (curated, fully sourced CSVs)
- [x] Dashboard design locked (20 Dec 2026, Midnight Cyan Glass) — spec and
  reference in `docs/dashboard-lock.md`; mock numbers are sample only
- [ ] Module 2 — Cleaning + SQLite
- [ ] Module 3 — SQL queries (supplier concentration, growth rates)
- [ ] Module 4 — Pandas EDA
- [ ] Module 5 — Excel workbook
- [ ] Module 6 — Dashboard (Power BI + screenshots)
- [ ] Module 7 — Insights + 2030–36 scenario estimate
- [ ] Module 8 — Resume bullets + viva prep

## Data (`data/`)

| File | Contents |
|---|---|
| `supplier_shares.csv` | Russia/France/Israel share of India's imports, 5-year periods |
| `india_import_position.csv` | India's global import share and rank |
| `exports_production.csv` | Defence exports + indigenous production, FY2013–14 → FY2025–26 |
| `defence_budget.csv` | Total defence budget + capital outlay (BE), FY2023–24 → FY2026–27 |

## Sources

- SIPRI, *Trends in International Arms Transfers, 2025* (Mar 2026):
  https://www.sipri.org/sites/default/files/2026-03/fs_2603_at_2025.pdf
- PIB / Ministry of Defence releases (exports, production)
- Union Budget defence allocation releases

## Honest limits

- SIPRI shares are **volume (TIV)**, not money.
- The 2030–36 outlook will be a **trend-based scenario estimate** with stated
  assumptions — not a claim about classified requirements.
- A verified weapon-category breakdown (missiles / aircraft / drones) is not
  yet available from public sources; it stays a research task, not a guess.
- Official figures get revised (e.g. Russia 2016–20: 49% → 51% across SIPRI
  vintages); the latest vintage is used and noted.

## Run the data check

```bash
python3 src/check_data.py
```
