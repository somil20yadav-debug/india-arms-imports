"""Module 4 — Pandas EDA.

Reads the Module 1 CSVs and writes chart-ready derived tables to
data/derived/ (CSV, so they can be committed and fed straight into
Excel/Power BI). Findings are summarised in docs/eda-insights.md.

Run: python3 src/eda.py
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUT = DATA / "derived"
OUT.mkdir(exist_ok=True)


def cagr(first, last, years):
    return (last / first) ** (1 / years) - 1


def main():
    suppliers = pd.read_csv(DATA / "supplier_shares.csv")
    trade = pd.read_csv(DATA / "exports_production.csv")
    budget = pd.read_csv(DATA / "defence_budget.csv")
    trade["fy_start_year"] = trade["financial_year"].str[:4].astype(int)
    budget["fy_start_year"] = budget["financial_year"].str[:4].astype(int)

    # 1. Supplier share pivot (dashboard dependence-shift chart data)
    pivot = suppliers.pivot(index="period", columns="supplier",
                            values="share_of_india_imports_pct")
    pivot.to_csv(OUT / "supplier_share_pivot.csv")

    # 2. Exports/production trend with growth + ratios (line chart data)
    trend = trade.sort_values("fy_start_year").copy()
    trend["exports_yoy_pct"] = trend["defence_exports_crore"].pct_change(fill_method=None) * 100
    trend["production_yoy_pct"] = (
        trend["indigenous_production_crore"].pct_change(fill_method=None) * 100)
    trend["exports_pct_of_production"] = (
        100 * trend["defence_exports_crore"]
        / trend["indigenous_production_crore"])
    trend[["financial_year", "defence_exports_crore",
           "indigenous_production_crore", "exports_yoy_pct",
           "production_yoy_pct", "exports_pct_of_production"]].round(1).to_csv(
        OUT / "exports_production_trend.csv", index=False)

    # 3. Budget capital share (bar chart data)
    budget["capital_share_pct"] = (
        100 * budget["capital_outlay_crore"] / budget["total_budget_crore"])
    budget[["financial_year", "total_budget_crore", "capital_outlay_crore",
            "capital_share_pct"]].round(1).to_csv(
        OUT / "budget_capital_share.csv", index=False)

    # Headline growth numbers (printed for docs/eda-insights.md)
    exp = trend.dropna(subset=["defence_exports_crore"])
    prod = trend.dropna(subset=["indigenous_production_crore"])
    e_years = exp["fy_start_year"].iloc[-1] - exp["fy_start_year"].iloc[0]
    p_years = prod["fy_start_year"].iloc[-1] - prod["fy_start_year"].iloc[0]
    print(f"Exports CAGR {exp['financial_year'].iloc[0]} to "
          f"{exp['financial_year'].iloc[-1]}: "
          f"{cagr(exp['defence_exports_crore'].iloc[0], exp['defence_exports_crore'].iloc[-1], e_years):.1%}/yr")
    print(f"Production CAGR {prod['financial_year'].iloc[0]} to "
          f"{prod['financial_year'].iloc[-1]}: "
          f"{cagr(prod['indigenous_production_crore'].iloc[0], prod['indigenous_production_crore'].iloc[-1], p_years):.1%}/yr")
    print("Derived tables written to data/derived/:",
          sorted(p.name for p in OUT.glob("*.csv")))


if __name__ == "__main__":
    main()
