# India Defence Import-Export Analytics

How dependent is India on imported defence equipment, which countries supply
it — and how fast are domestic production and exports catching up?

This project answers that with public data only (SIPRI, Ministry of Defence /
PIB, Union Budget), building toward SQL analysis, an Excel workbook and a
dashboard. Every data row carries its source name and URL; numbers that could
not be verified are not in the data.

**Live demo (code-built dashboard):**
https://muse.ai/s/defence-dashboard-demo-xnk77lmpxi14j/3I0gRuMJvG1njfWMsYzybRoc5do0Bv-9PHVs-kB4sBs
— a glowing web version of the dashboard built with code. The Power BI
dashboard (flat, sober) is assembled separately from `dashboard/`.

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
- [x] Module 2 — Cleaning + SQLite (`src/build_db.py`, `sql/schema.sql`)
- [x] Module 3 — SQL queries, 10 questions (`sql/queries.sql`,
  results in `docs/sql-results.md`)
- [x] Module 4 — Pandas EDA (`src/eda.py`, chart-ready tables in
  `data/derived/`, findings in `docs/eda-insights.md`)
- [x] Module 5 — Excel workbook builder (`src/build_excel.py`,
  guide in `docs/excel-guide.md`)
- [x] Module 6 — Dashboard data model + 10 DAX measures + build guide
  (`dashboard/`); **Power BI assembly on laptop still pending** — the
  .pbix and screenshots come from that sitting
- [x] Module 7 — Insights + 2030–36 scenario estimate (`docs/insights.md`)
- [x] Module 8 — Resume bullets + viva prep (`docs/resume-bullets.md`,
  `docs/viva-qa.md`)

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

## Run it

```bash
python3 src/check_data.py    # verify sourced CSVs
python3 src/build_db.py      # build SQLite db (artefact, not committed)
python3 src/eda.py           # regenerate data/derived/ tables
python3 src/build_excel.py   # regenerate Excel workbook (not committed)
```
