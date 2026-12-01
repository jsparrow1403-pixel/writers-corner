# EARTH-2319 — ORBITAL MECHANICS, CALENDAR AND CELESTIAL NAVIGATION

**Project:** Writer's Corner  
**Department:** 02 — Cosmology  
**Document Status:** DRAFT — Calculated proposal  
**Canon Status:** PROPOSAL — Awaiting creator review  
**Purpose:** Establish how the 22-hour day, year, months, day/night cycle, seasons and future celestial navigation system fit together.

---

## 1. CREATOR-ESTABLISHED INPUTS

The following values were established by the creator before this proposal:
- Earth-2319 has a **22-hour day**.
- Its calendar has **12 months**.
- It has five seasons: Spring, Summer, Monsoon, Autumn and Winter.
- The atmosphere is intended to remain approximately Earth-like.
- The planetary system and orbital rules were delegated to ChatGPT for design.

The exact year length and month length were not previously approved.

---

## 2. PROPOSED CALENDAR

### 2.1 Creator-selected variable-month model

| Calendar property | Proposed value |
|---|---:|
| Hours in one local solar day | 22 |
| Month distribution | 2 × 32, 8 × 33, 2 × 34 local days |
| Months in one year | 12 |
| Common-year local solar days | 396 |
| Hours in one common civil year | 8,712 |
| Common civil-year duration in Earth hours | 363 |

Calculations:

[
12 	imes 33 = 396	ext{ local days}
]

[
396 	imes 22 = 8,712	ext{ hours}
]

[
8,712 div 24 = 363	ext{ Earth-standard days}
]

This gives a common civil year of 396 days. A fractional orbital remainder is handled by a separate leap-day cycle; see the Leap-Year and Solar-Day Calibration report.

### 2.2 Why choose 33 days per month?
- It divides the year evenly into twelve months.
- Eight 33-day months align with the proposed mean lunar phase cycle; two shorter and two longer months allow a non-uniform civil rhythm.
- It allows a straightforward calendar for agriculture, trade, festivals and navigation.
- It makes the year length a direct design input for the star-orbit calculation.

The 396-day year and 2/8/2 month-count distribution are the creator-approved design direction. Month order and the rule that maps observed lunar phases to civil dates remain open.

---

## 3. ORBITAL PERIOD AND DISTANCE FROM THE STAR

The proposed star has one solar mass and one solar luminosity.

The revised 100-year model uses a semi-major axis of 0.996290 AU around SUN-1268. The strict two-body Keplerian period at this distance is approximately 363.225598 Earth-standard days; the interacting SUN-1268 + eight-planet + Moon model reports a mean apparent solar-longitude cycle of approximately 363.221992 Earth-standard days. These are distinct quantities and their small difference is under review. In years:

\[
P_{\rm Kep} = 363.21927/365.256 \approx 0.99442\text{ Earth years}
\]

For a one-solar-mass star, Kepler's third law gives:

\[
P_{\rm Kep}^2 = a^3
\]

Therefore:

\[
a \approx P_{\rm Kep}^{2/3} \approx 0.996290\text{ AU}
\]

Using 1 AU ≈ 149.598 million km, the mean orbital scale is approximately 149.043 million km. The mean apparent solar-longitude cycle is the calendar-relevant first-pass measurement in the interacting model; it is not yet a fully precessing tropical-year calculation.
---

## 4. ROTATION: WHY THE DAY IS 22 HOURS

A planet rotates on its axis while also travelling around its star.

Two rotation periods must be distinguished:

1. **Sidereal rotation period:** time to turn once relative to distant stars.
2. **Solar day:** time from one local noon to the next noon, or one equivalent Sun-to-Sun cycle.

The creator's 22-hour day is treated in this proposal as the **solar day**, because it is the lived day/night cycle used by the calendar.

For a prograde-rotating planet, the sidereal rotation is slightly shorter than the solar day because the planet moves forward along its orbit while rotating.

With a 22-hour solar day and a 363-Earth-day orbital year:

- Solar day: 22 hours.
- Sidereal rotation period: approximately 21 hours, 56 minutes and 40 seconds.

This distinction prevents a small but important astronomical timing error.

---

## 5. DAY AND NIGHT MECHANISM

The day/night cycle works through axial rotation.

- The hemisphere facing the star receives daylight.
- The hemisphere turned away from the star experiences night.
- As Earth-2319 rotates, locations move through sunrise, daylight, sunset and night.
- The star does not orbit Earth-2319; the apparent movement of the star across the sky is caused mainly by the planet's rotation.

### Axial tilt and seasons
The proposed axial tilt is **23.5 degrees**, close to Earth's present tilt.

This produces:
- Changes in daylight length through the year.
- Seasonal changes in the Sun's height in the sky.
- Opposite seasonal timing between northern and southern hemispheres.
- Polar periods of very long daylight and very long darkness.

The creator established that the polar regions have distinctive seasonal patterns. Exact polar daylight durations and climate effects should be calculated after the planet's geography and climate model are refined.

---

## 6. THE MOON AND THE 33-DAY MONTH

The proposed Moon has:
- Current 100-year full-system point-mass lunar calibration: approximately 376,706 km for the revised 0.996290-AU Earth-2319 orbit.
- Sidereal orbital period: approximately 30.4615 local day-length units, or 27.923 Earth days.
- Synodic phase cycle: exactly 33 local solar days in the design model.

The synodic cycle is the time from one matching lunar phase to the next (for example, new Moon to new Moon). It differs from the sidereal orbital period because Earth-2319 moves around the star while the Moon orbits the planet. The current 376,706 km value is calibrated in a 100-year full-system point-mass model for the revised orbit. The former 376,681 km value is historical.

This gives a natural alignment:

[
1	ext{ lunar phase cycle} = 1	ext{ calendar month} = 33	ext{ local days}
]

[
12	ext{ lunar phase cycles} = 1	ext{ calendar year} = 396	ext{ local days}
]

The mean alignment is a deliberate design feature, not a guarantee that every observed lunation or twelve-lunation block lands exactly on the civil calendar boundary.

---

## 7. SEASONS AND CALENDAR PLACEMENT

The creator-established five seasons remain:
1. Spring
2. Summer
3. Monsoon
4. Autumn
5. Winter

The proposed axial tilt supports familiar seasonal cycles. The creator also established:
- All five seasons occur around the world, but their timing differs by hemisphere and region.
- Polar regions have special seasonal patterns.
- Monsoon is a global season, but rainfall timing and intensity vary.
- Wetland has unpredictable rainfall.
- Wasteland rarely receives rain.

**Not yet assigned:** the order of 32/33/34-day months, exact season lengths, solstice/equinox dates, monsoon onset dates and regional climate calendars. These should be mapped after the planetary system and continental climate model are reviewed.

---

## 8. CELESTIAL NAVIGATION — FOUNDATION FOR A HISTORICAL SYSTEM

The creator wants a traditional navigation system inspired by the way sailors and pirates used celestial objects to locate direction and land.

The proposed astronomical foundation has five parts.

### 8.1 Fixed-star reference map
Distant stars maintain nearly fixed patterns over ordinary human lifetimes. Navigators can use recognisable star groups as directional references.

A future star atlas should define:
- Northern sky reference patterns.
- Southern sky reference patterns.
- Seasonal visibility of major star groups.
- A reference star close to each celestial pole, if the system contains suitable stars.
- Bright stars useful for night navigation.

### 8.2 Planetary wandering positions
Planets move against the background stars. Their apparent positions change through the year.

A navigation almanac can record:
- Which constellation or star region each visible planet occupies.
- Approximate rising and setting times.
- Periods when a planet is visible before sunrise or after sunset.
- Conjunctions, oppositions and retrograde loops as seen from Earth-2319.
- The dates when planets are too close to the star's glare to be easily observed.

A planet is not a fixed compass point. Its changing position is useful only when paired with a date, time and star chart.

### 8.3 The Moon as a calendar and navigation marker
The 33-day phase cycle provides:
- A predictable lunar calendar.
- A rough estimate of the month and night illumination.
- A way to identify recurring tidal periods.
- A timing reference for coastal voyages and night travel.

### 8.4 Latitude and longitude
A traditional navigation system can use:
- The altitude of the visible celestial pole to estimate latitude.
- Star transits and the star's altitude to estimate position.
- Local solar noon and a reference meridian to estimate longitude, provided navigators have a sufficiently accurate clock or a reliable shared time reference.
- Planetary and lunar events as cross-checks against a published almanac.

### 8.5 Landfall and coastal navigation
Sailors can combine:
- Star direction.
- Planetary position from the almanac.
- Moon phase and rise/set times.
- Wind direction and seasonal monsoon knowledge.
- Currents, tides, seabird behaviour, water colour and coastal landmarks.

This makes celestial navigation one component of a larger maritime knowledge system, not a magical way to see land from any distance.

---

## 9. FUTURE CELESTIAL NAVIGATION DOCUMENTS

Recommended future files:
1. Earth-2319 Star Atlas and Constellation Register.
2. Planetary Ephemeris and Sky Calendar.
3. North and South Celestial Pole Reference.
4. Traditional Sailor's Navigation Manual.
5. Historical Navigation Instruments.
6. Monsoon and Ocean Navigation Almanac.

The instruments may include an astrolabe-like device, quadrant, cross-staff, magnetic compass, timekeeping device and locally invented instruments. Their designs should be developed after the celestial reference system is finalised.

---

## 10. OPEN TECHNICAL CHECKS

Before final approval, review:
- Long-term stability of all eight planetary orbits.
- The influence of the giant planets on the asteroid belt and comet reservoirs.
- Moon orbital stability and tidal evolution.
- Axial tilt stability over geological time.
- Exact season boundaries and climate consequences.
- Whether a 33-day lunar phase cycle remains sufficiently stable over the civilisation's historical timescales.
- The effect of the planet's slightly higher stellar energy input on climate.
- The precise star-chart and navigation calculations.

---

## 11. SCIENTIFIC REFERENCES

- NASA — Orbits and Kepler's Laws: https://science.nasa.gov/solar-system/orbits-and-keplers-laws/
- NASA JPL — Exploring Exoplanets with Kepler: https://www.jpl.nasa.gov/edu/resources/lesson-plan/exploring-exoplanets-with-kepler/
- NASA — Gravity and Mechanics: https://science.nasa.gov/learn/basics-of-space-flight/chapter3-3/
- OpenStax Astronomy — Laws of Planetary Motion: https://openstax.org/books/astronomy/pages/3-1-the-laws-of-planetary-motion

---

**End of document.**  
**Status reminder:** The calendar, orbit, axial tilt, Moon and navigation architecture are proposed calculations. Creator approval is required before they become approved canon.


### 7.1 Variable-month and seasonal timing direction

The working civil year contains 396 local solar days divided into 12 months: two 32-day months, eight 33-day months and two 34-day months. The month order remains open. The calendar will record solar turning points and observed lunar phases; it does not physically cause seasonal or weather changes. Spring, Summer, Autumn and Winter follow solar geometry and the planet's climate response. Monsoon is a climatic circulation/rainfall regime with regional timing and duration.


## 10. LEAP-YEAR REVISION — CURRENT PROPOSAL

The calendar now uses a 396-day common year and a fractional orbital year of approximately 396.2422 local solar days. A proposed 128-year cycle inserts 31 leap days (every fourth year except the 128th year of the cycle). The leap day is provisionally outside the twelve months, preserving the month pattern. The 100-year model measures a mean apparent solar-longitude cycle of approximately 363.221996 Earth-standard days and uses a semi-major axis of approximately 0.996290 AU. Full detail and limitations are in [EARTH-2319_LEAP_YEAR_AND_SOLAR_DAY_CALIBRATION.md](EARTH-2319_LEAP_YEAR_AND_SOLAR_DAY_CALIBRATION.md).


## 11. 100-YEAR FULL-SYSTEM RECALIBRATION UPDATE

The current provisional Earth-2319 semi-major axis is 0.996290 AU. The 100-year point-mass model's mean apparent solar-longitude cycle is 363.221996 Earth-standard days (396.242177 local days). The Moon's recalibrated semi-major axis is approximately 376,706 km; the mean synodic interval is 30.2499996 Earth-standard days (32.9999996 local days). See [100-Year Full-System Lunar Recalibration](EARTH-2319_LUNAR_NBODY_RECALIBRATION_100_YEAR_REPORT.md) and [Year 1 Planetary Stations and Aspects](EARTH-2319_YEAR1_PLANETARY_STATIONS_AND_ASPECTS_LEAP_MODEL.md). The older orbital/lunar values in the original sections are retained for historical comparison only.


## 11. PLANETARY ORBITAL PERIODS AND REPEATING CONFIGURATIONS

SUN-1268 is the creator-designated central star. All eight major planets orbit it. The main asteroid belt lies between the four inner planets and four outer planets. The recalculated Keplerian periods, the 100-year Earth-2319 calendar-year comparison, the asteroid-belt period range and first pairwise synodic estimates are recorded in [EARTH-2319_PLANETARY_ORBITAL_PERIODS_AND_SYNODIC_CYCLES.md](EARTH-2319_PLANETARY_ORBITAL_PERIODS_AND_SYNODIC_CYCLES.md). Exact alignments and visibility windows require full-system position vectors and apparent-position calculations.
