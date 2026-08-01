A phased plan for evolving Pacific Loon's electronics toward a cruising-ready end state. Companion to the network overview and diagrams. All budgets assume **DIY installation** (owner labor), so cost ≈ parts.

---

## 1. End-state vision

The goal is a helm-centric, integrated system suited to long-term cruising, while preserving the always-on simplicity that makes the boat easy to sail day to day.

- **Chartplotter at the helm.** The B&G Zeus2 moves from the nav station (where it can't be seen underway) to the helm, where it's actually usable while sailing. It's already N2K-integrated and came with the boat, so the aim is to exploit it fully.
- **Integrated radar overlaying charts.** The aging standalone Furuno M821 is replaced with a modern B&G radar that connects to the Zeus2 and overlays on the chart — turning radar from an isolated island into part of the navigation picture, and freeing the helm spot the M821 display currently occupies.
- **iPad / Orca as the permanent portable layer.** Orca on the dedicated iPad Pro (plus iPhones) stays as install-free, go-anywhere chartplotting and instruments. This is deliberate, not a stopgap: it means the fixed helm plotter doesn't have to be visible from everywhere.
- **Autopilot upgraded and chartplotter-compatible.** The legacy AP16 is replaced with a modern B&G pilot (NAC-2 computer + Precision-9 compass + Triton² keypad control), so the plotter can steer the boat to a route. The existing, recently-rebuilt hydraulic drive is retained.
- **Legacy instruments retired, cutouts closed.** Once the modern pilot is in, the legacy IS15 heads are removed and the fiberglass cutouts (port side, under the dodger) are glassed over and faired — reclaiming that spot to lean against.

---

## 2. The milestones

Four phases, in a **fixed order**, each gated on the one before. The interim is happening now; the three numbered milestones follow one per off-season.

### Interim (now) — IS15 depth revival + documentation

Restore a big-number depth readout on a legacy IS15 head, fed from the modern N2K sensors via the owned iKonvert gateway. Keeps the valued always-on depth glance alive through the years-long interim. (See the separate IS15 revival plan.)

### Milestone 1 — Radar replacement + Zeus2 to the helm (coupled)

The keystone move. Replace the M821 with a modern B&G radar **and** relocate the Zeus2 to the helm — these must happen together, because the radar display currently occupies the helm spot the Zeus2 will take, and the new radar connects to the Zeus2 (so the plotter has to be where the radar integrates). Frees the helm, upgrades radar, and makes the plotter usable underway in one project.

### Milestone 2 — Autopilot upgrade

Replace the AP16 with a modern B&G pilot: NAC-2 computer, Precision-9 compass, Triton² keypad control (with the helm Zeus2 as its status display), and a WR10 wireless remote. Retain the existing rebuilt hydraulic drive. Result: a plotter-steerable pilot, and the autopilot moves from the legacy island onto the modern bus.

### Milestone 3 — Retire IS15s + close the cutouts

With depth and everything else now on the modern helm system, remove the legacy IS15 heads and the AT15, then glass over, fair, and gelcoat-match the cockpit cutouts. Reclaims the lean-against spot under the dodger. Deliberately last: cheapest in parts but the fussiest work, and it can't happen until the IS15 depth glance is no longer needed.

---

## 3. Timeline & sequencing logic

**Earliest-start schedule, one milestone per off-season, each gated on the previous.** Dates are aspirational floors ("no sooner than"), not commitments — the *order* is fixed; the *calendar* flexes with budget and priorities.

| Phase | Earliest start | For cruising season |
|---|---|---|
| Interim | now | this season |
| Milestone 1 | this off-season | next year |
| Milestone 2 | following off-season | year after |
| Milestone 3 | the off-season after that | year three |

**Why this order:**

- **Milestone 1 is the keystone** — nothing else moves until the helm is freed and the plotter relocated. The radar and plotter relocation are physically coupled (shared helm real estate, radar-to-plotter connection), so they're one funded event, not two.
- **Milestone 2 depends on Milestone 1** — the Triton² keypad uses the relocated helm Zeus2 as its status display, so the plotter needs to be at the helm first. (This is also why the keypad-only approach works and a separate pilot display isn't needed.)
- **Milestone 3 is last by necessity** — the IS15 depth glance has to keep working until the modern helm system fully replaces it, which isn't until the plotter is at the helm (M1) and ideally the pilot is modernized (M2). Only then can the IS15s retire and the cutouts close.

**A note on pacing:** one major project per off-season is deliberate. Each is disruptive (systems down, boat torn apart, sea-trial needed), so spacing them means never cruising on a half-finished system, and each change gets shaken down during its season before the next begins.

**The interim may last years.** Because the two gating milestones (radar+plotter, autopilot) are also the most expensive, the plan may sit at the interim stage for a while. That's why the IS15 depth-revival is worth doing properly — it's load-bearing, not a quick patch.

---

## 4. Budgets (DIY — cost ≈ parts)

Owner labor throughout, so these are essentially purchase costs. Ranges reflect open choices (e.g. radar tier) and mounting/finishing variability.

### Interim — IS15 revival
| Item | Cost |
|---|---|
| AT15 converter | already aboard ($0) |
| Existing 0183 cable through the bulkhead | reused ($0) |
| **Phase total** | **$0 — done** |

*The original estimate budgeted an iKonvert gateway plus a tee and screened cable. Neither was needed: the boat's own AT15 and existing wiring did it, and the iKonvert fitted as an interim was removed as redundant.*

### Milestone 1 — Radar + Zeus2 to helm
| Item | Cost |
|---|---|
| B&G HALO20 (24nm) *or* HALO20+ (36nm, Doppler) | ~$1,999 / ~$2,499 |
| Radar mast mount / adapter | ~$100–250 |
| Edson offset pedestal guard, 1610-6-58OS (Zeus2 helm mount) | ~$586 |
| Instrument housing / pod for the Zeus2 on the guard | ~$100–300 |
| N2K drop to the helm (tee + cable) | ~$50–150 |
| Ethernet run to the helm (radar → Zeus2) | ~$50–150 |
| Blanking / finishing old plotter + radar spots | ~$20–100 |
| **Phase total** | **~$2,850–4,550** |

*Power already reaches the helm. The N2K + Ethernet runs are new — pull them together in one conduit. The Ethernet run is the sneaky item: the boat has no Ethernet backbone today, and modern B&G radar connects to the plotter over Ethernet.*

*Antenna separation on the stern mast: the Vesper's GPS and AIS/VHF antennas already live on the radar mast. Per the XB-8000 guide, the new radar must keep clear of them — GPS antenna **not near or in the radar's beam path**, AIS/VHF antenna **≥1 m from other antennas and out of the radar beam** ("inadequate separation may damage the XB transponder and void its warranty"). Plan the radome height/offset so those clearances are met before ordering the mast mount.*

### Milestone 2 — Autopilot upgrade
| Item | Cost |
|---|---|
| B&G NAC-2 core pack (computer + Precision-9 compass + rudder feedback + N2K kit) | ~$1,200–1,600 |
| B&G Triton² Pilot Controller keypad (000-13296-001) | ~$300 |
| B&G WR10 wireless remote + BT1 base station (000-12316-001) | ~$399 |
| Pilot status display | $0 — uses the helm Zeus2 |
| Drive unit | $0 — reuse the rebuilt Simrad HLD350 MK2 |
| **Phase total** | **~$1,900–2,300** |

*NAC-2 is rated for boats up to 35' — correct for a 34-footer. The rebuilt HLD350 MK2 hydraulic linear drive is retained; a local expert who services these can confirm the HLD350-to-NAC-2 interface and current draw.*

### Milestone 3 — Retire IS15s + close cutouts
| Item | Cost |
|---|---|
| Fiberglass cloth, epoxy/filler, gelcoat + color match, fairing/sanding supplies | ~$150–400 |
| **Phase total** | **~$150–400** |

*Cheapest in parts, but the gelcoat color-match and fairing are the fussiest work in the whole plan — hence last.*

### All-in
| Phase | Range |
|---|---|
| Interim | ~$30–50 |
| Milestone 1 | ~$2,850–4,550 |
| Milestone 2 | ~$1,900–2,300 |
| Milestone 3 | ~$150–400 |
| **Total (DIY, 3 off-seasons)** | **~$4,950–7,300** |

---

## 5. To verify

- **Edson pedestal fitment** — the 1610-6-58OS kit fits Edson #400/402/464 CDi pedestals with an **8" top plate**. Confirm Pacific Loon's pedestal model and top-plate size before ordering.
- **Radar tier** — HALO20 (24nm, ~$1,999) vs HALO20+ (36nm, Doppler VelocityTrack, ~$2,499). The + adds Doppler collision-avoidance; decide before Milestone 1.
- **HLD350 ↔ NAC-2 compatibility** — confirm the drive interface and that the drive's current draw is within the NAC-2's low-current rating (should be fine on a 34'). The local drive expert can sanity-check this.
- **Helm mounting details** — how the Zeus2 mounts on the pedestal guard (pod vs. housing vs. custom), and final N2K/Ethernet routing to the helm.

---

## 6. Product choices locked in

- **Interim bridge:** Digital Yacht iKonvert ISO (owned)
- **Radar:** B&G HALO20 or HALO20+ (tier TBD)
- **Plotter helm mount:** Edson offset pedestal guard 1610-6-58OS
- **Autopilot computer:** B&G NAC-2 core pack (with Precision-9 compass)
- **Autopilot control:** B&G Triton² keypad + WR10 wireless remote; helm Zeus2 as display
- **Autopilot drive:** existing Simrad HLD350 MK2 (rebuilt), retained

---

*Strategy in progress — refine budgets and check the "to verify" items as the first milestone approaches.*
