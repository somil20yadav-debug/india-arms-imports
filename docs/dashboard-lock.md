# Defence Dashboard — LOCKED design (20 Dec 2026)

Somil ne final kiya: **Midnight Cyan Glass** — `dashboard-reference.webp`
(usi folder mein). Reel wale dark glass + dotted heatmap style se prerit,
par rang navy-cyan rakha gaya (violet gaming jaisa, orange bhaari laga).
Bhopal wale teal dashboard ke saath ek hi family lagega.

## Layout (upar se neeche)
1. Header: "Make-in-India Defence Analytics" + subtitle, right mein tabs
   (Overview/Imports/Production/Exports), saal filter, LIVE badge.
2. 4 KPI cards: Global Import Rank #2, Russia 40% (was 70%),
   Defence Exports ₹38,424 Cr, Indigenous Production ₹1.78 Lakh Cr.
3. HERO map panel (sabse bada): dotted world heatmap, supplier desh
   (Russia/France/Israel/USA) glowing heat spots, cyan arcs India tak,
   floating labels share ke saath. India glowing hub.
4. Neeche 2 panel:
   - Dependence Shift: Russia share bars 70% → 51% → 40%.
   - Make-in-India Focus: category bars (Missiles, Drones, Aircraft,
     Air Defence) indigenisation progress ke saath.
5. Footer: sources (SIPRI, MoD/PIB) + updated date.

## Style
- Gehra midnight navy-black background, dark frosted glass panels,
  cyan/ice-blue neon kinare aur glow.
- Safed text, cyan numbers, halka grey chhota text.
- Map hero hai — screen ka sabse bada aur sexy hissa.

## Sachai / rules
- Mock ke kuch numbers sample hain (USA %, category %) — asli dashboard
  mein sirf verified sourced data jayega; category breakdown abhi research
  task hai, guess nahi.
- Power BI mein glass glow pixel-perfect nahi aayega; layout/rang/structure
  yahi rahega, side-by-side compare karke iterate hoga. Somil ko thoda
  19-20 chalega, ummeed hai final isse bhi achha bane.
- Live refresh: data source se scheduled refresh lagega; Defence data
  saal-bhar mein badalta hai (SIPRI/budget), "last refreshed" dikhega.
