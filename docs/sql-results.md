# SQL Results (Module 3)

Har query `sql/queries.sql` mein hai, sawal uske upar comment mein.
Neeche wahi queries chala kar aaye asli results hain.
Yaad rahe: SIPRI share **volume (TIV)** hai, paisa nahi.

## Q1. Russia ka share samay ke saath kitna gira?

| period | russia_share_pct |
|---|---|
| 2011-15 | 70.0 |
| 2016-20 | 51.0 |
| 2021-25 | 40.0 |

## Q2. Har period mein top suppliers kaun the, aur top-3 milkar kitna hissa?

| period | supplier | share_of_india_imports_pct | top3_total_pct |
|---|---|---|---|
| 2011-15 | Russia | 70.0 | 70.0 |
| 2016-20 | Russia | 51.0 | 82.0 |
| 2016-20 | France | 18.0 | 82.0 |
| 2016-20 | Israel | 13.0 | 82.0 |
| 2021-25 | Russia | 40.0 | 84.0 |
| 2021-25 | France | 29.0 | 84.0 |
| 2021-25 | Israel | 15.0 | 84.0 |

## Q3. France aur Israel ka share kitna badha (2016-20 se 2021-25)?

| supplier | share_2016_20 | share_2021_25 | change_points |
|---|---|---|---|
| France | 18.0 | 29.0 | 11.0 |
| Israel | 13.0 | 15.0 | 2.0 |

## Q4. India ka global import share aur rank kaise badla?

| period | global_import_share_pct | global_rank | import_volume_change_pct_vs_prev_period |
|---|---|---|---|
| 2016-20 | 9.5 | 2 |  |
| 2021-25 | 8.2 | 2 | -4.0 |

## Q5. Defence exports saal-dar-saal kitne badhe (growth %)?

| financial_year | defence_exports_crore | yoy_growth_pct |
|---|---|---|
| 2013-14 | 686 |  |
| 2016-17 | 1521 | 121.7 |
| 2017-18 | 4682 | 207.8 |
| 2018-19 | 10745 | 129.5 |
| 2019-20 | 9115 | -15.2 |
| 2020-21 | 8434 | -7.5 |
| 2021-22 | 12814 | 51.9 |
| 2022-23 | 15920 | 24.2 |
| 2023-24 | 21083 | 32.4 |
| 2024-25 | 23622 | 12.0 |
| 2025-26 | 38424 | 62.7 |

## Q6. Exports ka sabse bada jump kis saal aaya?

| financial_year | defence_exports_crore | jump_crore |
|---|---|---|
| 2025-26 | 38424 | 14802 |
| 2018-19 | 10745 | 6063 |
| 2023-24 | 21083 | 5163 |

## Q7. Indigenous production exports se kitna bada hai (ratio)?

| financial_year | indigenous_production_crore | defence_exports_crore | production_to_exports_ratio |
|---|---|---|---|
| 2013-14 | 43746 | 686 | 63.8 |
| 2019-20 | 79071 | 9115 | 8.7 |
| 2020-21 | 84643 | 8434 | 10.0 |
| 2021-22 | 94845 | 12814 | 7.4 |
| 2022-23 | 108684 | 15920 | 6.8 |
| 2023-24 | 127434 | 21083 | 6.0 |
| 2024-25 | 154071 | 23622 | 6.5 |
| 2025-26 | 178000 | 38424 | 4.6 |

## Q8. Exports production ka kitna percent hain (export intensity)?

| financial_year | exports_pct_of_production |
|---|---|
| 2013-14 | 1.6 |
| 2019-20 | 11.5 |
| 2020-21 | 10.0 |
| 2021-22 | 13.5 |
| 2022-23 | 14.6 |
| 2023-24 | 16.5 |
| 2024-25 | 15.3 |
| 2025-26 | 21.6 |

## Q9. Defence budget mein capital outlay ka hissa kitna hai?

| financial_year | total_budget_crore | capital_outlay_crore | capital_share_pct |
|---|---|---|---|
| 2023-24 | 593538 | 162000 | 27.3 |
| 2024-25 | 621941 | 172000 | 27.7 |
| 2025-26 | 681210 | 180000 | 26.4 |
| 2026-27 | 784678 | 219306 | 27.9 |

## Q10. Budget aur capital outlay ki growth (pehle se aakhri saal)?

| budget_first | budget_latest | capital_first | capital_latest |
|---|---|---|---|
| 593538 | 784678 | 162000 | 219306 |
