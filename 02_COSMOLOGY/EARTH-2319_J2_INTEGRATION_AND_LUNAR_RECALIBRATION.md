# EARTH-2319 — J₂ INTEGRATION AND LUNAR RECALIBRATION

**Department:** 02 — Cosmology  
**Status:** 100-YEAR NUMERICAL SENSITIVITY TEST — PROPOSAL  
**Canon status:** NOT APPROVED — creator review pending  
**Model:** Star + eight planets + Moon, Newtonian point masses plus Earth-2319 J₂  
**Integrator:** Fixed-step velocity-Verlet / leapfrog  
**Purpose:** Add an estimated equatorial bulge to the revised leap-model system and measure its effect on lunar phase timing and precession.

---

## 1. WHAT CHANGED FROM THE POINT-MASS BASELINE

The previous 100-year lunar calibration treated Earth-2319 as a spherical point mass. This test adds an axisymmetric J₂ gravity term to Earth-2319's gravitational field.

The J₂ value is provisional:
- Estimated J₂: **0.00122**.
- Earth-2319 radius: 5,989 km.
- Earth-2319 mass: 0.88 Earth masses.
- Proposed axial tilt: 23.5°.
- Provisional spin-axis orientation in the ecliptic reference frame: pole vector (0, +sin 23.5°, cos 23.5°).

The spin-axis azimuth is a design convention for this first test. It is aligned so that the north pole tilts toward the +90° solar-longitude direction at the reference epoch, corresponding to the provisional northern summer-solstice direction.

This orientation is not yet creator-approved. It is introduced to make the J₂ calculation reproducible.

---

## 2. NUMERICAL METHOD

The integration includes:
- Central star.
- All eight planets, including Earth-2319.
- Earth-2319's Moon.
- Newtonian mutual point-mass gravity among the bodies.
- Earth-2319's axisymmetric J₂ acceleration on the Moon.
- Equal-and-opposite reaction on Earth-2319 from the Moon–J₂ interaction.

The model excludes:
- Higher gravitational harmonics (J₃, J₄ and beyond).
- Tidal dissipation and lunar recession.
- Time evolution of the spin axis.
- Relativistic corrections.
- Light-time, aberration and topocentric corrections.

The J₂ integration was run for 100 Earth-standard years with a fine timestep of 0.00625 Earth day (9 minutes), saving diagnostic output every 0.25 Earth day.

A companion point-mass run used the same initial conditions and timestep to isolate the J₂ difference.

---

## 3. UPDATED LUNAR SEMI-MAJOR AXIS

The lunar semi-major axis was retuned to preserve the 33-local-day mean synodic target in the J₂ model.

**J₂-model calibrated lunar semi-major axis: approximately 376,706.18 km.**

Over 1,207 sampled lunations:

| Quantity | Result |
|---|---:|
| Mean synodic interval | 30.2499999 Earth-standard days |
| Mean local-day equivalent | 32.9999999 local days |
| Standard deviation | 0.1810239 Earth days |
| Shortest sampled interval | 29.9424820 Earth days |
| Longest sampled interval | 30.6242095 Earth days |

The point-mass baseline calibrated near 376,706.05 km. Adding the provisional J₂ term changes the required lunar semi-major axis by only about 0.13 km in this model.

This indicates that the proposed 33-local-day lunar phase match is not materially disrupted by the estimated J₂ term.

---

## 4. PRECESSION RATES — MATCHED TIMESTEP COMPARISON

The point-mass and J₂ integrations were compared using the same 100-year duration and fine 9-minute timestep. Rates below are measured in the ecliptic reference frame.

| Quantity | Point-mass model | With J₂ | J₂ change |
|---|---:|---:|---:|
| Nodal regression | −20.07597°/year | −20.07758°/year | −0.00161°/year |
| Apsidal advance | +42.86472°/year | +42.86603°/year | +0.00132°/year |

The estimated J₂ term has a small but measurable effect in the matched numerical comparison.

The J₂ model's derived nodal period is approximately **17.93045 Earth-standard years**. Using the 100-year mean apparent solar-longitude cycle, the corresponding eclipse year is approximately **344.13574 Earth-standard days**. Eclipse-season centres are separated by about **187.710 local days**.

These are model results for the selected J₂ and spin-axis orientation. A different J₂ or spin-axis pole direction will change the result.

---

## 5. MEAN APPARENT SOLAR YEAR

The 100-year J₂ integration measures a mean apparent solar-longitude cycle of approximately:

**363.221992 Earth-standard days = 396.242173 local days.**

This is effectively unchanged from the point-mass model at the precision relevant to the current calendar proposal.

The value is a mean solar-longitude cycle in the fixed ecliptic reference plane. It is not yet the final tropical year because axial/equinox precession is not included.

---

## 6. YEAR 1 ECLIPSE-CANDIDATE CHECK

The J₂ model retains the same broad first-year eclipse-candidate pattern as the point-mass model.

### Solar candidates
- Y1-D001 00:00 — near-central alignment at the reference epoch.
- Y1-D197 13:44 — strong alignment.
- Y1-D363 10:55 — marginal partial-eclipse candidate.

### Lunar candidates
- Y1-D016 08:09 — penumbral candidate.
- Y1-D181 21:42 — grazing umbral candidate.
- Y1-D379 15:54 — umbral candidate.

These remain screening flags based on ecliptic latitude and approximate shadow thresholds. Exact contacts, magnitudes, paths and local visibility have not been calculated.

---

## 7. WHAT THIS TEST TELLS US

1. The proposed J₂ term is small for the Moon at approximately 376,706 km.
2. The 33-local-day mean synodic target can still be met after including J₂.
3. Nodal and apsidal precession rates shift slightly.
4. Eclipse-year estimates shift only slightly.
5. The exact spin-axis pole orientation must be fixed before the J₂ model can be considered a stable reference.
6. Tidal dissipation remains the next major omitted lunar-evolution process.

The previous point-mass report remains the baseline comparison. This J₂ model is a more detailed proposal, not a final physical model.

---

## 8. NEXT WORK

1. Confirm the spin-axis pole orientation and whether the pole precesses.
2. Test J₂ values over a plausible range to represent internal-structure uncertainty.
3. Add tidal dissipation with explicit k₂/Q scenarios.
4. Track the planet's spin angular momentum and the Moon's orbital angular momentum together.
5. Recalculate lunar phases, sector crossings and eclipse events after the tidal model is included.
6. Repeat long-term integrations under the updated J₂ + tide model.

---

**End of report.**
