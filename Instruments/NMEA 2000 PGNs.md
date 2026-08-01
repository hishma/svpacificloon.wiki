Quick glossary of NMEA 2000 **PGNs** (Parameter Group Numbers). Companion to [NMEA 0183 Sentences](https://github.com/hishma/svpacificloon/wiki/NMEA-0183-Sentences).

## How NMEA 2000 works (vs 0183)

NMEA 2000 is a binary **CAN bus** (250 kbit/s), not ASCII text. Instead of `$`-sentences you have:

- **PGN** — *what* the data is (the equivalent of an 0183 sentence code). E.g. PGN `128267` = Water Depth.
- **Source Address (0–251)** — *which device* sent it, auto-assigned when devices "claim" an address at power-up.
- **Instance** — distinguishes *multiples of the same PGN* — e.g. two depth sensors, engine #0/#1, battery #0/#1.
- **Priority (0–7)** and a rolling data rate per PGN.

**SimNet** is Navico's connector variant — electrically identical N2K. **LEN** (Load Equivalency Number) is the bus-power draw unit.

> **Why two depth sensors can't be told apart by a simple gateway:** if a P79S and a DST810 both send PGN `128267`, a *smart* display (like a Zeus2) uses the **instance/source** to offer a source picker. A dumb gateway (like the iKonvert) **ignores instance** and just converts whatever `128267` it sees — which is why you can't select the depth source through it.

---

## Depth / Speed / Log / Attitude

| PGN | Name | Meaning |
|---|---|---|
| `128267` | Water Depth | Depth + configured offset. |
| `128259` | Speed, Water Referenced | Speed through water (STW). |
| `128275` | Distance Log | Cumulative + trip log. |
| `127257` | Attitude | Pitch / roll / yaw (heel & trim). |
| `128000` | Nav Data – Leeway | |

## Heading / Steering / Autopilot

| PGN | Name | Meaning |
|---|---|---|
| `127250` | Vessel Heading | Magnetic or true heading. |
| `127237` | Heading/Track Control | Autopilot steering command. |
| `127245` | Rudder | Rudder angle + order. |
| `127251` | Rate of Turn | |
| `127258` | Magnetic Variation | |

## Wind

| PGN | Name | Meaning |
|---|---|---|
| `130306` | Wind Data | Speed + angle, apparent or true. |

## Environment (temperature / pressure / humidity)

| PGN | Name | Meaning |
|---|---|---|
| `130316` | Temperature, Extended Range | Modern temp PGN (e.g. DST810 water temp). |
| `130314` | Actual Pressure | Barometric. |
| `130311` | Environmental Parameters | Temp + humidity + pressure, bundled. |
| `130312` | Temperature | Older/deprecated temp PGN. |
| `130310` | Environmental Parameters | Deprecated. |
| `130313` | Humidity | |
| `130323` | Meteorological Station Data | |

## GNSS / Position / Time

| PGN | Name | Meaning |
|---|---|---|
| `129025` | Position, Rapid Update | Lat/long, fast. |
| `129026` | COG & SOG, Rapid Update | Course/speed over ground. |
| `129029` | GNSS Position Data | Full fix — position, altitude, quality. |
| `129540` | GNSS Sats in View | |
| `129539` | GNSS DOPs | Dilution of precision. |
| `129033` | Time & Date | |
| `126992` | System Time | |

## Navigation (route / waypoint / XTE)

| PGN | Name | Meaning |
|---|---|---|
| `129283` | Cross Track Error | |
| `129284` | Navigation Data | Bearing/distance to waypoint, etc. |
| `129285` | Navigation – Route/WP Information | Route and waypoint names. |
| `129301` | Time to/from Mark | |
| `130074` | Route & WP Service – WP List | |

## AIS

| PGN | Name | Meaning |
|---|---|---|
| `129038` | AIS Class A Position Report | |
| `129039` | AIS Class B Position Report | |
| `129040` | AIS Class B Extended Position Report | |
| `129041` | AIS Aids to Navigation (AtoN) Report | |
| `129793` | AIS UTC and Date Report | |
| `129794` | AIS Class A Static & Voyage Data | |
| `129809` | AIS Class B "CS" Static Data, Part A | Vessel name. |
| `129810` | AIS Class B "CS" Static Data, Part B | Call sign, dimensions. |
| `129802` | AIS Safety Related Broadcast | |
| `129798` | AIS SAR Aircraft Position Report | |

## Radio / DSC

| PGN | Name | Meaning |
|---|---|---|
| `129808` | DSC Call Information | |
| `129799` | Radio Frequency / Mode / Power | |

## Engine / Tank / Electrical

| PGN | Name | Meaning |
|---|---|---|
| `127488` | Engine Parameters, Rapid Update | RPM, boost. |
| `127489` | Engine Parameters, Dynamic | Temp, pressure, hours. |
| `127505` | Fluid Level | Tanks (fuel, water, waste). |
| `127508` | Battery Status | Voltage, current, temp. |
| `127506` | DC Detailed Status | State of charge, time remaining. |

## System / Network (bus admin — on every N2K bus)

| PGN | Name | Meaning |
|---|---|---|
| `60928` | ISO Address Claim | How devices grab a source address. |
| `59904` | ISO Request | Ask a device for a PGN. |
| `126996` | Product Information | Model, firmware, serial. |
| `126998` | Configuration Information | |
| `126993` | Heartbeat | "I'm alive" keep-alive. |
| `126464` | PGN List – Transmit/Receive | What a device sends/accepts. |
| `126208` | Request / Command / Acknowledge Group Function | |

---

*PGN numbers are the NMEA 2000 standard identifiers; names follow the NMEA 2000 Appendix B database. Where a device predates a PGN (e.g. temperature), the older and newer PGNs coexist — a common source of "the data's on the bus but this gateway won't convert it" gaps.*
