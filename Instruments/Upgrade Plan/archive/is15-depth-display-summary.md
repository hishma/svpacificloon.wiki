# IS15 Cockpit Displays — Depth Readout Options

Notes on getting the cockpit IS15 instrument displays doing something useful, primarily a **big-number depth** readout, without cutting the fiberglass bulkhead.

## The boat's current setup

- **Sensors** (wind, depth, speed, water temp): all modern **NMEA 2000** devices.
- **AP16 autopilot**: on the SimNet/N2K bus. This is the **sole autopilot control head**.
- **AIS transceiver**: on the bus via SimNet (yellow round connectors).
- **B&G chartplotter** at the nav station.
- **iPad apps** pulling all N2K data over WiFi.
- **IS15 displays**: legacy (NMEA 0183 / Roblink era), flush-mounted in the cockpit bulkhead in **round** cutouts. Connected to the bus through an **AT15 converter** (Roblink/0183 ↔ SimNet).

The network is already a complete, coherent, modern N2K system. The IS15/AT15 chain is the only legacy holdout.

## The goal

Just **depth in big simple numbers** in the cockpit. The autopilot is already handled by the AP16 (the IS15s were never going to control the pilot — repeaters are display-only). Everything else is already covered by the B&G plotter and iPads.

Constraint: the IS15s are flush-mounted in fiberglass, so avoiding bulkhead/glasswork is a priority — reuse what's installed if possible.

## Two paths

### Path A — Revive the installed IS15s through the AT15 (zero/low cost)

Signal chain: `N2K depth sensor → bus → AT15 → Roblink → IS15`

- **Pro**: reuses hardware already owned and installed; no glasswork; near-zero cost (at most one ~$40 SimNet-to-N2K adapter, P/N 24006199, if joining at a Micro-C point).
- **Con / risk**: the AT15 only converts the specific PGNs/sentences it was built for. With an **all-N2K sensor suite**, there's real risk the AT15 doesn't pass modern depth PGNs cleanly → display shows dashes. Depth is the highest-confidence data type, but not guaranteed. The AT15 is discontinued, so if it won't convert, there's no fix.
- **Verdict**: worth a free bench/panel test first. Most "dark installed display" cases are just a disconnected/corroded Roblink cable behind the panel. If depth populates, done.

### Path B — Drop a native-N2K gauge into the round hole (Simrad IS35)

- The **IS35** is a native-N2K 3.5" color gauge, ~$150–200, fits **standard 85mm (3⅜") round** cutouts — a drop-in replacement for round analog gauges.
- Reads depth and water temp **directly off the N2K bus** — no AT15, no Roblink, no conversion uncertainty. Depth is a **certainty**, not a hope.
- **Gating fact**: must confirm the IS15 round cutout diameter. If it's ~85mm, the IS35 drops straight in with no glasswork. If a different diameter, needs a spacer/adapter ring or minor rework.
- Note: the IS35 is somewhat engine-gauge–focused by default, but does have a depth page / depth history and shows current depth clearly.
- The **IS42** is the better dedicated wind/speed/depth display, but it's **rectangular** — won't fit a round hole. For a round cutout, the IS35 is the native-N2K pick.

## Decision

| Situation | Best move |
|---|---|
| Reuse installed IS15s, accept some uncertainty | **Path A** — power up AT15/IS15 chain, set one to big-number depth, test. Free. |
| Round holes measure ~85mm, want guaranteed depth | **Path B** — swap one IS15 for an **IS35**, single N2K drop cable, depth certain, ~$150–200. |
| IS15s power up but depth won't convert | Fall back to **Path B** (IS35 into the round hole). |

**Next action**: measure the diameter of the existing IS15 round cutouts (across the hole, not the bezel). That one number decides whether the IS35 is a clean drop-in. In parallel, a free test of the existing IS15/AT15 chain costs nothing and may end the project immediately if depth populates.

## Not part of this project

- **Autopilot control** stays on the AP16 (sole control head).
- **Autopilot redundancy** — separate future consideration, best pursued via **chartplotter control** of the pilot. Gated on the course computer model: NAC-2/NAC-3 support full plotter control; older AC12/AC42 may need a computer swap. Not an IS15 function.
