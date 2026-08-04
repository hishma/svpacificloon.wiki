Draft, 30 July 2026. Sent: ______  ·  Reply: ______

**Why this matters:** inverter software reads Rev 1.8, below Level 1 on the MS2012
compatibility table, so the `Custom` battery type is unavailable and 14.2 V / 13.5 V
cannot be set. A positive answer here **deletes §3 of
[LFP Conversion Costs](https://github.com/hishma/svpacificloon/wiki/LFP-Conversion-Costs)** rather than shrinking
it — the shore-charging replacement is the largest unknown in the project.

---

## Contact

**Sensata Technologies** — Magnum Energy products

| | |
|---|---|
| Phone | **800-553-6418** ← likely fastest |
| Fax | 651-653-7600 |
| Web | www.SensataPower.com *(contact form)* |
| Post | 4467 White Bear Parkway, St. Paul, MN 55110 |

*No support email address is published in the manual.*

---

## Before sending — one blank left

- [x] ~~Model string~~ — **MS2012**
- [ ] **Serial number** from the unit — they will ask

---

## The message

**Subject:** MS2012 — inverter software Rev 1.8, upgrade path for LiFePO4 charge profile

---

Hello,

I have a Magnum MS2012 inverter/charger with an ME-RC remote, installed on a sailboat.
I'm planning a conversion from absorbent glass mat (AGM) to LiFePO4 house batteries and need to confirm
whether this unit can be configured for it.

**Current revisions, read from the remote:**

- Model: **MS2012**
- Inverter: **Rev 1.8**
- Remote (ME-RC): Rev 1.2
- Serial number: _______________

**What I need:** absorption at 14.2 V and float at 13.5 V. As I understand it that
requires the `Custom` battery type, and the ME-RC manual notes `Custom` "requires
inverter with enabled software to operate." The MS Series manual's compatibility table
(§3.10) shows the MS2012 needs ≥ Rev 2.6 for Level 1, so Rev 1.8 appears to fall below
every compatibility tier.

**That seems borne out at the panel — three settings expose less than the ME-RC
manual documents:**

| Documented | Available on my unit |
|---|---|
| `Batt AmpHrs` up to 2500 | **Caps at 1000** |
| `Custom` battery type, 12.0–16.0 V | **Not offered** |
| `LowBattCutOut` in 0.5 V steps, 9.0–12.2 V | **Steps 10 → 11 → 12+** |

**My questions:**

1. Can inverter software Rev 1.8 be upgraded, and to what revision?
2. Is that a field upgrade, or does the unit need to come to you?
3. What is the cost and turnaround?
4. Would upgrading the remote to an **ME-ARC** unlock the `Custom` battery type, or is
   that determined entirely by the inverter's software regardless of remote?
5. **Is there any other way to reach 14.2 V / 13.5 V on this hardware** — a different
   battery type selection, or a service-level setting I'm not aware of?

If the answer is that this unit can't be configured for lithium, I'd rather know now,
as it changes the shape of the project considerably.

Thank you,
Jeff

---

## Question 4 is the one to push on

If an **ME-ARC** unlocks `Custom`, that is a far cheaper fix than replacing the
inverter/charger — and an ME-ARC is already wanted for other reasons (§7, §11.2):
*Absorb Done by amps*, and the ability to enter absorption time directly rather than
inferring it from a fabricated `Batt AmpHrs` figure.

**The manual points the other way** — the wording is "requires *inverter* with enabled
software" — but the compatibility matrix is published per-remote, so it is worth
hearing directly rather than inferring.

*Related open item: whether an ME-ARC needs the **ME-BMK** battery monitor kit to
provide Absorb Done by amps. Worth asking in the same call, since the ME-RC's own
ammeter cannot resolve below ~10 A and so cannot serve that function.*

---

## Answers received

*Record here when they reply.*

| Question | Answer |
|---|---|
| 1. Upgradeable? To what revision? | |
| 2. Field or factory? | |
| 3. Cost and turnaround? | |
| 4. Would an ME-ARC unlock `Custom`? | |
| 5. Any other route to 14.2 / 13.5 V? | |
| *Bonus:* does an ME-ARC need the ME-BMK for Absorb Done by amps? | |
