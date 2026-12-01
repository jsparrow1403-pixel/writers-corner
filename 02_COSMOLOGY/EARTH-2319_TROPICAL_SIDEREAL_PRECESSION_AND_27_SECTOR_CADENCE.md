# EARTH-2319 — TROPICAL/SIDEREAL PRECESSION AND 27-SECTOR CADENCE

**Department:** 02 — Cosmology  
**Status:** FIRST-ORDER ANALYTICAL MODEL — PROPOSAL  
**Canon status:** NOT APPROVED — creator review pending  
**Naming:** All planets and 27 divisions remain numerical / unnamed  
**Purpose:** Calculate an initial precession rate, establish a provisional fixed stellar reference direction, and quantify mean sector-crossing intervals for the Moon, star and planets using the revised leap-year system.

---

## 1. INPUTS USED

This calculation uses the latest provisional system values currently in the repository:

| Parameter | Adopted value |
|---|---:|
| Central star mass | 1 solar mass |
| Central star luminosity | 1 solar luminosity |
| Earth-2319 mass | 0.88 Earth masses |
| Earth-2319 mean radius | 5,989 km |
| Mean solar day | 22 hours |
| Mean apparent solar-longitude cycle from 100-year J₂ model | 396.242173 local solar days |
| Equivalent orbital period used in first-order calculation | 363.221992 Earth-standard days |
| Semi-major axis | 0.996290 AU |
| Orbital eccentricity | 0.0167 |
| Axial tilt | 23.5° |
| Provisional J₂ | 0.00122 |
| Assumed moment-of-inertia factor C/(MR²) | 0.33 |
| Moon mass | 0.0123 Earth masses |
| Moon semi-major axis | 376,706.18 km |
| Moon orbital inclination to ecliptic | 5.145° (Earth-like reference assumption) |
| Moon eccentricity | 0.055 |

The moment-of-inertia factor and lunar inclination are modelling assumptions, not creator-established physical facts. J₂ is a provisional parameter inherited from the current lunar J₂ test. A detailed interior and spin-figure model could change it.

---

## 2. SIDEREAL ROTATION CHECK

The 22-hour value is the mean solar day. For a prograde planet:

1 / P_sidereal_rotation = 1 / P_solar_day + 1 / P_orbital_year

Using the revised orbital period gives:

**Sidereal rotation period ≈ 21 hours, 56 minutes, 40.6 seconds.**

This is the rotation period relative to the inertial sky. It does not replace the 22-hour civil day.

---

## 3. FIRST-ORDER AXIAL PRECESSION ESTIMATE

For an oblate spinning planet under an external gravitational torque, a simplified spin-axis precession coefficient is:

α ≈ (3/2) × (n²/ω) × [(C − A)/C] × cos θ

where:
- n is the relevant orbital angular frequency of the external perturber,
- ω is the planet's sidereal spin angular frequency,
- C is the polar moment of inertia,
- A is an equatorial principal moment,
- θ is the angle between the spin axis and the perturber's orbital normal.

For the star, (C − A)/C is approximated by J₂/[C/(MR²)] and θ is the adopted 23.5° obliquity.

For the Moon, the torque depends on the angle between the spin axis and the lunar orbital normal. For a first-order average over the lunar nodal cycle, the calculation uses cos(ε)cos(i_m), with ε = 23.5° and i_m = 5.145°. This averaging is a simplifying assumption; the actual spin-axis, lunar-node and orbital-plane evolution is coupled.

### Calculated contributions

| Torque source | First-order precession contribution |
|---|---:|
| Central star | 16.6839 arcseconds/year |
| Moon (nodal-cycle averaged approximation) | 38.0180 arcseconds/year |
| **Combined estimate** | **54.7018 arcseconds/year** |

This corresponds to a nominal full precession cycle of approximately:

**23,692 years**

This is an analytical first-order estimate, not a precision ephemeris or a long-term rigid-body integration. It assumes a fixed J₂, fixed obliquity, fixed lunar orbital size, fixed moment-of-inertia factor and simplified averaging of the lunar torque. The planets' torques, changing orbital planes, changing J₂, core-mantle coupling and tidal evolution are not yet included.

### What the estimate means

The equinox reference direction drifts relative to the fixed stellar frame. Under this first-order estimate, the drift is about 54.70 arcseconds per year.

| Elapsed time | Approximate tropical–sidereal offset accumulated from zero epoch |
|---|---:|
| 1 year | 0°00′54.70″ |
| 4 years | 0°03′38.81″ |
| 128 years | 1°56′41.8″ |
| 1,000 years | 15°11′41.6″ |
| 10,000 years | 151°56′56.0″ |

The offset is shown as a positive accumulated magnitude. The equinox itself regresses westward relative to the fixed stellar reference.

---

## 4. PROVISIONAL FIXED STELLAR REFERENCE

To avoid naming a star or constellation before the creator is ready, use a purely numerical reference direction:

**R₀ = fixed inertial ecliptic longitude 0° at the selected reference epoch.**

R₀ is a coordinate origin, not a named star and not a claim that a particular visible star lies exactly there. A physical stellar anchor can be selected later after the star catalogue, constellation map and naming system are developed.

At the reference epoch:
- Tropical longitude 0° is set at the vernal equinox.
- Sidereal longitude 0° is provisionally aligned with R₀.
- The tropical–sidereal offset is defined as 0° by epoch convention.

After the epoch, the equinox regresses relative to R₀. In this convention:

**Tropical longitude ≈ Sidereal longitude + accumulated precession offset (modulo 360°).**

Equivalently:

**Sidereal longitude ≈ Tropical longitude − accumulated precession offset (modulo 360°).**

Reason: the vernal equinox regresses westward in the fixed stellar frame. A fixed star therefore gains tropical longitude relative to the moving equinox, while its sidereal longitude remains fixed.

This is a first-order conversion. A full model must include time-dependent precession, nutation and the selected ecliptic/equinox definitions.

---

## 5. THE 27 REGULAR DIVISIONS

The 360° circle is partitioned into 27 equal sectors:

360° / 27 = **13°20′ per sector**.

- Sector 01 begins at R₀.
- Each following boundary advances by 13°20′.
- Sector 27 ends at 360°.
- 360° is normalised back to 0°.
- Names remain deferred.

The sectors are angular intervals, not equal-duration calendar units. A body crosses them according to its own apparent longitude and instantaneous angular speed.

---

## 6. FIRST-PASS SECTOR-CROSSING TEST — GEOMETRIC EPHEMERIS

A first-pass 397-local-day geometric ephemeris has now been generated from the orbital-element register. It samples the star and planets in geocentric ecliptic longitude and latitude at each local-day boundary, and searches for sector crossings using a 0.05-local-day sampling interval with linear interpolation.

**Important correction:** a planet's synodic period is the interval between repeating alignments with the star (for example, conjunction to conjunction). It is not the time required for the planet's geocentric longitude to travel through 360° against the fixed stars. Dividing a planetary synodic period by 27 therefore does not give its sector-crossing cadence. The earlier mean-cadence table used that incorrect shortcut and is withdrawn.

### Actual sector crossings found in the 397-day geometric test

| Body | Crossings detected | Prograde | Retrograde | Mean interval between detected crossings (local days) |
|---|---:|---:|---:|---:|
| Star | 27 | 27 | 0 | 14.678 |
| Moon | 351 | 351 | 0 | 1.128 |
| Planet I | 34 | 30 | 4 | 11.010 |
| Planet II | 26 | 25 | 1 | 15.530 |
| Planet IV | 20 | 20 | 0 | 20.436 |
| Planet V | 3 | 3 | 0 | 71.300* |
| Planet VI | 0 | 0 | 0 | — |
| Planet VII | 2 | 1 | 1 | 62.165* |
| Planet VIII | 1 | 1 | 0 | — |

*For bodies with very few crossings, the mean gap is only the mean between the detected events in this particular 397-day window. It is not a stable long-term cadence.

### Interpretation

- The star crosses all 27 sector boundaries once in one mean seasonal year.
- The Moon completes about 13 sidereal circuits during the test window, producing 351 sector crossings (13 × 27).
- Planet I and Planet II show retrograde recrossings, which is why their detected crossing counts can exceed or differ from a simple 27-sector annual count.
- The outer planets move slowly against the stellar background. Some do not cross any boundary during this particular year.
- These are first-pass geometric results from the selected initial orbital elements. They are not final apparent sky positions.

### Synodic periods — a separate conjunction-cycle quantity

Using the provisional Keplerian orbital periods and the revised Earth-2319 mean year, approximate conjunction-to-conjunction cycles are:

| Body | Approximate geocentric synodic period (Earth-standard days) |
|---|---:|
| Planet I | 117.82 |
| Planet II | 520.42 |
| Planet IV | 773.89 |
| Planet V | 396.47 |
| Planet VI | 375.79 |
| Planet VII | 367.57 |
| Planet VIII | 365.42 |

These synodic values are useful for conjunction, opposition and recurring aspect calculations. They must not be used as the denominator for fixed-star sector-crossing rates.

### Moon's separate cycles

Using the calibrated mean synodic interval of 30.2499999 Earth-standard days and the 100-year J₂ mean apparent solar year of 363.221992 Earth-standard days:

- Mean lunar sidereal period ≈ 27.9243897 Earth-standard days.
- Equivalent local-day duration ≈ 30.46297 local days.
- Mean interval per 27-sector lunar circuit ≈ 1.12826 local days.

The actual Moon's longitude varies non-uniformly due to eccentricity, perturbations and J₂. The 351 crossings in the first-pass file use a constant mean sidereal period for the lunar geometric track; they are not a substitute for the time-resolved N-body + J₂ lunar ephemeris.

## 7. WHY ACTUAL CROSSING DATES ARE STILL PENDING

Exact sector ingress and egress dates require:
1. A selected epoch and full initial state vectors.
2. Heliocentric orbital elements for all planets at that epoch.
3. Lunar orbital elements and the selected J₂ model.
4. Transformations from heliocentric coordinates to geocentric apparent directions.
5. Light-time and aberration treatment if observational precision is required.
6. Tropical and sidereal coordinate conversion using the precession model.
7. Fine enough time sampling to catch stationary points and retrograde recrossings.
8. Root-finding for each longitude crossing.

The previously generated 363-day daily CSVs remain historical test products. They must not be relabelled as leap-model ephemerides.

---

## 8. THE SPECIAL 28TH OCCURRENCE

The special 28th remains separate from the 27-sector grid. No 28th equal division is introduced.

To test a rare auspicious occurrence scientifically, first identify a measurable candidate event class without assigning cultural meaning. Examples for later comparison could include:
- A rare Moon–planet conjunction within a defined angular tolerance.
- A particular multi-body alignment.
- A lunar phase combined with a sector boundary crossing.
- A recurrence involving a node or eclipse-season condition.

These are candidate classes only, not selections. Their recurrence intervals cannot be calculated until the creator selects the event definition and angular tolerances. No name or cultural interpretation is assigned.

---

## 9. NEXT REQUIRED MODEL

1. Replace the fixed precession-rate approximation with a coupled spin-axis and lunar-node model.
2. Include torques from the other planets.
3. Include J₂ evolution sensitivity and a realistic moment-of-inertia range.
4. Define the reference epoch and all initial orbital elements consistently.
5. Generate actual geocentric apparent longitude time series for the Moon, star and all planets.
6. Find all 27-sector boundary crossings over a 396-day common year and a 397-day leap year.
7. Include retrograde boundary recrossings.
8. Quantify event-time uncertainty and convergence.
9. Evaluate rare 28th-event candidates only after a measurable trigger is selected.

---

## 10. STATUS

- 27 equal angular sectors: numerical geometry established as a working proposal.
- Sector width: 13°20′.
- Sidereal reference: provisional fixed inertial origin R₀; no star named.
- First-order axial precession: approximately 54.70 arcseconds/year; not a final dynamical solution.
- Nominal precession cycle: approximately 23,692 years under the simplified model.
- Mean sector cadence: calculated for Moon, star and all seven other planets.
- Exact crossing event dates: pending full apparent-position ephemeris.
- Special 28th: separate rare-event candidate; trigger and recurrence unresolved.
- Planet names, division names and cultural meanings: deferred until the complete blueprint is ready.

**End of report.**


## 11. ALIGNMENT WITH THE LATEST 100-YEAR J₂ CALIBRATION

A repository audit found a newer calibration than the earlier leap-year proposal summary. The current Earth-2319 semi-major axis is **0.996290 AU**, not 0.996295 AU. The 100-year J₂ integration measures a mean apparent solar-longitude cycle of **363.221992 Earth-standard days = 396.242173 local days**. This differs from the 396.2422-day target by about 2.3 seconds per year and is within the current model's stated numerical resolution. The lunar semi-major axis is **376,706.18 km**, calibrated in the 100-year J₂ model to a mean synodic interval of 30.2499999 Earth days (32.9999999 local days). These are the current numerical baselines for the next ephemeris test. The 100-year J₂ report includes Newtonian mutual point-mass gravity plus the provisional J₂ term; it does not include time-evolving spin-axis precession or tidal dissipation.


## 12. GEOMETRIC EPHEMERIS FILES CREATED

- [Daily geometric ephemeris, elapsed local-day boundaries 0–397](EPHEMERIS/EARTH-2319_LEAP_MODEL_GEOMETRIC_EPHEMERIS_DAY0_TO397.csv)
- [Unnamed 27-sector crossing events, elapsed local days 0–397](EPHEMERIS/EARTH-2319_LEAP_MODEL_27_SECTOR_CROSSINGS_DAY0_TO397.csv)

The daily file has 398 time-boundary rows (day 0 through day 397). Day 396 is the common-year boundary and, in a leap year, the start of intercalary day 397; day 397 is the end of the leap year. Sector crossings were detected from a 0.05-local-day sampling grid and linearly interpolated. These are geometric, Keplerian first-pass products; they omit planetary mutual perturbations, time-dependent lunar J₂ dynamics, light-time and aberration. They are an intermediate test dataset, not the final almanac.


## 13. PRECESSION ESTIMATE UPDATED TO THE LATEST BASELINE

Using the current semi-major axis of 0.996290 AU, the measured 363.221992-Earth-day mean apparent solar cycle, the 21 h 56 min 40.6 s sidereal rotation, and the stated J₂ / moment-of-inertia assumptions, the first-order values are: stellar torque 16.6839 arcseconds/year; lunar torque 38.0180 arcseconds/year; combined approximately **54.7018 arcseconds/year**, giving a nominal cycle of approximately **23,692.1 years**. These remain analytical estimates under the simplifications already listed, not a coupled spin-axis integration.
