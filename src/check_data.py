"""Load Module 1 CSVs and print row counts + key totals. Stdlib only."""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def load(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    suppliers = load("supplier_shares.csv")
    position = load("india_import_position.csv")
    trade = load("exports_production.csv")
    budget = load("defence_budget.csv")

    for name, rows in [
        ("supplier_shares", suppliers),
        ("india_import_position", position),
        ("exports_production", trade),
        ("defence_budget", budget),
    ]:
        missing_source = sum(1 for r in rows if not r.get("source_url"))
        print(f"{name}: {len(rows)} rows, rows missing source_url: {missing_source}")

    russia = [(r["period"], float(r["share_of_india_imports_pct"]))
              for r in suppliers if r["supplier"] == "Russia"]
    print("Russia share trend:", russia)

    exports = [(r["financial_year"], int(r["defence_exports_crore"]))
               for r in trade if r["defence_exports_crore"]]
    print(f"Exports: {exports[0]} -> {exports[-1]} "
          f"({exports[-1][1] / exports[0][1]:.1f}x)")

    prod = [(r["financial_year"], int(r["indigenous_production_crore"]))
            for r in trade if r["indigenous_production_crore"]]
    print(f"Production: {prod[0]} -> {prod[-1]} "
          f"({prod[-1][1] / prod[0][1]:.1f}x)")

    latest_budget = budget[-1]
    print(f"Latest budget {latest_budget['financial_year']}: "
          f"total {latest_budget['total_budget_crore']} crore, "
          f"capital {latest_budget['capital_outlay_crore']} crore")


if __name__ == "__main__":
    main()
