Physical size of every component in the lithium system, in inches, for working out
where things go before anything is bought. **Millimetres are the published figures**
— the manufacturers all specify in mm — and the inches are converted from them, so
treat the mm column as the authority when ordering or drilling.

Victron quotes **height × width × depth**. That convention is kept throughout.

## The components

| Component | Inches (h × w × d) | mm | Weight |
|---|---|---|---|
| **Victron LFP Smart 12.8 V 200 Ah** — each, ×2 | **9.33 × 12.64 × 5.98** | 237 × 321 × 152 | 44.1 lb |
| **Victron Smart BMS 12/200** | **2.56 × 4.72 × 13.39** | 65 × 120 × 340 | 4.4 lb |
| **Victron MultiPlus 12/1200/50** 120 V | **15.98 × 9.84 × 3.94** | 406 × 250 × 100 | 18.1 lb |
| **Wakespeed WS500 Pro** | **4.75 × 7.50 × ?** | 120 × 190 × ? | — |
| **Victron Orion XS 12/12-50** | **5.40 × 4.85 × 1.57** | 137.3 × 123.1 × 40 | 0.73 lb |
| **Victron Cerbo GX** *(MK2 **TBC**)* | **3.07 × 6.06 × 1.89** | 78 × 154 × 48 | — |
| **Victron BMV-712 head unit** | bezel **2.72 × 2.72**, body ⌀**2.05** × **1.22** deep | bezel 69 × 69, body ⌀52 × 31 | — |
| **Victron 500 A shunt** *(BMV-712)* | **1.30 × 4.72 × 1.61** | 33 × 120 × 41 | — |
| **Victron Digital Multi Control 200/200A GX** | panel **2.56 × 4.72**, stands **0.67** proud | panel 65 × 120, 17 deep | — |
| **EGIS 3912 Class T fuse block**, sealed | **2.25 × 7.00 × 2.00** | 57 × 178 × 51 | — |
| **Blue Sea 5119 Class T fuse, 300 A** | ***TBC*** — fits inside the 3912 | | |
| MK3-USB-C · `ASS070200100` · VE.Direct · RJ45 · M8 | cables | | |

**About 112 lb of new hardware goes in**, against roughly 287 lb coming out — the four
AGMs and the MS2012. See
[LFP Conversion Costs](https://github.com/hishma/svpacificloon/wiki/LFP-Conversion-Costs)
§5a for the weight accounting.

## Mounting details worth having before you drill

| | |
|---|---|
| **WS500 Pro** | Four **3/16"** holes on flanges at each end. Bulkhead or flat surface. ⚠️ **Mount terminals-down** in the engine compartment, for water intrusion. **Depth is not published** — measure the unit, and allow for the wiring loom off the terminal end |
| **Orion XS** | Mounting centres **4.30 × 4.45 in** (109.3 × 113.0 mm), holes ⌀**0.17 in** (4.3 mm) |
| **Digital Multi Control** | Panel-mount. Four ⌀**0.25 in** (6.4 mm) fixings. The 0.67 in is the bezel standing proud; **clearance behind the panel is not on the drawing** and needs measuring off the unit |
| **BMV-712 head unit** | Round cut-out for a ⌀**2.05 in** body, **1.22 in** behind the panel. Square bezel covers a **2.72 in** square |
| **500 A shunt** | **M10** stud terminals. Mounts flat on its base plate |
| **LFP batteries** | ⚠️ **Not upright-only** at 200 Ah, unlike the 330 Ah. ABYC restraint still required at 44 lb each |
| **EGIS 3912** | Transparent cover with break-away tabs for cable access — **allow swing clearance above it**, not just the block's own footprint |

## The constraint this serves

**Space is the capacity ceiling.** Two 200 Ah cases at 12.64 in wide need a run of about
**25.3 in** side by side before restraint and cable bends — which is what decides
whether a third is ever possible, and why the bank is 400 Ah nominal rather than more.
See [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy)
§1.

**The Smart BMS is the awkward one.** At **13.39 in** long it is longer than either
battery is tall, and it wants to sit close to the bank because full house current
passes through it. Find its home before committing the batteries' position.
