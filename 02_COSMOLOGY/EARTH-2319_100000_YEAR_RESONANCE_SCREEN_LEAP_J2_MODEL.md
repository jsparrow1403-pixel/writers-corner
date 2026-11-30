# EARTH-2319 — 100,000-YEAR RESONANCE AND STABILITY SCREEN (LEAP + J₂ MODEL)

**Department:** 02 — Cosmology  
**Status:** NUMERICAL SCREEN COMPLETE — PROPOSAL  
**Canon status:** NOT APPROVED — creator review pending  
**Model:** Star + eight planets + Moon; Newtonian point-mass gravity plus fixed Earth-2319 J₂  
**Integrator:** Fixed-step velocity-Verlet / leapfrog  
**Timestep:** 0.25 Earth-standard day (6 hours)  
**Duration:** 100,000 Earth-standard years  
**Output sampling:** Every 1,000 Earth-standard days  
**Purpose:** Re-test candidate outer-planet commensurabilities and long-term orbital envelopes under the revised leap + J₂ initial conditions.

---

## 1. EXECUTIVE RESULT

A 100,000-year numerical screen was completed for the revised Earth-2319 leap + J₂ model.

Main findings:
- No planetary collision or close encounter is visible in the sampled integration.
- Planet V–Planet VI remains the closest pair in mutual Hill units, at approximately 7.90 mutual Hill radii.
- Planetary semi-major axes remain near their starting values, while eccentricities undergo bounded secular variation in the sampled record.
- The Moon remains bound to Earth-2319 in the sampled model.
- Planet VII–Planet VIII's candidate 2:1 resonant angles circulate; stable 2:1 libration is not demonstrated.
- Planet V–Planet VI remains near the 5:2 period ratio. The candidate 5:2 critical angles show complex bounded-looking oscillations and slow modulation; stable resonance libration is **not confirmed** over this test.

This is a numerical screening result, not a proof of stability over geological time.

---

## 2. MODEL AND NUMERICAL SETTINGS

The model includes:
- One 1.00-solar-mass star.
- Eight planets, including Earth-2319.
- Earth-2319's Moon.
- Mutual Newtonian point-mass gravity.
- Earth-2319 J₂ = 0.00122, held fixed.
- Provisional spin-axis pole tilted 23.5° toward +90° solar longitude at the reference epoch.

The 100,000-year run used a fixed 0.25-day timestep. Output was saved every 1,000 Earth-standard days for orbital-element and resonance-angle analysis.

The relative total-energy drift in the sampled diagnostic was approximately **1.8 × 10⁻⁸** over the 100,000-year interval.

No tidal dissipation, lunar recession, spin-axis precession, higher gravitational harmonics or relativistic corrections were included. The 100,000-year run was not repeated at a second timestep; the 10,000-year screen provides the separate 3-hour / 90-minute convergence comparison.

---

## 3. PLANETARY ORBITAL-ELEMENT ENVELOPES

Sampled osculating semi-major-axis and eccentricity ranges:

| Body | Semi-major axis min (AU) | Semi-major axis max (AU) | Eccentricity min | Eccentricity max |
|---|---:|---:|---:|---:|
| Planet I | 0.389999 | 0.390004 | 0.01975 | 0.02016 |
| Planet II | 0.699991 | 0.700014 | 0.02134 | 0.02648 |
| Earth-2319 | 0.995225 | 0.997366 | 0.00171 | 0.01760 |
| Planet IV | 1.519876 | 1.520076 | 0.03405 | 0.08540 |
| Planet V | 5.197808 | 5.203161 | 0.04170 | 0.05420 |
| Planet VI | 9.551962 | 9.624261 | 0.00071 | 0.04923 |
| Planet VII | 19.106659 | 19.284076 | 0.04026 | 0.06273 |
| Planet VIII | 30.063110 | 30.398563 | 0.03525 | 0.05026 |

The largest sampled eccentricity is approximately 0.0854 for Planet IV. The values show secular variation, but no sampled runaway eccentricity or large semi-major-axis migration during the test.

---

## 4. PLANETARY SEPARATION SCREEN

The closest sampled planetary pairs, expressed in mutual Hill radii:

| Pair | Minimum sampled separation | Mutual Hill radii |
|---|---:|---:|
| Planet II – Earth-2319 | 0.2638 AU | 26.98 |
| Planet I – Planet II | 0.2857 AU | 58.88 |
| Earth-2319 – Planet IV | 0.3968 AU | 30.92 |
| Planet I – Earth-2319 | 0.5836 AU | 86.07 |
| Planet II – Planet IV | 0.6907 AU | 66.18 |
| Planet IV – Planet V | 3.3900 AU | 16.70 |
| Planet V – Planet VI | 3.9389 AU | **7.90** |

Planet V–Planet VI remains the closest pair in mutual Hill units. The minimum sampled separation remains above the idealised two-planet circular/coplanar Hill-stability threshold of roughly 3.46 mutual Hill radii.

This threshold is not a proof for the full eight-planet system. The numerical screen shows no close approach in the sampled trajectory.

---

## 5. CANDIDATE 5:2 PERIOD RATIO — PLANET V / PLANET VI

The mean osculating semi-major axes imply approximate Keplerian periods:
- Planet V: approximately 4,329.94 Earth-standard days.
- Planet VI: approximately 10,843.03 Earth-standard days.
- Period ratio VI/V: approximately **2.5042**, close to 5:2 = 2.5.

Several third-order resonant-angle combinations were examined, including:

[
\phi_1 = 5\lambda_{VI} - 2\lambda_V - 3\varpi_V
]

[
\phi_2 = 5\lambda_{VI} - 2\lambda_V - 3\varpi_{VI}
]

[
\phi_3 = 5\lambda_{VI} - 2\lambda_V - 2\varpi_V - \varpi_{VI}
]

where λ is mean longitude and ϖ is longitude of periapsis.

The angles show substantial oscillation and slow modulation. One mixed argument remains within a limited angular range during this finite run, while other candidate arguments span more than a full turn or change behaviour. The pattern is not sufficiently clean to classify the pair as a stable 5:2 resonance.

**Conclusion:** The pair is near the 5:2 commensurability, but stable resonant libration is unconfirmed. A longer integration, better output cadence and initial-phase sensitivity ensemble are required.

---

## 6. CANDIDATE 2:1 PERIOD RATIO — PLANET VII / PLANET VIII

Mean osculating semi-major axes imply:
- Planet VII: approximately 30,716.02 Earth-standard days.
- Planet VIII: approximately 60,697.21 Earth-standard days.
- Period ratio VIII/VII: approximately **1.9761**, near 2:1 = 2.0.

The two principal first-order resonant angles were examined:

[
\phi_1 = 2\lambda_{VIII} - \lambda_{VII} - \varpi_{VII}
]

[
\phi_2 = 2\lambda_{VIII} - \lambda_{VII} - \varpi_{VIII}
]

Both angles circulate steadily through many revolutions over the 100,000-year interval. No stable 2:1 libration is observed.

**Conclusion:** Planet VII–Planet VIII is near, but not trapped in, the 2:1 mean-motion resonance in this model.

---

## 7. MOON'S SAMPLED ORBITAL ENVELOPE

The Moon remains bound to Earth-2319 throughout the sampled 100,000-year model.

| Quantity | Sampled range |
|---|---:|
| Geocentric distance | 340,496–402,143 km |
| Osculating semi-major axis | 368,948–377,584 km |
| Osculating eccentricity | 0.03550–0.09365 |
| Inclination to ecliptic reference plane | 2.527°–7.501° |

These are sampled values at 1,000-day intervals, not exact perigee/apogee extrema. The Moon's inclination and eccentricity vary over long cycles, but no escape or collision appears in the sampled trajectory.

Tidal dissipation is absent, so the model does not include secular lunar recession or planetary spin-down.

---

## 8. INTERPRETATION

Within the fixed-J₂, point-mass model:
- The revised eight-planet architecture remains well separated over 100,000 years.
- Planet V–VI remains the tightest pair in mutual Hill units.
- Planet V–VI is close to a 5:2 period ratio, but stable libration is not established.
- Planet VII–VIII is close to 2:1, but the tested resonant angles circulate.
- The Moon remains bound with bounded sampled orbital elements.

This supports continued development of the proposed architecture. It does not certify million-year or billion-year stability.

---

## 9. NEXT TESTS

1. Repeat the 100,000-year model at a finer timestep and compare resonance-angle histories.
2. Run an initial-phase sensitivity ensemble for Planet V/VI and VII/VIII.
3. Extend the integration to 1 million years only after timestep and phase convergence.
4. Add tidal dissipation and spin evolution, then test the lunar orbit again.
5. Allow the spin axis and J₂ orientation to evolve if the physical model requires it.
6. Recalculate eclipse and sector-crossing almanacs only after the reference dynamical model is stable enough for the intended time span.

---

**End of report.**
