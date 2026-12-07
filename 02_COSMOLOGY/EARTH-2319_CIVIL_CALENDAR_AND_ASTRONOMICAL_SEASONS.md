# EARTH-2319 — CIVIL CALENDAR AND ASTRONOMICAL SEASON FRAMEWORK

**Department:** 02 — Cosmology  
**Status:** DRAFT — Proposed technical framework  
**Canon status:** PROPOSAL — Creator review pending  
**Parent documents:** Planetary Data; Orbital Mechanics; Orbital Stability Audit  
**Naming:** Month labels are temporary. Final month names belong to the language and culture stages.

> This document separates the astronomical year from the lived climate seasons. It preserves the creator-established five seasons while avoiding the assumption that all five are caused by axial tilt.

---

## 1. FIXED DESIGN INPUTS AND PROPOSED VALUES

### Creator-established
- One local solar day is 22 hours.
- The calendar has 12 months.
- Five named seasons: Spring, Summer, Monsoon, Autumn and Winter.
- Seasonal timing differs by hemisphere and region.
- Monsoon is a global season, but rainfall patterns differ.
- Wetland has unpredictable rainfall; Wasteland rarely receives rain.

### Proposed astronomical framework
| Property | Working value |
|---|---:|
| Local solar day | 22 hours |
| Calendar months | 12 |
| Month distribution | 2 × 32, 8 × 33, 2 × 34 days |
| Common civil year | 396 local solar days |
| Leap civil year | 397 local solar days |
| Model B two-body year reference | 396.246307 local solar days |
| Mean year duration | 8,717.3284 hours / 363.2220167 Earth-standard days |
| Proposed leap rule | 63 intercalary days per 256 years |
| Axial tilt | 23.5° |
| Orbital eccentricity | 0.0167 |
| Calendar reference | Northern vernal equinox (proposed) |

The creator-selected calendar arithmetic is exact by construction:

\[
2(32)+8(33)+2(34)=396\text{ local days}
\]

\[
396\times22=8,712\text{ hours}=363\text{ Earth days}
\]

The common civil year is shorter than the current Model B two-body year reference by approximately 0.246307 local day. The proposed 256-year leap cycle (63 intercalary days) averages 396.24609375 local days, differing by about 16.85 seconds per year in the isolated two-body comparison. The final seasonal calendar must track the tropical year after the Model B apparent-solar-longitude and precession model is verified.

---

## 2. THE TWELVE-MONTH STRUCTURE

The creator has selected the following annual distribution: two 32-day months, eight 33-day months and two 34-day months. The order is not fixed yet. This preserves the 396-day year while allowing the calendar to reflect non-uniform lunar and seasonal timing. The month numbers receiving each length will be selected after the lunar phase and solar-season calculations are compared.

Until the language system creates final names, use neutral catalogue labels.

| Month label | Length | Calendar days | Cumulative year days |
|---|---:|---:|---:|
| Month 01 | 33 | 1–33 | 33 |
| Month 02 | 33 | 34–66 | 66 |
| Month 03 | 34 | 67–100 | 100 |
| Month 04 | 33 | 101–133 | 133 |
| Month 05 | 33 | 134–166 | 166 |
| Month 06 | 34 | 167–200 | 200 |
| Month 07 | 32 | 201–232 | 232 |
| Month 08 | 33 | 233–265 | 265 |
| Month 09 | 33 | 266–298 | 298 |
| Month 10 | 32 | 299–330 | 330 |
| Month 11 | 33 | 331–363 | 363 |
| Month 12 | 33 | 364–396 | 396 |

### Proposed year boundary
For an astronomical reference calendar, Year Day 1 may begin at the northern hemisphere's vernal equinox. This is a convenient proposed epoch, not a creator-established cultural tradition.

The exact instant of an equinox is not necessarily midnight at every location. A central reference meridian and a defined time standard will be needed for a civil calendar.

### Lunar month alignment
The Moon's proposed mean synodic cycle is 33 local days. Most months will be 33 days, while two shorter and two longer months provide a non-uniform civil rhythm. Individual conjunction-to-conjunction intervals vary, so the calendar must use a correction rule rather than assume every month boundary exactly matches a new Moon.

This creates a convenient lunar calendar:
- Month begins near the new Moon.
- First quarter near local day 8.
- Full Moon near local day 16–17.
- Last quarter near local day 25.
- Next new Moon near the beginning of the following month.

These are approximate phase landmarks. Exact phase times depend on the orbital model and are not evenly spaced by exact quarter-month intervals.

---

## 3. SOLSTICES, EQUINOXES AND THE FIVE SEASONS

Earth-2319's proposed axial tilt of 23.5° creates the familiar astronomical framework of:
- Two equinoxes, when the star is approximately above the equator.
- A northern summer solstice, when the northern hemisphere is tilted most toward the star.
- A northern winter solstice, when the northern hemisphere is tilted most away from the star.

The southern hemisphere experiences opposite astronomical seasons.

### Approximate annual markers
In a nearly circular orbit, the four astronomical turning points would occur at roughly quarter-year intervals. For a 396-local-day year, a quarter is 99 local days.

However, the exact dates depend on the orientation of the elliptical orbit (the direction of periapsis relative to the equinoxes). That orbital orientation has not yet been assigned.

Therefore this document does **not** lock solstices and equinoxes to exact calendar dates. They will be calculated once the orbital orientation and reference epoch are defined.

### How the five seasons fit the science
Spring, Summer, Autumn and Winter are linked mainly to annual solar geometry, axial tilt, daylight and the response of land and oceans.

Monsoon is different: it is a large-scale seasonal circulation and rainfall regime shaped by land-sea heating contrasts, atmospheric circulation, moisture supply, topography and ocean conditions. It is not simply a fifth equal astronomical quarter.

The creator has established Monsoon as one of Earth-2319's five seasons and as a global seasonal phase. The proposed scientific interpretation is that it is a planet-wide climatic season whose rainfall expression and onset differ strongly by region.

This allows:
- Wetland to experience highly unpredictable rainfall timing.
- Wasteland to remain unusually dry despite the global monsoon phase.
- Mountain regions to experience orographic rainfall and local variations.
- Northern and southern regions to have different seasonal transitions.

No exact month-to-season assignment is made here. The 32/33/34-day pattern is a calendar structure, not a physical cause of weather. It will help record and organise the timing of seasonal transitions; actual weather is governed by atmospheric circulation, ocean conditions, geography and solar heating. Month-to-season assignments require the orbital orientation and climate model.

---

## 4. DAYLIGHT AND POLAR CYCLES

With an axial tilt of 23.5°, the approximate polar circles lie at:

\[
90^\circ-23.5^\circ=66.5^\circ
\]

Locations poleward of approximately 66.5° latitude can experience periods when the star does not set or does not rise, depending on season.

The proposed geography includes:
- Dakhkan Himdweep, an entirely ice-covered southern polar continent.
- Uttar Himdweep, a northern polar continent with green regions, forests and wildlife.

The same axial geometry applies to both poles, but local climate differs because of geography, ocean circulation, ice cover, elevation, atmosphere and heat transport.

A 22-hour rotation changes the length of the day-night cycle, but does not change the basic geometric cause of polar day and polar night.

Exact daylight duration tables require latitude, solar declination and date. They should be generated after the calendar epoch and geographical reference coordinates are fixed.

---

## 5. LOCAL TIME AND LONGITUDE — NAVIGATION VALUE

Earth-2319 rotates 360 degrees in one 22-hour solar day.

\[
360^\circ/22=16.3636^\circ\text{ per local hour}
\]

Therefore:
- 1 local hour corresponds to approximately 16.364° of rotation.
- 1 degree of longitude corresponds to approximately 3 minutes 40 seconds of local solar time.
- 15 degrees corresponds to 55 minutes of local solar time.

This differs from Earth's familiar 15° per hour / 4 minutes per degree.

### Why this matters
A navigator who knows local solar noon and compares it with the time at a known reference meridian can estimate longitude, provided a sufficiently accurate clock or time-transfer method exists.

The traditional navigation system will need:
- A standard reference meridian.
- A timekeeping method.
- A method to determine local solar noon.
- Tables that convert time differences into longitude.
- Latitude observations using the altitude of the celestial pole or other known stars.

---

## 6. CALENDAR AND TIDE CAUTIONS

A 33-day lunar phase cycle provides a convenient monthly rhythm, but it does not mean the ocean tides repeat in exactly the same way every month.

Tides also depend on:
- The Moon's orbital inclination and eccentricity.
- The relative positions of the star, planet and Moon.
- Ocean-basin shape and depth.
- Coastline geometry and seafloor topography.
- Local resonance and weather.

The four ocean meeting points and their visible colour boundaries are creator-established worldbuilding features. Their physical explanation remains a separate research question and is not resolved by this calendar model.

---

## 7. OPEN ITEMS FOR THE NEXT CALCULATION PASS

1. Choose the reference meridian and civil time standard.
2. Define the calendar epoch and exact Year Day 1.
3. Set the orbit's argument of periapsis relative to the equinox.
4. Calculate exact solstice and equinox instants.
5. Generate polar daylight tables for both hemispheres.
6. Build regional seasonal calendars for all continents.
7. Model the global monsoon circulation and regional rainfall differences.
8. Calculate lunar phase times and tidal cycles.
9. Build the planetary ephemeris for navigators.
10. Develop the traditional calendar's cultural and linguistic names only after the language stage.

---

## 8. SCIENTIFIC REFERENCES

- NASA — Seasons and Earth's orbit: https://science.nasa.gov/earth/seasons/
- NASA — Orbits and Kepler's Laws: https://science.nasa.gov/solar-system/orbits-and-keplers-laws/
- NOAA — What is a monsoon?: https://oceanservice.noaa.gov/facts/monsoon.html
- NOAA — Tides and water levels: https://oceanservice.noaa.gov/education/tutorial_tides/
- US Naval Observatory — Astronomical Applications: https://aa.usno.navy.mil/

These sources support the astronomical and atmospheric principles. They do not validate the fictional calendar choices.

---

**End of document.**  
**Status reminder:** Calendar arithmetic is internally consistent with the proposed orbit and lunar phase cycle. Seasonal dates and climate details remain open proposals pending further modelling and creator review.


## 9. SEASON-LENGTH SENSITIVITY TEST — PROVISIONAL ORBIT ORIENTATION

The current orbital model specifies eccentricity 0.0167, but the orientation of periapsis relative to the vernal equinox is not yet formally fixed. Therefore exact season durations cannot yet be treated as final.

For a useful sensitivity case only, place the star's apparent longitude at periapsis near 282° (an Earth-like arrangement in which periapsis occurs near northern winter). With a 363-Earth-day orbit and eccentricity 0.0167, Kepler's equation gives approximate northern-hemisphere astronomical season intervals:

| Interval | Earth-standard days | 22-hour local days |
|---|---:|---:|
| Vernal equinox → summer solstice | 92.23 | 100.61 |
| Summer solstice → autumnal equinox | 93.05 | 101.51 |
| Autumnal equinox → winter solstice | 89.25 | 97.37 |
| Winter solstice → next vernal equinox | 88.47 | 96.51 |
| **Total** | **363.00** | **396.00** |

This demonstrates that the four astronomical seasons need not have equal durations. The orbital orientation changes these values. The table is a test case, not an approved final configuration. Before locking it, integrate the chosen spin-axis orientation and longitude of periapsis into the full ephemeris.

The five-season climate system remains: Spring, Summer, Monsoon, Autumn and Winter. Monsoon should be treated as a climatic circulation/rainfall regime that can overlap or transition between astronomical seasons differently by region, rather than forcing it into a fifth equal quarter. The variable month pattern can help mark and record these transitions, but does not cause them.


## 10. PROVISIONAL MONTH-ORDER CANDIDATE FOR SEASONAL ALIGNMENT

A simple month sequence has been tested against the provisional northern astronomical-season intervals in Section 9. The candidate places the two 34-day months in the first half of the year and the two 32-day months in the second half:

| Month | Length | Cumulative day range | Three-month block |
|---|---:|---:|---|
| Month 01 | 33 | 1–33 | Block A |
| Month 02 | 33 | 34–66 | Block A |
| Month 03 | 34 | 67–100 | Block A |
| Month 04 | 33 | 101–133 | Block B |
| Month 05 | 33 | 134–166 | Block B |
| Month 06 | 34 | 167–200 | Block B |
| Month 07 | 32 | 201–232 | Block C |
| Month 08 | 33 | 233–265 | Block C |
| Month 09 | 33 | 266–298 | Block C |
| Month 10 | 32 | 299–330 | Block D |
| Month 11 | 33 | 331–363 | Block D |
| Month 12 | 33 | 364–396 | Block D |

The four civil blocks are 100, 100, 98 and 98 days. Their cumulative boundaries fall on days 100, 200, 298 and 396. In the provisional orbital-orientation test, the corresponding northern astronomical boundaries occur at approximately 100.61, 202.12, 299.49 and 396 local days. The cumulative offsets are therefore approximately −0.61, −2.12 and −1.49 days before the second, third and fourth seasonal boundaries.

This is a useful candidate because it preserves the exact creator-selected month counts and keeps each three-month block relatively close to the unequal astronomical seasons. It is not a final assignment: the month sequence must be recalculated if the argument of periapsis, calendar epoch or lunar intercalation rule changes. The months should not be permanently equated to seasons, and the Monsoon climate phase may overlap different astronomical seasons in different regions.


## 11. ORBITAL-PERIAPSIS SENSITIVITY TEST

To show why the season calendar cannot be finalised from eccentricity alone, the orbital position of periapsis was varied while holding the 363-Earth-day orbital period and eccentricity 0.0167 fixed. The values below are four successive 90-degree solar-longitude intervals, expressed in 22-hour local days. The first column is the planet's true anomaly at the northern vernal-equinox reference instant in the simplified two-body orbit.

| True anomaly at vernal equinox | Interval 1 | Interval 2 | Interval 3 | Interval 4 |
|---:|---:|---:|---:|---:|
| 0° | 96.90 | 101.10 | 101.10 | 96.90 |
| 45° | 98.97 | 102.00 | 98.97 | 96.05 |
| 78° — current test case | 100.61 | 101.51 | 97.37 | 96.51 |
| 90° | 101.10 | 101.10 | 96.90 | 96.90 |
| 135° | 102.00 | 98.97 | 96.05 | 98.97 |
| 180° | 101.10 | 96.90 | 96.90 | 101.10 |

The sequence and lengths shift as periapsis moves around the orbit, even though the year length and eccentricity remain unchanged. The 78° case is a provisional design example, not a selected fact. The final argument of periapsis should be chosen only after the creator reviews the intended climate and seasonal rhythm. This is also why a fixed month-to-season mapping should not be hard-coded prematurely.


## 12. LEAP-DAY CALENDAR REVISION — PROVISIONAL

The common year remains 396 local solar days with the 2×32 + 8×33 + 2×34 month distribution. The active Model B two-body orbital reference is approximately 396.246307 local days. The current leap proposal is a 256-year cycle with 63 leap days: insert a day every fourth year except the 256th year of the cycle. This produces a mean civil year of 396.24609375 days, differing from the two-body reference by about 16.85 seconds per year. The leap day remains outside the twelve months. The final seasonal alignment must be checked against the tropical year, not assumed from the two-body period.

See [EARTH-2319_LEAP_YEAR_AND_SOLAR_DAY_CALIBRATION.md](EARTH-2319_LEAP_YEAR_AND_SOLAR_DAY_CALIBRATION.md) for derivation, orbital recalibration and limitations.


## 13. PREVIOUS SEASON TABLE STATUS

The season-duration table and month-order comparison earlier in this document were calculated for the previous 363.000-Earth-day orbit. The leap-year proposal now targets a 363.2220167-Earth-day mean orbital year. The four unequal astronomical-season intervals and the candidate 100/100/98/98-day civil blocks must be recalculated against the revised orbital period and selected periapsis orientation. The old table is retained for audit history, not as the current seasonal calendar.


## 9. LEAP-YEAR AND MONTH-SEQUENCE UPDATE

The common year remains 396 days with two 32-day months, eight 33-day months and two 34-day months. The active Model B two-body year reference is 396.246307 local days. The proposed 256-year correction inserts a day every fourth year except the 256th year, yielding 63 leap days per cycle and a mean civil year of 396.24609375 days. The leap day is outside the twelve months and is provisionally inserted after the last month of a leap year.

A candidate month order now places the lengths as 33, 33, 34 / 33, 33, 34 / 32, 33, 33 / 32, 33, 33. The four blocks are 100, 100, 98 and 98 days. With the current provisional periapsis orientation, the updated astronomical intervals are approximately 100.672, 101.572, 97.430 and 96.569 local days. The block fit is close but not exact; final placement requires the tropical-year and precession model.

The Moon's target 33-local-day mean synodic period is tracked independently. Twelve ideal lunations total 396 days, while the seasonal year is longer by 0.2422 day. Observed conjunctions vary and must not be forced to occur at civil month boundaries.


## 10. UPDATED FIRST-YEAR SOLAR TURNING-POINTS

The 100-year full-system point-mass model now provides first-year apparent solar-longitude crossings in the fixed reference plane:

| Longitude | Approximate timestamp | Elapsed local days |
|---:|---|---:|
| 90° | Y1-D101 14:44 | 100.6698 |
| 180° | Y1-D203 05:16 | 202.2394 |
| 270° | Y1-D300 14:41 | 299.6673 |
| 360° | Y2-D001 05:17 | 396.2398 |

The resulting quarter-intervals are approximately 100.6698, 101.5697, 97.4279 and 96.5726 local days. The candidate civil blocks of 100, 100, 98 and 98 days remain a close approximation, but their cumulative boundaries differ from the first-year solar markers by about −0.670, −2.239, −1.667 and −0.240 days.

These are fixed-ecliptic solar-longitude markers, not yet final equinox/solstice dates. The axial-precession and true tropical-year model remains open. See [100-Year Full-System Lunar Recalibration](EARTH-2319_LUNAR_NBODY_RECALIBRATION_100_YEAR_REPORT.md).
