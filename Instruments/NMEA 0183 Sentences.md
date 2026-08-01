Quick glossary of NMEA 0183 sentence codes. The **PL** column marks ones in play on Pacific Loon (AT15 output, IS15 input, AIS, autopilot).

## How to read a sentence

```
$ttSSS,field,field,...*hh<CR><LF>
  $      start
  tt     TALKER id (who sent it) — see list at bottom
  SSS    SENTENCE code (what the data is) — the tables below
  *hh    checksum
```

Example: `$SDDPT,12.3,0.5,*hh` = a depth sounder (`SD`) sending Depth (`DPT`).

Match on the **3-letter sentence code**, not the talker — depth can arrive as `$SDDPT` (sounder) or `$IIDPT` (instrument system).

---

## Depth

| Code | PL | Name | Meaning |
|---|:---:|---|---|
| `DPT` | ✓ | Depth of water | Depth relative to transducer, plus offset. The one the AT15 sends and the IS15 prefers. |
| `DBT` | ✓ | Depth Below Transducer | Raw depth from the transducer face. |
| `DBK` | | Depth Below Keel | |
| `DBS` | | Depth Below Surface | Depth from the waterline. |

## Speed & Log

| Code | PL | Name | Meaning |
|---|:---:|---|---|
| `VHW` | ✓ | Water speed and heading | Speed through water (STW). |
| `VLW` | ✓ | Distance travelled through water | Log / trip. |
| `VTG` | ✓ | Track made good & ground speed | COG and SOG. |
| `VBW` | | Dual ground/water speed | |

## Wind

| Code | PL | Name | Meaning |
|---|:---:|---|---|
| `MWV` | ✓ | Wind Speed and Angle | Apparent **or** true (a field flags `R` or `T`). The wind sentence the AT15 sends and the IS15 reads. |
| `MWD` | | Wind Direction and Speed | True wind, referenced to north. |
| `VWR` | | Relative (apparent) wind | Angle + speed — older style. |
| `VWT` | | True wind | Angle + speed — older style. |

## Heading / Attitude / Steering

| Code | PL | Name | Meaning |
|---|:---:|---|---|
| `HDG` | ✓ | Heading, magnetic | With deviation and variation. |
| `HDT` | | Heading, True | |
| `HDM` | | Heading, Magnetic | Deprecated — use `HDG`. |
| `THS` | | True Heading and Status | |
| `ROT` | ✓ | Rate Of Turn | |
| `RSA` | ✓ | Rudder Sensor Angle | |
| `HSC` | | Heading Steering Command | Commanded heading. |
| `XDR` | | Transducer Measurements | Generic — pitch/roll, temp, pressure… |

## Position / GPS / Time

| Code | PL | Name | Meaning |
|---|:---:|---|---|
| `RMC` | ✓ | Recommended Minimum GNSS data | Position, SOG, COG, date, time — the "everything you need" fix. |
| `GGA` | | GPS Fix Data | Position, fix quality, satellites, altitude. |
| `GLL` | | Geographic Position | Lat/long + time. |
| `GNS` | | GNSS Fix Data | Multi-constellation. |
| `GSA` | | GNSS DOP and active satellites | |
| `GSV` | | GNSS Satellites in View | |
| `ZDA` | | Time and Date | UTC. |
| `DTM` | | Datum reference | |
| `GST` | | GNSS pseudorange error statistics | |

## Navigation / Waypoints / Route

| Code | PL | Name | Meaning |
|---|:---:|---|---|
| `APB` | ✓ | Autopilot Sentence "B" | Heading/track to steer to a waypoint. |
| `APA` | | Autopilot Sentence "A" | Older version of `APB`. |
| `RMB` | ✓ | Recommended Minimum Navigation | Data for steering to a waypoint. |
| `XTE` | ✓ | Cross-Track Error, measured | |
| `XTR` | | Cross-Track Error, dead-reckoned | |
| `BOD` | | Bearing, Origin to Destination | |
| `BWC` | | Bearing & distance to waypoint | Great Circle. |
| `BWR` | | Bearing & distance to waypoint | Rhumb line. |
| `BWW` | | Bearing, Waypoint to Waypoint | |
| `WPL` | | Waypoint Location | Lat/long of a waypoint. |
| `RTE` | | Route | List of waypoints. |
| `ZTG` | | Time To Go | To destination waypoint. |
| `WCV` | | Waypoint Closure Velocity | VMG toward the mark. |

## Environment (temperature / pressure / weather)

| Code | PL | Name | Meaning |
|---|:---:|---|---|
| `MTW` | ✓ | Mean Temperature of Water | The water-temp sentence. *(Not reaching the IS15 — the DST810 sends temp on a newer N2K PGN.)* |
| `MTA` | | Air Temperature | |
| `MDA` | ✓ | Meteorological Composite | Barometric pressure + air/water temp + wind, bundled. The interim iKonvert emitted this; it is not among the sentences the AT15 converts, and water temp does not reach the IS15. |
| `MMB` | | Barometric pressure | |
| `MHU` | | Relative humidity | |

## AIS / DSC / Radar

| Code | PL | Name | Meaning |
|---|:---:|---|---|
| `VDM` | ✓ | AIS VHF Data-link Message | A received AIS report (other vessels). |
| `VDO` | ✓ | AIS VHF Data-link Own-vessel | Your own transmitted AIS report. |
| `DSC` | ✓ | Digital Selective Calling info | VHF DSC. |
| `DSE` | | Extended DSC | |
| `ABK` | | AIS addressed/broadcast acknowledgement | |
| `TTM` | | Tracked Target Message | Radar / ARPA. |
| `TLL` | | Target lat/long | |
| `RSD` | | Radar System Data | |
| `OSD` | | Own Ship Data | |

## System / Misc

| Code | PL | Name | Meaning |
|---|:---:|---|---|
| `TXT` | | Text transmission | Status/notes from a device. |
| `ALR` | | Set Alarm state | |
| `ACK` | | Acknowledge Alarm | |

---

## Talker IDs (the two letters right after `$`)

| ID | Source | ID | Source |
|---|---|---|---|
| `GP` | GPS | `GN` | GNSS (combined) |
| `GL` | GLONASS | `HC` | Magnetic compass |
| `HE` | Gyro (north-seeking) | `SD` | Depth sounder |
| `VW` | Water-speed sensor | `VD` | Velocity sensor |
| `WI` | Weather instrument | `YX` | Transducer |
| `II` | Integrated Instrumentation | `IN` | Integrated Navigation |
| `EC` | ECDIS | `AI` | AIS |
| `AG` / `AP` | Autopilot | `CD` | DSC/VHF radio |
| `RA` | Radar | `P..` | Proprietary (e.g. `$PSTOK` = Simrad) |

The talker id says **who** is talking, not **what** the data is — so match on the sentence code, not the talker.
