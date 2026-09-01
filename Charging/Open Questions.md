Everything outstanding on the charging system, in one place, ranked. Each row says what
to find out, how, and what it decides.

Companion to [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging)
(what is true now) and
[DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy)
(what to do about it). **Those two pages own the detail. This one is the index to what
is still unknown.**

---

## 1 · At the boat — do these first

**Four readings. All cheap, and each one settles something that is currently blocking a
decision.**

| # | Find out | How | Decides |
|---|---|---|---|
| **1** | **Windlass breaker rating** | Number stamped on the breaker body | ⭐ **The BMS choice.** Option B caps the system at 200 A. EGIS 4703 breakers run 50–150 A — at the low end this is a non-issue, at 150 A the windlass plus a MultiPlus surge exceeds the cap, and Option C's Lynx has no such ceiling |
| **2** | **Where the emergency cross-connect bridges** | Two voltage readings — procedure in [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) §5 | ⭐ **The emergency start path.** Battery side = usable, upstream of the BMS. Switch-output side = unusable under lithium |
| **3** | **What draws the 0.3 A residual** | DC clamp on the Magnum's `CHG` cable, everything off | Whether it is the MS2012 and ME-RC pair. **They leave at the conversion**, so if it is them, it needs no spending |
| **4** | **The fuse block feed's gauge** | Read the jacket | Whether the block feed is a **defect** or merely tight. A blue crimp caps it at 14 AWG, and the Duo Charge branch is fused **30 A at both ends** — so 30 A through that feed is the design intent, not a fault case |

---

## 2 · At the boat — before the order

| Find out | How | Decides |
|---|---|---|
| **What loads the start battery** | Clamp or shunt at its own posts | The solar gap in §5.2. **Solar cannot reach that battery under lithium** — if nothing loads it, no action; if something does, a DC-DC at ~$149 |
| **Main negative gauge** — bank to shunt to bus | Read the jacket | Whether the negative side carries a 300 A Class T. The positive is already confirmed 2/0 |
| **Batteries 3 and 4** — self-discharge | [Bank Recovery Field Card](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Field-Card) step 8 | Scrap or keep. Outstanding since the split |
| **Balmar board dimensions** | Tape measure | Whether the WS500 drops in. The board **gets emptier** — MC-612 and Duo Charge leave, WS500 arrives, MPPTs are already mounted nearby |

---

## 3 · Tidy-up — nothing hangs on these

| Find out | Note |
|---|---|
| The remaining cables on the engine-bay stud | One heavy red, several small. Nothing currently depends on them |
| House switch and rotary switch terminals | Items 4 and 5 on [`switch-band-field-check.svg`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/switch-band-field-check.svg) |
| Whether the main 2/0 run passes through a hot space | Ampacity derates if it does. 2/0 at 300 A is the minimum, not a margin |
| Victron NG depth · Epoch cradle headroom | Two ***TBC***s in [Battery Comparison](https://github.com/hishma/svpacificloon/wiki/Battery-Comparison) |
| Sensata on Rev 1.8 | [Sensata Enquiry](https://github.com/hishma/svpacificloon/wiki/Sensata-Enquiry). Could remove §5.6 entirely |

---

## 4 · Decisions waiting on those readings

| Decision | Waiting on | Where |
|---|---|---|
| **Emergency start path** — jump pack, or the existing cross-connect | Reading 2 | §5.2 |
| **Option B or C** — Smart BMS 12/200 or Lynx Smart BMS NG | Reading 1 | §5, and [LFP Conversion Costs](https://github.com/hishma/svpacificloon/wiki/LFP-Conversion-Costs) §1 |
| **DC-DC for the start battery** | Section 2, row 1 | §5.2 |
| **Cerbo now or at the conversion** | Reading 3 | §5.6. A Cerbo draws a few hundred mA itself — the same order as the residual being hunted |
| **The switch panel's fate** | Reading 2 | §5. It is one integrated panel; the cross-connect cannot be removed alone |

---

## 5 · Fixes identified, no reading needed

| | |
|---|---|
| **Toggle the Duo Charge** | Kills its ~500 mA standby **and** removes the 30 A overload on the light fuse-block feed. **Two problems, one action, no cost** |
| **The ANL comes out at the conversion** | ✅ Answered — the main run is 2/0, which is the minimum a 300 A Class T may protect, so the Class T takes over |
| **Cover the ANL holder** | Exposed studs under a bulkhead. Do it when the ANL comes out |
