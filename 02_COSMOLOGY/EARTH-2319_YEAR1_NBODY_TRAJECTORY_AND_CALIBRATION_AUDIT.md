# EARTH-2319 — YEAR 1 FULL-SYSTEM N-BODY TRAJECTORY AND CALIBRATION AUDIT

**Department:** 02 — Cosmology  
**Status:** NUMERICAL VALIDATION REPORT — FIRST-PASS PROPOSAL  
**Canon status:** NOT APPROVED — creator review pending  
**Model epoch:** Year 1, Day 1, northern vernal-equinox reference  
**Bodies:** SUN-1268, eight major planets, Earth-2319's Moon  
**Purpose:** Record the first full-system one-year propagation, numerical diagnostics, data exports and the calibration issue exposed by the run.

> This report records a test, not a canon decision. The starting elements are proposals. The result must not be treated as a precision almanac or long-term stability proof.

## 1. INPUTS AND RECONCILIATION

The run used the current shared-epoch element set in `EARTH-2319_ORBITAL_ELEMENTS_AND_EPOCH_REGISTER.md`, with the following controlled change:

- Star gravitational parameter: nominal solar value μ☉ = 1.32712440018 × 10^20 m³/s².
- Newtonian gravitational constant: G = 6.67430 × 10⁻¹¹ m³ kg⁻¹ s⁻².
- Earth-2319 mass: 0.88 Earth masses.
- Earth-2319 target isolated two-body sidereal period: 363.2220167 Earth-standard days, equivalent to 396.2422 22-hour local days.
- Diagnostic refitted Earth-2319 semi-major axis: **0.996283355861 AU**.
- Earth-2319 eccentricity: 0.0167; periapsis direction: 102 degrees; reference-epoch mean anomaly: 76.1331 degrees.
- Moon mass: 0.0123 Earth masses; semi-major axis: 376,706.18 km; eccentricity: 0.055; inclination to the reference orbital plane: 5.145 degrees.
- Provisional Earth-2319 J2: 0.00122; radius: 5,989 km; fixed spin-axis direction tilted 23.5 degrees toward +90 degrees ecliptic longitude at the epoch.

The 0.996283355861 AU value is a diagnostic two-body refit, not an approved replacement for the existing 0.996290 AU proposal. It was selected to make the isolated star–Earth-2319 two-body period equal the target value under one consistent nominal gravitational parameter. The full interacting model must determine the actual apparent/tropical year.

## 2. NUMERICAL METHOD

- Full Newtonian point-mass gravity among the star, eight planets and Moon.
- Earth-2319 J2 acceleration applied to the Moon, with the equal-and-opposite orbital reaction applied to Earth-2319.
- Fixed-step velocity-Verlet / leapfrog integration.
- Integration step: **540 seconds (9 minutes)**.
- Duration: **363.2220167 Earth-standard days**, equal to **396.2422 local 22-hour days**.
- Integration steps: **58,116** (final step shortened to end exactly at the target duration).
- Output cadence: one local solar day, plus the exact initial and final epochs.
- Output epochs: **398**.
- Initial states are constructed from the proposed osculating elements and shifted to the system barycentre.

The J2 spin axis is held fixed in inertial space. Planetary spin evolution, tidal forces and spin-axis precession are not integrated.

## 3. NUMERICAL DIAGNOSTICS

| Diagnostic | Result |
|---|---:|
| Maximum relative total-energy drift | 1.313 × 10⁻¹¹ |
| Maximum relative angular-momentum projection drift along fixed J2 axis | 1.007 × 10⁻¹⁴ |
| Independent DOP853 endpoint position difference from leapfrog | approximately 6.53 × 10⁻⁷ AU maximum across bodies |
| Independent DOP853 endpoint velocity difference | approximately 4.75 × 10⁻⁸ AU/day maximum across bodies |

The energy diagnostic includes the conservative Earth–Moon J2 potential. The angular-momentum figure is the component along the fixed symmetry axis; the full angular-momentum vector is not expected to remain fixed under a fixed-axis J2 potential. The independent endpoint comparison is a useful cross-check, but does not replace a systematic step-size convergence study.

## 4. CALENDAR RETURN TEST — FAILED CALIBRATION GATE

The initial geocentric geometric longitude of SUN-1268 is approximately 0 degrees. During the run, the next crossing of 360 degrees occurs at:

- **362.695353 Earth-standard days**
- **395.667657 local 22-hour days**

The integration itself continues to 363.2220167 Earth days / 396.2422 local days. At that endpoint, the unwrapped geometric solar longitude is approximately **360.524410 degrees**.

Therefore the first solar-longitude return is about **0.574543 local day (approximately 12 hours 38 minutes)** earlier than the 396.2422-local-day target.

This is the central result of the test. The isolated two-body semi-major-axis refit does not, by itself, calibrate the interacting system's geocentric apparent solar-longitude cycle. The full-system result depends on the initial conditions, perturbations and the exact definition of the year being measured.

**Do not use this run as a calibrated civil-season ephemeris.** The next task is to investigate the return-time discrepancy using a controlled multi-year integration and a defined equinox/tropical-year reference, then refit the initial orbital elements consistently.

## 5. OUTPUT DATASETS

The following CSVs were generated in the working session:

1. `EARTH2319_YEAR1_NBODY_STATE_VECTORS.csv` — 3,980 rows; 398 epochs × 10 bodies. Contains star-centric positions (AU) and velocities (AU/day), with elapsed Earth/local time and civil-day mapping.
2. `EARTH2319_YEAR1_GEOCENTRIC_SKY_EPHEMERIS.csv` — 398 rows; geometric geocentric ecliptic longitude, latitude, distance and unnamed 27-sector index for SUN-1268, the Moon and seven other planets, plus a kinematic Earth-2319 spin-phase column.

Two plots were also generated:
- `EARTH2319_YEAR1_ORBITAL_PATHS_FULL_SYSTEM.png`
- `EARTH2319_YEAR1_ORBITAL_PATHS_INNER_SYSTEM.png`

These outputs are currently working-session artefacts. They have not yet been archived in this repository. Their sky positions are geometric, not apparent: no one-way light-time, aberration, gravitational deflection, topocentric parallax, atmospheric refraction or local-horizon correction is included.

## 6. IMPORTANT LIMITATIONS

1. The starting orbital elements remain design proposals, not observed or approved values.
2. Only one target-year interval was propagated; it is not a 100-year calibration.
3. The solar-longitude return test failed the target-year tolerance and must be investigated.
4. J2 is provisional and applied only to the Moon's acceleration around Earth-2319.
5. No tidal dissipation, lunar recession, evolving eccentricity from tides, spin torque or spin-axis precession is included.
6. No relativistic corrections or higher gravity harmonics are included.
7. The 27-sector index is a geometric longitude bin only; sector names remain intentionally deferred.
8. No planetary apparent magnitude or local visibility claim is made.

## 7. NEXT REQUIRED WORK — IN ORDER

| Order | Work item | Gate |
|---:|---|---|
| 1 | Audit the gravitational-parameter convention and every initial element against the source registers. | Confirm units and common epoch. |
| 2 | Propagate multiple consecutive years and measure successive geometric equinox returns. | Establish a stable mean return interval. |
| 3 | Separate sidereal orbital period, geocentric apparent solar-longitude cycle and tropical/equinox year. | Define which quantity the civil calendar follows. |
| 4 | Refit Earth-2319's elements using the chosen observable and the same full-system integration. | Meet the target-year tolerance. |
| 5 | Repeat with at least two smaller timesteps and compare event times and state vectors. | Numerical convergence. |
| 6 | Only after the above gates pass, regenerate the common-year/leap-year state-vector and sector-crossing datasets. | Almanac release candidate. |
| 7 | Add light-time and apparent-position corrections, then observer-grid visibility. | Apparent sky almanac. |
| 8 | Revisit long-term stability and resonance screens with the reconciled initial conditions. | Updated long-term screening. |

## 8. CREATOR REVIEW

All parameters and outputs remain proposals. This report does not name planets, sectors or Nakshatras and does not alter canon. The next action is technical calibration, not naming or creative interpretation.

**End of report.**
