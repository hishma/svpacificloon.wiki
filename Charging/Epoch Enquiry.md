Draft, 2 August 2026. Sent: ______  ·  Reply: ______

**Why this matters:** at $2,599 the **C12460A-A** is **$424.55 below the recommended
build with 15% more usable capacity**, and the only thing standing between it and
qualification is whether its BMS publishes charge limits or merely reports status.
The spec sheet says "DVCC compatible", which covers both. A yes to question 1 makes it
a live contender in
[Battery Comparison](https://github.com/hishma/svpacificloon/wiki/Battery-Comparison).

---

## Contact

**Epoch Batteries**

| | |
|---|---|
| Email | **support@epochbatteries.com** |
| Phone | **1-888-501-1846** |
| Locations | Marietta, GA · San Juan, PR |

---

## The message

> **Subject: C12460A-A — DVCC charge-limit publishing, and alternator charging**
>
> I'm specifying a 12 V house bank for a 34 ft sailboat and comparing the
> **C12460A-A** against a Victron LFP Smart + Smart BMS 12/200 build. Four questions,
> the first being the one that decides it.
>
> **1. Does the BMS publish charge and discharge *current limits* to a Victron GX
> device, or does it only report state of charge, voltage, current and alarms?**
>
> I'm asking because the two are different things for my purposes. If the battery
> publishes limits that DVCC acts on, charge sources are commanded down *before* the
> BMS has to disconnect. If it only reports status, the first I know of a disconnect
> is when it happens. The spec sheet says "DVCC compatible", which I think could
> describe either.
>
> **2. Is there any discrete output — dry contact, relay, or opto — that signals
> "charging about to stop"?**
>
> My alternator is regulated by a Wakespeed WS500, which is not a Victron device and
> so is not commanded by DVCC. It has a BMS input that can ramp the field down. Is
> there anything on the battery that can drive it? I could not find one in the Elite
> Series V2-T installation manual.
>
> **3. What is your recommended architecture for alternator charging?**
>
> Manual §9.4 says the charging system "must remain stable and safe if the
> battery-management system reduces current or disconnects the battery from
> charging", which reads as putting load-dump tolerance on the installer. Do you
> recommend a lead-acid battery permanently on the alternator output as a transient
> sink, or is there a different approach you prefer? Roughly 80–95 A sustained from a
> 120 A alternator.
>
> **4. Is side mounting approved, and does it affect the warranty?** My compartment
> is about 11 in deep and 10 in high nominal, so the battery would lie on its side in
> a fabricated cradle. The case is 20.86 × 8.65 × 12.06 in, which means the 12.06 in
> dimension becomes depth. I want to confirm orientation is supported before building
> anything.
>
> Thank you.

---

## Question 1 is the one to push on

Everything else is useful; this one changes the decision.

**If it publishes charge-current limits:** the pre-disconnect criterion is satisfied
and the Epoch is the cheapest system on the board with the most usable capacity. The
remaining objections — single pack, no redundancy, reliance on a GX — are real, but
they are judgements rather than disqualifications.

**If it reports status only:** the criterion is not met, the Smart BMS build stands,
and the "closed-loop with Zeus: likely" row in the comparison table needs correcting
to match.

> **Push back on a vague answer.** "Victron compatible" and "works with GX" are
> marketing phrases that cover both cases. The question is whether the battery
> transmits **CCL and DCL**, and whether DVCC on the GX acts on them.

---

## Answers received

| Question | Answer | Date |
|---|---|---|
| 1 — CCL/DCL publishing | | |
| 2 — discrete output | | |
| 3 — alternator architecture | | |
| 4 — side mounting and warranty | | |

**Then update:** the load-dump protection grade and the Epoch section in
[Battery Comparison](https://github.com/hishma/svpacificloon/wiki/Battery-Comparison),
and — if the answer reopens the choice — the verdict in
[DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) §2.
