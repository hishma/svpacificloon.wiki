# IS15 Bring-Up Checklist — Big-Number Depth

Goal: get the already-installed cockpit IS15 displays working, primarily a large single-value **depth** readout. Reuse existing hardware (IS15s + AT15). Autopilot control stays on the AP16 — the IS15s are display-only.

Signal chain: `N2K depth sensor → SimNet/N2K backbone → AT15 converter → Roblink → IS15 display`

---

## Phase 1 — Trace what's behind the bulkhead (before powering anything)

- [ ] Locate the AT15 converter and confirm it's physically present and accessible.
- [ ] Check the **Roblink** cable(s) from AT15 to each IS15 — connected, seated, no green corrosion on pins.
- [ ] Confirm the AT15's **SimNet** side actually reaches your current backbone. It may have been wired for the old NMEA 0183 setup and never joined to the N2K bus.
- [ ] Identify the connector at your intended tap-in point: native **SimNet** (yellow round) or **Micro-C**. This determines whether you need a joiner or an adapter cable.

## Phase 2 — Backbone safety check (do NOT skip)

- [ ] **Terminators:** exactly two 120Ω, one at each physical end of the backbone, none in between. When joining the AT15/IS15 segment, make sure you don't strand a third terminator mid-run.
- [ ] **Power:** single injection point for the whole bus. Adding the AT15 + IS15 loads — confirm the existing tap can carry it. Don't add a second power point.

## Phase 3 — Power up and test

- [ ] Power the bus. Do the IS15s light up?
  - [ ] **Yes** → displays work, continue.
  - [ ] **No** → recheck Roblink connections and AT15 power. Most "dark installed display" cases are a disconnected/corroded Roblink cable.
- [ ] Get into the IS15 setup menu. Configure one display to a **large single-value depth page**.
- [ ] Does depth populate from your N2K depth sensor?
  - [ ] **Yes** → done. This is the win. Lock in the config.
  - [ ] **No** → the AT15 may not pass that depth PGN. See notes below.

## Phase 4 — Optional extras (only if they populate cleanly)

- [ ] Try speed, water temp, wind on other IS15 heads. Depth is highest-confidence; these are coin-flips depending on the AT15's translation table.
- [ ] Anything that shows dashes: leave it — the B&G plotter and iPad apps already cover all N2K data.

---

## Buy only if needed

- **SimNet inline joiner** — if tapping a native SimNet section.
- **SimNet-to-N2K adapter, P/N 24006199** (~$40, female Micro-C end) — only if joining at a Micro-C point.
- Bench-test the AT15/IS15 chain *before* buying even the cable, to confirm the displays and converter still work and that depth populates.

## If depth won't convert

The one failure with no fix: if the displays power up fine but depth (or whatever you want) won't populate, the AT15 doesn't pass that PGN, and the converter is discontinued. At that point the fallback for big-number depth is a native-N2K display (e.g. B&G Triton2 to match the nav-station plotter, or Simrad IS42) reading the sensor directly — but only worth it if the IS15 route genuinely can't deliver depth.

## Not part of this project

- **Autopilot control** stays on the AP16 (your sole control head).
- **Autopilot redundancy** — separate future decision, best pursued via chartplotter control of the pilot (gated on your course computer model: NAC-2/NAC-3 support full plotter control; AC12/AC42 may need a computer swap). Not an IS15 function.
