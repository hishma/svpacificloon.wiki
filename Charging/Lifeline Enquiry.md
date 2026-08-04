Request to Concorde for a **custom conditioning routine** for string A. Drafted
3 August 2026. Sent: ______ · Reply: ______

**Why this matters:** it gates **Step 5** of
[Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan).
Lifeline offer to design a routine for a specific vessel, free, and their own
material aims the advice at exactly this failure pattern — *"especially sailing
vessels, cannot always fully recharge every day."*

> **Use their term: conditioning charge.** The Technical Manual reserves
> "equalizing" for flooded batteries susceptible to acid stratification, and notes
> that an equalizing charge *"may be used to provide a Conditioning Charge for
> Lifeline batteries."*

**Two questions were deliberately dropped** because the manual already answers them —
asking would waste the exchange:

| Question | Answered by |
|---|---|
| Is 15.5 V enough? | Table 5-2: **15.58 V at 70 °F.** The Magnum is adequate |
| What is the end-amps criterion? | **0.5% of rated capacity** — their own wording |

---

## Contact

**Concorde Battery Corporation** — manufacturer of Lifeline batteries

| | |
|---|---|
| Phone | **626-813-1234** ← likely fastest |
| Fax | 626-813-1235 |
| Web | www.lifelinebatteries.com *(contact form)* |
| Post | 2009 San Bernardino Road, West Covina, CA 91790 |

*No support email is published in the technical manual. Phone, or paste the message
below into the web contact form.*

## Serial numbers — recorded 4 August 2026

| Position | String | Serial |
|---|---|---|
| 1 | A | **02181559** |
| 2 | A | **02181558** |
| 3 | **B** | **02181525** |
| 4 | **B** | **02181524** |

**Positions 1–2 are consecutive, 3–4 are consecutive, and the pairs sit 33 apart** —
one production run, with each series pair built from adjacent units. That is the
right way to build it, and it argues mildly against position 3 being a random dud.

> ### ⭐ The `0218` prefix may be the most important thing on this page
>
> All four share it. **If it is a date code in MMYY form it means February 2018** —
> and the bank was installed **May 2022, over four years later.** The format is not
> documented in the technical manual, so this is inference, not fact. **Lifeline can
> settle it in one sentence, which is why it is now question 1.**
>
> **If it is February 2018, two things change:**
>
> | | |
> |---|---|
> | **Condition at installation** | Storage requires boost charging **every 90 days**, or whenever a 6 V unit falls to 6.25 V. With four years of unknown storage history the bank **may have arrived already sulfated** |
> | **The headline** | Not *"failed at four years"* but **"failed at eight years from manufacture, four of them in service"** — a much less remarkable outcome |
>
> ⚠️ **This is not a warranty question and the enquiry must not read like one.** The
> boat was bought second-hand in 2024 with no receipts or paperwork, so there is
> nothing to claim. It is also tactically important: an email that looks like a claim
> gets routed to claims rather than to the technical staff who design conditioning
> routines, which is the whole point of writing.
>
> This does not displace the 2022 refrigeration change
> ([DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §9) — the
> two compound rather than compete. But it is a second candidate for why *these*
> batteries and not the previous set, and it is cheap to resolve.

## Before sending

- [x] ~~Serial numbers~~ — recorded above
- [ ] **Purchase / commissioning date**, if known and if it differs from the ship date

---

## The message

**Subject:** GPL-4CT bank, chronic undercharge — request for a custom conditioning routine

Hello,

I have a house bank of four Lifeline GPL-4CT 6V AGMs on a sailboat, wired as two
series pairs in parallel — 12V, 440Ah nominal. They were installed in May 2022.

Serial numbers, by position in the bank:

```
    Position 1 (string A)    02181559
    Position 2 (string A)    02181558
    Position 3 (string B)    02181525
    Position 4 (string B)    02181524
```

**Before anything else, could you tell me what those serials decode to — in
particular the manufacture or factory ship date?** I ask because all four begin
`0218`, and if that indicates February 2018 then these batteries sat for something
over four years between leaving you and being installed.

To be clear, **this is not a warranty enquiry** — I bought the boat second-hand in
2024, I was not the purchaser, and I have no receipts or paperwork. I am asking
purely because it changes what is worth attempting. If they spent four years in
storage without regular boost charging, some of the sulfation may predate their
installation, and I would rather know that before I spend time trying to reverse it.

I believe the bank is sulfated from chronic undercharge. I have read section 5.5 of
the Technical Manual and worked out the temperature-compensated conditioning voltage
from Table 5-2, so I am not asking for the basics. What I would like is the custom
routine you offer to design for a specific vessel, because this bank has an unusual
history and one battery has been abused in a particular way.

**What I think happened**

No charge source on this boat has ever terminated absorption on acceptance current.
The shore charger is a Magnum MS2012, which has no absorb-time setting — the duration
is looked up from a declared bank-capacity figure, and that figure was left at the
400Ah default, giving 90 minutes of absorption. I have since raised it to 1000Ah,
which gives 180 minutes. That is the maximum this unit allows, so I cannot reach the
4 hours your manual specifies for cycles deeper than 50% DoD.

The charger also skips bulk and absorption entirely if the bank is above 12.8V when
shore power is connected, and simply floats. Motoring into the slip for half an hour
reliably put the bank above that threshold, so an unknown number of "complete" shore
charges delivered nothing but float.

The alternator's regulator is a Balmar MC-612, which terminates on field percentage
rather than acceptance current, and holds absorption at 14.18V.

In short, this bank has been walking down for four years in the way your manual
describes — the recharge has not been returning 102 to 110% of the discharged
capacity.

**Measurements**

24-hour rest, 31 July 2026, everything disconnected:

```
    Position 1 (string A)    6.39V
    Position 2 (string A)    6.29V
    Position 3 (string B)    6.02V
    Position 4 (string B)    6.66V

    String A total          12.68V
    String B total          12.68V
```

Position 4 sits well above what a 6V AGM should hold unaided, so I believe string A
is feeding string B through the parallel connection even at rest. Position 4 has
probably been held there for a long time.

Full charge cycle, 31 July, using your AGM 1 profile on the Magnum — 14.4V measured
at the posts with temperature compensation active, 180 minutes of absorption:

- Acceptance current tapered to 1.5A and stopped falling
- That is below the 2.2A that 0.5% of 440Ah gives
- Yet 24 hours later the bank rests at 12.68V

Charge cycle, 2 August, with the bank deliberately drawn down to 12.5V first to force
a proper bulk stage:

- The charger held bulk for only about 5 minutes
- Acceptance current rose to 27A, and the charger then went to absorption
- So roughly 1.3Ah took the bank from 12.5V to 14.4V

That last figure is what convinces me the voltage rise is internal resistance rather
than charge going in.

**What I plan to do**

1. Split the two series strings so that string A (positions 1–2) and string B
   (positions 3–4) are independent
2. Rest 24 hours and read both strings on their own
3. Self-discharge test string B over several days, to separate sulfation from an
   internal short
4. Conditioning charge on string A — this is where I would like your routine
5. Capacity test, to see whether string A delivers close to 110Ah

The battery compartment sits at or below the waterline and the temperature sensor
reads 21C / 70F, so I make the conditioning voltage 15.58V for the series pair,
7.79V per battery. The Magnum delivers 15.5V for 4 hours per trigger and can be
re-triggered to reach your 8 hours.

**My questions**

1. What routine would you recommend for string A specifically — two GPL-4CTs in
   series, 220Ah, four years old, chronically undercharged for their whole life?
   How many 8-hour cycles before I conclude it will not recover?

2. Position 4 has been held at about 6.66V by the parallel string, probably for
   years. Is that likely to have damaged it? Is it worth attempting recovery, or
   should I assume it is scrap?

3. Position 3 at 6.02V — how many days of open-circuit rest would you want to see
   before calling it an internal short rather than deep sulfation?

4. Is there any risk in conditioning a pair this old and this undercharged, thermal
   runaway in particular? What case temperature should make me stop?

5. Can I run string A alone as a 220Ah bank for a season while I plan a lithium
   conversion, or do you object to that? If it matters, my charger can deliver about
   100A, which is comfortably above the 0.2C you recommend for repetitive deep
   cycling.

6. Your manual suggests routine conditioning every 3 weeks for 4 hours, with an
   optimum between 2 and 4 weeks. Given this bank's history, would you start at the
   short end of that range or the long end?

7. Is there anything useful I can do about the 180-minute absorption ceiling, short
   of replacing the charger? Cycles deeper than 50% DoD will be an hour short of your
   recommendation.

I appreciate any guidance you can give.

Thank you,
Jeff

---

## The questions that actually change the plan

**The whole point of this enquiry is squeezing more life out of the batteries we
have.** Nothing here is about a claim, and the questions are ordered accordingly.

**⭐ The serial decode comes first, because it bears directly on that.** If these were
made in February 2018 and stored four years, some of the sulfation predates
installation — which affects how hard it will be to reverse, how many conditioning
cycles are worth running, and when to stop trying. One sentence for them to answer,
and free.

**Questions 2, 3 and 5 together decide string B's fate**, and with it whether this is
a 220 Ah boat or a 440 Ah one until the conversion. If Lifeline are comfortable with
string A alone in service, track C can stay off-season as planned. If not, it moves
up the calendar.

**Question 4 is the safety answer** worth having in writing before applying 15.5 V to
four-year-old AGMs in a closed compartment below the waterline.

**Question 6 sets the ongoing routine**, which is one button press every few weeks
and the cheapest life extension available to this bank.

---

## Answers received

| Question | Answer |
|---|---|
| **0. ⭐ What do the serials decode to — manufacture / ship date?** | |
| *If ~Feb 2018: does four years' storage change what is worth attempting?* | |
| 1. Routine for string A — how many 8-hour cycles? | |
| 2. Is position 4 damaged by being held high? | |
| 3. Days of rest to call position 3 shorted? | |
| 4. Risk / thermal limits? Stop temperature? | |
| 5. Run string A alone for a season? | |
| 6. Routine conditioning — short end or long end of 2–4 weeks? | |
| 7. Anything to do about the 180-minute absorption ceiling? | |
