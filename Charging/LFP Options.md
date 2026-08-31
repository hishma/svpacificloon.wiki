Detailed reasoning behind the lithium decisions. **Extracted from
[DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) on 1 August 2026** to keep the diagnosis document
readable.

**The decisions themselves live elsewhere:**

| | |
|---|---|
| The plan and phasing | [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) |
| Battery options compared and priced | [Battery Comparison](https://github.com/hishma/svpacificloon/wiki/Battery-Comparison) |
| Full project costs | [LFP Conversion Costs](https://github.com/hishma/svpacificloon/wiki/LFP-Conversion-Costs) |

**What is settled:** Option B — 2 × Victron lithium iron phosphate (LFP) Smart 200 Ah with a Smart battery management system (BMS)
12/200 · Wakespeed WS500 regulator · MultiPlus 12/1200/50-16 · Route A, alternator
direct to the bank via the BMS.

**This document holds the working that led there** — the alternatives considered,
the criteria applied, and the reasoning that can be re-checked if a decision needs
revisiting.

> **Section numbering.** **§12.1–12.10 are sections of this page.** Any other §
> reference points to
> [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging), which runs
> §1–§10 — its charge sources are **§6.1 shore, §6.2 alternator, §6.3 solar, §6.4
> start battery**.

---


### Why the alternator connects directly

**The variable is energy per engine-hour** — and it is why this boat does not use the
DC-DC that every RV uses.

| Charge path | 30 minutes of motoring |
|---|---|
| Single 30 A DC-DC | **15 Ah** |
| Alternator direct, ~90 A | **45 Ah** |

An RV drives four hours between stops, so a converter's rate never binds. **A sailboat
motors half an hour into an anchorage, and that window is the whole budget.** A
converter between a 120 A alternator and the bank discards most of the only high-rate
source aboard — and costs more doing it: matching 100 A takes two Orion XS at ~$603,
where the Smart BMS 12/200 passes 100 A for **$212.93**, because it gates rather than
converts.

**But the direct path is exactly what makes load dump dangerous** — high current
flowing when a contactor opens. The RV gets adequacy and safety from one choice. This
boat cannot, because the safe choice is the slow one.

**So the protection comes from topology instead.** The Smart BMS 12/200 signals
nothing: the start battery shares the alternator node by construction, so **the
alternator cannot lose its load**, and the BMS gates what passes to the lithium behind
it. That is why §12.4's pre-disconnect criterion exists, and why every drop-in fails
it.

⚠️ **The limit:** that port is **100 A** and the Mahle sustains 80–95. Inside it,
without much room.

---

### 12.1 If replacing with absorbent glass mat (AGM)

- **All four, together.** Lifeline prohibits mixing new and old within a bank,
  and it voids the new battery's warranty.
- **Correct the settings first** (§6) and **find any bad connection**
  ([Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan)
  Step 1) before the new bank goes in.
- **Verify the 2S2P wiring** while the box is empty — diagonal main takeoffs, equal
  interconnect lengths, clean and correctly torqued terminals (§5.5). This is the one
  moment when that work is easy.
- **Consider ventilation and spacing** for the inner positions while you have
  access.

### 12.2 If converting to LFP — the Epoch C12460A, assessed

> **Where this landed.** **Option B — 2 × Victron LFP Smart 200 Ah with a Smart BMS
> 12/200 — is the recommendation**, with the **Wakespeed WS500** as regulator, not the
> MC-612. The Epoch finished a close second: cheaper, more capacity, and it **does**
> meet the pre-disconnect criterion
> ([Epoch Enquiry](https://github.com/hishma/svpacificloon/wiki/Epoch-Enquiry)), but
> its protection runs through a mandatory Cerbo and a controller area network (CAN) chain rather than hardware.
> **This section is the working, kept so the reasoning can be re-checked** — it is not
> the plan. Comparison in
> [Battery Comparison](https://github.com/hishma/svpacificloon/wiki/Battery-Comparison);
> the WS500-versus-Zeus decision in §12.5.

**Why LFP suits this boat:** the failure documented in §1 and §5 has no
equivalent in lithium. Short engine runs and chronic partial state of charge are
fatal to lead-acid and harmless to LFP — there is no sulfation mechanism and no
absorption tail to complete.

**Manufacturer charge profile (Epoch quick spec):**

| Parameter | Value | Note |
|---|---|---|
| Bulk / absorption | **14.2 V** | Confirmation doc says CV 3.60 V/cell = 14.4 V — query Epoch |
| Absorption end | **15 min max** | Or tail current ≥0.02C ≈ 9 A |
| Float | **13.5 V** | |
| Re-bulk | **13.3 V** | |
| Temperature compensation | **None — 0 mV/°C** | Critical, see below |
| Equalization | **Disabled** | Never engage |
| BMS high cutoff | **14.6 V** | Only 0.4 V above target |
| Max continuous charge | 230 A | 400 A for 5 s |
| state of charge (SOC) recalibration | 14.6 V manual, or Victron | Awkward — routine charging never recalibrates |

**The MC-612 could hit these voltages**, which is worth recording even though the
**WS500 is the chosen regulator** and the MC-612 is retained only as a spare. `Bu`
spans 14.1–14.8, `Au` 13.5–14.8, `Fu` 13.0–13.8 — all three targets reachable. And for
LFP the regulator's timer-based absorption termination, the flaw that killed the AGM
bank, is *appropriate*: LFP wants absorption capped at minutes, so `A1c` goes to its
12-minute minimum and `FBA` is raised rather than lowered. **The settings logic
inverts entirely from §6.2.**

**But temperature compensation must be zero.** If an MC-TS-B is ever fitted, its lead
must go in **terminal #14 of the MC-612** (over-temp shutdown only), *not* #15 (which actively
varies charge voltage with temperature). That would fight the LFP profile. The
sensor's current absence is accidentally correct.

**Comms are Victron-only.** The BMS CAN runs 500 kbit/s Victron protocol, and
Epoch's stated integration path is a GX device with Distributed Voltage and Current Control (DVCC).

> ### ⭐ The WS500 supports DVCC, so closed-loop with the Epoch is available
>
> The WS500 product manual's error codes establish it:
>
> | Code | Text |
> |---|---|
> | **62** | *"A CAN status has been received that the battery has reached its upper limit, but not yet disconnecting. Charging should stop."* |
> | **91** | BMS sync lost — reverts to an alternate mode ("Gethome") |
> | **93** | *"Device has lost the DVCC lock, reverting back to non-DVCC mode of operation."* |
>
> **Code 62 is a pre-disconnect signal over CAN, and a DVCC lock cannot be lost if it
> was never available.** The manual documents the 9x codes as supporting *"CAN
> connected monitors such as the Victron Cerbo."*
>
> **So the chain works in principle** — battery → Cerbo on BMS-Can (500 kbit/s) →
> WS500 on VE.Can (250 kbit/s), regulator in CAN-directed mode following DVCC limits.
> Epoch confirmed the battery end; see
> [Epoch Enquiry](https://github.com/hishma/svpacificloon/wiki/Epoch-Enquiry).
>
> ⚠️ **The middle link is unverified** — whether a Cerbo re-publishes DVCC limits in
> the RV-C (the recreational-vehicle CAN standard) form the WS500 expects. The manual notes the 9x codes are *"only issued if
> the attached remote battery monitor (RBM) is listed as a BMS or higher priority per RV-C (120 or above)."*
> Wakespeed's separate *Communication and Configuration guide* would settle it and
> **is not in the repo.**
>
> **This does not change the recommendation.** The Smart BMS 12/200 solves load dump
> in hardware, with no CAN chain to lose — that is the deciding difference, and it is
> a preference rather than a disqualification of the Epoch.

**Two viable architectures.** Both are defensible; the choice turns on throughput
versus simplicity.

*Route A — WS500 direct to the LFP bank*

Thermal protection is genuinely good: the alternator temperature sensor plus a
hard current limit set at the regulator means output is capped by *measured*
alternator temperature rather than by assumption. Better protection than a DC-DC,
which limits current blindly. Adds current-based regulation and tail-current
termination — the capability whose absence caused everything in §1.

Load-dump exposure is the cost. Without CAN, the WS500 gets no advance warning of
a BMS disconnect, and no regulator reacts fast enough to a millisecond transient.
Required mitigations:

- **A lead-acid battery permanently on the alternator output bus**, not
  switchable away, as a transient sink. Non-negotiable.
- **Voltage margin:** target 14.2 V against a 14.6 V cutoff so high-voltage
  disconnect never occurs in normal operation.
- Note the cold-weather case: if the BMS blocks charge on a cold pack while
  motoring, that is precisely the disconnect scenario. The permanent lead-acid
  sink is what covers it.
- The start battery needs its own charge path in this architecture — a small
  DC-DC or echo charger, since the Duo Charge is unusable against LFP resting
  voltage. **✅ Moot with the Smart BMS 12/200**, which was subsequently chosen: its
  Alternator/Starter Batt+ port charges the start battery directly from the
  alternator. See [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) §5.3.

*Route B — alternator to AGM start battery, DC-DC to LFP house*

The MC-612 keeps its corrected AGM programming unchanged, the start battery is
inherently and permanently on the alternator bus, and no BMS handshake exists to
fail. Simplest and most tolerant of error. Cost is throughput: a single 50 A unit
is ~9 hours from empty, so two in parallel are realistically needed.

**Belt — resolved.** The engine runs a poly-V serpentine belt, **6PK**, fitted as
the Beta V-belt-to-serpentine upgrade kit. Multi-rib belts carry far more power
than a single V-belt and will support sustained high alternator output, so this
is no longer a constraint. **Route A is therefore the recommended architecture.**

**Rib count resolved: 6PK.** Six ribs is ample for sustained high output. Two
belt-related checks remain: **pulley diameter**, which sets alternator speed at
cruise and was a deliberate choice — the Beta replacement alternator ships
without a pulley — and **tension arrangement**, since the belt will work
continuously rather than in bursts.

**Expect roughly 80–95 A sustained, not 120 A.** Nameplate alternator ratings are
usually cold or peak figures; hot continuous output is materially lower. The
WS500's alternator temperature sensor will find the safe level empirically, which
is the point of using it. Still well above what one DC-DC would deliver.

*This estimate cannot be refined on paper.* Beta publishes no output curve or
temperature rating for this alternator — confirmed absent from both the parts
page and the engine manual. Empirical measurement via the regulator's alternator
temperature sensor is therefore not just preferable, it is the only route.

**Route A parts list:**

- Wakespeed WS500 (replaces the MC-612, which becomes surplus)
- Current shunt for the regulator
- Alternator temperature sensor and battery temperature sensor
- ~~Small DC-DC or echo charger for the AGM start battery~~ — **not needed with the Smart BMS 12/200** (§5.3 of the strategy)
- Permanent, non-switchable connection of the start battery to the alternator
  output bus as a transient sink — **inherent with the Smart BMS 12/200**, where the
  start battery shares the alternator node by design

**Note on sequencing:** the §6 MC-612 corrections become moot under Route A,
since the regulator is removed. Do them anyway — the current bank may run another
season, and there is no downside.

**Sizing note:** at 460 Ah with 230 A acceptance, a single 50 A DC-DC is roughly
nine hours from empty. Two units in parallel gives 100 A, which the 120 A
alternator can support once the start battery is topped. Size against actual
daily consumption — still an open item.

**The Magnum's error is in the safe direction.** It reads high, so it regulates
low, and undercharge is harmless to LFP. With only 0.4 V between the 14.2 V
target and the 14.6 V BMS cutoff, do not over-correct for the offset — a BMS
disconnect while the alternator is producing is the event that destroys diodes.

**Physical fit — CONDITIONAL, side-mounted only.** The compartment is not a
rectangular box: depth exceeds 11 in, but the floor follows the hull curve, so
**available height decreases as depth increases.**

Upright, the C12460A fails — 12.06 in exceeds the 10 in height. **On its side it
works dimensionally:** 20.86 in wide, 8.65 in high (inside even the ~9 in working
limit), 12.06 in deep.

The binding measurement is therefore **clear height at 12 in of depth**, not at the
shallowest point — the battery is a rectangular solid and needs its full 8.65 in
across its entire depth. Either that clearance exists at the deepest edge, or a
platform spanning the curve creates it.

**The harder problem is mounting.** The six M8 studs are on the base; side-mounted
they land on a vertical face and are useless for restraint. That means a fabricated
cradle plus straps or chocks meeting American Boat and Yacht Council (ABYC) restraint requirements for a 97 lb mass.

**Plan the rotation so the terminal face points toward the access opening**, not
outboard — otherwise terminals, the external switch, and the CAN/Victron ports end up
against the hull where they cannot be reached or serviced. Decide this before the
cradle is built, since it fixes which way the battery lies. Leave an air gap on the
downward face: the pack relies on passive convection, and a case sitting flat against
a surface loses it.

**Confirm with Epoch before ordering:** whether side mounting is approved, whether it
affects the warranty, and whether passive convection cooling is still adequate in
that orientation. Prismatic cells are usually tolerant of it, but vent orientation
and BMS board mounting are the manufacturer's call, not an assumption to make.

**Unresolved:** heater power draw is not stated in either document. That number
determines whether the solar array can sustain the battery through a freeze
without shore power — important for winter layup, and worth getting before
committing.

**Shore charging is a separate question from Route A/B.** Routes A and B concern
only the alternator path; the Magnum handles shore and genset charging either way.
The plan assumes the MS2012 carries over, and **that assumption is not yet
verified.** The manuals resolve most of it — see §6.1 for the source detail.

**ANSWERED — and the answer is no. The MS2012 does not carry over.**

*Read at the panel 30 July 2026: inverter software **Rev 1.8**.*

The `Custom` battery type would allow absorption and float anywhere in
12.0–16.0 V, covering the 14.2 / 13.5 V LFP profile comfortably. But it
*"requires inverter with enabled software to operate"*, and **Rev 1.8 sits below
Level 1 on the MS2012 compatibility table** (L1 needs ≥ Rev 2.6). The inverter
reaches no tier at all.

**So the LFP voltages cannot be set on this inverter/charger.** The fixed
profiles are GEL, Flooded, AGM 1 and AGM 2 — none of which lands at 14.2 / 13.5.

This was one of three items blocking the battery order, and it is now closed. It
promotes the fallback discussed later in this section: **replacing the
inverter/charger, or unbundling into a separate shore charger and a small
inverter.** Given the MS2012's location has no room to grow, unbundling is the
more likely shape.

*One email before treating it as final:* ask Sensata whether Rev 1.8 can be
upgraded, and at what cost (MS §3.10). Expect factory service or no.

**Resolved — the battery temperature sensor (BTS) must be unplugged.** Magnum compensates at −5 mV/°C/cell,
or −30 mV/°C on a 12 V bank. At 10 °C that adds **+0.45 V**, at 0 °C **+0.75 V**.
Against a 14.2 V target that lands at **14.65 V in a cold locker — above the
Epoch's 14.6 V BMS cutoff**, which is exactly the disconnect-while-charging event
this design is trying to avoid. Same inversion as the MC-612's MC-TS-B, and now
quantified. **Physically disconnect the battery temperature sensor under any LFP
conversion.**

**Unresolved and awkward — the stage-entry rule.** The charger goes straight to
float whenever the bank is above 12.8 V on AC connection (§6.1). **LFP rests at
13.2–13.3 V, always above that threshold**, so the Magnum would skip bulk and
absorption on essentially every shore connection and run as a 13.5 V float
charger.

That is not fatal — 13.5 V is above LFP resting voltage, so the bank does charge,
and LFP has no absorption tail to complete. But it means the Magnum would never
run the profile you configured, and never reach a voltage that recalibrates SOC.
Combined with Battery Saver's fixed thresholds — return to float at ≤12.7 V,
re-bulk at ≤12.1 V, both far below anything a healthy LFP bank ever sees — the
shore charger becomes a float maintainer rather than a charge source.

For a boat that winters on a powered slip that is *mostly* acceptable, and the
solar array plus alternator do the real charging. But it is a genuine limitation
of carrying the MS2012 over, and it strengthens the Victron fallback below.

**Still to confirm:**

| Check | Status |
|---|---|
| ~~Inverter software revision~~ | ✅ **Rev 1.8 — below Level 1. `Custom` unavailable** |
| ~~Whether a BTS is currently fitted~~ | ✅ **Yes, working, 21 °C. It must be disconnected under any LFP conversion** |
| `02 LowBattCutOut` | Found at 10.0 V. Adjustable to 12.2 V; set 11.5–12.0 V so the inverter stops before the BMS has to. LBCI (restart) is fixed at 12.5 V |
| Whether Sensata can upgrade Rev 1.8 | Open — one email |

**If the remote can't do it, the fix is probably the remote — not the inverter.**
Battery profiles live in the ME-RC's settings and are pushed to the inverter; the
charger hardware itself is chemistry-agnostic voltage regulation. An ME-ARC
upgrade is far cheaper than a new inverter/charger, and worth considering
regardless: the ME-ARC is what provides Absorb Done by amps, recommended in §6.1
for AGM as well.

**Minor additional risk:** if the BMS disconnects while the MS2012 is inverting
under load, the inverter loses DC input abruptly. Most inverters simply shut down,
but it is a less benign event on older hardware. Setting LBCO conservatively makes
the inverter stop before the BMS has to.

**Fallback scenario.** If the MS2012 genuinely cannot be configured, replacing it
with a Victron MultiPlus plus a GX device would unlock the Epoch's native CAN and
DVCC — closed-loop control of charge sources, which would remove the load-dump
concern in Route A and resolve the SOC recalibration problem. A considerably
larger project, but it is the coherent version of "replace everything" rather than
a piecemeal one.

*Space constraint:* the MS2012 location has no room to grow, so any replacement
must be equal or smaller. Two levers besides finding a smaller combi unit:

- **Right-size rather than match.** The inverter is rarely used and AC load is very
  low, so the MS2012's practical value here is as a shore charger. Charger
  amperage is driven by how fast you must recharge from shore, and with winter
  months on a powered slip a 60 A charger fills 460 Ah overnight — no need to
  replicate 100 A. **A standalone charger is considerably smaller than any combi
  unit**, which largely dissolves the space problem: fit the charger in the
  existing location and put a small inverter wherever convenient, or omit it.
- **Inverter idle draw — now known, and it is large.** The MS2012 datasheet gives
  **25 W inverting with no load** (~2.1 A, ~50 Ah/day) and **<8 W searching**
  (~0.65 A, ~16 Ah/day). Left switched on, the inverter is the biggest single
  drain on this boat — larger than the Duo Charge. A smaller replacement, or
  simply switching it off, is worth real amp-hours. See §8.
- **Unbundle.** A separate inverter and separate charger can often be fitted into
  two modest spaces where one combi box will not go.

Note that flatter often beats smaller in a locker — depth is usually the binding
dimension. Whatever goes in needs its ventilation clearances respected; a tight
fit that cooks itself is worse than the problem it solved.

**Other consequences:** the MS2012 is well within the 230 A continuous discharge
rating. The Duo Charge is removed in either architecture. The Xantrex becomes
largely redundant against Bluetooth SOC reporting, though a shunt remains useful —
and Route A needs one for the regulator anyway. LFP does not off-gas hydrogen in
normal operation, easing the locker ventilation constraint.

---

### 12.3 Drop-in versus component build

Wariness of drop-in lithium is well founded, and the core of the objection is
architectural rather than about quality: **a drop-in protects itself by opening a
contactor, which is precisely the event that damages alternators and inverters.**
It has no pre-warning output and no way to tell a charge source to stand down
before disconnecting. The BMS thresholds and hysteresis are also opaque.

This objection points somewhere useful given the constraints here:

**A component build addresses both open problems.** Prismatic cells plus an
external BMS that speaks CAN — REC, Orion Jr, or similar — gives closed-loop
integration with the WS500, including a pre-disconnect warning. That closes the
load-dump gap in Route A properly rather than mitigating it with a permanent
lead-acid sink.

**It may also fit better.** Bare cells pack far tighter than a moulded case with
handles, ingress protection rating IP67 sealing, and an integrated heater. A 4S arrangement of large
prismatic cells occupies substantially less volume than the Epoch's 20.86 × 8.65 ×
12.06 in, even after adding BMS, contactor, and fuse. Given that space is the
binding constraint on this whole decision, that is worth pricing out.

**Honest costs of the component route:**

- Real work: top-balancing before assembly, commissioning, enclosure fabrication
- Cell sourcing risk — grade-A cells with genuine matched capacity matter, and the
  market contains misrepresented stock
- No single warranty; several components each with their own support
- Heating must be added deliberately for winter. Manageable given the powered slip,
  but it is not free
- A surveyor or insurer may ask questions that a UL1973-certified pack would not

**Credit where due on the Epoch.** It answers more of the standard drop-in
objection than most: UL1973 pack certification, UL1642 / IEC 62619 cells, an
internal UL60691 fuse, cell-level data over Bluetooth, and CAN comms. If the
decision goes drop-in, it is a defensible choice — the residual concerns are
serviceability, the sealed single point of failure, and the absence of a
pre-disconnect signal.

---

### 12.4 Selection criteria — "correctly managed and monitored"

Stated requirements are a hard size constraint plus proper management and
monitoring. Made precise, that means:

1. **Cell-level visibility** — individual cell voltages and temperatures, not just a
   pack SOC number
2. **Known, ideally configurable thresholds** — what triggers a disconnect, and with
   what hysteresis
3. **A pre-disconnect signal** — an output that tells charge sources to stand down
   *before* the contactor opens
4. **Balancing that demonstrably works**, and is observable
5. **Integration with the charge sources actually installed**

**Criterion 3 is the discriminator, and most sealed drop-ins fail it.** They protect
themselves by opening a contactor with no warning, which is the event that damages
alternators. The architectures that satisfy it are generally **battery plus external
BMS** rather than sealed drop-in:

- Victron Smart LiFePO4 with a Victron BMS — cell monitoring built in, charge- and
  load-disconnect outputs, full DVCC integration with a GX device
- Marine-specific integrated systems (Lithionics, Mastervolt MLI and similar) — signal
  outputs and system-bus integration, at a price
- Component build (§12.3) — REC, Orion Jr or similar, maximum visibility and control

Verify current model availability and specifications directly; this market moves
quickly.

**Modularity is the answer to the space constraint.** Rather than one large case that
must fit, several smaller units can be laid out to match the shape of the locker —
which already accommodates four batteries in a row. Standard BCI cases replicate that
footprint far better than a single 8D. Modularity also removes the single-BMS point
of failure inherent in one sealed pack.

**Caveat on paralleling multiple packs:** equal path resistance matters, exactly as it
did for the 2S2P AGM bank in §5.5. Diagonal takeoffs, matched cable lengths, matched
units of the same age. Unequal paths cause uneven current sharing, and one BMS
disconnecting can cascade onto the others.

**Envelope.** Compartment: **28 in wide × 10 in high × 11 in deep nominal** — but the
floor follows the hull curve, so it is wedge-shaped in section: **more depth is
available than 11 in, at the cost of height as you go deeper.**

The single most useful thing to record is a **height profile**: clear height measured
at, say, 8, 10, 12 and 14 in of depth. That converts the compartment from one
ambiguous number into a shape any candidate can be checked against.

Usable height is also less than raw clearance. Terminals sit on top of most packs and
need lug and cable-bend room, so **treat ~9 in as the working height limit** for an
upright pack. Confirm the hatch opening separately.

**The wedge geometry favours shallower batteries.** A 10.25 in deep pack sits in a
region with more headroom than a 12 in deep one does. That is a real advantage for
modular Group 24 units over any single large case, independent of the redundancy
argument.

**The compartment is essentially four GPL-4CT footprints.** The current bank sits on
its narrow faces: 4 × 7.06 in ≈ 28 in across, 10.28 in deep, 9.5 in tall. That is the
shape to replicate.

**BCI group sizes against this envelope:**

| Group | Approx. L × W × H (in) | Fits? |
|---|---|---|
| **24** | 10.25 × 6.81 × 8.88 | **Yes — four across, 27.2 in wide, mirrors the current layout** |
| 27 | 12.06 × 6.81 × 8.88 | Marginal — 12.06 in depth requires the deeper, lower-headroom region |
| 31 | 13.0 × 6.81 × 9.44 | Only rotated — two across the width at 26 in, height marginal |

**Group 24 is the target form factor.** Four 100 Ah Group 24 packs in parallel give
roughly 400 Ah in exactly the arrangement the compartment was built for — close to
the capacity originally contemplated, with modular redundancy, no single sealed point
of failure, no orientation question, and base-mounted restraint that works as
designed. Two Group 31 rotated is the fallback at roughly 200–270 Ah, still matching
present usable capacity.

Verify each candidate's height *including terminals*, and confirm side-mounting is
permitted before contemplating any orientation other than upright.

---

### 12.5 Alternator regulator — Wakespeed WS500 vs ARCO Zeus

*Assessed against both manufacturers' datasheets and the WS500 product manual, all on
file.*

**The protocol argument is dead. Both claim Victron CAN.**

The case for the Zeus rested on this: it lists VE.Can among its protocols and the
WS500, being J1939/RV-C, "probably cannot" talk to a Victron-CAN pack — so the Zeus
could close the loop where the WS500 could not. That was the largest single factor in
the recommendation.

The WS500 datasheet lists, under **Enhanced CAN Protocol Support**: *"RV-C,
NMEA2000, **Victron VEreg**, SMA, LUX, as well as several proprietary CAN
communications protocols with selected BMS manufacturers."*

**Both claim it, so it separates nothing.** The scepticism previously applied only to
the Zeus now applies equally to both: a protocol name on a marketing sheet is not
confirmed interoperability with a specific pack. If closed-loop matters to the final
architecture, the question goes to **both** manufacturers and the battery maker. It no
longer pre-selects a regulator.

**Four claimed Zeus advantages that are not advantages:**

| Claim | Reality |
|---|---|
| Closed-loop with a Victron-CAN pack | Both claim Victron CAN support. The WS500's claim is the **better evidenced** of the two: its wiring diagrams name a **"WS to VE CANbus Crossover Cable"**, and Wakespeed publishes per-battery and per-BMS configuration guides |
| **Dedicated BMS signal wire** | Both have one. The WS500's white **Feature In** wire is labelled *Charge Disconnect* in the wiring legend, and is configurable or preconfigured by battery program |
| **NMEA 2000** onto the existing network | Both. The WS500 lists NMEA2000, supports M12-5 (NMEA) cabling, and offers remote display via CAN using standard marine protocols |
| Compact at 8.2 × 5.9 × 2.4 in | The **WS500 is smaller** — 6.44 × 4.72 × 2.19 in. The Zeus is 8.2 × **7.5** × 2.4 in with its antenna fitted |
| Field-polarity flexibility | Both support A-type (N) and B-type (P) with a matched harness included |

Warranty is 2 years on both.

### What each actually offers

**Zeus — genuine advantages, from the datasheet:**

| Feature | Why it matters here |
|---|---|
| **Reads two shunts** — battery *and* alternator | Direct alternator current measurement rather than inference from temperature. The WS500 reads one. **The one clearly unmatched Zeus capability** |
| **2 feature-in ports**, 1 feature-out | A quantitative edge only — the WS500 has one Feature-In wire, explicitly labelled *Charge Disconnect*, plus a Feature Out. Both accept a discrete BMS charge-disable signal |
| **Generator Mode** | Directs up to 100% of field into charging on demand |
| Bluetooth configuration, SOC reporting, 12–48 V | Ergonomics far better than the MC-612's reed switch |
| Harnesses and both thermistors included | Usually extra-cost items |

**WS500 — from the datasheet and product manual:**

| Feature | Why it matters here |
|---|---|
| **Charge phase criteria: voltage, battery acceptance current, battery temperature, alternator temperature, and/or time duration** | This is the termination-on-acceptance-current that §1 identifies as absent from every source on this boat. It is the entire reason for Route A |
| **Alternator temperature drives *active regulation*** — explicitly contrasted with the "simple capping typical of most voltage dependent regulator models" | Decisive here, because **no output curve or temperature rating exists for the Beta alternator** (§3). Safe sustained output can only be found empirically |
| **Adaptive Idle Technology** | Reduces alternator load at low RPM to prevent stalling and match the engine's power curve — directly relevant on a sailboat auxiliary |
| **Eight preset profiles selectable by DIP switch**, including BattleBorn LiFePO4 and a Custom #2 preconfigured for LiFePO4 | Plus a real hardware configuration fallback — see §12.10 |
| **Zero Output Technology** | Limits output to house loads when batteries are already full |
| Default shunt 500 A / 50 mV, calibratable | Covers the Route A parts-list shunt |
| Long marine track record, wide deployment, deep documentation | For a device whose failure mode is a destroyed alternator, field history has real value |

**Read the Zeus datasheet's comparison table with scepticism.** "Magnetic pens"
targets Balmar and "dip switches" targets Wakespeed; the implication that competitors
lack SOC and dual-shunt monitoring is self-serving, and the size claim is simply
wrong. Judge on verified specifications.

### Decision logic — revised

1. **Protocol support selects neither.** Both claim Victron CAN, neither claim is
   verified. Removed as a criterion until confirmed against the actual battery.
2. **N2K selects neither** — both provide it. It is useful and readable on this boat,
   but it is a low-priority factor and it is not a differentiator.
3. **On regulation capability the WS500 leads**, on precisely what this boat needs:
   termination on acceptance current, and alternator protection by *measured*
   temperature rather than a fixed cap. With no published alternator specification,
   empirical thermal regulation is not a refinement — it is the only route to knowing
   the safe sustained output.
4. **On instrumentation the Zeus leads, but narrowly** — dual-shunt monitoring
   (battery *and* alternator) is the one capability the WS500 does not match. The
   discrete BMS input is on both.
5. **On service life the WS500 leads** — DIP switches plus USB give a hardware
   fallback the Zeus lacks (§12.10).

**Net: the WS500 is the indicated choice.** Five claimed Zeus advantages do not
survive contact with the datasheets — the protocol advantage, N2K, size, field
polarity, and the discrete BMS input. Once those are removed, **exactly one
distinguishing Zeus capability survives: dual-shunt monitoring**,
against the WS500's leads on charge termination, active thermal regulation, Adaptive
Idle, and a hardware configuration fallback.

For a boat whose central failure has been charge termination, and whose alternator has
no published thermal limit, **the WS500 is the better fit.**

The Zeus stays defensible — direct alternator current measurement is genuinely useful,
and its configuration experience is the nicer one. But it is the preference option
rather than the technically indicated one.

**How Option B (§12.6) changes this.**

The Smart BMS 12/200 sits between the alternator and starter battery on one side and
the lithium bank on the other, and disconnects *between* them. **The alternator
therefore never loses its load** — the starter battery stays connected whatever the BMS
does. Load-dump protection becomes architectural rather than something the regulator
must provide. The BMS also current-limits its dedicated alternator input, so a
significant part of the thermal protection is handled there too.

**Consequence: the closed-loop argument mostly evaporates.** The Smart BMS 12/200 is a
hardware protection device with Bluetooth and a pre-alarm contact, not a CAN node —
there is no CAN endpoint for either regulator to talk to. Reaching closed-loop would
mean stepping up to the Lynx Smart BMS with VE.Can and a GX device, which pushes cost
toward Option C.

So with Option B both regulators run open-loop on shunt data, and the choice reverts to
**regulation capability, instrumentation and track record:**

- **WS500** — termination on acceptance current, active alternator-temperature
  regulation, Adaptive Idle, longer marine track record, hardware configuration
  fallback
- **Zeus** — dual-shunt monitoring (battery *and* alternator), feature-in/out ports,
  Bluetooth configuration, harnesses and thermistors included

**This reinforces the WS500 rather than the Zeus.** Open-loop means the regulator is
working from its own sense wires, shunt and thermistors with no BMS telling it
anything — which is exactly the condition under which regulation quality matters most
and instrumentation niceties matter least. NMEA 2000 is available on both and does not
separate them.

**A hardware handshake is available either way — checked, and it does not separate
them.** The Smart BMS 12/200 has a **pre-alarm contact**. Both regulators accept a
discrete charge-disable input: the Zeus via its dedicated BMS signal wire, the WS500
via its white **Feature In** wire, labelled *Charge Disconnect* in the wiring legend.

So Option B can have a hardware-level charge-disable with no CAN involved, with either
regulator — a protection layer that neither the closed-loop nor the pure open-loop
framing accounted for. **Worth designing in regardless of which regulator is chosen.**
Confirm the pre-alarm contact's type and polarity against the chosen regulator's input
requirements.

**Two design details to settle with Option B, whichever regulator is chosen:**

1. **Where does the regulator sense voltage — alternator side or lithium side of the
   BMS?** This determines whether it regulates against the actual battery or against
   pre-BMS voltage. Getting it wrong reproduces the sense-wire error that contributed to
   the AGM bank's undercharge.
2. **Do the BMS current limiting and the regulator field control interact cleanly?** Two
   devices limiting current by different mechanisms can hunt. In principle the BMS
   restricting flow raises alternator-side voltage and the regulator backs off field,
   which should be stable — but confirm with both manufacturers rather than assuming.

---

### 12.6 Battery option — Victron LFP Smart (component architecture)

**Architecturally this is what §12.4 asked for.** Victron LFP Smart batteries are
component batteries, not drop-ins: they contain no internal BMS or contactor and
**must not be used without an external BMS plus charge and load disconnects.**
Protection is therefore exerted by commanding charge sources rather than by opening a
switch without warning — the pre-disconnect signalling that sealed drop-ins cannot
provide. Cell balancing and monitoring are integrated, with balancing cables
daisy-chained to the BMS and cell voltages and temperatures visible over Bluetooth.

**Relevant BMS options:** the Smart BMS 12/200 and Smart BMS CL 12/100 are
specifically recommended for marine systems with DC loads and alternators. The VE.Bus
BMS controls loads and chargers via on/off signals and provides a **pre-alarm
signal** — the exact capability the Epoch lacks.

**LFP Smart range (12.8 V), from the datasheet:**

| Model | Dimensions h×w×d (in) | Max cont. charge | Recommended charge | Weight |
|---|---|---|---|---|
| 50 Ah | 7.83 × 7.40 × 5.79 | 100 A | ≤30 A | 15 lb |
| 100 Ah | **7.76** × 12.64 × 5.98 | 200 A | ≤50 A | 31 lb |
| 160 Ah | 9.33 × 12.64 × 5.98 | 320 A | ≤80 A | 40 lb |
| 180 Ah | 9.33 × 12.64 × 5.98 | 360 A | ≤90 A | 40 lb |
| 200 Ah | 9.33 × 12.64 × 5.98 | 400 A | ≤100 A | 44 lb |
| 330 Ah | 10.43 × 14.13 × 8.11 | 400 A | ≤150 A | 64 lb |

Charge voltage 14.0–14.4 V (**14.2 V recommended**), float **13.5 V** — identical to
the Epoch's profile. 92% round-trip efficiency; 5000 cycles at 50% depth of discharge (DoD), 2500 at 80%.
Do not mix different Ah capacities in one bank.

**Side mounting is explicitly permitted** for every model except the 330 Ah, provided
the terminals do not face down. That matters here — see fit below.

**BMS behaviour:** pre-alarm when any cell drops below 3.1 V (adjustable), load
disconnect below 2.8 V, and charging stopped when any cell exceeds 3.75 V or
temperature goes out of range. Note the mechanism: the BMS *commands charge sources to
stop*, which is the alternator-safe behaviour a sealed drop-in cannot offer.

**Fit is excellent — better than the Epoch.**

*Best configuration: two 200 Ah on their sides.* Rotated so the 5.98 in dimension is
vertical, each becomes 12.64 in wide × 5.98 in high × 9.33 in deep. Two side by side:

- 25.28 in of the available 28 in width
- **5.98 in high against 10 in available** — generous clearance for lugs and cable bend,
  no terminal-clearance problem at all
- 9.33 in deep, comfortably inside the wedge
- 400 Ah total, modular and redundant, with roughly 2.7 in of width to spare for BMS
  and fusing

Upright is also viable at 9.33 in, but that is tight against 10 in once M8 lugs and
cable bend are added. Side mounting is the better answer and Victron explicitly allows
it.

*Alternative:* two 100 Ah are only 7.76 in tall upright — comfortable clearance — but
give 200 Ah, matching present usable capacity rather than improving on it.

**Ingress protection is the weak point of this line: IP22.** That is dust-and-drip
protection only, notably worse than the Epoch's IP67. In a dry settee locker it is
probably acceptable, but it is a real difference and worth weighing for a marine
installation.

*Context added 30 July 2026.* The **Smart BMS 12/200 is itself IP65**, while the NG
line's mandatory **Lynx Smart BMS is IP22**. So neither Victron option yields a fully
sealed system — one has sealed batteries with an unsealed BMS, the other the reverse.
The ingress gap between §12.6 and §12.7 is much narrower than it first appeared. See
the battery comparison document.

### 12.7 Battery option — Victron Lithium NG

The newer NG line addresses most of the Smart line's weaknesses and is worth
considering alongside it.

| Model | Dimensions h×w×d (in) | Max cont. charge | Weight |
|---|---|---|---|
| 100 Ah | 9.25 × 7.76 × 6.30 | 100 A (1C) | 20 lb |
| 150 Ah | 8.07 × 9.84 × 8.07 | 150 A (1C) | 31 lb |
| 200 Ah | 9.25 × 13.43 × 6.30 | 200 A (1C) | 42 lb |
| 300 Ah | 8.11 × 17.60 × 8.07 | 300 A (1C) | 64 lb |

**Advantages over the Smart line:**

- **IP65** rather than IP22 — sealed against dust, withstands low-pressure water jets
- **Repairable** — the cover can be removed with screws
- **Integrated shunt** — voltage, current and temperature go to the BMS, which computes
  true SOC. Removes the SOC-drift problem noted for the Epoch
- Lower self-discharge, mounting brackets included, firmware updated automatically
- Pre-alarm contact on the BMS

**The cost:** the Lynx Smart BMS NG 500 A/1000 A is **mandatory** and sold separately.
That is a busbar-based system requiring its own space and expense, where the Smart line
can use a compact VE.Bus BMS, smallBMS, or Smart BMS CL 12/100. Some NG certifications
are still listed as pending, and it is a newer product with less field history.

**The Lynx is not strictly mandatory.** The NG BMS overview
lists three options: **smallBMS NG** (IP20), **VE.Bus BMS NG** (IP20) and the **Lynx
Smart BMS NG** (IP22). But only the Lynx has a system connection and an alternator
port, so for Route A it is the practical choice.

*Priced at Fisheries Supply, 30 July 2026:*

| Item | Price |
|---|---|
| Lithium NG 12.8 V 200 Ah | $1,334.93 |
| LFP Smart 12.8 V 200 Ah | $1,405.31 |
| Lynx Smart BMS NG 500 A (M10) | $808.20 |
| Lynx Smart BMS NG 1000 A | $1,077.08 |
| Lynx DC Distributor 1000 A (M10) | $212.93 |
| Smart BMS 12/200 | $212.93 |

Far less than the ~$1,561 earlier assumed for the Lynx. But it *"is part of the Lynx
Distribution System"* and the datasheet's own worked example adds **two Lynx
Distributors plus a GX device** — so costed as a system, **NG is $667–880 more than
the Smart line**, not the ~$395 a box-to-box comparison suggests.

**Real advantages the Lynx does bring:** a built-in battery monitor (true SOC), native
VE.Can and **NMEA 2000**, a 500 A contactor usable as the main system switch, a
pre-charge circuit, DVCC closed-loop with a GX, and a **programmable relay that
controls the alternator's external regulator via its ignition cable**, with
*"Alternator ATC mode for safe alternator disconnection before battery disconnects"* —
which is exactly the pre-disconnect signal §12.4 requires.

**Fit options:**

- **Two 200 Ah** = 400 Ah at 26.86 in wide — fits, but tight against 28 in
- **One 300 Ah** = 300 Ah at 17.60 × 8.11 × 8.07 in — fits comfortably upright with real
  clearance, but reintroduces a single point of failure
- **Two 150 Ah** = 300 Ah at 19.68 in wide, 8.07 in tall — comfortable, modular

Side mounting is permitted on all NG models, terminals not facing down.

### 12.8 Considerations common to both Victron lines

**Neither has a heater. Both charge only between +5 °C and +50 °C.** This is the one
place the Epoch is genuinely better for this climate.

**Cold also costs capacity**, not just charge acceptance: the Smart 200 Ah delivers
160 Ah at 0 °C and 100 Ah at −20 °C. Winter capacity is materially lower even when
charging is allowed.

*Assess before assuming.* The compartment is inboard under a settee, low in the boat,
against a hull surrounded by water that rarely drops below about 7 °C in the Salish
Sea. It may seldom see 5 °C. **Install a Smart Battery Sense now and log compartment
temperature through this winter** — no cost, hardware already on hand, and it answers
the question with data before the decision must be made. If heating is needed,
thermostatically controlled pads on shore power are a modest addition.

**BMS sizing**, against Victron's BMS overview datasheet. An alternator at 80–95 A
plus solar *is* close to the Smart BMS CL 12/100's 100 A limit — but that does not make
the Lynx the answer.

| Model | Alternator port | System connection | Protection |
|---|---|---|---|
| Smart BMS CL 12/100 | **100 A** | — | IP65 |
| **Smart BMS 12/200** | **100 A** | 200 A | **IP65** |
| Lynx Smart BMS 500/1000 | "Alternator ATC mode" | 500 A / 1000 A | **IP22** |

**The 12/200's alternator port is also 100 A.** Only its *system* rating is 200 A, so
moving up from the CL 12/100 buys system capacity and DC-load handling — **not
alternator headroom.**

The Mahle AAK4855 is 120 A nameplate and ~80–95 A expected sustained. That fits inside
100 A, but without much margin, and it is a real design constraint.

**The two architectures also differ in kind, not just capacity:**

- **Smart BMS CL 12/100 and 12/200** — *"dedicated alternator input… will current limit
  the alternator supply and block reverse current from the lithium battery into the
  starter battery. It disconnects in case of a battery cell voltage or temperature
  alarm."* **Hardware current limiting.**
- **Lynx Smart BMS** — *"has an alternator ATC mode, so additional alternator protection
  is not needed."* **A permission signal, not a limiter.**

**Both are defensible for Route A, and the difference is robustness versus
sophistication.** The Lynx's relay commands the regulator to stand down *before* the
contactor opens — the pre-disconnect signal §12.4 asks for, and a documented path with
a WS500 or Zeus, both of which accept a discrete disable input. **The Smart BMS
12/200's protection is cruder but does not depend on a signal arriving or a regulator
responding**, and its architecture keeps the starter battery permanently on the
alternator bus so the alternator never loses its load at all.

Two practical asymmetries:

- **The 100 A alternator port is a real ceiling on the Smart BMS**, and the Mahle sits
  just under it. The Lynx routes the alternator to a 500 A busbar with no such limit.
- **The Lynx *"is part of the Lynx Distribution System"*** — a busbar architecture
  needing companion modules and space, in a compartment that is already the binding
  constraint. The datasheet's own example uses two Lynx Distributors and a GX device.

**Both lines satisfy the §12.4 criteria** that sealed drop-ins fail: cell-level
monitoring, known thresholds, and — critically — a BMS that commands charge sources to
stop rather than opening a contactor unannounced.

---

### 12.9 Other brands worth considering

**Filter by communication path, not by brand.** The Zeus datasheet's compatibility list
is effectively a shortlist: **VE.Can (Victron), RV-C, NMEA 2000, REC, and Lynx II
(Discover)**. If the Zeus is the regulator, those are the batteries that can give
closed-loop control. The WS500's J1939/RV-C opens an overlapping but different set.
Decide the comms path first; the battery follows.

**Candidates that satisfy the §12.4 pre-disconnect criterion:**

| Brand | Notes |
|---|---|
| **Lithionics** | NeverDie BMS, US-made, serious marine pedigree. External BMS logic with signal outputs, and **heated variants exist** — the one brand that plausibly meets both the management and the climate requirement. Premium pricing |
| **Discover** (Lithium Blue / Professional) | Lynx II BMS — **explicitly listed as Zeus-compatible**, so closed-loop is likely straightforward |
| **Mastervolt** MLI Ultra | Marine-engineered, MasterBus integration, compact form factors, strong dealer network. Expensive |
| **MG Energy Systems** | Dutch, high-end modular systems with CAN BMS. Well regarded for serious marine installs |
| **Relion** InSight / LT series | CAN comms plus Bluetooth monitoring; LT series adds internal heating |
| **REC BMS + cells** | The component build of §12.3. REC is Zeus-compatible, and gives the most control and the best space efficiency |
| **Victron** Smart / NG | §12.6–12.8 |

**The heated-plus-properly-managed intersection is small.** Most heated packs are sealed
drop-ins (Epoch, Battle Born, Dakota, Renogy) that fail criterion 3. Most
externally-managed component batteries (Victron) have no heater. **Lithionics and
Relion's LT line are the main places those two requirements overlap** — worth pricing
even if the number is uncomfortable, because it may be the only way to get both.

**Battle Born (Dragonfly Energy) — assessed separately.** A genuinely good company:
US-assembled, one of the earliest quality drop-in brands, honest capacity ratings,
strong support reputation, long warranty from a firm likely still to exist. Heated
variants are available.

**But it is the wrong category for the stated requirement.** The standard product is a
sealed drop-in protecting itself by opening internal FETs, with no pre-disconnect
output and limited cell-level visibility — the same objection as the Epoch, with less
capability. No closed-loop path to either regulator.

*Fit note.* An earlier reading had the golf-cart form factors
"fail the 10 in limit outright" at around 11 in tall. **That is wrong**: the bank in
service is four GC2-format Lifelines at roughly 10.87 in, so the envelope's 10 in
figure is nominal and the wedge means clearance varies with depth. The **BBGC2H is
10.31 × 7.28 × 11.02 in**, and four fit — 400 Ah, matching the Victron options rather
than capping below them. Width is the binding dimension at 4 × 7.28 = 29.12 in against
28.24 for the present bank. Full costing in
[Battery Comparison](https://github.com/hishma/svpacificloon/wiki/Battery-Comparison).

**Conclusion: it does not win on any axis already articulated.** Relax the
pre-disconnect requirement and the Epoch beats it on comms, cell data, capacity density
and fit. Keep the requirement and Victron, Lithionics or Discover beat it outright. Its
genuine strengths — US support and institutional longevity — matter, but not enough to
overcome a categorical miss on the main criterion.

**Probably skip:** consumer and budget brands (Dakota, SOK, KiloVault, generic
Amazon-tier packs). They fail the build-quality bar already stated, and none offers
pre-disconnect signalling.

**Verify everything directly.** This market moves quickly and model lines change; treat
the above as a starting shortlist rather than current fact. For each candidate, check
dimensions against the §12.4 envelope, whether side mounting is permitted, the charge
temperature range, and whether the BMS exposes a pre-disconnect output or CAN protocol
the chosen regulator actually speaks.

---

### 12.10 App-based configuration — a service-life consideration

Marine components last 15–25 years. Mobile apps frequently do not. Most of these
manufacturers are hardware companies that outsource app development, are unlikely to be
prioritising those experiences, and have little institutional capability for the
long-term maintenance those apps require. Platform SDK deprecations, BLE stack changes,
App Store removal policies for unmaintained apps, and simple corporate exit all shorten
the effective life of a configuration path that the hardware depends on.

**The right question is not "does it have an app" but "what happens when the app
dies":**

| Tier | Behaviour when the app is gone | Assessment |
|---|---|---|
| 1 | Cannot be configured at all by any means | Unacceptable for a 20-year component |
| 2 | Retains settings and runs, but cannot be reconfigured | Tolerable if settings rarely change |
| 3 | Hardware fallback exists — dip switches, reed switch, buttons, wired serial | Acceptable |
| 4 | Speaks a documented or open protocol, so replacement tooling is possible | **Best** |

Tier 4 beats tier 3: an open protocol lets someone else — including you — build a
replacement, where a hardware fallback only preserves what the manufacturer chose to
expose.

**Applied to the candidates:**

- **Balmar MC-612** — magnetic reed switch. Hostile to use, but it will still work in
  2045. No software dependency whatsoever.
- **WS500** — an eight-position DIP switch panel selects battery ID, capacity and
  alternator output range, with advanced configuration over a **built-in USB Type B
  connector** and the Wakespeed application. A genuine hardware fallback: the
  regulator can be set to a sane profile with no software at all. *Note the irony:*
  the Zeus datasheet's comparison table treats dip switches as a defect. Under a
  service-life lens they are a feature.
- **Zeus** — configuration is primarily app-based, which is the exposure. Mitigated by
  NMEA 2000 and CAN, both documented standards, so some third-party interface path
  plausibly exists.
- **Epoch** — proprietary app, young company. Highest exposure of the group, partly
  offset by the Victron CAN path.
- **Victron** — the notable exception, and relevant given Option B. VictronConnect is
  developed in-house rather than outsourced, runs on iOS, Android, macOS, Windows and
  Linux, works over Bluetooth *and* wired VE.Direct *and* through a GX device, and
  Venus OS is open source. Victron also has a long record of supporting old products.
  Materially lower software-lifecycle risk than the rest of the field.

**The counter-argument, which this boat demonstrates.** Bad configuration UX has its own
failure mode: settings never get checked. The MC-612's reed-switch programming is
almost certainly part of why nobody ever verified that PRG-4 holds absorption at 14.18 V.
Configurability that is never exercised is not reliability — it is a different way to
arrive at the same undercharged bank. The durable answer is a hardware or open-protocol
fallback *plus* good tooling, not one at the expense of the other.

**Practical mitigations regardless of choice:**

1. **Record every setting in writing at commissioning** — a markdown file with each
   parameter and its value. If the app disappears, you still know what the
   configuration should be, and a replacement device can be set to match. Cheap
   insurance, and it fits an existing documentation practice.
2. **Prefer devices with a documented protocol** over those with only an app.
3. Consider keeping an older phone or tablet, not updated, as a dedicated
   configuration device — a partial hedge against OS-driven app breakage.

---

