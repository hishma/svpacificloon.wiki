The authoritative, living inventory of the NMEA 2000 network and attached devices. Built from device manuals and confirmed by boat tracing/testing. Items marked *TBC* still need confirmation.

*Companion topic docs: [Autopilot](https://github.com/hishma/svpacificloon/wiki/Autopilot) (autopilot detail + guardrails), [IS15 Revival](https://github.com/hishma/svpacificloon/wiki/IS15-Revival) (how the IS15 depth/wind was restored), [PGN Source Map](https://github.com/hishma/svpacificloon/wiki/PGN-Source-Map) (PGN → device map).*

---

## 1. Network at a glance

Pacific Loon runs a single **NMEA 2000 backbone** (SimNet is Navico's connector variant of N2K — electrically the same bus). The primary sensors, the chartplotter, the AIS transponder, and the GPS/gateway devices live on this bus. Two WiFi bubbles (Vesper + Orca) serve the iPads.

There are two **legacy** Simrad sub-systems, and — importantly — **they are bridged to the modern bus:**

- The **IS15 instrument system** — an **IS15 Transceiver** driving three IS15 cockpit heads (Wind, Multi, Combo) over Simrad **Roblink** (proprietary power+data). Its old analog depth transducer was replaced by the N2K DST810 (heads went dark). The heads now show **big-number depth (and wind)** again, fed from the modern N2K sensors through the **AT15** converter (see below and [IS15 Revival](https://github.com/hishma/svpacificloon/wiki/IS15-Revival)).
- The **autopilot** — an **AP16** control head + **AC20** computer + compass + rudder feedback + hydraulic drive, on Simrad's private **Robnet2** control network. The AP16 head also has a **SimNet** side. It is **not steerable by the Zeus2** (the old AC20 won't take N2K track control). See [Autopilot](https://github.com/hishma/svpacificloon/wiki/Autopilot).

**The AT15 (SimNet ↔ NMEA 0183 converter, IS15-specific, P/N 24005944) is the link that ties it all together**, and it's now doing real work:

- Its **SimNet side** is on the autopilot's SimNet segment, which is **bridged to the modern N2K backbone** (confirmed — see below).
- Its **0183 side** (a fixed cable through the bulkhead) feeds an IS15 head's **NMEA #4** port.
- So the AT15 pulls modern N2K sensor data off the (bridged) SimNet, converts it to NMEA 0183, and delivers it to the IS15 heads. **This is now how the IS15 gets depth and wind** — no separate gateway, reusing wiring already in the boat.

> **Confirmed (was the priority open question): the autopilot's SimNet IS bridged to the modern N2K backbone.** A SimNet cable ties the autopilot SimNet segment to the N2K bus. Proof: the AT15 depth test succeeded — modern N2K depth reached the IS15 through the AT15, which is only possible if that data is on the SimNet. **This bridge is now load-bearing** (it carries depth/wind to the IS15) — do not remove it.

> **History note:** an earlier revision briefly (and wrongly) called the converter an *AT10* — a manual downloaded in error; there was never an AT10 aboard. And an interim **iKonvert** was used to feed IS15 depth before the AT15 path was proven; the iKonvert has since been **removed** as redundant.

There is also a **standalone Furuno M821 radar** — its own display, scanner, and power, not connected to any other system.

**How the IS15 heads get their data now:**

```
N2K sensors (DST810/P79 depth, CV7 wind, speed, heading)
   → NMEA 2000 backbone
   → SimNet↔N2K bridge (confirmed, load-bearing)
   → AT15  (SimNet → NMEA 0183 conversion)
   → existing 0183 cable through the bulkhead → IS15 head #4 (listener)
   → repeated over Roblink to the other IS15 heads
```

The AT15 converts (per its spec sheet): **`DPT` depth (1 Hz), `MWV` apparent wind (4 Hz), `HDG`/`HDT` heading (4 Hz), `VHW` speed (1 Hz)**, plus nav sentences. **Confirmed on the boat:** depth ✓, wind ✓ (smoother than the old iKonvert feed). Speed unverified until under way; water temp does **not** come through this interface (minor). Depth shows source `NMEA` (a single source; not individually selectable in practice — acceptable).

**Data flow, simplified:**

```
Sensors (depth, speed, wind)  ─┐
AIS transponder + GPS         ─┤
                               ├─►  NMEA 2000 backbone  ─►  B&G Zeus2 (nav hub / display)
GPS / compass (Orca)          ─┤
                               ┘

NMEA 2000 backbone ─► Vesper XB-8000 ─► WiFi ─► iPads (WatchMate)
NMEA 2000 backbone ─► Orca Core 2    ─► WiFi ─► iPads (Orca app)

NMEA 2000 backbone ─(SimNet bridge)─► autopilot SimNet ─► AT15 ─(0183)─►
                                        IS15 head #4 ─(Roblink)─► IS15 heads (depth + wind)

Autopilot control loop (Robnet2 — private, NOT on the N2K bus):
   AP16 head ─(Robnet2)─ AC20 computer ─ compass / rudder fb / HLD350 drive
   AP16 head ─(SimNet, J3)─ AT15 ;  (SimNet, J4)─ WR20 wireless remote (dead)
```

> ⚠️ **Diagrams:** the four companion SVGs embedded through this document are **known-stale** — they predate the boat tracing and show a legacy-branch picture that isn't how it's wired. Trust this document over the diagrams until they're redrawn. Topology below; physical backbone in §2, legacy branch in §3, DC power in §5.

![Pacific Loon NMEA 2000 network topology](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Instruments/pacific-loon-network-topology.svg)

---

## 2. Physical locations

Pacific Loon is a 34′ sailboat. Where each item lives:

| Zone | Items |
|---|---|
| **Nav station (below, starboard side)** | B&G Zeus2, IC-M506 VHF, Vesper XB-8000, Orca Core 2, **AC20 autopilot computer**, 12V DC panel, the N2K backbone, the WindyPlug (CV7 mast cable lands here), an IS15 fuse block, and the **SimNet↔N2K bridge connector** (ties the autopilot SimNet to the backbone) |
| **Cockpit — port side, by the companionway** | IS15 Wind, IS15 Multi, IS15 Combo (heads), AP16 head, and the **AT15 converter** (*TBC* exact spot — 0183 cable through the bulkhead to an IS15 #4, SimNet side to the autopilot SimNet) |
| **IS15 Transceiver** | separate box, location *TBC* (behind a panel) — powers the heads over Roblink |
| **Masthead** | CV7 wind sensor, IC-M506 VHF antenna |
| **Keel — forward** | DST810 (depth/speed/temp) |
| **Keel — aft** | P79S (depth) |
| **Radar mast (stern)** | Vesper external GPS antenna, AIS/VHF antenna, Furuno M821 radome/scanner |
| **Helm (cockpit)** | Furuno M821 radar display |

The **nav station is the hub** — the modern network, its power, the WindyPlug, and the SimNet bridge converge there. The two depth sensors are **separated fore-and-aft** (DST810 forward, P79S aft).

The backbone as drawn, terminator to terminator (`pacific-loon-n2k-physical.svg` — ⚠️ stale; the table above is authoritative):

![Pacific Loon NMEA 2000 physical backbone](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Instruments/pacific-loon-n2k-physical.svg)

---

## 3. Device inventory

### Sensors

**Airmar P79S — Depth transducer (NMEA 2000 variant)**
*Manuals: [P79S](https://github.com/hishma/svpacificloon/blob/main/manuals/Airmar%20P79S.pdf) · [installation](https://github.com/hishma/svpacificloon/blob/main/manuals/Airmar%20P79S%20Installation.pdf)*
In-hull depth-only transducer with integrated N2K digitizer. Native Micro-C. Broadcasts Water Depth (PGN 128267). Power 9–16 VDC, <200 mA. **LEN 4.** No speed or temperature. Independent of the DST810 (separate hull location). **Location:** keel, aft.

**Airmar DST810 — Smart multisensor (triducer)**
*Manuals: [DST810](https://github.com/hishma/svpacificloon/blob/main/manuals/DST810.pdf) · [Airmar DST810](https://github.com/hishma/svpacificloon/blob/main/manuals/airmar-DST810.pdf)*
Thru-hull, retractable. Native NMEA 2000, Micro-C. Provides **depth, speed-through-water, water temperature, and attitude (heel/trim)**. Broadcasts 128267 (depth), 128259 (speed), 130310/311/312 & 130316 (temp), 127257 (attitude), 128275 (log). Airmar CAST app (Bluetooth). Power 9–16 VDC, <200 mA. **LEN 3.** Replaced the IS15 system's old analog depth transducer. **Location:** keel, forward.

**LCJ Capteurs CV7 + WindyPlug — Ultrasonic wind sensor + N2K interface**
*Manuals: [CV7 user manual (EN)](https://github.com/hishma/svpacificloon/blob/main/manuals/LCJ-Capteurs_UserManual-CV7_ENG_18012021.pdf) · [installation (FR-EN)](https://github.com/hishma/svpacificloon/blob/main/manuals/Notice%20d%27installation%20et%20d%27utilisation%20des%20girouettes%20an%C3%A9mom%C3%A8tres%20LCJ%20Capteurs%20CV7%20%28FR-EN%29.pdf)*
CV7 is a solid-state ultrasonic wind vane/anemometer (apparent wind), natively **NMEA 0183**; it reaches the N2K bus through the **WindyPlug** (0183→N2K gateway), which also adds a barometer + air-temp sensor. Puts wind (130306) + barometric pressure on the bus. **LEN 1.** **Location:** CV7 at the masthead; WindyPlug at the nav station.

### Navigation, AIS, gateways

**B&G Zeus2 — Chartplotter / MFD (navigation hub)**
*Manuals: [installation](https://github.com/hishma/svpacificloon/blob/main/manuals/Zeus2/ZEUS2_IM_EN_988-10604-002_w%20%281%29.pdf) · [operation](https://github.com/hishma/svpacificloon/blob/main/manuals/Zeus2/Zeus2-OM_EN_988-10599-004_w.pdf) · [software addenda by version](https://github.com/hishma/svpacificloon/blob/main/manuals/Zeus2)*
The primary display and nav hub. NMEA 2000 (SimNet) + NMEA 0183.
- *Receives:* AIS, wind, depth, environmental, direction, GNSS, waypoint/route data.
- *Transmits:* 127237 (heading/track control), 127250 (vessel heading), 128267, 128259, 129025/026/029, 129283/284/285, 130306, and more.
- Capable of outputting track-control PGNs, but the old AC20 pilot won't accept N2K track control, so it can't steer it.
- **Power:** Circuit 3 via its own power wire (not a bus LEN load).

**Vesper XB-8000 — Class B AIS transponder + gateway + WiFi**
*Manuals: [XB-8000 install guide](https://github.com/hishma/svpacificloon/blob/main/manuals/Vesper%20XB-8000_InstallGuide.pdf) · [WatchMate iOS guide](https://github.com/hishma/svpacificloon/blob/main/manuals/Vesper%20WatchMate_Guide_iOS_180814.pdf) · [settings screenshots, 2021](https://github.com/hishma/svpacificloon/blob/main/manuals/Vesper%20AIS%20settings%20%28old%29)*
Full transmit + receive Class B AIS, plus a multiplexer/gateway (N2K ↔ 0183 ↔ USB ↔ WiFi). Firmware 5.16.
- **Dedicated external GPS antenna** (Class B rule). Puts position on the bus (129025/026/029/540).
- 0183 ports: **OUT** 38400 baud (AIS), **IN** 4800 baud (heading sensor). *0183-in → N2K re-broadcast unconfirmed (moot now).*
- **WiFi:** AP mode (SSID VesperXB-xxxxxx, ≤5 devices, 192.168.15.1:39150) or Client. WatchMate.
- Power: own fused 10–32 VDC feed, ~3W — **self-powered, not a bus LEN load.**
- **Location:** unit at the nav station; antennas on the stern radar mast.

**Orca Core 2 — Sailing computer + N2K↔WiFi/Ethernet gateway**
*Manuals: [Orca guide](https://github.com/hishma/svpacificloon/blob/main/manuals/Orca/orca-guide%2B02_03_2026.pdf) · [Core 2 installation](https://github.com/hishma/svpacificloon/blob/main/manuals/Orca/How%20do%20I%20install%20the%20Orca%20Core%202%3F%20%7C%20Orca%20Help%20Center.pdf)*
Bridges N2K to the Orca app over WiFi. Internal GPS + compass/attitude + sailing-computer features. Bus-powered (~200 mA → **LEN 4**). *Whether it broadcasts heading (127250) to N2K: TBC.* **Location:** nav station.

**Icom IC-M506 — VHF/DSC radio with AIS receiver**
*Manuals: [M506 manual](https://github.com/hishma/svpacificloon/blob/main/manuals/Icom%20M506%20VHF%20Manual.pdf) · [NMEA 2000 supplement](https://github.com/hishma/svpacificloon/blob/main/manuals/Icom%20M506%20VHF%20NMEA2000.pdf)*
VHF/DSC with a built-in AIS receiver (receive-only). NMEA 2000 + 0183. GPS **consumer** (for DSC), not a source. Transmits received AIS targets, DSC (129808), radio freq/mode/power (129799). **Power:** own supply on C2; LEN 0 (data-only). **Location:** unit at nav station; antenna at masthead.

### Legacy — IS15 instrument system

**IS15 Transceiver — instrument-system hub**
*Manuals: [IS15 general](https://github.com/hishma/svpacificloon/blob/main/manuals/Simrad%20IS15%20General%20Manual.pdf) · [instruments](https://github.com/hishma/svpacificloon/blob/main/manuals/Simrad%20IS15%20Instruments.pdf) · [setup](https://github.com/hishma/svpacificloon/blob/main/manuals/Simrad%20IS15%20setup.pdf) · [wind](https://github.com/hishma/svpacificloon/blob/main/manuals/Simrad%20IS15%20wind.pdf) · [sentence list](https://github.com/hishma/svpacificloon/blob/main/manuals/Simrad%20IS15%20Sentence%20List.pdf)*
Analog transducers wired in (depth TB3, speed/temp TB2); it digitized them and drives the heads over **Roblink** (power+data). **No NMEA port** — NMEA 0183 lives only on the heads (connector #4). Its depth-transducer input is now **vacant** (old sounder → replaced by the N2K DST810). It still **powers the heads over Roblink**. **Self-powered; not an N2K bus load.** **Location:** *TBC* (box behind a panel).

**AT15 converter — SimNet ↔ NMEA 0183 (IS15-specific), P/N 24005944** — *the active depth/wind bridge*
- **0183 side:** the **fixed cable through the bulkhead** → spliced to an IS15 head's **NMEA #4** port. This is the live feed carrying depth + wind to the heads.
- **SimNet side:** a port on the **autopilot's SimNet**, which is **bridged to the modern N2K backbone.**
- It converts modern N2K sensor data (from the bridged SimNet) to NMEA 0183 for the IS15: **`DPT` depth, `MWV` apparent wind (4 Hz), `HDG`/`HDT` heading, `VHW` speed**, + nav. Confirmed feeding depth + wind on the boat.
- Powered from SimNet; not a modern-bus LEN load in its own right. **Location:** cockpit, *TBC*.

**Simrad IS15 cockpit heads (×3)**
Flush-mounted, display-only, each with a self-configuring NMEA 0183 port on **connector #4** (the fed head is set to **listener**):
- **IS15 Wind** — wind display; now showing apparent wind via the AT15 (smoother than the old iKonvert feed).
- **IS15 Multi** / **IS15 Combo** — text data heads; showing **big-number depth**.
Fed via the **AT15 → head #4 → Roblink** path above. The IS15 accepts `DPT`/`MWV`; depth and wind confirmed working. Water temp isn't delivered on this interface (minor). **Location:** cockpit, port side by the companionway.

`pacific-loon-legacy-branch.svg` — ⚠️ **the most wrong of the four diagrams.** It shows the pre-tracing guess at the legacy branch, before the AT15 path was found and proven. Kept only to show what was superseded; the text above is what's actually wired.

![Pacific Loon legacy branch](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Instruments/pacific-loon-legacy-branch.svg)

### Legacy — Autopilot (summary; full detail in [Autopilot](https://github.com/hishma/svpacificloon/wiki/Autopilot))

**Simrad AP16 head + AC20 computer**
*Manuals: [AP16](https://github.com/hishma/svpacificloon/blob/main/manuals/Simrad%20AP16%20Manual.pdf) · [HLD350 MK2 drive](https://github.com/hishma/svpacificloon/blob/main/manuals/simrad_hld350_mk2.pdf) · [SimNet installation](https://github.com/hishma/svpacificloon/blob/main/manuals/Simrad-SimNet-Installation-Manual-bys.pdf)*
A self-contained pilot on **Robnet2** (AP16 head ↔ AC20 ↔ compass ↔ rudder feedback ↔ HLD350 drive) — steers by its own compass in AUTO. AP16 head ports: **J1/J2 = Robnet2** (J1 → AC20; J2 spare), **J3/J4 = SimNet** (J3 → AT15; J4 → **WR20** wireless remote, **dead**). Its **SimNet side is bridged to the modern N2K bus** (so its heading is on the bus and reaches the IS15 via the AT15) — but the Zeus2 still can't **steer** the old AC20. Milestone 2 replaces the AC20 (→ NAC-2). Draws nothing from the N2K bus as a LEN load (self-powered). **Location:** AP16 head + AT15 in the cockpit; AC20 at the nav station.

### Standalone radar

**Furuno M821 — Radar (standalone)**
*Manual: [Furuno M841 MK2](https://github.com/hishma/svpacificloon/blob/main/manuals/Furuno%20M841%20MK2%20manual.pdf) — ⚠️ **model mismatch**: this doc is for the **M841**, the boat is documented as an **M821**. Confirm which is aboard (see §7).*
Older self-contained radar, 17″ radome. Own display, scanner, power — **not integrated with anything.** **Power:** own breaker (Circuit 5).

### Clients

**iPads** — via WiFi. Two gateways: **Vesper XB-8000** (WatchMate) and **Orca Core 2** (Orca app). Both may be live at once. *Daily-use app(s): TBC.*

---

## 4. LEN / power budget

NMEA 2000 devices draw from the bus; total LEN must stay within supply capacity (~50–100 LEN). Self-powered devices don't count.

| Device | LEN | Notes |
|---|---|---|
| Airmar P79S | 4 | confirmed |
| Airmar DST810 | 3 | confirmed |
| CV7 / WindyPlug | 1 | confirmed |
| Orca Core 2 | 4 | bus-powered, ~200 mA peak |
| IC-M506 | 0 (bus) | self-powered (C2), data-only |
| B&G Zeus2 | 0 (bus) | own power wire on C3, data-only |
| Vesper XB-8000 | 0 (bus) | self-powered |
| IS15 system (Transceiver + heads) | 0 (bus) | self-powered; Roblink, not on N2K |
| Autopilot (AP16/AC20/AT15) | 0 (bus) | Robnet2 + SimNet (bridged to N2K); self-powered, not a bus LEN load |
| **Total (bus-powered)** | **~12** | P79S 4 + DST810 3 + WindyPlug 1 + Orca 4 |

*(The iKonvert, previously LEN 1, has been removed.)* Against a backbone handling ~50–100 LEN, ~12 is very comfortable (~15% of capacity).

**Actual current draw (bus-powered subset):** ~12 LEN × 50 mA ≈ **0.6 A** at 9V, or **~0.5 A at the ~12V bus** (≈6 W) — about **0.5 Ah/hour**. Self-powered items (Zeus2, Vesper, M506, IS15 Transceiver) and the radar/autopilot are separate loads.

---

## 5. DC power distribution

Five independent circuits from the 12V panel. The diagram below is `pacific-loon-power-distribution.svg` — ⚠️ **stale**; the table is authoritative.

![Pacific Loon DC power distribution](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Instruments/pacific-loon-power-distribution.svg)

| Circuit | Feeds |
|---|---|
| **C1 — AIS** | Vesper XB-8000 + its external GPS |
| **C2 — VHF** | IC-M506 |
| **C3 — Instruments** | N2K backbone power, B&G Zeus2, and — *to verify* — the **IS15 Transceiver** (which powers the heads over Roblink) and the AP16 head |
| **C4 — AP computer** | The **AC20** autopilot computer / drive |
| **C5 — Radar** | Furuno M821 |

**Failure modes:**
- **C1 down** → lose AIS transmit + Vesper GPS.
- **C2 down** → lose VHF.
- **C4 down** → lose autopilot drive (rudder control); instruments stay up.
- **C5 down** → lose radar (no other effect).
- **C3 down** → lose the whole N2K bus (all sensors, plotter) and — if on C3 as assumed — the IS15 system and AP16 head. Because IS15 depth/wind now rides the N2K bus → SimNet bridge → AT15, a **C3 trip also darkens the IS15 heads.** Orca GPS + iPad WiFi drop too.

**C3 is the big single-point dependency.** (AP16 head / AC20 power split: assumed head-on-C3, computer-on-C4 — to verify.)

---

## 6. Redundancy & "who's authoritative"

- **Depth (128267):** **P79S**, **DST810**, and the **Zeus2** (rebroadcast). Two independent transducers = real redundancy, both confirmed live. The IS15 shows depth source `NMEA` (one source; SimNet supports source selection in principle, but in practice it just reports one — acceptable). Decide a primary and set offsets on the consumers (see [PGN Source Map](https://github.com/hishma/svpacificloon/wiki/PGN-Source-Map)).
- **GPS / position:** **Vesper XB-8000** (dedicated GPS) and **Orca Core 2** (internal GPS). IC-M506 is a consumer.
- **AIS:** **Vesper** (full transponder) and **IC-M506** (receive-only). Check the Zeus2 source setting to avoid double-plotting.
- **Wind:** single source — CV7/WindyPlug. Now also displayed on the IS15 via the AT15 (apparent wind, 4 Hz).
- **Heading:** the **AC20 compass** is the boat's heading source, and — via the bridged SimNet — its heading is **on the N2K bus** and reaches the IS15 through the AT15. (Whether the Orca also broadcasts heading: TBC.)
- **WiFi:** two bubbles — Vesper (WatchMate) and Orca.
- **Autopilot:** bridged to N2K for **data** (heading), but the plotter can't **steer** the old AC20. Milestone 2 (NAC-2) brings native plotter control.

---

## 7. Open items to confirm

- **AT15 / IS15 Transceiver locations** and the Transceiver's power circuit (assumed C3).
- **AP16 head / AC20 power split** — assumed head-on-C3, computer-on-C4; verify.
- **Compass type** on the AC20 (RFC35 fluxgate vs RC36 rate).
- **IS15 speed** — confirm it displays under way (via the AT15's `VHW`).
- **Does the Orca broadcast heading (127250)?** — for `pgn-sources` accuracy (the AC20 is the confirmed heading source either way).
- **iPad apps in daily use** (WatchMate vs Orca).
- **Backbone physical:** device order along the trunk, exactly two terminators, single power injection.
- **Radar model — M821 or M841?** This document says **M821** throughout, but the only radar manual on file is for the **Furuno M841 MK2**. One of the two is wrong. Read the label on the display at the helm. (Same shape as the AT10/AT15 mix-up: a manual downloaded for the wrong model is easy to mistake for evidence.)

*Resolved this round: the SimNet↔N2K bridge (confirmed), IS15 depth (via AT15), and the IS15 wind loose end (wind now displays via the AT15).*

---

*Living document — keep in sync with the topic docs. The SVG diagrams are stale pending a redraw.*
