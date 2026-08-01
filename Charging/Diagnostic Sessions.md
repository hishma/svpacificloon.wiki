**This is a log of what was done and found, not a plan.**
The procedures it once contained have been executed.

| Looking for | Go to |
|---|---|
| **What to do next with the bank** | [Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan) |
| **Full analysis of these findings** | [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §4, §4a |
| **The upgrade path** | [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) |

---

## ✅ Session 1 — Thursday 30 July 2026

*Read settings, change `Batt AmpHrs`, remove the Nanopulser, shut down for rest.*

### ME-RC settings as found

| | Value |
|---|---|
| `TECH → 02 Revisions → Inverter:` | **Rev 1.8** |
| `TECH → 02 Revisions → Remote:` | Rev 1.2 |
| `TECH → 03 Inv Model` | MS2012 |
| `TECH → 01 Temperatures → BTS` | **21 °C** — sensor present and working |
| `SETUP: 04 Battery Type` | **`AGM 1`** |
| `SETUP: 03 Batt AmpHrs` | **400** → **changed to 1000** *(max selectable)* |
| `SETUP: 02 LowBattCutOut` | 10.0 V |
| `SETUP: 05 Charge Rate` | 80% |
| `SHORE: Shore Max` | 30 A |

### Xantrex

| | |
|---|---|
| Float current before shutdown | **+0.2 A** |
| Amp-hours | **90** — *convention unresolved, consumed or remaining* |
| Residual, everything off | **−0.3 A** (~7.2 Ah/day) |
| Sign convention | **positive = into the bank** |
| Model number | **None on the unit** |

### Per-battery, 17:15 — surface charge, not rest

| Position | Volts |
|---|---|
| 1 | 6.49 |
| 2 | 6.39 |
| 3 | **6.06** |
| 4 | **6.81** |
| String A / String B | 12.88 / 12.88 |

### Hardware identified

- **Alternator: Mahle AAK4855**, 14 V 120 A, P/N 11.204.479, code 23-128
- **Engine: Beta B30**
- **ANL stud: 5/16"** — unblocked the bus bar order
- **Both temperature sensors are on the MC-612.** MC-TS-A on the alternator;
  **MC-TS-B on the house bank at terminal #14** — over-temperature shutdown only,
  not compensation
- Shunts: **no readable markings** on either

### Also established

- **The house switch does not kill the Xantrex or the ME-RC** — both fed upstream
- **Nanopulser removed**
- Terminals: **no corrosion**, only dielectric grease *(an earlier inference from a
  photograph was wrong)*

---

## ✅ Session 2 — Friday 31 July 2026

*24-hour rest readings, two settings changed, full charge cycle observed.*

### Rest readings — first uncontaminated set, Nanopulser gone

| Position | Volts | vs 30 Jul surface |
|---|---|---|
| 1 | **6.39** | 6.49 |
| 2 | **6.29** | 6.39 |
| 3 | **6.02** | 6.06 |
| 4 | **6.66** | 6.81 |
| **String A / String B** | **12.68 / 12.68** | 12.88 |
| **Start battery** | **12.9** — healthy | |

**String A split 0.10 V · String B split 0.64 V**

> **Position 4 at 6.66 V after 24 hours' rest is above the 6.42–6.45 ceiling for a
> 6 V AGM.** String A is still feeding string B with everything disconnected —
> §5 confirmed rather than inferred.

### Duo Charge

- **LED program: #3 or #4** — a lead-acid profile, **definitely not #6 (AGM)**
- **Cannot be read reliably or programmed where it is mounted** without removing
  the unit and its neighbours
- **Only the ground and ON/OFF pins are in use** — no temperature sensor, no
  solenoid drive
- **Verdict: leave it.** The start battery is healthy at 12.9 V, and the Duo Charge
  is removed entirely at the conversion

### Settings changed

| | From | To |
|---|---|---|
| `05 Charge Rate` | 80% | **100%** |
| `02 LowBattCutOut` | 10.0 V | **11.0 V** — *the only steps offered were 10 → 11 → 12+* |

### Charge cycle ⭐

| Time | Reading |
|---|---|
| Before connecting | **12.50 V** at the posts — *reached by running the fridge; at 12.68 V it would likely have floated* |
| 19:00 | Shore on. **Entered `Bulk`** |
| Almost immediately | **`Absorb`** — ME-RC 14.2 → 14.3 V, **Xantrex 14.4 V** |
| 21:50 (2 h 50 m) | Still `Absorb`. **Xantrex current 1.5 A** |
| 22:00 (3 h 00 m) | **`Float`**, ~13.3 V. Xantrex −1.2 A |
| 22:15 | Float 13.0 V. Xantrex −1.0 A, fluctuating *(a few lights only)* |

**What it established:**

- **`Batt AmpHrs` works exactly** — absorption ran **precisely 180 minutes**
- **Absorption and float voltages both correct** — 14.4 V measured against 14.42
  predicted; float 13.3 against 13.22
- **⭐ The bank is sulfated, not shorted.** Tail current tapered to **1.5 A**, below
  the 2.2 A end-amps figure, yet it rests at 12.68 V. See §4a
- **The negative float current is surface charge plus standing load**, not a fault

### Space assessment

- **MultiPlus: reasonably confident it fits.** Shelf in front is removable and
  trimmable, vents can be added, mounting surface is continuous fiberglass, cable
  routing suits bottom entry
- **Xantrex hole diameter: not important** — an adapter or blank is trivial

---

## Superseded

**The clamp-meter and next-charge measurements** that were drafted here have moved
to **[Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan) Step 1**, where they belong
alongside the millivolt drop test that shares the same charging session.

---

## Still outstanding

### Small jobs

- [ ] **Move the MC-TS-B lead from terminal #14 to #15** on the MC-612 — restores
      cold-weather compensation, which has never worked. Confirm via the `b1`
      display. *Not urgent in summer; matters from autumn*
- [ ] **Trace the 0.3 A residual draw** — pull fuses one at a time, watch the
      Xantrex. The ProSafe One, both monitors and the inverter control board are all
      fed upstream of the house switch
- [ ] **Xantrex Ah convention** — note the figure, apply a load, see which way it
      moves. Up = consumed; down = remaining
- [ ] **Compartment height profile** — clear height at 8, 10, 12 and 14 in of
      depth. **The last of the three original battery-order blockers**, and the
      first step of the battery platform
- [ ] **Galvanic isolator rating** — 30 A or 50/60 A. *Needs panels removed*

### From home

- [ ] **Contact Sensata** — phone **800-553-6418**. Draft ready in
      [Sensata Enquiry](https://github.com/hishma/svpacificloon/wiki/Sensata-Enquiry), now including the three
      settings where Rev 1.8 exposes less than the manual documents
- [ ] **Email Lifeline** for a custom equalizing routine — describe the bank, its
      history, and the 6.02 / 6.66 V split
- [ ] **Search the Mahle AAK4855 specification** under P/N 11.204.479

### Consumption

- [ ] **Clamp the fridge circuit** — running current and duty cycle. Typically
      50–70% of daily draw, and measurable in an hour without a trip. *§9.8: more
      than ~50% duty indicates a fault*
- [ ] **The September week** is the real consumption log — better data than a
      weekend would have given
