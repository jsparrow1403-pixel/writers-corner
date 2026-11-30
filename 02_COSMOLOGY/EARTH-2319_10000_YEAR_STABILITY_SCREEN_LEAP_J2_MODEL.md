# EARTH-2319 — 10,000-YEAR STABILITY SCREEN (LEAP + J₂ MODEL)

**Department:** 02 — Cosmology  
**Status:** NUMERICAL SCREEN COMPLETE — PROPOSAL  
**Canon status:** NOT APPROVED — creator review pending  
**Model:** Star + eight planets + Moon; Newtonian point-mass gravity plus Earth-2319 J₂  
**Integrator:** Fixed-step velocity-Verlet / leapfrog  
**Purpose:** Repeat the earlier long-term screening with the revised 0.996290-AU Earth-2319 orbit and J₂-calibrated Moon.

---

## 1. EXECUTIVE RESULT

A new 10,000-Earth-standard-year integration was completed using the revised leap-model initial conditions.

Two fixed timesteps were compared:
- 0.125 Earth-standard day (3 hours).
- 0.0625 Earth-standard day (90 minutes).

Both integrations remained free of planetary collisions or close encounters in the sampled record. The closest planetary pair was Planet V–Planet VI, with a minimum sampled separation of approximately 3.933 AU, or 7.89 mutual Hill radii.

The Moon remained bound to Earth-2319 throughout the integration. Its sampled osculating orbital elements remained within bounded ranges. No escape or collision was observed.

**This is a 10,000-year stability screen, not proof of stability over millions or billions of years.**

---

## 2. INITIAL CONDITIONS

The model uses the revised leap + J₂ reference configuration:
- Central star: 1.00 solar mass.
- Eight planets, including Earth-2319.
- Earth-2319 semi-major axis: 0.996290 AU.
- Earth-2319 eccentricity: 0.0167.
- Earth-2319 mass: 0.88 Earth masses.
- Moon semi-major axis: approximately 376,706.18 km.
- Moon mass: 0.0123 Earth masses.
- Moon eccentricity: 0.055 initial.
- Moon inclination: 5.145° initial relative to the ecliptic reference plane.
- Earth-2319 J₂: 0.00122 (provisional).
- Spin-axis pole: 23.5° tilt toward +90° solar longitude at the reference epoch (provisional fixed orientation).

The model includes the mutual Newtonian gravity of all ten bodies and the J₂ acceleration of Earth-2319 on the Moon, with an equal-and-opposite reaction on the planet.

No tidal dissipation, lunar recession, spin-axis precession, higher gravitational harmonics or relativistic corrections are included.

---

## 3. NUMERICAL CONVERGENCE AND ENERGY CHECK

| Test | Timestep | Duration | Output interval | Relative total-energy drift |
|---|---:|---:|---:|---:|
| Coarse | 0.125 day | 10,000 years | 100 days | Approximately 3.3 × 10⁻⁹ |
| Fine | 0.0625 day | 10,000 years | 100 days | Approximately 3.4 × 10⁻¹⁰ |

The energy diagnostic includes the Newtonian pair potentials and the Earth-2319–Moon J₂ potential. The fine run's relative energy drift is lower by roughly an order of magnitude.

The two timestep runs produce closely matching planetary orbital-element envelopes. The lunar sampled orbital-element ranges are also similar, with small differences expected from timestep and output sampling.

This supports numerical consistency for this screening interval. It does not eliminate systematic uncertainty in the assumed masses, orbital elements, J₂ or omitted tides.

---

## 4. PLANETARY ORBITAL-ELEMENT ENVELOPES

The table gives sampled minimum/maximum osculating semi-major axis and eccentricity during the 10,000-year fine-step integration. Semi-major axis is in AU.

| Body | Semi-major axis min | Semi-major axis max | Eccentricity min | Eccentricity max |
|---|---:|---:|---:|---:|
| Planet I | 0.389999 | 0.390002 | 0.01910 | 0.02005 |
| Planet II | 0.699991 | 0.700014 | 0.02499 | 0.02745 |
| Earth-2319 | 0.995226 | 0.997370 | 0.01198 | 0.01770 |
| Planet IV | 1.519877 | 1.520081 | 0.03407 | 0.03509 |
| Planet V | 5.197800 | 5.203193 | 0.04264 | 0.04769 |
| Planet VI | 9.551712 | 9.624714 | 0.03038 | 0.04707 |
| Planet VII | 19.107659 | 19.282218 | 0.04025 | 0.05582 |
| Planet VIII | 30.063700 | 30.397998 | 0.03746 | 0.05037 |

The semi-major axes remain bounded around their initial orbital scales. The largest sampled eccentricity in the planetary set is approximately 0.0558 for Planet VII.

No planet shows a sampled runaway eccentricity or large semi-major-axis migration during this 10,000-year interval.

---

## 5. PLANETARY SEPARATION SCREEN

The closest sampled pair separations, expressed in mutual Hill radii, are:

| Pair | Minimum sampled separation | Mutual Hill radii |
|---|---:|---:|
| Planet II – Earth-2319 | 0.2651 AU | 27.12 |
| Planet I – Planet II | 0.2847 AU | 58.66 |
| Earth-2319 – Planet IV | 0.4721 AU | 36.79 |
| Planet I – Earth-2319 | 0.5946 AU | 87.69 |
| Planet II – Planet IV | 0.7511 AU | 71.97 |
| Planet IV – Planet V | 3.3826 AU | 16.67 |
| Planet V – Planet VI | 3.9326 AU | **7.89** |

Planet V–Planet VI remains the closest pair in mutual Hill units. Its sampled minimum separation remains above the idealised two-planet circular/coplanar Hill-stability threshold of about 3.46 mutual Hill radii.

The 3.46 threshold is not a general proof for an interacting eight-planet system. The numerical result only shows that no close encounter appears in this 10,000-year run.

---

## 6. MOON'S SAMPLED ORBITAL ENVELOPE

The Moon remained gravitationally bound to Earth-2319 throughout the 10,000-year integration.

| Quantity | Sampled range |
|---|---:|
| Geocentric distance | 340,012–402,109 km |
| Osculating semi-major axis | 368,909–377,549 km |
| Osculating eccentricity | 0.03607–0.09498 |
| Inclination to ecliptic reference plane | 4.736°–5.290° |

The distance and element extrema are sampled at 100-day output intervals. They are not exact perigee/apogee or instantaneous extrema; short-period extrema can fall between output samples.

The Moon's orbit shows bounded variation and no escape or collision in this model.

The initial 33-local-day mean synodic calibration is a reference-epoch target. Over 10,000 years, the actual lunar phase cycle and precession evolve; this screen does not claim a fixed 33-day lunation over the entire interval.

---

## 7. WHAT THIS TEST SUPPORTS

Within the assumed point-mass + fixed-J₂ model:
- The revised planetary system remains dynamically well separated over 10,000 years.
- Planet V–Planet VI is the closest pair, but no close encounter occurs in the sampled run.
- Planetary semi-major axes and eccentricities remain within bounded envelopes.
- The Moon remains bound to Earth-2319 with bounded sampled orbital elements.
- The two timestep tests show good energy behaviour and similar orbital-element envelopes.

---

## 8. WHAT THIS TEST DOES NOT PROVE

- Billion-year stability.
- Stability under all possible initial phases or perturbations.
- Robustness to changes in planetary masses, eccentricities or inclinations.
- Stability after adding tidal dissipation and spin evolution.
- Stability after changing the assumed J₂ or spin-axis orientation.
- Long-term resonance protection or resonance overlap.
- Geological evolution of the Moon's orbit.

The previous 10,000-year and 100,000-year tests belonged to the pre-leap orbital configuration. This report is the updated 10,000-year screen for the current provisional leap + J₂ model.

---

## 9. NEXT TESTS

1. Add weak, Earth-like and strong tidal dissipation scenarios.
2. Include spin-axis precession and test multiple pole orientations.
3. Extend the revised planetary system to 100,000 years with timestep convergence.
4. Re-evaluate Planet V–Planet VI resonance angles and any other candidate commensurabilities.
5. Run a broader sensitivity ensemble with perturbed initial orbital phases.
6. Only after these tests, consider longer integrations and any claim of geological-time stability.

---

**End of report.**
