"""Module 2 — Cleaning + SQLite.

Loads the Module 1 CSVs into defence.db using sql/schema.sql.
Cleaning rules applied here (nothing is invented):
- blank numeric cells become NULL (missing stays missing, never 0)
- every row must carry source_name + source_url, else the build fails
- percentages must be within 0-100; money values must be positive
- duplicate primary keys fail the build
- financial_year gets a numeric fy_start_year for sorting and CAGR math

Run: python3 src/build_db.py   (creates defence.db in the project root;
the .db is a binary build artefact and is not committed — rebuild anytime)
"""
import csv
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DB_PATH = ROOT / "defence.db"


def load_csv(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        if not r.get("source_name") or not r.get("source_url"):
            raise ValueError(f"{name}: row without source: {r}")
    return rows


def num(value, cast=float):
    value = (value or "").strip()
    return cast(value) if value else None


def fy_start(financial_year):
    return int(financial_year.split("-")[0])


def main():
    con = sqlite3.connect(DB_PATH)
    con.executescript((ROOT / "sql" / "schema.sql").read_text(encoding="utf-8"))

    suppliers = load_csv("supplier_shares.csv")
    for r in suppliers:
        share = num(r["share_of_india_imports_pct"])
        assert 0 <= share <= 100, r
        con.execute(
            "INSERT INTO supplier_shares VALUES (?,?,?,?,?,?)",
            (r["period"].strip(), r["supplier"].strip(), share,
             r["source_name"], r["source_url"], r["note"] or None))

    for r in load_csv("india_import_position.csv"):
        con.execute(
            "INSERT INTO india_import_position VALUES (?,?,?,?,?,?,?)",
            (r["period"].strip(), num(r["global_import_share_pct"]),
             num(r["global_rank"], int),
             num(r["import_volume_change_pct_vs_prev_period"]),
             r["source_name"], r["source_url"], r["note"] or None))

    for r in load_csv("exports_production.csv"):
        exports = num(r["defence_exports_crore"], int)
        production = num(r["indigenous_production_crore"], int)
        for v in (exports, production):
            assert v is None or v > 0, r
        con.execute(
            "INSERT INTO exports_production VALUES (?,?,?,?,?,?,?)",
            (r["financial_year"].strip(), fy_start(r["financial_year"]),
             exports, production,
             r["source_name"], r["source_url"], r["note"] or None))

    for r in load_csv("defence_budget.csv"):
        con.execute(
            "INSERT INTO defence_budget VALUES (?,?,?,?,?,?,?,?)",
            (r["financial_year"].strip(), fy_start(r["financial_year"]),
             num(r["total_budget_crore"], int),
             num(r["capital_outlay_crore"], int),
             r["estimate_type"].strip(),
             r["source_name"], r["source_url"], r["note"] or None))

    con.commit()
    for table in ("supplier_shares", "india_import_position",
                  "exports_production", "defence_budget"):
        count = con.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
        print(f"{table}: {count} rows loaded")
    gaps = con.execute(
        "SELECT financial_year FROM exports_production "
        "WHERE defence_exports_crore IS NULL "
        "OR indigenous_production_crore IS NULL").fetchall()
    print("Years with a missing value kept as NULL (not filled):",
          [g[0] for g in gaps])
    con.close()
    print(f"Database written: {DB_PATH.name}")


if __name__ == "__main__":
    main()
