# EARTH-2319 — CIVIL CALENDAR, ORBITAL YEAR AND SEASONS

**Model:** B — Solar System mirror  
**Status:** Consolidated first-pass calculation; exact tropical-year refinement remains a verification item  
**Canon status:** Creator review pending  
**Reference files:** Cosmos Master Blueprint; Orbital Elements and Epoch Register; Leap-Year and Solar-Day Calibration

> This document replaces the accumulated draft sections and their superseded tables. It keeps the current Model B orbit and clearly separates the solar calendar from the lunar phase cycle.

## 1. FIXED INPUTS AND WORKING BASELINE

### Creator-established
- Mean solar day: **22 hours**.
- Common year: **396 local days**.
- Twelve months: **two 32-day months, eight 33-day months and two 34-day months**.
- Five seasons: Spring, Summer, Monsoon, Autumn and Winter.
- Wetland rainfall is unpredictable; Wasteland receives occasional rain.

### Current Model B working values
| Parameter | Value | Status |
|---|---:|---|
| Star | SUN-1268, 1 solar mass/luminosity | Working solar twin |
| Earth-2319 semi-major axis | 0.996290 AU | Active provisional orbit |
| Orbital eccentricity | 0.0167 | Active provisional orbit |
| Orbital periapsis longitude (planet heliocentric) | 102° | Design choice |
| Northern vernal equinox at epoch | Solar ecliptic longitude 0° | Proposed epoch |
| Axial tilt | 23.44° | Working analogue |
| Mean solar day | 22 h | Creator-established |
| Sidereal spin period | 21 h 56 min 40.6 s | Calculated first pass |

The orbit remains at 0.996290 AU. It is not being changed merely to force the civil calendar to match an isolated two-body period.

## 2. YEAR-LENGTH CALCULATION

Using the active Model B mass and semi-major axis, the isolated two-body Keplerian period is:

- **363.225781 standard Earth days**.
- **396.246307 local 22-hour days**.

The conversion is:

`363.225781 × 24/22 = 396.246307 local days`

This is the sidereal two-body orbital period, not yet a fully integrated tropical year. Planetary perturbations and the movement of the equinox reference can alter the apparent seasonal year slightly.

### 2.1 Leap-day proposal

The proposed civil rule is:

1. Add one intercalary day every fourth year.
2. Omit the intercalary day in year 256 of each 256-year cycle.
3. Keep the intercalary day outside the twelve months, after Month 12.

That gives 63 leap days per 256 years.

| Quantity | Value |
|---|---:|
| Common year | 396 days |
| Leap year | 397 days |
| Leap days per 256 years | 63 |
| Total days per 256-year cycle | 101,439 |
| Mean civil year | 396.24609375 local days |
| Active two-body reference | 396.24630655 local days |
| Difference | 0.00021280 local day/year |
| Time difference | about 16.85 seconds/year |
| Accumulated difference over 256 years | about 72 minutes |

**Working decision:** retain the 63/256 rule as the practical calendar proposal. It is a close fit to the active two-body year, not a final claim of exact tropical-year synchronisation.

The old 31/128 rule and the old 100-year apparent-solar result from the superseded 0.88-Earth-mass model are retired.

## 3. TWELVE-MONTH DISTRIBUTION

The month order below is a useful first-pass arrangement because its four three-month blocks approximate the four unequal astronomical seasons.

| Month | Length | Day range | Three-month block |
|---|---:|---:|---|
| 01 | 33 | 1–33 | A |
| 02 | 33 | 34–66 | A |
| 03 | 34 | 67–100 | A |
| 04 | 33 | 101–133 | B |
| 05 | 33 | 134–166 | B |
| 06 | 34 | 167–200 | B |
| 07 | 32 | 201–232 | C |
| 08 | 33 | 233–265 | C |
| 09 | 33 | 266–298 | C |
| 10 | 32 | 299–330 | D |
| 11 | 33 | 331–363 | D |
| 12 | 33 | 364–396 | D |

Block lengths: **100 / 100 / 98 / 98 days**.  
The sequence preserves exactly two 32-day, eight 33-day and two 34-day months.

The month order is a proposal, not a final cultural decision. The intercalary day does not belong to any month.

## 4. ASTRONOMICAL SEASON LENGTHS — CURRENT ORBIT ORIENTATION

The active orbital-element register sets the planet's periapsis longitude to 102°. This places the apparent star's periapsis direction near solar longitude 282°, similar to Earth's current broad seasonal geometry.

Using:
- e = 0.0167,
- P = 363.225781 standard days,
- solar longitude 0° at the northern vernal equinox,
- Kepler's equation to convert true anomaly to elapsed time,

the first-pass two-body season intervals are:

| Northern astronomical interval | Standard Earth days | Local 22-hour days |
|---|---:|---:|
| Vernal equinox → summer solstice | 92.2837 | 100.6731 |
| Summer solstice → autumnal equinox | 93.1063 | 101.5705 |
| Autumnal equinox → winter solstice | 89.3095 | 97.4286 |
| Winter solstice → next vernal equinox | 88.5262 | 96.5741 |
| **Full year** | **363.2258** | **396.2463** |

These are analytical two-body estimates. They do not include the full planetary perturbation solution, axial precession, nutation or a climate simulation.

### 4.1 Fit against the proposed civil blocks

| Seasonal boundary | Astronomical elapsed local days | Civil block boundary | Civil boundary minus astronomical |
|---|---:|---:|---:|
| Summer solstice | 100.6731 | 100 | −0.6731 day |
| Autumnal equinox | 202.2436 | 200 | −2.2436 days |
| Winter solstice | 299.6722 | 298 | −1.6722 days |
| Next vernal equinox | 396.2463 | 396 | −0.2463 day |

This is a reasonable first-pass fit. The calendar months do not need to begin exactly on solstices or equinoxes.

The Southern Hemisphere experiences the opposite astronomical seasons.

## 5. THE FIVE-SEASON CLIMATE MODEL

Four seasons are astronomical/climatic responses to axial tilt, solar declination, daylight and land-ocean heat storage:

- Spring
- Summer
- Autumn
- Winter

**Monsoon is different.** It is a seasonal circulation and rainfall regime shaped by land-sea heating contrasts, atmospheric circulation, moisture supply, topography and ocean conditions. It is not a fifth equal astronomical quarter.

This supports the creator-established world:
- Wetland can receive highly variable rainfall because monsoon onset, moisture convergence and local topography vary.
- Wasteland can remain dry or receive occasional rain depending on circulation and moisture access.
- Mountain regions can receive strong orographic rainfall.
- Northern and southern regions can experience opposite thermal seasons and different rainfall timing.

No exact month-to-season assignment is locked. The month blocks are a civil approximation, not the cause of climate.

## 6. THE MOON AND CIVIL MONTHS — IMPORTANT DISTINCTION

The proposed Moon has a mean synodic period of **33 local days** (30.25 standard days). Its corresponding first-pass sidereal period is approximately **27.9244 standard days**.

Twelve mean synodic cycles equal:

`12 × 33 = 396 local days`

The active two-body orbital year is 396.246307 local days. Therefore the Moon's phase at the same civil date shifts by approximately **0.2463 local day (5.42 hours) per common year**, before accounting for real orbital variations.

**Conclusion:** this is a solar-seasonal civil calendar with an independently observed lunar cycle, not a perfectly phase-locked lunisolar calendar. Month boundaries must not be claimed to coincide exactly with new Moon. If the creator later wants every month to begin at a lunar phase, a separate lunar intercalation rule will be required.

The 63/256 leap day corrects the solar-seasonal year approximation; it does not by itself lock civil months to lunar conjunctions.

## 7. DAYLIGHT, POLAR CIRCLES AND LOCAL TIME

With axial tilt 23.44°:

`Polar circle latitude = 90° − 23.44° = 66.56°`

Locations poleward of approximately 66.56° north or south can experience polar day and polar night, depending on season.

Earth-2319 rotates 360° in 22 hours:

- **16.3636° per local hour**.
- **3 minutes 40 seconds of local solar time per degree of longitude**.
- **55 minutes per 15° of longitude**.

A reference meridian and standard time convention are still required before clock times and navigation tables can be generated.

## 8. CALENDAR EPOCH AND REFERENCE

Proposed Year 1 Day 1 is the northern vernal equinox. The epoch is fictional and need not correspond to a Gregorian date.

The exact civil instant still requires:
- A chosen reference meridian.
- A local civil-day boundary convention.
- A time standard.
- A final apparent-solar/tropical-year integration.

## 9. WHAT IS COMPLETE AND WHAT REMAINS

**Completed first-pass calculations**
- 396-day common year and month arithmetic.
- 22-hour day / sidereal spin conversion.
- Active Model B two-body orbital-year conversion.
- 63 leap days per 256 years and residual error.
- Orbital periapsis orientation consistent with the equinox epoch.
- Unequal season lengths from Kepler's equation.
- Fit of the 100/100/98/98-day month blocks to seasonal boundaries.
- Solar versus lunar calendar distinction.
- Polar-circle latitude and longitude/time conversion.

**Open verification or later worldbuilding**
1. Full Model B apparent-solar/tropical-year integration with convergence tests.
2. Axial precession and long-term equinox drift.
3. Exact eclipse and lunar phase ephemerides.
4. Reference meridian and civil clock standard.
5. Regional monsoon/climate model using final continents, oceans and topography.
6. Final month and season names, after the language stage.

## 10. REFERENCES

- NASA — Seasons and Earth's orbit: https://science.nasa.gov/earth/seasons/
- NASA — Orbits and Kepler's Laws: https://science.nasa.gov/solar-system/orbits-and-keplers-laws/
- NOAA — What is a monsoon?: https://oceanservice.noaa.gov/facts/monsoon.html
- NOAA — Tides and water levels: https://oceanservice.noaa.gov/education/tutorial_tides/
- US Naval Observatory — Astronomical Applications: https://aa.usno.navy.mil/

These references support the physical methods. The numerical values above are calculated from the fictional Model B inputs and are not observed astronomical data.


## 11. UPDATED INTERACTING-MODEL SEASONAL-YEAR CHECK (December 2026)

A corrected ten-body Newtonian integration was sampled through the next northward crossing of the fixed reference-frame solar ecliptic longitude 0°.

- Baseline DOP853 integration: maximum step 0.00004 Gaussian years; rtol 5e-11; atol 5e-13.
- Refined DOP853 integration: maximum step 0.00002 Gaussian years; rtol 2.5e-11; atol 2.5e-13.
- Baseline crossing: 396.2478413608867 local days.
- Refined crossing: 396.24784136087004 local days.
- Convergence difference: approximately 1.32 microseconds of Earth time.
- Equivalent duration: approximately 363.2271879141 standard Earth days.

This is a converged fixed-reference-plane seasonal-cycle result for the current Newtonian model, not a fully precessing tropical year. Axial precession/nutation and apparent-position corrections are outside this run.

### 11.1 Leap-rule comparison

The current 63 intercalary days per 256 years produce a mean civil year of 396.24609375 days. Against the new seasonal-cycle estimate, the civil calendar is short by approximately 0.00174761087 local day/year, or 138.41 seconds/year.

A better simple arithmetic candidate is **57 intercalary days per 230 years**:

- Mean civil year: 396 + 57/230 = 396.24782608696 local days.
- Residual against the current seasonal-cycle estimate: approximately 1.21 seconds/year (civil mean slightly short).
- Linear accumulated difference over 230 years: approximately 4.64 minutes.

**Recommendation, not canon:** replace the 63/256 proposal with 57/230 as the next leap-rule candidate, subject to creator review and later long-term seasonal drift checks. A distributed 230-year pattern can place 57 intercalary days as evenly as possible; the exact year sequence should be generated by an integer accumulator rather than guessed.

### 11.2 Scope and remaining qualification

The calculation uses the active Model B masses and orbital elements, corrected Earth–Moon barycentric initial state, fixed reference ecliptic/equinox axes and Newtonian point-mass forces. It does not include axial precession, nutation, general relativity, J2, tides or apparent-position effects. The result is suitable for the current calendar design pass but must not be described as a complete geological-timescale tropical-year solution.
