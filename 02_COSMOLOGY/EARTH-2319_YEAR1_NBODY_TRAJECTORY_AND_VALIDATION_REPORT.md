# EARTH-2319 — FIRST-YEAR N-BODY TRAJECTORY AND VALIDATION REPORT

**Department:** 02 — Cosmology  
**Status:** FIRST-YEAR NUMERICAL RUN COMPLETE — VALIDATION FLAGGED  
**Canon status:** PROPOSAL ONLY — creator review pending  
**Model:** SUN-1268 + eight planets + Earth-2319's Moon; Newtonian mutual point-mass gravity plus provisional Earth-2319 J₂  
**Integrator:** Fixed-step velocity-Verlet / leapfrog  
**Reference epoch:** Proposed Year 1, Day 1, northern vernal equinox, near new Moon  
**Purpose:** Produce the first reproducible time-resolved trajectory and test whether the current orbital register actually reproduces the intended calendar year.

---

## 1. EXECUTIVE RESULT

The first 396.2422-local-day trajectory was integrated and exported. It includes the star, all eight major planets and Earth-2319's Moon.

**The numerical integration itself is well behaved, but the run exposed a calendar/orbit mismatch that must be resolved before this trajectory can become the reference almanac.**

| Diagnostic | Result |
|---|---:|
| Model duration | 363.2220167 Earth-standard days |
| Equivalent local time | 396.2422000 local solar days |
| Integration step | 540 seconds (9 minutes) |
| Integration steps | 58,116 |
| Saved output epochs | 398 |
| Maximum relative total-energy drift | 1.313 × 10⁻¹¹ |
| Maximum relative drift in angular momentum projected on the fixed J₂ spin axis | 1.007 × 10⁻¹⁴ |
| Geometric solar longitude at final output | 360.524410° (unwrapped) |
| First return to 360° solar longitude | 362.695353 Earth days = 395.667657 local days |

The first geometric equinox-to-equinox return therefore occurs about **0.574543 local day (12 hours 38 minutes)** earlier than the 396.2422-local-day target. The Sun's apparent geocentric longitude has advanced to 360.524410° by the end of the nominal mean-year integration.

This is not a numerical integration failure. It is a physical/model-calibration discrepancy between the selected initial orbital phases, the interacting planetary system and the intended mean-year calendar target. A single first-year interval need not equal the long-term mean year, but this difference is large enough that it must be investigated and quantified over a longer, consistently defined run.

**Do not silently treat 396.2422 local days as the exact first equinox-to-equinox interval.**

---

## 2. INPUTS USED

### Central star and planets

- SUN-1268 nominal solar gravitational parameter: 1.32712440018 × 10²⁰ m³/s².
- Planetary masses: Planet I 0.055 M⊕; Planet II 0.65 M⊕; Earth-2319 0.88 M⊕; Planet IV 0.18 M⊕; Planet V 220 M⊕; Planet VI 85 M⊕; Planet VII 15 M⊕; Planet VIII 17 M⊕.
- Orbital eccentricities, inclinations, nodes, arguments of periapsis and mean anomalies were taken from the current shared-epoch orbital-element proposal, except for the explicitly noted Earth-2319 semi-major-axis refit below.
- The star and planets were initialized from heliocentric osculating elements, converted to Cartesian states, then shifted to the total-system barycentre.

### Earth-2319 orbital refit used in this test

The target isolated two-body period was set to 363.2220167 Earth-standard days, including Earth-2319's proposed mass. Using the nominal solar gravitational parameter consistently gives:

**a = 0.996283355861 AU**

This is a diagnostic refit for this run. It is not yet a replacement for the 0.996290-AU value in the existing register. The difference must be resolved by comparing the same observable—sidereal orbital period, geometric apparent solar-longitude cycle or tropical year—over the same integration and reference epoch.

### Moon and J₂

- Moon mass: 0.0123 M⊕.
- Moon semi-major axis: 376,706.18 km.
- Moon eccentricity: 0.055.
- Moon inclination: 5.145° to the reference orbital plane.
- Ascending node: 0°.
- Argument of periapsis: 90°.
- Mean anomaly: 276.299357°.
- Earth-2319 radius: 5,989 km.
- Provisional J₂: 0.00122.
- Fixed spin-axis pole: tilted 23.5° toward +90° ecliptic longitude at the reference epoch.

The Moon begins near new-Moon conjunction. The J₂ acceleration is applied to the Moon with the equal-and-opposite orbital reaction on Earth-2319.

---

## 3. NUMERICAL METHOD AND OUTPUT

The model uses Newtonian mutual point-mass gravity among the ten bodies, plus Earth-2319's axisymmetric J₂ term acting on the Moon. The integration uses a 540-second fixed timestep and velocity-Verlet/leapfrog updates.

The energy diagnostic includes Newtonian pair potentials and the Earth–Moon J₂ potential. The reported angular-momentum diagnostic is the component along the fixed J₂ spin axis; the full orbital angular-momentum vector is not expected to remain constant when an external fixed symmetry axis is imposed.

Two machine-readable exports were generated:

1. **Year 1 N-body state vectors:** star-centric XYZ positions in AU and relative velocities in AU/day for all ten bodies, at 22-hour local-day output intervals.
2. **Year 1 geocentric sky ephemeris:** geometric geocentric ecliptic longitude, latitude, distance and unnamed 27-sector index for SUN-1268, the Moon and all seven other planets; includes a kinematic Earth-2319 spin phase.

The outputs contain 398 epochs including the reference instant and final fractional local day. Positions are geometric, not light-time-corrected apparent positions.

---

## 4. REFERENCE-EPOCH SKY SNAPSHOT

| Body | Geocentric longitude | Latitude | Unnamed sector |
|---|---:|---:|---:|
| SUN-1268 | 0.000° | 0.000° | 01 |
| Planet I | 359.154° | +0.244° | 27 |
| Planet II | 34.666° | +0.060° | 03 |
| Planet IV | 37.937° | −1.100° | 03 |
| Planet V | 79.131° | −0.851° | 06 |
| Planet VI | 26.769° | +1.421° | 03 |
| Planet VII | 346.831° | +0.502° | 27 |
| Planet VIII | 253.115° | −1.512° | 19 |
| Moon | 0.000° | approximately 0° | 01 |

These values are recalculated from the integrated Cartesian state at the reference epoch. They are close to the earlier geometric snapshot but should replace it only after the orbital-input audit is complete.

---

## 5. WHAT THE FIRST YEAR SHOWS

- All eight planets and the Moon have a continuous numerically propagated trajectory over the requested interval.
- The Moon remains near the intended new-Moon reference alignment at the epoch.
- The Moon's geocentric longitude completes many sector circuits during the year; sector changes are detected from the time series, not inferred from the synodic month alone.
- The outer planets move only through short arcs during one Earth-2319 year. Their complete orbital ellipses are shown only as geometric reference curves in the plot; the solid first-year tracks are the integrated trajectory.
- The first solar-longitude return does not coincide with the 396.2422-local-day target in this particular initial-phase realization.

The output should therefore be considered a **first-year diagnostic trajectory**, not a final seasonal almanac.

---

## 6. IMPORTANT LIMITATIONS

This run does not include:
- Dwarf planets, main-belt asteroids, Trojan populations, comets or distant reservoirs.
- The other proposed planetary moons or ring particles.
- Tidal dissipation, lunar recession or evolving planetary spin.
- Spin-axis precession or time-varying J₂.
- Higher gravity harmonics, relativistic corrections, solar radiation pressure or comet outgassing.
- Light-time, aberration, gravitational deflection or topocentric observer corrections.
- Atmospheric refraction, twilight, terrain horizon or apparent magnitudes.

Earth-2319's rotation is tracked **kinematically** using the proposed sidereal spin period. It is not dynamically evolved. The J₂ pole is held fixed, and no tidal torque is applied to the planet's spin. This is not a coupled orbit–spin solution.

---

## 7. RECONCILIATION TASKS RAISED BY THIS RUN

1. Recalculate the two-body periods using one consistent set of nominal gravitational parameters and correct the conflicting printed values in the planetary register.
2. Run the same full-system model for at least 100 years with the same epoch and force model; measure every equinox-to-equinox interval and the long-term mean.
3. Separate the sidereal orbital period, geometric apparent solar-longitude year and tropical year. Do not treat them as interchangeable.
4. Refit the Earth-2319 osculating elements against the chosen seasonal-year observable, not merely the isolated two-body formula.
5. Recalibrate the Moon's mean synodic cycle using the same constants and integration model; compare direct conjunction intervals with the sidereal/synodic relation.
6. Repeat the first-year run after the orbital refit and compare event times at finer output cadence.
7. Only after the baseline passes should the full apparent-position corrections, visibility calculations and small-body perturbations be added.

---

## 8. STATUS AND CREATOR REVIEW

This run is a successful numerical propagation and a failed calendar-validation pass. That is a useful result: it has identified a mismatch that would otherwise have contaminated the almanac.

All numerical values remain proposals. No planet, Moon, calendar, spin or orbital parameter is promoted to approved canon by this report.

**End of report.**
