Goal: restore a big-number **depth** readout (and, as it turned out, **wind**) on the IS15 cockpit heads, fed from the modern N2K sensors — the always-on glance to carry through the interim until the IS15s eventually retire.

**Status: DONE.** The IS15 heads show **depth and wind** again, fed from the modern N2K sensors through the boat's own **AT15** converter — reusing wiring already in place. No new cable, no added gateway.

---

## The solution (as built)

```
N2K sensors (DST810/P79 depth, CV7 wind, speed, AC20 heading)
   → NMEA 2000 backbone
   → SimNet↔N2K bridge  (the autopilot's SimNet is bridged to the backbone)
   → AT15  (SimNet → NMEA 0183 conversion)
   → existing 0183 cable through the bulkhead → IS15 head #4 (set to listener)
   → repeated over Roblink to the other IS15 heads
```

The **AT15** (Simrad SimNet↔NMEA 0183 converter, IS15-specific, P/N 24005944) is purpose-built to feed the IS15 from SimNet. Per its spec-sheet conversion table (SimNet → IS15): **`DPT` depth (1 Hz), `MWV` apparent wind (4 Hz), `HDG`/`HDT` heading (4 Hz), `VHW` speed (1 Hz)**, plus nav sentences.

## What's confirmed working

- **Depth** ✓ — big-number depth on the Multi/Combo. Shows source `NMEA` (a single source; acceptable).
- **Wind** ✓ — apparent wind on the Wind head, **smoother than the interim iKonvert feed** (4 Hz vs ~1 Hz).
- **Speed** — expected (`VHW`); verify under way.
- **Water temp** — **not** delivered on this interface (minor — the Zeus2/Orca have temp).

## Why the AT15 (and not the iKonvert)

An interim **iKonvert** (N2K→0183 gateway) proved first that depth *could* be restored — it worked, but it needed a **new 0183 cable run** to the IS15 (the hard part), and it's a "dumb" gateway (~1 Hz coarse wind, no source selection). Once the autopilot's **SimNet turned out to be bridged to the N2K backbone**, the AT15 became the clearly better path:

- **Reuses the AT15's existing 0183 cable** through the bulkhead — no new cable to fish.
- **Richer, better data** — depth + wind (4 Hz) + heading + speed, vs the iKonvert's depth + coarse wind.
- Purpose-built for the IS15; SimNet supports source selection in principle.

The **iKonvert has been removed** as redundant (back on the shelf).

## IS15 head configuration

The fed head's connector **#4** is a **listener**, and Roblink is **On** so it repeats to the other heads. Menu steps in `is15-menu-cheat-sheet.txt`:

- **NMEA port → In** — General group, Screen 4.
- **Roblink → On** — General group, Screen 5.
- **Depth offset on the head** — Depth group, Screen 2 (+ = from surface, − = from keel).
- **Power order:** bus/AT15 first, then the IS15, so the port auto-detects as a listener.

## Load-bearing dependency (important)

IS15 depth/wind now depends on the **SimNet↔N2K bridge** staying intact — that bridge is what carries the modern sensor data to the AT15. **Do not remove it** during any nav-station cleanup. (See [Autopilot](https://github.com/hishma/svpacificloon/wiki/Autopilot) §5 — do-no-harm rules.)

## Milestone context

This is the **interim** depth/wind glance. It survives until **Milestone 3** retires the IS15 heads and closes the cockpit cutouts (see [Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/Electronics-Upgrade-Strategy)). It reuses existing hardware, so nothing here is thrown away before then.

---

*Restored the always-on depth (and wind) glance via the boat's own AT15 — the cleanest possible outcome. Autopilot/SimNet detail in [Autopilot](https://github.com/hishma/svpacificloon/wiki/Autopilot); full network state in [Network Overview](https://github.com/hishma/svpacificloon/wiki/Network-Overview).*
