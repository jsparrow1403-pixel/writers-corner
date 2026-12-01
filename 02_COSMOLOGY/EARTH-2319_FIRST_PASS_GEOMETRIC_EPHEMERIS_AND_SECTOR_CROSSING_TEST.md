# EARTH-2319 — FIRST-PASS GEOMETRIC EPHEMERIS AND SECTOR-CROSSING TEST

**Department:** 02 — Cosmology  
**Status:** FIRST-PASS COMPUTATIONAL TEST — PROPOSAL  
**Canon status:** NOT APPROVED — creator review pending  
**Epoch:** Year 1, Day 1, northern vernal equinox  
**Calendar:** 22-hour local solar day; 396-day common year; 397-day leap year  
**Sector grid:** 27 unnamed equal sectors of 13°20′

## 1. PURPOSE

Generate a consistent first-pass sky-position dataset for the star, Moon and seven other planets across both the 396-day common-year interval and the 397-day leap-year interval. Detect the crossings of the 27 equal ecliptic sectors without assigning names.

This test is an intermediate geometric model. It is not yet a precision navigation almanac.

## 2. CURRENT NUMERICAL BASELINE

| Parameter | Current working value |
|---|---:|
| Mean local solar day | 22 hours |
| Common civil year | 396 local days |
| Leap civil year | 397 local days |
| Mean apparent solar-longitude cycle in 100-year J₂ model | 363.221992 Earth-standard days |
| Equivalent mean solar year | 396.242173 local days |
| Earth-2319 semi-major axis | 0.996290 AU |
| Earth-2319 eccentricity | 0.0167 |
| Earth-2319 axial tilt | 23.5° |
| Provisional J₂ | 0.00122 |
| Calibrated lunar semi-major axis in 100-year J₂ model | 376,706.18 km |
| Mean lunar synodic interval in 100-year J₂ model | 30.2499999 Earth-standard days |
| Mean lunar sidereal period derived from these means | 27.9243897 Earth-standard days |

The measured 363.221992-day mean apparent solar cycle differs from the 396.2422-local-day calendar target by approximately 2.3 seconds per year in this model. The orbital-element register's semi-major axis and the measured perturbed mean solar cycle are not identical to an isolated two-body Kepler period; the ephemeris therefore uses the measured mean solar cycle as Earth-2319's effective mean motion for this first-pass sky calculation.

## 3. DATASETS GENERATED

### A. Daily geocentric geometric positions

File: [Daily geometric ephemeris](EPHEMERIS/EARTH-2319_LEAP_MODEL_GEOMETRIC_EPHEMERIS_DAY0_TO397.csv)

- 398 time-boundary snapshots from elapsed local day 0 through day 397.
- Includes geocentric ecliptic longitude, latitude and numerical sector for the star, Moon and seven planets.
- One local day is 22/24 of an Earth-standard day.
- Day 0 is the reference epoch.
- Day 396 is the common-year boundary and the start of intercalary day 397 in a leap year.
- Day 397 is the end of the leap year.

### B. Sector-boundary crossing events

File: [27-sector crossing events](EPHEMERIS/EARTH-2319_LEAP_MODEL_27_SECTOR_CROSSINGS_DAY0_TO397.csv)

A total of 464 sector-boundary crossings were detected over the test interval.

| Body | Crossings | Prograde | Retrograde |
|---|---:|---:|---:|
| Star | 27 | 27 | 0 |
| Moon | 351 | 351 | 0 |
| Planet I | 34 | 30 | 4 |
| Planet II | 26 | 25 | 1 |
| Planet IV | 20 | 20 | 0 |
| Planet V | 3 | 3 | 0 |
| Planet VI | 0 | 0 | 0 |
| Planet VII | 2 | 1 | 1 |
| Planet VIII | 1 | 1 | 0 |

The Moon's 351 crossings correspond to 13 complete sidereal circuits through 27 sectors each in the 397-local-day window. The outer planets move slowly against the stellar background; a planet can cross no sector boundary during a particular year without any error in the model.

## 4. CRITICAL ASTRONOMICAL DISTINCTION: SYNODIC PERIOD IS NOT SECTOR CADENCE

The synodic period is the interval between repeating configurations relative to the star, such as conjunction-to-conjunction. It is not the time required for a planet's geocentric longitude to move through 360° against the fixed stellar background.

The earlier shortcut of dividing each planet's synodic period by 27 to estimate sector-crossing cadence was incorrect and is withdrawn.

For reference, approximate conjunction-to-conjunction cycles calculated from the proposed orbital semi-major axes and revised Earth-2319 mean year are:

| Planet | Approximate synodic period (Earth-standard days) |
|---|---:|
| Planet I | 117.815 |
| Planet II | 520.406 |
| Planet IV | 773.885 |
| Planet V | 396.471 |
| Planet VI | 375.785 |
| Planet VII | 367.567 |
| Planet VIII | 365.422 |

Use these for conjunction-cycle calculations, not for sector crossing calculations. Sector crossings must be found from the actual geocentric longitude time series, including retrograde loops.

## 5. NUMERICAL METHOD

### Planets and star
1. Use the proposed orbital elements in EARTH-2319_ORBITAL_ELEMENTS_AND_EPOCH_REGISTER.md.
2. Solve Kepler's equation for each planet's heliocentric position.
3. Convert the orbital-plane position to the common ecliptic reference frame using the proposed node, inclination and periapsis angles.
4. Subtract Earth-2319's heliocentric position from each planet's position to obtain a geocentric vector.
5. The star's geocentric direction is the negative of Earth-2319's heliocentric vector.
6. Convert each vector to ecliptic longitude and latitude.

### Moon
- The mean sidereal period is derived from the 100-year J₂ model's mean synodic interval and mean solar cycle.
- The Moon's initial orbital orientation and phase use the orbital register's proposed values.
- The crossing CSV uses a constant mean sidereal period for this first-pass lunar geometric track. It does not integrate the time-varying lunar perturbations.

### Sector crossings
- Divide 360° into 27 equal intervals of 13°20′.
- Sample longitudes every 0.05 local day.
- Unwrap longitude correctly across repeated 360° revolutions.
- Detect each boundary crossing in either direction.
- Linearly interpolate the crossing time between adjacent samples.

## 6. LIMITATIONS AND VALIDITY

This first-pass dataset:
- Is geometric, not apparent; it omits light-time, aberration and gravitational deflection.
- Does not include mutual planetary perturbations in the Keplerian planet tracks.
- Uses the measured 100-year J₂ mean solar cycle as an effective Earth-2319 mean motion, but does not propagate the full 100-year J₂ state vectors into this CSV.
- Uses a constant mean lunar sidereal period rather than a time-resolved N-body + J₂ lunar orbit.
- Does not include a time-evolving spin-axis, nutation or the complete tropical-to-sidereal precession transformation.
- Uses a 0.05-local-day sampling interval; event times are interpolated and require convergence checks at finer intervals.
- Uses the proposed epoch orbital elements, which remain design choices pending creator approval.

The 100-year J₂ integration is a more complete lunar dynamics model and remains the current short-term lunar calibration source. These new CSVs are a broad first-pass geometric sky catalogue to test the sector framework, not a replacement for that integration.

## 7. RESULTS THAT CAN NOW BE USED

1. The 27 equal divisions can be applied consistently to the star, Moon and planets.
2. The Moon's mean sidereal passage implies roughly 1.128 local days per sector on average, with non-uniform real crossings.
3. The star crosses one sector about every 14.678 local days on average.
4. Planet I and Planet II show retrograde recrossings in the selected initial configuration.
5. Outer-planet sector crossing activity is sparse over one year; their sector locations can persist across multiple months.
6. A planet's conjunction cycle and sector-crossing schedule are distinct astronomical records.

## 8. NEXT REQUIRED TESTS

1. Compare 0.05, 0.025 and 0.0125-local-day event sampling to establish crossing-time convergence.
2. Generate full-system N-body geocentric positions using the current calibrated Earth-2319 mean year.
3. Feed the time-resolved 100-year J₂ lunar trajectory into the lunar position and crossing calculation.
4. Integrate spin-axis precession and lunar-node coupling rather than applying a constant first-order rate.
5. Apply the corrected tropical/sidereal offset to the fixed stellar grid.
6. Add apparent-position corrections after geometric convergence is demonstrated.
7. Produce a separate 396-day common-year almanac and 397-day leap-year almanac.
8. Only when the blueprint is stable should celestial bodies and the 27 divisions receive final names.

**Creator control:** all orbital elements and numerical results remain proposals. No planet or sector name is assigned by this report.


## 9. CROSS-CHECK AGAINST THE 100-YEAR FULL-SYSTEM MODEL

A separate event file has been created from the 100-year full-system Newtonian point-mass recalibration report:

[EARTH-2319_LEAP_MODEL_NBODY_FIRST_YEAR_MOON_STAR_SECTOR_CROSSINGS.csv](EPHEMERIS/EARTH-2319_LEAP_MODEL_NBODY_FIRST_YEAR_MOON_STAR_SECTOR_CROSSINGS.csv)

It records the first 27 Moon sector-boundary crossings from the first lunar circuit and all 27 star-longitude crossings over the first seasonal year. These are interpolated from the full-system integration's 0.25-Earth-day output and are more appropriate than the constant-period Moon track in the geometric CSV for those specific events. The full-system report does not provide a complete 397-day all-planet sector-crossing catalogue, so the 464-event Keplerian file remains a separate broad geometric exploration dataset, not the higher-fidelity final event list.

The full-system report also gives a directly measured mean geocentric lunar sidereal-longitude cycle of approximately 27.9253 Earth-standard days. The simple synodic relation using the measured 30.2499996-day synodic interval and 363.221996-day solar cycle gives approximately 27.92439 days. This roughly 0.0009-day difference is a model/averaging-definition discrepancy that must be reconciled before selecting one definitive long-term lunar sidereal period. For exact first-year sector events, use the tabulated full-system crossing times rather than either constant-period approximation.
