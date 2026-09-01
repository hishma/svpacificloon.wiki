Component-by-component inventory and a phased path to lithium.
Written 31 July 2026.

Companion to [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) (diagnosis
and detail), [Battery Comparison](https://github.com/hishma/svpacificloon/wiki/Battery-Comparison)
(battery options) and [LFP Conversion Costs](https://github.com/hishma/svpacificloon/wiki/LFP-Conversion-Costs)
(costs).

---

## TL;DR

**Three tracks. A and B happen regardless — only C is a decision.**

| | Track | What it is | Cost |
|---|---|---|---|
| **A** | **Solar** | Two SmartSolar 75/10 and 145 W of panels. The only source aboard that terminates on tail current | **Already incurred** |
| **B1** | **Immediate work** | Split the strings, correct configurations, one relocated wire. **Gets the season finished** | **$0** |
| **B2** | B1 + the monitor, optionally the regulator | Pulls forward what C2 and C3 buy anyway, and turns the season into evidence | $148.22 – $733.21 |
| **C1** | Replace with absorbent glass mat (AGM) | 4 × GPL-4CT, nothing else changed | $3,505.36 over ten years |
| **C2** | AGM + components | Monitor, regulator, charger/inverter, in tiers | $3,653.58 – $4,683.57 |
| **C3** | **Lithium — recommended** | 2 × lithium iron phosphate (LFP) Smart 200 Ah + battery management system (BMS) + charger/inverter + monitor + regulator | **$4,201.76** |

*Ten-year figures, hardware only. A and B are detailed in §6, C is costed in §2.
Spares are a separate ~$600–750 decision, §7.*

- **C3 wins on both measures** — it costs less over ten years than the cheapest AGM
  path and carries **45% more usable capacity**. 220 usable Ah is AGM's ceiling in
  this compartment at any price
- **The kit:** 2 × Victron LFP Smart 200 Ah + Smart BMS 12/200 · Wakespeed WS500 ·
  MultiPlus 12/1200/50-16 · BMV-712. Alternator direct to the bank through the BMS
- **Installed, C3 plus the monitor and regulator is ~$5,500–5,800** in hardware
- **Your guidelines decided two things:** wariness of software complexity settles the
  **Smart BMS build** over the Lynx NG build, and the WS500 over the Zeus

> **A note on naming.** Tracks are **A, B, C**. The two Victron battery architectures
> are called the **Smart BMS build** — LFP Smart 200 Ah + Smart BMS 12/200 — and the
> **Lynx NG build** — Lithium NG 200 Ah + Lynx Smart BMS NG. Both are costed in
> [Battery Comparison](https://github.com/hishma/svpacificloon/wiki/Battery-Comparison).

---

## 1. The frame

The house bank is failing, and recovery is a long shot. The corrections now being
made are partly to rescue what remains and mostly to protect what replaces it.

**Why it failed is not settled, and the plan should not pretend otherwise.** Chronic
undercharging is the leading explanation, and §1 of
[DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) sets out the
mechanism. But the evidence separates into three kinds:

| | |
|---|---|
| **Already corrected, at no cost** | `Batt AmpHrs` 400→1000 (absorption 90→180 min), the MC-TS-B lead on MC-612 terminal #14 rather than #15, the Nanopulser removed, `Charge Rate` and `LowBattCutOut`. These were configuration and wiring, not component capability |
| **Genuine component limits** | The Magnum skipping absorption entirely above 12.8 V, and the MC-612 terminating on field percentage rather than tail current. Neither is settable |
| **Unfalsifiable** | **Position 3 may simply be a bad unit.** Four years against a five-year warranty is inside the range one bad battery explains without any systemic cause |

> **⚠️ No service-life precedent is available.** It is tempting to ask *"if the
> charging was inadequate, why did the previous bank last so long?"* — but the
> records do not support that premise. There is no documented replacement between
> 2007 and 2022, and **absence of a record is not evidence that none happened.**
> Timeline and reasoning in
> [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §9.
>
> **What is constant is the charging.** The Magnum and MC-612 have been aboard since
> 2009, unaltered. The 2022 refit added intermittent refrigeration load *and* doubled
> bank capacity — opposite directions, with nothing measuring which won — so it
> neither explains the failure nor absolves the charger.

**Two consequences.** Buying components is a bet on a diagnosis, so the cheapest
items that *reveal* whether the bank now reaches full — the monitor, and the solar
already owned — earn their place ahead of the ones that fix a presumed cause. And
the failure may recur whatever is installed, which argues for the chemistry that
tolerates the boat's actual usage rather than the one that depends on correcting it.

**Where it's going.** Lithium, before retirement in 2–3 years, while income
exists. Then long-distance cruising: days at sail or anchor, limited shore power,
limited solar, and **less motoring than now**.

> **Out of scope here: labour, American Boat and Yacht Council (ABYC) compliance, and scheduling.** Every figure is
> hardware, which keeps the options comparable. They are tracked separately — but
> not because they are independent. ABYC requirements could dictate fusing, cabling
> or mounting; who does the work could rule a configuration in or out; and prices and
> availability move.
>
> **Read the figures as a basis for choosing a direction, not as a quote.** They are
> good enough to decide between AGM and lithium, and they will change as the work is
> specified and done.

### The guidelines, and what each one decides

These are not preferences to note and forget. Several of them settle open
questions in the other documents.

| Guideline | What it decides |
|---|---|
| **Complexity and software dependence concern me** | The **Smart BMS build** over the Lynx NG build, decisively — see §4. Also **WS500 over Zeus** |
| **Offshore and remote — maintenance is hard** | Favours hardware protection over controller area network (CAN) choreography, and devices with hardware fallbacks |
| **Maintainability is prime** | **Replace the two unsupported instruments.** A Xantrex with no model number and an Ample Power monitor from a defunct vendor are liabilities |
| **Space is at a premium** | **Sets the capacity ceiling — see below.** Also: the Smart BMS build fits; the Lynx NG build needs a busbar system and distributors |
| **Power needs will grow** | The 145 W array will want expanding. The 75/10 controllers cap that (§5.9), but controllers are cheap and replaceable, so it is not a real constraint |
| **⭐ How much capacity** | **As much as fits the compartment at a reasonable price.** Demand is expected to grow, so the binding constraint is space, not a calculated daily figure — which is why the height profile gates the order and consumption does not |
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
choreography** wherever there is a choice — which is what settles the **Smart BMS
build** over the Lynx NG build in §4, and the WS500 over the Zeus.

---

## 2. Track C — replacing the bank, costed over ten years

*Splitting the bank is not an option here. It stops position 4 being driven above its
ceiling every cycle, it has to happen whatever is decided, and it lives in §6 Phase 0.*

**How to read this table**

- **Ten-year service horizon**, so the AGM options are purchased **twice**
- **⭐ That rests on a five-year practical service life for AGM** — Lifeline's
  warranty period, and the current bank failed inside it. **No documented
  counter-example exists on this boat**; the pre-2024 records are incomplete and
  establish nothing about how long the previous bank lasted
  ([DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §9).
  Longer would be welcome and is not something to plan on
- **Labour is excluded** throughout
- **A baseline common to every option**, so it discriminates between none of them:
  solar installed (already owned), the MC-TS-B lead moved from MC-612 terminal #14 to #15, and
  the Magnum settings corrected
- **Capacity is always compared as *usable* amp-hours — 220 for AGM, 320 for
  lithium, a 45% increase.** AGM at **50% depth of discharge (DoD)**, LFP at **80%**, the latter confirmed
  against Victron's datasheet, which rates **2,500 cycles at 80% DoD** (3,000 at 70%,
  5,000 at 50%)
- **Never compare the nominal figures.** They point the opposite way — lithium is
  400 Ah against AGM's 440 — because the depth-of-discharge limits differ by
  chemistry. Nominal appears in this document only in specifications and engineering
  calculations (end-amps, alternator sizing, recharge times), never as a comparison
- Options **C2a–C2c are cumulative** — each includes the components of the row above.
  **They are ordered by what matters most first:** the charger fixes the fault that
  caused this, the monitor is how you would know, and the regulator is the one most
  defensibly skipped

| | Bank | Usable | vs 220 | Components | Upfront | Deferred | **10-yr** | **Per yr** | **$/usable Ah** |
|---|---|---|---|---|---|---|---|---|---|
| **C1** | AGM | 220 | — | none | $1,752.68 | $1,752.68 | $3,505.36 | $350.54 | $15.93 |
| **C2a** | AGM | 220 | — | monitor | $1,900.90 | $1,752.68 | $3,653.58 | $365.36 | $16.61 |
| **C2b** | AGM | 220 | — | monitor, charger/inverter | $2,345.90 | $1,752.68 | $4,098.58 | $409.86 | $18.63 |
| **C2c** | AGM | 220 | — | monitor, charger/inverter, regulator | $2,930.89 | $1,752.68 | $4,683.57 | $468.36 | $21.29 |
| **C3** | 2 × LFP | 320 | **+45%** | monitor, regulator, charger/inverter, **+ BMS** | $4,201.76 | — | **$4,201.76** | $420.18 | **$13.13** |

***C2c and C3 carry the same three components.** The only differences between them
are the bank and the BMS, which lithium requires and AGM does not — so that pair is
a straight like-for-like, and C3 comes out $481.81 cheaper with 45% more usable
capacity.*

*A single LFP — 200 Ah nominal, 160 usable — would cost $2,063.24 and is the
cheapest line available. It is **not a candidate**: it gives up **27% of the usable
capacity the boat has today**, against a frame that expects demand to grow. Listed
only to show what lithium costs at present capacity.*

*AGM is 4 × GPL-4CT at $438.17 each. Lithium is the LFP Smart 200 Ah at $1,405.31,
of which **two** is the maximum the compartment takes.*

> ⚠️ **Major components only — this is a comparison, not a budget.** The table prices
> the batteries, BMS, charger/inverter, monitor and regulator, and nothing else.
> Control accessories, cabling, fusing, spares and disposal are excluded because
> every path needs them; **§6 budgets the installation and §7 the spares.**
>
> **Use §2 to choose a chemistry and §6 to decide what it costs.** §2's $4,201.76 and
> the ~$5,500–5,800 installation total are not the same kind of number.

| Function | Part | Cost | Why |
|---|---|---|---|
| **monitor** | Victron BMV-712 | $148.22 | Shows whether the bank actually reaches full; retires two unsupported instruments |
| **regulator** | Wakespeed WS500 | $584.99 | Alternator terminates on tail current instead of field percentage |
| **charger/inverter** | Victron MultiPlus 12/1200 | $445 | Removes the 12.8 V absorption skip and replaces the MS2012's inverter function. **Mandatory for lithium** — Rev 1.8 cannot reach LFP voltages |
| **BMS** | Victron Smart BMS 12/200 | $212.93 | Required by the chemistry; provides the pre-disconnect signal |

### What the numbers say

**C3 beats the AGM options it is comparable with, and loses to the one it isn't.**

| Against | 10-year | C3 is | Capacity |
|---|---|---|---|
| **C1** — bare AGM | $3,505.36 | **$696.40 more** | +45% |
| **C2a** — + monitor | $3,653.58 | $548.18 more | +45% |
| **C2b** — + charger/inverter | $4,098.58 | **$103.18 more** | +45% |
| **C2c** — + regulator | $4,683.57 | **$481.81 less** | +45% |

**C2b is the realistic AGM purchase** — new batteries, the charger that fixes the
fault, and the monitor that shows whether it worked. **It lands $103.18 below C3 over
a decade, for 100 fewer usable amp-hours.** Against C2c, C3 is $481.81 cheaper *and*
larger.

> ### ⚠️ C1's price advantage is the least secure number in this table
>
> **C1 is the only row that buys no charger**, so a new bank goes in behind the
> MS2012 unchanged. Two of its faults survive that:
>
> - **The 12.8 V stage-entry skip.** Firmware, not adjustable. Connect shore power
>   while the bank reads fairly full and it floats without charging — the behaviour
>   observed live on 1 August at 8.8 A under a `Full Charge` display
> - **Termination on a timer**, so nothing confirms a charge ever completed
>
> *Absorption duration is no longer among them: `Batt AmpHrs` at 1000 gives
> 180 minutes, which covers Lifeline's 3-hour requirement up to 50% depth of
> discharge. That fix was free and is already made.*
>
> **A workaround exists and is proven** — run the bank below 12.8 V before connecting
> — but it is manual, required every time, and fails silently when forgotten.
>
> **So C1 buys new batteries into the charging regime that produced the current
> outcome**, improved only by the free absorption-time correction. Every AGM row is
> costed at five years and two purchases; **C1 is the row where that assumption is
> hardest to defend**, and its whole case is the $696.

**C1 is genuinely the cheapest thing on the board**, and that should be said plainly
rather than argued away. What it buys is the configuration that just failed: no
monitor, so no way to see whether the bank reaches full; no regulator, so the
alternator still terminates on field percentage; and the 12.8 V absorption skip
untouched. **It is cheapest because it changes nothing.**

**AGM gets worse as it gets better.** Every upgrade buys reliability rather than
amp-hours, so the unit cost climbs $15.93 → $21.29 while capacity stays at 220 — and
C2c ends up costing more than C3 for less.

**C3 has the lowest unit cost on the board at $13.13 per usable amp-hour**, against
$15.93 for the cheapest AGM and $21.29 for the most equipped.

**AGM's advantage is deferral** — $1,752.68 pushed to year five. **Against C2c the
break-even is 6.6%.** Against C1, C2a and C2b there is none, because all three are
cheaper outright.

**What C3 includes, and why.** Only two of its four components are forced by the
chemistry — the other two are a deliberate choice to build the system properly:

| Component | Forced by lithium? | |
|---|---|---|
| **BMS** | ✅ **Yes** | The chemistry cannot run safely without one |
| **charger/inverter** | ✅ **Yes** | The MS2012 at Rev 1.8 cannot produce LFP voltages |
| **monitor** — BMV-712 | ❌ No | The Smart BMS reports cell voltages over Bluetooth. **Included anyway** — it retires two unsupported instruments and is the only way to see whether the bank reaches full |
| **regulator** — WS500 | ❌ No | The MC-612 can reach LFP voltages (§12.2 — `Bu` 14.1–14.8, `Au` 13.5–14.8, `Fu` 13.0–13.8), and the Smart BMS handles load-dump in hardware. **Included anyway** — the alternator is this boat's main charge source and the MC-612 terminates on the wrong criterion |

A lithium bank without them would cost **$3,468.55**. That configuration is not
planned, so it is not in the table — but it is the number to reach for if the
budget has to move.

**The premium is systemic, not per-amp-hour.** Four GPL-4CTs drop into the existing
system unchanged. Lithium cannot: the BMS is mandatory and the MS2012 at Rev 1.8
cannot produce LFP voltages, so the charger goes with it. That asymmetry — not the
battery price — is what makes lithium *feel* expensive.

**One effect sits outside the table.** Victron give round-trip efficiency as 92% for
LFP against 80% for lead-acid, falling to *"50% or even less"* in the 70–100% state of charge (SOC)
band — which is exactly where §1 Finding 4 says this boat operates. That is not
capacity; it is engine hours and solar harvest that never reach the battery, and it
is worst precisely where this boat lives.

> ⚠️ **The one caveat against C3.** LFP charge range is **+5 °C to +50 °C**.
> "Rarely drops below 40 °F" is 4.4 °C — thinner margin than it sounds. Discharge is
> unaffected down to −20 °C, and §4 covers why heating was judged not to be a
> differentiator, but the charge limit is real.

**Verdict: C3.** Not the cheapest line — C1 is — but the cheapest *per usable
amp-hour*, $103.18 above C2b while carrying 45% more capacity, and cheaper than C2c
outright. The $696.40 it costs over C1 buys a monitor, a correct alternator
regulator, a charger that does not skip absorption, and a bank that is not at its
capacity ceiling on the day it is fitted.

**The single-battery variant is rejected** despite being the cheapest line in the table: a single
battery gives up **27% of the usable capacity the boat has today**, against a frame
that expects demand to grow. It is in the table to show what lithium costs at
today's capacity, not as a candidate.

> **§6 and §2 now describe the same system.** C3 includes the monitor and regulator,
> so its $4,201.76 is what track C installs — no reconciliation needed.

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

*Why the alternator connects **directly** rather than through a DC-DC is a separate
argument, in [LFP Options](https://github.com/hishma/svpacificloon/wiki/LFP-Options)
— "Why the alternator connects directly".*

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

The comparison document had the **Smart BMS build** (LFP Smart + Smart BMS 12/200)
ahead of the **Lynx NG build** (NG + Lynx) on space and system cost. **The stated guidelines widen that
gap considerably.**

| | **Smart BMS build** — LFP Smart + Smart BMS 12/200 | **Lynx NG build** — NG + Lynx Smart BMS NG |
|---|---|---|
| Boxes to fit | **One BMS** | BMS + 1–2 distributors (+ GX for Distributed Voltage and Current Control (DVCC)) |
| Protection mechanism | **Hardware** — current limiting, contacts | CAN, DVCC, software choreography |
| Software dependence | Bluetooth for config, otherwise autonomous | DVCC is the intended architecture |
| Failure modes to understand | Few | More, and more interacting |
| Offshore serviceability | Fewer parts, simpler diagnosis | More parts, more protocol |

> **"Complexity concerns me, as does over-reliance on technology and software"
> reads as a specification, and the Smart BMS build meets it.** The Lynx NG build is the better-integrated
> system for someone who wants integration. The Smart BMS build is the better one for someone
> who wants to understand it at 3 a.m. in a remote anchorage.

**Recommendation: the Smart BMS build**, and the guidelines make it a clearer call
than cost alone did. *(Both architectures are costed against the other candidates in
[Battery Comparison](https://github.com/hishma/svpacificloon/wiki/Battery-Comparison),
where they appear as Victron LFP Smart 200 Ah + Smart BMS 12/200 and Victron Lithium
NG 200 Ah + Lynx Smart BMS NG.)*

This is also where §1's robustness tension resolves. It doesn't choose between
chemistries — the monitor, regulator and charger/inverter appear on every path in §2
— but it does choose between *architectures*, and the Smart BMS build is the one
whose protection is hardware rather than choreography.

### Would waiting buy a better battery?

The one argument for deferring that isn't just cash flow. Cells get cheaper and
denser, so a bank bought in five years might be both.

**On price, it doesn't close the gap.** Batteries and BMS are $3,023.55 of C3's
$4,201.76 — most of the bill, so cell prices matter here more than they would against
the installation total. But a 30% fall saves roughly $900, and deferring costs an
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

### Where the lithium path lands

![Proposed lithium charging system schematic](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/pacific-loon-charging-schematic-future.svg)

**The same proposal in block form**, which is the version to work through with anyone
else — part numbers and connections rather than symbols:

![Proposed lithium system, positive side, block form](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/pacific-loon-charging-positive-future.svg)

![Proposed lithium system, negative side, block form](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/pacific-loon-charging-negative-future.svg)

✅ **The ANL 200 A is removed at the conversion, not re-rated.** The main positive run —
battery 1 positive, through the ANL, to the ANL load stud — was read as **2/0 AWG**
on 31 August 2026, which is the minimum gauge a **300 A Class T** may protect. So the
Class T takes over as the main battery fuse and the existing cable carries over
unaltered. **A 200 A ANL retained downstream would sit exactly at the BMS's own 200 A
ceiling** — a nuisance-trip candidate rather than a layer of protection — **and an ANL
is the wrong device in a lithium system anyway**: the interrupt rating the §D note
specifies Class T for is the reason, and the BMS's documented **EDS** fail-short mode is
precisely when the bank's full fault current would reach it.

### ⭐ Design rule — no protection that depends on remembering

**Rank every protection three ways, and reject the third.**

| Tier | | Verdict |
|---|---|---|
| **Structural** | Nothing to do. Cannot be forgotten | **Best** |
| **Visible state** | Can be got wrong, but you can see which way it is set | **Acceptable** |
| **Invisible state, needs memory** | Depends on someone doing the right thing at the right time, with nothing showing they did | ⚠️ **Never** |

> **This rule was earned, not assumed.** A toggle on the Duo Charge's ON/OFF wire was
> recommended to recover its 500 mA standby draw, and rejected on this ground: it needed
> flipping several times a day from memory, nothing showed its position, and **left off
> it silently strands the start battery**, which has no other charge path. See
> [Open Questions](https://github.com/hishma/svpacificloon/wiki/Open-Questions) §1.

**Most of the lithium design is tier 1, which is why it is a good design:**

| | |
|---|---|
| **Load dump** | The start battery sits permanently on the BMS's Alternator/Starter Batt+ node. **Structural, not a mitigation anyone has to remember** |
| **Charge disconnect** | The BMS opens ATC; the MultiPlus and both MPPTs stop |
| **Cold charging** | Pack temperature reaches the BMS over the M8 cables and charging stops. **This matters — charging LFP below freezing damages it permanently** |
| **Fault current** | Class T at the battery. Passive |
| **Bypass** | All system current passes through the BMS, so its protection cannot be defeated by forgetting anything |

**Tier 2, and acceptable:** the **Emergency Cross Connect**. A key sticking out of the
panel is visible. **That is exactly why it is a sound manual control where a toggle was
not**, and it is a stronger point in its favour than the cost comparison in §5.2.

---

#### ⚠️ Open — the pre-alarm reaches no one

**The BMS pre-alarms when any cell drops below 3.1 V, then disconnects the load at
2.8 V.** [LFP Options](https://github.com/hishma/svpacificloon/wiki/LFP-Options) designs
that contact into the **regulator's** charge-disable input — machine to machine, and
worth doing.

⚠️ **But nothing in the plan tells a person.** As drawn, **the first human-visible sign
of a bank about to go offline is the bank going offline** — lights, instruments and
autopilot together, with no warning. **That is the same silent, asymmetric failure the
design rule above rejects, built into the new system.**

| Fix | |
|---|---|
| ⭐ **A buzzer or lamp at the panel**, driven from the pre-alarm contact | Converts a silent failure into a warned one. Cheap, passive, nothing to remember |
| **The same contact into the Cerbo** | Gives a VRM alert away from the boat as well |

⬜ **Settle the contact's type and polarity at design time** — it has to drive both the
regulator's charge-disable input and an indicator. §5.4 and
[LFP Options](https://github.com/hishma/svpacificloon/wiki/LFP-Options) carry the
regulator half.

---

#### ⚠️ The jump pack is tier 3 by nature

**Its state is invisible and it needs periodic checking** — the flaw the design rule
rejects. Leaving it permanently on charge reduces that but does not remove it.

> ⭐ **So if the Emergency Cross Connect turns out to bridge on the battery side, prefer
> it over the jump pack.** Visible state, no maintenance, and already installed. **That
> is a better reason than the cost argument in §5.2**, and it should decide that choice.
>
> The jump pack keeps its one advantage — it still works when the BMS itself has failed
> — so it remains worth carrying as a backstop. **It should not be the primary answer if
> the Cross Connect can be.**

---

#### ✅ Decided — move the windlass to the Alternator / Starter node

**Lewmar H3, 12 V, 1000 W, 85 A at working load**, with a **110 A** breaker — part
`68000350`, the rating their manual specifies. Read at the boat 31 August 2026.

**It is on the house bus today, and it should not be under lithium.**

| | |
|---|---|
| ⭐ **It leaves the BMS's 200 A budget** | 85 A is the only load found that came close to Option B's cap. On the Alternator / Starter node it is **not behind the BMS at all** |
| **It follows Lewmar's own instruction** | *"Keep windlass wiring separate from other wiring, and **connect to starter battery where possible**."* |
| **The alternator supplies it directly** | Which is what a 120 A alternator is for, and it is the case Lewmar assume |
| **The start battery is not drawn down** | ✅ **The engine is always running when the windlass is used** — confirmed 1 September 2026. That is the condition the whole arrangement rests on |

> **It also cleans up the Class T load list.** Without the windlass the worst case is the
> MultiPlus's ~208 A surge alone, rather than 85 + 208 = 293 A against a 300 A fuse.
> **300 A stays right** — [LFP Conversion Costs](https://github.com/hishma/svpacificloon/wiki/LFP-Conversion-Costs)
> §D notes 250 A *"sits uncomfortably close"* — but now with margin instead of 7 A.

✅ **The cable carries over unchanged.** It is **2 AWG**, which is Lewmar's own figure for
a 50–80 ft round trip and well above what a 110 A breaker asks of it.

⬜ **The only unknown is the move itself** — how far the windlass cable's termination sits
from the start battery. If both are in the engine bay it is short.

> ⚠️ **This holds only while the engine runs during windlass use.** Under lithium the
> alternator is the start battery's main charge path, so using an 85 A windlass on it with
> the engine off would draw down the battery you need to start. **The DC-DC in §5.2
> recovers it afterwards, so it is a discipline point rather than a hazard** — but it is
> the assumption the decision rests on.

> ⚠️ **What is still open is the *other* conductors.** Raising the main fuse from 200 A
> to 300 A under-protects anything downstream sized for 200 A. **The stud-to-fuse-block
> feed is still unrecorded, though ✅ **the main negative run is 2/0**, matching the
> positive — see
> [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §5.5.

⚠️ **Proposed, not installed** — the end state of §6's track C3, drawn in the same
symbols as the as-built schematic in
[DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §3 so the two
can be read side by side. The subsections below are the components in it.

**What the drawing settles, and what it doesn't.** The Class T 300 A becomes the main
battery fuse and every amp the system draws passes through the BMS; the alternator and
the start battery share the BMS's Alternator/Starter Batt+ node, which is why no DC-DC
appears anywhere. ***TBC*** on the drawing: **whether the ANL 200 A and the house /
start / parallel switches of the DC Parallel Panel survive the conversion.** ✅ **The ANL is answered above.**
The DC Parallel Panel is not, and remains a design-time decision — and the parallel switch carries a second question with it,
**how the engine starts if the start battery fails**, which §5.2 sets out.

**Traced so far, 31 August 2026:** **two independent disconnects** — a large rotary
on/off for the engine and a separate on/off for the house bank — plus an **emergency
combine operated by a removable plastic key, the key stored out of the switch.** It is
not a 1-2-BOTH selector, and the combine already carries the defeat-resistance §5.2 says
that route would need.

**It is one integrated Blue Sea DC Parallel Panel**, not three separate switches — Carling house
toggle, Blue Sea rotary for the engine, key cross-connect, two indicator LEDs, inspection
sticker 2004-12-17. Full description in
[DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §5.5.

> ⭐ **So "remove the parallel switch" is not on the menu.** Taking out the emergency
> combine means replacing both bank disconnects and the indicators with it. **That
> strengthens the case for designing around it** — and its key interlock is already the
> defeat-resistance §5.2 said the emergency-parallel route would need.

⬜ **What is left is where the combine's two cables land** — a battery post puts it
*upstream* of the BMS and makes it a candidate for the emergency start path; the common
stud puts it *downstream*, where cranking would have to pass through the BMS's 200 A
switch and cannot.

> ### The non-invasive test — two voltage readings
>
> **Reading the panel's part number would mean removing the panel**, which is
> impractical. This settles it without disassembly:
>
> 1. **House OFF, Engine OFF, key out.** Note the resting voltage at the **start
>    battery** posts and at the house bank posts. They differ
> 2. **Insert the key, cross-connect ON**
> 3. **Re-read the start battery**
>
> | Start battery voltage | The bridge is |
> |---|---|
> | **Moves toward the house voltage** | **Battery side** — upstream of a future BMS, and usable as the emergency start path |
> | **Does not move** | **Switch-output side** — downstream of the BMS under lithium, and cannot crank |
>
> Both switches off is what makes it clean: nothing else is connected, so the only
> current is bank to bank. ⚠️ **Expect a click and possibly a spark** — this parallels
> two banks at different states of charge. Brief, and better done when the two are
> close in voltage than after a long discharge.

**Print and annotate:**
[`switch-band-field-check.svg`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/switch-band-field-check.svg)
— letter portrait, five numbered items, ruled for writing on.

![Switch band field check worksheet](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/switch-band-field-check.svg)

**The control group is drawn, the data network is not.** The Cerbo and the DMC appear
with the VE.Bus link to the MultiPlus and the N2K departure to the Zeus2, because those
two answer *where control lives* and *how the charging system reaches the instruments*.
**VE.Direct is labelled rather than routed** — running it across the page to two MPPTs
would make this a network diagram. §5.6 owns the rest.

### 5.1 House bank batteries

| | |
|---|---|
| **Now** | 4 × Lifeline GPL-4CT, 6 V AGM, 440 Ah, 2S2P. Installed May 2022. **Position 3 failing, position 4 damaged** |
| **Interim** | Split — run on string A, ~220 Ah (110 usable) |
| **Replacement** | **2 × Victron LFP Smart 200 Ah = 400 Ah** — §2 option C3. Side-mounted, 25.28 × 5.98 in |
| **Phase** | Split **now**; replace at the conversion |

*Capacity note: 400 Ah LFP at ~80% usable is **320 Ah usable against 220 Ah** from
the current bank at 50% DoD — a **45%** increase, which is what answers "power needs
will grow."*

### 5.2 Start battery

| | |
|---|---|
| **Now** | Lifeline GPL-27, 12 V AGM, 745 CCA. Installed Nov 2024. Healthy |
| **Both paths** | **Keep. AGM is correct for a cranking battery** — lithium is the wrong chemistry for engine starting |
| **Under lithium** | Gains a second job: **permanently on the alternator bus as the load-dump sink**, so the alternator never loses its load |
| **Phase** | No action on the battery. ⭐ **Open: the emergency start path** — see below |

#### ⚠️ Open — how the engine starts if this battery fails

**Today the parallel switch answers this**: combine the banks and crank off the house
AGMs. **The conversion removes that and puts nothing in its place**, for two
independent reasons, either sufficient on its own:

- **The BMS's Alternator/Starter Batt+ port is one-way** — §5.3. It passes current
  *into* the lithium bank and blocks reverse, which is exactly what protects the start
  battery from discharge. Nothing comes back out of it to the starter.
- **System+ is rated 200 A, behind a 300 A Class T.** A small diesel's starter draws
  several hundred amps of inrush. A path that way would crank through the BMS's
  switching element and the main battery fuse — outside what either is for.

**This is deliberate, not an oversight in the product**: the architecture is built so
the two banks never see each other's current except through the BMS, and this row
already says lithium is the wrong chemistry for cranking. **But it leaves the boat with
no answer to a dead start battery, which it has one of today.**

| Candidate | Assessment |
|---|---|
| **Portable lithium jump pack** ⭐ | ≈$100–150, wired to nothing. **The only option that still works when the *BMS* has failed** — the failure that takes the whole house bank offline, and against which every parallel path to the lithium bank is worthless. Fits the wariness of software-dependent solutions |
| **Emergency parallel switch, battery side of the BMS** | Restores today's capability, and the bank would crank a Beta without complaint. But it is a **manual bypass of the protection the architecture rests on**, needs its own fuse and cable, and is the same connection flagged in the switch-band ***TBC***. If chosen, it wants a spring-return or a covered switch — never one that can be left closed |
| **Second start battery** | Costs weight and space in the compartment, which is the binding constraint on the whole plan |
| ~~MultiPlus 1 A starter output~~ | **Not this.** A trickle that stops the start battery self-discharging at the dock. It will never crank anything |

> **The early warning is already in the plan.** The BMV-712's auxiliary input carries
> start-battery voltage on the same head (§5.8), so a failing GPL-27 shows before it
> strands anyone — which is most of the value, since the scenario the jump pack covers
> is the one that arrives without notice.

**Decision needed before the conversion, not after.** ***TBC*** — and it interacts with
the switch-band question in §5, since option 2 *is* the parallel switch under another
name.

##### What a jump pack is, and what to buy

**A portable lithium battery with jumper clamps** — roughly the size of a thick
paperback, 1–2 kg, charged over USB-C. **It charges nothing.** Clamped across the start
battery's posts it supplies the cranking current itself, a few hundred amps for the two
or three seconds the starter needs, and the flat battery is along for the ride.

**Sizing is not a constraint here.** Any pack rated for a 3 L diesel is generously ample
against the Beta. **Ignore the headline "peak amps"** printed on the box — it is a
fraction of a second into a dead short, and not a purchasing criterion.

| Buy for | Why |
|---|---|
| ⭐ **A manual override** — *boost*, *force start*, or similar | Cheap packs check for a minimum voltage at the clamps and **refuse to energise against a truly dead or disconnected battery**. That is exactly this scenario. A pack without an override can be useless in the case it was bought for |
| ⭐ **Tolerance of being left on charge** | See below. A spec to read **before** buying — most modern packs manage permanent connection properly, some do not, and it shortens the cell's life on those that do not |
| Sensible stowage | It is a lithium cell in a locker, **and the only item in this plan with no monitoring on it.** Keep it dry |

**Its failure mode is neglect, not electronics.** Self-discharge is low but not zero:
six months to a year and it is soft, two years forgotten and it is flat.

> ⭐ **So leave it on charge, rather than scheduling a check.** A pack on a permanent
> USB-C cable never reaches the flat state, which removes the only real weakness of this
> option. **That is worth more than any argument about where the charge comes from.**

**Charge it from 12 V, not through the inverter.** Essentially every modern pack charges
over USB-C and ships with a mains adapter, so "charges off AC" is not a category to shop
for. **Running one off the MultiPlus is a double conversion** — lithium bank to AC, AC
back to DC — to move a few tens of watt-hours between two lithium batteries. **A 12 V
USB-C socket does it in one conversion**, off the same bank, without waking the inverter.
*(The shop-style lead-acid jump starter with a captive AC cord is a real but separate
product: heavy, bulky, and wanting permanent AC on a boat whose high-power AC is
shore-only.)*

⚠️ **A permanently-powered USB socket is itself a parasitic draw** — a fraction of a watt
idle. Negligible on its own, but this boat already carries an untraced **0.3 A residual**,
and adding to that pile silently is how it got untraceable.

⚠️ **What no charging arrangement fixes:** if the BMS has failed the house bank is
offline, so neither the inverter nor a 12 V socket can charge anything. **The pack has to
hold its charge unaided at the moment it is needed.** That is an argument for the check,
not against it — leaving it plugged in makes the check nearly always pass, but does not
retire it.

**It is the least elegant answer on the list — a thing in a bag, not a designed path.**
It wins on two grounds that the designed paths cannot match: it still works when the
**BMS** is what failed, and it costs a tenth of the alternative while taking no
compartment space, in a boat where space is the binding constraint on everything else.

#### ⚠️ Open — solar cannot reach this battery

**A separate hole, found from the same question.** Trace every charge source that
reaches the start battery under lithium:

| Source | Now | Under lithium |
|---|---|---|
| Alternator | ✅ via the Duo Charge | ✅ **directly** — it shares that node by construction |
| Shore | ✅ via the Duo Charge | ◐ **only the MultiPlus's 1 A starter output** — §5.3 |
| Solar | ✅ via the Duo Charge | ❌ **The MPPTs land on System+, and the BMS port passes current one way only** |

⭐ **State it plainly: today every charge source maintains the start battery, because the
Duo Charge is a single gateway that only asks whether the house bank is above 13 V. After
the conversion, only the engine does.** The mechanism is in
[DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §6.4.

**So at anchor — engine off, no shore power, solar only — the start battery has no
charge source at all.** The same one-way port that makes the architecture elegant is
what blocks it. **This is the likeliest route to an engine that will not start**: not a
failure, a slow flattening that nobody was watching.

**Whether it matters turns on an untraced fact.** An AGM's own self-discharge over a
week at anchor is negligible. The risk is anything *loading* that battery — and
[DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) still carries a
**0.3 A residual draw with everything off, source unidentified**, about 7.2 Ah/day. **If
any part of that sits on the start battery rather than the house bank, the gap is real;
if none does, a week at anchor costs the GPL-27 almost nothing.**

> ⭐ **Trace the residual draw before buying anything for this.** It is already an open
> item, it is free to answer, and it decides between roughly $150 of hardware and no
> action at all.

### ✅ Decided — a DC-DC charger is in the plan

**Add a Victron Orion XS 12/12-50**, $300 at Fisheries, from the lithium bank to the
start battery. It restores what the Duo Charge does today: **one gateway,
source-agnostic**, working whatever is charging the house bank.

> **Chosen on size and idle draw, not capacity.** 50 A is far more than a start battery
> top-up needs — limit the output current in software. But at **5.4 × 4.85 × 1.6 in and
> 0.73 lb** it is about a third the volume and a fifth the weight of the Orion-Tr Smart
> 12/12-18, which was the cheaper alternative at $150. It is also **IP65**, the current
> generation rather than the outgoing one, and draws **under 100 mA unloaded and under
> 1.5 mA in standby** — against the Duo Charge's 500 mA, which is the drain problem
> going away rather than being rebuilt. Datasheet on file.

**Why it is not optional.** §3 states the design target as *"days at anchor, limited
solar, less motoring"* — that is the whole case for lithium. **But the alternator is the
only source that reaches the start battery under this architecture.** So the better the
lithium system works, the less the engine runs, and the less the start battery is
charged. **The system's success is what creates the gap.**

> ⚠️ **This makes the cost sheet's ~~"$0 — not needed"~~ line wrong for the design
> target** — see
> [LFP Conversion Costs](https://github.com/hishma/svpacificloon/wiki/LFP-Conversion-Costs)
> §2. It was true of the alternator path, which is real, but the alternator is not the
> case that matters. And §5.3's *"one device disappears with nothing taking its place"*
> is now **half true**: the Duo Charge goes, and something smaller takes its job.

#### The accepted cost is complexity, not money

**Another device is another thing to fail.** That is the real objection, and it is worth
stating what failure actually costs.

| | |
|---|---|
| **The failure degrades, it does not strand** | The alternator still reaches the start battery directly through the BMS node. **You can still start the engine, and running it still charges the start battery.** What is lost is solar and shore top-up |
| ⭐ **Two paths where there is currently one** | Today the Duo Charge is the start battery's **only** charge path — if it dies, nothing charges it. **So this is less fragile than the boat is now**, not more |
| **The failure is visible** | The BMV-712's auxiliary input carries start-battery voltage on the same head, so a failed unit shows as the voltage drifting down. **Tier 2, not tier 3** |

**It also lands neatly.** It replaces the Duo Charge one for one — same job, same place on
the Balmar board, same shape of wiring. That board loses the MC-612 and the Duo Charge and
gains the WS500, so there is room.

> ⬜ **One setting to get right: the input voltage lockout** — the house-bank voltage
> below which the unit refuses to run. Set too low it would keep feeding the start battery
> from a nearly flat house bank. **This is the same job the Duo Charge's 13 V input gate
> does today**, and it is a configuration item rather than a wiring one.

⚠️ **The Duo Charge itself cannot be reused** — it is unusable against LFP resting voltage
([LFP Options](https://github.com/hishma/svpacificloon/wiki/LFP-Options)).

⚠️ **And a DC-DC is not an answer to the emergency start question above.** It charges a
flat battery; it does not revive a failed one, and it cannot crank an engine. **The two
are separate problems**, and neither fix substitutes for the other.

### 5.3 Battery combiner

| | |
|---|---|
| **Now** | Balmar DDC-12/24 Digital Duo Charge, 30 A. ~500 mA standby draw. Charges start battery from house bank |
| **AGM path** | Set battery program to **#6 AGM** (§6.4). Fit a toggle for the standby draw |
| **Lithium path** | ⚠️ **Removed, not replaced.** The Smart BMS 12/200 has a **dedicated alternator input**: the alternator feeds the start battery directly, and the BMS current-limits what passes to the lithium bank while blocking reverse current. **No combiner needed.** Shore-side top-up comes from the MultiPlus's **1 A starter output** |
| **Phase** | Program check now; removal at the conversion |

> **A partial simplification.** The Duo Charge disappears and no combiner replaces it —
> but **a small DC-DC takes over its start-battery charging job**, because solar and
> shore cannot reach that battery through the BMS. See §5.2.
>
> ✅ **Confirmed from the [Smart BMS 12/200 datasheet](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Datasheet-Smart-BMS-12-200-EN.pdf), 2 August 2026.**
> The port is labelled **Alternator/Starter Batt+**, and Victron state it *"lets you
> safely connect any size 12 V alternator (and starter battery) through its dedicated
> alternator connection"*, with the starter battery *"protected from excessive
> discharge"*. Charge current into the lithium bank is limited to **100 A with a
> 125 A fuse** — above the 80–95 A this alternator sustains, so the ceiling does not
> bind.
>
> **Two consequences.** No DC-DC or echo charger is needed for the start battery, and
> the permanent lead-acid load-dump sink comes for free — the start battery sits on
> the alternator bus by construction rather than by a mitigation that has to be
> remembered.

### 5.4 Alternator regulator

| | |
|---|---|
| **Now** | Balmar MC-612. Confirmed live — field wire landed, `FE` responds. **MC-TS-B lead in terminal #14 of the regulator (over-temp only), so no temperature compensation has ever run** |
| **AGM path** | §6.2 corrections, and **move the MC-TS-B lead to MC-612 terminal #15** |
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
> ### ⭐ And it shares an area with the solar install
>
> ✅ **Both MPPTs are installed, near the Balmar panel rather than on it.** That
> settles what used to be a sequencing problem: there is no risk of mounting
> controllers and then disturbing them to fit a regulator.
>
> **The Balmar board only gets emptier.** It carries the six-way fuse block, the
> MC-612 and the Duo Charge; the conversion removes two of those and adds one. **The
> WS500 has room by construction**, and the Duo Charge's real estate frees up with it.
>
> **The access requirement still changes.** The MC-612 field card's "mount it where the
> RED dot is reachable" consideration disappears — the WS500 needs reachable **DIP
> switches and a USB port** instead. Same problem if discovered after drilling, and the
> MC-612 mounted edge-on and unreadable is the cautionary example already aboard.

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
> actually asks for. **The Cerbo adds solar monitoring, VRM and N2K output onto a
> display already aboard** — which is exactly why the GX Touch is redundant.
>
> **Together $369.93, against $450.72 for Cerbo + Touch with no physical switch.**
> Cheaper and better matched to the guidelines.
>
> **Keep the MK3-USB even with a Cerbo** — direct local configuration rather than
> depending on VRM and a network connection.
>
> ✅ **The GX Touch omission is confirmed, not assumed.** The Zeus2 installation
> manual's receive list carries **127506 DC Detailed Status, 127507 Charger Status,
> 127508 Battery Status, 127509 Inverter Status** and 127503/127504 AC input and
> output status — exactly what a Cerbo emits. **The chartplotter renders the data, so
> the $201.27 Touch buys a second screen for numbers already on the first.**
>
> ⚠️ **But it is one display, and it is below decks.** The Zeus2 is at the nav
> station; the cockpit heads are **IS15s fed 0183 through the AT15**, and no 0183
> sentence puts battery state on a wind or multi head. **Read "existing displays" as
> "the Zeus2"** — right where you would look at the electrical system anyway, but not
> a cockpit instrument.
>
> ⚠️ **A GX Touch does not replace the DMC**, though it can set the same two things.
> It reaches them **through the Cerbo**, so it fails when the Cerbo is off, rebooting
> or updating; it replaces a dial and a switch with a touchscreen; and it costs $80
> more to do it. See the layer table below.
>
> ### These are not one purchase
>
> They are priced together and their timing is not the same. **The DMC is inert until
> the MultiPlus exists.** The **Cerbo serves the boat now** — both MPPTs on one
> screen over VE.Direct, a Phase 0 BMV-712 alongside them, VRM, and N2K onto the
> Zeus2 — none of which waits on the battery decision. ⭐ **A case exists for the
> Cerbo in Phase 0 and the DMC at the conversion.**
>
> ⚠️ **But a Cerbo is a continuous load of its own** — a small computer, a few watts,
> which is a few hundred milliamps at 12 V. That is **the same order as the untraced
> 0.3 A residual** currently being hunted in
> [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging). If the
> residual turns out to be the MS2012 and ME-RC pair, the conversion removes it and a
> Phase 0 Cerbo **puts a comparable draw straight back** — on an interim bank of
> 220 Ah that is already short. **Weigh that against bringing it forward.**
>
> ❌ **No battery temperature sensor.** LFP wants compensation *off* and the BMS
> handles over-temperature; fitting one would reintroduce what you don't want.

#### Control in three layers — the property worth protecting

| Layer | Control | Depends on |
|---|---|---|
| **1** | MultiPlus case switch and DIP switches | Nothing attached |
| **2** | **DMC** — dial, switch, LEDs | One RJ45 |
| **3** | Cerbo, VRM, phone | A computer and a network |

**Each layer works when everything above it is dead.** That is the resilience, and it
belongs to the arrangement rather than to any one device — which is also why adding the
Cerbo is safe: it sits at layer 3, and nothing below it cares whether it is running.

**The DMC holds no software state** — a potentiometer, a switch, some LEDs and a cable.
Nothing to boot, update, configure or log into. ⚠️ **And it is resilient at the
*operate* layer only:** it cannot set charge voltages and shows no numbers. Those are
the MK3-USB-C and the BMV-712, and assuming otherwise is the way this table gets
misread.

> ⚠️ **Layer 1 is a property of the mounting, not the device.** The MultiPlus can run
> bare *only if it is reachable* — so a location that buries the case switch collapses
> three layers into two. **This is the same open question as the ~16 in of vertical
> clearance in §8**, and it decides more than fit.

#### ⬜ Check in the DMC manual before ordering — three questions, one document

| | |
|---|---|
| **Two VE.Bus sockets?** | The MultiPlus has **one** RJ45 port. The DMC is expected to carry two so the Cerbo can pass through; **the `GX` in `DMC000200010R` most likely denotes exactly that generation.** If not, a VE.Bus splitter is required |
| **Who owns the current limit?** | A connected DMC's dial is expected to **take ownership of the AC input current limit**, leaving the software setting read-only. That is the wanted behaviour — but it means VRM will not change shore current, and nobody should be surprised by it later |
| ⭐ **Does a failed DMC fall back cleanly?** | Confirm that **disconnecting or losing the DMC leaves the MultiPlus operable from its case switch**, rather than latching it off. Expected — but *expected* is not the standard for the component the whole layer-2 argument rests on |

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
| **Now** | **ProMariner ProSafe One** — **ProSafe ZincSaver 30, PN 22033**, isolator at the shore inlet, control module at the AC mains, remote display above the panel. ✅ **Rated 41 A continuous against a 30 A inlet**, confirmed off the case 27 Aug 2026 |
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
| **Now** | ◐ **Part installed, 31 August 2026.** **Both MPPT 75/10 controllers and both EGIS 4703-025 breakers are in**, mounted near the Balmar board rather than on it. **the 95 W panel is connected and working**. Battery Sense installed and paired. **Only the 50 W panel is left to mount and connect** |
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
  architecture stays right regardless of size.** §6.3's case for one controller
  per panel is about differential shading between foredeck and bimini, not
  capacity — so a future upgrade is *two larger controllers*, not one big one.

---

## 6. The action plan — A, B, C

**Three tracks, and only C is a decision.** A and B are already settled and cost
almost nothing; C is the replacement question §2 costs.

| | Track | What it is | Cost | Status |
|---|---|---|---|---|
| **A** | **Solar** | Two SmartSolar 75/10 and 145 W of panels. The only charge source aboard that terminates on tail current | **Already incurred** | Near-term, details in [Solar](https://github.com/hishma/svpacificloon/wiki/Solar) |
| **B** | **Immediate work** | Split the strings, correct configurations, fix what can be fixed. **Buys time and gets the season finished.** **B1** free · **B2** adds the monitor, and optionally the regulator | **$0 – $733.21** | Procedure in [Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan) |
| **C** | **Replacement** | The house bank, and whichever components go with it — **C1**, **C2** or **C3** | $1,752.68 – $4,683.57 | **The open decision.** Costed in §2 |

**A and B are not a phase of C — they happen regardless**, and neither depends on
which way C goes. That is what makes them safe to do now, while the diagnosis in §1
is still unproven.

**B1 buys nothing; B2 pulls forward what C would buy anyway.** The monitor and
regulator appear in both C2 and C3, so B2 changes *when* they are paid for, not
whether — and it converts a season of running into evidence while the diagnosis in
§1 is still open.

> **Record every setting in writing at commissioning** — a markdown file with each
> parameter and its value, so a replacement device can be set to match years later.
> It serves "maintainability is prime" more directly than any component choice.

> ### C's physical work is one project, in one area
>
> The Balmar board hosts the two Balmar units, **both MPPTs are installed nearby, and the
> shunt is in the same general location.** So the WS500 and the shunt are not separate
> jobs from each other — one layout exercise and one work session, in an area whose
> solar half is already done.
>
> **Settle on paper first:**
>
> 1. **Panel layout** — WS500 (DIP switches and USB reachable), and the Duo Charge's
>    eventual departure, which frees the space the WS500 needs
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

### B — immediate work, and A alongside it

**The goal is to stop the damage and finish the season — get to November** — not to
improve the system. A runs alongside with **nothing further to spend**, because its
cost is already incurred — which is not the same as free.

| | | Cost |
|---|---|---|
| **A** | Solar — controllers and panels | **Already incurred** — spent, not free |
| **B1** | Splitting, configuration, one relocated wire | **$0** |
| **B2a** | B1 + **monitor** (BMV-712) | **$148.22** |
| **B2b** | B1 + monitor and **regulator** (WS500) | **$733.21** |

### B1 or B2 — what the difference actually buys

**B2 does not add to the ten-year cost.** The monitor and regulator are the same
items C2 and C3 carry, so buying them now is *when* you pay, not *whether*. Under
C3 they are wanted anyway; under C1 alone they would be new spending.

**What B2a buys is the answer to §1's open question.** The diagnosis is unproven, so
every remedy purchase is a bet — except the monitor, which pays off identically
whether the diagnosis was right or wrong. It is what tells you, over a season,
whether B1 plus solar actually gets the bank to full. That is the §9 sensitivity
that decides how urgent C is.

**B2b adds the alternator's termination.** Solar already supplies tail-current
termination, but only when the sun is up, and the alternator is this boat's main
charge source. The WS500 is the difference between *some* charges terminating
correctly and *engine* charges terminating correctly.

> **Recommended: B2a.** $148.22 to convert a season of running into evidence, on the
> one item that cannot be wasted. B2b is defensible and carries forward equally —
> it is simply four times the money for a gap that solar partly covers.
>
> ⚠️ **On B1 alone**, the alternator continues terminating on field percentage all
> season and consumption stays unmeasured, so November arrives with the diagnosis no
> better established than it is now.

| | Task | Why now |
|---|---|---|
| ✅ | **Diagnostic readings** — 30 July, 31 July and 1 August ([Diagnostic Sessions](https://github.com/hishma/svpacificloon/wiki/Diagnostic-Sessions)) | Done. `Batt AmpHrs` confirmed at 180 min; tail current 1.5 A |
| ⬜ | **Consumption log** | Validates the sizing and informs habits. **Not a gate** — the rule is as much capacity as fits |
| ⬜ | **Split the bank** — isolate string B ([Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan) Step 2) | Stops the damage to position 4 |
| ⬜ | **Install the solar** — everything is bought | Chemistry-agnostic, and the only tail-current-capable source |

| ⬜ | **Move the MC-TS-B lead from #14 to #15 on the MC-612** | Restores cold-weather compensation the alternator has never had. One wire, $0 |
| ⬜ | **Set the Duo Charge to program #6 (AGM)** if it isn't | It has been running a lead-acid profile into an AGM start battery |
| ⬜ | Trace the 0.3 A residual draw | 7.2 Ah/day, source unknown |
| ⭐ | **Measure the compartment height profile, then build the battery platform** | See below |

> ### Build the battery platform in Phase 0, not Phase 1
>
> The compartment floor follows the hull curve and the batteries go in
> side-mounted, so a platform or cradle is needed. **Build it in advance** — it is
> the part not visible until the old batteries are out, so doing it early removes the
> biggest unknown from the conversion.
>
> 1. **Measure** clear height at 8, 10, 12 and 14 in of depth
> 2. **Design and build** for 2 × LFP Smart 200 Ah side-mounted —
>    **12.64 in wide × 5.98 in high × 9.33 in deep** each
> 3. **Fit-check** when the batteries arrive
> 4. The installer then does electrical work on a prepared compartment
>
> **It also derisks the decision.** Any nasty surprise in that compartment surfaces
> *months* before the conversion rather than with an electrician on the clock — and
> if the space turns out more generous than assumed, the Lynx NG build comes back into play
> while there is still time to change course.

> ### The battery monitor is worth pulling into Phase 0
>
> **The instrument that would tell us whether the bank now reaches full cannot be
> trusted.** The Xantrex has no model number, a generic manual, an ambiguous 90 Ah
> reading, and may never satisfy its own sync criteria.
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

### C, brought forward — an option on the inverter/charger

*Not the base plan, and the 31 July reading did not force it — see the urgency note
below. A defensible variant on its own merits.*

**Move the MultiPlus, DMC and Cerbo into Phase 0.** They are not lithium-specific,
and the case rests on three things:

| | |
|---|---|
| **Panel work consolidates** | The BMV-712 needs the Xantrex hole resolved; the DMC needs a mounting position. **One session instead of two**, and panel work is fiddly |
| **You learn it first** | Better to meet VEConfigure with an AGM bank than a new lithium one. Serves "maintain it myself" directly |
| **The MS2012's faults are present now** | The stage-entry rule means some shore charges do nothing. The load-and-retry workaround exists because of it |

**Cost:**

| | |
|---|---|
| Hardware now | ~$815 — MultiPlus $445.29 + DMC $120.48 + Cerbo $249.45 |
| **Phase 0 total** | ~$1,000 → **~$1,850** |

⚠️ **Cost in disruption:** removing the MS2012 means **no AC and no shore charging**
until the MultiPlus is in.

> **What it leaves:** Phase 1 becomes **batteries and BMS only** — the narrowest
> possible scope, and the least likely to go wrong.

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

### C3 — the lithium conversion

**Hardware: $4,433 priced, ~$4,500–4,800 realistic.** Full itemisation in
[LFP Conversion Costs](https://github.com/hishma/svpacificloon/wiki/LFP-Conversion-Costs) §5a.

| Section | Amount |
|---|---|
| Batteries and BMS | $3,023.55 |
| **Orion XS 12/12-50** — start battery | $300.00 |
| MultiPlus, DMC, Cerbo, MK3-USB | $876.25 |
| Cables and accessories | $102.86 |
| Class T fuse and block | $130.43 |
| Disposal | $0 — Fisheries take the old batteries |
| **Priced** | **$4,433.09** |
| Cable, lugs, BMS link | ❓ |

| | Task |
|---|---|
| ⬜ | **2 × Victron LFP Smart 200 Ah + Smart BMS 12/200** |
| ⬜ | **MultiPlus 12/1200/50-16** replacing the MS2012, plus remote — *unless brought forward under Phase 0+* |
| ⬜ | **Remove the Duo Charge** — not replaced |
| ⬜ | **BMV-712** replacing the Xantrex *and* the Ample Power monitor — *unless brought forward to Phase 0* |
| ⬜ | Class T fuse, cabling, mounting, ABYC restraint |
| ⬜ | ⭐ **Whatever the emergency start decision lands on** — §5.2. Nothing in this list currently answers a dead start battery |
| ⬜ | Reconfigure the WS500 to a LiFePO4 preset |
| ⬜ | Reconfigure both MPPTs for LFP, **temperature compensation off** |

**The end state is drawn** in §5, *Where the lithium path lands.*

> **The scope is narrower than it looked.** With the regulator and solar done in
> Phase 0, the conversion reduces to the battery bank, the BMS and the
> inverter/charger — and the MultiPlus is not itself lithium-specific, so under
> Phase 0+ it narrows further to just the bank and BMS.

### Deliberately not doing

- **A new AGM bank.** Costed in §2: two banks over ten years come to more than one
  lithium bank carrying 45% more usable capacity
- **Leaving the bank assembled.** Position 4 degrades on every cycle
- **Buying the MultiPlus mid-season.** No charging deficiency remains on a split
  bank, and the 31 July reading confirmed the MS2012 is adequate in the interim

---

## 7. Spares

**A separate decision from the installation**, and one that turns on how far the
boat goes from a chandlery rather than on the chemistry. Full reasoning and part
numbers in [LFP Conversion Costs](https://github.com/hishma/svpacificloon/wiki/LFP-Conversion-Costs) §5b.

| Item | Cost | Why |
|---|---|---|
| **MC-612 + harness — kept, not sold** | **$0** | ⭐ **The best spare on the list.** An external regulator has no internal fallback: if the WS500 fails there is *no* alternator charging. The MC-612 is proven and already wired for this alternator |
| **Spare Smart BMS 12/200** | **$212.93** | **The single point of failure.** All current passes through it — if it fails the bank is offline, not degraded |
| 6PK serpentine belts × 2–3 | ≈$50–100 | Consumable, no substitute available offshore |
| Fuse set — Class T, ANLs, ATCs, MRBFs | ≈$150–200 | Including a spare `B/S 5119` |
| WS500 temperature sensors | ≈$50–100 | Alternator and battery |
| VE.Direct and RJ45 cables | ≈$40 | Proprietary connectors, not improvised |
| **Total** | **~$600–750** | |

**Deliberately not carried:** a spare alternator — bulky, expensive, and the Mahle
AAK4855 is a common Beta/Iskra unit. A spare BMV-712 — losing monitoring is
inconvenient, not disabling.

> **The $0 line is the important one.** Keeping the MC-612 rather than selling it
> removes the worst single-point failure in the alternator path for nothing, and it
> is the only spare that matters before leaving coastal waters.

---

## 8. What still gates each phase

**Phase 0:**
- ✅ `Batt AmpHrs` — took effect, 180 minutes confirmed exact (31 July)
- ✅ Tail current — 1.5 A on the assembled bank, below the 2.2 A criterion for 440 Ah
- ⬜ **Is string A worth keeping?** Not yet answerable — it needs the split, then a
  rest, then equalization. Its spread is a healthy 0.10 V so far
  ([Diagnostic Sessions](https://github.com/hishma/svpacificloon/wiki/Diagnostic-Sessions) Session 3)
- ⬜ Consumption log — validation and habits, **not a gate on the order**

**Phase 1:**
- ✅ **Compartment height profile** — measured 30 August: 10 in of clear height on the
  fabricated floor, 28 in of width, and the floor itself removable. **It no longer
  gates the battery choice**; see
  [Battery Comparison](https://github.com/hishma/svpacificloon/wiki/Battery-Comparison)
- ⬜ ⭐ **The emergency start path** — §5.2. The conversion removes the parallel
  switch's ability to crank off the house bank and replaces it with nothing. **Needs a
  decision before the order, not after**
- ⬜ **The DC Parallel Panel** — §5, still untraced, and option 2 of the emergency start
  decision is that switch under another name
- ⬜ ⭐ **The windlass breaker rating** — §5. It may bear on the BMS choice, which is
  the largest line item in the plan. **Cheapest reading on the list**
- ⬜ ⭐ **Trace the 0.3 A residual draw** — §5.2. Leading suspect is the MS2012 and
  ME-RC pair; **clamp the Magnum's `CHG` 2 AWG.** ⚠️ That is a *house-side* load, so if
  it is the answer the **start battery still needs its own reading** — the solar gap
  depends on what loads the start battery, not the house bank
- ⬜ **Vertical clearance** where the MultiPlus would mount — ~16 in
- ⬜ **Sensata** on Rev 1.8 — could change §5.6 entirely

---

## 9. What would change this plan

Now that §2 is costed rather than asserted, the sensitivities are known. In order of
how much they move the answer:

### 1. A horizon shorter than about five years — *this one reverses the verdict*

Everything in §2 assumes ten years, which is what makes AGM a **double** purchase. On
a five-year horizon it is bought once, and $1,752.68 against $4,201.76 decides it the
other way. **This is the only sensitivity that changes the chemistry**, and §1's
"last boat, ~10 year horizon" is the assumption holding it in place. If that changes,
re-run §2 before anything else.

### 2. The usable-capacity figures

The 220 and 320 Ah figures drive cost per amp-hour more than any price in the table.
AGM at 50% DoD is convention rather than a limit; LFP at 80% is a Victron rating
point (2,500 cycles). Push AGM to 60% or LFP down to 70% and the unit-cost gap
narrows appreciably — though the direction survives across the whole plausible range.
**The compartment height profile is the measurement that would settle it**, and it is
still outstanding. Consumption bears on how comfortable the result is, not on which
chemistry wins.

### 3. What the split reveals about string A

Friday's and Saturday's readings are in: string A holds a **0.10 V** spread and looks
worth saving; string B is at **0.66 V**, over twice the 0.30 V at which Lifeline call
for conditioning *(their threshold is specified for float-charge readings; these are
at rest, so it indicates rather than proves)*. The remaining test is string A **after** the split — rested, then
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
| **C1, C2a or C2b** vs C3 | none — all three are cheaper outright, so no return justifies C3 on money alone |
| **C2c** vs C3 | **6.6%** — an ordinary market return |

Below the relevant figure lithium wins outright; above it, deferral is defensible on
finance alone. §4 sets out why the rest of the frame still argues against waiting.

---

**None of these change the destination**, and three of the four change only timing.
Only a materially shorter horizon changes the chemistry.
