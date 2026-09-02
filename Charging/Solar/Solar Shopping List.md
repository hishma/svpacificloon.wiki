**Everything for the solar install is bought and in the boat, and the 95 W panel is
working. The 50 W panel is on hand and deliberately not being mounted for now.**

## Outstanding

- [ ] **Return the 285-series panel-mount breakers × 2** — superseded by the EGIS
      4703s below, and never installed

> **The 50 W panel is not on this list because it is not outstanding.** It is aboard,
> and its controller and breaker are already installed and waiting — connecting it
> later is panel and cable work, nothing electrical at the bank.

## Installed

- **EGIS Mobile Electric 4703-025 breakers, 25 A × 2.** Mounted at the bank, which
  hits the 7" rule. SAE J1171 ignition protected, ingress protection rating IP67,
  3,000 A interrupt at 14 Vdc, 1/4"-28 studs, silicone terminal covers. Their
  input-linking busbars are **PN 8796 / 8798**
- **Terminal-mount positive bus bar** on the ANL takeoff stud — **5/16"**, measured
  30 July 2026. One lug on the stud instead of two, room to grow, no unprotected
  link cable
- **Victron SmartSolar MPPT 75/10 × 2** — at the Balmar board, ventilated, next to
  the bank
- **Solar cable, 6 mm² MC4**, ferruled into the MPPT terminals. Positives to the bus
  bar on the ANL stud; negatives to the negative bus, **load side of the shunt**. See
  [Solar Controller Wiring](https://github.com/hishma/svpacificloon/wiki/Solar-Controller-Wiring)
- **Scanstrut double horizontal cable seals × 2** (6 mm ports, 2 per gland) — one per
  deck penetration, foredeck and bimini
- **SunPower SPR-E-Flex 95 W** on the bimini — connected and working, 31 August 2026.
  Voc ~20 V, Vmp ~16.5 V, Imp ~5.7 A
- **Victron Smart Battery Sense** on the house bank — installed and paired

## On hand

- SunPower SPR-E-Flex 50 W — forward of dodger. Voc 21.5 V, Vmp 17.7 V, Imp 2.8 A
- Butyl tape, Tef-Gel, UV-rated Adel clamps, adhesive-lined heat shrink, thickened epoxy
- **Second Victron Smart Battery Sense** — possibly for the start battery (voltage and
  temperature visibility only, not state of charge).
  ⚠️ **Keep the start-battery unit out of the MPPTs' VE.Smart network.**

> **The house Battery Sense is required, not optional.** Both banks have shunts — the
> house shunt feeds the Xantrex, the start battery's feeds an Ample Power "Energy
> Monitor" — but **neither is a Victron shunt**, so nothing on the boat can supply bank
> voltage or state of charge to the MPPTs over VE.Smart.

## Notes

- Mast route abandoned — the mast tube drains into the propane locker, which is a sealed
  LPG envelope by design. Running solar wiring through it is an American Boat and Yacht
  Council (ABYC) A-1 problem. Panels are going on the bimini and foredeck instead.
- Realistic yield: 145 W nominal, flat marine mounting → roughly **25–40 Ah on a good
  summer day** in the PNW, and very little through winter overcast. Bonded flexible
  panels run hot, which costs perhaps 10% at realistic cell temperatures. Supplement
  to the 120 A alternator and 100 A shore charger, not a bulk charge source for the
  house bank.
