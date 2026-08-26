## Where the controller output lands

**Settled at the boat: positives to the lug on the ANL fuse stud, negatives to the
negative bus — which is on the _load side_ of the shunt.**

Both are drawn in
[charging-positive.svg](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/charging-positive.svg)
and
[charging-negative.svg](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/charging-negative.svg).

**Positive** — each controller reaches the ANL 200 A fuse stud through an **EGIS
4703-025** 25 A breaker, both breakers landing on the **EGIS 6100-004 bus** which bolts
to the stud (**5/16"**). That puts the overcurrent device inside the 7-inch rule below.

> ⚠️ **Negative must land on the load side of the shunt.** The bank side bypasses it,
> so solar current never passes the shunt and **the Xantrex state of charge (SOC)
> drifts high** — the panel flattering the bank, the same self-concealing pattern the
> diagnosis has already been caught by twice.

Two consequences worth knowing before either is energized:

- **Solar feeds the bank side of the house switch.** It charges regardless of switch
  position, and **the breakers are the only solar disconnect.**
- **Both landing points are boat-side of the battery posts**, so neither is disturbed
  by splitting the bank — see
  [Bank Recovery Field Card](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Field-Card).
  Nothing solar lands on a battery terminal, and nothing solar rides on string B.

The general rule this satisfies: controller output goes **directly to the house bank**,
at the same positive/negative terminals the inverter/charger uses or the main house bus
bar, with the positive lead fused close to the battery.

**Why the house bank:**
- The controller needs to sense actual house bank voltage to run its charge profile
  correctly. Long runs or intermediate switches cause voltage drop and undercharging.
- The house bank is where the cycling happens; that's what needs the solar.
- **Never connect through the battery switch's load side** — the controller can be
  disconnected while the panels are still producing, which can damage some controllers.

## What about the start battery?

- **Simplest:** leave it out. The engine alternator handles it, and it barely self-discharges.
- **If you want it topped up:** add a small DC-DC maintainer, an Echo Charger / Duo Charger,
  or a Victron Argofet / Cyrix combiner fed from the house bank.
- **Don't** split the controller output between banks unless the controller has a dedicated
  second output (some Victron / Renogy units do).

## Fuse / breaker sizing

- Rate at **~1.25× controller max output current**
- Place **within ~7 inches** of the battery positive terminal

## Notes on the 285-Series 25A panel-mount thermal breaker

> **Superseded — the 285-series is not being used.** Retained below because the placement
> and sizing reasoning still applies to whatever replaces it. The candidate on file is the
> **EGIS Mobile Electric 4703 series** (`4703-025`), which is ignition protected to
> SAE J1171 and ingress protection rating IP67 — both preferable near the bank. Its input-linking busbars
> (PN 8796 / 8798) may also replace the separate positive bus bar.

Works fine as controller output protection. 25A suits a controller up to roughly **20A output**.

### Placement caveat
The "within 7 inches of the battery" rule applies to **the overcurrent device**. A panel-mount
breaker at the DC panel is only compliant if the run from the battery/bus bar to the panel is
already protected by something else (main house fuse or bus bar fuse).

If the controller's positive lead taps the battery directly and runs to a remote panel breaker,
**that whole cable is unprotected**. Fix by either:
- Adding an inline ANL/MRBF at the battery end, **or**
- Mounting the breaker right at the bus bar

### Things to verify on the datasheet
- DC voltage rating
- Whether it's rated for the **reverse-current direction** — solar output flows *into* the
  battery, opposite normal load direction. Most thermal breakers are non-polarized, but confirm.

## Open questions / to check on the boat

- [x] ~~Controller max output current~~ — 10 A per maximum power point tracking (MPPT) 75/10
- [x] ~~Where the output terminates~~ — **ANL fuse stud lug (positive), negative bus on
      the load side of the shunt (negative)**
- [ ] Existing protection between house bank and DC panel
- [x] ~~285-series datasheet: DC rating + polarity~~ — moot, part dropped
- [ ] Wire gauge for the controller-to-bank run (length + current)
