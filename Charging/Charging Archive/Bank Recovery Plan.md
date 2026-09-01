Step-by-step procedure. Written 1 August 2026, from the 30–31 July findings.

**The question this answers:** is string A worth keeping for a season or two, and
is string B scrap? See [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging)
§5.1 for the reasoning.

---

## TL;DR

**Six steps, in order. Do not skip ahead — each one enables the next.**

| | Step | Answers | |
|---|---|---|---|
| **1** | **Clamp readings** while the bank is assembled and charging | String A vs string B current division — **unobtainable once it is split** | ✅ **~90% went to string A** |
| **2** | **Split the strings** | Stops position 4 being driven above 6.6 V every cycle. **Precondition for everything below** | ✅ 30 Aug |
| **3** | **Rest, read both strings** | Does position 4 fall? Does position 3 rise? | ✅ **Neither. String A 12.77** |
| **4** | **Self-discharge test** *(string B)* | **Sulfated or internally shorted?** | ✅ **Shorted, and dried out. Scrap** |
| **5** | **Equalize string A** — 15.58 V at 70°F, 8 h (**7.79 V per battery**) | Can the sulfation be reversed? | ⭐ **Next** |
| **6** | **Capacity test**, scored against **220 Ah** | Under 80% → condition again. Under 50% → replace | |

⚠️ **Never equalize the assembled bank** — 15.5 V across it would drive position 4
above 8 V.

⚠️ **The battery posts are live no matter which switches are off.**

**Step 5 is Lifeline's own routine**, supplied 7 August 2026 — one 8-hour
conditioning charge, then test. Their answers, including the 130 °F / 55 °C hard
stop, are in
[Lifeline Enquiry](https://github.com/hishma/svpacificloon/wiki/Lifeline-Enquiry).

---

## Before you start

### Standing safety rules

> ⚠️ **The battery posts are live no matter which switches are off.** The house
> switch disconnects loads; it does not de-energise the terminals. A dropped
> spanner across a 440 Ah bank is thousands of amps and welds instantly.
>
> - **Insulated tools. Rings and watch off.**
> - **One connection at a time.** Insulate each removed end before touching the next
> - **Negative first** when disconnecting, positive first when reconnecting
> - **Charger off** before any terminal work

### Tools

DMM (2 decimals) · Fluke DC clamp · insulated spanners · electrical tape or boots
for cable ends · phone for photographs · this plan · pen

### Record everything

Every reading gets a **date, time and value**. The comparisons matter more than any
single figure, and a reading you didn't write down is a reading you didn't take.

---

## Step 1 — The last charge on the assembled bank

> ## ✅ DONE — 26 August 2026
>
> | | String A | String B | Sum | Xantrex |
> |---|---|---|---|---|
> | **Bulk** | ~58 A | ~6 A | ~64 A | — |
> | **Absorption** | ~50 A | ~1.6 A | 51.6 A | ~52 A |
>
> **String B takes 3–9% of the charge current**, falling as voltage rises — the
> "little or nothing" case in the interpretation table below. **Position 3 is
> refusing charge, measured rather than deduced.**
>
> Taper **52 → 24.5 → 14.9 → 4.2 A** at 0, 30 min, 1 h and 2 h 30 m. ⬜ **The
> endpoint got away** — absorption was still running at departure, so nothing
> confirms the 2.2 A criterion was reached.
>
> Full record, including the amp-hour convention and what the 64 A does to the
> acceptance evidence, in
> [Diagnostic Sessions](https://github.com/hishma/svpacificloon/wiki/Diagnostic-Sessions)
> Session 7.


**Why first:** these readings need the bank **assembled and carrying real
current**, which stops being possible once you split it. The string division in
particular has no substitute — the Xantrex sees only net current through its
shunt and cannot tell string A from string B.

**Get the bank below 12.5 V first**, running loads if needed, then connect shore
power and **confirm `Bulk`, not `Float`**. The bank only has to be sagged at the
moment it connects, not depleted — the Magnum decides bulk-versus-float once, on
the voltage it sees at that instant.

> ✅ **The millivolt drop test has been dropped from this step.** It was here to
> answer whether the near-instant jump to absorption was a sulfated bank or **a bad
> connection**, and the 2 August charge answered it: **27 A into the whole bank at
> 14.4 V**, nothing upstream limiting it. That is the low-acceptance signature,
> where a bad joint would have shown *high* current with the voltage lost before it
> reached the plates. See
> [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §5.1.
>
> ⚠️ **What goes untested with it** is joint resistance *within string B*, as the
> reason it aged faster than string A. The split forecloses measuring it, so
> **Step 2's lug inspection is the substitute** — it catches a visibly bad joint,
> not a marginal one (§5.5).

### Three measurements, and they do not use the same instrument

*Missed on 31 July and again on 2 August; **taken on 26 August** — see the banner
above. Kept below for the technique and the interpretation.*

| Measurement | Instrument | Why |
|---|---|---|
| **1.** Total current in bulk | **Both** | The one chance to cross-check the Xantrex against the clamp at 80–100 A |
| **2.** String division | **Clamp only** | The Xantrex sees only net current through its shunt — it cannot tell string A from string B |
| **3.** The taper | **Xantrex** | Shunt-based instruments are good at low current; clamps are weakest exactly there |

> **Clamp technique:** **zero it immediately before every reading** — DC clamps
> drift with temperature and orientation. **Watch the arrow on the jaw**, which
> sets the sign; clamping backwards reads negative and looks like discharge.

#### 1 · Total charge current, early in bulk — *both instruments*

**Where:** clamp around the **main positive cable** feeding the bank *(main
negative works equally — either gives total bank current)*. Read the Xantrex at the
same moment.

**When:** first few minutes of bulk, before it switches to absorption.

- [ ] **Clamp:** ______ A · **Xantrex:** ______ A

**Why it matters.** ⚠️ **Answered twice, and differently.** 2 August gave **27 A**,
the low-acceptance band — but from a bank only ~1.3 Ah down. **26 August, from 44.6 Ah
down, gave ~64 A.** A nearly-full bank tapers at once whatever its condition, so the
27 A reading described state of charge as much as health. See §5.1.

| Current | Means |
|---|---|
| **Low — 10–30 A** | The bank isn't accepting. Modest current produces a large voltage rise because internal resistance is high → **degradation.** ← *2 August landed here, on a nearly-full bank* |
| **High — 80–100 A** | Current *is* flowing but voltage is lost between charger and battery. The charger sees 14.4 V while the batteries sit lower → **a bad connection** |

> ✅ **Done, 26 August — and it passed.** Clamp sum **51.6 A** against the Xantrex's
> **52 A**. That is the first independent check the instrument has ever had at real
> charging current.

#### 2 · String A vs string B — *clamp only* ⭐

**Where:** there is no common bus — each string's current is carried by one of the
two paralleling cables, so **all three readings are direct** and must reconcile.

| | Clamp | |
|---|---|---|
| **String B** | the red **1+ → 3+** | its whole charge current |
| **String A** | the yellow **2− → 4−** | only string A's return passes through it |
| **Total** | the yellow at the **shunt** | A + B should equal this |

**When:** during bulk, while real current is flowing. **Clamp one conductor at a
time** — a jaw around both a string's positive and negative reads near zero, and it
looks like an answer.

- [ ] **String A:** ______ A · **String B:** ______ A · **Total:** ______ A

| | Means |
|---|---|
| Roughly equal | Both accepting — the problem is elsewhere |
| **String B taking little or nothing** | **Position 3 is refusing charge.** §5 measured rather than deduced |
| String B taking more | Unexpected — investigate |

> **Everything about string B so far has been inferred from resting voltages. This
> shows the current directly.**

#### 3 · The taper — *Xantrex*

**Where:** total bank current, same point as #1.

**When:** at intervals through absorption. **31 July gave one point — 1.5 A at
2 h 50 m — which has no shape.**

| Elapsed | Xantrex |
|---|---|
| 30 min | ______ A |
| 1 h | ______ A |
| 2 h | ______ A |
| 2 h 50 m | ______ A |

| | Means |
|---|---|
| **Still falling at 2 h 50 m** | 180 minutes isn't quite enough — longer absorption would put more in |
| **Plateaued around 1.5 A** | The bank genuinely finished. 180 minutes is sufficient |

---

## Step 2 — Split the strings

**This stops position 4 being driven above 6.6 V on every charge cycle, and it is
the precondition for everything that follows.** Equalizing the assembled bank would
push position 4 above 8 V.

### ⚠️ It is not two disconnections

**The boat's negative return lands on a string B post.** As wired
([DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §5.5) the
main positive enters at **1+**, the paralleling cables run **1+ → 3+** and
**2− → 4−**, and the main negative leaves **4−** for the shunt.

**So string A reaches the shunt only by way of 4−.** Remove both paralleling cables
and string A is left with its positive connected and **no negative path to the boat
at all.** There are only two remedies: move the main negative onto **2−**, or make a
new conductor from 2− to the boat's negative.

### Procedure — relocate the batteries, not the cables

**The easier route, and it needs no new cable.** Lift out string B and slide string A
into its slots: battery 2's negative then lands where the main negative already
terminates, and the main positive is long enough to reach 1+ two slots over. **Every
connection ends up on an existing cable in its existing position.**

1. [ ] **Charger off. Inverter off. House switch off. Duo Charge ON/OFF spade
       pulled**
2. [ ] **Photograph every cable and termination** before touching anything
3. [ ] **Check all four labels are on and legible** — they were taped on before
       this. ⚠️ **The labels follow the batteries, not the slots.** Batteries 1 and 2
       are relocated into slots 3 and 4 at step 6, and **their labels travel with
       them** — every reading since 30 July is indexed by position, and the record
       stops reconciling the moment a label is re-applied to match a slot
4. [ ] **Disconnect, negative first, insulating each end as it comes free:** the
       yellow **main negative** at 4−, the yellow **2− → 4−**, the red **1+ → 3+**,
       then the red **main positive** at 1+
5. [ ] **Remove string B's series link 3− → 4+**, and **lift out batteries 3 and 4**
       singly — 66 lb each. Tape all four terminals. Store secured, and reachable
       for a two-minute reading every day or two
6. [ ] **Slide batteries 1 and 2 into slots 3 and 4** — same order, same orientation
7. [ ] **Reconnect, positive first:** red **main positive → 1+**, confirm series
       link A is still on **1− → 2+**, yellow **main negative → 2−**
8. [ ] ⚠️ **Chock the two-battery void.** The batteries currently hold each other in
       place; a shifting bank underway is worse than anything this plan is trying to
       fix
9. [ ] House switch on. **Confirm the Xantrex reads the bank**

**Result:** string A (positions 1–2, ~220 Ah) remains in service. String B
(positions 3–4) is out of the boat, both terminals free — which is a **cleaner
self-discharge test** than leaving it isolated in the compartment, and takes 130 lb
off the boat.

> ⚠️ **Reduce `SETUP: 05 Charge Rate` from 100% to 80% or lower.** 100 A into
> 220 Ah is C/2.2 — it buys nothing and runs hot. *(Set to 100% on 31 July while
> the bank was still 440 Ah.)*

⭐ **And measure the compartment while it is empty** — clear height at 8, 10, 12 and
14 in of depth, the width at the floor, and the access opening. **This is the only
access**, and the height profile is the last gate on the battery order
([Battery Comparison](https://github.com/hishma/svpacificloon/wiki/Battery-Comparison)).

**While the terminals are exposed:** inspect and clean every lug, and check for
corrosion beneath them. **Two §5.5 checks are still open.** The interconnects are visually consistent from
the photograph but have never been compared directly — **the two paralleling cables
against each other, and the two series links against each other**, since they are
meant to differ between pairs. And **where the positive battery sense terminates**,
which is the highest-value item on the whole list. This is the only
convenient moment. *(Takeoff geometry is already answered: they are diagonal, and
the paths balance.)*

---

## ✅ Step 3 — Rest, then read both strings independently

**Done 1 September 2026 — the first time either string was measured without the other
feeding it.** String A read **12.77 V** (6.43 / 6.33) after 18 hours, string B
**5.87 / 6.54** after roughly three days isolated. **String A lands between the
brackets below: mildly sulfated, worth conditioning. String B is scrap.**
[Diagnostic Sessions](https://github.com/hishma/svpacificloon/wiki/Diagnostic-Sessions)
Session 8 · [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging)
§5.1a and §5.2.

> **Both strings start charged**, because Step 1 involved a full charge cycle. That
> satisfies the requirement to compare *"from a charged starting point"* rather
> than a partial one.

> ⚠️ **One asymmetry to keep in mind.** **String A stays connected to the boat**, so
> it carries the **0.3 A residual draw** through the rest — about **7.2 Ah, or 3.3%
> of 220 Ah** over 24 hours. **String B, fully isolated, has no load at all.**
>
> String A's resting voltage will therefore read slightly low relative to a true
> no-load rest. **Comparisons against the 31 July readings still hold** — same
> condition — but **do not compare string A against string B** as though they had
> identical treatment.

### Procedure

1. [x] Everything off — charger, inverter, house switch, Duo Charge spade out
2. [x] Wait **24 hours minimum** — *string A was read at 18 h; string B at ~3 days*
3. [x] Read at the posts, two decimals

| | Reading | Date/time |
|---|---|---|
| Position 1 | **6.43** | 1 Sep, 18 h rest, in the boat |
| Position 2 | **6.33** | 1 Sep, 18 h rest, in the boat |
| **String A total** | **12.77** | *terminals; Xantrex 12.76, −0.3 A, −4.1 Ah* |
| Position 3 | **5.87** | 1 Sep, ~3 days isolated |
| Position 4 | **6.54** | 1 Sep, ~3 days isolated |
| **String B total** | *n/a* | *read individually — the string was broken up* |

### Interpretation — the drift direction is the diagnosis

| | Was | Expect if sound | Expect if damaged | **Measured** |
|---|---|---|---|---|
| **Position 4** | 6.66 | **Falls to 6.35–6.42** — it survived being held high | **Materially lower** — the overcharge damaged it | ⚠️ **6.54 — neither.** Still above its ceiling in isolation: **water loss** |
| **Position 3** | 6.02 | **Rises** — it was merely being held down | **Stays or falls** — internal defect | ⚠️ **5.87 — fell.** Internal defect |
| **String A** | 12.68 | Near **12.85** → sound | Still ~12.6–12.7 → sulfated, as measured | ⭐ **12.77 — between.** Mildly sulfated, treatable |

> **Position 4 has been held above its natural ceiling by current from string A.**
> With that removed it must fall. Where it settles is the answer.

---

## ✅ Step 4 — Self-discharge test, several days

**Done 1 September 2026, and it did not need several days.** ⚠️ **The dedicated full
charge below was not run** — the batteries were read as removed. **The verdict holds
anyway**: position 3 *fell* rather than staying low, which the caveat does not cover,
and an incomplete charge can only bias position 4 **downward**, which makes 6.54 V the
stronger reading. **Both are scrap.**
[Diagnostic Sessions](https://github.com/hishma/svpacificloon/wiki/Diagnostic-Sessions)
Session 8.

**The definitive test.** Distinguishes sulfation, which equalization can reverse,
from an internal short, which nothing can.

> **String B only.** **String A stays in service** as the working bank throughout —
> it cannot be self-discharge tested while it is carrying the boat. Its condition is
> assessed instead by how it responds to equalization (Step 5) and by the capacity
> test (Step 6).

### Procedure

> ⭐ **Full-charge string B first — Lifeline, 7 August 2026.** *"Fully charge it if it
> can be charged normally, disconnect it completely, and record the individual battery
> voltages after approximately 24 hours."* **A self-discharge test run from a
> part-charged start proves nothing**, because a low battery that stays low is
> indistinguishable from one that was never full. Charging it also answers the first
> question about position 4 — whether it accepts a normal charge at all.

1. [ ] ~~**Full normal charge on string B alone**~~ — **not done.** See the note above
2. [x] **Disconnect completely** — both terminals, nothing attached
3. [x] Read each battery at 24 hours, then daily — *one reading settled it*

| Day | Position 3 | Position 4 |
|---|---|---|
| *31 July, in the boat, 24 h* | 6.02 | 6.66 |
| *6 August, in the boat, 48 h* | 6.01 | 6.54 |
| **~3 — 1 September, isolated** | **5.87** — *fell 0.14 below its plateau* | **6.54** — *held, above the 6.42–6.45 ceiling* |

**No further rows were taken.** Both verdicts were in, and the remaining readings
would only have watched scrap decline.

### Interpretation

> **A healthy Lifeline absorbent glass mat (AGM) in isolation loses only a few percent per _month_.**
> **Any battery that drops measurably over several days has an internal short.**

| | Means | Then |
|---|---|---|
| Holds steady | **Sulfated** | Equalization may recover it |
| **Drops measurably** | **Internally shorted** | **Scrap. No voltage will fix it** |

**Position 3 dropped — scrap.** **Position 4 held, but it held *above* its ceiling**,
which this table does not anticipate: a battery reading high with nothing connected has
concentrated electrolyte, not surplus charge. **Also scrap** — an AGM cannot be
re-watered. [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §5.2.

~~⚠️ **Do not leave position 3 sitting near 6.0 V for weeks**~~ — moot. It is at
**5.87 V and shorted**; there is nothing left to preserve.

---

## Step 5 — Equalize string A

**Only after Steps 2–4.** Lifeline publish two specifications. The technical note
gives a band; the [Technical Manual](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Lifeline-Technical-Manual.pdf),
section 5.5, gives a temperature-compensated figure. **Use the manual's.**

| | |
|---|---|
| Voltage — string of two 6 V | **15.58 V at 70°F** (Table 5-2; 15.48 at 77°F, 15.73 at 60°F) |
| Voltage — **per 6 V battery** | **7.79 V** — *"for a 6 volt battery, divide the voltage by 2"* |
| Duration | **8 hours** (the note says 6–8) |
| Precondition | A normal charge completed, batteries **at float** |
| Repeats | **One cycle, then capacity-test.** See below — *not* 2–3 on the trot |
| Current | Not critical — 5–20 A typical |

> ⭐ **Run one cycle, then test — Lifeline, 7 August 2026.** *"I would not perform
> multiple conditioning cycles back-to-back simply based on voltage. Let the capacity
> test determine whether another cycle is justified."* A second cycle is warranted
> only if the first produced **a meaningful capacity improvement that still falls
> short**. *"If repeated conditioning produces little or no improvement, additional
> high-voltage charging is unlikely to restore useful capacity"* — at which point
> further cycles are just cooking four-year-old batteries below the waterline.

The note's 15.5–16.3 V band is the temperature curve flattened. **16.3 V is its
30°F value** — applying that to a compartment at 70°F would badly overcharge.
Measure battery temperature and read the figure off the table.

### ⚠️ Before starting

- [ ] **String B disconnected and isolated** — non-negotiable
- [ ] **Disconnect sensitive DC loads.** 15.5 V is above normal system voltage and
      can damage electronics. Magnum's own warning: *"Ensure the DC loads will not
      be damaged by the higher voltage… If in doubt, disconnect the DC loads."*
      **House switch off isolates the loads while the charger still reaches the
      bank**
- [ ] **Ventilate.** AGMs gas somewhat at 15.5 V, and Lifeline stress that *"there is
      always more heat generation during an elevated-voltage conditioning charge."*
      **This compartment is closed and below the waterline** — open it up
- [ ] **Have a way to monitor case temperature**

> ⭐ **Stop temperature: 130 °F / 55 °C — Lifeline, 7 August 2026.** Their own recovery
> procedures use it, and *"I would certainly not allow a battery to approach that."*
>
> **Abort immediately on any of these**, without waiting for a number:
>
> - **Heating rapidly relative to the other batteries**
> - **Abnormal swelling**
> - **Heavy venting**
> - **An unusual odour**
> - **A temperature that keeps climbing rather than stabilising**
>
> Thermal runaway is a real valve-regulated lead-acid (VRLA) hazard when voltage or
> temperature goes excessive — the reason temperature compensation must stay active
> throughout.

### Procedure on the Magnum

1. [ ] Run a **normal full charge** until it reaches **`Float`** or **`Full Charge`**
2. [ ] **Hold `ON/OFF CHARGER` for about 5 seconds** until the display reads
       `Equalizing`
3. [ ] It runs **4 hours at 15.5 V**, then returns to float automatically
4. [ ] **Re-trigger once** to reach the manual's **8 hours**
5. [ ] Monitor **case temperature** throughout — **stop at 130 °F / 55 °C**, or on
       any abort signal above
6. [ ] Record current periodically: ______ A
7. [ ] **Let the batteries cool and rest**, then go to Step 6

> **`AGM 1` is the right battery type to keep** — `AGM 2` and `GEL` disable
> equalization entirely by setting the equalize voltage equal to absorption.

**Then stop and capacity-test.** A second cycle is decided by Step 6's result, not by
what the resting voltage looks like.

---

## Step 6 — Did it work?

### Procedure

1. [ ] **Full normal charge**, then rest **24 hours**
2. [ ] Read string A and both batteries

| | Before *(31 Jul)* | After |
|---|---|---|
| Position 1 | 6.39 | ______ |
| Position 2 | 6.29 | ______ |
| **String A** | 12.68 | ______ |

3. [ ] **Next charge: record the tail current** at 30 min, 1 h, 2 h, 2 h 50 m
4. [ ] **Capacity test.** Two versions — run whichever is practical:
       - **Boat-practical:** discharge at a known steady load, counting amp-hours,
         until string A reaches 50% (≈12.1 V under light load). **Close to 110 Ah
         delivered means the pair is serviceable**
       - **Lifeline's own** ([manual](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Lifeline-Technical-Manual.pdf), section 5.8): stabilize at 68–86°F for
         24 h, full charge, then discharge at a **constant 25 A until 10.5 V**
         (5.25 V per 6 V battery) and compare the minutes against the published 25 A
         reserve rating. **Under 80% → condition again and retest. Under 50% →
         replace.** Stricter, and it needs a 25 A load you can hold steady

> ⚠️ **The two tests both turn on "110 Ah" and mean opposite things by it.** The
> boat-practical version stops at 50% state of charge, so **110 Ah delivered is a
> pass** — the string held its 220 Ah. Lifeline's runs to 10.5 V, the floor, so
> **110 Ah delivered is 50% of rating and a replacement.** The number is the same
> because the endpoints are not. Record which test was run alongside the figure.
>
> *Scored against **220 Ah**, not 110: two 220 Ah 6 V batteries in series are a
> 220 Ah 12 V string — series doubles voltage and leaves capacity alone. The 110 Ah
> that appears elsewhere is the* usable *half at 50% depth of discharge (DOD),
> which is a different quantity.*

### Interpretation

| Result | Means |
|---|---|
| **Rest near 12.85 V, tail below ~1.1 A, ~110 Ah delivered to the 50% point** | **Recovered.** Good for a season or two |
| **Rest still ~12.68 V, little change** | Sulfation too hard to reverse. **The conversion moves up the calendar** |
| Partial improvement | **A measured capacity gain** justifies one more cycle. A better-looking *voltage* does not |

*End-amps for a 220 Ah string is **~1.1 A**, half the 2.2 A figure used for the
full bank.*

> ⚠️ **The 12.85 V pass mark is looser than Lifeline's own.** The manual's FAQ 9
> gives fully charged as **2.17 V/cell or higher — 13.0 V for a 12 V battery** after
> at least 4 hours' rest, "regardless of the battery temperature." The 12.85 V here
> comes from the state of charge (SOC) table in
> [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §5.3. A
> string resting at 12.85 would pass this step and still fall short of the manual's
> definition — worth knowing before calling the bank recovered.

---

## Decision points

| After | If | Then |
|---|---|---|
| **Step 1** | String B takes little or nothing | **Position 3 is refusing charge** — measured rather than deduced |
| **Step 4** | ✅ Position 3 self-discharged — **5.87 V** | **String B is scrap.** Don't attempt equalization on it. **Position 4 is scrap too**, on a separate finding: 6.54 V isolated is water loss, not charge |
| **Step 4** | ~~Position 3 holds steady~~ | ~~Consider equalizing string B separately~~ — did not occur |
| **Step 6** | String A recovers | Run on it until the conversion |
| **Step 6** | String A doesn't recover | **110 usable amp-hours will not carry a season.** Bring the conversion forward |

---

## ✅ Lifeline have answered — 7 August 2026

**The routine in Step 5 is theirs, and Step 4 was rewritten on their advice.** Full
reply, all seven questions, in
[Lifeline Enquiry](https://github.com/hishma/svpacificloon/wiki/Lifeline-Enquiry).

**What they changed in this plan**

| | |
|---|---|
| **Step 4** | Full-charge string B *before* isolating it. The test is meaningless from a part-charged start |
| **Step 5** | **One** conditioning cycle, then capacity-test. Not 2–3 back-to-back |
| **Step 5** | **130 °F / 55 °C hard stop**, plus five abort signals |
| **Step 6** | Capacity, not voltage, decides whether to condition again |

**What they confirmed:** 15.58 V at 70 °F, 8 hours' duration, re-triggering the
Magnum's 4-hour function to get there, and that **string A alone is *"perfectly
acceptable electrically"*** as a 220 Ah house bank if it passes testing.

> ⚠️ **And they raised the priority of Step 2.** Three times over, they decline to
> draw conclusions from measurements taken while the strings are paralleled —
> including the position 4 mechanism in
> [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §1 Finding 1
> and the 5-minute bulk stage in §4. **Splitting the strings is now the gate on
> nearly every open question about this bank.**
