Request to Concorde for a **custom conditioning routine** for string A.
Drafted 3 August 2026. **✅ Sent 4 August 2026 · ✅ Replied 7 August 2026** — Jason M.,
Lifeline Batteries. All seven questions answered; **two of our conclusions
challenged.** [Full reply](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Lifeline-Reply-2026-08-07.txt).

> **Sent without date codes** — they were not to hand and the serial numbers were
> judged sufficient. If Concorde ask for them, they are on the battery labels.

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

Positions 1–2 are consecutive and 3–4 are consecutive, so each series pair was built
from adjacent units.

## Before sending

- [x] ~~Serial numbers~~ — recorded above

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

I bought the boat second-hand in 2024, so I have no history for them before that.
**This is not a warranty enquiry** — I have no receipts and I am not chasing a claim.
I am trying to get more life out of the batteries I have.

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
have.** Nothing here is about a claim.

**Questions 2, 3 and 5 together decide string B's fate**, and with it whether this is
a 220 Ah boat or a 440 Ah one until the conversion. If Lifeline are comfortable with
string A alone in service, track C can stay off-season as planned. If not, it moves
up the calendar.

**Question 4 is the safety answer** worth having in writing before applying 15.5 V to
four-year-old AGMs in a closed compartment below the waterline.

**Question 6 sets the ongoing routine**, which is one button press every few weeks
and the cheapest life extension available to this bank.

---

## Answers received — 7 August 2026

**Jason M., Lifeline Batteries** —
[full reply](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Lifeline-Reply-2026-08-07.txt).
Answered as a technical advisor, with the standard disclaimer that they are a
distributor and not a licensed installer.

| Question | Answer |
|---|---|
| 1. Routine for string A — how many 8-hour cycles? | **Not a number — the capacity test decides.** Isolate, normal full charge, **one** 8-hour conditioning charge at 15.58 V, rest, then capacity test. Re-triggering the Magnum's 4-hour function to reach 8 hours is **explicitly endorsed**. **Do not run cycles back-to-back on voltage alone** |
| 2. Is position 4 damaged by being held high? | **Do not assume scrap. Test it.** The questions that matter are whether it accepts a normal charge, holds open-circuit voltage (OCV) independently, and delivers capacity — not what it reads in the parallel bank |
| 3. Days of rest to call position 3 shorted? | **Not a number of days, and 6.02 V alone diagnoses nothing.** Full-charge string B *first*, disconnect completely, read individual batteries at 24 h and over several days. **A continuing decline is the finding; stabilising low is not** |
| 4. Risk / thermal limits? Stop temperature? | **130 °F / 55 °C is the hard stop**, from their own recovery procedures — and *"I would certainly not allow a battery to approach that."* Abort also on rapid heating relative to the others, swelling, heavy venting, odour, or temperature that climbs rather than stabilises |
| 5. Run string A alone for a season? | **Yes — *"perfectly acceptable electrically"***, provided it passes testing. Depth of discharge (DOD) rises substantially on half the bank unless consumption falls. **The ~100 A charger is not excessive** for 220 Ah |
| 6. Routine conditioning — short or long end? | **Neither yet — defer the schedule.** Recover and test first. Their current guidance is **4 hours every 3–4 weeks** for boats that routinely cannot fully recharge, and the interval should follow how the boat is actually used |
| 7. Anything to do about the 180-minute ceiling? | **Do not replace a working charger over it alone.** Absorption *time* is a proxy; **acceptance current is the real criterion** — 0.5 A per 100 Ah. **1.1 A for a 220 Ah string.** Hit the target before the timer and the clock is irrelevant; hit 180 minutes while still well above it and the recharge is unfinished |

---

### ⭐ The instruction that runs through the whole reply: split the strings first

He makes the point **three separate times** — on the 6.66 / 6.02 split, on string B's
fate, and on the 5-minute bulk stage. **Measurements taken while the strings are
paralleled cannot answer the questions being asked of them.**

> *"Isolating the string and observing the individual battery voltages over time will
> be much more useful."*

This puts [Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan)
**Step 2 ahead of any further whole-bank diagnostics.** Another rested set of the
paralleled bank adds little.

### ⚠️ Two of our conclusions are challenged

**§1 Finding 1 — that string A is feeding position 4.**

> *"I would not conclude from those readings alone that Position 4 has necessarily
> been held at 6.66V by current flowing from String A. Because Positions 3 and 4 are
> in series, their individual voltages can divide unevenly while the total string
> voltage remains the same."*

**He is not saying the mechanism is wrong — he is saying the evidence does not reach
it**, because every reading so far was taken with the strings paralleled. Note the
alternatives are not equivalent in consequence: **inter-string current is a wiring
problem; uneven division is a battery problem.** A third possibility neither of us
raised is water loss — a dried-out valve-regulated lead-acid (VRLA) battery has more
concentrated acid, which *raises* OCV while lowering capacity, and would make
position 4 damaged rather than driven. **Splitting the strings distinguishes all
three.**

**§4 / Session 4 — that the 5-minute bulk stage was IR drop across sulfated plates.**

> *"With the imbalance presently visible, the charger can reach its voltage threshold
> because one battery or one string rises rapidly even though the bank as a whole has
> accepted very little energy."*

**The conclusion survives; the mechanism may not.** Either way the bank accepted
almost nothing — but "uniformly sulfated" and "one cell dragging the threshold up"
are different problems with different remedies, and only the split separates them.

### The capacity test — method and thresholds

Their preferred test is a **controlled constant-current discharge**: fully charged and
temperature-stabilised, discharge at the specified test current to the appropriate end
voltage, compare elapsed time against the published rating.

| Result | Meaning |
|---|---|
| **Below ~80%** | Degraded — **a reason to attempt conditioning** |
| **Below ~50%** | **Consider replacement** |

⚠️ **The enquiry stated the target wrongly and was corrected.** It asked whether
string A would deliver *"close to 110 Ah"*. **Two 220 Ah 6 V batteries in series are a
220 Ah 12 V bank** — series doubles voltage and leaves capacity alone. **The capacity
test is scored against 220 Ah**, so the thresholds above are ~176 Ah and ~110 Ah. *(The
110 Ah figure elsewhere in this wiki is the* usable *half of 220 Ah at 50% DOD, which
is a different quantity and remains correct.)*

### What was confirmed

- **15.58 V at 70 °F for the series pair is right** — the Table 5-2 arithmetic checks out
- **Re-triggering the Magnum to reach 8 hours is acceptable**, given temperature
  compensation stays active and the batteries are watched
- **8 hours is the conditioning duration** for recovering capacity lost to extended
  partial-state-of-charge operation, after a normal full charge
- **Chronic undercharge is a reasonable diagnosis** on the evidence given
- **String B is not to be written off** before it is tested independently
