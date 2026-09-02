Everything outstanding, sorted by which of the two goals it serves. If a thing serves
neither, it is parked at the bottom rather than carried.

**The two goals:**

1. **Keep string A healthy through the season** — it has one week-long trip left to carry
2. **Plan the lithium conversion accurately**

Companion to [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging)
(what is true now) and
[DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy)
(what to do about it). Those two own the detail.

---

## 1 · Keep string A healthy

**How the boat is used decides what matters here.** It lies on **shore power between
trips**, the solar is permanently connected, and the engine will be run **daily** on the
week-long trip. So the bank is being recharged almost every day, from one source or
another.

> ⭐ **That reframes the parasitic drains.** The Duo Charge's 500 mA and the 0.3 A
> residual together cost about **19 Ah/day** — but only while nothing is charging. **On
> this boat something almost always is.** They are real, and they are not what threatens
> string A.
>
> **What threatens string A is its own condition, and whether it is being charged
> properly.** Those are the two jobs below.

| | Do | Why | Needs first |
|---|---|---|---|
| ⭐ | **Equalize string A** | **The one thing that decides whether string A carries the trip.** Rested alone it reads **12.77 V — ~90%**, so it is **mildly sulfated rather than damaged**, with ~18–20 Ah locked up. Lifeline specify 15.5–16.3 V for 6–8 hours — a shore-power job, best done before leaving | Nothing |
| ⭐ | **Watch one full charge cycle** | Confirms the corrections actually took: absorption reaching 14.4 V, termination on tail current rather than a timer, and temperature compensation now that the MC-TS-B lead is on MC-612 terminal 15. **Partly evidenced already** — solar reached 14.44 V on 30 August ([DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §6.3). **What is unproven is the engine path**, which is the one the MC-612 governs | An hour on shore power or the engine |
| | **Switch the MPPT load output off** | Nothing is connected to it, but it reports 0.1 A and books **~3 Ah/day** of consumption that never happened. **Two taps in VictronConnect**, and it stops a phantom competing with the real residual below. [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §6.3 | Nothing |
| | **Find the 0.3 A residual draw** | 7.2 Ah/day. **Lower priority than it looked** — with shore power at the dock and the engine daily on the trip, it is replenished almost as fast as it accrues | A clamp meter on the Magnum's `CHG` cable, everything off |

> **Equalization detail** is in [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging)
> §5.4 and the Lifeline reply. **It could not be done before the split** — 15.5 V across
> an unbalanced bank would have driven a weak cell far too high. That objection is gone.
>
> ⚠️ **Position 4 is what the temperature limit is for.** It dried itself out by being
> gassed above its ceiling on every cycle (§5.2). Equalization is deliberate gassing:
> **the 6–8 hour window and the 130 °F / 55 °C hard stop are limits, not targets.**

### ⚠️ The Duo Charge toggle — considered and rejected

**Do not fit one.** Earlier notes recommended a switch in the Duo Charge's ON/OFF wire to
kill its 500 mA standby draw. **The saving is real; the way it would have to be operated
is not acceptable.**

To be useful it would have to be switched off at anchor and back on whenever the engine
runs — several changes a day, from memory, **with no indicator anywhere showing which way
it is set.** The two mistakes are not equal:

| Left | Cost |
|---|---|
| **On** by mistake | 12 Ah/day. Annoying |
| **Off** by mistake | ⚠️ **The start battery has no charge path at all.** As the system stands the Duo Charge is its only one. It flattens silently, and **you find out when the engine will not crank** |

**That is the same failure the emergency-start work in
[DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy)
§5.2 exists to prevent** — introduced deliberately, to save amp-hours that daily engine
running replaces anyway, on a device that is removed at the conversion.

**If one long anchorage ever genuinely needs them**, pull the **30 A fuse** at position 6
of the six-way fuse block instead. **A fuse out of its holder is visible**, where a switch
position is not.

---

## 2 · Plan the lithium conversion accurately

| | Find out | Decides |
|---|---|---|
| | ~~The windlass breaker rating~~ | ✅ **Answered — Lewmar H3, 85 A working, 110 A breaker**, the unit marked `185110P` and read at the panel 1 September 2026. It does not challenge Option B's 200 A cap, and **it moves to the Alternator / Starter node at the conversion anyway**, which takes it off that budget entirely. §5 |
| ⭐ | **Where the Emergency Cross Connect bridges** | **Whether an emergency start path already exists.** Battery side = it works, and it is **preferred over a jump pack** because its state is visible and it needs no upkeep. Switch-output side = it cannot crank under lithium. Two-reading voltage test in [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) §5 |
| | ~~What loads the start battery~~ | ✅ **No longer a gate.** A DC-DC charger is in the plan regardless — the design target is less motoring, and the alternator is the only source that reaches the start battery. §5.2 |
| ⭐ | **Where the BMS pre-alarm should go** | ⚠️ **Currently nothing tells a person the bank is about to go offline.** The pre-alarm is designed into the regulator's charge-disable input only. Needs a buzzer or lamp at the panel, and a feed to the Cerbo. **A design decision, not a measurement** — [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) §5 |
| | **Whether the six-way block's 6 AWG feed is protected for its gauge** | **A fuse at the ANL load stud, or nothing.** The block's glass fuses protect what is downstream of the block, not the feed cable itself, and the only device upstream is the ANL 200 A — sized for 2/0. **Cheap to put right while the ANL comes out at the conversion**, and the requirement survives the block emptying, since the WS500 still needs powering. [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §5 |
| | **Sensata's answer on inverter firmware Rev 1.8** | **About $876.** If Rev 1.8 can be upgraded the MS2012 stays and the MultiPlus, its remote and its control device all come out of the plan. [Sensata Enquiry](https://github.com/hishma/svpacificloon/wiki/Sensata-Enquiry) is drafted; it is a phone call |

> ✅ **Resolved by the windlass reading.** The Victron Lithium NG's depth is unrecorded
> in [Battery Comparison](https://github.com/hishma/svpacificloon/wiki/Battery-Comparison),
> and it only mattered if the windlass pushed the choice to Option C. **At 85 A working
> it does not**, so the depth never needs chasing.

---

## 3 · Parked — serves neither goal

Kept here so they are not rediscovered and chased again.

| | Why parked |
|---|---|
| ~~The six-way fuse block feed's exact gauge~~ | ✅ **Answered 1 September — 6 AWG.** Generous for the ~43 A the block can draw. **What it opened is a different question** — whether that feed is protected for its own gauge, now in §2 |
| **Mounting the 50 W panel** | ⏸ **Deferred — no time.** The panel is aboard and its controller and breaker are already wired, so nothing is blocked and nothing degrades. It costs about 5 Ah/day of solar that the boat is not currently relying on |
| The remaining cables on the engine-bay stud | Cartography. Nothing depends on them |
| The House and Engine switch terminals | Items 4 and 5 on the field-check sheet. Only the Cross Connect matters |
| Whether the main 2/0 run passes through a hot space | Would only change things if the cable were marginal, and it is not |
| A cover for the ANL fuse holder | Do it if the fuse is ever open. Not worth a trip |
| ~~Batteries 3 and 4, self-discharge test~~ | ✅ **Answered 1 September — both are scrap.** Position 3 is **internally shorted** (5.87 V isolated, having held 6.01 for a week); position 4 is **dried out** (6.54 V isolated, above its ceiling with nothing connected). Neither is treatable. Disposal only — [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §5.2 |
| Identifying the Xantrex model | An older block diagram calls it a **LinkLITE**, unconfirmed. **It changes nothing** — the unit is already verified against a clamp meter for current, its `Battery full` is known not to be trusted, and the **BMV-712 replaces it at the conversion** |
