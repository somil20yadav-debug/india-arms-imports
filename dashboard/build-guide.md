# Dashboard Build Guide — Power BI sitting (Module 6)

Somil ke laptop par 30–45 minute ki sitting ke liye step-by-step.
Design lock hai: **Midnight Cyan Glass** (`docs/dashboard-lock.md`).
Layout/rang/structure wahi rahega; glass glow pixel-perfect nahi aayega —
Power BI ki limit hai, pehle se tay hai.

## Taiyaari (sitting se pehle)
1. Power BI Desktop install (Microsoft Store, free).
2. Repo ke `data/` folder ki 4 CSV laptop par rakho.

## Steps
1. **Data lao:** Home → Get Data → Text/CSV → chaaron CSV ek-ek karke.
   Table ke naam rakho: SupplierShares, ImportPosition,
   ExportsProduction, Budget.
2. **Canvas:** View → Page settings → 16:9. Background: gehra navy
   `#04121F`. Format pane mein wallpaper off.
3. **Header:** Text box — "Make-in-India Defence Analytics", subtitle
   "Who supplies India — and how fast India builds its own". Safed text,
   cyan accent line.
4. **DAX measures:** `dashboard/dax-measures.dax` se ek-ek measure paste
   karo (Modeling → New measure).
5. **4 KPI cards** (Card visual, dark fill `#0A2438`, cyan number):
   Global Import Rank Latest (#2), Russia Share Latest (40%, neeche
   "was 70%"), Exports Latest (₹38,424 Cr), Production Latest
   (₹1.78 Lakh Cr).
6. **HERO map:** Filled Map ya Shape Map visual, SupplierShares latest
   period. Russia 40 / France 29 / Israel 15 labels. **USA ka label mat
   lagana** — verified share nahi hai. Dotted look ke liye map style
   dark rakho, India ko cyan highlight karo.
7. **Dependence Shift:** Clustered bar — SupplierShares, filter
   supplier = Russia. 70 → 51 → 40 bars, cyan gradient.
8. **Exports vs Production:** Line chart, ExportsProduction dono series,
   aakhri point par data labels.
9. **Budget panel** (category panel ki jagah, data sach hai isliye):
   Capital Share of Budget bar/line, 27.3% → 27.9%.
10. **Footer:** "Sources: SIPRI, MoD/PIB · Last refreshed: <aaj ki date>".
11. **Screenshot** lekar repo ke `dashboard/` mein rakho (photo baad mein
    upload hogi), file `.pbix` laptop par hi rahegi.

## QC checklist (bhejne se pehle)
- [ ] Har number CSV se milta hai, mock wala koi number nahi
- [ ] USA/category ka koi guess wala label nahi
- [ ] Phone par screenshot padha ja raha hai
- [ ] Footer mein source + date hai
