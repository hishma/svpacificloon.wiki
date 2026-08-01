# Instruments — index

Everything about Pacific Loon's electronics: the NMEA 2000 network, the devices on it, the two bridged legacy Simrad systems, and the upgrade plan.

> **Start with [Pacific Loon — Instruments & Network Overview](https://github.com/hishma/svpacificloon/wiki/pacific-loon-network-overview).** It is the authoritative current state of the boat. Where any other page (or diagram) disagrees with it, it wins.

## System references — how the boat is wired

Living documents, kept current.

| Page | What it covers |
|---|---|
| [Instruments & Network Overview](https://github.com/hishma/svpacificloon/wiki/pacific-loon-network-overview) | **Authoritative.** Every device, LEN/power budget, DC circuits, redundancy, open items. |
| [Autopilot System](https://github.com/hishma/svpacificloon/wiki/pacific-loon-autopilot) | AP16 head / AC20 computer, the confirmed SimNet↔N2K bridge, and the **do-no-harm rules** (§5) any change gets checked against. |
| [PGN Source Map](https://github.com/hishma/svpacificloon/wiki/pacific-loon-pgn-sources) | Which device puts which NMEA 2000 PGN on the bus. Boat-specific. |
| [NMEA 2000 Cable Labels](https://github.com/hishma/svpacificloon/wiki/pacific-loon-cable-labels) | The function-based labeling scheme. Label both ends of every cable. |

## Projects

- [**IS15 Depth & Wind Revival**](https://github.com/hishma/svpacificloon/wiki/is15-revival-plan) — **DONE.** Big-number depth and wind restored on the cockpit heads via the boat's own **AT15** converter, reusing existing wiring. The AT15 and the SimNet↔N2K bridge are now **load-bearing** — removing either darkens the IS15 heads.

## Protocol references — generic

- [**NMEA 0183 Sentence Reference**](https://github.com/hishma/svpacificloon/wiki/nmea-0183-sentence-reference) — sentence codes; the **PL** column marks the ones in play on this boat.
- [**NMEA 2000 PGN Reference**](https://github.com/hishma/svpacificloon/wiki/nmea-2000-pgn-reference) — PGN glossary, plus how PGNs and instances actually work.

## Printable

- [`is15-menu-cheat-sheet.txt`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Instruments/is15-menu-cheat-sheet.txt) — IS15 head button sequences (LL/LR): NMEA-in, Roblink-on, depth unit/offset, depth source. For configuring or re-configuring the heads.

## Diagrams

> ⚠️ **All four are known-stale.** They predate the boat tracing; `pacific-loon-legacy-branch.svg` shows wiring the AT15 path superseded. They are embedded in context throughout the [network overview](https://github.com/hishma/svpacificloon/wiki/pacific-loon-network-overview) with the same warning. Deliberately not redrawn — costly.

- [`pacific-loon-network-topology.svg`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Instruments/pacific-loon-network-topology.svg) — what drops off the backbone, and what feeds what.
- [`pacific-loon-n2k-physical.svg`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Instruments/pacific-loon-n2k-physical.svg) — the backbone terminator to terminator.
- [`pacific-loon-legacy-branch.svg`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Instruments/pacific-loon-legacy-branch.svg) — ⚠️ the most wrong of the four.
- [`pacific-loon-power-distribution.svg`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Instruments/pacific-loon-power-distribution.svg) — the five 12V panel circuits.

## Subfolder

- [**Upgrade Plan**](https://github.com/hishma/svpacificloon/wiki/Upgrade-Plan) — the phased plan (Milestones 1–3), budgets, and the archive of completed work.

---

*Vendor manuals are deliberately not kept here — they're available from the manufacturers. Convention: details live in the topic pages; update the topic page first, then reflect status in the [Upgrade Plan](https://github.com/hishma/svpacificloon/wiki/Upgrade-Plan) index.*
