Actions only, in the order they happen. Reasoning lives in
[DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) (what is true
now) and [Open Questions](https://github.com/hishma/svpacificloon/wiki/Open-Questions)
(everything outstanding, ranked).

**The bank as wired, since the split:** two batteries — **1 in slot 3, 2 in slot 4**.
Main **+** on **1+** · series link **1− → 2+** · main **−** off **2−** to the shunt.
**Magnum BTS** on **1−**, **MC-TS-B** on **2−**. Positives lower-left,
negatives upper-right. **Slots 1 and 2 are empty.**

> ⚠️ **The posts are live no matter which switches are off.** Insulated tools,
> rings and watch off, one connection at a time, insulating each end as it comes
> free. **Negative first to disconnect, positive first to reconnect.**

---

## What is left

- [ ] **1 · Equalize string A.** ⭐ The job that decides whether string A carries the
      trip. A shore-power day — 8 hours plus a full charge either side
- [ ] **2 · Switch the MPPT load output off.** Two taps. Nothing is connected to it,
      and it books ~3 Ah/day of consumption that never happened
- [ ] **3 · Confirm the Duo Charge is on program #6 (AGM).** It has been running a
      lead-acid profile into an AGM start battery
- [ ] **4 · Where does the Emergency Cross Connect bridge?** Two voltage readings.
      ⭐ **Needed before the conversion is ordered, not after**
- [ ] **5 · Is the six-way block's 6 AWG feed protected for its gauge?** Look for a
      fuse or breaker at the ANL load stud end
- [ ] **6 · Vertical clearance where the MultiPlus mounts** — it needs ~16 in
- [ ] **7 · How far the hull rises between 10 and 14 in of compartment depth**
- [ ] **8 · Trace the 0.3 A residual draw.** Clamp the Magnum's `CHG` 2 AWG,
      everything off

*Not a boat job: return the two unused 285-series breakers.*

---

## 1 · Equalize string A — the big one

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

**Why one cycle, Lifeline's stricter test, and the two meanings of "110 Ah":**
[Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan)
Steps 5 and 6 · [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §5.4.

---

## 2 · Switch the MPPT load output off

**Nothing is connected to the load terminals**, but the controller reports **0.1 A /
1 W** on them, which books about **40 Wh — 3 Ah — a day** of consumption that never
happened. It is sensor offset; a solar charger cannot measure battery consumption at
all, only what leaves its own load output.

**Turn it off** so the history stops accumulating a phantom that competes with the
real 0.3 A residual in item 8.
[DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §6.3.

---

## 3 · Duo Charge — program #6

It has been running a lead-acid profile into an AGM start battery. **Check it reads
program 6**, and set it if not. ⚠️ The startup LED could not be read with confidence on
31 July, and **programming it may require uninstalling the unit and its neighbours** —
so if it fights, leave it: the Duo Charge comes out at the conversion and the Orion XS
replaces it.

---

## 4 · The Emergency Cross Connect — two readings

⭐ **This gates the conversion order.** The question is whether an emergency start path
already exists, or whether the conversion removes one and replaces it with nothing.

**Where it bridges decides it:**

| Bridges | Means |
|---|---|
| **Battery side** | ✅ It works, and it is **preferred over a jump pack** — its state is visible and it needs no upkeep |
| **Switch-output side** | ❌ It cannot crank under lithium |

Two-reading voltage test in
[DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy)
§5. The **DC Parallel Panel** is still untraced, and one option in that decision is
this switch under another name.

---

## 5 · The six-way block's feed

**It is 6 AWG**, which is generous for the ~43 A the block can draw. **The question is
what protects it.** The block's glass fuses protect what is downstream of the block;
the feed cable between the **ANL load stud** and the block is a separate conductor, and
the only device upstream of it is the **ANL 200 A** — sized for 2/0.

- [ ] Look for an inline fuse or breaker at the stud end

If there is none, the fix is a fuse at the stud sized for 6 AWG, **cheap to do while
the ANL comes out at the conversion.** It does not go away when the block empties: the
WS500 still needs powering and sensing from somewhere.
[DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §5.

---

## 6 · Vertical clearance for the MultiPlus

**The MultiPlus is 15.98 in tall against the MS2012's 13.75** — about **2¼ in** more
vertical run, while giving back 2.81 in of width and 4.06 in of depth.

- [ ] **Put a cardboard template up** before the unit is unboxed
- [ ] Clear height available: ______ in
- [ ] Where the extra 2.23 in comes from: ______________

The obstacles were assessed 1 August and most are soft — the shelf is removable, vents
can be added, the mounting surface is continuous fiberglass.
[DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy)
§6.

---

## 7 · The compartment — one measurement still open

Measured 30 August: **fabricated floor 28 × 10 in** with 10 in of height above it,
**access opening 28 × 14 in**, and **28 in of width — the one hard dimension.**
Fabrication cannot buy width.

| Depth into compartment | 8 in | 10 in | 12 in | 14 in |
|---|---|---|---|---|
| Clear height | 10 in | 10 in | 9 in | 8.5 in |

⚠️ **What is still needed is clear height above a *level* plane.** A battery needs one
flat floor across its whole depth, so what matters is the height above a single plane
spanning 0 to its depth — not the clearance at each station. If the hull rises past
10 in, a floor extended to 12 in has to be built up to meet it, and **that raised plane
loses height everywhere.**

- [ ] **How far does the hull rise between 10 and 14 in of depth?** ______ in

> **The 10 in of depth is the shelf, not the boat.** The fabricated floor and the
> wooden cross-beam restraint are both removable and can be re-made for whatever bank
> is chosen.

Feeds [Battery Comparison](https://github.com/hishma/svpacificloon/wiki/Battery-Comparison)
and the platform build in
[DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy)
§6.

---

## 8 · The 0.3 A residual

7.2 Ah/day, source unknown. **Leading suspect is the MS2012 and ME-RC pair.**

- [ ] **Clamp the Magnum's `CHG` 2 AWG**, everything off. Reading: ______ A

⚠️ **That is a *house-side* load.** If it is the answer, the **start battery still
needs its own reading** — what matters for the solar gap is what loads the start
battery, not the house bank.

---

## Deferred

| | |
|---|---|
| **Mounting the 50 W panel** | No time. Its controller and breaker are wired and waiting, so nothing is blocked. Costs ~5 Ah/day of solar the boat is not relying on |
| **MC-612 `b1` battery temperature** | ⛔ Not readable as mounted — `b1` lives in the long display, which needs a magnet on the reed switch, and the unit cannot be reached. **Read it on the bench at the WS500 relocation.** The #14 → #15 move stands on the connection itself, not on a reading |

---

## Reference — while you are in there

**The six-way fuse block, as wired.** Fed from the **stud side of the ANL 200 A**, so
everything on it measures the ANL load stud rather than the battery post, and reads
high by the ANL and cable drop whenever the bank is charging.

| Pos | Fuse | Goes to |
|---|---|---|
| 1 | 1 A | Xantrex battery monitor *(blue)* |
| 2 | 1 A | Xantrex battery monitor *(red)* |
| 3 | — | empty |
| **4** | **1 A** | **MC-612 #2 — positive sense** |
| **5** | **10 A** | **MC-612 #5 — power** |
| 6 | 30 A | Digital Duo Charge, input |

⚠️ **Do not move the block's feed to the battery side of the ANL** — that is the main
battery fuse, and the block belongs downstream of it.

**MPPT targets for a 220 Ah bank** — the controller has no capacity setting, so
capacity enters *only* through tail current. 440 would put that at 2.2 A instead
of 1.1.

| | Target |
|---|---|
| Absorption | **14.4 V** |
| Absorption time | **Fixed, 4 hours** |
| Tail current | **1.1 A** |
| Float | 13.2–13.4 V |
| Temperature compensation | **On**, via Smart Battery Sense |

**ME-RC** — live whether or not shore power is on. Knob is turn-to-choose,
**press-to-save**. `04 Battery Type` = **`AGM 1`** *(`AGM 2` and `GEL` disable
equalization)*. `05 Charge Rate` = **80%**.

---

## Done

| | |
|---|---|
| **26 August** | Last charge on the assembled bank. String B takes 3–9% of charge current, falling as voltage rises |
| **30 August** | **The split.** Batteries 3 and 4 out, 1 and 2 moved into their slots, labels unchanged so every reading since 30 July still reconciles. Compartment measured |
| **31 August** | Solar part-installed — both controllers, both breakers, the 95 W panel working. MC-TS-B lead moved #14 → #15. Fuse block mapped. ME-RC set. Magnum `BTS` read at 17 °C |
| **1 September** | **Batteries 3 and 4 read isolated — both scrap.** Position 3 **internally shorted** (5.87 V, below the bottom of the SOC table). Position 4 **dried out** (6.54 V bare, above the 6.42–6.45 V ceiling an AGM can hold). Neither is conditionable |

> ⭐ **Read position 4 as a warning for item 1.** It is what uncontrolled gassing does
> to an AGM. Equalization is deliberate gassing — **the 8-hour window and the
> 130 °F / 55 °C hard stop are limits, not targets.**

Full records in
[Diagnostic Sessions](https://github.com/hishma/svpacificloon/wiki/Diagnostic-Sessions).
