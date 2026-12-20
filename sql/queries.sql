-- Module 3 — SQL analysis queries.
-- Run after: python3 src/build_db.py
-- Each query is preceded by the question it answers.
-- Reminder: SIPRI shares are volume (TIV), not money.

-- Q1. Russia ka share samay ke saath kitna gira?
SELECT period, share_of_india_imports_pct AS russia_share_pct
FROM supplier_shares
WHERE supplier = 'Russia'
ORDER BY period;

-- Q2. Har period mein top suppliers kaun the, aur top-3 milkar kitna hissa?
SELECT period, supplier, share_of_india_imports_pct,
       SUM(share_of_india_imports_pct) OVER (PARTITION BY period) AS top3_total_pct
FROM supplier_shares
ORDER BY period, share_of_india_imports_pct DESC;

-- Q3. France aur Israel ka share kitna badha (2016-20 se 2021-25)?
SELECT supplier,
       MAX(CASE WHEN period = '2016-20' THEN share_of_india_imports_pct END) AS share_2016_20,
       MAX(CASE WHEN period = '2021-25' THEN share_of_india_imports_pct END) AS share_2021_25,
       MAX(CASE WHEN period = '2021-25' THEN share_of_india_imports_pct END)
         - MAX(CASE WHEN period = '2016-20' THEN share_of_india_imports_pct END) AS change_points
FROM supplier_shares
WHERE supplier IN ('France', 'Israel')
GROUP BY supplier;

-- Q4. India ka global import share aur rank kaise badla?
SELECT period, global_import_share_pct, global_rank,
       import_volume_change_pct_vs_prev_period
FROM india_import_position
ORDER BY period;

-- Q5. Defence exports saal-dar-saal kitne badhe (growth %)?
SELECT financial_year, defence_exports_crore,
       ROUND(100.0 * (defence_exports_crore - LAG(defence_exports_crore)
             OVER (ORDER BY fy_start_year))
             / LAG(defence_exports_crore) OVER (ORDER BY fy_start_year), 1)
         AS yoy_growth_pct
FROM exports_production
WHERE defence_exports_crore IS NOT NULL
ORDER BY fy_start_year;

-- Q6. Exports ka sabse bada jump kis saal aaya?
SELECT financial_year, defence_exports_crore,
       defence_exports_crore - LAG(defence_exports_crore)
         OVER (ORDER BY fy_start_year) AS jump_crore
FROM exports_production
WHERE defence_exports_crore IS NOT NULL
ORDER BY jump_crore DESC
LIMIT 3;

-- Q7. Indigenous production exports se kitna bada hai (ratio)?
SELECT financial_year, indigenous_production_crore, defence_exports_crore,
       ROUND(1.0 * indigenous_production_crore / defence_exports_crore, 1)
         AS production_to_exports_ratio
FROM exports_production
WHERE defence_exports_crore IS NOT NULL
  AND indigenous_production_crore IS NOT NULL
ORDER BY fy_start_year;

-- Q8. Exports production ka kitna percent hain (export intensity)?
SELECT financial_year,
       ROUND(100.0 * defence_exports_crore / indigenous_production_crore, 1)
         AS exports_pct_of_production
FROM exports_production
WHERE defence_exports_crore IS NOT NULL
  AND indigenous_production_crore IS NOT NULL
ORDER BY fy_start_year;

-- Q9. Defence budget mein capital outlay ka hissa kitna hai?
SELECT financial_year, total_budget_crore, capital_outlay_crore,
       ROUND(100.0 * capital_outlay_crore / total_budget_crore, 1)
         AS capital_share_pct
FROM defence_budget
ORDER BY fy_start_year;

-- Q10. Budget aur capital outlay ki growth (pehle se aakhri saal)?
SELECT
  (SELECT total_budget_crore FROM defence_budget ORDER BY fy_start_year LIMIT 1) AS budget_first,
  (SELECT total_budget_crore FROM defence_budget ORDER BY fy_start_year DESC LIMIT 1) AS budget_latest,
  (SELECT capital_outlay_crore FROM defence_budget ORDER BY fy_start_year LIMIT 1) AS capital_first,
  (SELECT capital_outlay_crore FROM defence_budget ORDER BY fy_start_year DESC LIMIT 1) AS capital_latest;
