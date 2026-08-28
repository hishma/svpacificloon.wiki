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

## Parts 1 and 2 — ✅ done 26 August 2026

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
- [ ] **Check all four labels are on and legible** — they were taped on before
      this. ⚠️ **The labels follow the batteries, not the slots.** Batteries 1 and 2
      move into slots 3 and 4 later in this list, and **their labels go with them** —
      every reading since 30 July is indexed by position, and the record stops
      reconciling the moment a label is re-applied to match a slot.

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
- [ ] **Glance at the interconnects.** Compare **like with like** — the two
      paralleling cables against each other, and the two series links against each
      other. They are meant to be different lengths from one another. *Photograph
      already excludes gross mismatch; this is the free direct look.*
- [ ] ⭐ **Where does the positive battery sense terminate?** **The split gives you
      the clean test:** with the main positive off **1+**, look at what else is on
      that post.
      - **A small red wire from the MC-612 voltage regulator, ringed onto that post
        beside the main cable → correct.** The regulator is measuring the battery.
        ⚠️ **Confirm it runs back toward the regulator** — there are other thin
        wires in this compartment (grey near battery 2, white near battery 4), so
        small-and-red is not enough on its own.
      - **No regulator wire on the post → it is sensing at the alternator output**, and
        **the bank has been charging low by the entire drop between the two** —
        cable, fuse, terminals, switch. Silently, and on top of the 14.18 V
        absorption setting.

      **If it is wrong, moving one ring terminal fixes it.** Record the answer on the
      [MC612 Programming Procedure](https://github.com/hishma/svpacificloon/wiki/MC612-Programming-Procedure)
      record sheet. Also reachable from the regulator end — trace the small wire out
      of the MC-612 harness — so take whichever access comes first.
      [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §5.5.

### ⭐ While the compartment is open — measure it

**This is the only access you get.** Once 1 and 2 slide into slots 3 and 4 the space
is filled again, and **the height profile is the last gate on the battery order** —
see [Battery Comparison](https://github.com/hishma/svpacificloon/wiki/Battery-Comparison).

- [ ] **Clear height at 8, 10, 12 and 14 in of depth.** The floor follows the hull
      curve, so the nominal 10 in is not the binding number.
- [ ] **Width at the floor**, and whether it opens out higher up.
- [ ] **Maximum usable depth** at the floor.
- [ ] ⚠️ **The access opening itself** — length and width of the hole. A battery that
      fits the compartment still has to get through it.
- [ ] **Photograph the empty space with a tape measure in shot.**

| Depth into compartment | 8 in | 10 in | 12 in | 14 in |
|---|---|---|---|---|
| Clear height | | | | |

*Measure with slots 3 and 4 empty, then again at the far end once 1 and 2 have moved
across — that covers both halves without lifting anything twice.*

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
