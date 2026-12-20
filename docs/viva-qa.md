# Viva Q&A (Module 8)

1. **Project ek line mein?** India kitna defence samaan import karta hai,
   kis desh se, aur ghar par banana/export kitni tez badh raha hai —
   SIPRI + MoD/PIB ke public data se.
2. **SIPRI share paisa hai ya volume?** Volume (TIV — Trend Indicator
   Value). Isliye 40% ka matlab kharch ka 40% nahi, import hue samaan ke
   volume ka 40% hai.
3. **Russia ka share kitna gira?** 70% (2011–15) → 51% (2016–20) → 40%
   (2021–25), kul −30 points.
4. **Sabse bada gainer kaun?** France, 18% → 29% (+11 points). Israel
   13% → 15%.
5. **India ka global rank?** #2 arms importer, global share 8.2%
   (2021–25), pehle 9.5% tha. Volume 4% gira par rank wahi.
6. **Exports kitne badhe?** ₹686 Cr (2013–14) → ₹38,424 Cr (2025–26),
   56×, CAGR ~39.9%. Sabse bada jump 2025–26 mein +62.7%.
7. **Production kitna badha?** ₹43,746 Cr → ₹1,78,000 Cr, 4.1×, CAGR
   ~12.4%. ₹1 lakh Cr pehli baar 2022–23 mein paar hua.
8. **Export intensity kya hai?** Exports ÷ production. 1.6% se 21.6%
   ho gayi — production ka bada hissa ab bahar bikta hai.
9. **CAGR kaise nikala?** (aakhri/pehla)^(1/saal) − 1. Exports ke liye
   12 saal ka antar liya.
10. **Data kahan se aaya?** SIPRI fact sheet, PIB/MoD releases, Union
    Budget. Har CSV row mein source naam + URL hai.
11. **Missing data ka kya kiya?** Blank rakha, NULL rakha — 2014–15 ke
    exports sourced nahi mile to bhare nahi. Guess karna project ka
    niyam todta.
12. **SQLite kyun, Excel hi kyun nahi?** SQL proof ke liye schema +
    10 queries; Excel alag se formula workbook ke roop mein hai. Dono
    skill dikhte hain.
13. **Ek SQL technique batao.** LAG() window function se saal-dar-saal
    growth, aur SUM() OVER (PARTITION BY period) se top-3 total 84%.
14. **Budget mein capital share?** ~27–28% (2026–27 mein 27.9%,
    ₹2,19,306 Cr / ₹7,84,678 Cr). Baaki zyadaatar pension/salary hai.
15. **2030–36 wala number pakka hai?** Nahi, trend-based scenario
    estimate hai. Assumption likha hai: exports 15/20/25% growth.
    Classified requirement ka daava bilkul nahi.
16. **USA ka share kyun nahi dikhaya?** Verified public source nahi
    mila, top-3 mein nahi hai. Guess karke number daalna galat hota.
17. **Category breakdown (missile/drone) kahan hai?** Verified public
    breakdown nahi mila, isliye dashboard mein woh panel budget chart se
    badal diya. Gap saaf likha hai.
18. **SIPRI data revise hota hai?** Haan — Russia 2016–20 pehle 49%
    tha, nayi release mein 51%. Hum latest vintage use karte hain aur
    note karte hain.
19. **Dashboard live kaise rahega?** Scheduled refresh + last-refreshed
    date. Defence data saal mein ek-do baar badalta hai, roz nahi —
    wahi sach dikhaya hai.
20. **Sabse badi seekh?** Nirbharta ghata hai par khatm nahi — top-3
    suppliers ab bhi 84% hain, aur India ab bhi #2 importer hai.
