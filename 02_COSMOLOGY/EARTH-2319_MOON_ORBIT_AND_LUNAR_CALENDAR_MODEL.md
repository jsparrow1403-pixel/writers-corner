# EARTH-2319 — MOON ORBIT AND LUNAR CALENDAR MODEL

**Department:** 02 — Cosmology  
**Status:** HISTORICAL FIRST-PASS — SUPERSEDED FOR CALENDAR WORK  
**Canon status:** NOT APPROVED — Creator review pending  
**Purpose:** Define a reproducible provisional lunar orbit consistent with the 33-local-day phase cycle.

---

## 1. DESIGN TARGETS

The current calendar proposal uses:
- Local solar day: 22 hours.
- Orbital/calendar year: 363 Earth-standard days = 396 local days.
- Civil month: 33 local days = 30.25 Earth-standard days.
- One lunar synodic phase cycle targeted to one civil month.

For a prograde Moon:
`1/P_sid = 1/P_syn + 1/P_year`

Therefore:
- Synodic period = 30.25 Earth days.
- Sidereal period = 27.9230769 Earth days.
- Sidereal period = 30.4615385 local days.

The relation is exact by design in the idealised two-body calendar model.

---

## 2. LUNAR ORBITAL PARAMETERS

| Parameter | Proposed value |
|---|---:|
| Moon mass | 0.0123 Earth masses |
| Earth-2319 mass | 0.88 Earth masses |
| Original isolated two-body semi-major axis | 374,295.9 km (superseded) |
| Eccentricity | 0.055 |
| Inclination to Earth-2319 orbital plane | 5.145° |
| Longitude of ascending node at epoch | 0° |
| Argument of periapsis at epoch | 90° |
| True anomaly at epoch | 270° |
| Mean anomaly at epoch | 276.29936° |
| Sidereal orbital period | 27.9230769 Earth days |
| Synodic phase cycle | 30.25 Earth days |
| Rotation | Synchronous rotation proposed |

The original 374,296 km semi-major axis is the isolated two-body Kepler solution. A later star–Earth-2319–Moon integration showed that stellar perturbations shift the mean phase cycle away from the 33-local-day target. The original value is therefore superseded as the calibrated orbit.

An intermediate star–Earth-2319–Moon-only calibration gave approximately 376,697 km. The current full-system calibration, including all eight planets, is approximately **376,681 km**. This document is retained to show the original two-body method; use [Lunar Perturbation and Calendar Alignment Report](EARTH-2319_LUNAR_PERTURBATION_AND_CALENDAR_ALIGNMENT_REPORT.md) for current orbital parameters, phase-cycle calibration, nodal regression and apsidal precession.

The Keplerian periapsis/apoapsis estimates at e = 0.055 are approximately 355,979 km and 397,415 km. The perturbed three-body simulation produces a wider time-varying instantaneous distance range; these simple ellipse endpoints are not the final ephemeris limits.

---

## 3. REFERENCE EPOCH AND PHASE

At the proposed Year 1 Day 1 equinox:
- The star's apparent geocentric ecliptic longitude is defined as 0°.
- The Moon is placed at new-Moon conjunction, with geocentric longitude 0°.
- The ascending node is provisionally placed on the same reference direction.
- The Moon therefore begins at a node in this simplified geometry.

**Consequence:** this particular starting configuration produces an idealised eclipse alignment at the epoch. That is not a requirement of the calendar and should be changed if the creator does not want an eclipse at the opening epoch. A small change to the lunar node or initial phase can remove exact alignment while preserving the synodic period.

---

## 4. WHAT THE MODEL CAN CALCULATE

Within a fixed Keplerian two-body approximation, this model can calculate:
- Mean lunar longitude and latitude over the year.
- Approximate lunar phase angle relative to the star.
- New, first-quarter, full and last-quarter phase times.
- Crossings of the 27-sector longitude grid.
- Approximate lunar distance variation.
- A first-pass calendar alignment.

The original 396-day geometric ephemeris CSV uses this simplified two-body model. The newer Year 1 lunar phase event table uses the calibrated full planetary model.

---

## 5. WHAT IS NOT INCLUDED

This is not yet a full lunar ephemeris. It omits:
- Solar perturbations of the Moon's orbit.
- Perturbations from other planets.
- Earth's oblateness and the equatorial bulge.
- Detailed spin-axis and equator orientation.
- Tidal dissipation and long-term orbital migration.
- Nodal and apsidal precession.
- Physical libration and optical libration.
- Light-time and apparent-position corrections.

The Moon's real apparent motion will therefore differ from this idealised table. A later numerical integration must include the star, Earth-2319, Moon and relevant perturbing bodies.

---

## 6. CALENDAR IMPLICATIONS

The 33-local-day month is a civil design choice that has been matched to the Moon's mean synodic cycle. It is not a universal law of lunar motion.

The lunar phase landmarks will not occur at perfectly equal intervals of 8.25 days because orbital speed and apparent geometry vary. A star–Earth-2319–Moon integration calibrated the mean synodic interval to 30.25 Earth days (33 local days), while individual intervals vary. The actual phase times must be calculated from Moon-star elongation in the ephemeris, not simply assigned to fixed month days.

The 396-day civil year contains twelve 33-day mean phase cycles in the idealised design. The full-system model shows that individual lunations vary and that twelve observed lunations do not always land on exactly 396 civil dates. Long-term tidal evolution would gradually change this relationship unless the calendar is periodically adjusted or the lunar orbit is maintained by fictional/physical design constraints.

---

## 7. NEXT LUNAR TASKS

1. Choose the intended initial eclipse condition: exact alignment, near miss or no eclipse.
2. Define the planet's equatorial plane and spin-axis orientation relative to the orbital plane.
3. Add Earth-2319's oblateness and tidal evolution to the full planetary integration.
4. Extend the lunar stability and phase-cycle tests to longer historical timescales.
5. Determine the final civil-month correction rule.
6. Calculate eclipses, occultations, tides and moonrise/moonset after the geography and reference meridian are defined.

---

## 8. SCIENTIFIC METHOD REFERENCES

- NASA/JPL Horizons Manual: https://ssd.jpl.nasa.gov/horizons/manual.html
- U.S. Naval Observatory — sidereal and synodic month definitions: https://aa.usno.navy.mil/faq/asa_glossary
- NASA — Orbits and Kepler's Laws: https://science.nasa.gov/solar-system/orbits-and-keplers-laws/

All parameters are proposals. Creator review is required.


## 9. UPDATED THREE-BODY CALIBRATION

The isolated two-body values above are superseded for calendar work by the more complete first-pass calibration in [EARTH-2319_LUNAR_PERTURBATION_AND_CALENDAR_ALIGNMENT_REPORT.md](EARTH-2319_LUNAR_PERTURBATION_AND_CALENDAR_ALIGNMENT_REPORT.md).

The current working semi-major axis is approximately 376,681 km. A 1,000-year integration including the star and all eight planets gives a mean synodic period of 30.24996 Earth days (32.99996 local days). Nodal regression and apsidal precession were also measured. Earth-2319's oblateness and tidal evolution remain to be added.
