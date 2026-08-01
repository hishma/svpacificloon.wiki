# Pacific Loon — Electronics Docs

Index for the upgrade plan. For the boat's system documentation as a whole, start at [**Instruments**](https://github.com/hishma/svpacificloon/wiki/Instruments).

**Folder layout:** the **general reference docs** live one level up in the parent **`Instruments/`** folder, because they're useful in any context. The **upgrade plan itself** and this index stay here in **`Upgrade Plan/`**. Paths below reflect that (`../` = the parent `Instruments/` folder). Note that folders are organizational only — GitHub serves every wiki page from a flat URL regardless of which folder it sits in.

---

## Start here — the plan

- [**Electronics Upgrade Strategy**](https://github.com/hishma/svpacificloon/wiki/pacific-loon-electronics-strategy) *(here in Upgrade Plan)* — the phased upgrade plan (the *what and why*): interim IS15 depth revival → M1 radar + Zeus2 to helm → M2 autopilot upgrade → M3 retire IS15s. Budgets and sequencing.

## System references (how the boat is wired) — living docs, in `../`

- **`../pacific-loon-network-overview.md`** — **the authoritative "current state"** of the N2K network, every device, LEN/power, DC circuits, redundancy, open items.
- **`../pacific-loon-autopilot.md`** — the autopilot subsystem (AP16 head / AC20 computer): architecture, the confirmed SimNet↔N2K bridge, and **do-no-harm rules** for not degrading it.
- **`../pacific-loon-pgn-sources.md`** — which device sources which NMEA 2000 PGN.
- **`../pacific-loon-cable-labels.md`** — the N2K cable labeling scheme.

## Projects — in `../`

- **`../is15-revival-plan.md`** — restoring big-number **depth and wind** on the IS15 cockpit heads. **DONE** — via the boat's own **AT15** converter (reusing existing wiring), fed from the modern N2K sensors across the confirmed SimNet↔N2K bridge.

## Reference (printable) — in `../`

- **`../is15-menu-cheat-sheet.txt`** — IS15 head button sequences (LL/LR): NMEA-in, Roblink-on, depth unit/offset, depth source. Kept for configuring/re-configuring the heads.

## Protocol references (generic) — in `../`

- **`../nmea-0183-sentence-reference.md`** — NMEA 0183 sentence codes.
- **`../nmea-2000-pgn-reference.md`** — NMEA 2000 PGN glossary + how PGNs/instances work.

## Diagrams (SVG) — ⚠️ known-stale, in `../`

> ⚠️ **These predate the boat tracing and show the wrong legacy-branch picture.** Trust [`../pacific-loon-network-overview.md`](https://github.com/hishma/svpacificloon/wiki/pacific-loon-network-overview) over them until redrawn. (Deliberately not updated — costly to redo.) They are embedded here for orientation only.

**`../pacific-loon-network-topology.svg`** — what drops off the backbone, and what feeds what.

![Pacific Loon NMEA 2000 network topology](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Instruments/pacific-loon-network-topology.svg)

**`../pacific-loon-n2k-physical.svg`** — the backbone as actually run, terminator to terminator.

![Pacific Loon NMEA 2000 physical backbone](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Instruments/pacific-loon-n2k-physical.svg)

**`../pacific-loon-legacy-branch.svg`** — ⚠️ *the most wrong of the four; the AT15 path replaced this.*

![Pacific Loon legacy branch](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Instruments/pacific-loon-legacy-branch.svg)

**`../pacific-loon-power-distribution.svg`** — the five 12V panel circuits (also shown in [§5 of the network overview](https://github.com/hishma/svpacificloon/wiki/pacific-loon-network-overview#5-dc-power-distribution)).

![Pacific Loon DC power distribution](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Instruments/pacific-loon-power-distribution.svg)

## Archive — here in `Upgrade Plan/archive/`

- [**`archive/`**](https://github.com/hishma/svpacificloon/wiki/archive) — superseded / completed-work docs kept for history: the early IS15 depth exploration and bring-up checklist, and the autopilot/SimNet-bridge field-check (bridge now confirmed). The rest — the AT10 field-check (it was an AT15), the iKonvert-based revival printable, the AT15 depth test (passed), the wind issue (resolved), and the spare-cable trace how-to (unneeded, the AT15 reused existing wiring) — were removed once folded into the living docs; they remain in git history.

---

## Status at a glance

- ✅ **IS15 depth + wind — DONE.** Restored via the **AT15** path (SimNet→0183 to a head's #4), reusing existing wiring — no new cable, no gateway. Wind is smoother than the interim iKonvert was. **iKonvert removed.**
- ✅ **Autopilot ↔ N2K — resolved:** the autopilot's SimNet is **confirmed bridged** to the modern N2K bus (data), and it's now **load-bearing** (carries depth/wind to the IS15). The Zeus2 still can't *steer* the old AC20 — that's Milestone 2.
- 🧹 **Nav-station cleanup** — a candidate: the removed iKonvert's wiring can go; **keep** the SimNet bridge and the AT15 (load-bearing).
- 📐 **SVG diagrams** — stale; text docs are current.
- 🗺️ **Big picture** — interim stage complete; Milestones 1–3 ahead (`pacific-loon-electronics-strategy.md`).

*Convention: details live in topic docs (in `../`); this index and the [strategy](https://github.com/hishma/svpacificloon/wiki/pacific-loon-electronics-strategy) are the summaries. Update the relevant topic doc first, then reflect status here.*
