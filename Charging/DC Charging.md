Diagnosis and current state, organised by charge source.

| Looking for | Go to |
|---|---|
| **What to do with the bank** | [Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan) |
| **The upgrade plan** | [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) |
| **Battery options priced** | [Battery Comparison](https://github.com/hishma/svpacificloon/wiki/Battery-Comparison) |
| **Full project costs** | [LFP Conversion Costs](https://github.com/hishma/svpacificloon/wiki/LFP-Conversion-Costs) |
| **LFP reasoning in detail** | [LFP Options](https://github.com/hishma/svpacificloon/wiki/LFP-Options) |
| **What was measured, and when** | [Diagnostic Sessions](https://github.com/hishma/svpacificloon/wiki/Diagnostic-Sessions) |

---

## TL;DR

- **Chronic undercharge sulfated the whole bank** — it accepted only 1.5 A after
  three hours of absorption yet rested at 12.68 V, roughly 66–79 Ah locked up as
  hard sulfate across the 440 Ah. **Treatable where the plates survived**, and
  Lifeline publish the procedure
- ⭐ **String B is scrap, confirmed on the bench 1 September** — position 3 is
  **internally shorted** (5.87 V isolated, from a plateau it had held a week);
  position 4 is **dried out** (6.54 V isolated, above the ceiling with nothing
  connected). Neither is treatable (§5.2)
- **String A is worth saving.** Rested alone it reads **12.77 V — ~90%**, mildly
  sulfated and matched at a 0.10 V split. **Equalization is the indicated
  treatment** (§5.1a, §5.4)
- **No charge source terminates on acceptance current**, and the Magnum **skips
  absorption entirely above 12.8 V**. Both are firmware, unaltered since 2009 — **if
  this system undercharges, it always has.** §4 measures it doing so
- ⚠️ **How long the previous bank lasted is unknown** — the records are incomplete,
  and no service-life precedent can be drawn from them (§9)
- **The MS2012 cannot be configured for lithium.** Firmware Rev 1.8 is below every
  compatibility tier
- **Next: equalize string A**, then capacity-test it — the strings are split and the
  diagnosis is complete. The millivolt drop test is skipped; the 27 A acceptance
  reading retired the bad-connection hypothesis (§4, §5.1). See
  [Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan)
  Steps 5 and 6

---

## 1. Summary

### Finding 1 — both string B batteries have failed

Position 3 will not hold charge; position 4 is driven far above what a 6 V absorbent glass mat (AGM) can
sit at. Measured 31 July after a full charge and 24 hours' rest:

| Position | Rest | Approx. state of charge (SOC) |
|---|---|---|
| 1 | 6.39 | ~90% |
| 2 | 6.29 | ~77% |
| **3** | **6.02** | **well below 50%** |
| **4** | **6.66** | *above its 6.42–6.45 ceiling* |

**String A split 0.10 V · String B split 0.64 V**

*Rechecked 1 August 13:00 on charge — 6.43 / 6.33 / 6.05 / **6.71**, strings
12.77 / 12.77. Position 4 up another 0.05 V, string B's spread 0.66 V. See
[Diagnostic Sessions](https://github.com/hishma/svpacificloon/wiki/Diagnostic-Sessions) Session 3.*

Because the strings were paralleled, string B capped the whole bank and the imbalance
widened under charge — and string A was feeding it continuously. **Both strings were
separated on 30 August**; string A now rests 0.09 V higher without it (§5.1a).

> **Further evidence, 6 August 2026.** After 48 hours with no charge source at all,
> position 4 fell to **6.54 V** — 0.12 V, against 0.06 / 0.06 / 0.01 at the other
> three positions and 0.11 V across the bank. It lost more than its share, and
> remains above the 6.42–6.45 ceiling after two days' rest. Position 3 read **6.01**,
> unmoved from 31 July; its 6.25 on 4 August was surface charge that did not hold.
> [Diagnostic Sessions](https://github.com/hishma/svpacificloon/wiki/Diagnostic-Sessions) Session 6.

> ⭐ **Resolved on the bench, 1 September 2026.** Concorde declined to draw a
> conclusion from paralleled readings — *"their individual voltages can divide
> unevenly while the total string voltage remains the same"* — and set out three
> candidates. **Reading both batteries isolated, three days after removal, decides
> among them:**
>
> | Candidate | Verdict |
> |---|---|
> | String A feeding string B | **Real, and not the whole story.** Position 4 fell 6.66 → 6.54 off the bus and **stopped there**, still above its ceiling |
> | Uneven division within series string B | **True, and position 3 is why** — 5.87 V isolated, an internal short |
> | Water loss in position 4 | ⭐ **The surviving explanation.** 6.54 V with nothing connected is the battery's own voltage. Concentrated acid **reads high while holding little** |
>
> **Neither is treatable. String B is scrap.** §5.2 ·
> [Diagnostic Sessions](https://github.com/hishma/svpacificloon/wiki/Diagnostic-Sessions)
> Session 8 · full reply in
> [Lifeline Enquiry](https://github.com/hishma/svpacificloon/wiki/Lifeline-Enquiry).

### Finding 2 — no charge source terminates on acceptance current

The only criterion that indicates a full battery is current taper, and nothing on
this boat uses it. **The MC-612 terminates on field percentage; the Magnum on a
timer.**

> *This survives the planned replacement.* The **MultiPlus does not support
> tail-current termination either** — it lacks accurate internal DC current
> measurement. **The MPPTs remain the only source capable of the correct
> criterion** (§6.3), which raises the value of finishing the solar install.

**The Magnum's voltages, by contrast, are correct.** `AGM 1` at 14.3 V plus battery temperature sensor (BTS)
compensation gives 14.42 V predicted against 14.4 V measured. **Its fault is
duration** — 90 minutes where 3–4 hours is needed. Now raised to 180 minutes,
which is the maximum this firmware allows.

### Finding 2b — the Magnum also skips absorption entirely above 12.8 V

On connecting AC it reads resting voltage; above the threshold it goes straight to
float. **A partially charged bank arriving at the dock receives no absorption cycle
at all.** Firmware, not a setting.

### Finding 3 — the alternator has never had temperature compensation

The MC-TS-B — the Balmar bank temperature sensor — has its lug on the house bank, but
its lead is plugged into **terminal #14 on the MC-612 regulator**, which performs
over-temperature shutdown only. **Terminal #15 on the same regulator compensates.**
Moving two spade connectors fixes it (§6.2).

---

### ⭐ Finding 4 — the faults compound, and nothing has ever corrected them

Findings 2 and 2b would each be survivable alone. **Together, the bank has no
reliable path to a complete charge**, and that has been true since the charging
system was installed.

**The Magnum has been aboard since 2009 and the MC-612 with it, neither altered.**
Whatever these limits cost, they have been costing it for as long as the equipment
has been fitted. §9 sets out why the records cannot tell us how many banks that is.

> **⚠️ The 2022 refit is not the explanation.** Refrigeration moved onto the
> batteries — but it
> runs intermittently, on longer trips, deliberately cycled to spare the compressor —
> **and bank capacity doubled in the same refit, 220 to 440 Ah.** Those pull in
> opposite directions and nothing measures which won. What the refit did *not* change
> is the charging. See §9.

**Lifeline name the mechanism:** *"if the recharge does not return 102 to 110% of the
discharged capacity, the battery's state of charge will gradually 'walk down' as it
is cycled leading to premature failure."* **§4 measures that happening** — 27 A
acceptance, a 1.5 A tail while resting at 12.68 V, and the wake-and-refill loop
caught live below. No history is required to establish it.

#### The arrival trap — still the operative mechanism

| | On essentially every arrival |
|---|---|
| **1** | **Motor in ~30 minutes**, alternator at 80–95 A. Puts **40–47 Ah** in — real bulk work — but **cannot complete absorption**, which needs 3–4 hours |
| **2** | **Arrive with the bank elevated** — 13.0–13.4 V immediately after shutdown, 12.9–13.0 an hour later, approaching 12.8 only after several hours |
| **3** | **Connect shore power inside that window** → above 12.8 V → **bulk and absorption skipped** |
| **4** | **Float only.** After four hours the charger switches off (Battery Saver), waking at 12.7 V for four more hours, repeating |

> **The alternator's useful work is precisely what disqualifies the shore charger
> from finishing the job.** The bank arrives part-charged, and the one source
> capable of completing the charge declines to start *because* it is part-charged.

**The boat then cycles between ~12.7 V and float voltage, never receiving an
absorption cycle.** That is maintenance, not charging — and it is the mechanism
that sulfated this bank while both charge sources appeared to work normally.

**It is self-concealing.** The ME-RC shows `Float Charging`, which looks like a
healthy bank being maintained rather than a starved one being refused.

> ⭐ **Observed directly, 1 August 13:00.** After days on shore power the bank sat
> at **12.7 V taking 8.8 A** — the wake-and-refill leg of this loop — while the
> ME-RC displayed **`Full Charge`**. Predicted behaviour and concealing display,
> both witnessed. See
> [Diagnostic Sessions](https://github.com/hishma/svpacificloon/wiki/Diagnostic-Sessions)
> Session 3.

**None of it is configuration.** The trap opens only when the hardware changes.
Until then it must be worked around deliberately — see the standing rule in §8.

> ⚠️ **The absorption setting was defensible until 2022.** Absorption time is not
> exposed as a setting on the ME-RC — it is a lookup from a declared bank capacity,
> so re-specifying the charge regime after a load change requires knowing that
> `Batt AmpHrs` is really a duration control. **To get the absorption time Lifeline
> specify for a deeply cycled 440 Ah bank you must overstate capacity by roughly
> 2.5×** — which is exactly what raising it to 1000 did. The one setting that
> mattered was invisible as a setting.

---

### Consequence for planning

**The bank's prognosis is open, not closed.** The 31 July measurements point to
**sulfation rather than a shorted cell**, which is treatable — see §5.1.

**The inverter/charger does not survive a lithium conversion.** Inverter firmware
is **Rev 1.8**, below every documented compatibility tier, so the `Custom` battery
type is unavailable and lithium iron phosphate (LFP) voltages cannot be set (§6.1).

**Lifeline prohibit mixing new and old within a bank**, so if replacement is the
answer it is all four.

---

## 2. Current state

**Done 30–31 July 2026:**

- ✅ Nanopulser removed — valid rest measurements possible for the first time
- ✅ ME-RC settings read and recorded (§6.1)
- ✅ `Batt AmpHrs` 400 → 1000, absorption 90 → **180 minutes, confirmed exact**
- ✅ `Charge Rate` → 100% · `LowBattCutOut` → 11.0 V
- ✅ Full charge cycle observed with tail current captured (§4)

**Still unknown, and the analysis cannot close without it:**

- **Compartment height profile** — **the one remaining gate on the battery order.**
  The sizing rule is as much capacity as fits at a reasonable price, so this
  measurement decides what to buy
- **Daily consumption** — validates the choice and informs habits; no longer a gate
- **Is string A worth keeping?** Needs the split, a rest, then equalization
- **Source of the 0.3 A residual draw** — 7.2 Ah/day, untraced
- **Sensata on Rev 1.8** ([Sensata Enquiry](https://github.com/hishma/svpacificloon/wiki/Sensata-Enquiry))

> **This document is the analysis: what the system is, and what is wrong with it.**
> What to do about it — solar, the immediate work, and the replacement decision — is
> [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) §6, tracks **A**, **B** and **C**.
> The step-by-step bank procedure is [Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan).

---

## 3. System inventory

### The schematic

![Pacific Loon charging system schematic](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/pacific-loon-charging-schematic.svg)

**Two-wire DC, in conventional symbols.** Solar, alternator and shore power occupy
separate columns and converge on one positive stud; a fused distribution block
feeds the voltage regulator and the Duo Charge; the house, start and parallel
switches sit in a band below the batteries; each battery negative carries its own
shunt and monitor.

> ✅ **Maintained, and not covered by the ⚠️ staleness warning the four
> [Instruments](https://github.com/hishma/svpacificloon/wiki/Instruments) network
> diagrams carry.** This is the **now** drawing; the **future** is in
> [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) §5.
>
> ⭐ **The bank is drawn at 440 Ah, and that is deliberate.** It is what is installed and
> **what the whole system is sized for** — the cable gauges, the ANL rating, the
> alternator and the charger all belong to a 440 Ah bank. Since 30 August it has run on
> one string at 220 Ah, which is **a temporary state rather than a redesign**. Drawing
> 220 would describe the interim and hide why everything is rated as it is. The split is
> a footnote on the drawing; the detail is in
> [Bank Recovery Field Card](https://github.com/hishma/svpacificloon/wiki/bank-recovery-field-card).
>
> **The sense question it left open is now answered** — the regulator senses at the
> ANL load stud, via the six-way fuse block. See §5.5.
>
> Control wiring is out of scope throughout — the three temperature sensors are not
> drawn, and neither are the six-way fuse block's two Xantrex supply positions.

#### The same system in block form

**Easier to read than the schematic, and the version to talk someone through.** Part
numbers, cable IDs and gauges, at the cost of the electrical precision the circuit
drawing carries. The two are companions, not alternatives.

![Charging system, positive side, block form](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/pacific-loon-charging-positive.svg)

![Charging system, negative side, block form](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/pacific-loon-charging-negative.svg)

**Detail A — the galvanic isolator**, an antiparallel diode pair in the AC grounding
conductor with a capacitor across it:

![Detail A, galvanic isolator internal topology](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/pacific-loon-detail-a-galvanic-isolator.svg)

✅ **The drawing is confirmed by the label**, photographed 27 August 2026 — *"capacitor
installed in circuit"*, which is the element drawn across the diode pair.

### Batteries

| Item | Detail |
|---|---|
| House bank | 4 × Lifeline GPL-4CT, 6 V AGM, 220 Ah each, 2S2P — 12 V / ~440 Ah |
| House installed | May 2022, under previous ownership |
| Start battery | Lifeline GPL-27, 12 V AGM, 745 CCA. November 2024. **Healthy — 12.9 V at rest** |
| Compartment | Dry, no swelling or electrolyte residue |

### Charge sources

| Item | Detail |
|---|---|
| Engine | **Beta Marine B30**, heat-exchanger cooled. Repowered October 2025 |
| Alternator | **Mahle AAK4855**, 14 V / 120 A, P/N 11.204.479, code 23-128. Beta rebadge 200-27432. **No published output curve** |
| Belt | Poly-V serpentine, **6PK** — Beta V-belt-to-serpentine upgrade kit, fitted |
| Regulator | **Balmar MC-612**. Confirmed live — field wire landed, `FE` responds |
| DC-DC to start | Balmar DDC-12/24 Digital Duo Charge, 30 A |
| Inverter/charger | **Magnum MS2012**, 2000 W / 100 A charger. **Firmware Rev 1.8** |
| Charger remote | Magnum ME-RC, Rev 1.2 |
| Solar | Victron SmartSolar maximum power point tracking (MPPT) 75/10 × 2, SunPower 50 W + 95 W. **Both controllers and both EGIS breakers installed; the 95 W panel connected and working, 31 August 2026.** The 50 W panel is on hand and deliberately deferred |

### Monitoring

| Item | Detail |
|---|---|
| House monitor | Xantrex — **no model number on the unit**, generic manual. Sign convention: **positive = into the bank** |
| House shunt | Installed, negative bus bar above it. **No readable markings** |
| Start monitor | **Ample Power "Energy Monitor"** — own shunt. Vendor defunct |
| **Balmar MC-TS-A** | **Installed** on the alternator |
| **Balmar MC-TS-B** *(bank temperature)* | **Lug on battery 2 negative; lead on MC-612 terminal #15** since 30 August. Was on #14 — over-temp shutdown only, no compensation — and its lug was on battery 4, which left with string B |
| **Magnum BTS** | **Installed and working** — 21 °C |
| Pulse desulfator | Nanopulser PG-12N — **removed 30 July 2026** |
| Residual load | **0.3 A** with everything off (~7.2 Ah/day). Source unidentified |

### AC shore side

**ProMariner ProSafe One** — three units, all present: isolator at the shore
inlet, control module at the AC mains, remote display above the panel, four-wire
sense cable. Tests reverse polarity, ground continuity and
isolator integrity on connection, on push-to-test, and every 3 hours.

**The isolator, read off the case 27 August 2026:**

| | |
|---|---|
| Model | **ProSafe ZincSaver 30**, PN **22033** |
| Input | 120/240 VAC, 50/60 **Hz** |
| **Rated** | **41 A continuous duty** — *"may be used on 30 Amp shore cord"* |
| Topology | *"Capacitor installed in circuit"* — as drawn in detail A |
| Listings | Marine UL Listed, galvanic isolator **3GF1** · Ignition protected **ISO 8846** |

**So it is the 30, and it is not merely matched to the inlet — it carries 41 A
continuous against a 30 A shore cord, 11 A of headroom.** *The model number names
the shore cord the unit suits, not the device's own rating, which is why the two
figures differ.*

> ### ⚠️ A-28 compliance depends on the monitoring system, not the isolator
>
> The case carries both claims, and the second is the operative one:
> *"Meets or exceeds requirements of ABYC A-28"*, and — separately —
> **"This device by itself does not comply with the ABYC Standard A-28… To comply
> it must be used along with the ProSafe monitoring system."**
>
> **So the control module and remote display are not accessories, they are what makes
> the installation compliant.** All three units are present, but **nothing has ever
> confirmed the monitoring is actually reporting.** If it has failed silently, the
> boat's isolator is out of compliance and nothing else would tell you.
>
> ⬜ **There is no test to run — read the display.** It fires on every shore
> connection and every 3 hours regardless, so the answer has been sitting above the
> electrical panel all along, unread. Push-to-test only forces a fresh one. See §10.

**Panel architecture:**

```
Shore → AC MASTER → bus ─┬─ OUTLETS (port, incl. GALLEY)  ← shore only
                         ├─ WATER HEATER                   ← shore only
                         ├─ SPARE                          ← shore only
                         └─ INVERTER CHARGER ─→ MS2012 AC IN
                                                     │
                                   MS2012 AC OUT ────┴─┬─ STARBOARD OUTLETS
                                                       └─ SPARE
```

---

## 4. Measurements

### Bank layout, left to right as installed

| Position | String |
|---|---|
| 1 (left) | A |
| 2 | A |
| 3 | B |
| 4 (right) | B |

Totals reconcile, confirming the pairing. Crossed pairing would give 12.2 V and
12.9 V, and paralleled strings cannot sit 0.7 V apart.

---

### ⭐⭐ 31 July 2026 — charge cycle, 19:00 onward

**The tail-current measurement this project was working toward.**

| Time | Reading |
|---|---|
| Before connecting | **12.50 V** at the posts — *reached by running the fridge; at the 12.68 V rest figure it would likely have floated* |
| 19:00 | Shore on. **Entered `Bulk`** |
| Almost immediately | **`Absorb`** — ME-RC 14.2 → 14.3 V, **Xantrex 14.4 V** |
| 21:50 (2 h 50 m) | Still `Absorb`. **Xantrex current 1.5 A** |
| 22:00 (3 h 00 m) | **`Float`**, ~13.3 V. Xantrex −1.2 A |
| ~22:15 | Float 13.0 V. Xantrex **−1.0 A**, fluctuating. *Load: a few lights* |

#### 1 — `Batt AmpHrs` works, exactly

Absorption ran **precisely 180 minutes**. The 400 default would have ended it
around 20:30. **Rev 1.8 honoured the lookup without deviation** — unlike the three
settings where it exposes less than documented (§6.1).

#### 2 — Absorption and float voltages both correct

| | Predicted | Measured |
|---|---|---|
| Absorption | `AGM 1` 14.3 + 0.12 compensation = **14.42** | **14.4** |
| Float | `AGM 1` 13.1 + 0.12 = **13.22** | **~13.3** |

#### 3 — ⭐ The bank is sulfated

**Tail current tapered to 1.5 A** — *below* the 2.2 A end-amps figure for 440 Ah.
The shorted-cell signature is current that **stalls at a higher value and stops
falling**. That is not what happened.

> ⚠️ **This measurement cannot see inside string B, and position 3 is shorted.**
> Session 7 established that **~90% of charge current went to string A** — so the
> whole-bank taper describes string A's plates and is nearly blind to the other pair.
> The two results do not conflict; the taper was never able to test string B.
> §5.2 · [Diagnostic Sessions](https://github.com/hishma/svpacificloon/wiki/Diagnostic-Sessions)
> Sessions 7 and 8.

#### 4 — The negative float current is surface charge, not a fault

After three hours at 14.4 V the bank's terminal voltage sits **above** the
~13.22 V float setpoint, so the charger outputs nothing and the standing load is
supplied by the battery until surface charge dissipates.

| | |
|---|---|
| Residual draw, everything off | 0.3 A |
| A few lights | ~0.5 A |
| **Expected** | **~0.8–1.0 A** |
| **Measured** | **−1.0 A** ✅ |

⬜ *Confirm at 1–2 hours into float — should reach roughly zero.*

---

### ⭐ 31 July 2026 — 24-hour rest, Nanopulser removed

**The first uncontaminated rest measurement.**

| Position | 31 Jul rest | 30 Jul surface | Prior rest *(contaminated)* |
|---|---|---|---|
| 1 | **6.39** | 6.49 | 6.3 |
| 2 | **6.29** | 6.39 | 6.3 |
| **3** | **6.02** | 6.06 | 5.9 |
| **4** | **6.66** | 6.81 | 6.6 |

String A **12.68 V** · String B **12.68 V** · **Start battery 12.9 V**

**String A split 0.10 V · String B split 0.64 V**

> **Position 4 at 6.66 V after 24 hours' rest cannot be held there unaided.**
> String A is still driving current into string B with everything disconnected —
> and this reading is no longer explicable as a Nanopulser artefact.

**Bank at 12.68 V ≈ 82–85% SOC.** After a complete charge cycle *and* 24 hours'
rest, the bank does not reach full. **The split narrows at rest** — 0.64 V against
0.75 V under surface charge — consistent with position 4 being driven upward during
charging.

---

### 30 July 2026 — surface charge, 17:15

Taken immediately after a complete shore charge, with charger, inverter and house
switch off and the Nanopulser still fitted.

| Position | Volts |
|---|---|
| 1 | 6.49 |
| 2 | 6.39 |
| 3 | **6.06** |
| 4 | **6.81** |
| String A / String B | 12.88 / 12.88 |

### Also measured, 30 July

| Reading | Value | Note |
|---|---|---|
| Xantrex at float | **+0.2 A** | *Not a fullness test — float is ~1 V below absorption* |
| Xantrex **amp-hours** | **90** | ⚠️ **Convention unresolved.** If consumed, ~80% SOC on 440 Ah — matching the resting-voltage inference. **Resolve with a load test** |
| Xantrex residual, all off | **−0.3 A** | ~7.2 Ah/day |
| House switch off | **Does not kill the Xantrex or ME-RC** | Both fed upstream |

*Charge history that session: bank rested ~36 h, owner connected shore power,
observed **bulk → absorb (~90 min) → float**.*

### Session history

| Condition | DMM at posts | Xantrex | Magnum |
|---|---|---|---|
| Shore charge, 24 h rest | 12.75 | 12.75 | 12.90 |
| Alternator charge, 48 h rest | — | 12.64 | 12.80 |
| ~36 h rest | 12.6 | 12.69 | 12.90 |

*All taken with the Nanopulser connected and therefore suspect.*

---

## 5. The bank

### 5.1 Viability — assessment as of 26 August 2026

> ## ⭐ Session 7 qualifies this section — read it first
>
> **The 26 August charge, from a bank 44.6 Ah down, took ~64 A** and tapered
> **52 → 24.5 → 14.9 → 4.2 A**
> ([Diagnostic Sessions](https://github.com/hishma/svpacificloon/wiki/Diagnostic-Sessions)
> Session 7). Two consequences:
>
> - **⚠️ Every acceptance figure below was measured on a nearly-full bank.** The
>   31 July 1.5 A tail followed a sag of a few amp-hours, and 2 August's 27 A followed
>   a removal of roughly **1.3 Ah**. A bank with nothing to replace tapers at once
>   whatever its condition, so those numbers describe **state of charge as much as
>   health**.
> - **⭐ And ~90% of that current went into string A** — ~58 A against string B's
>   ~6 A. **The good pair accepts charge vigorously.** Whatever is wrong with this
>   bank is concentrated in string B.
>
> **What survives unqualified is the resting-voltage evidence** — 12.68 V after a
> complete charge, 12.57 V after 48 hours — because rest voltage does not care how
> the bank was charged. But those are *whole-bank* figures, and string B drags them
> down. **String A rested alone reads 12.77 V** (§5.1a), which is the figure that
> applies to the bank now in service.

#### The finding: sulfation, not a shorted cell

After three hours of absorption at a correct 14.4 V the bank accepted only
**1.5 A** — below the 2.2 A end-amps figure — yet rests at **12.68 V**.

> **A bank that finishes charging yet rests low is Lifeline's own description of
> sulfation.** Roughly **66–79 Ah is locked up as hard lead sulfate** that will not
> reconvert at normal charging voltages.

**The rest test says the same thing independently.** Left 48 hours with no shore
power, the bank settled at **12.57 V** — against the **13.0 V** §5.3 requires after
four hours' rest for full charge, and the **12.8 V** Lifeline call healthy. Twelve
times the required rest, and it still cannot produce a full-charge open-circuit
voltage; 12.57 V sits at the 12.5 V storage-boost trigger, just above the
**12.2–12.5 V band Lifeline define as sulfated.** Tail current and rest voltage now
give the same verdict from opposite directions.

#### Verdict

**As a 440 Ah bank: finished.** Not from one failed cell but because all four are
sulfated to some degree and two are badly compromised. Position 3 will not accept
charge; position 4 has been driven above its natural ceiling on every cycle, which
is grid-corrosion territory.

**String A alone: plausibly worth saving.** 6.39 / 6.29 with a 0.10 V split is a
matched pair that is *sulfated rather than damaged* — and it has now measured a
**0.10 V split on three separate occasions**, most recently 6.33 / 6.23 summing to
12.57 after 48 hours' rest. The pair intended for conditioning is sound.

> ⚠️ **But even the good outcome is 220 Ah — about 110 usable.** That is a season
> or two of present sailing, not a foundation for retirement cruising. **It buys
> time, not a solution.**

#### The one alternative, and it is excluded

The bank reached 14.4 V **almost immediately** from 12.5 V, which is consistent
with sulfation **or with a high-resistance connection**. **The 2 August charge
settled it.**
[Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan)
Step 1 set the interpretation in advance — **10–30 A means the bank is not
accepting; 80–100 A means current is flowing but voltage is being lost between
charger and battery.** The bank took **27 A** at 14.4 V with nothing upstream
limiting it (§4).

> **A bad joint produces the opposite reading** — high current, with the voltage
> dropped across the joint instead of reaching the plates. 27 A is the signature of
> degraded plates. *A bad joint would have been a much better problem to have.*

⚠️ **What that does not cover** is joint resistance *within string B*, as the
reason it aged faster than string A. That is a different question from why the bank
as a whole accepts so little, and the total acceptance figure cannot reach it —
see §5.5.

---

### 5.1a String A alone — measured 1 September 2026

**The first rested reading of string A without string B attached**, 18 hours after
the charger came off, 4.1 Ah down.

| | Pos 1 | Pos 2 | String A | Condition |
|---|---|---|---|---|
| 31 July | 6.39 | 6.29 | 12.68 | paralleled, 24 h from full |
| 6 August | 6.33 | 6.23 | 12.57 | paralleled, 48 h, no charge source |
| **1 September** | **6.43** | **6.33** | **12.77** | **alone, 18 h from full** |

⭐ **Removing string B is worth 0.09 V of resting voltage** — same test, same starting
condition, one variable gone. String A had been draining into string B continuously.

**But 12.77 V is ~90% SOC** on the §5.3 table with under 2% actually removed. Add
those amp-hours back and it still falls short of the 12.85–12.9 V a full 12 V AGM
holds. **Roughly 18–20 Ah is locked as sulfate** — against 66–79 Ah for the 440 Ah
bank, and it sits nowhere near the **12.2–12.5 V** Lifeline call sulfated.

> **Mildly sulfated, and treatable.**
> [Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan)
> Step 3 set the brackets before the reading — near 12.85 → sound, 12.6–12.7 →
> sulfated as measured. **12.77 lands between them**, and §5.4 is the indicated
> treatment.

**The split is 0.10 V for the fourth consecutive reading**, unchanged across five
weeks and a re-wiring. Position 1 sits in the 6.42–6.45 full-charge band; position 2
reads ~80%. Stable, so not deteriorating — but **in series position 2 sets what the
string delivers**, so string A's working capacity is its weaker battery's.

⚠️ **18 hours, not the 24 the table assumes.** Surface charge is long gone by then and
the settled figure would be marginally **lower**, not higher.

---

### 5.2 The failure mechanism

**Both string B batteries have failed, by different routes.** The isolated readings
of 1 September separate them; string B is scrap and neither failure is treatable.

| | Pos 3 | Pos 4 |
|---|---|---|
| 31 July, paralleled, 24 h | 6.02 | 6.66 |
| 6 August, paralleled, 48 h | 6.01 | 6.54 |
| **1 September, isolated ~3 days** | **5.87** | **6.54** |

**Why 6.54 V is the tell.** A Lifeline 6 V AGM tops out near **6.42–6.45 V** open
circuit. Position 4 holds **6.54 V with both terminals bare** — the same figure it
reached on the bus in August, returned to after a full charge on 26 August. **No
current can be flowing into an isolated battery**, so the elevation is the battery's
own.

> ⭐ **That leaves water loss**, the third of the three candidates Lifeline set out on
> 7 August: **concentrated acid raises open-circuit voltage while lowering capacity.**
> It also explains string B accepting ~6 A in bulk and 1.6 A in absorption on
> 26 August — a battery reading high with nothing in it. **An AGM cannot be
> re-watered.**

**And the loop closes.** Being driven above its ceiling on every cycle is what dries
an AGM out: overvoltage → gassing → water vented past the valve → concentrated
electrolyte → a permanently elevated resting voltage and lost capacity. **The
overcharge is the cause; the high reading is now the symptom rather than the
evidence.**

**Why position 3 is an internal short, not sulfation.** It held **6.01–6.02 V for a
week** in the boat, then fell **0.14 V below its own floor** once isolated with no
load at all. 5.87 V is below the bottom of the §5.3 table — effectively empty. A
healthy Lifeline AGM loses **1–3% per month**
([Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan)
Step 4): anything that empties itself over days is shorted internally, and **no
voltage will fix that.**

**Why two batteries and not four.** All four lived in the same box on the same
charging system, and chronic undercharge degrades a bank roughly evenly — as it did,
since positions 1 and 2 remain matched at 0.10 V. What it does not explain is one
unit diverging. **Position 3's short is the initiating defect**; once it could no
longer hold its share, string A pushed the remainder through position 4 to match the
parallel bus, and position 4 gassed itself dry making up the difference.

> **String A was paying for it throughout.** It rests **0.09 V higher** with string B
> removed (§5.1a) — the drain was real, and it is now stopped.

**Note on position 3's location.** Inner batteries run warmer, and heat accelerates
degradation. But position 2 is equally inner and reads fine, so heat alone is not
the explanation.

**Under charge the interpretation inverts:** a degraded battery reads **higher**,
because more of the applied voltage lands across its elevated internal resistance.
A bank with a shorted cell stalls at a higher acceptance current and stops falling
rather than tapering.

---

### 5.3 Reference values (Lifeline AGM)

All figures from [Technical Manual](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Lifeline-Technical-Manual.pdf)
6-0101 Rev. F §5.4 unless noted. *(The manual numbers two different tables "5-2" —
charging voltages are Table 5-1, absorption times and conditioning voltages both
claim 5-2. Cite by section, not table number.)*

**The full-charge criterion — the one everything here turns on**

> *"The battery is considered to be fully charged when the current drops below
> **0.5% of the battery's rated capacity** (0.5A for a 100Ah battery)."*

- 440 Ah bank: **2.2 A** · 220 Ah string: **1.1 A** · GPL-27 (100 Ah): **0.5 A**
- *"The absorption stage will typically last **2 – 4 hours** before the current
  reaches this level."*
- Confirm by open-circuit voltage (OCV) too: fully charged is **2.17 V/cell or higher — 13.0 V for a 12 V
  battery** — after at least **4 hours** of rest, "regardless of the battery
  temperature" (FAQ 9).

**Why undercharge compounds** — the manual's own statement of this bank's failure:

> *"If the recharge does not return **102 to 110% of the discharged capacity**, the
> battery's state of charge will gradually 'walk down' as it is cycled leading to
> premature failure."*

**Charging voltages** — 77 °F, ± 0.1 V. **For a 6 V battery, divide by 2.**

| | 12 V | 6 V |
|---|---|---|
| Absorption | **14.30 V** | 7.15 V |
| Float | **13.30 V** | 6.65 V |

Temperature-compensated (Table 5-1): at **70 °F — absorption 14.41, float 13.39**;
at 60 °F, 14.56 / 13.54; at 80 °F, 14.27 / 13.25. Linear coefficient for chargers
that use one: **0.0022 V/cell/°F — 0.013 V/°F for a 12 V battery**.

> The **14.4 V** figure used throughout this document is the top of the 14.3 ± 0.1
> tolerance, and is *exactly* right at the 70 °F this compartment runs — Table 5-1
> gives **14.41 V**. The measured 14.45 V is therefore correct, not high.

**Recommended absorption time, by average depth of discharge**

| Average depth of discharge (DOD) | Absorption time |
|---|---|
| Less than 30% | 2 hours |
| 30 – 50% | **3 hours** |
| More than 50% | 4 hours |

> This vindicates raising `Batt AmpHrs` 400 → 1000: it took absorption from 90
> minutes to **3 hours**, the manual's figure for 30–50% DOD. The manual adds that
> the time "may need to be fine-tuned… to assure the batteries consistently reach
> full charge per the criteria given above."

**Charger sizing.** For repetitive cycling deeper than 50% DOD, output should be at
least **0.2C — 88 A for this 440 Ah bank**; below that "the cycle life of the
battery may be negatively affected." In-rush tolerance is up to 5C. Recharge time
≈ [(DOD/100) × Rated Ah ÷ charger amps] + absorb time.

**Storage** (§5.1). Boost every **90 days**, or when OCV falls to **12.5 V**
(6.25 V per 6 V battery, ≈75% SOC), at **14.4–15.0 V** (7.2–7.5 V) until current
falls below 0.5% of rated capacity. Store *"in the coolest environment available,
preferably not exceeding 68°F (20°C)"* — the warmer the store, the faster the
self-discharge and the more often it needs boosting. Warranty requires boost
charging in storage and installation within 12 months of factory ship date.

**Self-discharge** (Table 3-1): **1 to 3% per month** at room temperature, and
*"remains stable over life"* — unlike flooded, which starts at 5–10% and worsens.

**Temperature range** *(manual, section 4.5)*

| | |
|---|---|
| Storage, fully charged | **−67°F to 122°F** (−55°C to 50°C) |
| Operating | **−40°F to 160°F** (−40°C to 71°C) |

**Temperature and life** — the rule of thumb that matters most:

> *"battery life decreases by **50% for every 10°C rise** in temperature. Thus, a
> battery that lasts 6 years at 25°C will last 3 years at 35°C, 1.5 years at 45°C…
> Similarly, a battery that lasts 1000 cycles at 25°C will last 500 cycles at 35°C,
> 250 cycles at 45°C."*

**This clears heat as a suspect here.** The compartment measured **21°C** — at or
below the 25°C reference — so the bank has been living at its rated temperature.
Nothing was lost to heat, which leaves undercharge as the explanation, consistent
with §5.2. The manual also warns that *"the temperature of the battery itself and
ambient temperature can be vastly different"* because of thermal mass, so the BTS
reading at the battery is the one to trust.

**Capacity in cold.** A battery operating continuously at **0°F (−18°C) delivers
only about 60%** of its room-temperature capacity. Reduced output, not damage.

**Freezing** (Table 6-2) — state of charge sets the freezing point:

| SOC | Electrolyte freezes at |
|---|---|
| 100% | −70°C (−94°F) |
| 75% | −47°C (−53°F) |
| 50% | −25°C (−13°F) |
| 25% | −13°C (9°F) |
| 0% | −6°C (21°F) |

**Relevant to winter layup.** A full bank cannot freeze in any climate this boat
sees; a **discharged one freezes at 21°F**. A sulfated bank sitting part-charged
through a winter, with the 0.3 A residual draw still pulling 7.2 Ah/day, moves *down*
this table. Frozen batteries thaw at room temperature for at least 24 hours before
charging — and a cracked container is scrap.

**Overcharge tolerance.** More forgiving than gel: *"increasing the charging voltage
1.0V above the recommended… results in only a **23% reduction** in cycle life"*
(gel loses 60% at +0.7 V). This is the headroom that makes conditioning at 15.5 V
safe — but it is headroom, not licence.

**Thermal runaway** (§6.4) can *"only occur if the battery is at high ambient
temperature and/or the charging voltage is set too high."* Concorde know of no
Lifeline AGM that has failed this way. Keep batteries away from heat sources and
direct sunlight, with air circulation around them.

**Open-circuit voltage after 24 h rest**

| SOC | 12 V bank | 6 V battery |
|---|---|---|
| 100% | ~12.85–12.9 | ~6.42–6.45 |
| 90% | ~12.75 | ~6.38 |
| 80% | ~12.65 | ~6.33 |
| 50% | ~12.3 | ~6.15 |

**Lifeline's sulfation test.** A battery that has "finished" charging yet rests at
only **12.2–12.5 V** is sulfated; healthy is **12.8 V or higher**.

---

### 5.4 Equalization — the indicated treatment

**Lifeline recommend equalizing their AGMs.** Their technical note answers
directly: *"The short answer is Yes! Our batteries are hand built and have large
inter-cell connections, allowing them to be equalized."*

They aim it at boats like this one: *"especially sailing vessels, cannot always
fully recharge every day. As a result you will need to equalize."*

| Parameter | Value |
|---|---|
| Voltage | **15.5–16.3 V** — but see the temperature table below |
| Duration | **6–8 hours** (the manual says a flat 8) |
| Precondition | A normal charge completed, batteries at float |
| Repeats | **2–3 times** depending on sulfation |
| Current | Not critical — 5–20 A typical |

**The two Lifeline sources differ, and the manual is the more precise one.** The
figures above are verbatim from the technical note. The
[Technical Manual](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Lifeline-Technical-Manual.pdf)
section 5.5 calls the same operation a **Conditioning Charge** — *"an Equalizing
Charge may be used to provide a Conditioning Charge for Lifeline batteries"* — and
specifies **8 hours** at **2.58 volts per cell — 15.5 V for a 12 V battery — at 77°F**, with the
voltage **temperature-compensated** per its conditioning table:

| °F | V | °F | V |
|---|---|---|---|
| 30 | 16.27 | 77 | 15.48 |
| 40 | 16.07 | 80 | 15.44 |
| 50 | 15.89 | 90 | 15.32 |
| 60 | 15.73 | 100 | 15.21 |
| 70 | **15.58** | 110 | 15.12 |

So the note's 15.5–16.3 V band is that curve flattened into a range. **Pick the
voltage by battery temperature, not from anywhere in the band** — 16.3 V is the
30°F figure, and applying it to a compartment at 70°F is a serious overcharge.
At the **21°C / 70°F** the Magnum BTS reported, the figure is **15.58 V**.

> ⚠️ **These are 12 V figures, and this bank is 6 V batteries.** Both of the
> manual's tables carry the same footnote:
> *"For a 6 volt battery, divide the voltage by 2."* A series string of two 6 V
> batteries takes the full 15.58 V across the pair — **7.79 V per battery**. Check
> each battery against that, not against the string figure.

> ⚠️ **Never on the assembled bank.** With string B at 6.02 / 6.66, applying 15.5 V
> forces those two to divide it and **position 4 would go above 8 V.** Split the
> strings first.

**The manual's section 5.9 independently indicates conditioning here:** *"If individual
battery voltage readings during float charge vary by more than… 0.30 volt for 6V
batteries… then a conditioning charge per Section 5.5 is recommended."* String B
measured **0.75 V** apart — two and a half times that threshold.

**Routine prevention, once the bank is healthy.** The manual also covers systems that
rarely reach full charge — exactly this boat: *"a routine conditioning charge may
[be] helpful in preventing capacity loss due to sulfation… every 3 weeks for 4
hours… the optimum frequency will be between 2 and 4 weeks."* Shorter and more
often than the recovery treatment.

**On the Magnum:** it delivers 15.5 V — the bottom of the range — for **4 hours**,
then returns to float automatically. It needs re-triggering to reach 6–8.
**`AGM 1` is the battery type to keep**; `AGM 2` and `GEL` disable equalization
entirely.

**The limit of the technique:** equalization reverses *sulfation*, not an internal
short. The multi-day self-discharge test distinguishes them — procedure in
[Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan).

**Worth an email first.** Lifeline offer to design a routine for a specific vessel
and have clearly seen this failure pattern on sailboats. **Sent 4 August 2026** —
[Lifeline Enquiry](https://github.com/hishma/svpacificloon/wiki/Lifeline-Enquiry).

---

### 5.5 Bank wiring and current sharing

> **The takeoff geometry is now traced** — see *The bank as wired* below.
> **Interconnect matching and the battery sense termination are not.** Do those at
> Step 2 of
> [Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan),
> while the terminals are exposed — the only convenient moment.

#### Why it matters on a 2S2P bank

**Two parallel strings share current in inverse proportion to path resistance.** If
the main positive and main negative both leave from the same end of the bank, the
nearer string sits on a shorter, lower-resistance path and takes a **larger share of
both charge and discharge current.**

**Either way, one string ages faster than the other:**

| | |
|---|---|
| **The favoured string** | Cycles deeper on every discharge and takes more current on every charge. Wears out first from use |
| **The disfavoured string** | Chronically undercharges — it never quite catches up during absorption. Sulfates first |

Over years that produces exactly the divergence measured here: **one string sound,
one failed.**

#### The fix — diagonal takeoffs

**Main positive from one corner of the bank, main negative from the diagonally
opposite corner**, so every path through the bank has the same total length. Also
required:

- **Interconnect cables matched** in length and gauge
- **Terminals clean and correctly torqued.** A single high-resistance joint does the
  same thing as an asymmetric layout
- **Batteries of the same age and manufacture date** — mandatory for Lifeline anyway

#### ⚠️ The battery sense wire

**The MC-612's positive battery sense should terminate on the house bank positive
post, not the alternator output.** Sensing at the alternator means the regulator reads
*its own output voltage* rather than the battery's, so any drop between the two goes
uncorrected and **the bank charges low by exactly that drop** — silently, and on top
of every other fault in §6.2.

**Balmar permits either.** The manual lists the alternator's positive output *first*
among workable sensing locations, alongside the common side of a battery switch and
the battery post itself — while terminal #2's own description says the wire *"must see
battery voltage directly for proper operation."* So alternator-side sensing is a
**standard installation that gives up accuracy**, not a wiring error: an improvement
available, not a defect found.

**Balmar supplies both wires with their own inline ATC fuses — 1 amp on the sense
pigtail, 10 amp on the RED power wire — but this boat does not use them.** Both feed
from the **Blue Sea fuse block** beside the regulator, on glass fuses. **Rating still
identifies them**: colour and gauge do not.

> ⭐ **Answered, 30 August 2026: it senses downstream of the ANL.** The sense wire runs
> from MC-612 terminal #2 to **position 4 of the Blue Sea fuse block**, and the block's
> supply lands on **the ANL load stud** — not the engine-bay stud, which is
> a 2/0 run further aft and is where the alternator and windlass land. **So the regulator
> measures a point one heavy run closer to the battery than the alternator does**, and
> reads high by the ANL's drop whenever the bank is charging.
>
> **Rank it honestly: the drop missed is one ANL fuse.** Tens of millivolts at 80 A,
> against a 14.18 V absorption setpoint that is 0.22 V low — a rounding error, and
> smaller than it looked before the run was traced on 31 August.
>
> **The Magnum charger lands on the ANL load stud too**, so on shore power the sense point and
> the charger's output are the same node. It is only the alternator that sits a heavy
> run away.

#### The main positive run — **2/0 AWG**

**Battery 1 positive → ANL 200 A → ANL load stud → engine-bay stud, 2/0 AWG throughout.** Read at
the boat, 31 August 2026.

**It sizes the lithium conversion as well as the present system.** The Class T that
replaces the ANL is **300 A**, and 2/0 is the minimum gauge that fuse may protect — so
the existing run carries over unaltered, and **the ANL is removed rather than re-rated.**
See [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) §5.

> ⚠️ **2/0 at 300 A is the minimum, not a margin.** If any part of this run passes
> through a hot space the ampacity derates. ***TBC*** — the route has not been walked.

#### The main negative run — **2/0 AWG**

**House bank negative → shunt → negative bus, 2/0 AWG throughout**, in two segments:
`HN-1` from the bank to the shunt's bank side, `HN-2` from its load side to the bus.
Confirmed 1 September 2026.

**So both sides of the bank are 2/0**, and the 300 A Class T that replaces the ANL at the
conversion is supported on the negative as well as the positive.

| Also recorded | |
|---|---|
| Start battery negative, `SN-1` | **4 AWG**, to its own shunt and the Ample Power monitor, then to engine ground |
| Boat ground | 10 AWG, existing |
| The house shunt | A brass block with its bank side and load side marked. **MPPT negatives land on the load side** — the bank side bypasses the shunt and the Xantrex reads high |

**The positive distribution is two nodes, not one.** Confirmed 31 August 2026.

**Forward — the ANL load stud**, three conductors:

| | |
|---|---|
| Heavy run aft | To the engine-bay stud below |
| **Magnum charger** | The `CHG` cable. **It lands here, not in the engine bay** |
| **Blue-crimped light cable** | The Blue Sea six-way block's feed — **6 AWG**. See below |

**Aft — the engine-bay stud:** alternator, windlass, the run from the ANL, one more
heavy red cable ***TBC***, several smaller ***TBC***, and the bilge pump's fuse.

> **The two schematics draw this as one node, and that is not an error** — the 2/0
> between them makes it a single net, and a schematic shows nets. **The physical split
> is recorded here** because a reader tracing the boat would otherwise look for the
> charger in the engine bay and not find it.

> **The holder has no cover**, with a corrugated conduit and a yellow cable crossing
> over the studs. Cheap to put right when the ANL comes out at the conversion.

#### The Balmar board

**The six-way fuse block, the MC-612 and the Duo Charge share one board**, forward with the
battery rather than in the engine bay — which is why the block's feed reaches the ANL
directly, and why the MC-612 is mounted edge-on and cannot be read in place.

> **Both MPPTs are installed near the Balmar board, not on it**, so the lithium plan removes
> two units from it — the MC-612 and the Duo Charge — and adds one, the WS500. **The
> board gets emptier.** See
> [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) §5.4.

#### The switch panel — **Blue Sea DC Parallel Panel**

**One integrated panel, not three switches.** Photographed 31 August 2026; inspection
sticker behind it reads **2004-12-17**, so it is original to that refit.

| | |
|---|---|
| **HOUSE** | **Carling** switch, heavy threaded studs *(caution label: 35 in-lbs max)*, with thin red/yellow leads for its indicator |
| **ENGINE** | **Blue Sea rotary**, on/off. Knob marked PN 9006 |
| **EMERGENCY CROSS CONNECT** | Key-operated, *"pull key to remove"*. **Key stored out of the switch** |
| Indicators | Two LEDs, House and Engine, part of the panel |

> ⭐ **It cannot be partially removed.** The cross-connect, both bank disconnects and
> the indicators are one assembly — so at the lithium conversion, taking out the
> emergency combine means replacing all three. See
> [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) §5.
>
> ⬜ **Where the cross-connect bridges is still unknown**, and the panel would have to
> come out to read its part number. The non-invasive test is in §5 of the strategy.

#### The engine-bay stud

**A common positive block, and the only overcurrent device on it is the bilge pump's
fuse.** Read 31 August 2026.

| On the stud | |
|---|---|
| **Alternator** | Cable labelled `ALT` |
| **House bank** | The 2/0 run above |
| ⭐ **Windlass** | **Lewmar H3, 12 V, 1000 W, 85 A at working load.** On the house bus, with its own **110 A** breaker — Lewmar part `68000350`, the rating their manual specifies. **The breaker on the boat is marked `185110P`** — a 185-series thermal breaker, 110 A, 42 V DC maximum, ignition protected and waterproof, on a panel labelled WINDLASS by the chart table. *Lewmar's part number is for the same device resold, so both numbers describe one breaker* |
| One more heavy red cable | ***TBC*** — expected to be the Magnum's `CHG` 2 AWG |
| Several smaller cables | ***TBC*** |
| Bilge pump | **The one fused circuit here** |

**There are two fuse blocks, not one.** This engine-bay block is distinct from the
six-way glass-fuse block below, which carries the Xantrex, the MC-612 and the Duo
Charge and has no bilge or windlass position.

> ⚠️ **Lewmar specify the windlass on the start battery, not the house bank** —
> *"Keep windlass wiring separate from other wiring, and **connect to starter battery
> where possible**."* On this boat it is on the house bus. **Under the present system that
> is a preference; under lithium it matters** — see
> [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) §5.
>
> **Cable is sized on the total round trip** — battery to windlass and back:
>
> | Total run | Cable |
> |---|---|
> | 0–15 m *(0–50 ft)* | 25 mm² *(4 AWG)* |
> | **15–24 m** *(50–80 ft)* | **35 mm² — 2 AWG** ← fitted |
> | 24–34 m *(80–110 ft)* | 50 mm² *(1 AWG)* |
>
> ✅ **2 AWG is fitted, which is Lewmar's own figure for a 50–80 ft round trip** — the
> band a bow windlass on a 34 ft boat falls in. **Correctly sized, and correctly
> protected**: 2 AWG carries well above the 110 A breaker. It also carries over unchanged
> if the feed moves to the Alternator / Starter node at the conversion.

#### The fuse block as wired

All six positions are fed from the stud side of the ANL 200 A, through a **6 AWG**
feed cable.

> ⬜ **Is that feed protected for its own gauge?** The block's glass fuses protect
> everything *downstream* of the block. **The feed cable between the ANL load stud and
> the block is a different conductor**, and the only thing upstream of it is the
> **ANL 200 A** — which is sized for the 2/0 main, not for 6 AWG.
>
> **The gauge is not the problem.** The block can draw about **43 A** with everything
> live — 30 A Duo Charge, 10 A regulator power, three 1 A senses — and 6 AWG carries
> far more than that. **The question is the overcurrent device**, which ABYC E-11 wants
> sized to the conductor and placed at the source of power.
>
> **Look for an inline fuse or breaker at the stud end.** Nothing recorded here shows
> one, but the run has not been traced end to end. If there is none, the fix is a fuse
> at the stud sized for 6 AWG — and it is **cheap to do while the ANL comes out at the
> conversion**, which is the same visit.
>
> ⚠️ **It does not disappear at the conversion.** The block empties — the MC-612 and
> Duo Charge both go — but the WS500 still needs powering and sensing from somewhere,
> so whatever replaces this feed inherits the same requirement. See
> [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy)
> §5, *no protection that depends on remembering*.

| Pos | Fuse | Goes to |
|---|---|---|
| 1 | 1 A | Xantrex battery monitor *(blue)* |
| 2 | 1 A | Xantrex battery monitor *(red)* |
| 3 | — | empty |
| **4** | **1 A** | **MC-612 #2 — positive sense** |
| **5** | **10 A** | **MC-612 #5 — power** |
| 6 | 30 A | Digital Duo Charge, input |

**The Xantrex senses from the same bus**, so the battery monitor's voltage carries the
same upstream error, in the same direction, whenever a charge source is running.

**Detail B — the block and the two Balmar units it feeds**, with the MC-612's terminal
assignments as found:

![Detail B, the fuse block with the MC-612 and the Duo Charge](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/pacific-loon-detail-b-fuse-block.svg)

Anything leaving the detail is a labelled stub rather than a drawn run — the alternator,
the two MC-TS sensors, the start battery and the negative bus all live elsewhere.
**Terminal 14 is drawn open** because the MC-TS-B lead moved to #15; §6.2 has the reason.

> ⚠️ **The block is not in the wrong place.** The **ANL 200 A is the main battery
> fuse** — battery, ANL, then the stud carrying the alternator, charger, solar, the DC
> panel and this block. Everything belongs downstream of it, so **do not move the block's
> feed to the battery side of the ANL: that would bypass the main fuse.**

**The defect is topological, not positional.** A voltage sense should run to the point
it measures and carry no current, so that nothing else on the boat moves its reading.
Sharing a distribution feed breaks that twice over — the block's bus is a stud away from
the battery, **and it sags further whenever the Duo Charge pulls its 30 A through the
same feed cable.** Landing the feed on the other end of the ANL would change which wrong
point is read, not fix the topology.

**The correct fix, optional: give the regulator its own sense wire.** Run a dedicated
conductor from **MC-612 terminal #2 to the house bank positive post**, fused at **1 A at
the post**, and take that circuit off the block. It carries no current, so it reads the
battery whatever else is running — which is exactly the pigtail Balmar ships and which
was replaced by the block at some point.

**It is optional because both affected instruments are leaving.** The MC-612 gives way
to the **WS500**, which senses a millivolt drop across a shunt, and the Xantrex to the
**BMV-712**, which reads its own shunt. Neither inherits this, so the wire buys a few
tens of millivolts on the least-used charge source for the remainder of the AGM bank's
life. **Worth doing if the panel is open anyway; not worth opening the panel for.**

> ⚠️ **Separately, and confirmed 31 August: the feed is light cable on a 200 A fuse.**
> It lands on the ANL load stud in a **blue crimp terminal** — 16–14 AWG, so roughly
> 20–25 A of ampacity — while the branches it carries sum to **43 A**. A 200 A fuse
> cannot protect a cable that size; the cable fails first. ***TBC*** — read the gauge
> off the jacket. **A blue crimp caps it at 14 AWG, but an oversized crimp on 12 or
> 10 AWG would move this from *defect* to *tight*.**
>
> ⭐ **The live case is normal operation, not a fault.** Five branches are trivial — two
> 1 A monitor feeds, the MC-612's 1 A sense and 10 A power. **Position 6 is the Duo
> Charge at 30 A**, and when it is genuinely charging the start battery that current
> goes through this feed.
>
> ⭐ **§6.4 already prescribes the fix for another reason.** It calls for a **toggle on
> the Duo Charge** to kill its ~500 mA standby, *"the largest confirmed drain."* The
> same toggle — or simply pulling the 30 A fuse — removes the overload path. **Two
> problems, one action, no cost.**
>
> **It self-resolves at the conversion**, when the Duo Charge, the MC-612 and the
> Xantrex all leave and the block empties. This is an AGM-season problem.

#### The bank as wired

Batteries **1–4 left to right**, each with its **positive post at the lower left**
and its negative at the upper right.

| Conductor | Runs |
|---|---|
| **Main positive** | Enters from the left, lands on **1+** |
| **Positive paralleling cable** *(red)* | **1+ → 3+**, the length of the bank over battery 2 |
| **Negative paralleling cable** *(yellow)* | **2− → 4−**, over battery 3 |
| **Main negative** *(yellow)* | Leaves **4−** for the house shunt |

Series links are **1− → 2+** and **3− → 4+**. **Every termination is directly on a
battery post — there is no bus bar or shared stud inside the compartment.**

#### Status on this boat

| Check | State |
|---|---|
| Are the main takeoffs diagonal? | ✅ **Yes.** Main positive at battery 1's end, main negative at battery 4's end — opposite corners |
| Are the interconnects matched in length? | ◐ **Visually consistent, not measured.** Both paralleling cables span two battery widths and both series links are short — assessed from the compartment photograph, so **gross mismatch is excluded and nothing finer.** *The yellow 2− → 4− arcs over the wooden brace where the red 1+ → 3+ runs flat, so it is the longer of the two; a few inches of heavy cable is negligible against joint resistance* |
| Where does the positive battery sense terminate? | ⬜ **Not traced** |
| Terminal condition | ✅ Inspected 30 July — **no corrosion**, dielectric grease only |

#### ⭐ The paths balance, so asymmetry does not explain which string failed

**Each string carries one short leg and one long leg:**

| | Positive path | Negative path |
|---|---|---|
| **String A** | Short — straight off 1+ | **Long** — 2− → 4− → shunt |
| **String B** | **Long** — 1+ → 3+ | Short — straight out at 4− |

Total path length is therefore the same through either string, which is what the
diagonal takeoff arrangement is for. **The mechanism above is real but is not
operating on this boat** — it cannot be why string B degraded and string A did not.
Whatever singled out string B, the wiring did not.

⚠️ **One thing this does not settle.** Path *geometry* is symmetric; **joint
resistance** has never been measured. A single bad termination reproduces the same
favoured/disfavoured effect regardless of how the cables are routed.

**A millivolt drop test would have answered it, and the split forecloses it.** The
measurement needs the bank assembled and carrying real current, which stops being
possible once string B comes out. **The substitute is inspection** — every lug
cleaned, checked for corrosion beneath and re-torqued while the terminals are
exposed, at
[Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan)
Step 2. That catches a visibly bad joint and not a marginal one, which is a real if
modest loss.

**It cannot explain the poor acceptance.** The 2 August reading — **27 A into the
whole bank at 14.4 V**, with roughly 1.3 Ah taking it from 12.5 V to 14.4 V (§4) — is
the signature of degraded plates, not of connection resistance. A bad joint produces
the opposite reading: high current, with voltage lost between charger and battery.
**So wiring asymmetry is at most a contributing factor to the pattern, not the cause
of the condition.**

---

## 6. Charge sources

### 6.1 Shore power — Magnum MS2012 and ME-RC

#### Settings as found, 30–31 July 2026

| Setting | Found | Now | Note |
|---|---|---|---|
| `TECH → 02 Revisions → Inverter:` | **Rev 1.8** | — | **Below every compatibility tier** |
| `TECH → 02 Revisions → Remote:` | Rev 1.2 | — | |
| `TECH → 03 Inv Model` | MS2012 | — | |
| `TECH → 01 Temperatures → BTS` | **21 °C** | — | Sensor present and working |
| `04 Battery Type` | **`AGM 1`** | **keep** | Voltage correct; also the only AGM profile retaining equalization |
| `03 Batt AmpHrs` | 400 (90 min) | **1000 (180 min)** | 1000 was the maximum selectable |
| `05 Charge Rate` | 80% | **100%** | ⚠️ **Reduce to 80% after the string split** — 100 A into 220 Ah is C/2.2 |
| `02 LowBattCutOut` | 10.0 V | **11.0 V** | Manual puts 10.0–11.4 V in the ~50% DoD band, matching Lifeline's maximum |
| `SHORE: Shore Max` | 30 A | — | |

#### The voltages are correct — it is duration and stage entry that fail

`AGM 1` is the Concorde/Lifeline profile at 14.3 V, and with the BTS reading 21 °C
compensation adds ~0.12 V. **14.42 V predicted against 14.4 V measured.**

**Absorption duration is not a setting.** The ME-RC has no absorb-time control; it
is a lookup from `Batt AmpHrs`:

| `Batt AmpHrs` | Absorb time |
|---|---|
| 310–500 | 90 min ← *factory default* |
| 710–900 | 150 min |
| 910–1100 | **180 min** ← *now set* |
| 1310–1500 | 240 min *(unavailable on Rev 1.8)* |

So the 90-minute absorption was a *consequence* of the 400 default, not a timer
anyone chose.

#### ⚠️ The stage-entry rule — Finding 2b

**Above 12.8 V when AC is accepted, the charger skips bulk and absorption and
floats.** Not adjustable. Combined with the usage pattern, this is the trap
described in §1 Finding 4.

**Full Charge / Battery Saver:** after 4 hours of float the charger switches off,
returning to float at ≤12.7 V and re-bulking only at ≤12.1 V. Both fixed.

#### ⚠️ Rev 1.8 exposes less than the manual documents

| Documented | Actually available |
|---|---|
| `Batt AmpHrs` to **2500** | **Capped at 1000** |
| `Custom` battery type, 12.0–16.0 V | **Absent** |
| `LowBattCutOut` in 0.5 V steps, 9.0–12.2 | **Stepped 10 → 11 → 12+** |

**That is a pattern, not three coincidences.** MS §3.10's compatibility table puts
the MS2012 at L1 ≥ Rev 2.6 — so **Rev 1.8 reaches no tier at all.**

> **Consequence: `Custom` is unavailable, so LFP voltages (14.2 / 13.5 V) cannot be
> set. The MS2012 does not carry over to a lithium conversion.**
>
> ⚠️ **Also: the BTS must be disconnected under LFP.** Compensation at −5 mV/°C/cell
> (−30 mV/°C on 12 V) adds **+0.45 V at 10 °C** — pushing a 14.2 V target to
> 14.65 V, above a typical battery management system (BMS) cutoff.

#### Equalization hazard — and it is not a hazard

`AGM 1` carries a 15.5 V equalize, started by a five-second hold of
`ON/OFF CHARGER` in float or Full Charge. **This is not a hazard** — 15.5 V is the
conditioning voltage Lifeline specify (§5.4).

#### Verdict

**The problems are properties of the machine, not settings.** The display reads
±1.5% (±0.22 V at 14 V, and it has read both high and low), the internal sense is
of unknown accuracy, and the stage-entry, timer and re-bulk behaviours are all
firmware. **Only replacement fixes them** — see
[DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) §5.6.

---

### 6.2 Alternator — Mahle AAK4855 and Balmar MC-612

#### What is installed

**Mahle AAK4855**, 14 V / 120 A, new October 2025 with the repower, driven by a
**6PK serpentine belt** fitted as the Beta upgrade kit. Correctly sized at 27% of
440 Ah, within Balmar's 25–40% guidance.

**No published output curve or thermal rating** — confirmed absent from both the
Beta parts page and the engine manual. *Possibly obtainable under the Mahle P/N
11.204.479.* Expect **80–95 A sustained** rather than 120 A nameplate.

**The MC-612 is live** — field wire landed on the alternator, `FE` responds.

#### ⚠️ MC-TS-B is on the wrong MC-612 terminal

**Both ends matter, and only the regulator end is wrong.** The MC-TS-B's lug is
correctly on a house bank negative post; its lead is plugged into the wrong socket on
the **MC-612 regulator** — **"Bat. 2 Temp", terminal #14** — which per Balmar *"indicates an over-temperature condition at secondary
battery bank… discontinues field current… activates Dash Lamp."* **That is
protection only. Terminal #15 performs temperature compensation.**

> **So there has never been any cold-weather compensation on the alternator side.**
> The sensor has been fitted the whole time, waiting for a thermal event that never
> came.

**Moving that lead from #14 to #15 — two spades, on the MC-612 itself — fixes it** — the cheapest real improvement
available, and **nothing is traded away**: #15 carries the same over-temperature
shutdown as #14 and adds compensation on top. Balmar intends #14 for the starting
battery and recommends #15 for the house bank. Confirm afterwards via the `b1`
display. *(This reverses under LFP, which wants no compensation.)*

**MC-TS-A is installed** on the alternator, so the regulator already reduces field
output on alternator over-temperature.

#### Settings — assumed PRG-4, never verified

| Parameter | PRG-4 | Lifeline wants |
|---|---|---|
| Bulk | 14.38 V | 14.4 V |
| **Absorption** | **14.18 V** | **14.4 V** |
| Float | 13.38 V | 13.2–13.4 ✓ |
| Absorption time | 36 min | 3–4 h |

**Absorption runs 0.22 V low and terminates when field output falls below `FBA`**
(factory ~75%) — which happens well before the batteries are full.

**Corrections**, if the regulator is reprogrammed — procedure in
the [MC-612 programming field card](https://github.com/hishma/svpacificloon/wiki/MC612-Programming-Procedure):

| Setting | Change to | Reason |
|---|---|---|
| `Au` absorption | 14.4 V | Lifeline spec |
| `Bu` bulk | 14.4 V | No reason to charge lower during the tail |
| `A1c` absorption time | 2.0–3.0 h | Floor under the tail |
| `FBA` field threshold | 40–50% | Lowering extends calculated absorption |
| `CL` compensation limit | Verify ≥15.0 V | Allows cold-weather increase |
| `AP` Amp Manager | Verify | ⚠️ **On a B30, 120 A is ~5 hp at the pulley.** A reduced setting may be deliberate, not an error |

> **`Eu` / `E1c` equalization — corrected.** An earlier version said "never engage
> on AGM." **That is wrong for Lifeline** (§5.4).

#### Remaining belt questions

**Rib count resolved: 6PK.** **Pulley diameter** — which sets alternator speed at
cruise — and **tension arrangement** remain open. The replacement alternator ships
without a pulley, so whatever is fitted was a deliberate choice.

#### Verdict

**The hardware is new and correctly sized. What is wrong is configuration** — and
the MC-612 cannot terminate on acceptance current in any configuration. That
capability requires a **Wakespeed WS500**, which is the recommendation in
[DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) §5.4.

---

### 6.3 Solar — Victron SmartSolar MPPT 75/10 × 2

**Part installed, 31 August 2026.** **Both controllers and both EGIS 4703-025 breakers are in and wired.** **The 95 W panel is connected and working**, and the Smart Battery Sense is installed and paired. **The 50 W panel is on hand and deliberately not being mounted for now**, so the boat runs on 95 W of the 145 W installed. Its controller and breaker are already in, so connecting it later is panel and cable work only.

**The bimini 95 W panel runs on controller `HQ254377ARC`.**

> ✅ **It reaches absorption.** Controller history for **30 August 2026** — the first
> full uninterrupted day — shows **140 Wh yield, 36 W peak, and the battery reaching
> 14.44 V**. That is the AGM absorption target met by the one charge source aboard that
> terminates on tail current rather than a timer.
>
> ⚠️ **Daily yield figures are not a measurement of the panel.** A maximum power point
> tracking (MPPT) controller delivers only what the bank will accept, and the boat lies
> on shore power between trips, so the bank starts most days nearly full and the
> controller tapers. Judging the panel needs a genuinely discharged bank on a clear day.
>
> **A battery minimum of 0.01 V in the history is the controller reading its own
> terminals with the breaker open** — expected whenever the bank is deliberately
> isolated to rest, not a fault.

> ⚠️ ⭐ **The `Consumption` figure is fictional — nothing is on the load output.**
> The controller reports the load output at **0.1 A / 1 W with nothing connected**,
> which integrates to the **~40 Wh a day** the history shows. **It is sensor offset.**
> Victron's position is that the load-output measurement is imprecise at small currents
> and should be ignored when nothing is landed there; **a solar charger cannot measure
> battery consumption at all**, only what leaves its own load output.
>
> ⬜ **Switch the load output off.** It drives nothing, and leaving it on accumulates a
> false **~3 Ah/day** in the history — in a boat where a **real** 0.3 A residual is
> being hunted, a phantom 0.1 A in the same system is worth removing rather than
> rediscovering. Consumption measurement is the BMV-712's job.

> **Float at 13.37 V, drawing 14 W from a 95 W panel** — read 1 September 2026, and the
> clearest illustration of the point above. The panel is not underperforming; the bank
> is full and the controller has throttled to a trickle.

#### Sizing checks out

One panel per controller: **50 W** (Vmp 17.7, Imp 2.8, Voc 21.5) and **~95 W**
(Voc ~20). Both far inside the 75 V ceiling — even at −10 °C, worst-case Voc rises
only to about 25 V. Output is roughly 3.7 A and 7.4 A against a 10 A limit.

**One controller per panel is right on a sailboat**, where foredeck and bimini
shade differently and a shared controller would let one drag the other down.

#### ⭐ The MPPTs are the only source that can terminate on tail current

**VictronConnect exposes a tail-current parameter directly.** Set it to the correct
end-amps figure — **~2.2 A for 440 Ah, ~1.1 A for string A alone.** This is the
criterion §1 identifies as missing everywhere else, **and it remains true after
the MultiPlus goes in** — the MultiPlus cannot do it either.

⚠️ **Do not use adaptive absorption.** Victron's adaptive setting derives duration
from morning battery voltage and can collapse to about an hour — the same
early-termination failure that killed this bank, arriving by a third route.
**Use fixed absorption time.**

#### Settings

| Parameter | AGM | **LFP** |
|---|---|---|
| Absorption | 14.4 V | **14.2 V** |
| Absorption time | Fixed, 3–4 h *(2–3 h on string A)* | **15 min** |
| Float | 13.2–13.4 V | **13.5 V** |
| Tail current | 2.2 A *(1.1 A on string A)* | — |
| Temperature compensation | **Enabled**, via Smart Battery Sense | **DISABLED** |

**Battery Sense is required.** The monitor is a Xantrex, not a Victron SmartShunt
or BMV, so the MPPTs cannot obtain bank voltage or temperature over VE.Smart.
Network both MPPTs and the house Battery Sense together; keep any start-battery
unit out of that network.

#### Installation notes

**Solar feeds the bank side of the house switch** — it charges regardless of switch
position, and the breakers are the only solar disconnect. Output lands via two
**EGIS 4703-025** breakers onto the **EGIS 6100-004 bus**, which bolts to the ANL
stud (**5/16"**).

*Mast route abandoned — the mast tube drains into the propane locker, an ABYC A-1
problem. Panels go on the bimini and foredeck.*

#### Yield expectations

145 W nominal, flat marine mounting, PNW: roughly **25–40 Ah on a good summer day**,
very little through winter overcast. Bonded flexible panels run hot, costing perhaps
10% at realistic cell temperatures — an air gap is worth engineering.

**But note what it can do.** Whether the array completes an absorption cycle depends
on the *load*. With the fridge running it never will. **With the boat unattended and
the fridge off, 145 W can comfortably supply a 2 A tail and finish a proper
absorption** — which is precisely when sulfation prevention matters most.

---

### 6.4 Start battery path — Balmar Duo Charge

**DDC-12/24, 30 A.** Charges the start battery from the house bank whenever house
voltage exceeds 13 V.

#### How the start battery actually gets charged

**The alternator never touches it.** The alternator charges the **house bank** only —
Balmar's own reasoning is that the unit *"installs between the vessel's house and
starting batteries rather than between the alternator and batteries,"* which *"allows
the alternator and regulator to concentrate output based on the house battery's needs."*

The chain, every time the engine is started:

1. The starter draws from the start battery, through the Engine rotary switch
2. The alternator charges the **house bank**
3. House voltage climbs past **13 V**
4. The Duo Charge wakes and passes up to **30 A** into the start battery
5. Cranking costs well under an amp-hour, so it is replaced in minutes

⭐ **The Duo Charge does not care what is upstream.** It watches only for more than 13 V
at its input, so **every charge source reaches the start battery the same way:**

| Source | Charges the house bank | Reaches the start battery via |
|---|---|---|
| Alternator | ✅ | the Duo Charge |
| Shore power, MS2012 | ✅ | the Duo Charge |
| Solar, MPPT | ✅ | the Duo Charge |

**That is why the start battery reads a healthy 12.9 V.** The boat lies on shore power
between trips, so the house bank is held up, the Duo Charge wakes, and the start battery
is maintained continuously without anyone doing anything.

> ⚠️ **The lithium plan inverts this, and it is the sharpest way to state the gap in
> [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy)
> §5.2.** There the alternator reaches the start battery **directly**, through the BMS's
> shared Alternator/Starter Batt+ node — but **shore and solar no longer reach it at
> all**, beyond the MultiPlus's 1 A starter output. **Today every source maintains the
> start battery. After the conversion, only the engine does.**

#### It stops when the start battery is full

**Two thresholds, not one continuous push.** Beyond the four battery-type programs the
unit has an adjustable **lower voltage limit** — the start-battery voltage at which it
begins — and an **upper voltage limit**, the ceiling it charges to, in 0.1 V steps to
above 14.6 V.

So the cycle is: start battery falls below the lower limit → charge → reach the upper
limit → stop. **It does not resume until the start battery drops back below the lower
threshold**, however long the engine runs.

> **This is why the wrong program has done no harm.** A flooded profile on an AGM means a
> slightly high ceiling — but the battery is charged to it and then left alone, not held
> there. Twenty months of that, on a battery reading 12.9 V. §6.4 concluded it was not
> worth fixing, and this is the mechanism behind that conclusion.

**And the input gate protects the house bank.** Below 13 V at its input the unit sleeps,
so **it can never drain the house bank into the start battery at rest.**

#### Status, 31 July 2026 — wrong program, **not worth fixing**

**The LED sequence showed #3 or #4 — a lead-acid profile, definitely not #6 (AGM).**
So it has been running a flooded profile into a Lifeline AGM start battery since
November 2024.

**But the start battery reads 12.9 V** — fully charged and healthy. Twenty months
of charging slightly high has done no measurable harm to a cranking battery that is
rarely deeply cycled.

⚠️ **And it cannot be read or programmed where it sits** without uninstalling the
unit and its neighbours.

> **So leave it.** The Duo Charge is **removed entirely at the conversion** — not
> replaced, since the Smart BMS 12/200 handles start-battery priority. It has
> months left, on a battery in good condition.

#### Configuration

**Basic four-wire installation** — input and output on screw terminals, **ground and
ON/OFF the only pins in use.** Temperature sensor and solenoid drive pins unused.

✅ **Fused at both ends, correctly.** **30 A at block position 6** on the input side, and
**30 A close to the start battery's positive post** on the output. A cable joining two
batteries needs protection at each end, because either one can source a fault into it,
and this one has it.

> ⚠️ **It also confirms the circuit is designed to pass 30 A** — which is the case
> against the six-way block's own feed in §5.5. Two matching 30 A fuses either side of a
> **blue-crimp feed cable** is the whole of that finding in one sentence.

> **All temperature sensors are on the MC-612.** There is exactly one MC-TS-A and
> one MC-TS-B on the boat.

#### The standby draw

**~500 mA asleep** with the ON/OFF wire on house battery positive — about **12
Ah/day**. It sleeps whenever input voltage is below **13 V** and wakes above it, so the
draw is only incurred while nothing is charging.

> ⚠️ **Do not fit a toggle on this boat.** Balmar's manual scopes that fix narrowly:
> *"**If the vessel remains disconnected from a charge source for an extended period**,
> the Digital Duo Charge can be disabled by disconnecting the ON/OFF wire … or by
> installing and using an ON/OFF toggle."* **That is long lay-up, not day-to-day use.**
> This boat lies on shore power between trips with solar permanently connected, and runs
> the engine daily on passage — so the draw is replenished about as fast as it accrues,
> and a switch would only add a way to strand the start battery. Reasoning in
> [Open Questions](https://github.com/hishma/svpacificloon/wiki/Open-Questions) §1.

The other option Balmar offers is the **regulator's ignition circuit**, which automates
it — but the start battery would then never charge from shore power or solar.

#### ⚠️ The input cable departs from Balmar's specification

**Balmar ship a 30 A fused 10 AWG input cable and specify it lands on the house battery
positive post** — *"Connect the larger of the two ring terminal connections to the
positive post of your house battery."*

**On this boat it does not.** The input comes from **position 6 of the six-way fuse
block**, and that block is fed by a **blue-crimp cable of 16–14 AWG** off the ANL load
stud. So a 10 AWG run to the battery post has been replaced by a tap on a light shared
feed — which is the §5.5 finding, now with the manufacturer's own specification behind
it rather than ampacity reasoning alone.

**The output side is correct.** The 30 A fuse close to the start battery's positive post
is Balmar's own, in the supplied output cable.

#### Installation detail worth checking

Balmar specify a **short input cable** to the house battery and a **minimum 8 ft
output run** to the start battery — the long output acts as an "electric spring"
that lets the unit deliver higher current. **If the runs are reversed, output is
being limited by the installation.**

**It cannot overload itself.** Above 30 A of demand the unit stops, waits, and retries —
so 30 A is a genuine ceiling on what the feed ever carries.

**Voltage limits are independently programmable** in 0.1 V steps from 12.3 V to
above 14.6 V, so the unit is not restricted to its four presets.

---

## 7. Monitoring and instruments

### Which instrument to trust

**Xantrex — primary, and now verified on current.** No model number on the unit and
a generic manual, but **26 August checked it against a clamp at real charging
current: 51.6 A clamped against 52 A displayed** ([Diagnostic Sessions](https://github.com/hishma/svpacificloon/wiki/Diagnostic-Sessions) Session 7).

⚠️ **Its sync criteria are looser than Lifeline's.** It flashed `Battery full` while
still accepting **4.2 A**, against the 2.2 A end-amps figure. **Trust it for current
and voltage; do not use its `Battery full` to judge a completed charge.**

> **Cross-check it once.** Clamp the same conductor its shunt sits in, during bulk,
> and compare. Agreement at 60–80 A is the first real evidence it can be trusted at
> the low end. Procedure in [Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan) Step 1.

**Magnum ME-RC — do not calibrate against it.** Specified at **±1.5% with 0.1 V
resolution** — ±0.22 V at 14 V. Observed errors span **+0.16 V high** to **−0.20 V
low**, so there is no one correction that works across the range. **Use it to see
what the charger is *doing*, not what the voltage *is*.**

> **At rest the error is repeatable, and it flatters the bank.** Measured against
> the battery posts it read **+0.13 V high on both 1 and 6 August** — the same
> figure to the hundredth. Under absorption on 31 July it read *low*, 14.2–14.3
> against the Xantrex's 14.4. **The bias is state-dependent, not random**, and at
> rest it shows a bank an eighth of a volt better than it is. That is the same
> self-concealing pattern as `Full Charge` in §1 Finding 4.

**The Xantrex, by contrast, tracks the posts.** −0.07, 0.00 and −0.02 V on 1, 4 and
6 August — at or just below the true figure every time, never above, always inside
meter resolution. **It is the one to read voltage from**, its unverified current
sensing notwithstanding.

⚠️ **The DC ammeter is worse.** Current **below about 10 A DC is simply not
detected**, and above that the display is **±20%**. A reading of `0A` means only
"less than roughly 10 amps." **The ME-RC cannot judge the end-amps criterion at
all** — the 2.2 A target sits an order of magnitude below its noise floor.

*This also qualifies any ME-ARC recommendation: it provides Absorb Done by amps,
but needs a current source, which on a Magnum system means the ME-BMK.*

### The instruments themselves

| | |
|---|---|
| **Xantrex** | No model number, generic manual. **Ah convention unresolved** — consumed or remaining. Resolve with a load test |
| **House shunt** | No readable markings. Rating unknown |
| **Ample Power Energy Monitor** | Start battery, own shunt. **Vendor defunct** — no manual, no support, no calibration reference |
| **Sign convention** | **Positive = into the bank**, established from +0.2 A charging and −0.3 A discharging |
| **House switch** | **Does not kill the Xantrex or the ME-RC** — both fed upstream, direct from the battery |

> **"Maintainability is a prime concern" applies directly here.** Two primary
> instruments with no manuals, no model numbers and no vendors are exactly that
> liability — and they are the instruments the whole diagnosis depends on. **One
> BMV-712 retires both** ([DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) §5.8).

**Outstanding:** confirm all negative returns — inverter, windlass, engine start —
pass through the shunt. If any bypass it, consumption is under-counted.

---

## 8. Ongoing practice

*Operational habit rather than diagnosis — how to run the system as it stands. It
belongs with track **B** in [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) §6, and is
kept here because it follows directly from the measurements above.*

> ## ⚠️ Standing rule — the shore charge only works if the bank is low enough
>
> **The Magnum decides bulk-versus-float once, at the instant AC is accepted.**
> Above **12.8 V** by its own internal sense it **skips bulk and absorption and
> floats.** No absorption cycle happens, and nothing tells you.
>
> | | |
> |---|---|
> | Threshold, by the charger's sense | **12.8 V** |
> | This bank, rested 24 h *(31 July)* | **12.68 V** — *would likely have floated* |
> | What actually triggered bulk | **12.50 V** |
>
> ### ⚠️ Motoring in makes this worse, not better
>
> **Thirty minutes of alternator charging on the way to the slip leaves the bank at
> 13.0–13.4 V.** Connect within a few hours of arriving and it will float every
> time. **The alternator's useful work is what disqualifies the shore charger** —
> §1 Finding 4.
>
> ### Routine arrivals — connect and let it float
>
> That is maintenance, and it is fine most of the time.
>
> ### Periodically — force a proper cycle
>
> **Monthly, or after any heavy weekend:**
>
> 1. **Do not connect on arrival.** Let the boat sit — overnight at least, longer if
>    you can. Surface charge decays with time, and time is the only cost-free way
>    down
> 2. **Measure at the posts with a DMM.** Do not trust the ME-RC
> 3. **If it is below ~12.60 V, connect and confirm `Bulk Charging`.**
>    `Float Charging` means the visit accomplishes nothing
> 4. **Leave it for the full three hours**
> 5. **If it is still above ~12.60 V, waiting longer is the only good answer** —
>    otherwise accept that this visit is maintenance, not charging
>
> ### ⚠️ Do not run loads down to satisfy the charger
>
> **Deliberately discharging the bank to force a bulk cycle is not a practice worth
> adopting.** Using the fridge for it puts avoidable hours on the compressor, and
> discharging a bank to make a charger behave is the wrong way round — Lifeline want
> no more than 50% depth of discharge and this bank is already sulfated.
>
> *It was used twice as a deliberate one-off, on 31 July and 2 August, to force a
> measurable bulk cycle for diagnosis. That is a test, not a routine.*
>
> **This is firmware, not a setting. There is no good workaround, and it goes away
> only when the MS2012 does** — which is the strongest single argument for replacing
> it (§6.1).

### Eliminate the parasitic drains

On 220 Ah these matter roughly twice as much as they did on 440 Ah.

- **Duo Charge standby: ~500 mA** = 12 Ah/day, **5.5% of a 220 Ah bank every day the
  boat sits.** ⚠️ **Do not fit a toggle** — §6.4. **The largest confirmed drain, but
  replenished daily by shore power, solar and the engine**
- **Residual load: 0.3 A** with everything off — **~7.2 Ah/day**. Source
  unidentified; the ProSafe One, both monitors and the inverter control board are
  all fed upstream of the house switch. **Trace by pulling one fuse at a time**
  - ⭐ **Leading suspect: the MS2012 and ME-RC as a pair.** A backlit remote with a
    live control board is the right order of magnitude, and the ME-RC has **no fuse to
    pull** — it is powered by the inverter, which sits unswitched on the stud
  - ⚠️ **Not the backlight.** It times out, and the 0.3 A was read after **48 hours
    settled**, so it is a genuinely steady load
  - ⭐ **The test is a DC clamp on the Magnum's `CHG` 2 AWG with everything off** —
    non-invasive, decisive, and the same tool that verified the Xantrex in Session 7.
    Isolating a 2 AWG at the stud is not worth doing for a measurement
- **Inverter — already handled.** 25 W inverting, <8 W searching. *Switched off when
  not in use, so not being incurred.* **The off-state draw is unknown** — neither
  manual specifies it
- ~~Nanopulser~~ ✅ removed 30 July

### Cycle shallower

Lifeline recommend average depth of discharge no greater than 50%. On 220 Ah that is
110 Ah usable — but going shallower pays disproportionately. **Cycling to 30%
instead of 50% can more than double cycle life.** With a sulfated bank,
conservatism buys more time than almost anything else.

### Refrigeration — measurement yes, modification no

> **Decision, 1 August 2026: no fridge modifications in the foreseeable future** —
> insulation, condenser airflow, keel cooling, seals, compressor are all deferred to
> well after the lithium conversion.

**What remains live:**

- **Measurement.** Duty cycle and running current are diagnostic, and **daily
  consumption validates the sizing rather than setting it.** Clamp the fridge
  circuit — an hour's work. ⚠️ *Running more than roughly **50% of the time**
  indicates a fault rather than normal operation*
- **Running it as thermal mass** while sailing — a habit, not a modification

**A useful consequence:** sizing the new bank against the **actual, unmodified
fridge** is conservative and correct. Improve it later and you have headroom.

### Habits that extend life

- **Judge full charge by acceptance current**, not voltage
- **Return to full promptly after each discharge.** Time spent partially charged is
  what causes sulfation
- **Read resting voltage after 24 h periodically** — and read *individual*
  batteries. The bank total concealed this failure for some time
- **Keep terminals clean and lugs torqued.** Drop under charge is undercharge

---

## 9. Provenance and history

Most of this bank's life and all of its predecessor's predate current ownership,
**and the records are incomplete.**

| Event | Date | Notes |
|---|---|---|
| A house bank was installed | **2007** | 4 × Lifeline 6 V, recorded as 220 Ah total |
| **Magnum MS2012 / ME-RC installed** | **2009** | The charger in service today |
| **80 A Balmar alternator, MC-612, Duo Charge, MC-TS sensors** | **2009** | Same refit — a deliberate cruising-grade package, specified together |
| **Current house bank installed** | **May 2022** | 4 × Lifeline GPL-4CT, 220 Ah each, 2S2P — **12 V / 440 Ah**, double the recorded 2007 figure |
| **Refrigeration converted from engine pulley to DC** | **2022** | Same refit as the bank |
| Boat purchased | 2024 | Bank already ~2 years into service |
| Start battery installed | November 2024 | |
| Repower — 80 A Balmar → 120 A Mahle, serpentine conversion | October 2025 | ⚠️ **Not causal** — see below |
| Diagnosis | July–August 2026 | Bank ~4 years old |

### ⚠️ What the records do not establish

**There is no record of a bank replacement between 2007 and 2022. That is not
evidence that none happened.** Two owners' worth of maintenance is undocumented, and
a fifteen-year absorbent glass mat bank would be at the extreme end of plausible
anyway. **Treat the 2007 entry as the date a bank was installed, not as the start of
a fifteen-year service life.**

Nothing here supports a claim about how long the previous bank lasted, how it was
charged, or how the boat was used before 2024.

### What is actually constant

**The charger and the regulator.** The Magnum has been aboard since 2009 and the
MC-612 with it, neither altered since. **If this charging system undercharges — and
§4 measures it doing so — then it has undercharged since it was installed.** How many
banks that has cost is unknown and unknowable from what survives.

### ⚠️ The 2022 refit changed two things in opposite directions

| | Direction |
|---|---|
| **Refrigeration moved onto the batteries** | Raises demand — but **intermittently.** It runs on longer trips, and is deliberately cycled to spare the compressor. Not a constant load |
| **Bank capacity doubled**, 220 → 440 Ah | Lowers depth of discharge for any given draw |

**Those work against each other, and no measurement exists to say which won.** Depth
of discharge may not have risen at all, so **the 2022 refit does not explain this
bank failing at four years.**

**What the refit did not change is the charging.** The charger, the regulator and
their settings carried straight through — which is the point.

### ⚠️ The 2025 repower is not part of this either

**A voltage regulator holds its target regardless of the alternator behind it.** The
MC-612 drove to the same 14.18 V before and after, so the surface charge the Magnum
reads on connection was unchanged. The repower altered **current, not voltage** —
80 A to 120 A is roughly 50% more returned per half-hour of motoring, which should
have helped slightly.

> **A bigger alternator improved the part that was already working and did nothing
> for the part that was broken.** Bulk was never the bottleneck. The absorption tail
> was, and no alternator size fixes that while the regulator terminates on field
> percentage rather than acceptance current.

### ⭐ The planning assumption for absorbent glass mat

**Lifeline warrant these batteries for five years. Treat five years as the practical
service life of any replacement absorbent glass mat bank.** Longer would be welcome
and cannot be counted on — the current bank failed inside the warranty period, and
there is no documented counter-example on this boat.

This is the basis for purchasing the absorbent glass mat options **twice** over the
ten-year horizon in
[DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) §2.

### What this does and does not license

- **It does not exonerate the charging system.** §4 measures it failing to complete a
  charge, and that is independent of any history
- **⚠️ It does not establish that absorbent glass mat works well on this boat.** The
  only documented outcome is the current bank, which failed at four years. The case
  against it rests on **cost per usable amp-hour over a ten-year horizon** (§2), not
  on a service-life precedent that the records do not support
- **Nothing should be assumed to have been configured deliberately for these
  batteries.** The MC-612 program, the MC-TS-B terminal, the Magnum battery type and
  the 2S2P topology were all inherited — each was defensible for the **2009** boat
- ⚠️ **The Nanopulser is undated, and nothing should be inferred from it**


---

## 10. Open items

### Closed 30 July – 1 August 2026

- [x] **MS2012 inverter software revision** → **Rev 1.8**, below Level 1
- [x] **Magnum BTS fitted?** → yes, working, 21 °C
- [x] **ME-RC settings as found** → recorded, §6.1
- [x] **MC-TS-B location and terminal** → house bank, **terminal #14**
- [x] **MC-TS-A installed?** → yes
- [x] **Alternator part number** → **Mahle AAK4855**, P/N 11.204.479
- [x] **Engine model** → **Beta B30**
- [x] **Nanopulser removed**
- [x] **Belt configuration** → poly-V serpentine, 6PK, upgrade kit fitted
- [x] **ANL stud size** → **5/16"**
- [x] **Xantrex sign convention** → positive = into the bank
- [x] **Terminal condition** → no corrosion, dielectric grease only
- [x] **Duo Charge program** → #3 or #4, not AGM. **Not worth fixing**
- [x] **Is the bank shorted or sulfated?** → **sulfated** (§5.1)
- [x] **Did `Batt AmpHrs` take effect?** → **yes, 180 min exactly**

### Still open

#### ⭐ One trip with the panels off

**These are all "follow the conductor and see where it lands" jobs**, and the access
is the awkward part rather than the work. Doing them one at a time means taking the
same panels off four times.

- [x] ~~**ProSafe One isolator rating**~~ — **answered 27 August 2026 from the case:
      ProSafe ZincSaver 30, PN 22033, rated 41 A continuous** (§3). It was the one
      item *confirmed* to need panels off, so the four below no longer have a known
      panels-off job anchoring them — see the note under this list
- [ ] **⭐ Positive battery sense termination (§5.5)** — house bank post or alternator
      output? **If the latter, the bank charges low by the drop between them,
      silently.** The highest-value item on this list
- [ ] **Whether all negative returns pass through the house shunt** — if any bypass
      it, the Xantrex under-reads consumption by whatever they draw. §7 names the
      ones to confirm: inverter, windlass, engine start
- [ ] **Cable sizes and run lengths** — alternator→bank, bank→Magnum
- [ ] **Battery switch and combining arrangement** — any automatic charging relay
      (ACR) or isolator beyond the three switches in the schematic

> **Take the
> [charging schematic](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/pacific-loon-charging-schematic.svg)
> with you** — it is the checklist for all four, showing what the system is *meant*
> to be, and this trip is what confirms it.
>
> ⚠️ **This is no longer a batch with a known trigger.** The isolator was the only
> item established as panels-off, and it is done. The remaining four were grouped
> because they *plausibly* shared that access, never because it was shown they do —
> so treat them as four jobs of unknown access rather than one trip, and take them
> opportunistically as other work opens the space up.
>
> ⭐ **Two are already reachable by other routes.** The positive battery sense is on
> the field card at
> [Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan)
> Step 2, while the bank terminals are exposed — whichever access reaches it first.
> And the solar wiring run reaches the shore-inlet area, which is where the isolator
> label was read.

#### Everything else

- [x] ~~⭐ **Read the ProSafe remote display**~~ — ✅ **all indicators green,
      26 August 2026.** Reverse polarity, ground continuity and isolator integrity
      all passing, so the monitoring the isolator's A-28 compliance rests on is
      confirmed working (§3). Read at the moment shore power connected for
      [Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan)
      Step 1, which is when the unit runs the test itself
- [x] ~~**Millivolt drop test**~~ — **not being done.** The 27 A acceptance reading
      of 2 August retired the bad-connection hypothesis for the bank's poor
      acceptance (§5.1). The narrower question — joint resistance *within string B*
      — is foreclosed by the split and passes to the lug inspection at
      [Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan)
      Step 2 (§5.5)
- [x] ~~**String-division clamp reading**~~ — **answered 26 August. String B takes
      ~6 A in bulk and ~1.6 A in absorption, against string A's ~58 A and ~50 A** —
      3–9% of the charge current, falling as voltage rises.
      [Diagnostic Sessions](https://github.com/hishma/svpacificloon/wiki/Diagnostic-Sessions)
      Session 7
- [ ] **Taper shape** — 26 August gave **52 → 24.5 → 14.9 → 4.2 A** at 0, 30 min,
      1 h and 2 h 30 m, which is a curve at last. ⬜ **Still missing the endpoint** —
      absorption was still running at departure, so nothing confirms it reached the
      2.2 A criterion
- [ ] **Typical daily consumption in Ah** — validation, not a gate. The sizing rule
      is as much capacity as fits at a reasonable price
- [ ] **Compartment height profile** at 8, 10, 12, 14 in of depth — the last
      untouched battery-order blocker
- [ ] **Move the MC-TS-B lead from #14 to #15 on the MC-612** (§6.2)
- [x] ~~**⭐ Are the main takeoffs diagonal?**~~ — **yes.** Main positive on 1+,
      main negative off 4−, opposite corners, and the paths through the two strings
      balance. **Wiring asymmetry does not explain why string B failed** (§5.5)
- [ ] **Interconnect lengths matched? (§5.5)** — both paralleling cables span two
      battery widths, but they have not been compared. Check at Step 2, while the
      terminals are exposed
- [ ] **Trace the residual draw** — **0.3 A confirmed 6 August** after 48 hours
      settled, matching 30 July and closing out the −0.5 A of 4 August as the
      unsettled reading it was. 7.2 Ah/day. **The baseline is established; the
      source is not.** ⭐ **Clamp the Magnum's `CHG` 2 AWG first** — the MS2012 and
      ME-RC are the leading suspect and have no fuse to pull. Then the block, one
      fuse at a time
- [x] ~~**Xantrex Ah convention**~~ — **settled 26 August: signed net amp-hours from
      full, negative = consumed.** −1.7 Ah full, −44.6 Ah after 4¾ h of loads,
      +4.8 Ah once recharged
- [ ] **Xantrex programmed parameters** — capacity, charged voltage, charged current
      threshold, minimum charged time
- [ ] **House and start shunt ratings** — no readable markings on either
- [ ] **Sensata** on whether Rev 1.8 can be upgraded
- [x] ~~**Lifeline** on a custom equalizing routine~~ — **answered 7 August 2026.**
      One 8-hour cycle at 15.58 V then a capacity test, and a 130 °F / 55 °C stop.
      [Lifeline Enquiry](https://github.com/hishma/svpacificloon/wiki/Lifeline-Enquiry)
- [ ] **Mahle AAK4855 output curve** — searchable under P/N 11.204.479
- [ ] **Alternator pulley diameter** and belt tension arrangement
- [ ] **Inverter off-state draw** — unspecified in both manuals
- [ ] **Float current at 1–2 hours** — confirm the −1.0 A settles to zero
- [ ] **Charging arrangement before the October 2025 repower**
