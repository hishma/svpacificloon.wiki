Companion to [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging). The full
technical reasoning behind each option is in
[LFP Options](https://github.com/hishma/svpacificloon/wiki/LFP-Options).


## TL;DR

**Victron lithium iron phosphate (LFP) Smart 200 Ah + Smart battery management system (BMS) 12/200 — $3,023.55 for 320 usable Ah.** It
grades **A** on load-dump protection, envelope fit and maturity, **B** on redundancy
and price. It is neither the cheapest nor the largest, and it is chosen for the first
two: it is the only option whose alternator failure mode is designed out rather than
mitigated, and the only one that clears the compartment on every axis with margin.

- **Epoch C12460A-A — bigger, and barely cheaper once it is costed whole.** The
  battery is $2,599, but a **Cerbo is mandatory** — it is the only route to the
  pre-disconnect signal — and it needs a DC-DC. **$2,997 as a working system**, which
  is **$26 below the Victron** rather than the $425 the battery price suggests, for 48
  more usable amp-hours. Still the lowest cost per usable amp-hour at **$8.15**, now
  in the same band as the recommendation. Against it, 460 Ah in a single 97 lb pack
  graded **F** on redundancy, and load-dump protection graded **B** because it depends
  on Distributed Voltage and Current Control (DVCC) reaching the charge sources through a GX. ✅ **Confirmed 4 August: the BMS
  does publish charge and discharge limits**, so the criterion is met — but there is no
  discrete output. See
  [Epoch Enquiry](https://github.com/hishma/svpacificloon/wiki/Epoch-Enquiry)
- **Victron Lithium NG + Lynx Smart BMS NG — the same 320 usable Ah for $816–1,029
  more.** Protection is signalled rather than designed out (**B**), the BMS is ingress protection rating IP22,
  it is two or three modules where one will do, and its certifications are still
  pending (**C** on maturity)
- **Victron Lithium SuperPack NG × 4 — eliminated on the criterion, not the price.**
  $3,889 for 320 usable Ah, and the only option combining heating, IP65 throughout,
  four independent BMSs and nothing extra to mount. But **neither mode of its
  External Feedback Signal warns before charging stops** — the low-SoC signal starts
  a charger, and the disconnection signal reports that the internal protection
  *failed to open*. Grade **F** on load-dump, at $12.15 per usable amp-hour
- **Battle Born BBGC2H — $972 more, and the only grade A on redundancy.** Four
  independent 100 Ah batteries, four BMSs, heating included. It grades **F** on
  load-dump — no signal of any kind — so the permanent lead-acid sink carries the
  whole burden
- **Battle Born BBGC3H — does not fit**: two are 45.66 in wide against 28, and one
  pack holds 216 usable Ah, a downgrade on the bank in service

**Sizing rule: as much capacity as fits the compartment at a reasonable price**,
because demand is expected to grow. **The compartment was measured on 30 August 2026
and no longer gates the order** — it eliminates one option, on width. Daily consumption
validates the choice rather than setting it.

⬜ **It is scheduled for the string split**, which is the only time the compartment is
empty enough to measure — see
[Bank Recovery Field Card](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Field-Card).
**It could reopen two options:** the NG build *"deserves a second look"* with more
room, and depth is the Epoch's only real fit objection.


## Goals

**The criteria are not generic; they come from how the boat will be used.** The fuller
statement, including what each guideline settles elsewhere, is in
[DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy#1-the-frame) §1.

**A ten-year service window, on the last boat.** Whatever goes in should still be
working at the end of it. This is not a purchase to revisit in three years, which is
why *Maturity* is graded — a product line too new to have a service history is a
ten-year bet on the vendor as much as on the battery.

**The usage profile is changing**, from weekend and day sailing to extended cruising:
days at anchor, limited shore power, limited solar, and **less motoring than now**. The
bank stops being topped up between outings and starts being cycled daily. That is what
makes *usable* amp-hours the unit that matters, and why *Price* is graded per usable
amp-hour rather than on the cheque.

**Remote, and a long way from support.** A failure gets diagnosed and worked around,
not handed to a dealer. That is what *Redundancy* asks — whether one failure costs you
capacity or costs you the bank — and it is why *Load-dump protection* rewards a
hardware interlock over a signal that has to arrive and be acted on.

**Usability and reliability outrank capability.** Complexity and dependence on software
are a stated concern, so the better-integrated system is not automatically the better
one. Fewer boxes, fewer protocols, and failure modes that can be reasoned about at
anchor in the dark.

*Envelope fit* is the exception: it comes from the boat, not the plan, and it does not
negotiate.


## How to read this

**This document assumes lithium and asks which one.** Whether lithium at all — against
replacing the absorbent glass mat (AGM) bank, costed over ten years — is settled in
[DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy#2-track-c--replacing-the-bank-costed-over-ten-years) §2.

**Requirements being tested against:**

| Requirement | Detail |
|---|---|
| Capacity | ≥200 Ah; more if space and price allow |
| Envelope | **28 in W — fixed.** Depth and height are a wedge, and the floor is fabricated — see **Envelope fit** below |
| Management | Cell-level visibility, known thresholds, **pre-disconnect signal**, observable balancing |
| Climate | Charging below 5 °C is blocked unless heated — PNW winter, boat on shore power |
| Regulator | Wakespeed WS500 |
| **Load-dump protection** | **Graded A–F** — see the section below |
| **Envelope fit** | **Graded A–F** — see the section below |
| **Maturity** | **Graded A–F** — see the section below |
| **Redundancy** | **Graded A–F** — see the section below |
| **Price** | **Graded A–F** — see the section below |

**Compare system cost, not battery cost.** Some options are complete in one box;
others are a battery that cannot legally or safely operate without a separate BMS,
contactors and fusing. The cheapest battery does not win any of them.

**What that means for the totals here, precisely:**

| | In the totals? | Why |
|---|---|---|
| **Battery and its BMS** | ✅ Yes | The option itself |
| **Per-option extras** — a DC-DC, a GX where it is mandatory | ✅ **Yes** | They differ between options, so they **do not cancel**. Leaving them out is exactly the error this rule warns against |
| **Universal items** — charger/inverter, regulator, monitor, fusing, cabling, mounting | ❌ No | Identical on every path, so they cancel and would only inflate every row equally |

### Additional components

**No option here is just a battery** — converting to lithium affects the whole DC
charging system. Some of what follows is required by the chemistry whatever you buy;
some depends on which battery. **The first group is excluded from the totals because
it cancels; the second is included because it does not.**

#### Needed by all

| | Cost | Why |
|---|---|---|
| **Charger/inverter** — MultiPlus 12/1200 | **$445** | The MS2012 at firmware Rev 1.8 cannot produce LFP voltages. **Mandatory** |
| **Alternator regulator** — WS500 | $584.99 | The MC-612 *can* reach LFP voltages but terminates on field percentage. Wanted, not strictly required |
| **Battery monitor** — [BMV-712](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Datasheet-BMV-712-Smart-EN.pdf) | $148.22 | Not required by the chemistry. Retires two unsupported instruments |
| Class T fuse, cabling, mounting | — | Some batteries include the fuse; see below |
| Battery platform | — | The compartment floor follows the hull curve |

#### Needed only by specific batteries

| | External BMS | **DC-DC for the start battery** | [GX device](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Datasheet-Cerbo-GX-GX-Touch-EN.pdf) | Also |
|---|---|---|---|---|
| **Victron Smart** | $212.93 | **Not needed** | Optional | — |
| **Victron NG + Lynx** | $808.20 + distributors | ~$149 | Needed for DVCC | — |
| **Epoch** | Included | ~$149 | **Mandatory** for DVCC | Cradle fabrication |
| **SuperPack NG** | Included, one per pack | ~$149 | Optional | — |
| **Battle Born GC2** | Included | ~$149 | Optional | — |

**The DC-DC is the one people miss.** The Duo Charge currently charges the start
battery from the house bank, deciding when to run by **sensing house voltage — awake
above 13 V, asleep below** ([DDC-12/24
manual](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/SUP-0202-Digital-Duo-Charge-DDC-1224-Installation-and-Operation-Manual-REV.B.pdf)).
A lithium bank sits above 13 V from full down to nearly empty, so **it would never
sleep.** Balmar's alternative — moving its ON/OFF wire to the regulator's ignition
circuit — would fix that, but there is no reason to: the Smart BMS 12/200 makes it
redundant, at no extra cost, because the BMS is already in the total.

Victron state the BMS *"has a dedicated alternator input… it will current limit the
alternator supply and block reverse current from the lithium battery into the starter
battery"*, and that input activates *"when the alternator is running, and the starter
battery has reached a sufficient voltage"* — **the start battery shares that terminal
and is charged directly by the alternator, first**
([BMS overview](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Datasheet-BMS-overview-EN.pdf)).

**Every other option needs the start battery's charge path put back** — an [Orion-Tr
Smart 12/12-18](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Datasheet-Orion-Tr-Smart-DC-DC-chargers-isolated-250-400W-EN-.pdf) at
**$149.02**, or the [Orion XS 12/12-50](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Datasheet-Orion-XS-DC-DC-battery-charger-EN.pdf)
at $301.46. The Lynx datasheet names the Orion XS as its companion, which is Victron
confirming the same thing.

**The permanent lead-acid sink follows the same pattern.** It is inherent on the Smart
BMS, because the start battery already shares the alternator node. On every other
option it is wiring you must do and never undo — free, but a step that can be lost.

## Selection criteria

**Five things separate these options; everything else they share.** Each is graded
**A–F** so the options can be compared on it directly, and each section below defines
what its grades mean — the scales are not interchangeable. Every grade also appears in
the option's own section, next to the evidence for it.

**Grades rank, they do not disqualify.** An F is a real cost to be paid somewhere else
— in wiring, in a workaround, or in accepting a failure mode — not a reason the option
is off the table. Only *Envelope fit* can end an option outright, because a battery
that does not physically fit cannot be bought.

---

### Load-dump protection

Load dump is an **alternator** problem. If the BMS opens while the alternator is
charging, the field is still energised and output voltage spikes — and
**no regulator reacts fast enough to a millisecond transient.** The damage runs from
alternator diode failure to harm on the DC bus, which here means the AIS, the VHF, the
NMEA 2000 devices and the plotter.

Shore chargers and MPPTs are regulated switch-mode supplies that simply stop when their
load disappears, so they raise no equivalent risk and earn no grade.

**When it happens.** With conservative voltage margin — charging to 14.2 V against a
14.5 V cutoff — a high-voltage disconnect should not occur in normal service. **The
realistic trigger is the cold-charge block:** motoring on a cold morning with a cold
pack is exactly a disconnect during alternator charging, and no amount of voltage
discipline prevents it.

| Grade | Meaning |
|---|---|
| **A** | **Designed out** — the alternator path cannot be abruptly opened. Nothing to wire, nothing to remember |
| **B** | **Signalled** — the BMS warns the regulator before opening, by a documented path. Depends on the signal arriving and the regulator responding |
| **C** | **Unconfirmed** — capability claimed, but nothing proven to reach the alternator regulator |
| **F** | **None** — the option brings nothing of its own |

**An F is not unsafe.** A permanent lead-acid battery on the alternator bus absorbs the
transient whatever the BMS does, and it protects *any* option for the cost of wiring.
**The grade is what the option brings before that is added.** An F means the
installation depends entirely on that sink being wired correctly and never switched
away — a one-time decision, but one a future rewire could undo without anyone noticing.

---

### Envelope fit

**Measured 30 August 2026**, with the compartment half empty at the string split.

| | |
|---|---|
| **Width** | **28 in — the one hard dimension.** No fabrication buys width |
| **Fabricated floor** | **28 × 10 in**, a white panel laid on the hull, **removable** |
| **Restraint** | A wooden cross-beam over the batteries, **removable** |
| **Access opening** | **28 × 14 in** |

| Depth | 8 in | 10 in | 12 in | 14 in |
|---|---|---|---|---|
| **Clear height** | 10 in | 10 in | 9 in | 8.5 in |
| **Hull rise from the 10 in station** | 0 | 0 | **1.0 in** | **1.5 in** |

⭐ **The 10 in of depth is the shelf, not the boat.** The floor and the restraint are
both fabricated and can be re-made for whatever bank is chosen, out to the 14 in
opening. **So depth is a budget item, not a limit.**

**But depth is bought with height.** A battery needs one *flat* floor across its whole
depth, and a floor extended to depth *D* must be built up to the hull height at *D* —
which costs that height across the entire span, not just at the back:

| Floor rebuilt to | Raised by | Clear height, everywhere |
|---|---|---|
| 10 in *(as it stands)* | — | **10 in** |
| 12 in | 1.0 in | **9 in** |
| 14 in | 1.5 in | **8.5 in** |

| Grade | Meaning |
|---|---|
| **A** | **Fits as the compartment stands** — no fabrication |
| **B** | **Fits**, but needs the floor rebuilt deeper, or is tight on one axis |
| **C** | **Fits only just** — under an inch of margin once the floor is rebuilt |
| **F** | **Does not fit** |

**The bank in service confirms the profile.** Four Lifeline GPL-4CT sit four abreast on
the narrow face — about 7 in each across the 28 in — with their ~10.3 in dimension
front-to-back, using essentially the whole fabricated floor.

> **The measurement gates far less than expected.** It eliminates exactly one option,
> the Battle Born GC2, and on **width** — the dimension fabrication cannot buy.
> Everything else fits, so **the decision now rests on load-dump protection, maturity,
> redundancy and price**, not on the compartment.

---

### Maturity

**Why it is a criterion.** This is the last boat, on a ten-year horizon, going
long-distance cruising. What matters is not whether a product is new but whether it
will still be **supportable, certified and buyable** at the end of that — and whether a
failure offshore has a vendor behind it.

| Grade | Meaning |
|---|---|
| **A** | **Established product, long-track-record vendor** — proven in service, certifications complete |
| **B** | **Current generation, complete certification**, but a newer product or a younger vendor |
| **C** | **New product line with certifications listed as pending**, or limited service history |
| **F** | **No vendor behind the result** — self-assembled, no single warranty |

**Newer is not automatically worse**, and it cuts both ways: the newest options here
also carry the longest warranties. What the grade penalises is *unproven* — a
certification still pending, or a product line too new to have a service history.

---

### Redundancy

**The question is what happens when one thing fails**, five hundred miles from a
chandlery. Not whether a failure is likely, but whether it costs you capacity or costs
you the bank.

| Grade | Meaning |
|---|---|
| **A** | **Independent packs, independent BMSs** — one failure degrades capacity; the bank keeps working |
| **B** | **Multiple packs, shared BMS** — a pack failure degrades, but the BMS is a single point of failure. A carried spare converts that from a stoppage into a delay |
| **C** | **Multiple packs, shared component that cannot practically be spared** |
| **F** | **Single point of failure throughout** — any failure takes the whole bank |

**This is where the spares kit earns its place.** On a B, all current passes through
one BMS: if it fails the bank is offline rather than degraded. A **$212.93 spare Smart
BMS** is the cheapest insurance on the boat, and it is why that item sits in the
offshore kit rather than the maybe pile.

**An F cannot be spared away.** Carrying a second 460 Ah pack is not a plan.

---

### Price

**Graded on cost per *usable* amp-hour, not on total**, because the options do not
deliver the same capacity. A cheaper bank that holds less is not cheaper per unit of
what you actually use.

| Grade | Cost per usable Ah |
|---|---|
| **A** | under $8 |
| **B** | $8 – $10 |
| **C** | $10 – $12.50 |
| **F** | over $12.50 |

**Bases are not identical, and it matters at the margins.** The Victron figures are
Fisheries pricing with an account discount; Epoch and Battle Born are manufacturer
list. **Battle Born ship free**, so their figure is delivered.

> ## ⚠️ Read these as direction, not as a budget
>
> Every figure is a **July–August 2026 quote against a purchase planned for winter**,
> so they will move. What survives that drift is the **rank order and the size of the
> gaps** — not the decimals. **Re-quote at order time; do not re-run the comparison.**
>
> | Tier | |
> |---|---|
> | **~$3,000** | **Epoch and Victron Smart, $26 apart** — 0.9%, comfortably inside price movement. **Price does not choose between these two**; redundancy, load-dump topology and envelope fit do |
> | **~$3,850–4,150** | NG build, SuperPack NG, Battle Born — **28–38% dearer**, a gap wide enough to survive any plausible change |


## The comparison

*At a glance. Full specifications, space required and assessment for each are in
**The batteries** below — this table does not repeat them.*

| | **Epoch** | **Victron Smart** ⭐ | **Victron NG + Lynx** | **SuperPack NG × 4** | **Battle Born GC2** | **Battle Born GC3** |
|---|---|---|---|---|---|---|
| **Configuration** | 1 × C12460A-A | 2 × LFP Smart 200 + BMS | 2 × NG 200 + Lynx BMS | 4 × 100 Ah SuperPack NG | 4 × 100 Ah GC2 heated | 1 × 270 Ah GC3 heated |
| **Usable capacity** | **368 Ah** | 320 Ah | 320 Ah | 320 Ah | 320 Ah | 216 Ah |
| **System total** | **$2,997** + cradle | **$3,023.55** | $3,840–4,053 | $3,889 | $4,145 | not obtained |
| **Per usable Ah** | **$8.15** | $9.45 | $12.00–12.67 | $12.15 | $12.95 | n/a |
| **Load-dump protection** | **B** — GX-mediated CAN | **A** — designed out | **B** — Lynx relay signals | **F** — no pre-disconnect | **F** — none of its own | **F** — none of its own |
| **Envelope fit** | **C** — 0.35 in headroom | **A** — fits as it stands | **B** — 0.75 in headroom | **B** — floor +0.75 in; width 27.24 of 28 | **F** — 29.12 in wide vs 28 | **F** — two too wide, one too small |
| **Maturity** | **B** — younger vendor | **A** — established | **C** — certs pending | **C** — battery cert pending | **A** — earliest quality brand | **A** — same vendor |
| **Redundancy** | **F** — 1 pack, 1 BMS | **B** — 2 packs, 1 BMS | **B** — 2 packs, 1 BMS | **A** — 4 packs, 4 BMSs | **A** — 4 packs, 4 BMSs | **F** — 1 pack, 1 BMS |
| **Price** | **B** — $8.15/Ah | **B** — $9.45/Ah | **C–F** — $12.00–12.67/Ah | **C** — $12.15/Ah | **F** — $12.95/Ah | n/a |
| **Heated** | Yes | No | No | **Yes** | Yes | Yes |


## The batteries

**The compartment, which applies to every option below.**

**Envelope: 28 in W — fixed — over a fabricated floor 28 × 10 in**, with the hull
rising 1.0 in by 12 in of depth and 1.5 in by 14 in. **The floor and the restraint are
both removable**, so depth out to the 14 in opening is a fabrication cost rather than a
limit, paid for in height. Measured 30 August 2026; the arithmetic is in §Envelope fit.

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

---

### Epoch C12460A-A

[Epoch 12V 460Ah V2 Elite LiFePO4 Battery | Heated & Victron Ready](https://www.epochbatteries.com/products/12v-460ah-v2-elite-lifepo4-battery)

Datasheets: [C12460A-A quick spec sheet](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/epoch_C12460A-A_quick_spec_sheet.pdf) · [Elite Series V2-T installation manual](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Elite_Series_V2-T_Installation_Manual.pdf)


* Total cost: **$2,997.47** — $2,599.00 + Cerbo $249.45 + DC-DC $149.02
* Usable capacity: **368 Ah**
* Cost Per Usable Ah: **$8.15**
* Load-dump protection: **B**
* Envelope fit: **C**
* Maturity: **B**
* Redundancy: **F**
* Price: **B**


#### Verdict – _Contested_

It wins on cost, capacity and ingress; it loses on failure mode, and its protection depends on the software layer these guidelines were written to avoid. **The Victron Smart is $425 more for two packs instead of one, and hardware protection instead of choreography** — a judgement about how the system should fail, not about money.

- ✅ **Pre-disconnect capability is CONFIRMED — Epoch, 4 August 2026.** *"When DVCC is enabled and the Epoch battery is selected as the controlling BMS, the BMS publishes the charge and discharge limits."* **The criterion that eliminated this option is one it actually meets.** Full reply in [Epoch Enquiry](https://github.com/hishma/svpacificloon/wiki/Epoch-Enquiry).
- ⚠️ **But only through a GX, and there is no discrete output.** *"It will not communicate with the Wakespeed, only the Cerbo."* **A Cerbo is therefore mandatory, not optional, and the $2,997.47 above includes it.** The WS500 can follow DVCC (its manual documents a DVCC lock, and a controller area network (CAN) status meaning *"charging should stop"*), but the protection is then a two-bus software chain with documented sync-loss fallbacks — against a Smart BMS 12/200 that cannot drop the alternator **by wiring**.
- ⚠️ **Epoch decline to recommend an alternator architecture** — *"that is up to a professional electrician"* — with warranty *"decided on a case-by-case basis."* Victron publish and stand behind Route A.
- ✅ **Side mounting is approved**, with anti-shock/anti-vibration material required under the case *"because the side of the case is not as strong as the base."*


#### Pros

- **The most capacity and the lowest cost per amp-hour here**, with the BMS and a
400 A Class T fuse included in the price.

#### Cons

- No redundancy.
- Protection depends on DVCC through a GX — CAN choreography rather than hardware,
and it makes a GX device mandatory rather than optional.
- **The alternator is reached only through the GX.** Epoch confirm there is no
discrete output — *"it will not communicate with the Wakespeed, only the Cerbo."*
The WS500 does follow DVCC, so the chain works in principle, but it is a two-bus
CAN path with documented sync-loss fallbacks rather than a wire. The Epoch manual's
section 9.4 puts the rest on the installer: *"The charging system must remain stable
and safe if the battery-management system reduces current or disconnects the battery
from charging."* A permanent lead-acid sink on the alternator bus is therefore still
required.


#### Specifications

| | |
|---|---|
| Quantity | 1 · BMS and 400 A Class T included in the price |
| Unit price | $2,599.00 · **+ $249.45 Cerbo and $149.02 DC-DC, both required** |
| Nominal capacity | 460 Ah |
| Each unit | 20.86 × 8.65 × 12.06 in · 97.55 lb |
| **Space required** | **20.86 W × 12.06 D × 8.65 H** side-mounted, plus a fabricated cradle |
| **Envelope fit** | **C** — needs the floor rebuilt to 12.06 in, which raises it 1.0 in and leaves **9 in of clear height against an 8.65 in box: 0.35 in.** It fits, barely, and the cradle it already needs must carry that depth |
| BMS | Internal · Bluetooth · CAN-bus 500 kbit/s · DVCC |
| **Load-dump protection** | **B** — the BMS publishes charge limits over DVCC *(Epoch, 4 Aug)* and the WS500 documents both a DVCC lock and code 62, *"charging should stop"*. Both ends of the path are documented; the GX in the middle is mandatory, and whether it re-publishes in the form the WS500 expects is unverified |
| Protection | Self-heating · IP67 · 400 A user-serviceable Class T |
| Cycles · warranty | 4,000+ · 11 year |
| **Maturity** | **B** — certifications complete (UL1973 pack, UL1642 / UL9540A cells, IEC 62619), but a younger vendor than Victron or Battle Born |
| **Redundancy** | **F** — 460 Ah in one 97 lb box with one internal BMS. Any failure takes the whole bank, and a spare pack is not a plan |
| **Price** | **B** — **$8.15** per usable Ah once the mandatory Cerbo and the DC-DC are counted. Still the lowest on the board, but by $1.30 rather than $2.39 |

#### Notes

- **Needs a DC-DC for the start battery**, ~$149 — see *Additional components*.
- **Fit is now measured, and it is the tightest of any option that fits.** Side-mounted
it is 8.65 in tall and 12.06 in deep. The floor has to be rebuilt out to 12 in, which
raises it 1.0 in and leaves **9 in of clear height — 0.35 in of headroom.** The
fabricated cradle it already needs must carry that depth.

---

### Victron LFP Smart 200 Ah + Smart BMS 12/200  ⭐ recommended

Datasheets: [LFP Smart battery](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Datasheet-12%2C8-%26-25%2C6-Volt-lithium-iron-phosphate-batteries-Smart-EN.pdf) · [Smart BMS 12/200](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Datasheet-Smart-BMS-12-200-EN.pdf)


* Total cost: **$3,023.55**
* Usable capacity: **320 Ah**
* Cost Per Usable Ah: **$9.45**
* Load-dump protection: **A**
* Envelope fit: **A**
* Maturity: **A**
* Redundancy: **B**
* Price: **B**


#### Verdict – _Recommended_

Neither the cheapest nor the largest, and chosen for what price and capacity do not capture: **protection that is designed out rather than mitigated.** It is also the only option that fits the compartment with no floor work — but since the measurement of 30 August, fit separates it from almost nothing, and the case stands on load-dump protection.


#### Pros

- **Load dump is solved in hardware, and this is the only option here that does it.**
The Smart BMS 12/200 is purpose-built for 12 V systems with an alternator: current
limiter, battery combiner and battery protector in one, with a dedicated
Alternator/Starter Batt+ port giving current limiting and one-way flow, plus a
pre-alarm contact. Victron describe it as letting you *safely connect any size 12 V
alternator (and starter battery).*
- **The permanent lead-acid sink is inherent**, not a mitigation — the starter battery
shares that node by design, where every other option needs it wired deliberately.
- **The only option that clears the envelope on every axis with room to spare.**
- Established product rather than a current generation still shipping.

#### Cons

- **IP22** on the batteries — dust and drip only. Acceptable in a dry settee locker,
poor by marine standards.
- **No heating.**
- **One BMS carries all current.** If it fails the bank is offline rather than
degraded, which is why a $212.93 spare belongs in the offshore kit.
- **No DVCC** — the BMS uses ATC/ATD contacts rather than CAN.
- True state of charge (SOC) needs a **SmartShunt (~$150)**; the BMS does not provide it.
- No NMEA 2000.


#### Specifications

| | |
|---|---|
| Quantity | 2 batteries + 1 BMS |
| Unit price | $1,405.31 each · BMS $212.93 |
| Nominal capacity | 400 Ah |
| Each unit | 12.64 W × 5.98 H × 9.33 D in |
| **Space required** | **25.28 W × 9.33 D × 5.98 H**, plus the BMS at 65 × 120 × 340 mm |
| **Envelope fit** | **A** — **the only option that fits the compartment as it stands.** 2.7 in of width and 4.0 in of height to spare on the existing 10 in shelf, with no floor work at all |
| BMS | Separate · Bluetooth · **dedicated Alternator/Starter Batt+ port**, 100 A limit |
| **Load-dump protection** | **A** — the alternator port limits current and enforces one-way flow, so the path cannot be dropped |
| Protection | Battery IP22 · BMS IP65 · no heating |
| Cycles · warranty | 2,500 at 80% depth of discharge (DoD) · 3,000 at 70% · 5,000 at 50% |
| **Maturity** | **A** — established product line from a vendor with a long track record |
| **Redundancy** | **B** — 2 packs, 1 BMS. Lose a pack and 160 usable Ah remain; lose the BMS and the bank is offline. A $212.93 spare makes that a delay |
| **Price** | **B** — $9.45 per usable Ah |

#### Notes

- **No DC-DC needed.** The start battery is charged directly through the alternator
port, which is worth ~$149 against every other option.
- The **100 A alternator port ceiling** is tight against a 120 A alternator on paper,
but this one sustains 80–95 A, so it does not bind.

---

### Victron Lithium NG 200 Ah + Lynx Smart BMS NG

Datasheets: [Lithium NG battery](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Datasheet-Lithium-NG-batteries-12%2C8V-25%2C6V-51%2C2V-EN-.pdf) · [Lynx Smart BMS NG](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Datasheet-Lynx-Smart-BMS-NG-EN.pdf)


* Total cost: **$3,840–4,053** — including the $149.02 DC-DC
* Usable capacity: **320 Ah**
* Cost Per Usable Ah: **$12.00–12.67**
* Load-dump protection: **B**
* Envelope fit: **B**
* Maturity: **C**
* Redundancy: **B**
* Price: **C–F**


#### Verdict – _Contested_

Genuinely the better system for someone who wants integration. It loses on space and cost in a compartment where space has been the binding constraint throughout. **The Victron Smart's advantage over it is robustness, not sophistication** — its protection does not depend on a signal arriving or a regulator responding.


#### Pros

- **The better-integrated system.** Native NMEA 2000 on a boat that has and uses it,
SOC built in, a contactor usable as the main system switch, and a pre-charge circuit.
- **A real pre-disconnect signal.** The Lynx relay commands the regulator *before* the
contactor opens, and the WS500 accepts a discrete disable input, so it is a documented
path.
- **No alternator port ceiling** — it lands on a 500 A bus.
- **IP65 batteries**, which sit low in the compartment where water arrives first.
- Serviceable and modular.

#### Cons

- **$816–1,029 more than the Victron Smart**, or **$666–879** once that is given a
SmartShunt for SOC parity.
- **Two or three modules to mount where B needs one**, in a compartment whose
batteries alone occupy 25 of 28 inches.
- **The BMS is IP22** — a step *down* from B's IP65, and the NG line's alternatives
(smallBMS NG, VE.Bus BMS NG) are IP20.
- **The Lynx cannot easily be mounted higher.** Its datasheet notes it *"is part of the
Lynx Distribution System"*, a busbar architecture carrying full system current, which
wants short heavy cables and therefore proximity to the batteries.
- Protection is DVCC choreography rather than hardware.


#### Specifications

| | |
|---|---|
| Quantity | 2 batteries + 1 BMS + 1–2 Lynx Distributors |
| Unit price | $1,334.93 each · BMS $808.20 · distributors $212.93 each |
| Nominal capacity | 400 Ah |
| **Space required** | **26.86 W × 9.25 H** for the batteries, plus BMS and 1–2 distributors |
| **Envelope fit** | **B** — 26.86 in of 28 wide and 9.25 in of the 10 in clear height: **1.1 in and 0.75 in of margin**, on the existing shelf. Tight, but it fits, and the distributors need mounting elsewhere. ***TBC*** — depth not recorded |
| BMS | Separate · **DVCC over CAN** · integrated shunt · native VE.Can and NMEA 2000 |
| **Load-dump protection** | **B** — the Lynx relay commands the regulator before the contactor opens |
| Protection | Battery IP65 · **BMS IP22** · no heating |
| **Maturity** | **C** — mature vendor, but a new product line with some certifications listed as pending |
| **Redundancy** | **B** — 2 packs, 1 BMS. Same structure as B, at $808.20 to spare rather than $212.93 |
| **Price** | **C–F** — $12.00–12.67 per usable Ah, straddling the F threshold at the top of the range |

#### Notes

- **Needs a DC-DC for the start battery**, ~$149 — the Lynx has an alternator ATC mode
but no starter port, and its datasheet names the Orion XS as the companion charger.
- `Lynx Smart BMS NG — M10` is the correct variant.
- **The height profile is now measured**, and it fits on the existing shelf with 0.75 in of headroom. Depth is not recorded — that is the remaining unknown.

---

### Victron Lithium SuperPack NG 100 Ah × 4

Datasheets: [SuperPack NG datasheet](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Datasheet-Lithium-SuperPack-NG-EN-.pdf) · [manual](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/219778-Lithium_SuperPack_NG-pdf-en.pdf) — the External Feedback
Signal is §3.6, and it is what eliminates this option

* Total cost: **$3,889.02** — 4 × $935.00 plus the $149.02 DC-DC
* Usable capacity: **320 Ah**
* Cost Per Usable Ah: **$12.15**
* Load-dump protection: **F**
* Envelope fit: **B**
* Maturity: **C**
* Redundancy: **A**
* Price: **C**

#### Verdict – _Eliminated_

**It fails the pre-disconnect criterion, and its own manual says so.** On every other
axis it is the most attractive thing on the board — the only option combining
heating, IP65 throughout, four independent battery management systems (BMSs) and nothing extra to mount. But it
has no way to tell a charge source to stand down, and at $12.15 per usable amp-hour
there is nothing to offset that.

#### Why it fails — the External Feedback Signal has two modes and neither is a warning

| Mode | What it actually does |
|---|---|
| **ECS** — External Charging Signal | Fires at the configured **low state of charge (SOC)** threshold, to *start* a charger. The wrong end of the range |
| **EDS** — External Disconnection Signal | Fires when *"current flow is detected while ATC or ATD is inactive… a **fail-short of electronic switching devices**"* — it reports that the internal protection **failed to open** |

> ⚠️ **EDS is the inverse of a pre-disconnect signal.** It does not say "I am about to
> stop charging"; it says "I should have stopped and could not." Victron add that it
> *"is a diagnostic signal and is **not intended to directly drive relays, lamps, or
> buzzers**"* — it emits a square wave that needs external logic to interpret.

**Victron's own guidance settles the intent**, from the
[manual](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/219778-Lithium_SuperPack_NG-pdf-en.pdf)'s charge and discharge warnings: *"An external safety relay in
combination with the EFS signal is recommended as redundant protection in addition to
the internal BMS."* **Their answer to a disconnect is a second disconnect, not notice
to the alternator.**

#### Pros

- **Self-heating included** — charge and discharge from −30 °C, removing the +5 °C
  charge limit both other Victron lines carry. Below 0 °C the BMS suspends charging,
  warms the cells and resumes automatically
- **IP65 throughout, with no external BMS to undo it.** The only genuinely sealed
  system considered — the Smart line is IP22 batteries, the NG line an IP22 BMS
- **Four independent packs, four independent BMSs.** Lose one and 240 usable Ah remain
- **Nothing extra to mount** — no external BMS, no distributors, no GX. In a
  compartment where space is the binding constraint that is worth real money
- **No alternator current ceiling**, unlike the Smart BMS 12/200's 100 A port
- 2,500 cycles at 80% depth of discharge (DoD) and 93% round-trip, matching the LFP Smart

#### Cons

- **No pre-disconnect signal of any kind.** The disqualifying one
- **$865 more than the recommended build** for identical usable capacity
- **Battery-level IEC62619 is pending.** The cells carry IEC62619, UL1973 and UL9540A;
  the battery does not yet
- **Needs a DC-DC** for the start battery, ~$149 — there is no alternator port
- Victron warn that where the charge source does not limit current effectively, **an
  external current-limiting device is recommended**: the battery will absorb whatever
  is offered

#### Specifications

| | |
|---|---|
| Quantity | 4 × 12,8 V / 100 Ah · `BAT512110740` |
| Unit price | **$935.00** each *(bluemarine.com, 28 August 2026)* |
| Nominal capacity | 400 Ah |
| Each unit | 273 × 173 × 173 mm — **10.75 × 6.81 × 6.81 in**, plus 15 mm for terminal screws · 23.6 lb |
| **Space required** | **27.24 W × 10.75 D × 7.40 H in**, four abreast |
| **Envelope fit** | **B** — needs the floor rebuilt 0.75 in deeper to 10.75 in, after which 7.40 in sits under ~9.6 in of clear height with **2.2 in to spare.** Being short, the wedge costs it little. **The tight axis is width: 27.24 in of 28, across four units** |
| BMS | **Internal to each battery — four independent.** Bluetooth, push-button on/off, no controller area network (CAN) |
| **Load-dump protection** | **F** — neither EFS mode warns before charging stops. See above |
| Protection | **Self-heating** · **IP65** · internal short-circuit protection above 800 A · configurable discharge floor |
| Charging | 30 A recommended per unit, 100 A max continuous — **120 A recommended across four**, comfortably above the alternator's 80–95 A |
| **Maturity** | **C** — new line, and **battery-level IEC62619 listed as pending**. Same grade as the NG line, for the same reason |
| **Redundancy** | **A** — 4 packs, 4 independent BMSs, matching Battle Born |
| **Price** | **C** — $12.15 per usable Ah |

#### Notes

- ⚠️ **Only the 100 Ah fits.** The 200 Ah is **466 mm — 18.35 in — long**, so two need
  36.7 in against a 28 in compartment, and they cannot be stacked at 7.40 in each
  against 10 in of height. **One alone is 160 usable against the 220 in service
  today**, the same 27% downgrade that rules out the single LFP Smart.
- **Route B would make it safe.** Alternator → start battery → DC-DC → house bank puts
  the start battery permanently on the alternator bus by construction, so load dump
  cannot occur whatever the BMS does. **But Route B was rejected on throughput** — a
  single 50 A unit is about nine hours from empty, so two are needed, pushing an
  already dearer option further from the recommendation. See
  [LFP Options](https://github.com/hishma/svpacificloon/wiki/LFP-Options) §12.2.
- **Series connection is not supported**, so this line cannot serve a 24 V system.
  Irrelevant here, but worth recording.

---

### Battle Born BBGC2H — 100 Ah GC2

[100Ah 12V GC2 Heated LiFePO4 Deep Cycle Battery Kit — BBGC2H-1KIT](https://battlebornbatteries.com/product/12v-gc2-lifepo4-heated-battery-kit/)

Datasheets: [BBGC2 data sheet](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/BBGC2_Data_Sheet.pdf) · [BBGC2 manual](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/BBGC2_Manual.pdf) · [integrated heating guide](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Integrated_Heating_Instruction_Guide.pdf)


* Total cost: **$4,145.02** — $3,996.00 delivered plus the $149.02 DC-DC
* Usable capacity: **320 Ah**
* Cost Per Usable Ah: **$12.95**
* Load-dump protection: **F**
* Envelope fit: **F**
* Maturity: **A**
* Redundancy: **A**
* Price: **F**


#### Verdict – _Contested_

Cheaper to dismiss on paper than in fact — $972 more, delivered, against one certain benefit (redundancy) and one unverified one (heating). **Measure the compartment's winter low before treating that as settled.**


#### Pros

- **Heating**, which removes the +5 °C charge limit entirely. Against a compartment
that "rarely drops below 40 °F" — 4.4 °C — that is a thinner margin than it reads.
- **Four independent BMSs**, one per battery. Lose one and 240 usable Ah remain; the
bank degrades rather than stopping. For offshore that is a different failure mode, not
merely a smaller one.
- Simplest install on the board — no separate BMS to mount or wire.

#### Cons

- **No pre-disconnect signal**, so load-dump protection falls back to a permanent
lead-acid sink on the alternator bus — a one-time wiring decision, but a mitigation
rather than something the hardware handles.
- **No cell-level visibility** beyond basic, and no closed-loop path to the WS500.
- **It fills the compartment**, leaving nothing for growth.


#### Specifications

| | |
|---|---|
| Quantity | 4 |
| Unit price | $999.00 each · **shipping free**. ⚠️ **That is a sale price against a $1,149.00 list** — at list the four come to $4,596, or **$14.36 per usable Ah, a grade F** |
| Nominal capacity | 400 Ah |
| Each unit | 10.31 × 7.28 × 11.02 in · GC2 case · **mountable in any orientation** |
| **Space required** | **29.12 W × 10.31 D × 11.02 H** — four abreast |
| **Envelope fit** | **F** — **29.12 in against a measured 28.** Width is the one dimension no fabrication buys, so this is the only option the compartment rules out |
| BMS | **Internal to each battery — four independent** |
| **Load-dump protection** | **F** — no signal of any kind; entirely dependent on the lead-acid sink |
| Protection | Self-heating from ~35 °F internal · low-temp charge cutoff · no pre-disconnect signal |
| Cycles | 3,000–5,000 · 100 A continuous, 200 A surge for 30 s |
| **Maturity** | **A** — one of the earliest quality drop-in brands, US-assembled, strong support reputation, long warranty from a firm likely still to exist |
| **Redundancy** | **A** — 4 packs, 4 independent BMSs. Lose one and 240 usable Ah remain; the bank degrades rather than stopping |
| **Price** | **F** — **$12.95** per usable Ah with the DC-DC counted, past the $12.50 threshold. Battle Born ship free, so the battery half is delivered — and this is still the *sale* price |

#### Notes

- **Needs a DC-DC for the start battery**, ~$149 — see *Additional components*.
- **Four fit.** The bank in service is four GC2-format Lifelines at roughly 10.87 in
tall, so the envelope's 10 in figure is nominal and the wedge means real clearance
varies with depth. Width is the binding dimension.
- **Fewer than four is not worth doing.** Two gives 200 Ah nominal, ~160 usable — less
than the 220 usable in service today.
- **The larger [GC3 at 270 Ah](https://battlebornbatteries.com/products/270ah-12v-lifepo4-deep-cycle-gc3-battery?variant=52065055998233)
does not fit, and this is settled rather than open.** At **22.83 L × 7.09 W × 13.15 H
in** the best orientation lays it along the width, giving a comfortable 7.09 in of
height but **13.15 in of depth**, needing the floor rebuilt nearly to the opening.
Two is impossible in any orientation: side by side is 45.66 in against 28 in of width,
stacked is 14.18 in against the 8.7 in that remains at that depth. **And one is not
enough** — 270 Ah is
216 usable at the 80% convention used here, against the 220 usable in service today.
Even taking Battle Born's 100% usable claim at face value, 270 sits below the Victron
Smart's 320, with a single BMS dropping redundancy to F. It is better on ingress
(IP65 against the GC2's unrated) and cycles (3,000–5,000), and neither compensates.

---

### Battle Born BBGC3H — 270 Ah GC3

[270 Ah 12 V GC3 LiFePO4](https://battlebornbatteries.com/products/270ah-12v-lifepo4-deep-cycle-gc3-battery?variant=52065055998233)

Datasheets: [BBGC3 data sheet](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/BBGC3_Data_Sheet.pdf) · [BBGC3 manual](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/BBGC3_Manual.pdf)


* Total cost: **not obtained** — eliminated on fit before price matters
* Usable capacity: **216 Ah** at the 80% convention · 270 Ah at Battle Born's 100% claim
* Cost Per Usable Ah: **n/a**
* Load-dump protection: **F**
* Envelope fit: **F**
* Maturity: **A**
* Redundancy: **F**
* Price: **n/a**


#### Verdict – _Does not fit_

**Only one fits, and one is not enough.** The best orientation lays the 22.83 in along
the compartment width, and at 7.09 in tall it clears the ~8.7 in available on a floor
rebuilt to its **13.15 in of depth**. But two are impossible in any orientation, and a
single unit gives **216 usable Ah at the convention used here, against the 220 in
service today.** **Quantity closes this, not the envelope.**


#### Pros

- **IP65**, where the GC2 is unrated.
- **3,000–5,000 cycles**, against the GC2's rating.
- Heated, and from the same vendor as the GC2 — so maturity is unchanged.
- Fewer, larger boxes would mean less cabling and fewer connections, if it fitted.

#### Cons

- **Two do not fit** — 45.66 in of width against 28, which no fabrication changes.
- **One unit is a capacity downgrade** — 216 usable against 220 in service.
- **Single pack, single BMS** — redundancy collapses from the GC2 configuration's four
independent BMSs to one.
- Same missing pre-disconnect signal as the GC2.


#### Specifications

| | |
|---|---|
| Quantity | 1 — two do not fit in any orientation |
| Nominal capacity | 270 Ah |
| Each unit | **22.83 L × 7.09 W × 13.15 H in** · 80.8 lb |
| **Space required** | **22.83 W × 13.15 D × 7.09 H** in the best orientation |
| **Envelope fit** | **F — on quantity, not the box.** One fits: a floor rebuilt to 13.15 in leaves ~8.7 in of clear height against 7.09 in. But **two side by side are 45.66 in against 28**, and stacked they are 14.18 in against 8.7 — and one alone is a capacity downgrade |
| BMS | Internal · optional Dragonfly IntelLigence communication |
| **Load-dump protection** | **F** — no pre-disconnect signal, as with the GC2 |
| Protection | Heating activated at ~35 °F internal · **IP65** |
| **Maturity** | **A** — same vendor and track record as the GC2 |
| **Redundancy** | **F** — one pack, one BMS |
| Cycles | 3,000–5,000 |
| Charge | 135 A max · 0.5C recommended · 100 min absorption per 270 Ah |

#### Notes

- Recorded so the question does not return. **The GC2 at four units remains the only
Battle Born configuration worth costing.**
- **The compartment does allow one**, on a floor rebuilt to 13.15 in — but one is a
capacity downgrade, and two are 45.66 in wide against 28. **Quantity closes this, not
the envelope.**



## Decision logic

**Victron LFP Smart 200 Ah + Smart BMS 12/200 — $3,023.55 for 320 usable Ah.**

| | Total | Usable | Per usable Ah |
|---|---|---|---|
| **Epoch** | **$2,997** | **368 Ah** | **$8.15** |
| **Victron Smart** ⭐ | $3,023.55 | 320 Ah | $9.45 |
| **Victron NG** | $3,840–4,053 | 320 Ah | $12.00–12.67 |
| **SuperPack NG × 4** | $3,889 | 320 Ah | $12.15 |
| **Battle Born GC2** | $4,145 | 320 Ah | $12.95 |
| **Battle Born GC3** | not obtained | 216 Ah | n/a |

**It is not the cheapest and does not hold the most capacity.** The Epoch beats it on
both — but by **$26** once the Cerbo it cannot work without is counted, not the $425
the battery price alone suggests. **At 0.9% on a winter purchase that is inside price
drift, so cost does not separate these two at all.** What does is two things neither
price nor capacity captures.

**Load-dump protection, grade A — the only one on the board.** The Smart BMS's
dedicated Alternator/Starter Batt+ port limits current and enforces one-way flow, so
the alternator cannot be dropped. The Victron NG grades **B**, relying on a signal
arriving and a regulator responding; **the Epoch also grades B** — pre-disconnect
confirmed, but only over a GX-mediated CAN chain with documented sync-loss fallbacks,
and with no discrete output; Battle Born
grades **F** and depends entirely on the lead-acid sink. **It is the only option where
the failure mode is designed out rather than mitigated.**

**Fit with margin.** At 25.28 × 9.33 × 5.98 in it is **the only option that fits the
compartment as it stands** — 2.7 in of width and 4.0 in of height spare on the existing
shelf, with no floor work at all. Now that the compartment is measured, though, this is
a convenience rather than a discriminator: the Epoch and the SuperPack both fit on a
rebuilt floor, and only the Battle Born GC2 is ruled out, on width. **The case for this
option rests on load-dump protection, not on fit.**

**What each rival gives up to be cheaper or larger:**

- **Epoch** — 460 Ah in a single 97 lb box, so one failure takes the whole bank; and
  protection that runs through a mandatory GX rather than a wire. Counting that GX,
  it saves **$26**, not $425
- **Victron NG** — $816–1,029 more, or $666–879 at SmartShunt parity, and two or
  three modules to mount where one is needed
- **SuperPack NG** — $865 more, and **no pre-disconnect signal at all.** Everything
  else about it is attractive; that one omission is disqualifying
- **Battle Born** — $972 more, and no pre-disconnect signal

**Any of three could displace it on one unanswered question:**

| | Question | If it goes the other way |
|---|---|---|
| **Epoch** | ~~Does the BMS publish charge limits?~~ **✅ Answered 4 Aug — yes.** Remaining: does a Cerbo re-publish DVCC in the RV-C (the recreational-vehicle CAN standard) form the WS500 expects? | **Pre-disconnect is satisfied.** It stays second on hardware-vs-software protection and the mandatory GX, not on the criterion |
| **Battle Born** | How cold does the compartment get in winter? | Heating becomes necessary rather than optional |
| **Victron NG** | ~~What is the height profile at depth?~~ **✅ Measured 30 Aug — it fits on the existing shelf** with 1.1 in of width and 0.75 in of height to spare. Remaining: its depth is not recorded | **Its fit stops being a penalty** |

## Not yet priced

- **Lithionics** — the one brand plausibly offering heating *and* external BMS logic
  with signal outputs. Premium; request a quote against the envelope.
- **Discover** with Lynx II BMS — explicitly Zeus-compatible; worth a quote.
- **Mastervolt MLI Ultra**, **MG Energy**, **Relion LT** — see §12.9.
