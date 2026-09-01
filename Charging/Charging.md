Index and summary for this folder. The detail lives in the documents listed
below; this page is the orientation.

---

## TL;DR

**The house bank is sulfated, not shorted.** It accepts only 1.5 A after three
hours of absorption yet rests at 12.68 V — roughly 66–79 Ah locked up as hard
sulfate. Lifeline publish a procedure for reversing it.

> ⚠️ **26 August qualifies that, and the news is better than it reads.** Every
> acceptance figure above was measured on a **nearly-full** bank, which tapers at
> once whatever its condition. Charged from **44.6 Ah down**, the bank took **~64 A**
> — and **~90% of it went into string A**, ~58 A against string B's ~6 A. **The good
> pair accepts charge vigorously, and the fault is concentrated in string B.**
>
> The resting-voltage evidence stands, because rest voltage does not care how the
> bank was charged — but it is a *whole-bank* figure that string B drags down, and
> **string A has never been rested on its own.** Step 3 is the first reading that
> separates them.
> [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §5.1.

**The leading explanation is structural, and it is well supported.** No
charge source terminates on acceptance current, and the Magnum skips absorption
entirely above 12.8 V, which motoring in for 30 minutes guarantees. On that account
**the bank has never had a reliable path to a complete charge.**

**The charger and regulator have been aboard since 2009 and neither has been
altered.** If this system undercharges, it has undercharged since it was installed —
and §4 measures it doing so. **How many banks that has cost is unknown**: the records
before 2024 are incomplete, and they do not establish how long the previous bank
lasted (timeline in
[DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §9).

Still against it: several contributing faults turned out to be configuration and
wiring, already corrected for nothing — and **position 3 may simply be a bad unit**,
which four years against a five-year warranty does not rule out. The evidence is
separated three ways in
[DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) §1.
It matters because buying components is a bet on the diagnosis, while the cheap items
that *reveal* whether the bank now reaches full are not.

**The plan — three tracks, and only C is a decision:**

| | Track | What | Cost |
|---|---|---|---|
| **A** | **Solar** | Two SmartSolar 75/10 and 145 W of panels — the only source aboard that terminates on tail current | **Already incurred** |
| **B1** | **Immediate work** | Split the strings, correct configurations, one relocated wire. **Gets the season finished** | **$0** |
| **B2** | B1 + the monitor, optionally the regulator | Pulls forward what C2 and C3 buy anyway, and turns the season into evidence | $148.22 – $733.21 |
| **C1** | Replace with absorbent glass mat (AGM) | 4 × GPL-4CT, no other change | $3,505.36 over ten years |
| **C2** | AGM + components | Monitor, charger/inverter, regulator — in that order, cumulatively | $3,653.58 – $4,683.57 |
| **C3** | **Lithium — recommended** | 2 × lithium iron phosphate (LFP) Smart 200 Ah + battery management system (BMS) + charger/inverter + monitor + regulator | **$4,201.76** |

*Ten-year figures, hardware only. Spares are a separate ~$600–750 decision.*
**C3 costs the same as C2b and less than C2c, while carrying 45% more usable
capacity — and it has the lowest cost per usable amp-hour on the board.** C1 is
cheaper outright, but it is the configuration that just failed. *Full comparison in [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy#2-track-c--replacing-the-bank-costed-over-ten-years) §2.*

*Hardware only — labour, American Boat and Yacht Council (ABYC) compliance and scheduling are tracked separately. The like-for-like comparison against AGM is in [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy#2-track-c--replacing-the-bank-costed-over-ten-years) §2.*

**Not doing:** replacing with AGM. Costed over ten years in
[DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy#2-track-c--replacing-the-bank-costed-over-ten-years) §2,
two AGM banks come to **$3,505** against **$3,469** for lithium at 45% more usable
capacity — so AGM is dearer *and* smaller, before any argument about chemistry.

**The basis for buying twice:** Lifeline warrant these batteries for five years, and
the current bank failed inside that. **Five years is the planning assumption for any
replacement AGM bank** — longer would be welcome and cannot be counted on.

**⭐ The sizing rule is settled: as much capacity as fits the compartment at a
reasonable price.** Power needs are expected to keep growing, so the binding
constraint is physical space, not a calculated daily figure. **That leaves one real
gate on the battery order — the compartment height profile.** Daily consumption is
still worth measuring, but it validates the choice rather than deciding it.

---

## The documents

| File | What it is |
|---|---|
| [Executive Summary](https://github.com/hishma/svpacificloon/wiki/Executive-Summary) | **Non-technical, one page, shareable.** What is wrong, why, the three options with costs, and the recommendation. Written for someone who does not want the detail |
| [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) | The main document — diagnosis, measurements, diagnostic protocol, settings corrections, and the full replacement analysis |
| [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) | **Start here for the plan.** Component-by-component inventory, the four options assessed, and a phased path to lithium |
| [Battery Comparison](https://github.com/hishma/svpacificloon/wiki/Battery-Comparison) | Five battery options priced and compared side by side, with decision logic |
| [LFP Conversion Costs](https://github.com/hishma/svpacificloon/wiki/LFP-Conversion-Costs) | The **whole** conversion costed — regulator, shore charging, fusing, mounting — not just the battery slice |
| [LFP Options](https://github.com/hishma/svpacificloon/wiki/LFP-Options) | The detailed reasoning behind the lithium decisions — alternatives considered, criteria applied. Reference, not a plan |
| [Sensata Enquiry](https://github.com/hishma/svpacificloon/wiki/Sensata-Enquiry) | Enquiry about upgrading inverter firmware Rev 1.8. **Not yet sent** |
| [Lifeline Enquiry](https://github.com/hishma/svpacificloon/wiki/Lifeline-Enquiry) | Request for a custom **conditioning** routine for string A. **Answered 7 August: one 8-hour conditioning charge, then a capacity test — and two of our conclusions challenged.** No longer gates Step 5 |
| [Epoch Enquiry](https://github.com/hishma/svpacificloon/wiki/Epoch-Enquiry) | **Answered 4 August: the BMS does publish Distributed Voltage and Current Control (DVCC) charge limits.** The Epoch meets the pre-disconnect criterion and stays second on other grounds |
| [Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan) | **Step-by-step procedure** for splitting, testing and equalizing the existing bank — with decision points |
| [Bank Recovery Field Card](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Field-Card) | The plan's **actions only**, in the order they happen, for use at the boat. The plan stays authoritative |
| [Diagnostic Sessions](https://github.com/hishma/svpacificloon/wiki/Diagnostic-Sessions) | **Record** of the seven sessions, 30 July to 26 August — what was done, what was found, what's still outstanding |
| [MC612 Programming Procedure](https://github.com/hishma/svpacificloon/wiki/MC612-Programming-Procedure) | Field card for reprogramming the Balmar MC-612, written to be read on a phone at the boat |
| ⭐ [Open Questions](https://github.com/hishma/svpacificloon/wiki/Open-Questions) | **Everything outstanding, in one place, ranked** — what to find out at the boat, what it decides, and which decisions are waiting on it |
| [Documentation Status](https://github.com/hishma/svpacificloon/wiki/Documentation-Status) | Which components we have manuals and specs for, which we don't, and what still needs identifying |
| [Solar Shopping List](https://github.com/hishma/svpacificloon/wiki/Solar-Shopping-List) | Parts, what's on hand, what's pending |
| [Solar Controller Wiring](https://github.com/hishma/svpacificloon/wiki/Solar-Controller-Wiring) | Where the maximum power point tracking (MPPT) output lands, fusing and placement rules |
| [Wiring diagrams](https://github.com/hishma/svpacificloon/tree/main/manuals/Charging) | Positive and negative charging-wire diagrams, in the manuals repo |
| [Charging manuals](https://github.com/hishma/svpacificloon/tree/main/manuals/Charging) | Every datasheet and manual, listed by component below |

See [Documentation Status](https://github.com/hishma/svpacificloon/wiki/Documentation-Status) for what each component has
and hasn't got, and for two files that need renaming or deleting.

---

## The core diagnosis

**Three findings, the first two causally linked.**

**A battery has failed.** Position 3 will not hold charge and position 4 is driven
far above what a 6 V AGM can sit at. Measured immediately after a complete shore
charge on 30 July: **6.06 V and 6.81 V** — a 0.75 V split, against **6.49 / 6.39**
for string A. Because the strings are paralleled, string B caps the whole bank —
and **the imbalance widens under charge, so every cycle damages position 4
further.**

⚠️ **The mechanism behind position 4 is the leading explanation, not a proven one.**
Lifeline decline to draw it from these readings, because every one was taken with the
strings paralleled — the condition that cannot separate string A feeding string B
from uneven division inside string B from water loss in position 4. The three
candidates and what each would mean are in
[DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §1.
**Splitting the strings distinguishes them, and nothing short of it does.**

**But the leading explanation is systemic rather than the battery** — with the caveat above that it is not proven. No charge source on the boat
terminates absorption on acceptance current. The MC-612 terminates on field
percentage and holds absorption at 14.18 V against a 14.4 V requirement; the
Magnum terminates on a 1.5-hour timer that turns out to be a *derived* value, not
a chosen one — the ME-RC has no absorb-time setting, only a bank-capacity figure
it looks the duration up from. Chronic undercharge is the primary failure mode
for Lifeline AGMs, and it is the most likely reason a battery failed at four
years instead of eight.

**Settings read at the panel 30 July 2026 narrowed this.** The Magnum is on
`AGM 1` with a working temperature sensor, landing absorption at ~14.42 V against
a measured 14.45 V — right on Lifeline spec. **Its absorption voltage was never
the problem; the 90-minute duration was.** `Batt AmpHrs` has since been raised
from 400 to 1000, doubling absorption to 3 hours.

**And the Magnum has a second undercharge path.** Confirmed from the manuals: on
connecting shore power the charger reads resting voltage, and **above 12.8 V it
skips bulk and absorption entirely and floats.** A partially charged bank arriving
at the dock above that threshold never gets an absorption cycle at all —
independent of how the absorb time is set, and not adjustable. Some "complete"
shore charges will have delivered nothing but float.

**Caveat.** Every measurement in §4 was taken with the Nanopulser injecting
10 kHz across the bank. The diagnosis is formally blocked until the full set is
repeated with it removed.

**Consequence — and the 31 July measurements largely answered it.** Earlier
revisions called the bank at or near end of service. **The evidence now points to
sulfation rather than a shorted cell**, which is treatable.

After a full charge cycle the bank **accepted only 1.5 A** — below the 2.2 A
end-amps figure, so it takes no more charge — yet **rests at 12.68 V**, around
82–85% state of charge (SOC). *"A sulfated battery will be 'finished' charging, yet only have an open-circuit voltage (OCV)
of 12.2–12.5 volts"* is Lifeline's own description. Roughly **66–79 Ah is locked up
as hard sulfate**, and **Lifeline recommend equalizing their AGMs** to reverse
exactly that — their technical note says 15.5–16.3 V for 6–8 hours, while the
technical manual, section 5.5, is more precise: **8 hours at a temperature-compensated
voltage — 15.58 V at 70°F**, and **halved for 6 V batteries, so 7.79 V each**.

⚠️ **But not on the assembled bank.** Position 4 still rests at 6.66 V, above what
a 6 V AGM can hold unaided, so string A is still feeding string B. **Split the
strings first**, then equalize string A on its own.

If replacement is the answer, Lifeline prohibit mixing new and old within a bank —
so it is all four.

---

## The four workstreams

| Thread | State |
|---|---|
| **Diagnostics** ([Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan)) | **Step 1 done, 26 August** — string B takes 3–9% of the charge current. **Step 2, the split, is next.** The millivolt drop test is skipped |
| **Settings corrections** (§6) | Fully specified, field card ready. Path A — the PRG-4 → PRG-2 preset swap — is the low-effort route for a bank being replaced within a year. §6.1 rewritten against the Magnum manuals: absorption time is not a settable parameter, it is a lookup from the declared bank capacity |
| **Solar** | Two SmartSolar 75/10 and 145 W of SunPower flex. **Terminations settled** — positives to the ANL stud lug via EGIS breakers and bus, negatives to the load side of the shunt. Stud is 5/16". Remaining check: cable OD against the 6 mm gland ports |
| **Replacement** ([LFP Options](https://github.com/hishma/svpacificloon/wiki/LFP-Options)) | Converged on Option B — see below |

**The solar finding worth repeating:** the MPPTs are the only charge source on
this boat capable of terminating absorption on tail current — the criterion whose
absence caused everything above. Set it deliberately; do not leave absorption on
Victron's adaptive default, which reproduces the same early-termination failure by
a third route.

---

## Where the replacement decision landed

**Option B — two Victron LFP Smart 200 Ah plus a Smart BMS 12/200.** Roughly
$2,700–3,400 for 400 Ah, and the best fit in the envelope: side-mounted they
stand 5.98 in high against 10 in available, 25.28 in of the 28 in width.

The pre-disconnect signal — a BMS that commands charge sources to stand down
rather than opening a contactor unannounced — eliminated **Battle Born**, which has
no such mechanism.

**Epoch meet the criterion**: their BMS publishes charge and discharge limits under
DVCC, confirmed by Epoch on 4 August. They stay second on other grounds — **no
discrete output, so a Cerbo is mandatory**, protection is a two-bus controller area network (CAN) chain with
documented sync-loss fallbacks where the Smart BMS 12/200 cannot drop the alternator
by wiring, and Epoch decline to recommend an alternator architecture. See
[Epoch Enquiry](https://github.com/hishma/svpacificloon/wiki/Epoch-Enquiry).

Two later findings reshuffled the rest:

- **Heating stopped being a differentiator.** The compartment sits at or below the
  waterline, local water rarely drops below 40 °F, the boat winters on shore
  power, and the failure mode is benign — charging is blocked, nothing is
  damaged. Epoch lost its main advantage.
- **The Smart BMS 12/200 dissolves the load-dump problem in hardware.** It sits
  between the alternator and the lithium bank, so the alternator never loses its
  load. That collapsed the closed-loop CAN argument, which had been the main
  technical case for the ARCO Zeus over the Wakespeed WS500.
- **Then §12.5 was rewritten against both manufacturers' own datasheets, and the
  recommendation reversed to the WS500.** Five claimed Zeus advantages did not
  survive — Victron CAN, NMEA 2000, size, field polarity and the discrete BMS
  input are all on both. What remains is a narrower trade: the Zeus is the better
  instrument, the WS500 the better regulator.

**The ingress counter-argument largely collapsed on 30 July.** It had been the
strongest case for Option C — ingress protection rating IP22 on the Smart line against IP65 on NG. But
Victron's BMS datasheet shows the **Smart BMS 12/200 is IP65 while NG's mandatory
Lynx Smart BMS is IP22.** Neither option is a sealed system; one has sealed
batteries and an unsealed BMS, the other the reverse.

**Real pricing settled it — on space and system cost, not architecture.** With
Fisheries figures for every component, 400 Ah costs **$3,023 as Option B** against
**$3,691–3,904 as Option C**. The Lynx was overpriced in the old estimate by half,
but it *"is part of the Lynx Distribution System"* and needs one or two
distributors alongside it, so system-to-system the gap is **$667–880** — or
**$517–730** once B is given a SmartShunt for SOC parity.

C is the better-integrated system: native NMEA 2000, SOC built in, a contactor as
main switch, a pre-charge circuit, and no 100 A alternator ceiling. **But it needs
two or three modules mounted where B needs one**, in a compartment whose batteries
alone take 25 of 28 inches. **Conclusion: B** — with C deserving another look if
the unmeasured height profile turns out more generous than assumed.

---

## What is actually blocking

**Gating the battery order — one of three now answered:**

1. **Clear height at 12 in of depth.** ⚠️ **The one real gate, and still
   untouched.** The floor follows the hull curve, so the nominal 10 in figure is not
   the binding measurement. A height profile at 8, 10, 12 and 14 in of depth converts
   the compartment from one ambiguous number into a shape any candidate can be
   checked against. **Since the sizing rule is "as much as fits", this measurement
   is the decision.**
2. ~~Daily amp-hour consumption~~ — **no longer a gate.** Worth measuring to validate
   the choice and inform habits, but it does not change what to buy: the answer is
   the most capacity the space will take at a sensible price.
3. ~~MS2012 inverter software revision~~ — **ANSWERED: Rev 1.8**, below Level 1.
   `Custom` is unavailable, so **the MS2012 cannot be set to LFP voltages and does
   not carry over.** Every lithium option now also needs a replacement charger, or
   unbundling into a separate charger and inverter. That cost is not yet in the
   comparison table.

**Answered 30 July 2026, at the panel:**

- **Battery type is `AGM 1`**, not the Flooded default, and the Magnum battery temperature sensor (BTS) works
  (21 °C). Absorption lands at ~14.42 V predicted against 14.45 V measured —
  correct. The fault was duration alone.
- **`Batt AmpHrs` raised 400 → 1000**, doubling absorption from 90 to 180 minutes.
  1000 was the maximum selectable; the old firmware caps it.
- **The MC-TS-B was found** — the Balmar bank temperature sensor. Its lug is on the
  house bank, but its lead is plugged into **terminal #14 on the MC-612 regulator**, which
  does over-temperature shutdown only. **There has never been any cold-weather
  compensation on the alternator side.** Moving that lead to **#15 on the MC-612** fixes it, and it's
  the cheapest improvement available.
- **MC-TS-A is installed.** All three temperature sensors exist.
- **Alternator identified: Mahle AAK4855**, P/N 11.204.479. A real spec may be
  obtainable under the Mahle number.
- **Nanopulser removed.** The rest measurement set is finally obtainable.
- **ANL stud is 5/16"** — the bus bar order is unblocked.

**Still outstanding on the boat, and cheap:**

- **String B is not yet split, and position 4 is still climbing** — 6.66 V rested
  on 31 July, **6.71 V on charge at 1 August 13:00**, against a 6.42–6.45 ceiling.
  String B's spread is **0.66 V**, and **each charge cycle is damaging position 4.**
- **0.3 A residual draw** with everything off — 7.2 Ah/day, source unidentified.
- **Conditioning is on the table.** Lifeline recommend it on their AGMs, explicitly
  for sailing vessels that can't fully recharge daily. **`AGM 1` is therefore the
  right setting to keep.**
  Use the manual's temperature-compensated figure — **15.58 V at 70°F for 8
  hours**, which is **7.79 V per 6 V battery** — not an arbitrary point in the
  note's 15.5–16.3 V band; 16.3 V is its 30°F value. The manual's own
  threshold in section 5.9 points the same way: more than **0.30 V** of spread between 6 V batteries
  **measured during float charge** calls for conditioning, and string B measured
  **0.75 V** — at rest, so indicative rather than a direct application of the rule.
  ⚠️ **But not until the strings are split** — 15.5 V across the present bank
  would drive position 4 above 8 V. See §5.4.
- The Duo Charge still draws ~500 mA standby: 12 Ah/day, 5.5% of a 220 Ah bank
  every day the boat sits. The largest confirmed drain.
- The inverter's **off-state** draw is unspecified in both manuals and unmeasured.
  Switching it off at the ME-RC does not disconnect it from the battery. (The
  25 W no-load figure applies only while inverting, and current practice already
  avoids that.)

The full list is §10 of the main document.

---

## What happens next

The investigation up to 6 August is recorded in
[Diagnostic Sessions](https://github.com/hishma/svpacificloon/wiki/Diagnostic-Sessions).
What follows is [Bank Recovery Plan](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Plan)
Steps 1–6; the running order at the boat — which evening does what — is on
[Bank Recovery Field Card](https://github.com/hishma/svpacificloon/wiki/Bank-Recovery-Field-Card).

| Step | What | Answers |
|---|---|---|
| ✅ **1** | ~~Clamp readings while the bank is assembled and charging~~ | **DONE 26 August. String B takes ~6 A in bulk and ~1.6 A in absorption against string A's ~58 and ~50** — 3–9% of the charge current |
| **2** | **Split the strings** — relocate 1 and 2, lift out 3 and 4 | **Precondition for every reading below** |
| **3** | Rest 24 h, read both strings independently | Does position 4 fall unaided? Does position 3 rise? |
| **4** | Self-discharge test on string B, several days | **Sulfated, or internally shorted?** |
| **5** | Conditioning charge on string A — 15.58 V at 70 °F for 8 hours | Can the sulfation be reversed? |
| **6** | Capacity test, scored against **220 Ah** | Is string A a season's bank? |

**Step 2 is what unblocks the rest**, and Lifeline make the point three separate
times. Until it is done, further whole-bank readings add little — the paralleled bank
cannot answer the questions being asked of it. Steps 5 and 6 are no longer waiting on
anyone: the routine, the 130 °F / 55 °C hard stop and the capacity thresholds all
came back on 7 August.

**Daily consumption is no longer in this sequence.** It validates the battery choice
rather than deciding it, and the September week is the log that will produce it.

Two jobs away from the bank stay open, both cheap: **moving the MC-TS-B lead from
terminal #14 to #15 on the MC-612 regulator** — the alternator has never had cold-weather compensation, which
matters from autumn rather than now — and **tracing the 0.3 A residual draw**,
confirmed on a settled boat 6 August and still unidentified. The
[Sensata Enquiry](https://github.com/hishma/svpacificloon/wiki/Sensata-Enquiry) is
drafted and still unsent.

---

## Manuals

Datasheets and manuals live in the [manuals repo](https://github.com/hishma/svpacificloon/tree/main/manuals/Charging) — a wiki cannot render a PDF. Blob links open them in the browser.

**Installed now**

| Component | Documents |
|---|---|
| Magnum MS2012 inverter/charger | [MS Series owner's manual](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/64-0007%20G%20%28Owners%20Manual%2C%20MS%20Series%29_1.pdf) · [ME-RC remote](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Magnum%20Energy%20Rev-D-ME-RC%20control%20manual.pdf) |
| Balmar MC-612 regulator | [MC-612 manual (2005–2009)](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/MC-612-Regulator-Manual-2005-2009.pdf) |
| Balmar Digital Duo Charge | [DDC-1224 install & operation](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/SUP-0202-Digital-Duo-Charge-DDC-1224-Installation-and-Operation-Manual-REV.B.pdf) |
| ProMariner ProSafe One | [ProSafe One manual](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/ProSafe-One-Manual.pdf) |
| Lifeline AGM house bank | [technical manual](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Lifeline-Technical-Manual.pdf) — **Doc. 6-0101 Rev. F**, the authoritative source for conditioning *([Lifeline's own copy](https://lifelinebatteries.com/wp-content/uploads/2015/12/6-0101F-Lifeline-Technical-Manual-Final-5-06-19.pdf))* · [can I equalize AGMs?](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Can%20I%20Equalize%20AGM%20Batteries%3F%20-%20Lifeline%20Batteries.pdf) — the blog note, looser than the manual *([original](https://lifelinebatteries.com/blog/can-i-equalize-agm-batteries/))* |
| Beta alternator | [30/45T replacement](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Beta%2030%2045T%20Alternator%20Replacement.pdf) · [belt upgrade V-belt → 6PK](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Beta%20Alternator%20Belt%20Upgrade%20Kit%20-%20V-Belt%20to%20Serpentine%206PK.pdf) |

**Regulator candidates** — the §12.5 comparison

| Component | Documents |
|---|---|
| Wakespeed WS500 *(recommended)* | [product manual](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/WS500-Product-Manual-10.21.24-compressed.pdf) · [datasheet 2022](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Wakespeed-WS500-Data-Sheet-9-26-22.pdf) · [plastic datasheet 2024](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Wakespeed-WS500_Plastic-Data-Sheet-4.12.24.pdf) |
| ARCO Zeus | [datasheet](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/arco-zeus-bluetooth-alternator-regulator-datasheet-pdf.pdf) |

**Battery candidates** — Option B vs C

| Component | Documents |
|---|---|
| Victron LFP Smart 200 Ah *(Option B)* | [Smart LFP datasheet](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Datasheet-12%2C8-%26-25%2C6-Volt-lithium-iron-phosphate-batteries-Smart-EN.pdf) · [200 Ah drawing](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/LiFePO4_25%2C6V-200Ah-Smart.pdf) |
| Victron Smart BMS 12/200 *(Option B)* | [datasheet](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Datasheet-Smart-BMS-12-200-EN.pdf) · [dimension drawing](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Dimensiondrawing-Smart-BMS-12V200A.pdf) · [BMS range overview](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Datasheet-BMS-overview-EN.pdf) |
| Victron Lithium NG *(Option C)* | [NG datasheet](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Datasheet-Lithium-NG-batteries-12%2C8V-25%2C6V-51%2C2V-EN-.pdf) · [NG battery manual](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/173204-Lithium_NG_battery_manual-pdf-en.pdf) · [12.8V 200Ah drawing](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/LiFePO4-Battery-12.8V200Ah-NG.pdf) |
| Lynx Smart BMS NG *(Option C)* | [datasheet](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Datasheet-Lynx-Smart-BMS-NG-EN.pdf) · [NG BMS overview](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Datasheet-BMS-NG-overview-EN.pdf) — the IP22 finding that collapsed the ingress argument |
| Epoch *(eliminated)* | [C12460A quick spec](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/epoch_C12460A_quick_spec_sheet.pdf) · [system confirmation](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Battery_System_Confirmation_C12460A-1.pdf) |

**Replacement charging** — needed because the MS2012 at Rev 1.8 cannot be set to LFP voltages

| Component | Documents |
|---|---|
| Victron MultiPlus 12/1200 | [120V datasheet](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Datasheet-MultiPlus-500-1200VA-120V-EN.pdf) · [manual](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/155314-MultiPlus_500-1200VA_120Vac-pdf-en.pdf) · [12/24/48V datasheet](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/MultiPlus-12V-24V-48V-1200VA.PDF) |
| Victron Phoenix inverter | [VE.Direct 250–1600VA datasheet](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Datasheet-Inverter-VE.Direct-250VA-1600VA-EN.pdf) |

**Wiring diagrams** — [positive](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/charging-positive.svg) · [negative](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/charging-negative.svg)

## What things are called

**The same words are used on every page.** Several parts of this system are easy to
confuse with each other, so each has one name and only that name is used.

| Name | What it is |
|---|---|
| **ANL load stud** | Forward, by the battery. The far side of the ANL 200 A fuse. Carries the run aft, the Magnum charger cable, and the six-way fuse block's feed |
| **Engine-bay stud** | Aft. Carries the alternator, the windlass, and the bilge pump feed |
| **Six-way fuse block** | The glass-fuse block that feeds the Xantrex, the MC-612 and the Duo Charge |
| **Balmar board** | The board the six-way fuse block, the MC-612 and the Duo Charge are mounted on |
| **DC Parallel Panel** | The Blue Sea switch panel — House, Engine, and the key-operated Emergency Cross Connect |
| **AC panel** · **DC panel** | The boat's two distribution panels, by their own labels |
| **Charging schematic** | `pacific-loon-charging-schematic.svg` — the system as it is now |
| **LFP schematic** | `pacific-loon-charging-schematic-future.svg` — the proposed lithium system |
| **Detail A** · **Detail B** | The galvanic isolator; the six-way fuse block with the two Balmar units |

> **Two studs, not one.** A 2/0 cable joins them, so electrically they are a single
> point and the schematics draw them as one. **Physically they are metres apart**, and
> which one a thing lands on is often the answer to a question — so they are always
> named separately in the text.

---

**Diagrams.** Two states — **now**, the system as installed, and **future**, the
proposed lithium conversion — each drawn twice: as a **circuit** in conventional
symbols, and as a **block diagram** with part numbers and cable IDs. The block form is
the readable one; the circuit is the electrical truth. Unlike the four Instruments
network diagrams, none of these is known-stale.

**Now — the system as installed**

| | |
|---|---|
| [`pacific-loon-charging-schematic.svg`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/pacific-loon-charging-schematic.svg) | **Circuit.** Three sources onto one positive stud, the DC Parallel Panel, a shunt per battery. **The bank is drawn at 440 Ah** — what is installed, and what everything is sized for; the 30 August split to one string is a footnote on the drawing. In [DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging) §3 |
| [`pacific-loon-charging-positive.svg`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/pacific-loon-charging-positive.svg) | **Block, positive.** Sources onto the stud, the six-way fuse block and everything it feeds, and the Duo Charge as the start battery's only path |
| [`pacific-loon-charging-negative.svg`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/pacific-loon-charging-negative.svg) | **Block, negative.** 2/0 through the shunt to the negative bus, and the separate start-battery return to engine ground |
| [`pacific-loon-detail-a-galvanic-isolator.svg`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/pacific-loon-detail-a-galvanic-isolator.svg) | **Detail A** — the isolator's internal topology. §3. Retained unchanged at the conversion, so it serves both states |
| [`pacific-loon-detail-b-fuse-block.svg`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/pacific-loon-detail-b-fuse-block.svg) | **Detail B** — the six-way block and the two Balmar units it feeds, with the MC-612's terminals as found. §5.5. No future counterpart: the block empties at the conversion |

**Future — ⚠️ proposed, not installed**

| | |
|---|---|
| [`pacific-loon-charging-schematic-future.svg`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/pacific-loon-charging-schematic-future.svg) | **Circuit.** 2 × LFP Smart 200 Ah behind a Smart BMS 12/200, with the WS500, MultiPlus and BMV-712. In [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) §5 |
| [`pacific-loon-charging-positive-future.svg`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/pacific-loon-charging-positive-future.svg) | **Block, positive.** The BMS as the hub with its three ports named, the Alternator / Starter node sitting outside it, and the Orion XS feeding the start battery |
| [`pacific-loon-charging-negative-future.svg`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/pacific-loon-charging-negative-future.svg) | **Block, negative.** The BMV-712 shunt shared with the WS500, and no second monitor |

**Worksheets** — printable, and meant to be written on.

- [`switch-band-field-check.svg`](https://raw.githubusercontent.com/wiki/hishma/svpacificloon/Charging/switch-band-field-check.svg) — tracing the house, engine and emergency combine switches. Letter portrait, five numbered items. In [DC Upgrade Strategy](https://github.com/hishma/svpacificloon/wiki/DC-Upgrade-Strategy) §5.

Solar documents are listed on [Solar](https://github.com/hishma/svpacificloon/wiki/Solar).

---

## Subfolder

- [**Solar**](https://github.com/hishma/svpacificloon/wiki/Solar) — the solar install: parts, wiring, and what it's blocked on.
