What we have manuals and specs for, what we don't, and what cannot be sourced
until the part is identified.

Companion to [Charging](https://github.com/hishma/svpacificloon/wiki/Charging) and
[DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging).

## TL;DR

**Most gaps are closed.** Manuals now on file for the MC-612, Duo Charge, MS2012,
ME-RC, ProSafe One, WS500, maximum power point tracking (MPPT) 75/10, Battery Sense and the Lifeline range.

**Three are effectively unobtainable:**

- **Xantrex** — no model number on the unit; can't be identified, so can't be sourced
- **Ample Power Energy Monitor** — vendor long defunct
- **SunPower 95 W datasheet** — can't be located *(the 100/110 W sheet is a
  workable stand-in)*

**One is sourceable but not yet found:** the **Mahle AAK4855** output curve and
thermal rating, under P/N 11.204.479.

**Still unidentified aboard:** both shunt ratings, the battery switch arrangement,
and the DC panel. **All answerable with a torch and ten minutes** — no downloading
required. *(The galvanic isolator came off that list on 27 August — ProSafe
ZincSaver 30, PN 22033.)*

---

**Legend:** ✅ have · ◐ partial · ❌ missing · ❓ component not identified

---

## Installed — batteries and engine charging

| Component | Make / model | Doc |
|---|---|---|
| House bank | Lifeline GPL-4CT × 4, 6 V AGM 220 Ah | ✅ `Lifeline-Technical-Manual.pdf` + `Can I Equalize AGM Batteries? - Lifeline Batteries.pdf` |
| Start battery | Lifeline GPL-27, 12 V absorbent glass mat (AGM) ~100 Ah | ✅ same |
| Engine | **Beta Marine B30**, heat-exchanger cooled | ◐ `Engine/OM-221-20031-HE` covers the whole Beta 10–115T range |
| Alternator | **Mahle AAK4855**, 14 V 120 A, P/N **11.204.479**, code 23-128. Beta rebadges as 200-27432 | ◐ Beta parts page only — but **now searchable under the Mahle number**, so an output curve and thermal rating may be obtainable |
| Belt | Poly-V serpentine 6PK, Beta upgrade kit, fitted | ◐ parts page only, in a misnamed file — see below |
| Regulator | Balmar MC-612 Max Charge | ✅ `MC-612-Regulator-Manual-2005-2009.pdf` |
| Battery temp sensor | Balmar MC-TS-B | ✅ documented. **Lug on the house bank, lead in terminal #14 of the MC-612 — over-temp only. Move it to #15** |
| Alternator temp sensor | Balmar MC-TS-A | ✅ documented. **Installed** |
| DC-DC to start | Balmar DDC-12/24 Digital Duo Charge | ✅ `SUP-0202-…-REV.B.pdf` |
| Inverter/charger | Magnum Energy MS2012 | ✅ `64-0007 G` |
| Charger remote | Magnum ME-RC | ✅ Rev-D manual |
| Charger battery temp sensor | Magnum battery temperature sensor (BTS) | ◐ behaviour in the MS manual. **Installed and working — 21 °C** |
| Inverter software | **Rev 1.8** — below Level 1 on the MS2012 table | Determines that `Custom` battery type is unavailable. See charging doc §6.1 |

## Installed — monitoring

| Component | Make / model | Doc |
|---|---|---|
| House battery monitor | **Xantrex — the unit carries no model number.** The manual aboard is titled only "Xantrex Battery Monitor" | ◐ generic manual aboard. Programmed parameters still unread — they must come off the device |
| House shunt | **No readable markings** | ❌ rating unknown; may need tracing or measurement |
| Start battery monitor | **Ample Power Company "Energy Monitor"** | ❌ vendor long defunct; likely unobtainable |
| Start battery shunt | **No readable markings** | ❌ |
| Pulse desulfator | Pulse Genetech Nanopulser PG-12N | **Removed 30 July 2026** |

## Installed — AC shore side

**ProMariner ProSafe One** — three units, all present. ✅ `ProSafe-One-Manual.pdf`

| Unit | Part | Location |
|---|---|---|
| Galvanic isolator | **ProSafe ZincSaver 30, PN 22033** — 41 A continuous duty, ignition protected ISO 8846. ✅ Read off the case 27 Aug 2026 | Near the shore power inlet |
| Control module | PN 22079, single shore cord | Inlet side of the AC main breaker |
| Remote display | PN 22075 | Above the electrical panel |
| Isolator sense cable | 4-wire, PN 22110/11/12/13 | Module to isolator |

## Installed — distribution

| Component | Doc |
|---|---|
| Battery switches / any ACR | ❓ unidentified |
| ANL fuse holder | ❓ make unidentified — but the **stud is 5/16"**, measured 30 July 2026, which is all the bus bar order needed |
| DC distribution panel | ❓ unidentified |

## Installed since this list was written

| Component | |
|---|---|
| Victron SmartSolar MPPT 75/10 × 2 | **Both controllers in**, with both EGIS 4703-025 breakers, 31 August 2026 |
| Victron Smart Battery Sense | **Installed and paired** |
| SunPower SPR-E-Flex 95 W | **Connected and working.** The 50 W panel is on hand, deliberately deferred |

## On hand, not yet installed

| Component | Doc |
|---|---|
| SunPower SPR-E-Flex 50 W | ✅ two datasheets |
| **SunPower SPR-E-Flex 95 W** | ❌ **not covered** — folder has 50 W and 100/110 W only. Can't locate |
| Scanstrut DS-HD6 cable seal | ✅ instructions + technical drawing |
| EGIS 4703-series breakers | ✅ `Solar/4703-…pdf` — the complete copy |
| Blue Sea RT-series fuse block / busbar | ✅ spec sheet. Role in the system unconfirmed |

## Under consideration

| Item | Doc |
|---|---|
| Epoch C12460A | ✅ quick spec + system confirmation |
| Victron lithium iron phosphate (LFP) Smart | ✅ datasheet |
| Victron Lithium NG | ✅ datasheet |
| Victron Smart battery management system (BMS) 12/200 | ✅ datasheet + dimension drawing |
| Victron BMS range | ✅ overview |
| **Victron Lithium SuperPack NG** | ✅ [datasheet](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Datasheet-Lithium-SuperPack-NG-EN-.pdf) + [manual](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/219778-Lithium_SuperPack_NG-pdf-en.pdf) — §3.6 carries the External Feedback Signal detail the elimination rests on |
| ARCO Zeus regulator | ✅ datasheet |
| Wakespeed WS500 | ✅ product manual + two datasheets (2022 and 2024) |
| **Magnum ME-ARC** | ❌ recommended in §7 and §6.1 |
| **Magnum ME-BMK** | ❌ may be required for *Absorb Done by amps* |
| Lithionics, Discover, Mastervolt, MG Energy, Relion | ❌ none priced or documented |

---

## File problems

Both resolved:

- ~~`Beta 10 - 25 Mini series Sea Water Pump Clamp.pdf` is misnamed~~ — renamed to
  `Beta Alternator Belt Upgrade Kit - V-Belt to Serpentine 6PK.pdf`.
- ~~The root copy of the EGIS 4703 datasheet is a one-page screenshot~~ — deleted.
  The complete two-page version in `Solar/` is the one to use.

## Naming corrections

- The 4703 series is **EGIS Mobile Electric**, not Blue Sea. The RT-series fuse
  block is the only Blue Sea item in the folder.
- Blue Sea 285-series is **not being used** — removed from the shopping list.

---

## Closing the gaps

**Answerable aboard with a phone and a wrench:**

*Struck items were answered at the boat — most at the panel on 30 July 2026, the
isolator on 27 August.*

- [x] ~~Xantrex model~~ — **there isn't one on the unit**; the manual aboard is generic
- [x] ~~ANL fuse holder stud size~~ — **5/16"**. Bus bar order unblocked
- [x] ~~Beta engine model~~ — **B30**
- [x] ~~Alternator part number~~ — **Mahle AAK4855**, P/N 11.204.479, code 23-128
- [ ] Xantrex **programmed parameters** — capacity, charged voltage, charged
      current threshold, minimum charged time
- [ ] House shunt and start shunt ratings — **no readable markings on either**
- [ ] Battery switch arrangement; whether any ACR exists
- [ ] DC panel make
- [ ] Alternator pulley diameter
- [x] ~~Galvanic isolator rating~~ — **ProSafe ZincSaver 30, PN 22033, 41 A
      continuous duty**, read off the case 27 August 2026
- [ ] Source of the **0.3 A residual draw** — pull fuses one at a time, watch the Xantrex

**Needs sourcing:**

- [ ] **Mahle AAK4855 specification** — output curve and thermal rating. Now
      plausible under the Mahle part number, where Beta's parts page had nothing
- [ ] SunPower SPR-E-Flex 95 W datasheet
- [ ] Magnum ME-ARC manual, and ME-BMK if *Absorb Done by amps* requires it

**Answer needed from a manufacturer:**

- [ ] **Sensata** — can MS2012 inverter firmware Rev 1.8 be upgraded, and at what
      cost? Rev 1.8 is below Level 1, which is why `Custom` is unavailable and the
      MS2012 cannot be set to LFP voltages

**Accepted as unobtainable:**

- Ample Power Energy Monitor — vendor gone
