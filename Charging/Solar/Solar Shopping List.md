## Confirmed needed

- [ ] **Bootlace ferrules, 6mm²** — for the cut MC4 cable ends landing in the maximum power point tracking (MPPT)
      terminals. 6mm² stranded will fray in a screw terminal without them.
      Buy the crimper too if you don't have one sized for 6mm².
- [ ] ~~**Blue Sea 285-series surface mount, 25A — PN 7180 × 2.**~~ **Dropped — not
      being used.** Return the panel-mount units.
      Replacement candidate on file: **EGIS Mobile Electric 4703 series**, `4703-025`
      (25 A). Better suited to a battery-compartment location — **SAE J1171 ignition
      protected**, ingress protection rating IP67, 3,000 A interrupt at 14 Vdc, 1/4"-28 studs, silicone terminal
      covers. Busbars **PN 8796 / 8798** link breaker inputs, which may also cover the
      bus bar line item below.
      Mounting at the bank (lift the cushion) — easier to hit the 7" rule than at the
      Balmar board, and no real loss of access.
- [ ] **Terminal-mount positive bus bar** — bolts directly onto the ANL takeoff stud.
      One lug on the stud instead of two, room to grow, no unprotected link cable.
      Swing clearance confirmed adequate. **Stud is 5/16" — the part number is
      determined and the order is unblocked.**

## Pending measurement / decision

- [x] ~~**ANL stud size**~~ — **5/16"**, measured 30 July 2026. The controller
      positives land on this stud's lug; negatives on the negative bus, **load side of
      the shunt**. See [Solar Controller Wiring](https://github.com/hishma/svpacificloon/wiki/Solar-Controller-Wiring)
- [ ] **Solar cable** — Victron 6mm² MC4 10m under consideration. **Measure OD against
      the 6mm gland ports before buying.** 10 AWG PV cable often runs 6.5–7.5mm OD and
      may not fit. 4mm² (~12 AWG, ~5.5–6mm) is still plenty for these currents.
      - Note: 10 AWG is what makes the 25A breaker rating legitimate. If the gland forces
        4mm², revisit breaker sizing.
      - Cables are MC4 on both ends: cut the below-deck end, pass it through the gland,
        land bare (ferruled) on the MPPT. Mark polarity before cutting.
- [ ] **Second Scanstrut double horizontal cable seal** — two deck penetrations planned
      (foredeck + bimini). One on hand.
- [x] ~~**What reads the shunt**~~ — **settled.** Both banks have shunts: the house shunt
      feeds the Xantrex, and the start battery has its own shunt feeding an Ample Power
      "Energy Monitor". **Neither is a Victron shunt**, so nothing can supply bank voltage
      or state of charge (SOC) to the MPPTs over VE.Smart. **The house Battery Sense is required.**

## Already have

- Victron SmartSolar MPPT 75/10 × 2 — mounting at the Balmar board (ventilated, next to bank)
- SunPower SPR-E-Flex 50W — forward of dodger. Voc 21.5V, Vmp 17.7V, Imp 2.8A
- SunPower SPR-E-Flex 95W — bimini. Voc ~20V, Vmp ~16.5V, Imp ~5.7A
- Scanstrut double horizontal cable seal (6mm ports, 2 per gland)
- 285-series 25A thermal circuit breakers × 2 — **panel mount, to be returned.** The
  285-series is no longer the plan; see the EGIS 4703 note above
- Victron Smart Battery Sense × 2 — one for house bank (temp comp for the AGMs),
  one possibly for start battery (voltage/temp visibility only, not SOC).
  Keep the start-battery unit OUT of the MPPTs' VE.Smart network.
  - *Correction:* an earlier note gave "no shunt" as the reason the start-battery unit
    can't report SOC. Both banks do have shunts — the reason is that **neither is a
    Victron shunt**. Same conclusion, right reason.

## Consumables worth having on hand

- [ ] Butyl tape — gland bedding
- [ ] Tef-Gel or equivalent — terminal protection; the ANL lugs are already corroded
      and worth cleaning and re-torquing while you're in there
- [ ] Cushioned/Adel clamps, UV-rated — strain relief both sides of each gland
- [ ] Adhesive-lined heat shrink
- [ ] Thickened epoxy — if either deck penetration is cored

## Notes

- Mast route abandoned — the mast tube drains into the propane locker, which is a sealed
  LPG envelope by design. Running solar wiring through it is an American Boat and Yacht Council (ABYC) A-1 problem.
  Panels are going on the bimini and foredeck instead.
- Realistic yield: 145W nominal, flat marine mounting → roughly **25–40 Ah on a good
  summer day** in the PNW, and very little through winter overcast. Bonded flexible
  panels run hot, which costs perhaps 10% at realistic cell temperatures. Supplement
  to the 120A alternator and 100A shore charger, not a bulk charge source for the
  house bank.
