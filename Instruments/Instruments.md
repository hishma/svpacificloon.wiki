Everything about Pacific Loon's electronics: the NMEA 2000 network, the devices on it, the two bridged legacy Simrad systems, and the upgrade plan.

> **Start with [Network Overview](https://github.com/hishma/svpacificloon/wiki/Network-Overview).** It is the authoritative current state of the boat. Where any other page (or diagram) disagrees with it, it wins.

## System references — how the boat is wired

Living documents, kept current.

| Page | What it covers |
|---|---|
| [Network Overview](https://github.com/hishma/svpacificloon/wiki/Network-Overview) | **Authoritative.** Every device, LEN/power budget, DC circuits, redundancy, open items. |
| [Autopilot](https://github.com/hishma/svpacificloon/wiki/Autopilot) | AP16 head / AC20 computer, the confirmed SimNet↔N2K bridge, and the **do-no-harm rules** (§5) any change gets checked against. |
| [PGN Source Map](https://github.com/hishma/svpacificloon/wiki/PGN-Source-Map) | Which device puts which NMEA 2000 PGN on the bus. Boat-specific. |
| [Cable Labels](https://github.com/hishma/svpacificloon/wiki/Cable-Labels) | The function-based labeling scheme. Label both ends of every cable. |

## Projects

- [**IS15 Revival**](https://github.com/hishma/svpacificloon/wiki/IS15-Revival) — **DONE.** Big-number depth and wind restored on the cockpit heads via the boat's own **AT15** converter, reusing existing wiring. The AT15 and the SimNet↔N2K bridge are now **load-bearing** — removing either darkens the IS15 heads.

## Protocol references — generic

- [**NMEA 0183 Sentences**](https://github.com/hishma/svpacificloon/wiki/NMEA-0183-Sentences) — sentence codes; the **PL** column marks the ones in play on this boat.
- [**NMEA 2000 PGNs**](https://github.com/hishma/svpacificloon/wiki/NMEA-2000-PGNs) — PGN glossary, plus how PGNs and instances actually work.

## Printable

- [`is15-menu-cheat-sheet.txt`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Instruments/is15-menu-cheat-sheet.txt) — IS15 head button sequences (LL/LR): NMEA-in, Roblink-on, depth unit/offset, depth source. For configuring or re-configuring the heads.

## Manuals

Vendor PDFs live in the [main repo](https://github.com/hishma/svpacificloon/tree/main/manuals), not here — a wiki cannot render a PDF. They are linked **per device** from the [Network Overview](https://github.com/hishma/svpacificloon/wiki/Network-Overview) inventory and the [Autopilot](https://github.com/hishma/svpacificloon/wiki/Autopilot) page, which is where you'll actually want them.

Three on file match no device aboard, and are kept only so the mistake isn't repeated:

- [`AT10.pdf`](https://github.com/hishma/svpacificloon/blob/main/manuals/AT10.pdf) — downloaded in error. **There was never an AT10 aboard**; the converter is an AT15.
- [`iKonvert Gateway.pdf`](https://github.com/hishma/svpacificloon/blob/main/manuals/iKonvert%20Gateway.pdf) — the interim gateway, since **removed** as redundant once the AT15 path was proven.
- [`simrad_ad50.pdf`](https://github.com/hishma/svpacificloon/blob/main/manuals/simrad_ad50.pdf) — an AD50 display. Nothing in these docs mentions one; provenance unknown.

## Diagrams

> ⚠️ **All four are known-stale.** They predate the boat tracing; `pacific-loon-legacy-branch.svg` shows wiring the AT15 path superseded. They are embedded in context throughout the [network overview](https://github.com/hishma/svpacificloon/wiki/Network-Overview) with the same warning. Deliberately not redrawn — costly.

- [`pacific-loon-network-topology.svg`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Instruments/pacific-loon-network-topology.svg) — what drops off the backbone, and what feeds what.
- [`pacific-loon-n2k-physical.svg`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Instruments/pacific-loon-n2k-physical.svg) — the backbone terminator to terminator.
- [`pacific-loon-legacy-branch.svg`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Instruments/pacific-loon-legacy-branch.svg) — ⚠️ the most wrong of the four.
- [`pacific-loon-power-distribution.svg`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Instruments/pacific-loon-power-distribution.svg) — the five 12V panel circuits.

## Subfolder

- [**Upgrade Plan**](https://github.com/hishma/svpacificloon/wiki/Upgrade-Plan) — the phased plan (Milestones 1–3), budgets, and the archive of completed work.

---

*Vendor manuals are deliberately not kept here — they're available from the manufacturers. Convention: details live in the topic pages; update the topic page first, then reflect status in the [Upgrade Plan](https://github.com/hishma/svpacificloon/wiki/Upgrade-Plan) index.*
