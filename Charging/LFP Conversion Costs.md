Everything the conversion needs, not just the batteries. Built 30 July 2026.

Companion to [Battery Comparison](https://github.com/hishma/svpacificloon/wiki/Battery-Comparison)
and [LFP Options](https://github.com/hishma/svpacificloon/wiki/LFP-Options).

## TL;DR

| | Amount |
|---|---|
| **Hardware, as carted** *(bank, battery management system (BMS), WS500, MultiPlus, control, monitoring, fusing, start-battery DC-DC)* | **$5,220.49** |
| **With sales tax, collected in person** | **$5,739.25** |
| **Still unpriced** — cable, lugs, battery mounting | ❓ |
| **Spares** — offshore kit, a separate decision (§5b) | **$600–750** |
| **With spares** | **~$6,350–6,500** |

**Hardware only. Labour, American Boat and Yacht Council (ABYC) compliance and scheduling are out of scope here**, as
they are in [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) — they change the
cost and the calendar, not the choice of components. Everything below is quoted or $0.

---

**Legend:** 💲 real quote · ≈ estimate, needs quoting · ❓ scope not yet decided

> **Why this exists.** The battery comparison prices batteries and BMS only —
> about half the project. Two things make the rest unavoidable: **Route A replaces
> the MC-612 with a current-regulating alternator regulator**, and **inverter
> firmware Rev 1.8 means the MS2012 cannot be set to lithium iron phosphate (LFP) voltages**, so shore
> charging has to be solved too.

---

## 1. Battery and BMS

Real prices, Fisheries Supply, 30 July 2026. 400 Ah either way.

| | **Option B** | **Option C** |
|---|---|---|
| 2 × battery | 💲 $2,810.62 *(LFP Smart 200 Ah)* | 💲 $2,669.86 *(Lithium NG 200 Ah)* |
| BMS | 💲 $212.93 *(Smart BMS 12/200)* | 💲 $808.20 *(Lynx Smart BMS NG 500 A)* |
| Distribution | — *(see §3)* | 💲 $212.93–425.86 *(1–2 Lynx Distributor M10)* |
| **Subtotal** | **$3,023.55** | **$3,690.99 – $3,903.92** |

---

## 2. Alternator charging path

Route A — alternator direct to the lithium bank (§12.2, §12.5).

| Item | Cost | Notes |
|---|---|---|
| **Alternator regulator — Wakespeed WS500** | 💲 **$584.99** *(Fisheries)* | §12.5 recommends it on regulation capability and service life; the stated wariness of software dependence confirms it (DIP-switch fallback). Replaces the MC-612, which becomes surplus. ⚠️ **Harness must match field polarity — P-type or N-type** |
| Current shunt for the regulator | **$0** | **Shared with the BMV-712's shunt** — 500 A / 50 mV, the WS500's exact default. The WS500 ships without one and senses across it. *Verify the shared-shunt arrangement before committing* |
| Alternator + battery temperature sensors | **$0** | **Zeus includes both**; WS500 includes them in its harness |
| **DC-DC charger for the start battery** | 💲 **$301.46** *(Fisheries, `ORI121217050`)* | ⭐ **Victron Orion XS 12/12-50**, chosen 1 September 2026. ⚠️ **Needed after all.** The alternator path below is real, but it is **the only source that reaches the start battery**: solar and shore charge the lithium bank, and the BMS passes current one way. §3's design target is *"days at anchor, limited solar, less motoring"* — so the case that matters is the one the alternator does not cover. See [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) §5.2 |
| ~~Not needed on the alternator path~~ | | ✅ **Confirmed from the Smart BMS 12/200 datasheet, 2 August 2026.** Its port is labelled **Alternator/Starter Batt+**: the alternator and start battery share that node, so the start battery is charged directly by the alternator and is *protected from excessive discharge*. The BMS passes one-way current into the lithium bank, limited to **100 A with a 125 A fuse** — comfortably above the 80–95 A this alternator sustains |
| Alternator | **$0** | **Mahle AAK4855, 120 A** — new October 2025, retained |
| Belt | **$0** | 6PK serpentine upgrade already fitted |

> ⚠️ **Option B constraint:** the Smart BMS 12/200's alternator port is **100 A**.
> The Mahle is 120 A nameplate, ~80–95 A expected sustained — inside the limit but
> without much margin. **Option C has no such ceiling.**

---

## 3. Shore charging and AC — three routes

**Inverter software reads Rev 1.8**, below Level 1 on the MS2012 compatibility
table, so the `Custom` battery type is unavailable and 14.2 V / 13.5 V cannot be
set. **The MS2012 does not carry over.**

### The panel architecture, confirmed 31 July 2026

```
Shore → AC MASTER → bus ─┬─ OUTLETS (port, incl. GALLEY)  ← shore only
                         ├─ WATER HEATER                   ← shore only
                         ├─ SPARE                          ← shore only
                         └─ INVERTER CHARGER ─→ MS2012 AC IN
                                                     │
                                   MS2012 AC OUT ────┴─┬─ STARBOARD OUTLETS
                                                       └─ SPARE
```

**This matters more than any product choice.** The panel already isolates an
inverter-fed sub-section from the shore-fed bus, so **no transfer switch needs to
be built** — the function a combi would provide already exists in the panel
wiring. High-power circuits (galley, water heater) are shore-only by design.

**Actual AC requirement:** laptops and phones on the inverter side, roughly
**100–150 W**. Heat gun and shop vac are dock-side work and go on the port
outlets, which have full shore capacity. Two spare breakers are available.

---

### Route 3a — firmware upgrade ❓ *cheapest if available*

**Ask Sensata first.** If Rev 1.8 can be upgraded, `Custom` becomes available and
**this entire section disappears** — the MS2012 stays. Draft ready:
[Sensata Enquiry](https://github.com/hishma/svpacificloon/wiki/Sensata-Enquiry), phone **800-553-6418**.
Also ask whether an **ME-ARC** would unlock `Custom` independently.

### Route 3b — unbundle *(superseded — see 3c)*

> **Ruled out 31 July 2026 on a wiring requirement.** The existing AC outlets are
> to stay live off the battery, which means the inverter must be **hardwired** to
> the starboard sub-panel feed. **Every Victron Phoenix VE.Direct model from 250 to
> 1600 VA has a NEMA 5-15R receptacle output and no terminal option**, so it can
> only be pigtailed into fixed wiring — cord-and-plug feeding a permanent circuit,
> which is not how it should be done and is one accidental tug from dead outlets.
>
> Retained below because the sizing and idle figures remain useful reference, and
> because it becomes viable again if the requirement ever softens.

| Item | Cost | Notes |
|---|---|---|
| **Standalone charger, 30–50 A** | ≈ | 30 A refills 400 Ah from half in ~7 h, 50 A in ~4 h. Ample on a powered slip. Fed from the INVERTER CHARGER breaker or a spare — **shore-only bus, so no inverter→charger loop**. Candidates: Blue Smart ingress protection rating IP22, Phoenix Smart IP43, Skylla IP65 — *the ingress choice deserves the same thought it got for the batteries* |
| **Inverter — Victron Phoenix 12/1200 VE.Direct** | 💲 **under $300** | *Fisheries stock the 12/800 (`PIN121800500`) and 12/1200 only.* **Take the 1200** — both idle at 1 W in ECO, so the larger costs nothing in standby, and 1000 W means a **shop vac or small heat gun runs at anchor** as well as at the dock. **1 W ECO idle against the MS2012's 25 W.** See the wiring note below — the output is a receptacle, not terminals |
| VE.Direct Bluetooth Smart dongle | ≈ | **Bluetooth is optional on the Phoenix, not built in.** Needed to configure ECO thresholds and see what the inverter is doing. Small cost, worth having |
| Remote switch | ≈ | Optional, and useful — switch the inverter from the panel rather than reaching the unit |
| Transfer switch | **$0** | Not needed — the panel already isolates the sections |

### The Phoenix output is receptacle-only — resolved 31 July 2026

Datasheet `Datasheet-Inverter-VE.Direct-250VA-1600VA-EN.pdf` confirms: *"Standard
AC outlets — 120V: Nema 5-15R, GFCI."* Screw terminals are listed for the
**battery** connection only. **There is no hardwire AC output.** So the inverter
cannot simply be wired to the starboard sub-panel feed.

**Specifications, 12 V models:**

| | 12/800 | **12/1200** |
|---|---|---|
| Continuous 25 °C / 40 °C | 650 W / 560 W | **1000 W / 850 W** |
| Peak | 1500 W | 2200 W |
| Zero-load | 6.5 W | 10 W |
| **Zero-load in ECO** | **1 W** | **1 W** |
| Size | 4.1 × 9 × 12.8 in | 4.6 × 9.1 × 14.2 in |
| Protection | IP21 | IP21 |

> **Both idle at 1 W in ECO**, so the larger unit costs nothing in standby —
> **take the 12/1200.** Without ECO the 1200 would cost ~7 Ah/day more, so enable
> it. *ECO will not wake below a 15 W load: laptops fine, a lone phone charger
> possibly not.*

**Three ways to wire it:**

| | Approach | Verdict |
|---|---|---|
| **i** | **Pigtail** — moulded plug into the receptacle, other end hardwired to the starboard sub-panel feed | Keeps existing outlets on the inverter. Safe (pins only live when plugged in) but inelegant |
| **ii** ⭐ | **Standalone outlet.** Mount the Phoenix at the nav station and plug laptops straight in. **Rewire the starboard outlets onto the shore bus using one of the two spare breakers** | **Cheapest and cleanest.** No adapters, no extra boxes, nothing a surveyor would query. Uses a spare breaker already on the panel |
| **iii** | **Phoenix + Filax** automatic transfer switch — Victron's own accessory for these inverters, <20 ms switchover | Gives the starboard circuit **both** shore pass-through and inverter, replicating the MS2012. Another box and more money, but likely still well under a MultiPlus |

**Recommended: ii**, on the stated basis that any outlet is reachable on a boat
this size.

**Why this is the preferred shape:** two small boxes that can live in separate
spaces, against one large one that must fit where the MS2012 is. It frees the
MS2012's **13.75 × 12.65 × 8.0 in** footprint for the charger, the inverter and a
BMS.

*Rewiring note:* the starboard outlets currently depend on the INVERTER CHARGER
breaker being on. Afterwards they'd be fed straight from the inverter and depend
on **the inverter** being on instead. That breaker then serves only the charger.

*Accepted trade-off:* the starboard outlets lose shore pass-through, so they're
capped at inverter capacity even at the dock. Fine here — heavy tools go on the
port outlets, and on a boat this size any outlet is reachable.

### Route 3c — combi: **Victron MultiPlus 12/1200/50-16** ⭐ *recommended*

**Victron SKU `PMP122120100`** — MultiPlus 12/1200/50-16, 120 V, VE.Bus.
*12 V · 1200 VA · 50 A charger · 16 A transfer.*

**Pricing at Fisheries Supply, 31 July 2026:**

| Model | SKU | Price | Stock |
|---|---|---|---|
| MultiPlus 12/500/20 | `PMP121500100` | $282.09 *(list $363.00)* | Special order |
| **MultiPlus 12/1200/50-16** ⭐ | **`PMP122120100`** | 💲 **$445.29** *(list $573.00)* | **1 in stock, ships immediately** |

**Take the 1200.** $163 more buys **2.3× the inverter and 2.5× the charger** — and
the charger is the function that matters here.

**Why the 500 VA doesn't work:**

| | 12/500/20 | 12/1200/50 |
|---|---|---|
| Inverter | 430 W @ 25 °C | 1000 W |
| **Charger** | **20 A** | **50 A** |
| 400 Ah LFP from 50% | ~10 h | ~4 h |
| 440 Ah absorbent glass mat (AGM) from 50% | 11+ h of bulk alone | ~4–5 h |

430 W would cover the laptops, but **20 A is below the 30–50 A target** and would
make a full AGM charge an all-day affair — on a bank whose central problem is
never being charged fully.

### Why this is worth buying ahead of the battery decision

At $445 the MultiPlus is a **no-regret purchase across every future**, and it
absorbs several other line items:

| Replaces or obviates | Why |
|---|---|
| **MS2012** | Rev 1.8 — cannot reach LFP voltages |
| **ME-ARC + ME-BMK** | Similar or greater cost, less capability |
| **Route 3b** | A standalone 50 A charger alone approaches this price |
| **The Sensata enquiry** | Moot if the MS2012 is leaving |

It serves **AGM now and lithium later** — configurable voltages either way, a
documented cable pairing with the Smart BMS 12/200 (Option B), and Distributed Voltage and Current Control (DVCC) over
VE.Bus with a GX (Option C).

**It also fixes the shore side while the AGM bank is still in service**, which is
the "protect the next bank" argument in §6 — except it protects this one too.

### Remote and configuration — the ME-RC does not carry over

The ME-RC is Magnum-specific. A MultiPlus needs its own control and configuration.
*The unit has an on/off/charger-only switch and DIP switches on the case, so it can
run bare — but only if it is reachable, and DIP switches cannot set charge
voltages.*

| Option | What it gives | Cost |
|---|---|---|
| **MK3-USB interface** | VEConfigure on a computer — charge voltages, absorption time, everything | ≈ **Effectively mandatory.** One-time tool; a dealer may configure it instead |
| **VE.Bus Smart dongle** | Bluetooth monitoring and control from a phone | ≈ Cheapest day-to-day visibility, no panel |
| **Digital Multi Control panel** | Physical on/off/charger-only switch, **shore current limit dial**, status LEDs | ≈ **The closest equivalent to the ME-RC** |
| **GX device** (Cerbo / Ekrano) | Everything below | ≈ $400–500 |

⬜ **The panel cutout will not match.** The ME-RC's is 4⅞ × 2⅞ in. Expect an
adapter plate, a blank, or a new location.

> **Route 3d avoids all of this** — the MS2012 and ME-RC both stay, so there is no
> remote to buy and no panel hole to resolve. Add the remote cost to 3c when
> comparing.

### What a GX device would actually do here

Worth considering separately, because it serves the boat regardless of which
battery is chosen:

- **Both MPPTs on one screen** via VE.Direct — PV power, yield, charge state,
  history. Today that is Bluetooth only, one controller at a time, standing aboard
- **MultiPlus status** over VE.Bus
- **VRM portal** — the whole system remotely from home, with alarms by email or push
- **NMEA 2000 output** — puts solar, battery and charger data onto the **existing
  N2K displays**. On this boat that is probably its most useful function

**But DVCC is Option C only.** Victron's BMS table lists *"Control via GX device
(DVCC): No"* for the **Smart BMS 12/200** — it controls via ATC/ATD contacts, not
controller area network (CAN). The **Lynx Smart BMS NG** is *"Yes"*.

> *Correction to an earlier note in this sheet, which said a GX "lands on both
> options equally."* It does for **monitoring**. It does **not** for **control** —
> DVCC is a C-only capability. If a GX is bought specifically for BMS integration
> it is a **C cost** and widens the B-vs-C gap. If it is bought for solar, VRM and
> N2K — which is defensible on its own merits — it stays neutral.

### Tail current — checked 31 July 2026: **the MultiPlus does not do it**

Victron's Blue Smart chargers and the MPPTs support tail-current termination. **The
MultiPlus does not** — it lacks an accurate internal DC current measurement,
back-calculating DC from AC and efficiency instead. It uses **fixed absorption
time**.

**What that costs:**

- **For AGM — little.** The MultiPlus lets you **set absorption time directly**,
  which is precisely what §6.1 wanted. Set 3–4 hours and get 3–4 hours, instead of
  declaring a fictitious 1000 Ah bank to coax 180 minutes from a lookup table.
  Tail current would be more elegant; a correct fixed duration is the standard
  approach and what Lifeline's guidance assumes.
- **For LFP — nothing.** Lithium wants absorption capped at minutes, not terminated
  on taper.

⚠️ **Use fixed absorption, not Victron's adaptive setting.** §6.3 raises this for
the MPPTs and it applies equally here: adaptive derives duration from battery
voltage at the start of charging and can collapse to about an hour — the exact
failure that killed this bank, arriving by a third route.

> **Consequence for §1:** the finding that *no source on this boat terminates on
> acceptance current* **survives this purchase.** The MPPTs remain the only source
> using the correct criterion, which makes finishing the solar install slightly
> more valuable than it appeared.

**It can be hardwired**, which is what settles it: `AC connection: G-ST18i
connector` — a pluggable wiring connector you terminate your own cable into, not
an appliance socket. Proper permanent installation to the existing outlets.

| Specification | 12/1200/50 |
|---|---|
| Inverter | 1200 VA · **1000 W** at 25 °C, 900 W at 40 °C · 2400 W peak |
| **Charger** | **50 A house** + **1 A starter battery** |
| Charge voltages | 14.4 abs / 13.8 float / 13.2 storage — **all configurable → solves Rev 1.8** |
| Transfer switch | 16 A |
| Zero-load | 13 W · **4 W in search mode** |
| Battery temp sensor | Yes |
| Programmable relay | Yes |
| Size | **15.98 × 9.84 × 3.94 in**, 18.1 lb |
| Protection | IP21 |

**One box replaces the charger and the inverter** at exactly the sizes needed —
1000 W matches the Phoenix 12/1200, and 50 A is the top of the 30–50 A target.

**Dimensions against the MS2012:**

| | MS2012 | MultiPlus | Change |
|---|---|---|---|
| Height | 13.75 in | 15.98 in | +2.23 in |
| Width | 12.65 in | 9.84 in | −2.81 in |
| **Depth** | **8.0 in** | **3.94 in** | **−4.06 in** |
| Volume | 1,392 in³ | 620 in³ | **−55%** |
| Weight | 42 lb | 18.1 lb | −24 lb |

> **The extra height is judged acceptable; the halved depth is a real gain** —
> §12.2 notes that in a locker "flatter often beats smaller… depth is usually the
> binding dimension." A unit protruding half as far may suit positions the MS2012
> never could.
>
> ⬜ **Still to measure:** vertical clearance at the intended location. Needs
> ~16 in of run against the MS2012's 13.75 in.

**Three notes:**

- **The 16 A transfer switch is not a constraint here.** It carries only the
  starboard sub-section — 1920 W on that circuit. The galley and water heater stay
  upstream on the shore bus, unaffected. It would only matter if the whole panel
  ran through it, which it does not
- **The 1 A starter-battery output is a maintainer, not a charger** — useful on
  shore power only. Underway the start battery is charged **directly by the
  alternator** through the Smart BMS's Alternator/Starter Batt+ port, so no DC-DC is
  required
- **Idle is 4 W in search mode against the Phoenix's 1 W in ECO** — about 6 Ah/day
  more. Real but minor, and it buys a hardwired install, a 50 A charger in the same
  box, shore pass-through, PowerAssist and a temperature sensor

---

### Route 3d — keep the MS2012 as an inverter, add a proper charger

*Added 31 July 2026, once tail current turned out to be a differentiator.*

The ME-RC's `SETUP: 05 Charge Rate` can be set to **0%** — described in the manual
as *"available to help minimize charging while continuing to allow pass-thru
power."* The only override is below 7 V, so effectively never. **The MS2012 then
becomes a pure inverter and transfer switch**, and a standalone Victron charger
does the charging properly.

| Item | Cost | Notes |
|---|---|---|
| **Standalone Victron charger** | ≈ | **Blue Smart IP22 12/30** (IP22 tops out at 30 A for 12 V), or **Phoenix Smart IP43 12/50** / Skylla for more. 30 A gives ~7 h on 400 Ah from half — fine on a powered slip |
| MS2012 | **$0** | Retained, charger disabled at 0% |
| Rewiring | **$0** | **None** — outlets and pass-through unchanged |

**What it uniquely buys: tail-current termination.** Victron's standalone chargers
support it via VictronConnect (typically ~0.05 C); **the MultiPlus does not.** This
is the only route that puts the §1 criterion on shore power.

**What it costs:** the MS2012 stays — 2009-era hardware, 25 W idle when inverting,
8 in of depth — and the charger needs siting alongside it.

### Choosing between 3c and 3d

| | 3c — MultiPlus, $445.29 | 3d — charger + keep MS2012 |
|---|---|---|
| Tail current | ❌ | ✅ |
| LFP voltages | ✅ | ✅ |
| Idle | 4 W search | MS2012's 25 W — switch off |
| Rewiring | Some | **None** |
| Space | Frees 4 in depth | MS2012 stays **plus** a charger |
| Hardware age | New | 2009 inverter retained |

> **The deciding question: how long on lead-acid?**
>
> **Tail current matters for AGM and is irrelevant for LFP** — lithium wants
> absorption capped at minutes, not terminated on taper.
>
> - **AGM for another two or three seasons** → **3d**. It is the only route that
>   puts a correct termination criterion on shore power, which is the §1 failure
> - **Lithium reasonably soon** → **3c**. Newer, a fifth of the idle draw, one box,
>   less depth, and the tail-current advantage evaporates
>
> **Hold this open until Friday's tail-current reading.** If string A proves
> recoverable, 3d earns its keep. If the bank is finished, buy the MultiPlus.

---

## 4. Installation materials

| Item | Cost | B | C |
|---|---|---|---|
| **Class T fuse and holder** | ≈ | ✅ | ✅ |
| Battery interconnects, main cable, lugs, heat shrink | ≈ | ✅ | ✅ |
| **Positive and negative bus bars / fused distribution** | ≈ | ✅ needed separately | **included in the Lynx Distributors** |
| **Main system contactor / switch** | ≈ | ✅ may need re-rating | **built into the Lynx BMS** |
| **Pre-charge** arrangement for the inverter | ≈ | ✅ | **built into the Lynx BMS** |
| Mounting, ABYC restraint, possibly a platform | ≈ | ✅ | ✅ |
| Removal and recycling of 4 × ~66 lb AGMs | ≈ | ✅ | ✅ |

> **This is where C's premium narrows.** Three of the items Option B buys
> separately — fused distribution, a main contactor, and pre-charge — come built
> into the Lynx. The headline $667–880 gap overstates the real difference. **Price
> B's bus bars, fusing and contactor before treating that gap as settled.**

---

## 5. Optional and situational

| Item | Cost | Notes |
|---|---|---|
| **GX device** (Cerbo GX) | ≈ $400–500 | **Monitoring value is neutral between B and C** — both MPPTs, the MultiPlus, VRM remote access, and NMEA 2000 output onto the existing displays. **Control value is C-only:** DVCC works with the Lynx Smart BMS NG but *not* with the Smart BMS 12/200, which uses ATC/ATD contacts rather than CAN. See §3 |
| **Victron BMV-712** | 💲 **$148.22** *(Fisheries)* | Shunt **and** display head in one. Retires the Xantrex **and** the Ample Power monitor (aux input carries start-battery voltage), feeds the MPPTs over VE.Smart, and **provides the shunt the WS500 senses across**. See [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) §5.8 |

---

## 5a. Bill of materials

*The conversion hardware, beyond the solar install, which is done. Assumes
**Option B** (LFP Smart + Smart BMS 12/200) and **route 3c** (MultiPlus). The WS500
and the BMV-712 are in the same order but priced in §2 and §5.8 — the carted total
below reconciles them.*

**Legend:** 💲 real quote · ≈ budget estimate, unverified · ❓ needs quoting

### A. Battery and BMS

| Item | Qty | Price |
|---|---|---|
| Victron LFP Smart 12.8 V 200 Ah | 2 | 💲 $2,810.62 |
| Victron Smart BMS 12/200 | 1 | 💲 $212.93 |
| **Subtotal** | | **$3,023.55** |

### B. Inverter / charger and control

*Fisheries pricing, 31 July 2026, account discount applied.*

| Item | Part | Price |
|---|---|---|
| MultiPlus 12/1200/50-16 | `PMP122120100` | 💲 **$445.29** |
| Digital Multi Control 200/200A GX | `DMC000200010R` | 💲 **$120.48** |
| Cerbo GX MK2 | `BPP900450110` | 💲 **$249.45** |
| MK3-USB-C interface | `ASS030140030` | 💲 **$61.03** |
| ~~GX Touch 50 display~~ | `BPP900455050` | ~~$201.27~~ — **probably unnecessary** |
| ~~Battery temperature sensor~~ | | **Not wanted** — LFP needs compensation *off*, and the BMS handles over-temperature |
| **Subtotal** | | **$876.25** |

> **Why both the DMC and the Cerbo, and no GX Touch.** The DMC gives a **physical
> switch and shore-current dial** — the thing you can hit without a phone, which
> the stated wariness of software dependence calls for. The Cerbo adds solar
> monitoring, VRM and **N2K output onto displays you already read** — which is why
> the $201 GX Touch is redundant. Together **$369.93**, against $450.72 for
> Cerbo + Touch with no physical switch.
>
> ⚠️ **Check the daisy-chain.** The MultiPlus has **one** VE.Bus RJ45 port. The DMC
> normally has two sockets so it can pass through to the Cerbo — confirm, or a
> VE.Bus splitter is needed.
>
> **MK3-USB is worth keeping even with a Cerbo** — direct local configuration
> rather than depending on VRM and a network.

### C. BMS and battery accessories

| Item | Part | Price |
|---|---|---|
| M8 circular 3-pole cable, 2 m, pack of 2 | `ASS030560200` | 💲 **$45.97** |
| VE.Direct cable, 5 m × 2 | `ASS030530250` | 💲 **$41.22** |
| RJ45 UTP network cable, 5 m | `ASS030065001` | 💲 **$15.67** |
| **Smart BMS → MultiPlus** remote on/off cable | `ASS070200100` | 💲 **$15.85** — ⚠️ **special order**, not stock |
| **Subtotal** | | **$118.71** |

*Cable lengths chosen long deliberately — the MultiPlus location is unsettled, and
VE.Direct connectors cannot be extended.*

> **The remote on/off cable is a catalogue part**, listed as the *Smart BMS CL 12-100
> to MultiPlus cable* and covered by the Smart BMS 12/200 manual. It carries the
> **ATC** and **ATD** outputs into the MultiPlus remote connector. On a
> **500 VA–1200 VA MultiPlus, which is ours**, the black wire lands on **ON** and the
> red on **(+)**.
>
> ⚠️ **Both signals must be high for the MultiPlus to run**, so wired this way a
> charge fault stops the inverter as well. Victron's **two-signal BMS support
> assistant** reads the two separately and disables charging and inverting
> independently — worth loading, and it is configured with VEConfigure, so it needs
> the MK3-USB-C or a Cerbo with a working internet connection.

### D. DC installation materials

| Item | Part | Price |
|---|---|---|
| Class T fuse block, 225–400 A, sealed with cover | `EGI 3912` | 💲 **$47.17** |
| Class T fuse, **300 A** | `B/S 5119` | 💲 **$83.26** |
| Battery cable, lugs, heat shrink | | ❓ *Depends on final runs* |
| Positive and negative bus bars | | ❓ **May reuse existing** — there is a negative bus bar above the shunt and the EGIS 6100-004 positive bus on the ANL stud |
| Battery mounting and ABYC restraint | | ❓ *2 × ~44 lb, side-mounted* |
| **Subtotal so far** | | **$130.43 + unknown** |

> **On the 300 A sizing.** The Smart BMS 12/200 caps the system at 200 A, and the
> MultiPlus peaks near 208 A on a 2400 W surge — so 250 A sits uncomfortably close
> and 300 A gives headroom. ⚠️ **Fuse and cable are sized together**: 300 A needs
> 2/0 AWG minimum, more if the run is long or hot. **Have the installer confirm
> against the final cable and a full load list** — a windlass on this bus would
> change the arithmetic. ⚠️ **It is on the bus** — confirmed at the engine-bay stud,
> 31 August 2026, with its own breaker. **And it lands harder on the BMS's 200 A
> ceiling than on this fuse.** See
> [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) §5.
>
> **Class T specifically**, not ANL or MRBF — lithium can deliver enormous fault
> current, and Class T's ~20,000 A interrupt rating is the reason it is specified.

### E. Removal and disposal

| Item | Price |
|---|---|
| Recycling 4 × ~66 lb AGMs | ✅ **$0 — Fisheries accept the old batteries free with the purchase of new ones.** Section closed |
| MS2012, ME-RC, Duo Charge, Xantrex, Ample Power monitor | **Possible resale value** — the MS2012 works and the Duo Charge is current stock |

> ✅ **Collected in person, not shipped.** One trip — collect the new, drop the old.
> It also avoids **$120.11 of shipping, almost all of it the hazardous-materials fee
> on the lithium batteries**, which is worth more than the disposal credit a scrap
> yard would pay.
>
> **The remaining cost is handling.** Four batteries at ~66 lb each, up a
> companionway and down a dock. Plan a hand truck and a second pair of hands.
>
> *Weight note: 4 × AGM at ~264 lb out, 2 × LFP at ~88 lb in — **roughly 175 lb
> permanently removed**, most of it low in the boat.*
>
> **Across the whole conversion it is about 195 lb:** −175.8 lb of batteries,
> −23.9 lb swapping the MS2012 for the MultiPlus (§3), and +4.4 lb for the Smart BMS
> 12/200. ⚠️ *The AGM figure rests on ~66 lb per GPL-4CT, which is the commonly
> quoted weight but is not in any document held here — Lifeline publish per-model
> specifications separately. The Victron weights are from their datasheets.*

---

### Running total

| Section | | Amount |
|---|---|---|
| **A** | Battery and BMS | **$3,023.55** |
| **A2** | **Orion XS 12/12-50** — §2 | **$301.46** |
| **B** | Inverter/charger and control | **$876.25** |
| **C** | Accessories | **$118.71** |
| **D** | Class T fuse and block | **$130.43** |
| **E** | Disposal | **$0** |
| | **Hardware priced** | **$4,450.40** |

**Still unpriced:**

| | Estimate |
|---|---|
| Battery cable, lugs, heat shrink | ❓ |
| Bus bars — **may reuse existing** | ❓ |
| Battery mounting and restraint | ❓ |

**So this section lands at $4,450.40 priced**, plus cable, lugs and mounting.

**As carted at Fisheries, 1 September 2026:** $5,220.49 of hardware — this section plus
the WS500, the BMV-712 and a `WSTHREEMTHERM` temperature sensor — **$5,739.25 with sales
tax, collected.** ⚠️ **One temperature sensor is carted**, and the WS500 senses both
alternator and battery; confirm what ships in the box before assuming one is enough.

## 5b. Spares

For offshore and remote cruising, where a failure means improvising a long way from
a chandlery.

| Item | Cost | Why |
|---|---|---|
| **MC-612 + harness — retained, not sold** | **$0** | ⭐ **The cleverest spare on the list.** An external regulator has no internal fallback: if the WS500 fails, there is *no* alternator charging. The MC-612 is proven, already wired for this alternator, and §12.2 established it can reach LFP voltages (`Bu` 14.1–14.8, `Au` 13.5–14.8, `Fu` 13.0–13.8). Not ideal for lithium, but it gets you home |
| **Spare Smart BMS 12/200** | 💲 **$212.93** | **The single point of failure in Route A.** Current passes through it — if it fails the house bank is offline, not degraded. Cheap insurance against the one component whose loss stops everything |
| 6PK serpentine belts × 2–3 | ≈ $50–100 | Consumable, essential, no substitute available offshore |
| Fuse set — spare 300 A Class T, ANLs, ATCs, MRBFs | ≈ $150–200 | Including a spare `B/S 5119` at $83.26 |
| Spare temperature sensors for the WS500 | 💲 **$36.88** each — `WSTHREEMTHERM`, 3 m | Alternator and battery |
| Cable, lugs, heat shrink, assorted terminals | ≈ $100 | |
| Spare VE.Direct and RJ45 cables | ≈ $40 | Proprietary connectors, not improvised |
| **Total** | **~$600–750** | |

**Deliberately not carried:** a spare alternator — bulky, expensive, and the Mahle
AAK4855 is a common Beta/Iskra unit. A spare BMV-712 — losing monitoring is
inconvenient, not disabling.

---

### Whole project

**Hardware only.** Labour, ABYC compliance and scheduling are tracked separately.

| | Low | High |
|---|---|---|
| **Hardware, carted** | $5,220.49 | $5,220.49 |
| Cable, lugs, battery mounting | ❓ | ❓ |
| **Sales tax** | $518.76 | $518.76 |
| **Collected in person** | **$5,739.25** | **$5,739.25** |
| **Spares** — offshore kit, a separate decision (§5b) | $600 | $750 |
| **With spares** | **~$6,350** | **~$6,500** |

*The like-for-like comparison against AGM, both chemistries on this same basis, is
in [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy#2-replacing-the-bank-costed-over-ten-years) §2.*

**What to chase next:**

1. **Cable, lugs and mounting** — needs the install design
2. **The BMS → MultiPlus link** — settle at design time; it may be two wires

---

## 6. Already bought or retained — $0

| Item | Status |
|---|---|
| Mahle AAK4855 alternator, 120 A | New Oct 2025 |
| 6PK serpentine belt upgrade | Fitted |
| Victron SmartSolar maximum power point tracking (MPPT) 75/10 × 2 | On hand |
| SunPower 50 W + 95 W panels | On hand |
| Victron Smart Battery Sense × 2 | On hand |
| Scanstrut DS-HD6 gland × 2 | On hand |
| ProMariner ProSafe One | Installed |
| Lifeline GPL-27 start battery | Retained — needs its own charge path, §2 |

---

## Summary

| | **Option B** | **Option C** |
|---|---|---|
| Battery + BMS + distribution | **$3,023.55** | **$3,690.99 – $3,903.92** |
| Alternator path | ≈ | ≈ |
| Shore charging + AC — **route 3b** | ≈ | ≈ |
| Installation materials | ≈ *(more items)* | ≈ *(fewer — Lynx bundles three)* |
| Optional | ≈ $150 SmartShunt | — |

**§3 comes down to 3c vs 3d, and Friday's reading decides it.** Unbundling (3b) is
out — every Phoenix VE.Direct model has a NEMA receptacle and no terminal option,
and the existing outlets are to stay live off the battery.

- **3c — MultiPlus 12/1200/50-16, $445.29.** One box, new, a fifth of the idle
  draw, half the depth. **No tail current.**
- **3d — standalone charger, MS2012 kept as inverter at 0% charge rate.** **Tail
  current ✅**, no rewiring at all, but 2009-era hardware stays.

**Tail current matters for AGM and not at all for LFP**, so the choice follows the
bank's fate — which is what Friday's tail-current reading tells you.

### Timing — buy in autumn, not now

**The `Batt AmpHrs` change on 30 July already fixed the charging for a split
bank.** §6.1 asks for 2–3 h of absorption on 220 Ah; the new setting gives 180
minutes. Voltage was already correct at 14.42 V, and 80 A into 220 Ah is
comfortably within Lifeline's acceptance.

> **On string A alone there is no charging deficiency left to fix this season.**
> The setting change that was a partial fix at 440 Ah is a complete one at 220.

⚠️ **That assumes the ME-RC honours the lookup table on Rev 1.8 — and it has
already deviated once.** `Batt AmpHrs` stopped at **1000** where the manual
documents 2500. So the 180-minute figure is the manual's claim about a firmware
revision that reaches no compatibility tier.

**Friday's 3-hour check tests it directly:** still `Absorb Charging` at T+3 h means
180 minutes took effect; already in `Float` means it didn't and absorption still
ends near 90 minutes. If the latter, the case for waiting weakens considerably —
there would be a real charging deficiency left, and 3d's tail current would start
earning its keep this season rather than next.

So the case for buying now — "fix the charging" — has gone. What waiting buys:

- **Friday's tail-current reading and the weekend consumption log** both land
  first, and both bear on 3c vs 3d
- The **height profile** is still unmeasured, and it gates the battery choice,
  which gates this one
- **The Sensata answer** could remove the section entirely
- **One winter install instead of two jobs**, and no mid-season downtime
- Money stays available for the batteries, which are four times the cost

*The "1 in stock" and 22%-off pricing are not reasons to hurry — Victron pricing
is stable and a special order in autumn costs only lead time.*

**Do now:** the Sensata call. It is free and it is the only input that could change
the shape of the whole section.

✅ **Space assessed 1 August: reasonably confident it fits.** Not a precise
measurement, but a considered look — the shelf in front is removable and trimmable,
ventilation can be added, the mounting surface is continuous fiberglass, and the
cable routing suits bottom entry better than the current inverted mount. See
[DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) §5.6.
⬜ **Either way:** ask Sensata about Rev 1.8 first — route 3a may remove the
section entirely.

**Only the first row is quoted.** Expect the full conversion to land well above the
battery figure once a regulator, a shore-charging solution, fusing, cabling and
mounting are counted — but that is a magnitude, not an estimate, and this sheet
exists to replace it with real numbers.

### To quote next, roughly in order of size

1. **Alternator regulator** — WS500 vs Zeus (§12.5 recommends WS500). Now the
   largest single unknown, since §3 shrank
2. **Shore charging, route 3c** — **MultiPlus 12/1200/50**. *Ask Sensata about
   Rev 1.8 first; route 3a may remove the line entirely*
3. **Option B's bus bars, fusing and contactor** — the numbers that decide how
   real the B-vs-C gap actually is
4. Class T fuse, cabling, mounting materials
6. *Optional:* MultiPlus quote for route 3c, if pass-through on the starboard
   outlets is worth preserving after all

### Still gating the whole decision

**The compartment height profile** — clear height at 8, 10, 12 and 14 in of depth.
Unmeasured, and it is the last of the three original blockers with no plan against
it. It also now bears on B vs C, since C needs space for two or three modules
where B needs one.
