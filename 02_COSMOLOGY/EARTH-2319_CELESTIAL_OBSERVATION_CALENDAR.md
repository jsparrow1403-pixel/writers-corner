# EARTH-2319 — CELESTIAL OBSERVATION CALENDAR

**Department:** 02 — Cosmology  
**Status:** PROPOSAL — First geometric calendar  
**Canon status:** NOT APPROVED — Creator review pending  
**Data sources:** 396-day geometric ephemeris and 27-sector crossing event table.

---

## 1. PURPOSE

This document translates the current geometric ephemeris into a usable observation framework. It records what can be calculated now and what must wait for a higher-fidelity model.

The current system uses:
- 22-hour local solar day.
- 396 local days per proposed year.
- 12 proposed months of 33 local days.
- 27 unnamed equal ecliptic divisions, each 13°20′.
- A proposed northern vernal-equinox epoch at Year 1 Day 1.
- A provisional Moon with a mean 33-local-day synodic cycle.

No division names are assigned.

---

## 2. DATA FILES

1. [396-day geometric ephemeris](EPHEMERIS/EARTH-2319_396_DAY_GEOMETRIC_EPHEMERIS.csv) — 396 daily samples of geocentric ecliptic longitude, latitude, sector IDs and simplified daylight estimates.
2. [27-sector boundary crossings](EPHEMERIS/EARTH-2319_27_SECTOR_BOUNDARY_CROSSINGS.csv) — interpolated times when the star, Moon and planets cross sector boundaries.
3. [Ephemeris archive README](EPHEMERIS/README.md) — data dictionary and limitations.

The crossing file uses a 0.05-Earth-day sampling grid and linear interpolation between samples. Times are approximate and should be regenerated from a converged integrated ephemeris later.

---

## 3. SOLAR TURNING POINTS

The first geometric model gives the following approximate solar ecliptic longitude milestones:

| Solar longitude | Astronomical event (northern hemisphere) | Approximate calendar time |
|---:|---|---|
| 0° | Vernal equinox — reference epoch | Year 1, Day 1 |
| 90° | Northern summer solstice | Day 101 + 13 h 26 min |
| 180° | Autumnal equinox | Day 203 + 02 h 36 min |
| 270° | Northern winter solstice | Day 300 + 10 h 41 min |
| 360° / 0° | Next vernal equinox | Day 396 boundary |

These dates are not evenly spaced at 99-day intervals because the proposed orbit is eccentric and the periapsis direction is offset from the equinox direction.

The southern hemisphere experiences the opposite seasonal interpretation. Local climate seasons, especially monsoon, do not automatically begin on these astronomical markers.

---

## 4. LUNAR PHASES

The mean phase cycle is designed to be 30.25 Earth-standard days, equivalent to 33 local days. Because the Moon's orbit is eccentric, the exact apparent phase intervals are not equal quarter-month blocks.

The first-pass ephemeris supports approximate phase tracking through the difference between lunar and solar apparent longitude. A later phase table should solve the elongation geometry at finer time resolution and include perturbations.

Do not use fixed assumptions such as first quarter always on Day 8 or full Moon always on Day 16. Those are only rough teaching/calendar approximations.

---

## 5. PLANETARY MOTION AND STATIONS

The geocentric positions allow the identification of direct and retrograde apparent motion. A planet may:
- Move eastward/direct relative to the stellar background.
- Slow near a stationary point.
- Reverse into apparent retrograde motion.
- Reach a second stationary point and resume direct motion.

The event file currently records sector-boundary crossings and direction of crossing. It does not yet publish a final stationary-point almanac. Stationary points should be calculated from a smooth, high-resolution apparent-longitude curve and checked against the integrated dynamical model.

---

## 6. HOW THE CALENDAR CAN BE USED

Once refined, this calendar can support:
- Agricultural and seasonal records.
- Celestial observation logs.
- Traditional sky interpretation and cultural calendars.
- Historical dating and navigation.
- Tracking conjunctions, oppositions, eclipses and planetary stations.
- Comparison with recorded rainfall and regional weather patterns.

The calendar itself does not prove that celestial positions physically cause weather. Any weather connection must first be tested against meteorological mechanisms and historical records. A supernatural effect, if the creator later chooses one, must be treated as a separate fictional rule.

---

## 7. LIMITATIONS AND NEXT STEPS

Current outputs are geometric and simplified. They omit light-time, aberration, gravitational deflection, full perturbations, precession/nutation and uncertainty propagation.

Next:
1. Verify orbital element consistency and reference epoch.
2. Complete resonant-angle analysis for outer planets.
3. Integrate the Moon with Earth-2319 and the star.
4. Refine sector crossing times and stationary points.
5. Add apparent-position corrections.
6. Define the reference meridian and time standard.
7. Add eclipse, occultation and visibility calculations.
8. Build a regional weather-observation framework only after the climate model exists.

All dates are proposal outputs, not approved canon.
