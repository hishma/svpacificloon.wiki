Draft, 2 August 2026. **✅ Sent 3 August · Replied 4 August 2026.**

> ## ⭐ The answer to question 1 is **yes**
>
> *"When DVCC is enabled and the Epoch battery is selected as the controlling BMS,
> the BMS publishes the charge and discharge limits."*
>
> **By the criterion set out below, that makes the Epoch a live contender again** —
> the pre-disconnect requirement that eliminated the sealed drop-ins is one it meets.
> **The remaining objections are judgements, not disqualifications**, and they still
> favour Option B. See the assessment after the answers table.

**Why this matters:** at $2,599 the **C12460A-A** is **$424.55 below the recommended
build with 15% more usable capacity**, and the only thing standing between it and
qualification is whether its battery management system (BMS) publishes charge limits or merely reports status.
The spec sheet says "Distributed Voltage and Current Control (DVCC) compatible", which covers both. A yes to question 1 makes it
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
| **1 — charge current limit (CCL)/discharge current limit (DCL) publishing** | **⭐ YES.** *"When DVCC is enabled and the Epoch battery is selected as the controlling BMS, the BMS publishes the charge and discharge limits."* | 4 Aug 2026 |
| **2 — discrete output** | **No.** *"There is not a discrete output that signals that charging is about to stop. It will not communicate with the Wakespeed, only the Cerbo."* | 4 Aug 2026 |
| **3 — alternator architecture** | **None offered.** *"We do not have a recommended architecture for alternator charging. That is up to a professional electrician."* An integration article was attached — see the caveat below | 4 Aug 2026 |
| **4 — side mounting and warranty** | **Approved, with a condition.** *"You can mount the battery on its side. If you do so, I recommend that you use anti-shock/anti-vibration material under the battery because the side of the case is not as strong as the base."* Warranty *"decided on a case-by-case basis."* | 4 Aug 2026 |

---

## What the reply actually settles

**Q1 satisfies the criterion.** This page pre-registered the test — *"if it publishes
charge-current limits, the pre-disconnect criterion is satisfied"* — and it does. **So
the Epoch meets the requirement that eliminated the sealed drop-ins.**

**⭐ The WS500 end holds up too.** Its manual documents **code 62** — *"a controller area network (CAN) status
has been received that the battery has reached its upper limit, but not yet
disconnecting; charging should stop"* — and **code 93**, *"device has lost the DVCC
lock, reverting back to non-DVCC mode."* **A pre-disconnect signal and DVCC support,
both documented.** Detail in
[LFP Options](https://github.com/hishma/svpacificloon/wiki/LFP-Options) §12.2.

### But three things move against it

| | |
|---|---|
| **A Cerbo becomes mandatory** | Q2 rules out any direct path — the GX is the *only* route to pre-disconnect behaviour. The comparison prices the Epoch at ~$1,800–2,100 **without one**. Option B needs no GX at all, because the Smart BMS 12/200 acts in hardware |
| **The protection is a software chain** | Two CAN buses at different speeds, a crossover cable, terminators, and a GX in the middle. **WS500 codes 91 and 93 exist precisely because that chain breaks** — the fallback is documented because it is needed. Option B's alternator never loses its load, by wiring |
| **Epoch will not stand behind an architecture** | *"Up to a professional electrician"*, with case-by-case warranty, against Victron's documented Route A. The Epoch manual's section 9.4 already put load-dump tolerance on the installer; the reply confirms it stays there |

> ⚠️ **On the attached article.** *Epoch Elite – Victron – Wakespeed System
> Integration* describes **3 × 460 Ah (1380 Ah) and a 160 A alternator** — not this
> boat, which is one battery and a 120 A Mahle. It also carries signs of being
> AI-drafted (a stray `$\rightarrow$` LaTeX artifact, a "Plaintext" label). **Useful
> as an architecture sketch, not as a specification** — and Epoch's own covering email
> disclaims having a recommended architecture at all.
>
> Its substantive claim is sound and matches the manual: set the WS500 to
> CAN-directed mode, DVCC on, SVS and SCS on, with LiFePO4 fallback settings and an
> alternator temperature limit.

### Verdict

**Option B stays recommended — on hardware-versus-software load-dump protection, GX
cost, and manufacturer support, not on the Epoch failing the pre-disconnect test.**
Against the stated guideline
*"complexity and software dependence concern me"*, a chain with two documented
sync-loss failure modes is the thing being avoided.

**Still unverified:** whether a Cerbo re-publishes DVCC limits in the RV-C (the recreational-vehicle CAN standard) form the
WS500 expects. Wakespeed's *Communication and Configuration guide* would settle it and
is not in the repo.

**Q4 is a genuine gain regardless** — side mounting is approved, so the Epoch's
envelope problem is smaller than assumed, at the cost of anti-vibration material
under the case.
