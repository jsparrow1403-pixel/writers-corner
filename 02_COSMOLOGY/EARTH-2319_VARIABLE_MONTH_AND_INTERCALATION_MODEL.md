# EARTH-2319 — VARIABLE MONTH AND INTERCALATION MODEL

**Department:** 02 — Cosmology  
**Status:** UPDATED PROPOSAL — creator-selected month-count pattern retained; leap-year correction proposed; observed lunar alignment remains under development  
**Canon status:** NOT APPROVED — Creator review pending  
**Naming:** Intentionally deferred

---

## 1. DESIGN QUESTION

The creator has accepted the 396-day year and the following month-count pattern as the working calendar design: two 32-day months, eight 33-day months and two 34-day months. The order of these months, their placement relative to seasons and the lunar correction rule remain open. The rare auspicious 28th occurrence is a separate design question.

The arithmetic is straightforward:

- 12 × 33 = 396 local days.
- 2 × 34 + 10 × 33 = 398 local days, which adds two days.
- A balanced alternative is 2 × 34 + 2 × 32 + 8 × 33 = 396 local days.
- The selected working pattern is 2 × 32 + 8 × 33 + 2 × 34 = 396 local days.

Therefore, two 34-day months are not automatically a problem. They become a problem only if no shorter month or other correction balances them.

---

## 2. UPDATED LUNAR MODEL INPUT

The companion [Lunar Perturbation and Calendar Alignment Report](EARTH-2319_LUNAR_PERTURBATION_AND_CALENDAR_ALIGNMENT_REPORT.md) recalibrates the Moon in a full star + eight planets + Earth-2319 + Moon model.

Working values:
- Mean synodic period: 30.25 Earth days.
- Local solar day: 22 hours.
- Mean synodic period: 33 local days.
- Common civil year: 396 local days.
- Mean astronomical-year target: 396.2422 local days = 363.2220167 Earth-standard days.
- Previous lunar semi-major axis: 376,681 km, calibrated for the old 363-day orbit; historical pending new full-system integration.
- Revised analytical target: 33-local-day synodic phase cycle, requiring a 27.9243899-Earth-day mean sidereal lunar period in the first-order model.

The mean phase cycle is matched to 33 local days, but actual conjunction-to-conjunction intervals vary.

---

## 3. 40-YEAR CALENDAR EXPERIMENT

A 40-Earth-standard-year integration including the star, all eight planets, Earth-2319 and the Moon was used for the former 363-day orbit. Its counts are historical and must be rerun for the revised leap-year orbit. The starting epoch was set at new Moon and the local civil-day boundary. Each conjunction time was converted into a local calendar date by counting 22-hour local days.

### Individual month lengths

Across 483 date-to-date lunar month intervals, the civil month lengths were:

| Month length | Count |
|---:|---:|
| 32 local days | 37 |
| 33 local days | 411 |
| 34 local days | 35 |

Mean date-to-date month length: approximately 32.998 local days over the finite 40-year sample.

This demonstrates that a lunar-observation calendar can naturally produce 32-, 33- and 34-day months even though the mean phase cycle is 33 local days.

The exact counts depend on the reference epoch, civil-day boundary, lunar orbital elements and model fidelity. They are not a final fixed schedule. This full-system result supersedes the earlier star–Earth-2319–Moon-only count.

### Twelve-lunation blocks

The first 40 consecutive blocks of 12 observed lunations gave:

| Total local days in 12 lunations | Number of blocks |
|---:|---:|
| 395 | 6 |
| 396 | 29 |
| 397 | 5 |

The mean across the 40 blocks was 395.975 local days. The longer 1,000-year full-system integration gives the better mean synodic calibration (30.24996 Earth days); the finite 40-year block sample demonstrates the real variation around the 396-day target.

This is a promising first-pass result: the mean lunar rhythm and the proposed solar year are closely aligned, but individual twelve-lunation blocks can differ by one day in either direction.

---

## 4. CREATOR-SELECTED 396-DAY MONTH DISTRIBUTION

The creator has selected this distribution as the working annual structure:

| Month length | Number of months | Total days contributed |
|---:|---:|---:|
| 32 days | 2 | 64 |
| 33 days | 8 | 264 |
| 34 days | 2 | 68 |
| **Total** | **12** | **396** |

This is now the adopted design direction for further calculations. It is not yet a fixed sequence: which month numbers receive 32, 33 or 34 days will be determined after the lunar phase and seasonal-boundary tests. The distribution may be rearranged between years if the chosen lunar correction system requires it, while preserving the annual total.

A useful mathematical observation is that the year can be grouped into four three-month calendar blocks. One promising seasonal-alignment candidate is 33+33+34, 33+33+34, 32+33+33 and 32+33+33 days, giving civil blocks of 100, 100, 98 and 98 days. This approximates the provisional unequal astronomical seasons more closely than four equal 99-day blocks in the current periapsis test. It is only a candidate; the final orbital orientation and calendar epoch remain open.

---

## 5. A BALANCED 396-DAY YEAR

If the creator wants every civil year to contain exactly 396 days, the observed lunar months can be adjusted by a transparent rule.

Possible balanced patterns include:

| Pattern | Total |
|---|---:|
| 12 × 33 | 396 |
| 1 × 32 + 10 × 33 + 1 × 34 | 396 |
| 2 × 32 + 8 × 33 + 2 × 34 | 396 |

The numerical experiment shows that these patterns are possible, but it does not prove one pattern should repeat every year. Month lengths should be assigned from the actual conjunction sequence and the year-boundary rule.

### Proposed correction rule — not yet approved

1. Start each observational month at the new-Moon conjunction or at the civil date assigned to it.
2. Let the actual conjunction timing determine whether the date-to-date month is 32, 33 or 34 local days.
3. At the annual solar boundary, compare the sum of the twelve month lengths with the required 396-day year.
4. If the lunar sequence totals 395 days, add one civil day to a designated month (making it 34 days).
5. If the lunar sequence totals 397 days, remove one civil day from a designated month (making it 32 days).
6. If it totals 396 days, no correction is needed.

This makes the civil year exact while preserving the observed lunar rhythm as closely as possible. The rule for which month receives the correction remains open.

---

## 6. HOW THE SPECIAL 28TH COULD FIT

There are two different concepts which must not be confused.

### A. Narrow 28th angular interval

Historical astronomical sources describe an unequal 28-member arrangement in which the additional interval is narrow. The Moon would cross such a fixed interval once per sidereal lunar orbit, approximately every 30.46 local days in the current model.

Therefore, the narrow interval itself is not rare. It is a recurring part of the Moon's path.

### B. Rare 28th calendar occurrence

The creator's idea of a rare auspicious 28th can instead be developed as a special event associated with a calendar correction or a defined rare celestial configuration.

Possible future design:
- The 28th event is not counted as an ordinary month or a permanently recurring day.
- It is declared only when a specified astronomical condition is met.
- It may coincide with an annual calendar correction, a particular Moon position, a node crossing or a planetary alignment.
- The event may designate the day or short period in which the calendar correction is observed.

No trigger is selected. Its frequency must be calculated only after the creator approves the condition.

### C. Combined model — current recommendation for investigation

Keep the mathematical sky grid separate from the civil calendar:
- Use the 27 regular divisions as the working coordinate framework.
- Retain a narrow 28th interval as a historical-inspired alternative.
- Investigate a separate rare 28th occurrence that can mark an intercalary adjustment or exceptional celestial configuration.
- Do not add or subtract a civil day automatically just because the Moon crosses the narrow interval.

This gives the creator a special 28th concept without making the calendar arithmetically inconsistent.

---

## 7. WHAT THE 40-YEAR TEST DOES NOT PROVE

- It does not establish the final 28th event trigger.
- It does not prove a stable recurrence interval for that event.
- It does not include all planets, Earth-2319's oblateness or tidal evolution.
- It does not calculate a final 1,000-year or 10,000-year calendar cycle.
- It does not account for local visibility, time zones or the final civil meridian.
- The 32/33/34-day counts depend on the chosen epoch and the rule for assigning conjunctions to civil dates.

The calendar should be retested after the Moon's full N-body and tidal model is completed.

---

## 8. RECOMMENDATION

The creator has now selected two 34-day and two 32-day months as part of the 396-day civil year; their month positions remain provisional.

Retain 396 local days as the annual length and use the creator-selected distribution of 2 × 32, 8 × 33 and 2 × 34 days. Test the proposed month order against the solar season boundaries. Track actual lunar phases separately until a phase-to-civil-calendar rule is demonstrated.

Develop the 28th as a rare auspicious calendar occurrence only after defining a measurable trigger and calculating how often it happens. The narrow 28th angular interval and the rare 28th calendar event may be related, but they are not the same thing.

---

## 9. HISTORICAL RESEARCH REFERENCES

- IGNCA, *The Hindu Calendar*: https://ignca.gov.in/Asi_data/34958.pdf — describes equal 27 divisions and historical unequal 28-member arrangements, including a narrow additional interval.
- Pustakalaya, *The Nakṣatras: India's Lunar Asterisms*: https://pustakalaya-org.github.io/vol12-jyotisa/chapter04_nakshatra_system.html — explains the distinction between stellar asterisms and equal ecliptic divisions.
- MNRAS, *Dynamic portrait of the planetary 2/1 mean-motion resonance*: https://academic.oup.com/mnras/article/387/2/747/1023758 — reference for critical-angle analysis; not a calendar source.

These historical systems are references for design, not a claim that one calendar arrangement was universally used.


## 9. REVISED LEAP-YEAR FRAMEWORK

The 396-day common year is retained, but the mean astronomical year is now provisionally 396.2422 local solar days. The proposed 128-year correction inserts one intercalary day every fourth year except the 128th year of the cycle, giving 31 leap days per 128 years and a mean civil year of 396.2421875 days. The intercalary day sits outside the twelve ordinary months in this proposal. See [Leap-Year and Solar-Day Calibration](EARTH-2319_LEAP_YEAR_AND_SOLAR_DAY_CALIBRATION.md).

The lunar phase cycle remains an independent observed cycle. A target mean synodic interval of 33 local days gives twelve ideal lunations in 396 local days, but actual conjunction times vary. The solar leap day corrects seasonal drift; it does not by itself correct every observed lunar month. The 40-year conjunction counts and old 376,681 km lunar calibration belong to the earlier orbital model and require new integration.

## 10. PROVISIONAL MONTH ORDER FOR SEASONAL FIT

One candidate sequence that preserves the selected distribution and the four three-month blocks is:

| Month | Length | Cumulative day |
|---:|---:|---:|
| 01 | 33 | 33 |
| 02 | 33 | 66 |
| 03 | 34 | 100 |
| 04 | 33 | 133 |
| 05 | 33 | 166 |
| 06 | 34 | 200 |
| 07 | 32 | 232 |
| 08 | 33 | 265 |
| 09 | 33 | 298 |
| 10 | 32 | 330 |
| 11 | 33 | 363 |
| 12 | 33 | 396 |

This gives blocks of 100, 100, 98 and 98 days. It is a mathematical candidate, not a creator-approved final month order. The leap day is outside the months and is provisionally inserted after the final day of every fourth year, except at the end of each 128-year cycle.
