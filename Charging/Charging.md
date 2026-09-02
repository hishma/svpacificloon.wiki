Index for the charging section. **The detail lives in the documents below; this page
says which one owns what.**

---

## Where things stand

**The bank failed, and the cause is understood.** No charge source aboard terminates on
acceptance current, and the Magnum skips absorption entirely above 12.8 V — so the bank
never had a reliable path to a complete charge. String B is out of the boat; string A
runs the rest of the season on **220 Ah**. The full diagnosis, and the boat as it is
now, is [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging).

**The replacement is decided but not bought.** 2 × Victron LFP Smart 200 Ah behind a
Smart BMS 12/200, with a WS500, a MultiPlus, a BMV-712 and an Orion XS for the start
battery — **$5,220 carted, $5,739 collected with tax.** The reasoning and the path are
[DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy);
the plain list is
[Future State Components](https://github.com/hishma/svpacificloon/wiki/Future-State-Components).

> ⭐ **What is still open is on one page.**
> [Open Questions](https://github.com/hishma/svpacificloon/wiki/Open-Questions) ranks
> everything outstanding by which of two goals it serves — keeping string A healthy
> through the season, and planning the conversion accurately. **Start there.**

---

## The documents

| | |
|---|---|
| [Executive Summary](https://github.com/hishma/svpacificloon/wiki/Executive-Summary) | ⭐ **Non-technical, one page, shareable.** What went wrong, what has been done, what is planned, and what is still open. Written for someone who does not want the detail |

**Now — the boat as it is**

| | |
|---|---|
| [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) | ⭐ **Authoritative for the current state.** Device inventory, the DC topology, every measurement, the settings corrections and what each one bought |
| [Documentation Status](https://github.com/hishma/svpacificloon/wiki/Documentation-Status) | Which components have manuals and specs, which do not, and what is still unidentified aboard |

**Future — the conversion**

| | |
|---|---|
| [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) | ⭐ **Start here for the plan.** Component by component, what happens on each path, the design rules, and what happens when |
| [Future State Components](https://github.com/hishma/svpacificloon/wiki/Future-State-Components) | ⭐ **The single list** — every component the lithium system needs, what is already aboard, and what carries over. **The one to take shopping**; the reasoning is elsewhere |
| [LFP Conversion Costs](https://github.com/hishma/svpacificloon/wiki/LFP-Conversion-Costs) | The **whole** conversion priced — regulator, shore charging, fusing, mounting — not just the batteries |
| [Component Dimensions](https://github.com/hishma/svpacificloon/wiki/Component-Dimensions) | Every component's physical size in inches, with mounting centres and cut-outs. **For working out where things go before buying** |
| [Battery Comparison](https://github.com/hishma/svpacificloon/wiki/Battery-Comparison) | The options priced and graded side by side. **The basis for the choice, kept live until the batteries are bought** |
| [LFP Options](https://github.com/hishma/svpacificloon/wiki/LFP-Options) | The detailed reasoning behind the lithium decisions — architectures considered, criteria applied. Reference, not a plan |
| [Sensata Enquiry](https://github.com/hishma/svpacificloon/wiki/Sensata-Enquiry) | Whether inverter firmware Rev 1.8 can be upgraded. ⬜ **Not yet sent — worth about $876** |

**At the boat**

| | |
|---|---|
| [Bank Recovery Field Card](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Field-Card) | The outstanding work in the order it happens, written to be read on a phone |
| [MC612 Programming Procedure](https://github.com/hishma/svpacificloon/wiki/MC612-Programming-Procedure) | Reprogramming the Balmar MC-612, plus its terminal map. Live until the WS500 replaces it |

**History**

| | |
|---|---|
| [Charging Archive](https://github.com/hishma/svpacificloon/wiki/Charging-Archive) | The work that produced the current understanding — the measurement log, the recovery procedure that split the bank, and two manufacturer enquiries. **Nothing there describes the boat as it is now** |

---

## What things are called

**The same words are used on every page.** Several parts of this system are easy to
confuse with each other, so each has one name and only that name is used.

| Name | What it is |
|---|---|
| **ANL load stud** | Forward, by the battery. The far side of the ANL 200 A fuse. Carries the run aft, the Magnum charger cable, and the six-way fuse block's feed |
| **Engine-bay stud** | Aft. Carries the alternator, the windlass, and the bilge pump feed |
| **Six-way fuse block** | The glass-fuse block that feeds the Xantrex, the MC-612 and the Duo Charge |
| **Balmar board** | The board the six-way fuse block, the MC-612 and the Duo Charge are mounted on |
| **DC Parallel Panel** | The Blue Sea switch panel — House, Engine, and the key-operated Emergency Cross Connect |
| **AC panel** · **DC panel** | The boat's two distribution panels, by their own labels |
| **Charging schematic** | `pacific-loon-charging-schematic.svg` — the system as it is now |
| **LFP schematic** | `pacific-loon-charging-schematic-future.svg` — the proposed lithium system |
| **Detail A** · **Detail B** | The galvanic isolator; the six-way fuse block with the two Balmar units |

> **Two studs, not one.** A 2/0 cable joins them, so electrically they are a single
> point and the schematics draw them as one. **Physically they are metres apart**, and
> which one a thing lands on is often the answer to a question — so they are always
> named separately in the text.

---

**Diagrams.** Two states — **now**, the system as installed, and **future**, the
proposed lithium conversion — each drawn twice: as a **circuit** in conventional
symbols, and as a **block diagram** with part numbers and cable IDs. The block form is
the readable one; the circuit is the electrical truth. Unlike the four Instruments
network diagrams, none of these is known-stale.

**Now — the system as installed**

| | |
|---|---|
| [`pacific-loon-charging-schematic.svg`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/pacific-loon-charging-schematic.svg) | **Circuit.** Three sources onto one positive stud, the DC Parallel Panel, a shunt per battery. **The bank is drawn at 440 Ah** — what is installed, and what everything is sized for; the 30 August split to one string is a footnote on the drawing. In [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §3 |
| [`pacific-loon-charging-positive.svg`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/pacific-loon-charging-positive.svg) | **Block, positive.** Sources onto the stud, the six-way fuse block and everything it feeds, and the Duo Charge as the start battery's only path |
| [`pacific-loon-charging-negative.svg`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/pacific-loon-charging-negative.svg) | **Block, negative.** 2/0 through the shunt to the negative bus, and the separate start-battery return to engine ground |
| [`pacific-loon-detail-a-galvanic-isolator.svg`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/pacific-loon-detail-a-galvanic-isolator.svg) | **Detail A** — the isolator's internal topology. §3. Retained unchanged at the conversion, so it serves both states |
| [`pacific-loon-detail-b-fuse-block.svg`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/pacific-loon-detail-b-fuse-block.svg) | **Detail B** — the six-way block and the two Balmar units it feeds, with the MC-612's terminals as found. §5.5. No future counterpart: the block empties at the conversion |

**Future — ⚠️ proposed, not installed**

| | |
|---|---|
| [`pacific-loon-charging-schematic-future.svg`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/pacific-loon-charging-schematic-future.svg) | **Circuit.** 2 × LFP Smart 200 Ah behind a Smart BMS 12/200, with the WS500, MultiPlus and BMV-712. In [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) §5 |
| [`pacific-loon-charging-positive-future.svg`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/pacific-loon-charging-positive-future.svg) | **Block, positive.** The BMS as the hub with its three ports named, the Alternator / Starter node sitting outside it, and the Orion XS feeding the start battery |
| [`pacific-loon-charging-negative-future.svg`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/pacific-loon-charging-negative-future.svg) | **Block, negative.** The BMV-712 shunt shared with the WS500, and no second monitor |

**Worksheets** — printable, and meant to be written on.

- [`switch-band-field-check.svg`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/switch-band-field-check.svg) — tracing the house, engine and emergency combine switches. Letter portrait, five numbered items. In [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) §5.

Solar documents are listed on [Solar](https://github.com/hishma/svpacificloon/wiki/Solar).

---

## Manuals

Datasheets and manuals live in the [manuals repo](https://github.com/hishma/svpacificloon/tree/main/manuals/Charging) — a wiki cannot render a PDF. Blob links open them in the browser.

**Installed now**

| Component | Documents |
|---|---|
| Magnum MS2012 inverter/charger | [MS Series owner's manual](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/64-0007%20G%20%28Owners%20Manual%2C%20MS%20Series%29_1.pdf) · [ME-RC remote](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Magnum%20Energy%20Rev-D-ME-RC%20control%20manual.pdf) |
| Balmar MC-612 regulator | [MC-612 manual (2005–2009)](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/MC-612-Regulator-Manual-2005-2009.pdf) |
| Balmar Digital Duo Charge | [DDC-1224 install & operation](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/SUP-0202-Digital-Duo-Charge-DDC-1224-Installation-and-Operation-Manual-REV.B.pdf) |
| ProMariner ProSafe One | [ProSafe One manual](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/ProSafe-One-Manual.pdf) |
| Lifeline AGM house bank | [technical manual](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Lifeline-Technical-Manual.pdf) — **Doc. 6-0101 Rev. F**, the authoritative source for conditioning *([Lifeline's own copy](https://lifelinebatteries.com/wp-content/uploads/2015/12/6-0101F-Lifeline-Technical-Manual-Final-5-06-19.pdf))* · [can I equalize AGMs?](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Can%20I%20Equalize%20AGM%20Batteries%3F%20-%20Lifeline%20Batteries.pdf) — the blog note, looser than the manual *([original](https://lifelinebatteries.com/blog/can-i-equalize-agm-batteries/))* |
| Beta alternator | [30/45T replacement](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Beta%2030%2045T%20Alternator%20Replacement.pdf) · [belt upgrade V-belt → 6PK](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Beta%20Alternator%20Belt%20Upgrade%20Kit%20-%20V-Belt%20to%20Serpentine%206PK.pdf) |

**Regulator candidates** — the §12.5 comparison

| Component | Documents |
|---|---|
| Wakespeed WS500 *(recommended)* | [product manual](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/WS500-Product-Manual-10.21.24-compressed.pdf) · [datasheet 2022](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Wakespeed-WS500-Data-Sheet-9-26-22.pdf) · [plastic datasheet 2024](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Wakespeed-WS500_Plastic-Data-Sheet-4.12.24.pdf) |
| ARCO Zeus | [datasheet](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/arco-zeus-bluetooth-alternator-regulator-datasheet-pdf.pdf) |

**Battery candidates** — Option B vs C

| Component | Documents |
|---|---|
| Victron LFP Smart 200 Ah *(Option B)* | [Smart LFP datasheet](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Datasheet-12%2C8-%26-25%2C6-Volt-lithium-iron-phosphate-batteries-Smart-EN.pdf) · [200 Ah drawing](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/LiFePO4_25%2C6V-200Ah-Smart.pdf) |
| Victron Smart BMS 12/200 *(Option B)* | [datasheet](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Datasheet-Smart-BMS-12-200-EN.pdf) · [dimension drawing](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Dimensiondrawing-Smart-BMS-12V200A.pdf) · [BMS range overview](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Datasheet-BMS-overview-EN.pdf) |
| Victron Lithium NG *(Option C)* | [NG datasheet](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Datasheet-Lithium-NG-batteries-12%2C8V-25%2C6V-51%2C2V-EN-.pdf) · [NG battery manual](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/173204-Lithium_NG_battery_manual-pdf-en.pdf) · [12.8V 200Ah drawing](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/LiFePO4-Battery-12.8V200Ah-NG.pdf) |
| Lynx Smart BMS NG *(Option C)* | [datasheet](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Datasheet-Lynx-Smart-BMS-NG-EN.pdf) · [NG BMS overview](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Datasheet-BMS-NG-overview-EN.pdf) — the IP22 finding that collapsed the ingress argument |
| Epoch *(eliminated)* | [C12460A quick spec](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/epoch_C12460A_quick_spec_sheet.pdf) · [system confirmation](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Battery_System_Confirmation_C12460A-1.pdf) |

**Replacement charging** — needed because the MS2012 at Rev 1.8 cannot be set to LFP voltages

| Component | Documents |
|---|---|
| Victron MultiPlus 12/1200 | [120V datasheet](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Datasheet-MultiPlus-500-1200VA-120V-EN.pdf) · [manual](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/155314-MultiPlus_500-1200VA_120Vac-pdf-en.pdf) · [12/24/48V datasheet](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/MultiPlus-12V-24V-48V-1200VA.PDF) |
| Victron Phoenix inverter | [VE.Direct 250–1600VA datasheet](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Datasheet-Inverter-VE.Direct-250VA-1600VA-EN.pdf) |

**Wiring diagrams** — [positive](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/charging-positive.svg) · [negative](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/charging-negative.svg)

---

## Subfolders

- [**Solar**](https://github.com/hishma/svpacificloon/wiki/Solar) — the solar install: parts, wiring, and what remains.
- [**Charging Archive**](https://github.com/hishma/svpacificloon/wiki/Charging-Archive) — superseded plans, logs and correspondence.
