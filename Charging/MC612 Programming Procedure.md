Field card — designed to be read on a phone at the boat.
Companion to [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §6.2. The regulator is the **Balmar MC-612**.

---

## Before you start

**Bring:**

- [ ] Balmar magnetic programming screwdriver (magnet is in the **handle end**, not the blade)
- [ ] Phone, for filming the display
- [ ] Torch — the reed switch is marked by a **RED dot** on the epoxy potting, upper left of the board
- [ ] This card, and the record sheet at the bottom
- [ ] Multimeter, if verifying voltages afterwards

**The regulator must be powered and awake to program.** Ignition ON; if the brown
ignition wire runs through an oil pressure switch, the **engine must be running**.

**If you unbolt it first** — which you'll want to do anyway for the solar controller
relocation — leave the harness connected and drape it somewhere you can sit comfortably
with clear access to the potting. Do not let the blue field wire touch anything while
the engine runs.

**Two reed-switch actions, and the difference matters:**

| Action | Meaning |
|---|---|
| **Touch–release** | Brief tap of the magnet, then lift immediately |
| **Hold** | Magnet stays on the potting until the target value appears |

**Your feedback signal:** an LED dot appears between the **2nd and 3rd digits** when the
switch is actually coupling. If you don't see it, the magnet isn't engaging — reposition
before concluding anything is broken.

**Film the display.** The sequences scroll faster than they read, and reviewing footage
afterwards beats trying to catch it live.

---

## Phase 1 — Read current settings (do this first, change nothing)

**1.1 Watch the startup sequence.** Power up and note the short display:

- `bal` → `612` → **`P0x`** → **program code** → `S0` → `bu` → `cu`

Record the program number and code. Expected `P04` / `AGL` if it's on absorbent glass mat (AGM).

| Code | Program |
|---|---|
| P01 / UFP | Universal Factory |
| **P02 / FDC** | **Deep Cycle Flooded** ← target for the shortcut |
| P03 / bEL | Gel |
| **P04 / AGL** | **AGM** ← expected current setting |
| P05 / OPS | Optima |
| P06 / FSB | Standard Flooded |
| P07 / HAL | Halogen |

**1.2 Long display — one short touch–release** of the magnet next to the LED display.

Record these as they scroll:

- `R#.#` software revision
- `b1` battery temp in **°C** — *if this shows nothing or you see `E11`, the MC-TS-B is not installed or not found*
- `SLP` compensation slope
- `AL1` / `AL2` alternator temps
- `AP` Amp Manager — **100 means off**; anything lower is de-tuning the alternator
- `FE` field output percentage
- `Hr` total regulator hours
- `Fba` / `Ffl` field thresholds — factory 75–77%
- any `E__` advisory codes

**1.3 Note `cu` on the short display** while charging — that is the *calculated target
voltage* for the current stage, which tells you what it's actually aiming at without
entering programming mode.

⚠️ **Don't try to read `Au`/`Bu`/`Fu` by entering advanced mode.** Activating a code
shows its current value but also arms it for change; releasing at the wrong moment
writes a new one. Read via `cu` instead.

---

## Phase 2 — Choose your path

**Path A — preset swap (recommended for this bank).** Basic programming only. Short,
forgiving sequence. Gets absorption from 14.18 V to 14.40 V.

**Path B — advanced programming.** Full control. Longer, less forgiving. Worth it only
for a new AGM bank meant to last, not for one being replaced within a year.

---

## Path A — switch PRG-4 → PRG-2

**A.1** Confirm the display is illuminated and the regulator is awake.

**A.2** Place the magnet on the RED dot. **Hold.**

**A.3** Display shows `PRO` — you are in basic programming. **Keep holding.**

**A.4** The display now scrolls through program choices. **Release the moment `P02`
appears.**

**A.5** Display returns to `PRO`.

**A.6** Make no further adjustment. Display will show `SAU`, save, and the regulator
restarts.

**A.7 Verify:** the short display should now read `P02` / `FDC`.

**If you overshoot** — and you probably will the first time — this is not a problem:

1. Re-activate and hold until the display begins scrolling upward
2. Release, and wait for `PRO`
3. Re-activate and hold — **the scroll direction is now reversed**
4. Release when `P02` appears

**Resulting values:** bulk 14.60 V · absorption 14.40 V · float 13.35 V · absorption
minimum 36 min.

---

## Path B — advanced programming

**Entry differs from basic in one critical way:** you release as soon as `PRO` appears
rather than holding through it.

**B.1** Ignition on, display illuminated.

**B.2** Magnet on the RED dot, hold. Display shows `PRO`.

**B.3** **Release immediately.**

**B.4** Display shows `PRA` — advanced mode.

**B.5** The display now cycles through the advanced codes. You get **three passes** to
make adjustments before it exits.

**B.6** When your target code appears: **activate and hold.** The current value shows,
then values begin to scroll. **Release at your target.**

**B.7** To reverse direction: release, wait for the code to come round again, re-activate.

### Changes to make, in priority order

| # | Code | Set to | Range | Why |
|---|---|---|---|---|
| 1 | `Au` | **14.4 V** | 13.5–14.8 | Absorption — the single biggest win |
| 2 | `Bu` | **14.4 V** | 14.1–14.8 | No reason to charge lower during the tail |
| 3 | `Fba` | **40–50%** | 16–96%, 2% steps | Lower = longer calculated absorption |
| 4 | `A1c` | **2.0–3.0 hr** | 12 min–6 hr | Floor under the tail |
| 5 | `CL` | verify ≥15.0 V | 14.1–15.9 | Must not clip cold-weather compensation |
| 6 | `AP` | **100** unless belt-limited | 0–100% | Confirm not de-tuning the alternator |

**Leave alone:** `Fu` (13.38 V is already correct for Lifeline), `DLc`, `AL1`.

**`Eu` / `E1c` (equalization) — corrected.** An earlier version of this card said
"never engage on AGM." **That is wrong for Lifeline.** Their technical note *"Can
I equalize AGM batteries?"* recommends **15.5–16.3 V for 6–8 hours** on their
hand-built AGMs. See §5.4 of the charging document.

⚠️ **But do not equalize this bank in its present state** — string B is badly
imbalanced (6.06 / 6.81 V) and 15.5 V across the bank would drive position 4 above
8 V. **Split the strings first, then equalize each separately.**

⚠️ **If converting to lithium later, these values invert** — see §12.2. Absorption drops
to 14.2 V, `A1c` goes to its 12-minute minimum, `Fba` goes *up*, and temperature
compensation must be disabled entirely.

---

## Phase 3 — Verify

- [ ] Short display shows the expected program number and code
- [ ] Run the engine to charging and watch `cu` — it should show the new target
- [ ] Confirm with a meter **at the battery posts** during absorption
- [ ] Note the gap between `bu` (regulator's reading) and the meter — that is the
      regulator's own calibration offset, separate from the Magnum's
- [ ] Watch `FE` fall through absorption; confirm it doesn't drop to float early

---

## Terminal map

From the MC-612 manual (2005–2009 revision). The legend printed on the case carries
the same names.

| # | Name | Wire | Notes |
|---|---|---|---|
| 1 | Magnetic Reed Switch | — | Where the programming magnet goes |
| 2 | Positive Sense Wire | RED, **1 A** fuse | Female quick-connect fitted at the factory. **On this boat the fuse is in the Blue Sea block**, not Balmar's inline holder |
| 3 | Ground *(independent)* | BLACK | To the alternator ground |
| 4 | Ground | BLACK | **Ford-style plug** |
| 5 | Power | RED, **10 A** fuse | **Ford-style plug.** Balmar expects it at the same point as #2 |
| 6 | Ignition / Switch | BROWN | **Ford-style plug** |
| 7 | Field | BLUE | **Ford-style plug** |
| 8 | Numeric display | — | |
| 9 | Stator In | WHITE | |
| 10 | Tach Out | — | |
| 11 / 12 | Data RX / TX | — | Not used |
| 13 | Alternator Temp | MC-TS-A | |
| 14 | Battery #2 Temp | MC-TS-B | **Over-temp shutdown only.** Balmar's intended use is the *starting* battery |
| 15 | Battery #1 Temp | MC-TS-B | **Over-temp shutdown *and* compensation.** Balmar recommends it for the *house* bank |
| 16 | Aux. 1 Out | — | Grounds at full output, Small Engine Mode, Equalize |
| 17 | Dash Lamp | — | Grounds on low/high system voltage, high alternator or battery temperature |

**Terminals 4–7 arrive as one factory-fitted Ford-style plug.** A single connector
carrying those four colours is correct, not a bodge.

**Drawn as found** in detail B of
[DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §5.5 — which
terminals are occupied, and what feeds #2 and #5.

**Sensor placement:** the lug goes on a **negative** post, and with more than one
battery in the bank, *"the negative terminal CLOSEST TO THE CENTER of the battery
bank."*

---

## While it's out — relocation notes *(optional)*

> **Optional, and probably not worth doing.** The MC-612 is to be **replaced, not
> relocated** — the WS500 takes over at the winter battery conversion, so anything
> invested in remounting this unit is written off within months. Kept because the
> notes still apply if it does come down for another reason.

Since the unit would be off anyway, and the SmartSolar controllers are going in the
same area:

- [ ] Choose a mounting position where the **RED dot is reachable** without removing the
      unit again
- [ ] Keep it away from inverters and RF sources; ensure airflow around the heat sink
- [ ] Harness is 54 in; beyond ~8 ft, upsize the wire
- [x] **Where the positive battery sense wire terminates** → **the common positive
      stud.** #2 runs to position 4 of the Blue Sea fuse block (1 A); #5 to position 5
      (10 A); the block is fed from the **stud side of the ANL 200 A**. Both locations
      are permitted by Balmar, but the house post reads truer — §5.5
- [ ] **Check the MC-TS-B**, if one exists: terminal **#15** for temperature
      compensation, not #14. **#15 gives up nothing** — it keeps #14's over-temp
      shutdown and adds compensation
- [ ] Confirm Small Engine Mode is not toggled on
- [ ] Photograph the installation and every wire termination before disturbing anything

---

## Record sheet

Fill this in during Phase 1 and again after Phase 3, and keep it with the boat
documentation. If the regulator is ever replaced, this is what tells you how it was set.

| Parameter | Before | After |
|---|---|---|
| Program (`P0x` / code) | | |
| Software rev `R#.#` | | |
| Battery temp `b1` | | |
| `AP` Amp Manager | | |
| `Fba` | | |
| `Ffl` | | |
| `Hr` hours | | |
| `cu` target during absorption | | |
| Meter at posts during absorption | | |
| `bu` reading at same moment | | |
| Advisory codes seen | | |
| Sense wire terminates at | **Positive stud, via fuse block pos. 4** | |
| MC-TS-B terminal (#14 / #15 / absent) | | |
| Date | | |
