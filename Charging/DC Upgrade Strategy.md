Component-by-component inventory and a phased path to lithium.
Written 31 July 2026.

Companion to [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) (diagnosis
and detail), [Battery Comparison](https://github.com/hishma/svpacificloon/wiki/Battery-Comparison)
(battery options) and [LFP Conversion Costs](https://github.com/hishma/svpacificloon/wiki/LFP-Conversion-Costs)
(costs).

---

## TL;DR

- **Split the bank now, convert to lithium off-season. Do not buy AGM** — costed in
  §2: two AGM banks over ten years cost **more** than one lithium bank carrying 45%
  more usable capacity, and 220 usable Ah is AGM's ceiling in this compartment
- **The kit:** 2 × Victron LFP Smart 200 Ah + Smart BMS 12/200 · Wakespeed WS500 ·
  MultiPlus 12/1200/50-16 · BMV-712. Alternator direct to the bank through the BMS
- **Phase 0, owner-installed, ~$1,000** — WS500, BMV-712, solar, battery platform.
  All of it carries into the conversion unchanged
- **Phase 0+, optional, ~$815** — bring the MultiPlus forward. Net cost after the
  labour it saves is only ~$165–315
- **Phase 1, hired for insurance, ~$4,200–4,500 + 15–25 hrs labour** — batteries and
  BMS only, the narrowest possible scope
- **~$8,500–10,000 all-in**, or about $1,000/year over the horizon
- **Your guidelines decided two things:** wariness of software complexity settles
  Option B over C, and the WS500 over the Zeus

---

## 1. The frame

**Where the boat is.** The house bank is failing. Recovery is possible but a long
shot. The corrections now being made are partly to rescue what remains and mostly to
protect what replaces it.

**Why it failed is not settled, and the plan should not pretend otherwise.** Chronic
undercharging is the leading explanation, and §1 of
[DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) sets out the
mechanism. But the evidence separates into three kinds:

| | |
|---|---|
| **Already corrected, at no cost** | `Batt AmpHrs` 400→1000 (absorption 90→180 min), the MC-TS-B on terminal #14 rather than #15, the Nanopulser removed, `Charge Rate` and `LowBattCutOut`. These were configuration and wiring, not component capability |
| **Genuine component limits** | The Magnum skipping absorption entirely above 12.8 V, and the MC-612 terminating on field percentage rather than tail current. Neither is settable |
| **Unfalsifiable** | **Position 3 may simply be a bad unit.** Four years against a five-year warranty is inside the range one bad battery explains without any systemic cause |

**Two consequences.** Buying components is a bet on a diagnosis, so the cheapest
items that *reveal* whether the bank now reaches full — the monitor, and the solar
already owned — earn their place ahead of the ones that fix a presumed cause. And
the failure may recur whatever is installed, which argues for the chemistry that
tolerates the boat's actual usage rather than the one that depends on correcting it.

**Where it's going.** Lithium, before retirement in 2–3 years, while income
exists. Then long-distance cruising: days at sail or anchor, limited shore power,
limited solar, and **less motoring than now**.

**When the work happens.** Not mid-season — there are trips booked and labour is
scarce in summer. **Off-season, with a hired installer**, for insurance reasons.

### The guidelines, and what each one decides

These are not preferences to note and forget. Several of them settle open
questions in the other documents.

| Guideline | What it decides |
|---|---|
| **Complexity and software dependence concern me** | **Option B over Option C**, decisively — see §4. Also **WS500 over Zeus** |
| **Offshore and remote — maintenance is hard** | Favours hardware protection over CAN choreography, and devices with hardware fallbacks |
| **Maintainability is prime** | **Replace the two unsupported instruments.** A Xantrex with no model number and an Ample Power monitor from a defunct vendor are liabilities |
| **Space is at a premium** | **Sets the capacity ceiling — see below.** Also: Option B fits; Option C needs a busbar system and distributors |
| **Power needs will grow** | The 145 W array will want expanding. The 75/10 controllers cap that (§5.9), but controllers are cheap and replaceable, so it is not a real constraint |
| **Less motoring** | **The strongest single argument for lithium** — see §3 |
| **Last boat, ~10 year horizon** | Do it once, properly. **Do not spend on AGM** — now costed rather than asserted, see §2 |
| **Competent, but don't want to be overwhelmed** | Fewer boxes, fewer protocols, more hardware interlocks |

### Space is the capacity ceiling, not a fitting problem

Four GC2s already fill the 28 × 10 × 11 in envelope. **There is no version of this
compartment that holds more lead** — 440 Ah nominal, 220 usable, is AGM's ceiling
here on the day it is installed, at any price. Two LFP Smart 200s occupy 25.28 in of
the width and 5.98 in of the 10 in height.

So comparing equal amp-hours between the chemistries misses the point. The question
is what the *same box* yields, and against "power needs will grow" AGM has no answer
available. §2 costs that difference.

### The robustness tension, both ways

"Maintainability is prime" is written above as an argument for replacing unsupported
kit, and it is. But it cuts the other way too, and the plan should hold both:

- **For replacing:** a Xantrex with no model number and a monitor from a defunct
  vendor cannot be diagnosed, parted or supported. That is a liability offshore.
- **Against:** the old gear has run for well over a decade. Survival is evidence.
  The modern replacements are easier to reason about but carry Bluetooth
  configuration, firmware, and vendor dependence over a ten-year horizon — and
  nothing guarantees they are still supportable at the end of it.

**This tension is independent of the chemistry decision.** The monitor, regulator and
charger/inverter are wanted on every path in §2, so it cannot be used to argue for
AGM or against lithium. It argues instead for **hardware interlocks over software
choreography** wherever there is a choice — which is what settles Option B over C in
§4, and the WS500 over the Zeus.

---

## 2. What to replace the bank with — costed over ten years

*Splitting the bank is not an option here. It stops position 4 being driven above its
ceiling every cycle, it has to happen whatever is decided, and it lives in §6 Phase 0.*

**How to read this table**

- **Ten-year service horizon**, so the AGM options are purchased **twice**
- **Labour is excluded** throughout
- **A baseline common to every option**, so it discriminates between none of them:
  solar installed (already owned), the MC-TS-B moved from terminal #14 to #15, and
  the Magnum settings corrected
- Usable capacity is AGM at **50% DoD** and LFP at **80%** — the latter confirmed
  against Victron's datasheet, which rates **2,500 cycles at 80% DoD** (3,000 at 70%,
  5,000 at 50%), so it is a rating point rather than an aggressive assumption
- Options **2a–2c are cumulative** — each includes the components of the row above

| | Bank | Usable | vs 220 | Components | Upfront | Deferred | **10-yr** | **Per yr** | **$/usable Ah** |
|---|---|---|---|---|---|---|---|---|---|
| **1** | AGM | 220 | — | none | $1,752.68 | $1,752.68 | $3,505.36 | $350.54 | $15.93 |
| **2a** | AGM | 220 | — | monitor | $1,900.90 | $1,752.68 | $3,653.58 | $365.36 | $16.61 |
| **2b** | AGM | 220 | — | monitor, regulator | $2,485.89 | $1,752.68 | $4,238.57 | $423.86 | $19.27 |
| **2c** | AGM | 220 | — | monitor, regulator, charger/inverter | $2,930.89 | $1,752.68 | $4,683.57 | $468.36 | $21.29 |
| **3** | 1 × LFP | 160 | **−27%** | BMS, charger/inverter | $2,063.24 | — | **$2,063.24** | $206.32 | $12.90 |
| **4** | 2 × LFP | 320 | **+45%** | BMS, charger/inverter | $3,468.55 | — | **$3,468.55** | $346.86 | **$10.84** |

*AGM is 4 × GPL-4CT at $438.17 each. Lithium is the LFP Smart 200 Ah at $1,405.31,
of which **two** is the maximum the compartment takes.*

> ⚠️ **These are comparison figures, not an installation budget.** The table prices
> only what *differs between the chemistries*, so it deliberately omits everything
> both paths need equally — cabling, fusing, GX monitoring, spares, disposal and
> labour. "Charger/inverter" is the **MultiPlus alone at $445.29**, not the control
> and monitoring around it. It reconciles to §6 like this:
>
> | | |
> |---|---|
> | §2 option 4 | $3,468.55 |
> | + DMC, Cerbo GX, MK3-USB | $430.96 |
> | + cables, accessories, Class T fuse and block | $233.29 |
> | **= §6 Phase 1, priced** | **$4,133.09** |
> | + Phase 0 hardware — monitor and regulator | $733.21 |
> | + Phase 0 incidentals, spares, labour | ~$3,650–5,150 |
> | **= all-in** | **~$8,500–10,000** |
>
> **Use §2 to choose a chemistry and §6 to budget.** Comparing §2's $3,468.55
> against the $8,500–10,000 headline is comparing two different things.

| Function | Part | Cost | Why |
|---|---|---|---|
| **monitor** | Victron BMV-712 | $148.22 | Shows whether the bank actually reaches full; retires two unsupported instruments |
| **regulator** | Wakespeed WS500 | $584.99 | Alternator terminates on tail current instead of field percentage |
| **charger/inverter** | Victron MultiPlus 12/1200 | $445 | Removes the 12.8 V absorption skip and replaces the MS2012's inverter function. **Mandatory for lithium** — Rev 1.8 cannot reach LFP voltages |
| **BMS** | Victron Smart BMS 12/200 | $212.93 | Required by the chemistry; provides the pre-disconnect signal |

### What the numbers say

**Option 4 costs less over ten years than doing the least.** $3,468.55 against
$3,505.36 for bare AGM — while delivering **45% more usable capacity** at about a
third lower unit cost. The extra capacity is not something you pay for; over the
horizon it arrives at negative cost.

**AGM gets worse as it gets better.** Every upgrade buys reliability rather than
amp-hours, so the unit cost climbs $15.93 → $21.29 while capacity stays at 220. Option
2c spends more than any lithium option to keep the capability you already have.

**AGM's sole financial advantage is deferral** — $1,752.68 pushed to year five.
Options 3 and 4 have none, and the advantage is real: **against bare AGM, option 4
only has to beat a 0.43% real return to lose on present value.** On cash flow alone
AGM wins almost regardless of the rate.

That comparison is not like-for-like, though. **Options 3 and 4 carry no monitor and
no regulator**, which 2b and 2c do — lithium requires the BMS and charger, not the
other two. Adding them for a fair pairing:

| | Components | Upfront | 10-yr | Per yr | $/usable Ah |
|---|---|---|---|---|---|
| **3 + monitor, regulator** | BMS, charger/inverter, monitor, regulator | $2,796.45 | $2,796.45 | $279.65 | $17.48 |
| **4 + monitor, regulator** | BMS, charger/inverter, monitor, regulator | $4,201.76 | $4,201.76 | $420.18 | $13.13 |

**Fully equipped, lithium at double the capacity still costs $481.81 less than 2c**
and 62% of its unit cost — and there the break-even on AGM's deferral rises to
**6.6% real**, which is an ordinary market return rather than a rounding error.

> **So the deferral argument is entirely about what else you buy.** Compare bare
> banks and AGM's cash-flow advantage is decisive; compare equally equipped systems
> and it is marginal. §4 sets out why the rest of the frame argues against waiting in
> either case.

**The premium is systemic, not per-amp-hour.** Four GPL-4CTs drop into the existing
system unchanged. Lithium cannot: the BMS is mandatory and the MS2012 at Rev 1.8
cannot produce LFP voltages, so the charger goes with it. That asymmetry — not the
battery price — is what makes lithium *feel* expensive.

**One effect sits outside the table.** Victron give round-trip efficiency as 92% for
LFP against 80% for lead-acid, falling to *"50% or even less"* in the 70–100% SOC
band — which is exactly where §1 Finding 4 says this boat operates. That is not
capacity; it is engine hours and solar harvest that never reach the battery, and it
is worst precisely where this boat lives.

> ⚠️ **The one caveat against option 4.** LFP charge range is **+5 °C to +50 °C**.
> "Rarely drops below 40 °F" is 4.4 °C — thinner margin than it sounds. Discharge is
> unaffected down to −20 °C, and §4 covers why heating was judged not to be a
> differentiator, but the charge limit is real.

**Verdict: option 4.** Cheaper over the horizon than every AGM path, 45% more usable
capacity, and the lowest cost per amp-hour on the board.

---

## 3. Why lithium serves the retirement plan specifically

Beyond the general case, three things map directly onto "days at anchor, limited
solar, less motoring":

**No absorption tail.** This is the big one. An AGM bank needs 3–4 hours at
absorption voltage to finish, and the last 20% comes in at a trickle — which is
why a one-hour engine run barely helps. **LFP accepts everything the alternator
can give, right up to full.** An hour of motoring puts in ~80–95 Ah instead of
tapering to nothing. That single property is the difference between motoring to
charge and motoring to move.

**No penalty for partial state of charge.** Sitting at 60% for a week is fatal to
lead-acid and irrelevant to lithium. Anchoring out for days stops being a
maintenance problem.

**A small array does proportionally more.** Every amp-hour the panels make goes
in, rather than being wasted trying to complete a tail the array cannot sustain.

### Why this section carries more weight than it looks

**It answers §1's uncertainty.** If the cause of the four-year failure isn't settled
— configuration, usage, or a bad cell — then the safest choice is the chemistry that
tolerates how this boat is actually used rather than the one that depends on
correcting it. Every property above is a tolerance: no tail to complete, no penalty
for sitting part-charged, no wasted solar. **Lithium doesn't need the diagnosis to be
right.**

**It is what the upfront difference buys.** §2 shows lithium costing *less* over ten
years, so there is no premium to justify at the horizon — but there is one today,
about $1,716 against the cheapest AGM. This section is what that money is for.

**And a fourth property, from Victron's datasheet, that the §2 table deliberately
excludes:** round-trip efficiency is **92% for LFP against 80% for lead-acid**, and
lead-acid falls to *"50% or even less"* in the **70–100% SOC band**. That is exactly
the band §1 Finding 4 of
[DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) says this
boat lives in. It isn't capacity, so it isn't in the cost table — it is engine hours
and solar harvest that never reach the battery, and it is worst precisely where this
boat operates.

---

## 4. What the guidelines do to the battery choice

The comparison document had Option B (LFP Smart + Smart BMS 12/200) ahead of
Option C (NG + Lynx) on space and system cost. **The stated guidelines widen that
gap considerably.**

| | **B — LFP Smart + Smart BMS 12/200** | **C — NG + Lynx Smart BMS NG** |
|---|---|---|
| Boxes to fit | **One BMS** | BMS + 1–2 distributors (+ GX for DVCC) |
| Protection mechanism | **Hardware** — current limiting, contacts | CAN, DVCC, software choreography |
| Software dependence | Bluetooth for config, otherwise autonomous | DVCC is the intended architecture |
| Failure modes to understand | Few | More, and more interacting |
| Offshore serviceability | Fewer parts, simpler diagnosis | More parts, more protocol |

> **"Complexity concerns me, as does over-reliance on technology and software"
> reads as a specification, and Option B meets it.** C is the better-integrated
> system for someone who wants integration. B is the better system for someone
> who wants to understand it at 3 a.m. in a remote anchorage.

**Recommendation: Option B**, and the guidelines make it a clearer call than cost
alone did.

This is also where §1's robustness tension resolves. It doesn't choose between
chemistries — the monitor, regulator and charger/inverter appear on every path in §2
— but it does choose between *architectures*, and B is the one whose protection is
hardware rather than choreography.

### Would waiting buy a better battery?

The one argument for deferring that isn't just cash flow. Cells get cheaper and
denser, so a bank bought in five years might be both.

**On price, it doesn't close the gap.** Batteries and BMS are $3,023.55 of option 4's
$3,468.55 — most of the bill, so cell prices matter here more than they would against
a labour-inclusive total. But a 30% fall saves roughly $900, and deferring costs an
interim AGM bank at **$1,752.68**. The arithmetic doesn't reach.

**On density, it is a real argument.** Space is the binding constraint (§1), and two
LFP Smart 200s use only 5.98 in of the 10 in height. Higher-density cells are the one
thing waiting buys that money cannot buy today.

**Two things weigh against it.** §1 commits to converting *"while income exists"*, and
deferring moves the largest expenditure past retirement. And the low-capacity years
would land in the cruising years, when demand is highest.

**Conclusion: don't wait.** The density argument is genuine but speculative; the
$1,752.68 for an interim bank is certain, and it buys capacity you'd hold at the AGM
ceiling for five years.

---

## 5. Component inventory

Each component: what's there, what happens on the AGM path, what happens on the
lithium path, and which phase it belongs to.

### 5.1 House bank batteries

| | |
|---|---|
| **Now** | 4 × Lifeline GPL-4CT, 6 V AGM, 440 Ah, 2S2P. Installed May 2022. **Position 3 failing, position 4 damaged** |
| **Option 2** | Split — run on string A, ~220 Ah (110 usable) |
| **Option 4** | **2 × Victron LFP Smart 200 Ah = 400 Ah.** Side-mounted, 25.28 × 5.98 in |
| **Phase** | Split **now**; replace **off-season** |

*Capacity note: 400 Ah LFP with ~80% usable is roughly **320 Ah usable against
220 Ah** from the current bank at 50% DoD. Nearly a 50% increase in real capacity,
which addresses "power needs will grow."*

### 5.2 Start battery

| | |
|---|---|
| **Now** | Lifeline GPL-27, 12 V AGM, 745 CCA. Installed Nov 2024. Healthy |
| **Both paths** | **Keep. AGM is correct for a cranking battery** — lithium is the wrong chemistry for engine starting |
| **Under lithium** | Gains a second job: **permanently on the alternator bus as the load-dump sink**, so the alternator never loses its load |
| **Phase** | No action |

### 5.3 Battery combiner

| | |
|---|---|
| **Now** | Balmar DDC-12/24 Digital Duo Charge, 30 A. ~500 mA standby draw. Charges start battery from house bank |
| **AGM path** | Set battery program to **#6 AGM** (§11.3). Fit a toggle for the standby draw |
| **Lithium path** | ⚠️ **Removed, not replaced.** The Smart BMS 12/200 has a **dedicated alternator input**: the alternator feeds the start battery directly, and the BMS current-limits what passes to the lithium bank while blocking reverse current. **No combiner needed.** Shore-side top-up comes from the MultiPlus's **1 A starter output** |
| **Phase** | Program check now; removal **off-season** |

> **This is a genuine simplification** — one device disappears with nothing taking
> its place. Worth confirming with Victron at design time, but it is the documented
> architecture.

### 5.4 Alternator regulator

| | |
|---|---|
| **Now** | Balmar MC-612. Confirmed live — field wire landed, `FE` responds. **MC-TS-B on terminal #14 (over-temp only), so no temperature compensation has ever run** |
| **AGM path** | §11.1 corrections, and **move the MC-TS-B lead to #15** |
| **Lithium path** | **Replace with a Wakespeed WS500.** Current-based regulation, alternator temperature regulation, and a **DIP-switch hardware fallback** |
| **Phase** | ⭐ **Phase 0 — install the WS500 now.** See below |

> ### The WS500 is the best early-install candidate on the list
>
> It is **the only component where early installation has real benefit and zero
> waste.** Install it on AGM now, flip the DIP switches to a LiFePO4 preset at
> conversion — same unit, same shunt, same sensors, same wiring. Nothing gets done
> twice.
>
> **What it fixes that nothing else can.** The MultiPlus does **not** do
> tail-current termination (checked 31 July), so replacing the shore charger leaves
> §1 unsolved. **The WS500 does** — it regulates on current, voltage and
> temperature together and can end absorption at the end-amps figure, ~1.1 A on a
> 220 Ah string. That is the criterion whose absence caused this failure, applied
> to one of the two main charge sources.
>
> Plus: proper battery temperature compensation, replacing a sensor that has been
> on the wrong terminal since installation; **active** alternator temperature
> regulation rather than a cutback, which matters when no Mahle output curve
> exists; and **Adaptive Idle**, which sheds alternator load at low RPM — a real
> feature on a 30 hp B30 pulling a 120 A alternator.
>
> **Design detail to settle before ordering:** the WS500 needs a shunt. Whether it
> can share the existing house shunt or wants its own affects both cost and the
> Phase 1 SmartShunt decision.
>
> ### ⭐ And it shares a location with the solar install
>
> **The MC-612 panel is where the Balmar units live and where both MPPTs are going**
> — *"mounting at the MC-612 panel (ventilated, next to bank)."* So the sequence
> matters:
>
> - **Solar first, WS500 later** → mount two controllers, then disturb them to fit a
>   regulator with different wiring and different access needs
> - **Planned together** → one layout exercise, one set of holes
>
> **The access requirement changes too.** The MC-612 field card's "mount it where the
> RED dot is reachable" consideration disappears — the WS500 needs reachable **DIP
> switches and a USB port** instead. Same problem if discovered after drilling.
>
> **And the Duo Charge's space is temporary** — it disappears at conversion, not
> replaced. Worth knowing which real estate frees up later.
>
> **Practical answer: plan the whole panel layout once, now** — WS500, both MPPTs,
> and the Duo Charge's eventual departure — then install as parts arrive. Solar
> needn't wait on a regulator order, and nothing gets mounted twice. **This argues
> for ordering the WS500 sooner rather than later**, since a job you are about to
> start depends on its footprint.

**Why WS500 rather than Zeus, given these guidelines:** §12.5 found the two closer
than first thought once both datasheets were read. But the WS500 has **DIP switches
plus USB** — it can be set to a sane profile with no software at all — where the
Zeus is app-first. §12.10's service-life argument and "over-reliance on software"
are the same concern, and they point the same way. Add a longer marine track
record for a device whose failure mode is a destroyed alternator.

### 5.5 Alternator

| | |
|---|---|
| **Now** | **Mahle AAK4855**, 14 V / 120 A, P/N 11.204.479. New October 2025 with the repower. 6PK serpentine belt upgrade fitted |
| **Both paths** | **Keep — no change.** Correctly sized at 27% of 440 Ah, and the belt already carries it |
| **Phase** | No action |

*Expect ~80–95 A sustained rather than 120 A nameplate. Under lithium that current
flows until the bank is nearly full, rather than tapering — which is the whole
point.*

### 5.6 Charger / inverter and remote

| | |
|---|---|
| **Now** | Magnum MS2012, 2000 W / 100 A charger, with ME-RC remote. **Inverter firmware Rev 1.8 — below every compatibility tier, so LFP voltages cannot be set** |
| **AGM path** | **Adequate as now corrected.** `Batt AmpHrs` at 1000 gives 180 min absorption, which is *complete* for a 220 Ah string |
| **Lithium path** | **Victron MultiPlus 12/1200/50-16** (`PMP122120100`, $445.29) plus control — see below |
| **Phase** | **Off-season, with the conversion** |

> ### Control: both the DMC *and* the Cerbo — and no GX Touch
>
> | Item | Part | Price |
> |---|---|---|
> | Digital Multi Control 200/200A GX | `DMC000200010R` | **$120.48** |
> | Cerbo GX MK2 | `BPP900450110` | **$249.45** |
> | MK3-USB-C | `ASS030140030` | **$61.03** |
> | ~~GX Touch 50~~ | `BPP900455050` | ~~$201.27~~ **not needed** |
>
> **The DMC gives the physical switch and shore-current dial** — the control you can
> operate without a phone, which is what the wariness of software dependence
> actually asks for. **The Cerbo adds solar monitoring, VRM and N2K output onto
> displays already aboard** — which is exactly why the GX Touch is redundant.
>
> **Together $369.93, against $450.72 for Cerbo + Touch with no physical switch.**
> Cheaper and better matched to the guidelines.
>
> **Keep the MK3-USB even with a Cerbo** — direct local configuration rather than
> depending on VRM and a network connection.
>
> ⚠️ **Verify the daisy-chain before ordering.** The MultiPlus has **one** VE.Bus
> RJ45 port. The DMC normally has two sockets so the Cerbo can pass through — if
> not, a VE.Bus splitter is required.
>
> ❌ **No battery temperature sensor.** LFP wants compensation *off* and the BMS
> handles over-temperature; fitting one would reintroduce what you don't want.

**Why not now:** the charging deficiency on a split bank is already fixed, and a
mid-season swap costs downtime during booked trips. The 31 July reading that the
3c/3d choice was waiting on is in — the `Batt AmpHrs` change took effect, absorption
now runs 180 minutes ([Diagnostic Sessions](https://github.com/hishma/svpacificloon/wiki/Diagnostic-Sessions) Session 2) — so the MS2012 is
adequate meanwhile and there is no reason to rush. See the cost sheet's timing note.

> ### The case is broader than "it can't do LFP"
>
> That framing undersells it. The MS2012's problems are **properties of the
> machine**, not settings — and **Phase 0 can work around them but cannot fix
> them:**
>
> | Problem | Fixable? |
> |---|---|
> | **Display reads ~0.16 V high** | ❌ No calibration function. *Phase 0's BMV-712 makes it irrelevant — you stop reading the Magnum for numbers* |
> | **Internal sense of unknown accuracy** | ❌ **Not fixable by any external instrument.** It decides bulk-versus-float |
> | **Skips absorption above 12.8 V** | ❌ Firmware |
> | **Absorption on a timer, never on current** | ❌ Firmware — and the ME-RC ammeter cannot resolve below ~10 A anyway |
> | **Re-bulk at 12.1 V, re-float at 12.7 V** | ❌ Fixed thresholds |
> | **`Batt AmpHrs` capped at 1000** where 2500 is documented | ❌ Rev 1.8 |
>
> **So the argument is not only that it blocks lithium. It is that its decisions
> cannot be trusted or verified**, on firmware sitting below every documented
> compatibility tier.
>
> **What Phase 0 does buy:** the BMV-712 lets you *time* the shore connection —
> read the true voltage, connect when genuinely below ~12.60 V, and get a real
> charge cycle. That converts an improvised load-and-retry into something you
> simply know. A workaround, and a good one, but still a workaround.

### 5.7 Galvanic isolator

| | |
|---|---|
| **Now** | **ProMariner ProSafe One, 30 A** — isolator at the shore inlet, control module at the AC mains, remote display above the panel. Matches the 30 A inlet ✅ |
| **Both paths** | **No action.** AC-side only, unaffected by any battery decision |
| **Phase** | None |

### 5.8 Shunts and monitoring

| | |
|---|---|
| **Now** | **House:** Xantrex — no model number on the unit, generic manual, may never satisfy its own sync criteria. **Start:** Ample Power "Energy Monitor" — vendor long defunct. **Neither shunt has readable markings** |
| **AGM path** | Live with them, but treat readings as indicative |
| **Lithium path** | **Replace both with one Victron BMV-712** — see below |
| **Phase** | ⭐ **Consider Phase 0** — the measurement it provides gates everything else |

> **"Maintainability is a prime concern" applies directly here.** Two primary
> instruments with no manuals, no model numbers and no vendors are exactly the
> liability that guideline is about. They are also the instruments the whole
> diagnosis depends on.
>
> ### BMV-712 *or* SmartShunt — one purchase, not two
>
> **These are the same product family and both include the shunt.** The choice is
> between them, not a pair:
>
> | | Shunt included | Display |
> |---|---|---|
> | SmartShunt | ✅ | ❌ Bluetooth only |
> | **BMV-712** | ✅ | ✅ **physical gauge head** |
>
> **Choose the BMV-712.** A SmartShunt is Bluetooth-only, so replacing the Xantrex
> with one means losing the at-a-glance panel gauge and reaching for a phone.
> **Against the stated wariness of over-reliance on technology and software that is
> the wrong trade** — and offshore a phone can be flat, dead or overboard.
>
> The BMV-712 does everything the SmartShunt does, plus a gauge you can read.
> **Its shunt is what the WS500 senses across**, since the WS500 ships without one.
>
> **And its auxiliary input monitors a second battery's voltage**, so one device
> covers:
>
> | | |
> |---|---|
> | **House bank** | SOC, amp-hours, current, voltage, history |
> | **Start battery** | Voltage, on the same head |
>
> That retires the **Ample Power Energy Monitor** as well — the defunct-vendor
> instrument with no manual. *The aux input gives voltage rather than amp-hours for
> the second battery; on a start battery that is the number that matters.*
>
> **Two for one, both unsupported instruments gone, and a physical gauge retained.**
>
*Panel note: the Xantrex is a round instrument with a square bezel, and the BMV-712
head mounts in a standard round gauge hole. **Not a concern** — an adapter or blank
is trivial either way.*

### 5.9 Solar

| | |
|---|---|
| **Now** | **Fully purchased, nothing outstanding.** 2 × Victron SmartSolar MPPT 75/10, SunPower 50 W and 95 W panels, EGIS 4703-025 breakers, EGIS 6100-004 bus onto the ANL stud, cable, glands and consumables. **Awaiting installation only** |
| **Both paths** | **Install now.** Chemistry-agnostic, no rework beyond settings |
| **Settings** | AGM: 14.4 V, fixed 2–3 h absorption, tail current 1.1 A on string A, temperature compensation on. **LFP: 14.2 V, 15 min, float 13.5 V, temperature compensation OFF** |
| **Phase** | **Now** |

**Three things worth knowing:**

- **The MPPTs are the only charge source on this boat that terminates on tail
  current** — the criterion §1 identifies as missing everywhere. Confirmed 31 July
  that the MultiPlus does not do it either, so this stays true after the
  conversion.
- **Do not use adaptive absorption.** It derives duration from morning voltage and
  can collapse to an hour — the same failure that killed the bank.
- **The 75/10 controllers cap expansion at 10 A each — accepted.** Larger panels
  later would mean replacing them, which is fine: they are inexpensive, and **the
  architecture stays right regardless of size.** §11.4's case for one controller
  per panel is about differential shading between foredeck and bimini, not
  capacity — so a future upgrade is *two larger controllers*, not one big one.

---

## 6. The phased plan

**Capability is not the constraint — insurance is.** All of this work is within
owner competence; the lithium installation is hired **solely for insurance
reasons**. So the split between phases is about *what is worth doing when*, not
about what can be done.

> ### Installer selection is itself a requirement
>
> **Find someone who will let you be actively involved**, so you understand the
> system well enough to maintain it. That is not a universal willingness — many
> yards prefer to work unobserved — so it belongs in the selection criteria
> alongside price and availability.
>
> It also serves the **"maintainability is prime"** guideline more directly than
> any component choice: being present at commissioning is how a system stops being
> a black box. Pair it with the §12.10 practice of **recording every setting in
> writing at commissioning** — a markdown file with each parameter and its value,
> so a replacement device can be set to match years later.

> ### Phase 0's physical work is one project, in one area
>
> The MC-612 panel hosts the Balmar units, both MPPTs are going there, **and the
> shunt is in the same general location.** So the WS500, the SmartShunt and the
> solar install are not three jobs — they are one layout exercise and one work
> session.
>
> **Settle on paper first:**
>
> 1. **Panel layout** — WS500 (DIP switches and USB reachable), both MPPTs, and the
>    Duo Charge's eventual departure
>
>    ⚠️ **Take this seriously — there is already a cautionary example aboard.** On
>    31 July the Duo Charge's startup LED could not be read with confidence, and
>    **programming it would require uninstalling the unit and its neighbours.**
>    Everything mounted in Phase 0 must be **readable and configurable in place**:
>    the WS500's DIP switches and USB port, the BMV-712's rear connections, the
>    Cerbo's ports.
> 2. **The shunt question — answered from the WS500 manual, 31 July.** The WS500
>    **taps** a shunt via two sense wires (purple = high, grey = low, 16 ga) rather
>    than being one. *"Only one shunt is required for regulator operation"*, and it
>    may go on **either the positive or negative line**. Default rating **500 A /
>    50 mV**, calibratable. **The shunt is not included.**
>
>    **The Victron BMV-712's shunt is also 500 A / 50 mV** — the WS500's default
>    exactly. So one shunt should serve both: the BMV monitors across it while the
>    WS500 senses the same millivolt drop. *Neither manufacturer documents that
>    pairing, so verify before committing; two shunts in series is the conservative
>    fallback.*
>
>    Extend sense wires with **twisted pair**; shielded is acceptable with the
>    **shield grounded at one end only**.
> 3. ⚠️ **Determine the alternator's field polarity — P-type or N-type.** Wakespeed
>    supply **different harnesses** (the manual lists PH and NH variants) and the
>    right one must be ordered. The MC-612 is currently driving the Mahle, so the
>    answer exists on the boat. *(The Zeus ships with both harnesses included — a
>    minor point in its favour if this proves awkward to establish.)*
> 4. **Then order**, and install as parts arrive
>
> *Nothing gets mounted twice, and everything installed carries to lithium
> unchanged.*

### Phase 0 — owner, this season and autumn *(no hired labour, no disruption)*

**Hardware cost: $733.21.** Fisheries Supply, 31 July 2026.

| Item | Price |
|---|---|
| Wakespeed WS500 | **$584.99** |
| Victron BMV-712 | **$148.22** |
| Solar | **$0 — everything already purchased** |
| Shunt for the WS500 | **$0 — shared with the BMV's** |
| **Hardware total** | **$733.21** |
| Consumables and incidentals | ≈ $150–270 |
| **Realistic all-in** | **~$1,000** |

*Incidentals: a **3 A ATC fuse and sealed holder** for the WS500's battery sense
wire (specified in its manual), **twisted-pair instrument cable** to extend the
shunt sense wires, 14 ga wire, lugs and heat shrink for harness extensions, a
**panel adapter or blank** where the Xantrex comes out, plus clamps, ties and
terminal protection.*

> **For $733 and owner labour, Phase 0 buys:** the alternator side of §1 fixed
> (tail-current termination), trustworthy consumption data, two unsupported
> instruments retired, a physical gauge retained, and the solar array finally
> running. **All of it carries into the lithium conversion unchanged.**

| | Task | Why now |
|---|---|---|
| ✅ | **Diagnostic readings** — 30 July, 31 July and 1 August ([Diagnostic Sessions](https://github.com/hishma/svpacificloon/wiki/Diagnostic-Sessions)) | Done. `Batt AmpHrs` confirmed at 180 min; tail current 1.5 A |
| ⬜ | **Consumption log** | **Still the top blocking item** for sizing anything |
| ⬜ | **Split the bank** — isolate string B (§9.1) | Stops the damage to position 4 |
| ⬜ | **Install the solar** — everything is bought | Chemistry-agnostic, and the only tail-current-capable source |
| ⭐ | **Install the Wakespeed WS500** | **Fixes the alternator side of §1.** Carries to lithium with a DIP-switch change — no rework |
| ⬜ | **Move the MC-TS-B lead from #14 to #15** | Restores cold-weather compensation for autumn *(moot if the WS500 goes in first — it brings its own sensing)* |
| ⬜ | **Set the Duo Charge to program #6 (AGM)** if it isn't | It has been running a lead-acid profile into an AGM start battery |
| ⬜ | Trace the 0.3 A residual draw | 7.2 Ah/day, source unknown |
| ⭐ | **Consider bringing the battery monitor forward** — BMV-712 | See below |
| ⭐ | **Measure the compartment height profile, then build the battery platform** | See below |

> ### Build the battery platform in Phase 0, not Phase 1
>
> The compartment floor follows the hull curve and the batteries go in
> side-mounted, so a platform or cradle is needed. **Doing it yourself, in advance,
> takes the single most under-quoted item out of the hired scope** — and it is the
> part not visible until the old batteries are out.
>
> 1. **Measure** clear height at 8, 10, 12 and 14 in of depth
> 2. **Design and build** for 2 × LFP Smart 200 Ah side-mounted —
>    **12.64 in wide × 5.98 in high × 9.33 in deep** each
> 3. **Fit-check** when the batteries arrive
> 4. The installer then does electrical work on a prepared compartment
>
> **It also derisks the decision.** Any nasty surprise in that compartment surfaces
> *months* before the conversion rather than with an electrician on the clock — and
> if the space turns out more generous than assumed, Option C comes back into play
> while there is still time to change course.

> ### The battery monitor is worth pulling into Phase 0
>
> **Daily consumption is the top blocking item for the whole battery decision — and
> the instrument measuring it cannot be trusted.** The Xantrex has no model number,
> a generic manual, an ambiguous 90 Ah reading, and may never satisfy its own sync
> criteria.
>
> A **BMV-712** (see §5.8) is inexpensive, **carries to lithium with no rework**, and
> buys four things at once:
>
> - **Trustworthy consumption data** — the input everything else depends on
> - **Bank voltage and temperature to the MPPTs over VE.Smart**, which the Xantrex
>   cannot provide, so the solar install lands better
> - **A shunt the WS500 can share** — 500 A / 50 mV, matching its default exactly
> - **Both unsupported instruments retired**, per the maintainability guideline
>
> *Fitting it before the weekend log would give a measurement worth relying on.
> Fitting it after means repeating the exercise.*

*None of this is wasted under the lithium path. The MC-TS-B lead is the only item
that reverses, and it is one wire — or superseded entirely by the WS500.*

### Phase 0+ — an option: bring the inverter/charger forward

*Not the base plan, and the 31 July reading did not force it — see the urgency note
below. A defensible variant on its own merits.*

**Move the MultiPlus, DMC and Cerbo into Phase 0, owner-installed.** They are not
lithium-specific, so no insurance trigger, and the case rests on four things:

| | |
|---|---|
| **Panel work consolidates** | The BMV-712 needs the Xantrex hole resolved; the DMC needs a mounting position. **One session instead of two**, and panel work is fiddly |
| **Hired scope shrinks** | Removes **3–4 hrs** from Phase 1 — **$500–650 back** at $160/hr |
| **You learn it first** | Better to meet VEConfigure with an AGM bank than a new lithium one. Serves "maintain it myself" directly |
| **The MS2012's faults are present now** | The stage-entry rule means some shore charges do nothing. The load-and-retry workaround exists because of it |

**Cost:**

| | |
|---|---|
| Hardware now | ~$815 — MultiPlus $445.29 + DMC $120.48 + Cerbo $249.45 |
| Phase 0 total | ~$1,000 → **~$1,850** |
| Less labour saved in Phase 1 | −$500–650 |
| **Net cost of moving it forward** | **~$165–315** |

**Cost in disruption:** removing the MS2012 means **no AC and no shore charging**
until the MultiPlus is in — a day or two. **Schedule it between trips**, not
opportunistically. Allow 4–6 hours.

> **What it leaves:** Phase 1 becomes **batteries and BMS only** — the narrowest
> possible hired scope, the cheapest, and the least likely to go wrong.

> ### ⬜ Precondition: one measurement, and the rest is solvable
>
> **The MultiPlus is 15.98 in tall against the MS2012's 13.75** — it needs **~2¼ in
> more vertical run**, and gives back 2.81 in of width and 4.06 in of depth.
>
> **The installation as inspected 31 July:** the MS2012 is **mounted inverted** on
> a **side wall** of a cabinet, with the **curved hull as the back wall** and two
> circular vents above it into the cabin. A wooden shelf sits in front of it.
>
> **Most of the obstacles turned out to be soft:**
>
> | | |
> |---|---|
> | **Shelf in front** | ✅ Removable, and can be trimmed to fit or left out |
> | **Ventilation** | ✅ More vents can be added; a small fan as a last resort. *The MultiPlus is fan-assisted already* |
> | **Mounting surface** | ✅ Continuous fiberglass where the taller unit's fixings would land |
> | **Cable routing** | ✅ **Favours the MultiPlus.** The heavy runs come in from the left and currently **loop up and over** to reach top terminals — an artefact of the inverted mount. Bottom entry meets them **lower and more directly**, and the existing slack looks generous |
> | **Depth against the hull** | ✅ Projecting **3.94 in instead of 8.00** matters more than the number suggests — the hull curves, so available depth varies with height, and a shallower unit places more freely |
>
> ⚠️ **The MultiPlus cannot be mounted inverted.** Victron permit horizontal or
> vertical, vertical preferred — not terminals-up, since water would run down the
> cables into them. So the cable approach changes regardless.
>
> **Assessment 1 August 2026: reasonably confident there is enough space.** Not a
> precise measurement, but a considered look at the actual installation.
>
> ✅ **So Phase 0+ is viable.** The remaining precision — exact clearance to the
> vents, and where the extra 2.23 in is taken from — can be settled when the
> cardboard template goes up, before ordering.

✅ **The urgency question is answered.** The `Batt AmpHrs` change **did** take
effect — absorption confirmed at **180 minutes, exactly** on 31 July, with tail
current tapering to 1.5 A ([Diagnostic Sessions](https://github.com/hishma/svpacificloon/wiki/Diagnostic-Sessions) Session 2). The MS2012 is
therefore adequate for a 220 Ah string in the interim, and **Phase 0+ stays
optional.** The 12.8 V absorption skip is unaffected by this and remains the reason
the MultiPlus is eventually required.

### Phase 1 — off-season, hired *(the lithium conversion)*

**Hardware: $4,133 priced, ~$4,200–4,500 realistic.** Full itemisation in
[LFP Conversion Costs](https://github.com/hishma/svpacificloon/wiki/LFP-Conversion-Costs) §5a.

| Section | Amount |
|---|---|
| Batteries and BMS | $3,023.55 |
| MultiPlus, DMC, Cerbo, MK3-USB | $876.25 |
| Cables and accessories | $102.86 |
| Class T fuse and block | $130.43 |
| Disposal | $0 — Fisheries take the old batteries |
| **Priced** | **$4,133.09** |
| Cable, lugs, BMS link | ❓ |
| **Labour** | **~15–25 hrs** — see below |

#### Labour estimate

*Scope-based, for judging quotes rather than budgeting.*

| Task | Hours | Who |
|---|---|---|
| ~~Remove 4 AGMs, off the boat, disposal run~~ | — | **Owner** |
| ~~Mount 2 LFP — platform, restraint~~ | — | **Owner, in Phase 0** |
| Remove MS2012, ME-RC, Duo Charge | 2–3 | Hired |
| Mount and wire the Smart BMS 12/200 | 2–3 | Hired |
| Mount and wire the MultiPlus — AC and DC | 3–4 | Hired |
| Class T, bus bars, cable fabrication and routing | 3–5 | Hired |
| DMC and Cerbo — panel work, VE.Direct, VE.Bus | 2–4 | Hired |
| Configuration and commissioning | 2–4 | Hired |
| Testing, documentation, handover | 1–2 | Hired |
| **Billed total** | **15–25 hrs** | |

**Prep cable and lugs in advance** and it trends toward the lower end. **The hired
scope is now purely electrical** — nothing heavy, nothing fabricated, nothing that
needs discovering with an electrician on the clock.

**At $160/hr: $2,400 – $4,000.**

> **Every hour taken on yourself is worth $160.** The platform fabrication alone —
> 3–6 hours — saves **$480–960**, and battery removal and the disposal run save
> another **$320–480**. Owner participation on this job is worth roughly
> **$800–1,400**, before counting the value of understanding the system you will
> be maintaining offshore.

> **A quote at 10 hours suggests something has been missed; one at 40 suggests
> either access problems they have spotted and you have not, or padding.** Ask for
> commissioning to be itemised separately — it is the part most often compressed,
> and the part you most want done properly.

| | Task |
|---|---|
| ⬜ | **2 × Victron LFP Smart 200 Ah + Smart BMS 12/200** |
| ⬜ | **MultiPlus 12/1200/50-16** replacing the MS2012, plus remote — *unless brought forward under Phase 0+* |
| ⬜ | **Remove the Duo Charge** — not replaced |
| ⬜ | **BMV-712** replacing the Xantrex *and* the Ample Power monitor — *unless brought forward to Phase 0* |
| ⬜ | Class T fuse, cabling, mounting, ABYC restraint |
| ⬜ | Reconfigure the WS500 to a LiFePO4 preset |
| ⬜ | Reconfigure both MPPTs for LFP, **temperature compensation off** |

> **The hired scope is narrower than it looked.** With the regulator and solar done
> in Phase 0, the winter job reduces to the battery bank, the BMS, and the
> inverter/charger. **The MultiPlus is not itself lithium-specific** — if you would
> rather install it yourself, the hired scope could narrow further to just the bank
> and BMS. Worth weighing against having one installer responsible for the whole
> charging path.

### Deliberately not doing

- **A new AGM bank.** Costed in §2: two banks over ten years come to more than one
  lithium bank carrying 45% more usable capacity
- **Leaving the bank assembled.** Position 4 degrades on every cycle
- **Buying the MultiPlus mid-season.** No charging deficiency remains on a split
  bank, and the 31 July reading confirmed the MS2012 is adequate in the interim

---

## 7. What still gates each phase

**Phase 0:**
- ✅ `Batt AmpHrs` — took effect, 180 minutes confirmed exact (31 July)
- ✅ Tail current — 1.5 A on the assembled bank, below the 2.2 A criterion for 440 Ah
- ⬜ **Is string A worth keeping?** Not yet answerable — it needs the split, then a
  rest, then equalization. Its spread is a healthy 0.10 V so far
  ([Diagnostic Sessions](https://github.com/hishma/svpacificloon/wiki/Diagnostic-Sessions) Session 3)
- ⬜ Consumption log — **the top blocking item for sizing anything**

**Phase 1:**
- ⬜ **Compartment height profile** at 8, 10, 12 and 14 in of depth. Still
  unmeasured, and it gates the battery choice
- ⬜ **Vertical clearance** where the MultiPlus would mount — ~16 in
- ⬜ **Sensata** on Rev 1.8 — could change §5.6 entirely
- ⬜ Installer availability and quote — the labour cost is not yet in any document

---

## 8. What would change this plan

Now that §2 is costed rather than asserted, the sensitivities are known. In order of
how much they move the answer:

### 1. A horizon shorter than about five years — *this one reverses the verdict*

Everything in §2 assumes ten years, which is what makes AGM a **double** purchase. On
a five-year horizon it is bought once, and $1,752.68 against $3,468.55 decides it the
other way. **This is the only sensitivity that changes the chemistry**, and §1's
"last boat, ~10 year horizon" is the assumption holding it in place. If that changes,
re-run §2 before anything else.

### 2. The usable-capacity figures

The 220 and 320 Ah figures drive cost per amp-hour more than any price in the table.
AGM at 50% DoD is convention rather than a limit; LFP at 80% is a Victron rating
point (2,500 cycles). Push AGM to 60% or LFP down to 70% and the unit-cost gap
narrows appreciably — though the direction survives across the whole plausible range.
**Daily consumption and the compartment height profile are the two measurements that
would settle it**, and both are still outstanding.

### 3. What the split reveals about string A

Friday's and Saturday's readings are in: string A holds a **0.10 V** spread and looks
worth saving; string B is at **0.66 V**, over twice the 0.30 V at which Lifeline call
for conditioning. The remaining test is string A **after** the split — rested, then
equalized, then capacity-tested.

A healthy string A does **not** change the chemistry verdict, since §2 favours
lithium on cost regardless. What it changes is urgency, and one argument: it would
show that corrected configuration plus solar can deliver a full charge, weakening the
case that AGM would fail early again — see §1.

### 4. What the deferred $1,752.68 could earn

AGM's only financial advantage is pushing a bank purchase to year five, and how much
that is worth depends entirely on what the options are compared *with*:

| Comparison | Break-even real return |
|---|---|
| Bare AGM vs option 4 | **0.43%** — AGM wins on present value at almost any rate |
| Equally equipped (2c vs option 4 + monitor, regulator) | **6.6%** — an ordinary market return |

Below the relevant figure lithium wins outright; above it, deferral is defensible on
finance alone. §4 sets out why the rest of the frame still argues against waiting.

---

**None of these change the destination**, and three of the four change only timing.
Only a materially shorter horizon changes the chemistry.
