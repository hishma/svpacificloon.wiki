**This is a log of what was done and found, not a plan.**
The procedures it once contained have been executed.

| Looking for | Go to |
|---|---|
| **What to do next with the bank** | [Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan) |
| **Full analysis of these findings** | [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §4, §5.1 |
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
> 6 V absorbent glass mat (AGM).** String A is still feeding string B with everything disconnected —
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
  the 2.2 A end-amps figure, yet it rests at 12.68 V. See §5.1
- **The negative float current is surface charge plus standing load**, not a fault

### Space assessment

- **MultiPlus: reasonably confident it fits.** Shelf in front is removable and
  trimmable, vents can be added, mounting surface is continuous fiberglass, cable
  routing suits bottom entry
- **Xantrex hole diameter: not important** — an adapter or blank is trivial

---

## ✅ Session 3 — Saturday 1 August 2026, ~13:00

**Spot check, bank still assembled and on shore power.**

### Instruments

| Reads | Value |
|---|---|
| ME-RC | `Full Charge`, **12.9 V** |
| Xantrex | **12.7 V · 8.8 A · 98.7%** |

### Per-battery

| Position | 1 Aug 13:00 | vs 31 Jul rest | Change |
|---|---|---|---|
| 1 | **6.43** | 6.39 | +0.04 |
| 2 | **6.33** | 6.29 | +0.04 |
| 3 | **6.05** | 6.02 | +0.03 |
| 4 | **6.71** | 6.66 | **+0.05** |
| **String A / String B** | **12.77 / 12.77** | 12.68 / 12.68 | +0.09 |

**String A split 0.10 V · String B split 0.66 V**

### What it shows

**Nothing has changed in the diagnosis, and the imbalance has not improved.**
Every battery reads a little higher than the 31 July rest set, consistent with
being on charge rather than rested — these are not open-circuit voltage (OCV) figures and are not
comparable to the state of charge (SOC) table in [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §5.3.

- **Position 4 is still climbing** — 6.66 → **6.71 V**, further above the
  6.42–6.45 ceiling a 6 V AGM can hold. Consistent with §1 Finding 1: string A is
  feeding it, and every cycle drives it higher.
- **String B's spread is 0.66 V** — **2.2× the 0.30 V** at which Lifeline
  calls for a conditioning charge. Unchanged from 31 July's 0.64 V. *(section 5.9 specifies
  that threshold for readings taken **during float charge**; these are not, so treat
  it as indicative.)*
- **String A remains tight at 0.10 V** and worth saving. Position 1 at 6.43 sits in
  the 6.42–6.45 full-charge band.
- **Both strings read identically** because they are still paralleled — expected,
  and a reminder that no string-level conclusion is available until they are split.

### ⭐ The 8.8 A is charge current — Finding 4 caught in the act

**No negative sign on the Xantrex, so 8.8 A is flowing *into* the bank** while the
ME-RC displays `Full Charge`.

**Read carefully, this is not an acceptance-criterion failure.** Lifeline's 2.2 A
figure applies to current taper *while the bank is held at absorption voltage*.
At **12.7 V** the bank is nowhere near absorption, so accepting 8.8 A is normal
physics — a drooped battery taking charge.

**What it does confirm is the Battery Saver cycle in §1 Finding 4**, observed live:

| Finding 4 predicts | Observed 1 Aug 13:00 |
|---|---|
| Charger floats, then switches off after four hours | — |
| Bank droops to **~12.7 V** | Xantrex **12.7 V** |
| Charger wakes and pushes current back in | **+8.8 A** |
| Repeats, with no absorption cycle ever | ME-RC still says `Full Charge` |

**The bank was sitting at 12.7 V after days on shore power.** That is the trap
working exactly as documented: shore power maintains a sulfated bank in a shallow
loop between float and 12.7 V, and never gives it the 3-hour absorption at 14.4 V
that would let tail current fall to 2.2 A and reveal the true state.

> **And `Full Charge` on the display while 8.8 A flows into a bank at 12.7 V is
> the self-concealing property**, stated in Finding 4, now witnessed rather than
> inferred. The panel reports a healthy maintained bank; the ammeter reports one
> being refilled.

**Worth capturing next:** how long the 8.8 A persists and what voltage it drives
to. If it tapers while voltage stays near float rather than climbing to 14.4 V,
that is the absorption-skip (Finding 2b) directly measured.

**The two instruments disagree by 0.2 V** — ME-RC 12.9 against Xantrex 12.7, with
the batteries themselves summing to 12.77. Worth knowing which to trust before
either is used to judge a charge cycle.

**And 98.7% is not credible.** At 12.77 V the SOC table puts the bank near 90%, and
the 31 July tail-current result showed it will not accept more charge while holding
66–79 Ah as sulfate. This is the unresolved Xantrex convention noted in §4 — the
shunt is reporting amp-hours returned, not capacity available.

---

## ✅ Session 4 — Sunday 2 August 2026

*Four hours under sail with the fridge running, then a shore charge deliberately
forced into `Bulk`.* **Opportunistic — not run against
[Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan)
Step 1, so most of that step's measurements were not taken.**

| When | Reading | Notes |
|---|---|---|
| ~4 h under sail | — | **Fridge running throughout**, plus the usual electronics |
| Before starting the engine | **12.4 V** | **Under load** — not a rest reading |
| Back in the slip | **12.75 V** | ⚠️ *Time since shutdown not recorded* |
| That evening | **~12.5 V** | Reached deliberately by adding load, shore still disconnected |
| Shore on | **`Bulk`** | Held bulk **~5 minutes** |
| During bulk | Xantrex rose steadily to **27 A** | Then the ME-RC switched to `Absorb` |
| After the transition | Current declined steadily | **No taper figures recorded** |

### ⭐ 27 A is the bank's acceptance ceiling at 14.4 V

**Nothing upstream limited it.** `Charge Rate` has been 100% since 31 July, the
MS2012's charger is ~100 A, and `Shore Max` at 30 A AC is not binding — 27 A DC at
14.4 V draws under 4 A AC. The charger reached **constant-voltage, not current
limit.**

[Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan)
Step 1 set the interpretation in advance: **10–30 A means the bank isn't accepting —
high internal resistance, degradation**; 80–100 A would mean **a bad connection**.
**27 A falls in the first band**, so the bad-connection hypothesis — the one thing
that could still have overturned §5.1 — is not supported.

### ⭐ Roughly 1.3 Ah took the bank from 12.5 V to 14.4 V

Five minutes of bulk, current ramping 0 → 27 A, so ~15 A average. On 440 Ah at
roughly 75% SOC that should take **80–110 Ah**. **The voltage rise is IR drop across
sulfated plates, not charge going in.** The 31 July cycle showed the same behaviour
qualitatively — *"almost immediately `Absorb`"* — but carried no current figure.

### The 12.8 V skip was forced open deliberately, and it worked

Second time. **Loading the bank below the threshold before connecting shore power is
a reliable workaround for Finding 2b** and should be standing practice until the
Magnum is replaced.

### ⚠️ Not measured

Xantrex amp-hours at departure and arrival *(the consumption figure, and this was a good chance)*
· taper figures through absorption · clamp cross-check against the Xantrex · **string
A vs string B current division, which becomes unobtainable once the strings are
split** · millivolt drop test · time from shutdown to the 12.75 V reading.

---

## ✅ Session 5 — Tuesday 4 August 2026

*Six hours under sail with **the fridge off**, then 15–20 minutes motoring back.
Shore power **not** reconnected. Surface-charge readings, not rest.*

| Position | Volts | |
|---|---|---|
| 1 | **6.67** | ⚠️ suspect — see below |
| 2 | **6.45** | ⚠️ suspect — see below |
| 3 | **6.25** | |
| 4 | **6.77** | |
| **String A (1+2)** | **13.02** | |
| **String B (3+4)** | **13.02** | reconciles exactly |
| **Whole bank** | **13.02** | |

Xantrex **13.02 V** and **−0.5 A** with all loads off · ME-RC off, not charging.

### ⚠️ One of positions 1 or 2 is misrecorded

**6.67 + 6.45 = 13.12, but string A measured 13.02.** String B sums exactly, and
13.02 is corroborated three ways, so the error is in one of the two individual string
A readings. Two candidates, both a 0.10 V slip:

| If correct | Then the other is | String A spread |
|---|---|---|
| Pos 1 = 6.67 | Pos 2 = **6.35** | **0.32 V** — past the 0.30 V at which Lifeline call for conditioning *(their figure is for float-charge readings)* |
| Pos 2 = 6.45 | Pos 1 = **6.57** | **0.12 V** — unchanged from 30–31 July |

**The second is far more likely** — string A has measured 0.10 V spread on both
previous occasions. **But it is also the answer one would prefer**, so it is not
assumed. ⬜ **Re-read positions 1 and 2 at the next visit.** String A is the pair
intended for conditioning, so it is the one worth being certain about.

> **The sum check is what caught this.** Without the string totals, a misrecorded
> 0.22 V spread would have entered the record as fact. Keep recording both.

### ⭐ String B's spread is closing, and from below

| | Condition | Pos 3 | Pos 4 | Spread |
|---|---|---|---|---|
| 30 July | surface | 6.06 | 6.81 | **0.75 V** |
| 31 July | **rested 24 h** | 6.02 | 6.66 | **0.64 V** |
| **4 August** | surface | **6.25** | 6.77 | **0.52 V** |

**Position 3 came up 0.19 V; position 4 barely moved.** Surface readings on this bank
run *wider* than rested ones — that is the documented behaviour, string A driving
position 4 up under charge. **This surface reading is narrower than July's rested
one**, which is the wrong way round for a bank still degrading.

⚠️ **Confounded, and not proof.** The fridge was off, so the bank was only lightly
cycled and the alternator had an easy job — these are favourable-conditions readings,
where 30 July's followed a real charge cycle. **Encouraging and unproven.** A rested
set is the clean test.

### The arrival trap, third confirmation

**13.02 V after only 15–20 minutes of motoring** — well above the 12.8 V threshold.
Connecting shore power in this state would float and accomplish nothing. **The trap
does not need a long motor.**

### The residual draw

**−0.5 A with everything off**, against −0.3 A on 30 July. ⚠️ **Do not read this as an
increase** — the boat had not been left to settle after the sail, so the figure is
not comparable to a quiet-boat reading. **What it does confirm is that a residual
draw exists and is still untraced.**

### ⚠️ Not measured — and one that would have been cheap

Xantrex amp-hours, again. **And voltage at the posts immediately before starting the
engine.** Session 4 has that figure with the fridge *on* (12.4 V after 4 h); this sail
was 6 h with the fridge *off*. **The pair would have isolated the fridge's
contribution** — the consumption question approached from the side, at no cost.

> **Standing request for every sail:** amp-hours at departure · posts voltage
> immediately before starting the engine · amp-hours at the dock. With the fridge on,
> that is the daily consumption figure outright.

---

## ✅ Session 6 — Thursday 6 August 2026

**48 hours' rest, no shore power since Session 5.** *The clean rested set Session 5
called for, and the first reading directly comparable to 31 July.*

| Position | 6 Aug rested | 31 Jul rested | Change |
|---|---|---|---|
| 1 | **6.33** | 6.39 | −0.06 |
| 2 | **6.23** | 6.29 | −0.06 |
| 3 | **6.01** | 6.02 | −0.01 |
| 4 | **6.54** | 6.66 | **−0.12** |
| **String A / String B** | **12.57 / 12.57** | 12.68 / 12.68 | −0.11 |

**String A split 0.10 V · String B split 0.53 V**

Xantrex **12.55 V** and **−0.3 A**, everything off. ME-RC **12.7 V**. Shore power
not connected.

**Sums check.** 6.33 + 6.23 = 12.56 against 12.57 measured; 6.01 + 6.54 = 12.55
against 12.57. Both inside meter resolution — unlike Session 5's 0.10 V miss.

### ⭐ Position 3's recovery was surface charge, and it is gone

| | Condition | Pos 3 |
|---|---|---|
| 30 July | surface | 6.06 |
| 31 July | rested 24 h | 6.02 |
| 1 August | on charge | 6.05 |
| 4 August | surface, post-sail | **6.25** |
| **6 August** | **rested 48 h** | **6.01** |

Session 5 read string B's narrowing as position 3 coming up 0.19 V. **It did not
hold.** Position 3 is pinned at 6.01–6.06 in every reading not taken under charge,
and 6.01 rested falls **below the bottom of the state of charge (SOC) table** in
[DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §5.3 — under
50% while the bank as a whole sits near 75%.

### ⭐ Position 4's excess bleeds off when nothing is charging

6.66 rested on 31 July → **6.54 after 48 hours with no charge source at all.** It
fell 0.12 V against a bank-wide 0.11 V per string, losing more than its share while
positions 1, 2 and 3 gave up 0.06, 0.06 and 0.01.

**This is §1 Finding 1 tested by removal.** If string A feeding string B is what
drives position 4 above the ceiling, taking the charger away should let it fall —
and it did. **It is still above the 6.42–6.45 full-charge ceiling after two days'
rest**, which no battery at a true 100% can be, so the mechanism has paused rather
than stopped.

### The rested spread narrowed, but nothing healed

| | Condition | Spread |
|---|---|---|
| 31 July | rested 24 h | 0.64 V |
| **6 August** | **rested 48 h** | **0.53 V** |

**All of the narrowing is position 4 falling; none is position 3 rising.** The bank
also sits 0.11 V lower overall, and spreads converge at lower SOC regardless.
⚠️ **Do not book this as improvement.** String B remains **1.8× the 0.30 V** at
which Lifeline call for a conditioning charge.

### ⭐ The bank fails the rest test outright

| Criterion — §5.3 | Figure | This bank |
|---|---|---|
| Full charge, open-circuit voltage (OCV) after ≥ 4 h rest | **13.0 V** | **12.57** — 0.43 V short after 48 h |
| Healthy | **12.8 V or higher** | below it |
| Lifeline's sulfated band | **12.2 – 12.5 V** | just above it |

**Forty-eight hours is twelve times the rest the manual asks for**, and the bank
still cannot produce a full-charge OCV. Same conclusion as the 31 July tail-current
result, reached from the opposite direction. 12.57 V also sits at Lifeline's storage
boost trigger of 12.5 V.

### ✅ The residual draw is 0.3 A, confirmed

**−0.3 A on a genuinely settled boat**, matching 30 July exactly. Session 5's −0.5 A
was the unsettled reading it was flagged as. **0.3 A is the baseline — 7.2 Ah/day,
so roughly 14 Ah of this decline is the residual draw alone.** Still untraced.

### ✅ String A is tight, third consecutive reading

**0.10 V**, as on 30 and 31 July. Session 5's non-summing pair resolves in favour of
the likelier candidate — string A has never measured wider than 0.12 V — and **the
pair intended for conditioning is confirmed sound.**

### ⭐ The instrument disagreement is the ME-RC, and it is repeatable

Session 3 left this open — *"worth knowing which to trust before either is used to
judge a charge cycle."* Two rest-state sets now answer it.

| | Posts | Xantrex | ME-RC |
|---|---|---|---|
| 1 August | 12.77 | 12.7 · **−0.07** | 12.9 · **+0.13** |
| 4 August | 13.02 | 13.02 · **0.00** | off, not charging |
| **6 August** | **12.57** | **12.55 · −0.02** | **12.7 · +0.13** |

**The Xantrex reads at or just below the posts, never above**, always inside meter
resolution. **The ME-RC reads +0.13 V high — the same figure twice, to the
hundredth.** Session 3's apparent 0.2 V muddle was one instrument being wrong in a
predictable direction.

**Use the Xantrex for voltage.** A repeatable offset is correctable, but it means the
ME-RC shows a bank 0.13 V better than it is — the panel flattering a sulfated bank,
the same self-concealing pattern as `Full Charge` in Session 3.

⚠️ **Rest state only.** During 31 July's absorption the ME-RC showed 14.2–14.3
against the Xantrex's 14.4, reading *low*. **The offset is not constant across the
range**, so do not subtract 0.13 from a charging reading.

### ⚠️ Not measured

**Xantrex amp-hours, a fourth time** — on a bank settled 48 hours it was the cleanest
chance yet to settle the convention · start battery.

---

## ✅ Session 7 — Wednesday 26 August 2026

**[Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan)
Step 1, executed in full — the last charge on the assembled bank.** Loads run through
the working day to sag the bank, then a deliberate bulk charge that evening with the
clamp on both paralleling cables. **Everything here becomes unobtainable once the
strings are split.**

### The sequence

| Time | Reading |
|---|---|
| ~12:00 | Xantrex **−1.7 Ah**. Shore power off, fridge and cabin lights on |
| 16:45 | Posts **12.28 V** *(under load)* · Xantrex **−44.6 Ah** |
| 16:45 | Shore on with loads still running. **Entered `Bulk`** ✅ |
| Early bulk | Clamp set 1 — *below* |
| Shortly after | **`Absorb`**. Clamp set 2 · Xantrex **52 A** |
| +30 min | **24.5 A** |
| +1 h | **14.9 A** · **−16.2 Ah** |
| +2 h 30 m | **4.2 A** · **+4.8 Ah** · Xantrex flashing **`Battery full`** |
| Departure | **Still in `Absorb`** |

### ⭐⭐ String division — the measurement this session existed for

| | String A *(yellow 2− → 4−)* | String B *(red 1+ → 3+)* | Sum | Xantrex |
|---|---|---|---|---|
| **Bulk** | **~58 A** | **~6 A** | ~64 A | — |
| **Absorption** | **~50 A** | **~1.6 A** | **51.6 A** | **~52 A** |

**String B takes 9% of the charge current in bulk and 3% in absorption.** Its share
*falls* as the voltage rises.

[Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan)
Step 1 set the interpretation in advance: *"String B taking little or nothing →
**position 3 is refusing charge**, measured rather than deduced."* **It is now
measured.** Everything about string B before this was inferred from resting voltages.

*Both clamp readings were unstable and are recorded as approximate. String B's ~6 A
in particular was read while current was still ramping.*

### ⭐ The Xantrex is verified, for the first time

**Clamp sum 51.6 A against the Xantrex's 52 A** — agreement to within half an amp at
real charging current. §7 has said since July that *"nothing has ever checked it."*
Something has now, and it passed.

*This verifies **current**. The voltage assessment in §7 — Xantrex tracks the posts,
ME-RC reads +0.13 V high at rest — was already established separately.*

### ⭐ The amp-hour convention is settled — fourth attempt

**−1.7 Ah at noon → −44.6 Ah at 16:45**, after ~4¾ hours of fridge and lights.

**The display is signed net amp-hours from full, and negative means consumed.**
Running loads drove it down; charging drove it back up through zero. A "remaining"
reading on a 440 Ah bank could not be −44.6.

> ⚠️ **The binary the field card posed — *"up = consumed, down = remaining"* — was
> written for an unsigned counter and gives the wrong answer here.** Corrected on the
> card and in the plan.

**42.9 Ah consumed in 4¾ hours ≈ 9 A average**, with the fridge pulling a warm box
down from a standing start. Not a daily-consumption figure, but the first real
draw measurement this project has.

### The recharge returned more than it took — if the counter did not reset

**−44.6 Ah out, +4.8 Ah at 2 h 30 m into absorption ≈ 49.4 Ah returned against 42.9
removed, about 115%.**

Lifeline require **102–110%** or the bank walks down, and §1 Finding 4 is the claim
that this boat never achieves it. ⚠️ ***TBC*** — the figure assumes the counter ran
straight through zero rather than syncing to a reference mid-charge, and the
`Battery full` flash shows a sync criterion did fire at some point.

### ⚠️ `Battery full` flashed at 4.2 A — nearly twice the criterion

The end-amps figure for a 440 Ah bank is **2.2 A** (§5.3). **The Xantrex declared the
bank full while it was still taking 4.2 A**, with 30 minutes of absorption left to
run.

**Same self-concealing pattern as the ME-RC's `Full Charge`** in Session 3 — the
instrument reports done before the battery is. **Do not use it to judge the end-amps
criterion.**

*It does confirm the Xantrex has working sync criteria, which was an open item — but
its thresholds are looser than Lifeline's.*

### ⚠️ 27 A was never the bank's ceiling

Session 4 recorded **27 A** as *"the bank's acceptance ceiling at 14.4 V"*, and §5.1
leant on it. **This session took ~64 A.**

The difference is how much had actually come out. On 2 August roughly **1.3 Ah** had
been removed, so the bank was essentially full and tapered at once. Here **42.9 Ah**
had been removed and there was real depth to refill.

**So the 27 A figure describes a nearly-full bank, not a degraded one.** What it
retired — the bad-connection hypothesis — it still retires, because a bad joint
gives high current with the voltage lost before the plates, and that was never seen.
But *"the bank cannot accept charge"* does not follow from it. See §5.1.

### ✅ The galvanic isolator monitoring works

**All indicators green** on the ProSafe remote display at the moment shore power
connected — reverse polarity, ground continuity and isolator integrity. **The
monitoring system that the isolator's ABYC A-28 compliance depends on is present and
reporting** (§3).

### ⚠️ Not measured

- **Tail current at 2 h 50 m** — still in absorption at departure. **Third session
  running that the taper endpoint got away.** The curve was 52 → 24.5 → 14.9 → 4.2 A
  and plausibly reached the 2.2 A criterion by the 3-hour mark, but that is
  extrapolation and is not recorded as a result
- **Whether it reached `Float` or `Full Charge`**
- **Clamp total at the shunt** — ⚠️ **the meter display cannot be read in that
  position.** An access limitation worth knowing; a clamp's HOLD button is the answer
  next time

---

## ✅ Session 8 — Tuesday 1 September 2026

*The first rested readings of each string on its own — Steps 3 and 4 together.*

**String A is in the boat**, carrying the 0.3 A residual, **18 hours** since the
charger came off. **Batteries 3 and 4 are out of the boat and fully isolated**,
roughly three days since the split. The two are therefore not comparable to each
other, and are not treated as such below.

### String A — rested alone for the first time

| | Pos 1 | Pos 2 | String A | Condition |
|---|---|---|---|---|
| 31 July | 6.39 | 6.29 | 12.68 | paralleled, 24 h from full |
| 6 August | 6.33 | 6.23 | 12.57 | paralleled, 48 h, no charge source |
| **1 September** | **6.43** | **6.33** | **12.77** | **alone, 18 h from full** |

Xantrex **12.76 V · −0.3 A · −4.1 Ah**. At the terminals **12.77 V**. Start battery
**12.87 V**.

### ⭐ String A rests 0.09 V higher without string B attached

Same test, same starting condition, one variable removed. **12.68 → 12.77.**
String A was losing charge into string B continuously, and stopping that is worth
0.09 V of resting voltage.

### String A is still short of full — and that is its own condition

12.77 V is **~90% state of charge (SOC)** on the §5.3 table, against **4.1 Ah actually
removed** — under 2% of 220 Ah. Replace those and it still reads ~92% where it should
read 12.85–12.9.

**Roughly 18–20 Ah remains locked as sulfate**, against the 66–79 Ah figured for the
440 Ah bank. It sits 0.03 V under Lifeline's 12.8 V "healthy" line and nowhere near
the **12.2–12.5 V** band they call sulfated.

> [Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan)
> Step 3 set the brackets in advance — **near 12.85 → sound**, **12.6–12.7 → sulfated
> as measured**. 12.77 lands between them: **mildly sulfated, and worth conditioning.**

### ✅ String A's split is 0.10 V — fourth consecutive reading

**6.43 / 6.33**, unchanged across five weeks and a re-wiring. Position 1 sits in the
**6.42–6.45** full-charge band; position 2 reads **~80%**.

**Stable, so not deteriorating** — and far inside the 0.30 V at which Lifeline call
for conditioning. But **in series the weaker battery sets what the string delivers**,
so string A's working capacity is position 2's, not the pair's average.

### ⭐⭐ Position 4 stays above its ceiling with nothing connected

| | Pos 3 | Pos 4 | Condition |
|---|---|---|---|
| 31 July | 6.02 | 6.66 | paralleled, 24 h |
| 6 August | 6.01 | 6.54 | paralleled, 48 h |
| **1 September** | **5.87** | **6.54** | **out of the boat, isolated ~3 days** |

**6.54 V with both terminals bare.** Step 3 expected **6.35–6.42 if sound**, or
materially lower if damaged; it did neither. It also read 6.54 on 6 August, took a
full charge on 26 August, and **returned to the same figure** — an elevated resting
point it holds rather than drifts from.

> **Current from string A cannot be the explanation any more**, because there is no
> string A attached. Of the three candidates Lifeline set out on 7 August, **water
> loss is the one left standing**: concentrated acid raises open-circuit voltage while
> lowering capacity. It is consistent with string B accepting only ~6 A in bulk and
> 1.6 A in absorption on 26 August, and **an AGM cannot be re-watered.**

### ⭐ Position 3 self-discharged to empty in isolation

**6.02 → 6.01 → 5.87.** It held a plateau for a week in the boat, then fell **0.14 V
below its own floor** once nothing was connected to it. 5.87 V is below the bottom of
the §5.3 table; on the table's slope that is **0% SOC**.

A healthy Lifeline AGM loses **1–3% per month**. This one emptied itself over days
with no load. **Step 4's second branch: internally shorted. Scrap.**

> ⚠️ **The test began from a part charge**, not the dedicated full charge Step 4
> asked for — string B took only ~1.6 A in absorption on 26 August. **Lifeline's
> caveat does not reach this result**: it warns that a low battery which *stays* low
> is indistinguishable from one never filled, and position 3 did not stay low, it
> fell. The same caveat biases position 4's reading **downward**, which makes 6.54 V
> the more remarkable.

### ✅ The Xantrex is honest at rest

**12.76 V against 12.77 V** at the terminals. The block's stud-side feed reads high
only while current is flowing, so with the bank idle the monitor and the posts agree
inside meter resolution. [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §5.5.

**−4.1 Ah over 18 hours is 0.23 A average**, consistent with the 0.3 A residual and
nothing else drawing.

### ✅ The start battery is full

**12.87 V.** The Digital Duo Charge is its only charge path, and it is working.

### ⚠️ Not measured

- **A 24-hour string A reading.** 18 h is past the point where surface charge matters,
  but it is short of the table's basis, and the settled figure will be slightly
  **lower**, not higher
- **String B daily thereafter.** Both verdicts are in; the remaining rows of the Step 4
  table would only watch scrap decline

---

## ✅ Session 9 — Wednesday 2 September 2026, 15:00

*The settled string A reading Session 8 asked for, at more than double the rest.*

**String A alone in the boat**, carrying the 0.3 A residual, more than a day further
into the same rest than Session 8's 18-hour reading and well past the 24 hours the
§5.3 table is based on. **The solar breaker has been off since 31 August**, so the
rest is uncontaminated — no charge source of any kind since the charger came off. **Batteries 3 and 4 remain out of the boat and were not
read** — both verdicts are in.

### String A — the 24-hour figure

| | Pos 1 | Pos 2 | String A | Condition |
|---|---|---|---|---|
| 31 July | 6.39 | 6.29 | 12.68 | paralleled, 24 h from full |
| 6 August | 6.33 | 6.23 | 12.57 | paralleled, 48 h, no charge source |
| 1 September | 6.43 | 6.33 | 12.77 | alone, 18 h from full |
| **2 September** | **6.40** | **6.31** | **12.72** | **alone, past 24 h** |

Xantrex **12.77 V · −0.3 A · −1.09 Ah**. At the terminals **12.72 V**. Start battery
**12.85 V**.

### ✅ The settled figure is lower, exactly as Session 8 said it would be

**12.77 → 12.72.** Session 8 listed a 24-hour reading under *Not measured* and called
the direction in advance — *"the settled figure will be slightly **lower**, not
higher."* It fell 0.05 V.

On the §5.3 table that is **~87% SOC**, between 80% at 12.65 and 90% at 12.75.
**Session 8's ~90% was flattered by the short rest**, and the amount locked as
sulfate is correspondingly nearer the top of the 18–20 Ah estimate than the bottom.

**Nothing about the diagnosis changes.** 12.72 V still sits above Lifeline's
12.2–12.5 V sulfated band and below their 12.8 V healthy line — mildly sulfated, and
still worth conditioning. It moves the reading closer to the recovery plan's
*"12.6–12.7 → sulfated as measured"* bracket without reaching it.

### ✅ The split holds at 0.09 V — fifth consecutive reading

**6.40 / 6.31.** The pair has read 0.10, 0.10, 0.10 and now 0.09 across five weeks, a
re-wiring and a change of rest length. **Stable, so still not deteriorating.**

Read against the table individually, **position 1 is ~95%** — just under its 6.42–6.45
full-charge band — and **position 2 is ~77%**, below the 6.33 the table calls 80%.
In series that lower figure is what the string can deliver, whatever the pair averages.

### ⚠️ The Xantrex rebased its amp-hour count again

**−4.1 Ah on 1 September, −1.09 Ah now**, with the 0.3 A residual drawing continuously
between the two and no deliberate charge. Continued straight through, the counter
should read roughly **−11 Ah**. It reads a fifth of that.

The convention settled in Session 7 is **signed net amp-hours *from full***, so a
rebase means the monitor decided the bank had reached full. **−1.09 Ah at 0.3 A is
about 3.6 hours**, putting the sync near **11:20 that morning**.

> Session 7 already caught this instrument flashing `Battery full` at **4.2 A**
> against a 2.2 A criterion. This is the same looseness seen from the other side:
> **the amp-hour figure cannot measure a rest**, because the reference it counts from
> moves. Across a rest, read the voltage.

### ⭐⭐ Nothing charged — the rebase has no external explanation

**The solar breaker has been off since 31 August.** With the charger off since before
Session 8 and the solar isolated, **string A had no charge source of any kind between
the two readings.** The only current in the system was the 0.3 A residual, flowing
out.

**So the counter moved 3 Ah *towards* zero over a period in which roughly 6 Ah left
the bank.** It is out by about 9 Ah, in the wrong direction, on a boat where nothing
was charging. That is not drift and not miscounting — **the reference it counts from
was reset.**

> **The likely mechanism is its own sync criteria, and they have never been read.**
> A monitor of this kind declares "full" when voltage sits above a programmed
> threshold while current sits below another, for a set time. **A bank resting at
> 12.77 V drawing 0.3 A will satisfy both if the thresholds are set loose** — and
> Session 7 already caught this unit calling `Battery full` at 4.2 A against a 2.2 A
> criterion, which is the same looseness at the other end of a charge.

**This promotes an item that has been sitting in Documentation Status as
housekeeping.** The Xantrex's programmed parameters — charged voltage, tail current,
charged-detection time — **must come off the device**, and they are now a
prerequisite rather than a curiosity: **the capacity test is counted in amp-hours by
this instrument.**

*The rest itself is clean.* With no charge source since 31 August, the 12.72 V is an
uncontaminated settled reading and the string A trend above stands without
qualification.

### ⚠️ The monitor now reads 0.05 V above the terminals

**12.77 V against 12.72 V**, where 1 September had **12.76 against 12.77** — the
reading on which Session 8 marked the Xantrex ✅ honest at rest, and §7 concluded it
tracks the posts.

**One reading does not overturn that.** 0.05 V is close to meter resolution, and the
gap leans the way §5.5 predicts for the stud-side feed with current flowing. But it is
a departure in the opposite direction to the previous day, on the same boat in the same
state, **and it appeared the same day the counter rebased.** Take both together next
time before concluding anything.

### ✅ The start battery is still full

**12.87 → 12.85 V.** Unchanged inside resolution across the same rest, on a bank whose
only charge path is the Digital Duo Charge. It continues to work.

### ⚠️ Not measured

- **Battery or compartment temperature.** Needed before equalization sets its target,
  and this was a free opportunity to take a baseline
- **The Xantrex's programmed parameters.** Charged voltage, tail current and
  charged-detection time, off the device. **They explain the rebase if anything does**,
  and the capacity test is counted in amp-hours by this instrument
- **String B.** Deliberately, and unchanged from Session 8's reasoning

---

## Superseded

**The clamp-meter and next-charge measurements** that were drafted here have moved
to **[Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan) Step 1**,
which is now that charging session in full — the last one on the assembled bank.

---

## Still outstanding

### Small jobs

- [ ] **Move the MC-TS-B lead from terminal #14 to #15** on the MC-612 — restores
      cold-weather compensation, which has never worked. Confirm via the `b1`
      display. *Not urgent in summer; matters from autumn*
- [x] ~~**Re-read positions 1 and 2**~~ — **done 6 August.** String A summed to
      12.57 at a 0.10 V split, its third consecutive reading at that figure. The
      pair intended for conditioning is sound
- [ ] **Trace the residual draw** — **0.3 A confirmed on a settled boat, 6 August**,
      and still untraced. The baseline no longer needs retaking; pull fuses one at a
      time, watch the
      Xantrex. The ProSafe One, both monitors and the inverter control board are all
      fed upstream of the house switch
- [x] ~~**Xantrex Ah convention**~~ — **settled 26 August: signed net amp-hours from
      full, negative = consumed.** −1.7 Ah full, −44.6 Ah after 4¾ h of loads.
      Session 7
- [ ] **Compartment height profile** — clear height at 8, 10, 12 and 14 in of
      depth. **The last of the three original battery-order blockers**, and the
      first step of the battery platform
- [x] ~~**Galvanic isolator rating**~~ — **ProSafe ZincSaver 30, PN 22033, 41 A
      continuous duty**, read off the case 27 August 2026. *It was the only item
      established as needing panels off* in [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging)
      §10, which batches it with the positive sense termination, the negative
      returns, cable runs and the switch arrangement. **That list is the
      authoritative one** — the same access serves all five

### From home

- [ ] **Contact Sensata** — phone **800-553-6418**. Draft ready in
      [Sensata Enquiry](https://github.com/hishma/svpacificloon/wiki/Sensata-Enquiry), now including the three
      settings where Rev 1.8 exposes less than the manual documents
- [x] ~~**Email Lifeline** for a custom conditioning routine~~ — **sent 4 August
      2026, answered 7 August.** All seven questions answered and two of our
      conclusions challenged; the reply is recorded in
      [Lifeline Enquiry](https://github.com/hishma/svpacificloon/wiki/Lifeline-Enquiry).
      **Step 5 is their routine** — it no longer waits on anyone
- [ ] **Search the Mahle AAK4855 specification** under P/N 11.204.479

### Consumption

- [ ] **Clamp the fridge circuit** — running current and duty cycle. Typically
      50–70% of daily draw, and measurable in an hour without a trip. *§8: more
      than ~50% duty indicates a fault*
- [ ] **The September week** is the real consumption log — better data than a
      weekend would have given
