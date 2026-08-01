Function-based labels for the N2K bus cables. **Label both ends of every cable.** Scheme reads by function so a label alone tells you what the cable is, no cross-reference needed.

Backbone: two 4-way tees with a short extension between them.

## Drop cables (tee → device)

| Label | Device | Location |
|---|---|---|
| `DEPTH-AFT` | Airmar P79S (depth) | keel, aft |
| `DEPTH-FWD` | Airmar DST810 (depth/speed/temp/heel) | keel, fwd |
| `WIND` | CV7 via WindyPlug | WindyPlug at nav station (CV7 at masthead) |
| `AIS-GPS` | Vesper XB-8000 (AIS transponder + GPS) | nav station |
| `GATEWAY` | Orca Core 2 (gateway + GPS/compass) | nav station |
| `PLOTTER` | B&G Zeus2 | nav station |
| `VHF` | Icom IC-M506 | nav station |

## Backbone structural cables

| Label | What it is |
|---|---|
| `N2K-POWER` | power injection drop to the bus |

The terminators and the short tee-to-tee extension are physically self-evident and don't need labels — only the power feed benefits from one (it looks like any other N2K cable but you want to identify it when working on the bus).

## Notes

- **Both ends labeled** — so a cable can be identified at the tee *and* at the device, which is the whole point when tracing a fault.
- `DEPTH-FWD` vs `DEPTH-AFT` — function + position, since "DEPTH" alone wouldn't distinguish the two transducers. (Rename `DEPTH-FWD` → `DST-FWD` if you'd rather the label reflect its speed/temp/heel role too.)
- `AIS-GPS` — the Vesper is the AIS transponder *and* the source of GPS position on the bus, so the label captures both (you'd want to find it when tracing "where's my GPS").
- Scope: **N2K bus cables only.** Power feeds (except the N2K power drop), antennas, and the legacy Roblink branch are not labeled under this scheme.
- Only 7 devices tee off the bus, but the backbone has capacity (two 4-way tees) — spare ports exist for future additions (e.g. the future integrated radar's N2K connection).
- The **autopilot's SimNet is also tied to the backbone** via a bridge connector (SimNet↔Micro-C) — it's **load-bearing** (carries depth/wind to the IS15 via the AT15; see [Network Overview](https://github.com/hishma/svpacificloon/wiki/Network-Overview)). Consider labeling it `SIMNET-BRIDGE` so it's identifiable when working on the bus.
- This reference file records what each label should read — it's the authoritative backup if a physical label is ever lost or replaced.
