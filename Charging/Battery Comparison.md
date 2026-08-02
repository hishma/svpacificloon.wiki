Companion to [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging). The full
technical reasoning behind each option is in
[LFP Options](https://github.com/hishma/svpacificloon/wiki/LFP-Options).

---

## TL;DR

**Option B wins: 2 × Victron LFP Smart 200 Ah + Smart BMS 12/200 — $3,023.55 for
400 Ah.**

- **A (Epoch C12460A-A) is the cheapest system with the most capacity, and loses on
  failure mode.** At $2,599 it is **$424.55 below B with 15% more usable capacity**.
  Against it: one 97 lb pack, no redundancy, and pre-disconnect that depends on DVCC
  through a GX. ⚠️ **Whether the BMS publishes charge limits is unconfirmed** — see
  [Epoch Enquiry](https://github.com/hishma/svpacificloon/wiki/Epoch-Enquiry)
- **D (Battle Born) reaches the same 400 Ah / 320 usable with 4 × 100 Ah batteries,
  at $972 more in total system cost** plus freight. It buys heating and four
  independent BMSs; it costs the pre-disconnect signal and cell-level visibility
- **C (Victron NG + Lynx) costs $667–880 more** for an IP22 BMS, two or three
  modules instead of one, and a tighter fit. Its ingress advantage largely
  evaporated once the BMS ratings were checked
- **E (component build)** is cheapest per amp-hour but is a project

**Still open before ordering:** daily consumption, and the compartment height
profile.

---

## How to read this

**This page assumes lithium and asks which one.** Whether lithium at all — against
replacing the AGM bank, costed over ten years — is settled in
[DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy#2-track-c--replacing-the-bank-costed-over-ten-years) §2.

**Compare system cost, not battery cost.** Some options are complete in one box;
others are a battery that cannot legally or safely operate without a BMS, contactors
and fusing. A $1,800 drop-in and a $1,300 component battery are not the same purchase.

**Requirements being tested against:**

| Requirement | Detail |
|---|---|
| Capacity | ≥200 Ah; more if space and price allow |
| Envelope | 28 in W × 10 in H × 11 in D nominal, wedge-shaped (more depth, less height as you go deeper) |
| Management | Cell-level visibility, known thresholds, **pre-disconnect signal**, observable balancing |
| Climate | Charging below 5 °C is blocked unless heated — PNW winter, boat on shore power |
| Regulator | ARCO Zeus or Wakespeed WS500 (see §12.5) |

**Pricing caution.** Figures below are indicative retail sourced during research,
mixed currencies and dealers, and this market moves quickly. Marked estimates are
mine, not quotes. **Get current quotes before deciding anything on price.**

> ### Real prices — Fisheries Supply, 30 July 2026
>
> | Item | **Actual** |
> |---|---|
> | LFP Smart 12.8 V 200 Ah | **$1,405.31** |
> | Lithium NG 12.8 V 200 Ah | **$1,334.93** |
> | Smart BMS 12/200 | **$212.93** |
> | Lynx Smart BMS NG 500 A (M10) | **$808.20** |
> | Lynx Smart BMS NG 1000 A (M10) | **$1,077.08** |
> | Lynx DC Distributor 1000 A (M10) | **$212.93** |
>
> **System totals — 400 Ah either way:**
>
> | | **B — LFP Smart** | **C — NG, 1 dist.** | **C — NG, 2 dist.** |
> |---|---|---|---|
> | Batteries × 2 | $2,810.62 | $2,669.86 | $2,669.86 |
> | BMS | $212.93 | $808.20 | $808.20 |
> | Distributors | — | $212.93 | $425.86 |
> | **Total** | **$3,023.55** | **$3,690.99** | **$3,903.92** |
> | **vs B** | — | **+$667** | **+$880** |
> | **Per Ah** | **$7.56** | $9.23 | $9.76 |
>
> *The Lynx datasheet's own worked example uses **two** distributors — one for the
> paralleled batteries, one for inverter/charger, loads and chargers.*
>
> **Against the estimates in this document:** Option B's total was forecast at
> $2,700–3,400 and came in at **$3,024** — sound. Option C was forecast at
> $4,000–5,000+ and came in at **$3,691–3,904** — the Lynx was overpriced by
> roughly half. The battery estimates were good; **both BMS estimates were wrong.**
>
> **Add ~$150 to B for a SmartShunt** if true SOC matters — C has it built in.
> That brings B to ~$3,174 and narrows the gap to **$517–730**.
>
> **500 A is the right Lynx size** — worst case here is ~95 A alternator plus a
> 100 A charger plus loads. The 1000 A unit is unnecessary.
>
> **A GX device** (Cerbo GX, ~$400–500) is optional for both: C needs one only for
> DVCC closed-loop, and Bluetooth works standalone. It lands on both options
> equally, so it does not shift the comparison — though the Rev 1.8 finding makes
> a Victron inverter/charger more likely, which would bring one into the plan
> regardless.

---

## The comparison

*At a glance. Full specifications, space required and assessment for each are in
**The options** below — this table does not repeat them.*

| | **A — Epoch** | **B — Victron Smart** ⭐ | **C — Victron NG + Lynx** | **D — Battle Born** | **E — Component build** |
|---|---|---|---|---|---|
| **Configuration** | 1 × C12460A-A | 2 × LFP Smart 200 + BMS | 2 × NG 200 + Lynx BMS | 4 × 100 Ah GC2 heated | 4 × prismatic + REC BMS |
| **Usable capacity** | **368 Ah** | 320 Ah | 320 Ah | 320 Ah | ~240 Ah |
| **Total** | **$2,599** + cradle | **$3,023.55** | $3,691–3,904 | $3,996 + freight | ~$1,500–2,200 *(est.)* |
| **Per usable Ah** | **$7.06** | $9.45 | $11.53–12.20 | $12.49 | ~$6.25–9.17 |
| **Fits the envelope** | ⚠️ 12.06 in deep vs 11 nominal | ✅ **Generous** | ⚠️ Tight both axes | ⚠️ 29.12 in wide vs 28 nominal | Best efficiency |
| **Heated** | Yes | No | No | Yes | Add yourself |
| **Pre-disconnect** | ⚠️ Unconfirmed — DVCC claimed | Hardware, no signal needed | Yes, Lynx relay | No | Yes |
| **Redundancy** | 1 pack, 1 BMS | 2 packs, **1 BMS** | 2 packs, 1 BMS | **4 packs, 4 BMSs** | 1 string |

---


## The options

**The compartment, which applies to every option below.**

**Envelope: 28 in W × 10 in H × 11 in D nominal**, wedge-shaped — more depth and less
height as you go back. The bank in service is four GC2 Lifelines at roughly 10.87 in
tall, so the 10 in figure is nominal rather than a hard ceiling. **The height profile
at depth is still unmeasured**, and it gates three of the five options.

**Temperature.** The compartment sits at or below the waterline, so it tracks the
surrounding water rather than cabin air. Local water rarely drops below **40 °F** —
which is **4.4 °C, just under the 5 °C LFP charge threshold**, closer than "rarely
below" suggests. But the failure mode is benign: only *charging* is blocked, discharge
runs to −20 °C, and with shore power and cabin heat it is recoverable in hours. **So
heating is a convenience here rather than a requirement** — which is what keeps the
unheated Victron options in contention.

**Ingress.** Dry in normal service — the photograph confirms it — but any ingress event
puts water at battery level. **No option here yields a sealed system**: the ratings run
opposite ways between battery and BMS, and the details are in each section. In a
genuine flooding event the batteries are not the primary problem, and a dry locker with
sound plumbing above it may never see water.

### A — Epoch C12460A-A

| | |
|---|---|
| **Quantity** | **1** |
| Unit price | $2,599.00 |
| **Total** | **$2,599.00** — BMS and 400 A Class T included |
| Capacity | 460 Ah nominal · **368 usable** |
| Each unit | 20.86 × 8.65 × 12.06 in · 97.55 lb |
| **Space required** | **20.86 W × 12.06 D × 8.65 H** side-mounted, plus a fabricated cradle |
| Fit | ⚠️ **12.06 in depth against 11 in nominal** — needs the height profile |
| BMS | Internal · Bluetooth · CAN-bus 500 kbit/s · DVCC |
| Protection | Self-heating · IP67 · 400 A user-serviceable Class T |
| Cycles · warranty | 4,000+ · 11 year |

> ⚠️ **Pre-disconnect capability is unconfirmed, and it is the criterion that decides
> this option.** The spec sheet says "DVCC compatible", which does not distinguish the
> two cases that matter: a battery publishing charge and discharge *limits* to a GX
> **is** a pre-disconnect mechanism; one that only reports state of charge and alarms
> is not.
>
> **Question drafted and ready to send:**
> [Epoch Enquiry](https://github.com/hishma/svpacificloon/wiki/Epoch-Enquiry). Until it
> is answered, treat this option as capable-but-unverified rather than as either
> qualified or excluded.

**Costed at the -A's real price, it is cheaper than C3 as a system:**

| | Epoch C12460A-A | C3 — Smart BMS build |
|---|---|---|
| Battery | $2,599.00 | $2,810.62 |
| BMS | **included** | $212.93 |
| Class T fuse | **included**, 400 A user-serviceable | $130.43 *(Phase 1 BOM)* |
| Charger, monitor, regulator | $1,178.21 | $1,178.21 |
| **System** | **$3,777.21** | **$4,201.76** |
| Usable | **368 Ah** | 320 Ah |
| **Per usable Ah** | **$10.26** | $13.13 |

**$424.55 cheaper with 15% more usable capacity**, at a real quoted price rather
than an estimate.

**Three things stand against it, and they are not small.**

**Single pack, 97 lb.** 460 Ah in one box with no redundancy. One failure takes the
entire house bank rather than degrading it — the exact opposite of the argument that
makes four Battle Borns interesting, and the strongest reason to hesitate.

**DVCC is the architecture the guidelines reject.** Its pre-disconnect capability is
CAN choreography through a GX — the same thing that lost the Lynx NG build the §4
comparison on complexity grounds. It also makes the **Cerbo mandatory** rather than a
discretionary box.

**The alternator is not covered.** DVCC commands Victron sources; the WS500 is not
one, and no discrete output appears in the installation manual. §9.4 puts it on the
installer: *"The charging system must remain stable and safe if the
battery-management system reduces current or disconnects the battery from charging."*
So the permanent lead-acid sink stays required — the Smart BMS's architectural answer
remains unique to it.

**Fit is unverified.** Side-mounted it is 8.65 in tall, comfortable — but **12.06 in
deep against an 11 in nominal** compartment, plus a fabricated cradle. The wedge may
allow it at that height; the profile is still unmeasured.

> **Verdict: contested.** It wins on cost, capacity and ingress; it loses on failure
> mode, and its protection depends on the software layer these guidelines were written
> to avoid. **B is $425 more for two packs instead of one and hardware protection
> instead of choreography** — a judgement about how the system should fail, not about
> money.

### B — Victron LFP Smart 200 Ah + Smart BMS 12/200  ⭐ recommended

| | |
|---|---|
| **Quantity** | **2 batteries + 1 BMS** |
| Unit price | $1,405.31 each · BMS $212.93 |
| **Total** | **$3,023.55** |
| Capacity | 400 Ah nominal · **320 usable** |
| Each unit | 12.64 W × 5.98 H × 9.33 D in |
| **Space required** | **25.28 W × 9.33 D × 5.98 H**, plus the BMS at 65 × 120 × 340 mm |
| Fit | ✅ **Generous** — 2.7 in of width and ~4 in of height to spare |
| Ingress | Battery **IP22** · BMS **IP65** |
| Heating | **None** |
| Cycles | 2,500 at 80% DoD · 3,000 at 70% · 5,000 at 50% |
| Comms | Bluetooth. **No DVCC** — the BMS uses ATC/ATD contacts, not CAN |
| SOC | Needs a SmartShunt (~$150) for true SOC |
| N2K | No |
| Maturity | Established |

**Load dump is solved in hardware, and this is the only option here that does it.**
The Smart BMS 12/200 is purpose-built for 12 V systems with an alternator: current
limiter, battery combiner and battery protector in one, with a **dedicated
Alternator/Starter Batt+ port** giving current limiting and one-way flow, plus a
pre-alarm contact. Victron describe it as letting you *safely connect any size 12 V
alternator (and starter battery).* The starter battery shares that node, so the
permanent lead-acid sink every other option needs as a *mitigation* is inherent here.

**Alternator ceiling: 100 A** with a 125 A fuse. Tight against a 120 A alternator on
paper, but this one sustains 80–95 A, so it does not bind.

**The weaknesses are ingress, heating and redundancy.** IP22 is dust and drip only —
acceptable in a dry settee locker, poor by marine standards. No heater. And **one BMS
carries all current**: if it fails the bank is offline rather than degraded, which is
why a $212.93 spare belongs in the offshore kit.

### C — Victron Lithium NG 200 Ah + Lynx Smart BMS NG

| | |
|---|---|
| **Quantity** | **2 batteries + 1 BMS + 1–2 Lynx Distributors** |
| Unit price | $1,334.93 each · BMS $808.20 · distributors $212.93 each |
| **Total** | **$3,691–3,904** |
| Capacity | 400 Ah nominal · **320 usable** |
| **Space required** | **26.86 W × 9.25 H** for the batteries, plus BMS and 1–2 distributors |
| Fit | ⚠️ **Tight on both axes**, and the distributors need their own home |
| Ingress | Battery **IP65** · BMS **IP22** |
| Heating | **None** |
| Comms | **DVCC over CAN** · native VE.Can and **NMEA 2000** |
| SOC | **Built in** — integrated shunt |
| Alternator | **No port ceiling** — lands on a 500 A bus |
| Extras | Contactor usable as main system switch · pre-charge circuit |
| Maturity | Newer; some certifications listed as pending |

*Verified against the Lynx Smart BMS NG datasheet and the NG BMS overview, both in
this folder. `Lynx Smart BMS NG — M10` is the correct variant.*

**Genuinely the better-integrated system.** Native N2K on a boat that has and uses it,
SOC built in, a contactor that can serve as the main system switch, a pre-charge
circuit, and no 100 A alternator ceiling. Its Lynx relay commands the regulator
*before* the contactor opens — a real pre-disconnect signal, and with a WS500 accepting
a discrete disable input it is a documented path.

**It costs $517–730 more than B** once B is given a SmartShunt for SOC parity, and it
needs two or three modules mounted where B needs one — in a compartment whose batteries
alone occupy 25 of 28 inches. **Space has been the binding constraint on this whole
decision, and C consumes more of it.**

**Ingress does not favour it, despite the IP65 batteries.** Its mandatory BMS is IP22 —
a step *down* from B's IP65 — and the NG line's alternatives (smallBMS NG, VE.Bus BMS
NG) are IP20. The asymmetry would still tilt slightly to C, since batteries sit low
where water arrives first while a BMS could be mounted higher — **except the Lynx
cannot easily be moved.** The datasheet notes it *"is part of the Lynx Distribution
System"*, a busbar architecture carrying full system current, which wants short heavy
cables and therefore proximity to the batteries.

**B's advantage over it is robustness, not sophistication:** B's protection does not
depend on a signal arriving or a regulator responding.

*If the compartment turns out to have more room than assumed — the height profile is
still unmeasured — C deserves a second look.*


### D — Battle Born BBGC2H

| | |
|---|---|
| **Quantity** | **4** |
| Unit price | $999.00 each *(list; no local source identified)* |
| **Total** | **$3,996.00** + freight on ~120 lb |
| Capacity | 400 Ah nominal · **320 usable** |
| Each unit | 10.31 × 7.28 × 11.02 in · GC2 case |
| **Space required** | **29.12 W × 10.31 D × 11.02 H** — four abreast |
| Fit | ⚠️ **29.12 in against 28 in nominal** — about an inch more than the bank in service |
| BMS | **Internal to each battery — four independent** |
| Protection | Self-heating · no pre-disconnect signal |

**At four it matches C3 on capacity — 400 Ah nominal, 320 usable:**

| | 4 × Battle Born BBGC2H | C3 — Smart BMS build |
|---|---|---|
| Batteries | $3,996.00 *(4 × $999, list)* | $2,810.62 |
| BMS | none — internal to each battery | $212.93 |
| Charger, monitor, regulator | $1,178.21 | $1,178.21 |
| **System** | **$5,174.21** | **$4,201.76** |
| **Per usable Ah** | **$16.17** | **$13.13** |

**The gap is $972.45, and that is the floor.** Shipping on ~120 lb of lithium is not
included, and the bases differ — Victron is Fisheries pricing with an account
discount, Battle Born is manufacturer list. **Fisheries do not carry them and no
local source has been identified yet** — if one can be found, freight and
warranty-by-freight drop away and the gap narrows.

**What the $972 buys — both real:**

- **Heating**, which removes the **+5 °C charge limit** that is currently the only
  caveat standing against C3. The compartment "rarely drops below 40 °F" — 4.4 °C, a
  thinner margin than it reads.
- **Four independent BMSs.** The spares list calls the single Smart BMS *"the single
  point of failure… if it fails the house bank is offline, not degraded"* — which is
  why a $212.93 spare is carried. Four drop-ins degrade instead: lose one and 240
  usable Ah remain. For offshore that is a different failure mode, not a smaller one.

**What it costs:**

- **No pre-disconnect signal.** Load-dump protection falls back to the permanent
  lead-acid sink — a one-time wiring decision rather than an ongoing discipline, but
  still a mitigation where the Smart BMS is architectural.
- **No cell-level visibility** beyond basic, and no closed-loop path to the WS500.
- **It fills the compartment.** The Victron pair uses 25.28 of 28 in and 5.98 of ~11
  in; four Battle Borns use essentially all of both.

> **Verdict: B stays, but not by much.** Battle Born is cheaper to dismiss on paper
> than in fact. It loses on $972 plus
> freight, against one certain benefit
> (redundancy) and one unverified one (heating). **Measure the compartment's winter
> low before treating that as settled** — if charging is ever blocked below 5 °C,
> heating stops being a nice-to-have and becomes the reason the bank doesn't charge in
> spring.

**At two batteries rather than four** it is straightforwardly out: 200 Ah nominal, ~160 usable
against the 220 in service, at $13.13–14.38 per usable amp-hour. Less capacity than
today, for more per amp-hour than any other option.

---

So the choice is B, C or E.

**Between those three:**

- **B** — the best balance of fit, cost and management, and **now the clear answer
  rather than the likely one.** See below.
- **C** — only if the Lynx has somewhere to live and true SOC is worth the premium.
- **E** if you enjoy the build and want maximum control for minimum money.

### E — Component build

| | |
|---|---|
| **Quantity** | 4 prismatic cells + REC BMS |
| **Total** | **~$1,500–2,200** *(est.)* |
| Capacity | ~300 Ah nominal · **~240 usable** *(cell dependent)* |
| **Space required** | Cell dependent — **best space efficiency of any option** |
| BMS | REC · full cell-level visibility · pre-disconnect available |
| Protection | Enclosure dependent · heating added yourself |

Cheapest per amp-hour, best space efficiency, best visibility and control. The costs
are real work — top-balancing, commissioning, enclosure, adding heating — plus cell
sourcing risk and possible questions from a surveyor or insurer.

---

## Decision logic

**B — Victron LFP Smart + Smart BMS 12/200, $3,023.55.**

| | Total | Usable | Why not |
|---|---|---|---|
| **A** Epoch | $2,599 | 368 Ah | 460 Ah in one box; protection depends on DVCC, unconfirmed |
| **B** ⭐ | **$3,023.55** | 320 Ah | — |
| **C** NG + Lynx | $3,691–3,904 | 320 Ah | $517–730 more than B with a SmartShunt; two or three modules where B needs one |
| **D** Battle Born | $3,996 + freight | 320 Ah | $972 more; no pre-disconnect; no local source |
| **E** Component build | ~$1,500–2,200 | ~240 Ah | Cheapest per amp-hour, and a project |

**B wins on space and system cost, not on architecture.** C is the better-integrated
system and A is the better value; B is the one whose alternator protection is hardware
rather than a signal that has to arrive, in the compartment that has constrained every
part of this decision.

**Each of the other three could displace it on a single unanswered question:**

- **A** — if Epoch confirm the BMS publishes charge limits
  ([Epoch Enquiry](https://github.com/hishma/svpacificloon/wiki/Epoch-Enquiry))
- **D** — if the compartment's winter low makes heating necessary, or a local supplier
  is found
- **C** — if the height profile shows more room than assumed


## Not yet priced

- **Lithionics** — the one brand plausibly offering heating *and* external BMS logic
  with signal outputs. Premium; request a quote against the envelope.
- **Discover** with Lynx II BMS — explicitly Zeus-compatible; worth a quote.
- **Mastervolt MLI Ultra**, **MG Energy**, **Relion LT** — see §12.9.

---

## Before ordering anything

1. Daily amp-hour consumption from the Xantrex
2. Clear height at 12 in of depth, and narrowest hatch dimension
3. Written confirmation from the chosen vendor on side mounting, if applicable
