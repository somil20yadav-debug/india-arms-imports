# India Defence Import-Export & Make-in-India Analytics

## What
India kitna defence samaan import karta hai, kis desh se, aur uske muqable
domestic production aur exports kitni tezi se badh rahe hain — SIPRI aur
official MoD/PIB data se ek dashboard-ready analysis.

## Why
- Somil IAF/AFCAT aspirant aur licensed drone pilot hai; defence sector uska
  apna domain hai, generic Kaggle project nahi.
- Defence privatisation aur Make-in-India abhi ka sabse garam sector hai;
  data analyst ke liye ye story interview mein yaad rehti hai.
- Saara data public aur verifiable hai (SIPRI, PIB/MoD, Union Budget).

## Result (resume line, numbers data ke baad final honge)
"Analysed India's defence import dependence vs Make-in-India growth using
SIPRI and MoD/PIB data — supplier-share shift, production/export trends and
2030-36 scenario estimates; built SQL + Excel + Power BI dashboard."

## Modules
1. **Data collection (ye module)** — curated CSVs, har row mein source + URL.
2. Cleaning + SQLite schema.
3. SQL queries — supplier concentration, growth rates, import vs production.
4. Pandas EDA notebook — charts, CAGR, trend lines.
5. Excel workbook — pivot-style summaries, formulas.
6. Dashboard — Power BI (laptop sitting) + Streamlit/screenshots Git par.
7. Insights report — 5 findings, 2030-36 scenario estimate.
8. README + resume bullets + viva prep.

## Data sources
- SIPRI Trends in International Arms Transfers (Mar 2026 fact sheet) —
  supplier shares, India ka global import share/rank.
- PIB / Ministry of Defence releases — defence exports aur indigenous
  production by financial year.
- Union Budget / PIB budget releases — defence budget, capital outlay.

## Honest limits
- SIPRI shares **volume (TIV)** par hain, paiso par nahi; 5-year periods mein
  aate hain, saal-dar-saal nahi.
- SIPRI database revise hota hai — purani release mein Russia 2016-20 share
  49% tha, nayi mein 51%. Hum latest vintage use karte hain aur note karte hain.
- MoD production/export figures official hain par definitions badal sakti
  hain; kuch saal ke figures revise hue hain (note kiya gaya hai).
- **2030-36 projection sirf trend-based scenario estimate hoga** — koi
  classified requirement, missile/drone ki asli zaroorat, ya sarkari plan ka
  daava nahi. Assumptions saaf likhe jayenge.
- Weapon-category breakdown (missiles/aircraft/drones/air defence) abhi
  verified public source se nahi mila — Module 2 research task hai.
- USA ka exact supplier share 2021-25 mein top-3 mein nahi hai; verified
  number nahi mila, isliye row nahi banayi.
