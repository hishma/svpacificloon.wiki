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
      trip. **Four consecutive days** — a shore-power day of 8 hours plus a full charge
      either side, then a rest, then the capacity test that scores it
- [ ] **2 · Switch the MPPT load output off.** Two taps. Nothing is connected to it,
      and it books ~3 Ah/day of consumption that never happened
- [ ] **3 · Confirm the Duo Charge is on program #6 (AGM).** It has been running a
      lead-acid profile into an AGM start battery
- [ ] **4 · Where does the Emergency Cross Connect bridge?** Two voltage readings.
      ⭐ **Needed before the conversion is ordered, not after**
- [ ] **5 · Is the six-way block's 6 AWG feed protected for its gauge?** Look for a
      fuse or breaker at the ANL load stud end
- [ ] **6 · Vertical clearance where the MultiPlus mounts** — it needs ~16 in
- [ ] **7 · Trace the 0.3 A residual draw.** Clamp the Magnum's `CHG` 2 AWG,
      everything off

*Not a boat job: return the two unused 285-series breakers.*

---

## 1 · Equalize string A — the big one

**String A's settled figure is 12.72 V.** Rested 44 hours with the solar off since 31
August and nothing else charging, it reads **~87% SOC** where full is 12.85–12.9 —
**roughly 18–20 Ah locked as sulfate**. Mildly sulfated, matched at a 0.09 V split for
the fifth consecutive reading, and **worth conditioning.**

| | Pos 1 | Pos 2 | String A |
|---|---|---|---|
| 31 July, paralleled | 6.39 | 6.29 | 12.68 |
| 1 September, alone, 18 h | 6.43 | 6.33 | 12.77 |
| **2 September, alone, settled** | **6.40** | **6.31** | **12.72** |

> **Score against the 2 September row, not the 1st's.** 12.77 V was taken at 18 hours
> and reads high; 12.72 V is the settled figure at the same rest length the after-test
> uses. Session 9.

**Position 1 is at its full-charge ceiling; position 2 reads ~77%** — and in series
**position 2 sets what the string delivers.** That gap is what equalization is for.

### Four consecutive days

| Day | | Aboard |
|---|---|---|
| **1** | Full charge, then 8 hours conditioning. Shore power overnight | **~12 h** |
| **2** | Charger off in the morning. The rest runs | 5 min |
| **3** | Rested readings. Recharge. Start the capacity test | Twice |
| **4** | Discharge ends, recharge immediately | On and off |

**A fifth day is in play** if the day 1 charge hits the 180-minute absorption ceiling
still above 1.1 A — see *Fill it* below.

### Bring aboard

- [ ] **DC clamp meter, with a zero function.** The full-charge step cannot be done
      without it, and it gates everything after. **Check its low-end specification** —
      many are ±(2% + 0.5 A), which is half the reading at 1.1 A
- [ ] **Infrared thermometer.** The BTS is on battery 1 only; the abort criterion
      compares battery 1 against battery 2
- [ ] **A DC voltmeter** for the terminals, independent of both panels

### Before starting

- [ ] **Shore power from the evening before.** The conditioning charge starts from
      full, and an overnight does the bulk of it. **This is what keeps the run to four
      days**
- [ ] **Confirm ME-RC `04 Battery Type` = `AGM 1`.** `AGM 2` and `GEL` disable
      equalization entirely, by setting equalize voltage equal to absorption
- [ ] **Read the Xantrex's programmed parameters** — charged voltage, tail current,
      charged-detection time. **Not needed to condition; required before the capacity
      test.** It has rebased itself twice, once during a rest with nothing connected
- [ ] **House switch OFF.** 15.5 V is above normal system voltage and can damage
      electronics. This isolates the loads while the charger still reaches the bank
- [ ] **Open the compartment up.** AGMs gas at this voltage and run hotter than a
      normal charge, and this space is closed and below the waterline
- [ ] **Solar breaker off** — confirm it. It charges regardless of switch position

*String B being out of the boat is what makes this possible; 15.5 V could not go
across the assembled bank.*

### Baseline, before anything is charging

- [ ] **Temperature three ways:** ME-RC `TECH → 01 Temperatures → BTS` ______ °C ·
      **IR on battery 1** ______ °C · **IR on battery 2** ______ °C
- [ ] **Terminals:** pos 1 ______ · pos 2 ______ · pair ______
- [ ] **Xantrex:** ______ V · ______ A · ______ Ah

> **The IR readings are the ones the abort criterion needs.** The BTS is on battery 1
> alone, so the panel cannot tell you that *one battery is heating faster than the
> other* — Concorde's first abort condition.

### Fill it, and prove it is full

**The conductor is `HN-1`** — the 2/0 main negative, from **battery 2's negative post
(`2−`, slot 4) to the bank side of the *house* shunt**. `HN-1` is the only
current-carrying conductor on that post, so every amp entering or leaving the bank
traverses it. It is also the conductor the Xantrex's shunt reads, so clamp and monitor
measure the same thing at the same point.

| Telling the two shunts apart | |
|---|---|
| **House shunt** — the Xantrex's | `HN-1` into it is **2/0**. Brass block, bank side and load side marked |
| Start battery shunt — the Ample Power's | `SN-1` into it is **4 AWG** |

**Gauge is the tell**, because neither shunt has readable rating markings. **Clamp
anywhere along `HN-1`; not `HN-2`**, the load-side run to the negative bus — the MPPT
negatives land on the load side, so that segment can carry solar current that never
reached the battery.

> **Not the Magnum's `CHG` cable at the ANL load stud.** That gives charger *output*,
> which is larger than what the bank accepts by whatever the residual and the Duo
> Charge are taking. Lifeline's 0.5% is the current **the battery accepts** — net at
> the bank is that number.

- [ ] **Zero the clamp against the residual, before you need it.** DC-zero with the
      jaws shut and away from the cable, then clamp `HN-1` with the charger off. It
      should read **0.3 A flowing out** — confirmed on a settled boat, Session 6.
      Reads ______ A · discharge direction is jaw arrow ____________

> **This is the calibration that matters.** You are asking the clamp for 1.1 A on a
> cable that carried ~58 A in bulk an hour earlier — the bottom of its range. The
> residual gives you a known value at the right scale to check it against, and settles
> which way the jaw arrow means *into* the bank. **If it reads 0.0 or 1.5, you have
> learned that before it mattered.**

**Every reading, the same seven moves.** No need to watch it continuously — these are
spot readings, taken more often as it closes on 1.1 A.

1. Meter on, **DC amps** (`A⎓`), not AC
2. **Jaws closed, away from every cable**
3. Press **ZERO** *(may be `REL`, `Δ`, or `DC ZERO`)* — display goes to 0.0
4. **Then** clamp `HN-1`, one conductor only, jaws fully shut
5. Let it settle two or three seconds
6. Press **HOLD**, read the frozen number, write it down
7. Release hold, open the jaws

> **Data hold, not peak or MAX hold** — peak catches transients rather than the settled
> acceptance current. **You cannot zero while hold is active**, so zeroing always comes
> first. And **re-zero every time, not once at the start**: a DC clamp drifts with
> temperature and elapsed time, and across a twelve-hour day that drift is the size of
> the number being chased.

- [ ] **Run a normal charge. Clamp `HN-1`. Wait for it below 1.1 A.**
      Record: 30 min ______ · 1 h ______ · 2 h ______ · 2 h 50 m ______

**The residual keeps drawing throughout**, so at a true 1.1 A of acceptance the
charger is delivering about 1.4 A. **Net at the bank is the number to score against.**

> ⚠️ **Do not judge this from a display.** The ME-RC's `Full Charge` was caught
> reporting done before the battery was (Session 3), and the Xantrex flashed
> `Battery full` at **4.2 A** against a 2.2 A criterion (Session 7). **1.1 A is the
> criterion** for a 220 Ah string — Concorde's answer #7 — and the clamp is the only
> honest way to see it.

**If absorption runs its 180-minute ceiling still above 1.1 A, the recharge is
unfinished.** Let it fall to float and run a second cycle. **This is the five-day
case.** Do not condition on an unfinished recharge.

### On the Magnum

1. [ ] Wait until the display reads **`Float`** or **`Full Charge`** — the hold is
       only accepted from those states
2. [ ] **Hold `ON/OFF CHARGER` about 5 seconds** until it reads `Equalizing`
3. [ ] **Measure the voltage at the posts** once it settles: ______ V
4. [ ] It runs **4 hours**, then returns to float on its own
5. [ ] **Re-trigger once** — the target is **8 hours** total
6. [ ] **Check hourly:** batt 1 ______ °C · batt 2 ______ °C · ______ A
7. [ ] **Let it cool, then leave it on shore power overnight.** That float period is
       the normal full charge Concorde specify on the far side

### The target — a check, not a setting

**Read it off battery temperature** — Technical Manual §5.5. Per 6 V battery, halve it.

| Battery temp | String A | Per battery |
|---|---|---|
| 60 °F / 15.6 °C | 15.73 V | 7.87 V |
| **70 °F / 21 °C** | **15.58 V** | **7.79 V** |
| 77 °F / 25 °C | 15.48 V | 7.74 V |

> **`AGM 1` carries a fixed 15.5 V equalize — you cannot dial it in.** The BTS should
> compensate it, and measuring at the posts is how you find out whether it did. At
> 21 °C the wanted figure is 15.58 V, so a bare 15.5 V is 0.08 V low and of no
> consequence. **A colder compartment widens the gap — record it rather than
> correcting it.**

⚠️ **Do not use the 15.5–16.3 V band from Lifeline's blog note.** Its 16.3 V is the
30 °F figure and would badly overcharge a compartment at 70 °F.

> ⚠️ **Hard stop 130 °F / 55 °C.** **Abort earlier, without waiting for a number**, on
> any of: heating faster than the other battery · swelling · heavy venting · an
> unusual odour · a temperature that keeps climbing instead of settling. To abort,
> press `ON/OFF CHARGER` to drop out of `Equalizing`.

### Then — did it work?

**One cycle, then test.** Not two or three back to back: a capacity gain justifies
another cycle, a better-looking voltage does not.

1. [ ] **Morning after: charger off, shore power off, solar stays off.** Note the
       time — the 24 hours run from here. Xantrex ______ V ______ Ah
2. [ ] **24 hours later, same time of day:**

| | Before *(2 Sep, settled)* | After |
|---|---|---|
| Position 1 | 6.40 | ______ |
| Position 2 | 6.31 | ______ |
| **String A** | **12.72** | ______ |

3. [ ] **Recharge to full** — clamp `HN-1` below 1.1 A again. The capacity test starts
       from full and temperature-stabilised, or it measures nothing
4. [ ] **Capacity test** — discharge at a known steady load, counting amp-hours, until
       string A reaches 50% *(≈12.1 V under light load)*.
       Start ______ Ah · load ______ A · clamp × elapsed ______ Ah · Xantrex delta ______ Ah
5. [ ] **Recharge immediately.** Do not leave it at 50%

> ⚠️ **Count the test with the clamp and a clock as well as the Xantrex.** It rebased
> mid-charge at 4.2 A (Session 7) and again during a rest with no charge source
> connected, finishing ~9 Ah out in the wrong direction (Session 9).

| Result | Means |
|---|---|
| **≥ ~176 Ah delivered** *(80%)* | **Recovered.** Good for a season or two |
| 110–176 Ah | Partial — a measured **capacity** gain justifies one more cycle |
| **< ~110 Ah** *(50%)* | Sulfation too hard to reverse. **The conversion moves up the calendar** |

> ⚠️ **Scored against 220 Ah, not 110.** Two 220 Ah 6 V batteries in series make a
> 220 Ah 12 V string — series doubles voltage and leaves capacity alone. The 110 Ah
> is the *usable* half at 50% depth of discharge.

**If you abort:** stop the equalize, restore a normal charge, let it complete. A
partial conditioning charge is not harmful — it is simply not one, and the capacity
test would be scoring nothing. **Record what stopped it and at what hour.**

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
real 0.3 A residual in item 7.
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

## 7 · The 0.3 A residual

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

**The compartment**, measured 30 August. **28 in of width is the one hard
dimension** — fabrication cannot buy width. The floor and the cross-beam restraint are
both removable and can be re-made.

| Depth into compartment | 8 in | 10 in | 12 in | 14 in |
|---|---|---|---|---|
| Clear height | 10 in | 10 in | 9 in | 8.5 in |

*It no longer gates anything. Side-mounted, each LFP Smart 200 Ah is **5.98 in high**
and two need **25.3 in** of the 28 — slack in every direction. The height question
mattered only while the taller Lynx NG build was live.*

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
