Companion to [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging). The full
technical reasoning behind each option is in
[LFP Options](https://github.com/hishma/svpacificloon/wiki/LFP-Options).

---

## TL;DR

**Option B wins: 2 × Victron LFP Smart 200 Ah + Smart BMS 12/200 — $3,023.55 for
400 Ah.**

- **A (Epoch) is no longer eliminated by the criterion, and it is cheaper than B.**
  Two models — **C12460A** and **C12460A-A** — differing only by a user-serviceable
  Class T fuse and cycle life. At $2,599 the -A is **$424.55 below C3 with 15% more
  usable capacity**. It loses on failure mode: one 97 lb pack, no redundancy, and
  protection that depends on DVCC. ⚠️ **The table's "no pre-disconnect signal" is
  probably wrong** — both models advertise Victron BMS CAN and GX integration
- **D (Battle Born) is viable at four, and loses on ~$972 plus freight** — not on
  the criterion. Four GC2s do fit, contrary to an earlier assessment, giving the same
  400 Ah as B. It buys heating and four independent BMSs; it costs the pre-disconnect
  signal, cell visibility, and a supplier with no local presence. **See the section
  below before answering "can't you just use Battle Born?"**
- **C (Victron NG + Lynx) costs $667–880 more** for an IP22 BMS, two or three
  modules instead of one, and a tighter fit. Its ingress advantage largely
  evaporated once the BMS ratings were checked
- **E (component build)** is cheapest per amp-hour but is a project
- **Two earlier conclusions were wrong and are corrected below:** ingress was not
  "the strongest argument for C", and both BMS price estimates were roughly double
  reality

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

| | **A — Epoch** | **B — Victron Smart + BMS 12/200** | **C — Victron NG + Lynx NG** | **D — Battle Born** | **E — Component build** |
|---|---|---|---|---|---|
| **Configuration** | 1 × **C12460A-A** (V2-T) | 2 × LFP Smart 200 Ah | 2 × NG 200 Ah | **4** × 100 Ah GC2 heated | 4 × prismatic cells + REC BMS |
| **Capacity** | 460 Ah | 400 Ah | 400 Ah | **400 Ah** | ~300 Ah (cell dependent) |
| **Battery cost** | **$2,599.00** | **$1,405.31 ea** | **$1,334.93 ea** | **$999 ea** | ~$500–800 total |
| **BMS cost** | Included | **$212.93** | **$808.20** (Lynx NG 500 A) | Included | ~$500–700 |
| **Other components** | Cradle fabrication | Fusing | **1–2 Lynx Distributors @ $212.93** | — | Contactor, Class-T, enclosure, heating |
| **System total** | **$2,599** + cradle | **$3,023.55** | **$3,691–3,904** | **$3,996** *(+ freight)* | **~$1,500–2,200** *(est.)* |
| **Per amp-hour** | **$5.65** | **$7.56** | $9.23–9.76 | $9.99 | ~$5–7 |
| **Fits envelope?** | Side-mounted only, cradle required | **Yes — excellent**, 5.98 in high on sides | Yes, tight at 26.9 in wide | Yes, easily | Yes — best space efficiency |
| **Heated** | **Yes** | No | No | Yes | Add yourself |
| **Pre-disconnect signal** | ⚠️ **See below — the "No" is probably wrong** | **Yes** | **Yes** | **No** | **Yes** |
| **Cell-level visibility** | Bluetooth | Bluetooth | Bluetooth + integrated shunt | No | Full |
| **Ingress protection** | IP67 | **IP22** | IP65 | Not rated | Enclosure dependent |
| **Serviceable** | **Class T user-serviceable** on the -A | No | **Yes** | No | **Yes** |
| **Closed-loop with Zeus** | Likely (VE.Can) | Via GX | Via GX | No | Yes (REC listed) |
| **Redundancy** | Single pack | 2 packs, **1 BMS** | 2 packs, 1 BMS | **4 packs, 4 BMSs** | Single string |
| **Effort** | Low + cradle | Medium | Medium | **Lowest** | **Highest** |

---

## What the money actually buys

**A — Epoch.** Cheapest route to large capacity, the only single-box option that is
both heated and high-capacity, and — at the real price of $2,599 for the **-A** — a
cheaper system than B. The cost is architectural: a single pack with no redundancy,
pre-disconnect that depends on DVCC through a GX, and a fabricated cradle because it
only fits on its side. Fully worked below, including the two model variants.

⚠️ **Important caveat found in dealer guidance:** at least one Epoch dealer advises
setting maximum charge voltage to **13.8–13.9 V rather than 14.2 V**, specifically to
prevent nuisance disconnections of the charge MOSFETs — and notes that *disconnections
during direct alternator charging may cause voltage spikes harmful to sensitive DC
electronics.* That is the load-dump concern confirmed by the supply chain, and the
workaround costs you some usable capacity. Verify with Epoch directly.

**B — Victron Smart + Smart BMS 12/200.** The best fit and, for this boat, arguably
the best-matched management. The Smart BMS 12/200 is **purpose-built for 12 V systems
with an alternator**: it combines a current limiter, battery combiner and battery
protector, has a dedicated alternator connection providing current limiting and
one-way flow, includes a pre-alarm contact, and is described as letting you *safely
connect any size 12 V alternator.* That addresses the load-dump problem in hardware
rather than by mitigation.

Weak point is IP22 — dust and drip only. Acceptable in a dry settee locker, poor by
marine standards. And no heater.

**C — Victron NG + Lynx Smart BMS NG.** Everything B does, plus IP65 batteries, a
removable cover for service, an integrated shunt giving true SOC, native VE.Can and
**NMEA 2000**, a built-in contactor usable as the main system switch, and a pre-charge
circuit that removes the need for external pre-charging on the inverter.

*Corrected 30 July 2026:* the Lynx is **not** mandatory in the strict sense — the NG
line also works with **smallBMS NG** and **VE.Bus BMS NG**. But neither has a system
connection or an alternator port, so for Route A the Lynx is the practical choice.
Both alternatives are **IP20**; the Lynx is **IP22**.

Real pricing came in well under the earlier ~$1,561 estimate at **$808.20** — but the
Lynx *"is part of the Lynx Distribution System"*, and the datasheet's own worked
example adds **two Lynx Distributors** and a GX device. Costed as a system rather than
a box, C is **$667–880 more than B**.

**D — Battle Born.** Simplest and lowest effort, heated, excellent support, and at
**four** units it reaches the same 400 Ah as B with four independent BMSs instead of
one. The costs are the pre-disconnect signal, cell-level visibility, ~$972 plus
freight, and no local supplier. Fully worked below.

**E — Component build.** Cheapest per amp-hour, best space efficiency, best visibility
and control, and REC is on the Zeus compatibility list so closed-loop is available.
Costs are real work — top-balancing, commissioning, enclosure, adding heating — plus
cell sourcing risk and possible questions from a surveyor or insurer.

---

## Decision logic

**A and D are out — but for different reasons, and neither is simply "the criterion
said so".**

### A — Epoch: two models, and the elimination needs revisiting

**There are two, and they are nearly the same battery.**

| | **C12460A** (Elite V2) | **C12460A-A** (Elite V2-T) |
|---|---|---|
| Capacity · size · weight | 460 Ah · 20.86 × 8.65 × 12.06 in · 97 lb | **identical** |
| Self-heating · IP67 · warranty | Yes · Yes · 11 yr | Yes · Yes · 11 yr |
| CAN | 500 kbit/s Victron comms, **BMS CAN + GX integration** | 500 kbit/s, **DVCC compatible** |
| Cycles | 3,500+ | **4,000+** |
| Internal fuse | 400 A, UL60691, internal | **400 A Class T, user-serviceable** |
| Max cont. charge | 230 A | 210 A |
| Charge V / BMS cutoff | 14.6 V | 14.52 V |
| Price | not recorded | **$2,599.00** |

**The -T is a fuse and cycle-life revision, not a new architecture.** Its substantive
gain is that the Class T becomes user-serviceable, which answers the "serviceable:
No" objection in the table above.

> ⚠️ **The pre-disconnect verdict looks wrong, and it was the sole reason for
> elimination.** The table marks Epoch "No" while separately crediting it with
> "Closed-loop with Zeus: likely (VE.Can)" — those contradict. The *original* V2
> already advertises **BMS CAN + GX integration** over 500 kbit/s Victron comms, and
> the -A states **DVCC** explicitly. A battery publishing charge and discharge limits
> to a GX **is** the pre-disconnect mechanism.
>
> **Open question — drafted and ready to send:** does the V2 publish *charge-current
> limits* (true DVCC), or only report SOC and alarms? The -A says DVCC; the V2 does
> not use the word. The criterion turns on exactly that. See
> [Epoch Enquiry](https://github.com/hishma/svpacificloon/wiki/Epoch-Enquiry).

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

**$424.55 cheaper with 15% more usable capacity** — and the earlier "~$1,790 (est.)"
was 31% below the real price, so the old figure flattered it in a way the true one
does not need to.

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

> **Verdict: genuinely contested, and no longer eliminated by criterion.** It wins on
> cost, capacity and ingress; it loses on failure mode and on depending for its
> protection on the software layer these guidelines were written to avoid. **C3 is
> $425 more for two packs instead of one and hardware protection instead of
> choreography** — a judgement about how the system should fail, not about money.

### D — Battle Born: viable at four, and priced for the question you'll be asked

**"Can't you just use Battle Born?" is a reasonable question and deserves a real
answer rather than a criterion.** Assessed properly, it comes down to about $1,000
and a temperature nobody has measured.

**Four fit.** An earlier assessment said the golf-cart format was *"around 11 in tall
and fails the 10 in limit outright."* **That is wrong** — the bank in service today is
four GC2-format Lifelines at roughly 10.87 in tall. The envelope's 10 in figure is
nominal, and the wedge means real clearance varies with depth.

| | Battle Born GC2 | Lifeline GPL-4CT *(installed)* |
|---|---|---|
| Length | 10.31 in | ~10.28 in |
| Width | **7.28 in** | ~7.06 in |
| Height | 11.02 in | ~10.87 in |

Width is the binding dimension, and it compounds: **4 × 7.28 = 29.12 in** against
4 × 7.06 = 28.24 in for what is installed — roughly an inch more than the present
bank. The owner assesses that as accommodatable. *(GPL-4CT figures are published
spec; confirm against the batteries themselves.)*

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
discount, Battle Born is manufacturer list. **Fisheries do not carry Battle Born and
no local supplier is known**, so freight, lead time and warranty-by-freight all land
on the Battle Born side.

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

> **Verdict: C3 stays, but not by much, and not for the reason previously given.**
> Battle Born is cheaper to dismiss on paper than in fact. It loses on $972 plus
> freight to a supplier with no local presence, against one certain benefit
> (redundancy) and one unverified one (heating). **Measure the compartment's winter
> low before treating that as settled** — if charging is ever blocked below 5 °C,
> heating stops being a nice-to-have and becomes the reason the bank doesn't charge in
> spring.

**At two rather than four** it is straightforwardly out: 200 Ah nominal, ~160 usable
against the 220 in service, at $13.13–14.38 per usable amp-hour. Less capacity than
today, for more per amp-hour than any other option.

---

So the choice is B, C or E.

**Between those three:**

- **B** — the best balance of fit, cost and management, and **now the clear answer
  rather than the likely one.** See below.
- **C** — only if the Lynx has somewhere to live and true SOC is worth the premium.
- **E** if you enjoy the build and want maximum control for minimum money.

### B vs C — settled on real prices and datasheets, 30 July 2026

*Verified against the Lynx Smart BMS NG datasheet and the NG BMS overview, both now
in this folder. `Lynx Smart BMS NG — M10` confirmed as the correct variant.*

| | B — LFP Smart + Smart BMS 12/200 | C — NG + Lynx Smart BMS NG |
|---|---|---|
| **System cost, 400 Ah** | **$3,023.55** | $3,691–3,904 |
| **Ingress** | IP22 battery / **IP65 BMS** | **IP65 battery** / IP22 BMS |
| **Alternator capacity** | **100 A port ceiling** — tight against a 120 A alternator | **No ceiling** — lands on a 500 A busbar |
| **Alternator protection** | Dedicated input with **hardware current limiting**; starter battery permanently on the alternator bus | **Programmable relay controls the regulator via its ignition cable**, with *"Alternator ATC mode for safe alternator disconnection before battery disconnects"* |
| **True SOC** | Needs a SmartShunt (~$150) | **Built in** |
| **N2K** | No | **Native VE.Can + NMEA 2000** |
| **DVCC with a GX** | **No** — the Smart BMS 12/200 uses ATC/ATD contacts, not CAN | **Yes** — the intended architecture. *So a GX bought for BMS control is a C cost; one bought for solar, VRM and N2K is neutral* |
| **Extras** | — | Contactor as main system switch, pre-charge circuit, DVCC with a GX |
| **Modules to mount** | **One**, 65 × 120 × 340 mm | BMS + **1–2 Lynx Distributors** |
| **Fit in the locker** | Side-mounted, **25.28 in × 5.98 in high** — generous | **26.86 in wide × 9.25 in tall** — tight on both axes |
| **Maturity** | Established | Newer, some certifications listed as pending |

**Two corrections to earlier revisions of this document:**

1. **Ingress was called "the strongest remaining argument for C over B."** It is not.
   The Smart BMS 12/200 is IP65 and the Lynx Smart BMS NG is IP22 — and the NG line's
   alternative BMSes (smallBMS NG, VE.Bus BMS NG) are IP20. Neither option yields a
   sealed system.
2. **An intermediate revision claimed C's alternator handling was weaker.** Withdrawn.
   The Lynx's relay commanding the regulator *before* the contactor opens is precisely
   the pre-disconnect signal §12.4 asks for, and with a WS500 or Zeus — both of which
   accept a discrete disable input — it is a documented path. **B's advantage is
   robustness, not sophistication:** its protection does not depend on a signal
   arriving or a regulator responding.

**Conclusion: B**, on **space and system cost** rather than on architecture.

C is a genuinely better-integrated system — native N2K on a boat that has and uses
it, SOC built in, a contactor as main switch, and no 100 A alternator ceiling. But it
costs **$517–730 more** once B is given a SmartShunt for parity, and it needs two or
three modules mounted where B needs one, in a compartment whose batteries alone
occupy 25 of 28 inches. **Space has been the binding constraint on this entire
decision, and C is the option that consumes more of it.**

*If the compartment turns out to have more room than assumed — the height profile is
still unmeasured — C deserves a second look.*

**If the requirement is negotiable**, A is the value leader and the only heated
high-capacity single box — accept the cradle, the 13.8 V workaround, and mitigate the
load dump with a permanent lead-acid sink on the alternator bus.

### Heating — largely resolved, and it changes the ranking

The compartment sits at or below the waterline, so its temperature is dominated by
surrounding water rather than cabin air. Local water rarely drops below 40 °F, the boat
winters in a marina on shore power, and the cabin can be heated during cold snaps.

Two honest qualifications:

- **40 °F is 4.4 °C, just below the 5 °C charge threshold.** It is closer than "rarely
  below" suggests, so occasional excursions are plausible.
- **But the failure mode is benign.** Only *charging* is blocked; discharge runs to
  −20 °C. Hitting the limit means the bank temporarily won't accept charge — an
  inconvenience you would see reported by the BMS, not damage. With shore power and
  cabin heat available, it is recoverable in hours.

**Consequence: the heater stops being a differentiator.** Epoch loses its main
advantage over the Victron options, and **B becomes the front-runner.**

### Ingress — the argument is weaker than it looked

*Revised 30 July 2026 against Victron's BMS overview datasheet.*

A compartment at or below the waterline is dry in normal service — the photograph
confirms it — but any ingress event puts water at battery level. The battery ratings
are:

- **Victron Smart: IP22.** Dust and dripping water only.
- **Victron NG: IP65.** Sealed against dust, withstands low-pressure jets.
- **Epoch: IP67.** Immersion rated.

**But the BMS ratings run the other way, and that was missed:**

| | Batteries | BMS |
|---|---|---|
| **B** | LFP Smart — **IP22** | Smart BMS 12/200 — **IP65** |
| **C** | NG — **IP65** | **Lynx Smart BMS — IP22** |

**Neither option is a sealed system.** Earlier revisions called ingress "the strongest
remaining argument for C over B." It is not — Option C's mandatory BMS is a step
*down* from what Option B uses.

**The asymmetry still tilts slightly to C**, because batteries must sit low in the
compartment where water arrives first, while a BMS can in principle be mounted higher.
**Except the Lynx cannot easily be moved:** the datasheet notes it *"is part of the
Lynx Distribution System"* — a busbar architecture carrying full system current, which
wants short heavy cables and therefore proximity to the batteries.

Counterpoint that still stands: in a genuine flooding event the batteries are not the
primary problem, and a dry locker with sound plumbing above it may never see water.

---

## Not yet priced

- **Lithionics** — the one brand plausibly offering heating *and* external BMS logic
  with signal outputs. Premium; request a quote against the envelope.
- **Discover** with Lynx II BMS — explicitly Zeus-compatible; worth a quote.
- **Mastervolt MLI Ultra**, **MG Energy**, **Relion LT** — see §12.9.

---

## Before ordering anything

1. Daily amp-hour consumption from the Xantrex
2. Clear height at 12 in of depth, and narrowest hatch dimension
3. ~~MS2012 inverter software revision~~ — **ANSWERED 30 July 2026: Rev 1.8.**
   That is below Level 1 on the MS2012 compatibility table (L1 needs ≥ Rev 2.6),
   so the `Custom` battery type is unavailable and **the LFP voltages
   (14.2 / 13.5 V) cannot be set on this inverter/charger.**

   > **Budget consequence: the MS2012 does not carry over.** Every option below
   > now also needs either a replacement inverter/charger, or — more likely given
   > the location has no room to grow — **unbundling into a separate shore charger
   > and a small inverter.** That cost is not in the table below and should be
   > added before comparing totals.

   *One email before treating it as final: ask Sensata whether Rev 1.8 can be
   upgraded (MS §3.10). Expect factory service or no.*
4. A real quote on the Smart BMS 12/200 — the least certain figure in the table
5. Written confirmation from the chosen vendor on side mounting, if applicable
6. Confirmation from ARCO and the battery maker that their CAN implementations
   actually interoperate
