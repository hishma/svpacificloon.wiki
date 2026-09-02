Actions only, in the order they happen. Reasoning lives in
[Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan),
which stays authoritative.

**The bank as wired, since the split:** two batteries — **1 in slot 3, 2 in slot 4**.
Main **+** on **1+** · series link **1− → 2+** · main **−** off **2−** to the shunt.
**Magnum BTS** on **1−**, **MC-TS-B** on **2−**. Positives lower-left,
negatives upper-right. **Slots 1 and 2 are empty.**

> ⚠️ **The posts are live no matter which switches are off.** Insulated tools,
> rings and watch off, one connection at a time, insulating each end as it comes
> free. **Negative first to disconnect, positive first to reconnect.**

---

## Next visit — in order

- [x] **1 · Secure the batteries.** Chock the void — they were holding each other in
      place, and half the bay is empty now.
- [x] **2 · Measure the compartment.** Slots 1 and 2 are open; this is the access.
- [x] **3 · Move the MC-TS-B lead from #14 to #15 on the MC-612.**
- [x] **4 · Blue Sea fuse block** — mapped. **§5.5 answered: the regulator senses
      at the stud.**
- [x] **5 · ME-RC:** `05 Charge Rate` → 80%, confirm `04 Battery Type` = `AGM 1`,
      Duo Charge spade back in.
- [x] **6 · Read the temperature sensors** — ME-RC `BTS` **17 °C**. MC-612 `b1`
      **deferred**: unreachable as mounted, read it at the relocation.
- [x] **7 · Commission the MPPT** in VictronConnect.
- [x] **8 · Read batteries 3 and 4** — the self-discharge test. **Both are scrap.**
- [ ] **9 · Equalize string A.** The one job left before the trip.

---

### 2 · The compartment — ✅ measured 30 August 2026

Feeds the battery order in
[Battery Comparison](https://github.com/hishma/svpacificloon/wiki/Battery-Comparison).

| | |
|---|---|
| **Fabricated floor** | **28 × 10 in**, a white panel laid on the hull. 10 in of height above it |
| **Access opening** | **28 × 14 in** |
| **Width** | **28 in — the one hard dimension.** Fabrication cannot buy width |

| Depth into compartment | 8 in | 10 in | 12 in | 14 in |
|---|---|---|---|---|
| Clear height | 10 in | 10 in | 9 in | 8.5 in |

> ⭐ **The 10 in of depth is the shelf, not the boat.** The fabricated floor and the
> wooden cross-beam restraint are **both removable and can be re-made for whatever bank
> is chosen** — so depth is a fabrication question out to the 14 in opening, along the
> wedge above. **Only the 28 in width is fixed.**

**The bank in service confirms the profile.** Four Lifeline **GPL-4CT** (6 V, 220 Ah)
sit four abreast on the narrow face — about 7 in each across the 28 in — with their
~10.3 in dimension front-to-back. They use essentially the whole fabricated floor.

> ⚠️ **Still needed for the battery decision: clear height above a *level* plane.** A
> battery needs one flat floor across its whole depth, so what matters is the height
> above a single plane spanning 0 to its depth — not the clearance at each station. If
> the hull rises past 10 in, a floor extended to 12 in has to be built up to meet it,
> and that raised plane loses height everywhere. **Measure how far the hull rises
> between 10 and 14 in of depth.**

### 3 · Move the MC-TS-B lead — #14 → #15 on the MC-612

**The sensor's lug on the battery is right. Its plug on the regulator is wrong.**
Terminal **#14 (`Bat. 2 Temp`)** is over-temperature shutdown only, and Balmar intends
it for a *starting* battery. **#15 (`Bat. 1 Temp`)** does that same shutdown **and**
compensates for battery temperature, and is what Balmar recommends for a house bank.
**Nothing is given up by moving it.**

- [x] **Ignition off.**
- [x] **Unplug the sensor's two spades from #14** and move them to **#15**.
- [x] ⚠️ **Match polarity** — red to positive, black to negative. The case legend marks
      which is which.

*Reverses under a future lithium conversion, which wants no compensation. Irrelevant
this season.* Full detail:
[DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §6.2.

### 4 · The Blue Sea fuse block

**⭐ The block is fed from the STUD SIDE of the ANL 200 A** — the alternator, charger
and solar side, upstream of the fuse. **So everything fed from this block measures the
ANL load stud, not the battery post**, and reads high by the ANL and cable drop
whenever the bank is charging.

**The blue wire on the top position goes to the Xantrex battery monitor** — it is *not*
the MC-612 field wire, despite blue being Field on that regulator. So the monitor's
voltage reading carries the same upstream error.

> **Rank it honestly.** The drop missed is one ANL fuse and a short heavy run — **tens
> of millivolts at 80 A**, against a 14.18 V absorption setpoint that is 0.22 V low.
> Worth moving a ring terminal for; not worth dismantling for.
> [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §5.5.

| Pos | Fuse | Goes to |
|---|---|---|
| 1 | 1 A | Xantrex battery monitor *(blue)* |
| 2 | 1 A | Xantrex battery monitor *(red)* |
| 3 | — | empty |
| **4** | **1 A** | **MC-612 #2 — positive sense** |
| **5** | **10 A** | **MC-612 #5 — power** |
| 6 | 30 A | Digital Duo Charge, input |

**⭐ §5.5 is answered: the regulator senses at the stud.** ⚠️ **Do not move the block's
feed** — the ANL 200 A is the main battery fuse and the block belongs downstream of it.
The optional fix is a **dedicated sense wire from MC-612 #2 to the house bank positive
post, fused 1 A at the post**, taking that circuit off the block. Worth doing only if
the panel is open anyway: the MC-612 and the Xantrex are both being replaced by
instruments that sense across a shunt. See
[DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §5.5.

### 5 · ME-RC settings

The **ME-RC is live whether or not shore power is on**, so the menus work at any time.

- [x] **Push the Duo Charge ON/OFF spade back on.**
- [x] Press the **`SETUP`** button. The bottom line shows a menu item.
- [x] **Turn the SELECT knob** until the bottom line reads **`04 Battery Type`**.
- [x] **Press the knob.** The bottom line now shows the current setting.
      **It should read `BatType=AGM 1`.** If it does, press the knob again to move on.
      If not, turn to `AGM 1` and **press to save**.
- [x] **Turn the knob** to **`05 Charge Rate`**, press it, turn to
      **`Max Charge = 80%`**, and **press to save.** *(100 A into 220 Ah is C/2.2. It
      has been at 100%.)*

> The knob is turn-to-choose, **press-to-save**. Nothing is stored until you press.

### 6 · Read both temperature sensors

**Magnum BTS — `TECH → 01 Temperatures`**

- [x] Press the **`TECH`** button.
- [x] **Turn the SELECT knob** to **`01 Temperatures`**, and **press** it.
- [x] **Turn the knob** to the **`BTS:`** display. Read-only; nothing to save. >>> The options here were Batt, Trans, or FETs. They all read 17° C.
- [x] **Record the °C.** It read **21 °C** before the split. A blank or dashes means
      the sensor is not seen. >>> 17° C

**MC-612 `b1` — ⛔ not readable as mounted.** `b1` lives only in the *long* display,
which needs a magnet touched to the reed switch, and **as installed the unit cannot be
reached to do it.** Nothing in the short display carries battery temperature.

> **Deferred to the regulator relocation**, which is already scheduled and already
> carries the requirement to *"choose a mounting position where the RED dot is
> reachable without removing the unit again"* —
> [MC612 Programming Procedure](https://github.com/hishma/svpacificloon/wiki/MC612-Programming-Procedure).
> **Read `b1` on the bench, before it goes back up.**

**The #14 → #15 move stands on the connection itself**, not on a reading — the spades
are on #15. `b1` would have *confirmed* it; its absence does not undo it.

---

## 7 · Commissioning the MPPT

**One controller and its panel are installed and working.** The second follows.

**Set it for a 220 Ah bank, not 440.** The controller has no bank-capacity setting —
**capacity enters only through tail current**, so 440 would put that number at 2.2 A
instead of 1.1.

| | Target |
|---|---|
| Absorption | **14.4 V** |
| Absorption time | **Fixed, 4 hours** |
| Tail current | **1.1 A** |
| Float | 13.2–13.4 V |
| Temperature compensation | **On**, via Smart Battery Sense |

**The MPPTs are the only charge source on this boat that can terminate on tail
current.** That is the whole reason they matter — and **1.1 A is Lifeline's own
criterion**, 0.5 A per 100 Ah against a 220 Ah string. Absorption *time* is only a
proxy for it. See
[Lifeline Enquiry](https://github.com/hishma/svpacificloon/wiki/Lifeline-Enquiry) Q7.

### Step by step — VictronConnect

**Order matters: tail current is invisible until Expert mode is on, and it does
nothing while adaptive absorption is on.**

- [x] Connect over Bluetooth, open the controller, then the **⚙ settings** page.
- [x] **Battery** → **Absorption voltage `14.4 V`**, **Float `13.2–13.4 V`**.
- [x] **Expert mode → on.** It is **off by default**, and it is what exposes absorption
      duration and tail current at all.
- [x] **Adaptive absorption time → off.**
- [x] **Maximum absorption time → `4:00`** (hh:mm). With adaptive off this is a **hard
      cap**, and 4 hours is what the Lifeline manual specifies for cycles deeper than
      50% DoD. ⚠️ **Do not set 3 hours** — that is the Magnum's ceiling, not a target,
      and copying it here rebuilds the early-termination fault on the one charge source
      that does not have it. Longer is safe: tail current ends absorption whenever the
      bank is genuinely full.
- [x] **Tail current → `1.1 A`.** ⚠️ **Zero disables it** — never leave it at zero here.
- [x] **Temperature compensation → on.**
- [x] **Save as a user-defined preset.** VictronConnect stores presets in the app
      library, so **the second controller takes the same settings without re-entering
      them.** Changing any charge parameter flips the preset to `user defined` on its
      own — that is expected, not an error.

> ⚠️ **Turning adaptive absorption off can overcharge on shallow daily cycles** — the
> Victron manual says so directly. **Tail current at 1.1 A is the thing that prevents
> it**, because with adaptive off it becomes the only condition that can end
> absorption early. The two settings are a pair; do not do one without the other.

> ⚠️ **Tail current sees only this controller's own output**, not total current into
> the bank. With the alternator or the Magnum also charging — or once the second MPPT
> is in — the threshold is reached later than the battery actually warrants, so
> absorption runs long rather than short. **That is the safe direction of error**, and
> the opposite of the fault that killed this bank.

> ✅ **The Smart Battery Sense is installed and paired over VE.Smart**, so compensation
> and voltage sense come from the bank itself rather than from the controller's own
> case temperature. Pair the second controller to it as well when that goes in.

---

## 8 · The self-discharge test — ✅ done, 1 September 2026

**Both batteries are scrap, for two different reasons.** Nothing here is
conditionable; the only remaining decision is disposal.

| | Pos 3 | Pos 4 |
|---|---|---|
| 31 July, paralleled, 24 h | 6.02 | 6.66 |
| 6 August, paralleled, 48 h | 6.01 | 6.54 |
| **1 September, isolated ~3 days** | **5.87** | **6.54** |

**Position 3 — internally shorted.** It held 6.01–6.02 for a week in the boat, then
fell **0.14 V below its own floor** with nothing attached. 5.87 V is below the bottom
of the state of charge (SOC) table — **empty.** A healthy Lifeline loses 1–3% per
*month*. **No voltage will fix an internal short.**

**Position 4 — dried out.** **6.54 V with both terminals bare**, against the
**6.42–6.45 V** ceiling a 6 V Lifeline AGM can hold open-circuit. Current from string A
was the old explanation and there is no string A attached. What is left is **water
loss — concentrated acid reads high while holding little**, which is also why string B
took only 1.6 A in absorption on 26 August. **An AGM cannot be re-watered.**

> ⭐ **Read position 4 as a warning for Step 9.** It is what uncontrolled gassing does
> to an AGM. Equalization is deliberate gassing — **the 6–8 hour window and the
> 130 °F / 55 °C hard stop are limits, not targets.**

---

## 9 · Equalize string A — the one job left

**String A rested alone for the first time on 1 September: 12.77 V after 18 hours,
4.1 Ah down.** That is **~90% SOC** where full is 12.85–12.9 — **roughly 18–20 Ah
locked as sulfate**. Mildly sulfated, matched at a 0.10 V split for the fourth
consecutive reading, and **worth conditioning.**

| | Pos 1 | Pos 2 | String A |
|---|---|---|---|
| 31 July, paralleled | 6.39 | 6.29 | 12.68 |
| **1 September, alone** | **6.43** | **6.33** | **12.77** |

**Position 1 is at its full-charge ceiling; position 2 reads ~80%** — and in series
**position 2 sets what the string delivers.** That gap is what equalization is for.

### Before starting

- [ ] **Confirm ME-RC `04 Battery Type` = `AGM 1`.** `AGM 2` and `GEL` disable
      equalization entirely, by setting equalize voltage equal to absorption
- [ ] **House switch OFF.** 15.5 V is above normal system voltage and can damage
      electronics. This isolates the loads while the charger still reaches the bank
- [ ] **Open the compartment up.** AGMs gas at this voltage and run hotter than a
      normal charge, and this space is closed and below the waterline
- [ ] **Have a way to read case temperature**
- [ ] **Solar breaker off** — it charges regardless of switch position

*String B being out of the boat is what makes this possible; 15.5 V could not go
across the assembled bank.*

### The target

**Read it off battery temperature** — Technical Manual Table 5-2. Per 6 V battery,
halve it.

| Battery temp | String A | Per battery |
|---|---|---|
| 60 °F | 15.73 V | 7.87 V |
| **70 °F** | **15.58 V** | **7.79 V** |
| 77 °F | 15.48 V | 7.74 V |

⚠️ **Do not use the 15.5–16.3 V band from Lifeline's blog note.** Its 16.3 V is the
30 °F figure and would badly overcharge a compartment at 70 °F.

### On the Magnum

1. [ ] Run a **normal full charge** until the display reads **`Float`** or
       **`Full Charge`**
2. [ ] **Hold `ON/OFF CHARGER` about 5 seconds** until it reads `Equalizing`
3. [ ] It runs **4 hours**, then returns to float on its own
4. [ ] **Re-trigger once** — the target is **8 hours** total
5. [ ] Record current periodically: ______ A
6. [ ] **Let it cool and rest**

> ⚠️ **Hard stop 130 °F / 55 °C.** **Abort earlier, without waiting for a number**, on
> any of: heating faster than the other battery · swelling · heavy venting · an
> unusual odour · a temperature that keeps climbing instead of settling.

### Then — did it work?

**One cycle, then test.** Not two or three back to back: a capacity gain justifies
another cycle, a better-looking voltage does not.

1. [ ] **Full normal charge, then rest 24 hours**

| | Before *(1 Sep)* | After |
|---|---|---|
| Position 1 | 6.43 | ______ |
| Position 2 | 6.33 | ______ |
| **String A** | **12.77** | ______ |

2. [ ] **Next charge — record tail current** at 30 min, 1 h, 2 h, 2 h 50 m.
       End-amps for a 220 Ah string is **~1.1 A**
3. [ ] **Capacity test** — discharge at a known steady load, counting amp-hours,
       until string A reaches 50% *(≈12.1 V under light load)*. **Near 110 Ah
       delivered means the pair is serviceable**

| Result | Means |
|---|---|
| **Rest near 12.85 V, tail below ~1.1 A, ~110 Ah to the 50% point** | **Recovered.** Good for a season or two |
| **Rest still ~12.68 V, little change** | Sulfation too hard to reverse. **The conversion moves up the calendar** |
| Partial improvement | A measured **capacity** gain justifies one more cycle |

> ⚠️ **Scored against 220 Ah, not 110.** Two 220 Ah 6 V batteries in series make a
> 220 Ah 12 V string — series doubles voltage and leaves capacity alone. The 110 Ah
> is the *usable* half at 50% depth of discharge.

> 📄 **Printable, with blanks to write in:**
> [`equalize-string-a.txt`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/equalize-string-a.txt)
> — plain text, readable with no signal. Same numbers, same order, plus a
> current-and-temperature log and the reading sheet.

**Why one cycle, Lifeline's stricter test, and the two meanings of "110 Ah":**
[Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan)
Steps 5 and 6 · [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §5.4.

---

## Done

### Parts 1 and 2 — 26 August 2026

**The last charge on the assembled bank.** Sagged to **12.28 V** under load by
16:45, shore power reconnected with the loads still running, entered **`Bulk`**.
Both paralleling cables clamped in bulk and again in absorption.

| | String A | String B | Sum | Xantrex |
|---|---|---|---|---|
| **Bulk** | ~58 A | ~6 A | ~64 A | — |
| **Absorption** | ~50 A | ~1.6 A | 51.6 A | ~52 A |

**String B takes 3–9% of the charge current**, falling as voltage rises. Taper
**52 → 24.5 → 14.9 → 4.2 A**. Amp-hour convention settled — **signed net from full,
negative = consumed**. ProSafe display **all green**.

Full record in
[Diagnostic Sessions](https://github.com/hishma/svpacificloon/wiki/Diagnostic-Sessions)
Session 7.

### Part 3, the split — 30 August 2026

Batteries 3 and 4 are out. Batteries 1 and 2 moved across into their slots, same order
and orientation, and **the labels were never changed** — every reading since 30 July
still reconciles. Main positive, series link and main negative all remade, and the
Xantrex still reads the bank. Interconnects compared like with like.

**Both temperature sensors are on string A, one per post, and both are now identified.**

| Sensor | Was on | Now on | Reports to |
|---|---|---|---|
| **Magnum BTS** | 2− | **1−** | MS2012 charger |
| **Balmar MC-TS-B** | 4− | **2−** | MC-612 regulator |

**The MC-TS-B was on battery 4 — string B.** It had been reporting bank temperature
from a battery that is now out of the boat, and it would have left with the scrap had
it not been moved. The Magnum BTS was on battery 2 throughout and simply rode across
with it.

**The bank before the split**, for reading the older sessions: main **+** on **1+** ·
red **1+ → 3+** · yellow **2− → 4−** · main **−** off **4−** to the shunt. Series links
**1− → 2+** and **3− → 4+**.
