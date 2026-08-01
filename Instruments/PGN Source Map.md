Which devices put which PGNs on Pacific Loon's N2K bus. Boat-specific; complements the generic [NMEA 2000 PGNs](https://github.com/hishma/svpacificloon/wiki/NMEA-2000-PGNs) and the [Network Overview](https://github.com/hishma/svpacificloon/wiki/Network-Overview) inventory. Source handles match the **Model** column in the devices table at the bottom.

Notes on the Source column:
- **rebroadcast** = the Zeus2 re-emits processed data it received; not an original sensor.
- **when navigating** = only present while the Zeus2 is actively steering a route/goto.
- The **autopilot** (AP16/AC20) is bridged to N2K via the AT15/SimNet, so its **compass heading reaches the bus** (see the `127250` row). The **AT15** then converts modern bus data back to 0183 to feed the IS15 heads (depth/wind) — a bridge, not a source.

## PGN → Sources

| PGN | Name | Source(s) |
|---|---|---|
| `128267` | Water Depth | P79S, DST810; Zeus2 (rebroadcast) |
| `128259` | Speed, Water Referenced (STW) | DST810; Zeus2 (rebroadcast) |
| `128275` | Distance Log | DST810 |
| `127257` | Attitude (heel / trim) | DST810; Core 2 |
| `127250` | Vessel Heading | **AC20 autopilot compass** (confirmed — reaches N2K via the SimNet bridge); Zeus2 / Core 2 may rebroadcast (*TBC*) |
| `127237` | Heading/Track Control | Zeus2 (capable; AP16 not on the bus) |
| `130306` | Wind Data | WindyPlug (CV7); Zeus2 (rebroadcast) |
| `130316` | Temperature, Extended Range | DST810 (water temp) |
| `130314` | Actual Pressure | WindyPlug (barometer) |
| `130311` | Environmental Parameters | WindyPlug (air temp / pressure) |
| `129025` | Position, Rapid Update | XB-8000, Core 2; Zeus2 (rebroadcast) |
| `129026` | COG & SOG, Rapid Update | XB-8000, Core 2; Zeus2 (rebroadcast) |
| `129029` | GNSS Position Data | XB-8000, Core 2 |
| `129540` | GNSS Sats in View | XB-8000 |
| `129283` | Cross Track Error | Zeus2 (when navigating) |
| `129284` | Navigation Data | Zeus2 (when navigating) |
| `129285` | Navigation – Route/WP Information | Zeus2 (when navigating) |
| `129038` | AIS Class A Position Report | XB-8000, IC-M506 |
| `129039` | AIS Class B Position Report | XB-8000 (incl. own vessel), IC-M506 |
| `129040` | AIS Class B Extended Position Report | XB-8000, IC-M506 |
| `129041` | AIS Aids to Navigation (AtoN) Report | XB-8000, IC-M506 |
| `129793` | AIS UTC and Date Report | XB-8000, IC-M506 |
| `129794` | AIS Class A Static & Voyage Data | XB-8000, IC-M506 |
| `129809` | AIS Class B "CS" Static Data, Part A | XB-8000 (incl. own vessel), IC-M506 |
| `129810` | AIS Class B "CS" Static Data, Part B | XB-8000 (incl. own vessel), IC-M506 |
| `129802` | AIS Safety Related Broadcast | XB-8000 |
| `129808` | DSC Call Information | IC-M506 |
| `129799` | Radio Frequency / Mode / Power | IC-M506 |

*Two independent sources of Water Depth (`128267`) — the P79S and DST810 — is the reason a dumb gateway like the iKonvert can't be told which to use.*

## Source devices

| Model | Name | Description |
|---|---|---|
| P79S | Aft Depth | Airmar P79S in-hull smart depth transducer (N2K) |
| DST810 | Fwd Depth/Speed/Temp | Airmar DST810 smart triducer — depth, speed-through-water, water temp, heel/trim |
| CV7 / WindyPlug | Wind | LCJ Capteurs CV7 ultrasonic wind sensor via the WindyPlug 0183→N2K gateway; WindyPlug also adds a barometer + air-temp sensor |
| Zeus2 | Chartplotter | B&G Zeus2 multifunction display / nav hub; rebroadcasts processed data and outputs nav/route data when navigating |
| XB-8000 | AIS / GPS | Vesper XB-8000 Class B AIS transponder + multiplexer + WiFi, with dedicated GPS |
| Core 2 | Sailing Computer | Orca Core 2 — N2K↔WiFi/Ethernet gateway with internal GPS + compass/attitude |
| IC-M506 | VHF / DSC | Icom IC-M506 VHF/DSC radio with built-in AIS receiver |

*Not shown as sources: the IS15 heads + Transceiver (Roblink/legacy, display-only) and the Furuno M821 radar (standalone). The **autopilot** (AP16/AC20) is bridged to N2K via the AT15/SimNet — it's a **heading source** (`127250`, above), and the AT15 also converts bus data back to 0183 to feed the IS15 (a bridge). The IC-M506 is a GPS **consumer** (reads position for DSC). The iKonvert has been removed.*
