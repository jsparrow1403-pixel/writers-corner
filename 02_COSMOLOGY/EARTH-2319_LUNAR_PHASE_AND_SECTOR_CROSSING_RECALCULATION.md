# EARTH-2319 — LUNAR PHASE AND UNNAMED SECTOR CROSSING RECALCULATION

**Department:** 02 — Cosmology  
**Status:** FIRST-ORDER ANALYTIC MODEL — PROPOSAL  
**Canon status:** NOT APPROVED — creator review pending  
**Naming:** All 27 sectors remain unnamed.  
**Purpose:** Recalculate lunar phase timing and Moon passage through the shared 27-sector longitude grid using the revised 396.2422-local-day mean year.

---

## 1. REVISED REFERENCE VALUES

| Quantity | First-order value |
|---|---:|
| Mean solar day | 22 hours |
| Common civil year | 396 local days |
| Leap civil year | 397 local days |
| Mean astronomical year target | 396.2422 local days |
| Mean orbital period approximation | 363.2220167 Earth-standard days |
| Target mean synodic month | 33 local days |
| Target synodic month in Earth-standard days | 30.25 days |
| Revised required mean lunar sidereal period | 27.9243899 Earth-standard days |
| Same sidereal period in local-day units | 30.4629708 local days |
| Equal longitude-sector width | 13°20′ |
| Number of working sectors | 27 |

The lunar sidereal period is obtained from:

1 / P_synodic = 1 / P_sidereal − 1 / P_year

The sign is for a prograde Moon orbiting Earth-2319 in the same general direction as the planet's orbit around the star.

The previous lunar integration targeted 30.25 Earth days synodic using the former 363-day planetary year. The revised 27.9243899-day sidereal period is an analytic recalculation. It is not a new N-body measurement.

---

## 2. LUNAR SEMI-MAJOR AXIS — INDICATIVE SCALING ONLY

The former full-system integration calibrated a lunar semi-major axis of 376,681 km against the old 363.000-Earth-day year and 30.25-Earth-day synodic target.

If the old calibrated distance is scaled by the ratio of the new and old sidereal periods using the two-body Kepler relation a ∝ P^(2/3), the indicative distance is:

**Approximately 376,693 km.**

This is only a two-body-equivalent scaling of a historical full-system calibration. It is not a replacement full-system calibration. The correct value may differ because the star and planets perturb the Moon's orbit. A new N-body integration is required before this distance is considered current.

The former 376,681 km value is retained as a historical model result, not silently overwritten.

---

## 3. IDEAL LUNAR PHASE SEQUENCE

For a deliberately idealised 33-local-day synodic cycle, the phase landmarks fall at these offsets from new Moon:

| Phase | Fraction of synodic cycle | Offset from new Moon |
|---|---:|---:|
| New Moon | 0 | 0.00 local days |
| First quarter | 1/4 | 8.25 local days |
| Full Moon | 1/2 | 16.50 local days |
| Last quarter | 3/4 | 24.75 local days |
| Next New Moon | 1 | 33.00 local days |

These are mean-cycle landmarks only. Actual first-quarter, full-Moon, last-quarter and new-Moon instants are not evenly spaced because of lunar orbital eccentricity, perturbations and the geometry of the apparent Sun–Moon angle.

### Twelve ideal lunations

If the mean synodic target were exactly 33 local days, twelve lunations would occupy:

12 × 33 = **396 local days**.

The mean astronomical year is 396.2422 local days, so the seasonal year is longer by 0.2422 local day (approximately 5 hours 19 minutes 42 seconds) each year.

Consequently:
- A fixed 396-day common civil year gradually moves relative to the seasonal year.
- The leap-day system corrects this seasonal drift.
- The Moon's actual phase events should be recorded independently.
- A civil month must not be declared an exact lunation unless the event-time rule explicitly makes it one.

The leap-day rule and the lunar month system solve related but distinct alignment problems.

---

## 4. THE MOON'S PASSAGE THROUGH THE 27 EQUAL-LONGITUDE SECTORS

For the first-order estimate, the Moon begins at geocentric ecliptic longitude 0° at the reference new-Moon epoch and moves uniformly through 360° in 30.4629708 local days.

The average time per 13°20′ sector is:

30.4629708 / 27 = **1.1282582 local days**, approximately 1 local day, 2 hours and 49 minutes.

| Boundary crossed | Ecliptic longitude | Elapsed local days | Approximate elapsed time |
|---:|---:|---:|---:|
| 01 | 13°20′ | 1.1283 | 1d 2h 49m |
| 02 | 26°40′ | 2.2565 | 2d 5h 09m |
| 03 | 40°00′ | 3.3848 | 3d 8h 28m |
| 04 | 53°20′ | 4.5130 | 4d 11h 17m |
| 05 | 66°40′ | 5.6413 | 5d 14h 06m |
| 06 | 80°00′ | 6.7695 | 6d 16h 56m |
| 07 | 93°20′ | 7.8978 | 7d 19h 45m |
| 08 | 106°40′ | 9.0261 | 9d 0h 34m |
| 09 | 120°00′ | 10.1543 | 10d 3h 24m |
| 10 | 133°20′ | 11.2826 | 11d 6h 13m |
| 11 | 146°40′ | 12.4108 | 12d 9h 02m |
| 12 | 160°00′ | 13.5391 | 13d 11h 51m |
| 13 | 173°20′ | 14.6674 | 14d 14h 41m |
| 14 | 186°40′ | 15.7956 | 15d 17h 30m |
| 15 | 200°00′ | 16.9239 | 16d 20h 19m |
| 16 | 213°20′ | 18.0521 | 18d 1h 08m |
| 17 | 226°40′ | 19.1804 | 19d 4h 00m |
| 18 | 240°00′ | 20.3086 | 20d 6h 48m |
| 19 | 253°20′ | 21.4369 | 21d 9h 37m |
| 20 | 266°40′ | 22.5652 | 22d 12h 26m |
| 21 | 280°00′ | 23.6934 | 23d 15h 15m |
| 22 | 293°20′ | 24.8217 | 24d 18h 04m |
| 23 | 306°40′ | 25.9499 | 25d 20h 54m |
| 24 | 320°00′ | 27.0782 | 27d 1h 43m |
| 25 | 333°20′ | 28.2065 | 28d 4h 32m |
| 26 | 346°40′ | 29.3347 | 29d 7h 21m |
| 27 / return to 0° | 360° | 30.4630 | 30d 10h 10m |

The elapsed-time column is a uniform-motion estimate. It is not the Moon's true non-uniform apparent longitude. Lunar eccentricity, inclination, nodal motion, apsidal motion, solar perturbations and planetary perturbations will alter the exact crossing instants.

The Moon's ecliptic latitude must also be tracked. Two objects can share a longitude sector while appearing at different north/south positions relative to the ecliptic.

---

## 5. SOLAR GRID AND LUNAR GRID ARE NOT THE SAME CLOCK

The Sun completes the 27 equal longitude sectors over the mean astronomical year, while the Moon traverses the same longitude grid over one sidereal lunar orbit.

Approximate mean sector crossing intervals:
- Sun: about 14.675 local days per 13°20′ sector on average, with non-uniform intervals due to orbital eccentricity.
- Moon: about 1.1283 local days per 13°20′ sector on average, with stronger non-uniformity due to its eccentric orbit and perturbations.

The same sector grid can be used for the Sun, Moon and planets, but each body has its own crossing times. A sector is an angular coordinate interval, not a calendar month.

---

## 6. WHAT THIS MODEL DOES NOT CLAIM

- It does not provide a new N-body integration.
- It does not certify the 376,693 km indicative lunar distance.
- It does not produce final apparent geocentric positions.
- It does not calculate exact lunar phase instants or eclipse visibility.
- It does not establish that the Moon crosses each sector at perfectly regular intervals.
- It does not assign names, meanings, deities or cultural interpretations to the sectors.
- It does not claim that sector positions physically cause rainfall.

---

## 7. REQUIRED NEXT NUMERICAL WORK

1. Re-run the star + eight planets + Earth-2319 + Moon N-body model with the revised 363.2220167-day mean orbit.
2. Tune the Moon's initial semi-major axis to the 33-local-day mean synodic target.
3. Recalculate actual new/full/quarter phase events over a common year and leap year.
4. Recalculate lunar nodal regression and apsidal precession.
5. Generate non-uniform lunar longitude crossings and ecliptic latitude through the 27 sectors.
6. Recalculate solar and lunar eclipses from apparent positions.
7. Calculate planetary geocentric longitude, latitude, stations and retrograde loops against the same grid.
8. Build a combined observation almanac without naming the sectors.

---

**End of report.**  
**Creator instruction respected:** all sectors remain unnamed pending completion of the blueprint.


## 8. SUPERSEDED BY THE 100-YEAR FULL-SYSTEM MODEL

The first-order values in this report (including the 376,693 km indicative lunar distance) have now been superseded by a 100-year Newtonian point-mass integration using the revised 0.996290-AU Earth-2319 orbit. The new model calibrates the Moon to approximately 376,706 km and measures a mean synodic period of 30.2499996 Earth-standard days (32.9999996 local days). It also generates a non-uniform first-orbit Moon sector-crossing table. Use [EARTH-2319_LUNAR_NBODY_RECALIBRATION_100_YEAR_REPORT.md](EARTH-2319_LUNAR_NBODY_RECALIBRATION_100_YEAR_REPORT.md) for the updated numerical results. This analytic report is retained for method comparison and audit history.
