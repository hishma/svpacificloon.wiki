Actions only, in the order they happen. Reasoning lives in
[Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan),
which stays authoritative.

**The bank as wired:** main + on **1+** · red **1+ → 3+** · yellow **2− → 4−** ·
main − off **4−** to the shunt. Series links **1− → 2+** and **3− → 4+**.
Positives lower-left, negatives upper-right.

> ⚠️ **The posts are live no matter which switches are off.** Insulated tools,
> rings and watch off, one connection at a time, insulating each end as it comes
> free. **Negative first to disconnect, positive first to reconnect.**

---

## Part 1 — before you leave today

*About five minutes.*

- [ ] **Xantrex amp-hours — write the number down.**
- [ ] **Shore power off.**
- [ ] **Fridge on, cabin lights on**, anything else that draws.

Six hours of fridge on a 440 Ah bank is about 25 Ah. **You are sagging the bank,
not depleting it** — the Magnum decides bulk-versus-float from the voltage at the
instant it connects, so the bank only has to be low at that moment.

## Part 2 — this evening

*Ten minutes of actual attention, around the solar work.*

⚠️ **Have the clamp out and zeroed before you connect shore power.** Bulk lasted
about five minutes on 2 August. That is the window.

- [ ] **Read the posts with the DMM** — **not the ME-RC**, which reads **+0.13 V
      high at rest** and will tell you you are above the threshold when you are
      not. Need **below 12.5 V**.
- [ ] **Xantrex amp-hours again.** Against this noon's figure: **up = consumed,
      down = remaining.** A clean discharge with no charge cycle muddying it —
      this settles the convention outright. *Fourth attempt.*
- [ ] **Connect shore power with the loads still running.** Keeping them on holds
      the voltage down at the moment the Magnum decides.
- [ ] **Confirm `Bulk`, not `Float`.** If it floats, the session yields nothing —
      add load, wait, pull the plug and retry.

### Clamp readings — one cable at a time

**Move the clamp between them.** A jaw around both of a string's cables reads near
zero and looks like an answer.

| | Cable | Amps |
|---|---|---|
| String B | red **1+ → 3+** | |
| String A | yellow **2− → 4−** | |
| Total | yellow at the shunt | |
| Total | Xantrex, same moment | |

**Check B + A = total.** If it doesn't, one reading is wrong — redo them.

*If you miss bulk and it is already in absorption, take them anyway.* Current
tapers from about 27 A, and it is the **division** between strings you are after,
not the peak.

### Then go do the solar work

- [ ] **Glance at the Xantrex four times.**

| Into absorption | 30 min | 1 h | 2 h | 2 h 50 m |
|---|---|---|---|---|
| Xantrex amps | | | | |

- [ ] **Let it run through to `Float` or `Full Charge`.**
- [ ] ⚠️ **Leave shore power connected when you go.** The bank stays full, and a
      full bank is the only precondition the split needs.

> **Do not split tonight.** Absorption ends about three hours after you connect,
> which puts 66 lb batteries at bedtime.

## Part 3 — the split

*Next visit. About an hour.*

### Before touching anything

- [ ] **Shore power off. Charger off. Inverter off. House switch off. Duo Charge
      ON/OFF spade pulled.**
- [ ] **Solar breakers off**, if solar is energised by then.
- [ ] **Read all four batteries and both string totals. This is string B Day 0,
      fully charged** — the reading the whole self-discharge test is scored
      against.
- [ ] **Photograph** every cable and termination.
- [ ] **Tape the numbers 1–4 onto the batteries.** ⚠️ **The labels follow the
      batteries, not the slots** — every reading since 30 July is indexed by
      position, and the record stops reconciling if they diverge.

### Disconnect — negative first

- [ ] Yellow **main negative** off **4−**
- [ ] Yellow **2− → 4−**
- [ ] Red **1+ → 3+**
- [ ] Red **main positive** off **1+**
- [ ] Remove string B's series link **3− → 4+**
- [ ] **Lift out batteries 3 and 4**, singly — 66 lb each. Tape all four
      terminals. Store secured, and reachable for a two-minute reading every day
      or two.

### While the terminals are exposed — the only convenient moment

- [ ] **Where is the MC-TS-B mounted?** If it is on battery 3 or 4 it has to move
      to string A.
- [ ] **The two thin signal wires** — grey near battery 2, white near battery 4.
      Anything on a string B post needs a new home.
- [ ] **Are the interconnects matched in length?**
- [ ] ⭐ **Where does the positive battery sense terminate** — house bank post, or
      alternator output? **If the alternator, the bank has been charging low by
      the drop between them, silently.** Also on the panels-off list in
      [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §10 —
      whichever access reaches it first.

### Rebuild — positive first

- [ ] **Slide batteries 1 and 2 into slots 3 and 4** — same order, same
      orientation.
- [ ] Red **main positive → 1+**
- [ ] Confirm series link A is on **1− → 2+**
- [ ] Yellow **main negative → 2−**
- [ ] ⚠️ **Chock the void.** The batteries were holding each other in place.
- [ ] **`05 Charge Rate` → 80%.** *(100 A into 220 Ah is C/2.2.)* Confirm
      **`04 Battery Type` is `AGM 1`.** Duo Charge spade back in.
- [ ] **House switch on.** Confirm the Xantrex reads the bank.

---

## After the split — two minutes a visit

**Read positions 3 and 4 every day or two.** That is the whole self-discharge
test.

| | Means |
|---|---|
| **Holds steady** | **Sulfated.** Conditioning may recover it |
| **Drops measurably** | **Internally shorted. Scrap** — no voltage will fix it |

A healthy Lifeline AGM in isolation loses a few percent per **month**, so anything
falling over days has an internal short.

⚠️ **Do not leave position 3 sitting near 6.0 V for weeks** — that deepens
sulfation. A week for diagnosis is fine.

| Date & time | Condition | Pos 1 | Pos 2 | A total | Pos 3 | Pos 4 | B total |
|---|---|---|---|---|---|---|---|
| | **B Day 0, charged** | | | | | | |
| | B Day 1 | | | | | | |
| | B Day 2 | | | | | | |
| | B Day 3 | | | | | | |
| | B Day 5 | | | | | | |
| | B Day 7 | | | | | | |

---

## When you commission the MPPTs

**Set them for a 220 Ah bank, not 440.**

| | |
|---|---|
| Absorption | **14.4 V** |
| Absorption time | **Fixed, 2–3 hours** |
| Tail current | **1.1 A** |
| Float | 13.2–13.4 V |
| Temperature compensation | **On**, via Smart Battery Sense |

⚠️ **Do not use adaptive absorption.** It derives duration from morning voltage
and can collapse to about an hour — the same early-termination failure that killed
this bank, arriving by a third route.

**The MPPTs are the only charge source on this boat that can terminate on tail
current.** That is the whole reason they matter.

---

## Later — not this week

**Conditioning charge on string A, then a capacity test.** One 8-hour cycle at
15.58 V, then **test** — do not run cycles back-to-back on voltage alone. Hard
stop **130 °F / 55 °C**.

Full procedure, and the Lifeline reply it is built from, in
[Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan)
Steps 5 and 6.
