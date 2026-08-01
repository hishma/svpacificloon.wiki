Reference for the Simrad AP16 / AC20 autopilot: its components, data architecture, how its data is handled today, and — most importantly — **the rules for keeping it working correctly as other electronics change around it.**

The autopilot is a **safety-critical, self-contained system**. Most of it lives on its own private network and shares nothing with the rest of the boat. The risk isn't that it's fragile — it's that a well-meaning change *elsewhere* (a bus tie-in, a SimNet edit, a device removal) quietly degrades it. This doc exists to prevent that.

*Companion: `autopilot-data-field-check.txt` (the at-the-boat trace checklist). Items marked **TBC** still need confirmation at the boat.*

---

## 1. Components

| Part | Model | Role | Network | Location |
|---|---|---|---|---|
| Control head | **AP16** | user interface / display | Robnet2 + SimNet | cockpit (port, by companionway) |
| Computer | **AC20** | the brain: steering logic, drives the ram | Robnet2 + 2× NMEA 0183 (+ SimNet) | nav station |
| Heading compass | RFC35 fluxgate *or* RC36 rate — **TBC** | heading source | Robnet2 | TBC |
| Rudder feedback | RF300-class — **TBC** | tells the AC20 the rudder position | Robnet2 | at the rudder |
| Drive | **Simrad HLD350 MK2** hydraulic linear (rebuilt) | moves the rudder | — | steering gear |
| Wireless remote | **WR20** | remote control | SimNet (J4) | **DEAD — doesn't work** |

The compass is *the most important part of the system* — heading quality determines steering quality.

**Manuals:** [AP16](https://github.com/hishma/svpacificloon/blob/main/manuals/Simrad%20AP16%20Manual.pdf) (the AC20 is documented inside it — see §3.20–3.23 for the NMEA ports) · [HLD350 MK2 drive](https://github.com/hishma/svpacificloon/blob/main/manuals/simrad_hld350_mk2.pdf) · [SimNet installation](https://github.com/hishma/svpacificloon/blob/main/manuals/Simrad-SimNet-Installation-Manual-bys.pdf) — the SimNet bus this pilot shares with the AT15.

---

## 2. Architecture — two layers (keep these straight)

### 2.1 The control core — Robnet2 (private)

This is the steering loop. **Robnet2 is Simrad's proprietary autopilot network — NOT NMEA 2000, not shared with anything.**

```
        AP16 head ──┐
   heading compass ─┼── AC20 computer ── drive (HLD350)
   rudder feedback ─┘
```

Everything here talks over Robnet2. This loop is what holds a course in AUTO mode, and it needs **nothing** from the rest of the boat. **If any of these links is interrupted, the autopilot stops working.**

### 2.2 The external bridges (optional data sharing)

The AC20/AP16 can *optionally* share data with instruments/plotters through:

| Interface | Direction | Carries |
|---|---|---|
| **SimNet** | both | pilot status, heading, data sharing (SimNet = electrically N2K) |
| **NMEA 0183 Port 1** (TX1 / RX1) | out / in | TX1: heading out; **RX1: nav in (plotter `APB` → NAV mode)** |
| **NMEA 0183 Port 2** (TX2 / RX2) | out / in | **TX2: continuous heading (`HDG`/`HDT`, 10 Hz) + rudder (`RSA`, 5 Hz)**; RX2: NMEA compass in |
| Radar Clock/Data | out | to Simrad/Furuno radars |

**Port 2 TX2 is a ready-made, always-on heading source.** Tapping an *output* is passive — it cannot affect steering.

---

## 3. Connection detail

### AP16 head — 4 ports (left → right)

| Port | Connector | Type | Goes to |
|---|---|---|---|
| 1 | J1 | **Robnet2** | the AC20 computer (control link) — *TBC, but the only thing J1 goes to* |
| 2 | J2 | **Robnet2** | empty (spare) |
| 3 | J3 | **SimNet** | the AT15 |
| 4 | J4 | **SimNet** | WR20 wireless remote (dead) |

*(Robnet2 connectors are blue; SimNet connectors are yellow. Never mix them.)*

### AC20 NMEA ports (from AP16 manual §3.20–3.23)

- **Port 1** — Main PCB: `TX1+/TX1−` output (heading to IS15/radar listeners); `RX1+/RX1−` input (a NAV receiver/plotter → NAV mode).
- **Port 2** — Power PCB: `TX2+/TX2−` output = **continuous heading + rudder**; `RX2+/RX2−` input = NMEA compass.

### AT15 — SimNet ↔ NMEA 0183 bridge (for the IS15)

- **0183 side:** the **fixed cable through the bulkhead**, spliced into an IS15 head's NMEA port **#4** (set to listener). **Live** — this is the feed carrying depth and wind to the heads.
- **SimNet side:** a **port/connector** → toward AP16 head **J3** and the SimNet run that reaches the N2K backbone (see §4). Live.
- It converts modern N2K sensor data off the bridged SimNet into NMEA 0183 for the IS15: **`DPT` depth, `MWV` apparent wind (4 Hz), `HDG`/`HDT` heading, `VHW` speed**, plus nav sentences. Depth and wind are confirmed working on the boat.

> **Both sides are load-bearing.** An earlier revision of this section described the 0183 side as disconnected and dangling, with the IS15 fed by the interim iKonvert. That is out of date: the iKonvert was **removed**, and the AT15 path is what restored IS15 depth and wind. See [IS15 Revival](https://github.com/hishma/svpacificloon/wiki/IS15-Revival) and §5 rule 3.

---

## 4. How the autopilot data is handled *today*

**The control core is private; the SimNet side is bridged to N2K — confirmed.** The pilot steers purely on its **Robnet2 control core** (compass, AUTO) — that part shares nothing. But its **SimNet side is bridged to the modern N2K backbone** (confirmed): a SimNet cable ties the autopilot SimNet to the N2K bus. The proof is that the **IS15 now shows modern depth and wind through the AT15** — data that can only reach the AT15 if it's on the SimNet. So the pilot is **data-connected to N2K**, not the isolated island it first looked like.

**This makes the bridge load-bearing.** The IS15 depth/wind feed rides `N2K → SimNet bridge → AT15 → IS15`. So the bridge isn't just an autopilot curiosity — **removing it would darken the IS15 heads.** See §5.

**Bridged for DATA ≠ steerable.** Even bridged, the Zeus2 still can't *steer* the old AC20 (control is separate). Heading **is** on the bus (the AT15 delivers `HDG` to the IS15, which is why IS15 wind now works). And the modern **CV7 wind and Zeus2 nav reach the autopilot's SimNet** — so WIND / NAV modes *may* now be feedable to the AC20 in a way they weren't before (TBC whether the AC20 actually uses them).

### Steering modes and what each needs

| Mode | Needs | Works today? |
|---|---|---|
| **AUTO** (compass) | internal compass only | **Yes** — self-sufficient |
| **NAV** (steer to route) | nav data (`APB`/XTE) from a plotter via RX1 or SimNet | *Maybe* — Zeus2 nav is now on the bridged SimNet; TBC if the AC20 uses it |
| **WIND** (wind vane) | apparent wind | *Maybe* — CV7 wind is now on the bridged SimNet; TBC if the AC20 uses it |
| **NoDrift** | GPS COG/SOG | *TBC* |

---

## 5. Keeping it working — do-no-harm rules

**These are the guardrails. Any electronics change should be checked against them.**

1. **Never disturb the Robnet2 control core.** Head ↔ AC20 ↔ compass ↔ rudder feedback ↔ drive. Interrupt any of these and the autopilot stops. Don't unplug, re-route, or "borrow" Robnet2 connectors.
2. **Reading an output is safe; feeding an input is not.** Tapping the AC20's heading **output** (Port 2 TX2) is passive and cannot affect steering. Feeding its **inputs** (RX1 nav, RX2 compass) *changes its behavior* — do that only deliberately, then **sea-trial it**.
3. **Don't remove the AT15 or the SimNet↔N2K bridge — they're load-bearing.** The AT15 is **not** vestigial: it feeds the IS15 its depth/wind, and the bridge is what carries that data to it. Cut either and the **IS15 heads go dark.** If you remove some *other* SimNet device (e.g. the dead WR20 remote), keep the bus correctly powered and **terminated** (two terminators, at the ends) — a mis-terminated bus causes intermittent faults and would take out IS15 depth.
4. **The autopilot's SimNet IS bridged to the modern N2K backbone** (confirmed, §4). Treat the two as *one bus*: a change on the N2K side reaches the pilot's SimNet, and vice versa. Watch bus loading/termination, **verify the pilot still behaves** after any bus change, and **don't add a second bridge point** (two ties between the same buses would create a loop).
5. **Protect the compass.** It's the heart of the system. Don't add magnetic or high-current sources near it. If you install gear nearby, **re-check heading accuracy** afterward.
6. **Sea-trial after any change that touches the pilot or its bus.** Confirm it holds a course, responds to commands, and the modes you use still work. Dockside "it powers up" is not enough.
7. **Keep interim changes reversible.** Milestone 2 replaces the AC20 + AP16 with a NAC‑2 + Precision‑9. Don't build anything now that you'd have to unwind then, or that creates a dependency on the old pilot.

---

## 6. Milestone 2 context

The **AC20 is an older-generation (AC-series, Robnet2) computer** — it predates the clean NMEA 2000 track control of the NAC‑2/NAC‑3. So plotter-steering-the-pilot isn't a native capability, and **Milestone 2 is a genuine replacement** (AC20 + AP16 → **NAC‑2 + Precision‑9 compass + Triton² keypad**, reusing the HLD350 drive) — see [Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/Electronics-Upgrade-Strategy). The dead wireless remote confirms the budget for a new **WR10** there.

Until then, anything we do with heading/nav should be **interim and reversible**, because the NAC‑2 puts heading on N2K natively and does route-steering properly and safely.

---

## 7. Open items to verify (see field-check for details)

- ✅ **SimNet bridge — RESOLVED: confirmed bridged.** The IS15 gets modern depth/wind through the AT15, which is only possible if the SimNet is tied to N2K. Load-bearing — see §5.
- ✅ **Heading on N2K — RESOLVED.** Heading is on the bus (the AT15 delivers `HDG` to the IS15; IS15 wind works).
- **AP16 Port 1 (J1) cable** lands at the AC20? (confirm the control link)
- **Which compass** — RFC35 fluxgate vs RC36 rate.
- **Do NAV / WIND modes function** — now that CV7 wind / Zeus2 nav are on the bridged SimNet, can the AC20 use them?
- **XB-8000 0183 wires** — are any landed on anything reaching the autopilot? (part of the nav-station cleanup)

---

*Autopilot reference in progress — confirm the open items at the boat and update. Treat every change elsewhere as "does this touch the pilot or its bus?" — if yes, apply §5.*
