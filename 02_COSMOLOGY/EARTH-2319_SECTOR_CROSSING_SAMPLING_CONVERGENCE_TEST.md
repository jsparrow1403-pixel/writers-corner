# EARTH-2319 — SECTOR-CROSSING SAMPLING CONVERGENCE TEST

**Department:** 02 — Cosmology  
**Status:** FIRST-PASS NUMERICAL VALIDATION — PROPOSAL  
**Canon status:** NOT APPROVED — creator review pending  
**Test interval:** Elapsed local days 0–397

## 1. METHOD

The same Keplerian geometric ephemeris and lunar mean-sidereal track were evaluated using three uniform sampling intervals:
- 0.05 local day.
- 0.025 local day.
- 0.0125 local day.

At each sample, geocentric ecliptic longitude was unwrapped across 360° boundaries. Every crossing of a 13°20′ sector boundary was detected in either direction and linearly interpolated between adjacent samples. Crossings were matched chronologically by boundary and direction, so repeated retrograde crossings were not confused.

## 2. EVENT-COUNT CONVERGENCE

| Body | 0.05-day samples | 0.025-day samples | 0.0125-day samples |
|---|---:|---:|---:|
| Star | 27 | 27 | 27 |
| Moon | 351 | 351 | 351 |
| Planet I | 34 | 34 | 34 |
| Planet II | 26 | 26 | 26 |
| Planet IV | 20 | 20 | 20 |
| Planet V | 3 | 3 | 3 |
| Planet VI | 0 | 0 | 0 |
| Planet VII | 2 | 2 | 2 |
| Planet VIII | 1 | 1 | 1 |

All three sampling intervals produced the same crossing counts and directions for every body in this model.

## 3. CROSSING-TIME CONVERGENCE

The maximum and mean absolute differences compare the 0.05-local-day interpolated crossing times against the 0.0125-local-day result, matched chronologically.

| Body | Matched crossings | Maximum difference | Mean difference |
|---|---:|---:|---:|
| Star | 27 | 0.000215 min | 0.000101 min |
| Moon | 351 | 0.00934 min | 0.00374 min |
| Planet I | 34 | 0.15698 min | 0.01855 min |
| Planet II | 26 | 0.01068 min | 0.00130 min |
| Planet IV | 20 | 0.000441 min | 0.000130 min |
| Planet V | 3 | 0.00640 min | 0.00258 min |
| Planet VI | No crossings | — | — |
| Planet VII | 2 | 0.01031 min | 0.00717 min |
| Planet VIII | 1 | 0.000467 min | 0.000467 min |

The largest difference is Planet I at approximately **0.157 minutes (9.42 seconds)**. This is the coarse-versus-fine interpolation difference in the present idealised geometric model, not the total physical uncertainty of the predicted event.

## 4. INTERPRETATION

1. The 0.05-local-day sampling interval detects the same sector-crossing events as the two finer intervals for the current Keplerian geometry.
2. Linear interpolation gives stable crossing times in this test, with a maximum coarse-to-fine difference under ten seconds.
3. Planet I's retrograde loops are the most demanding crossings in this sample; it shows the largest interpolation sensitivity.
4. The Moon's event times are especially smooth here because its track uses a constant mean sidereal period rather than a time-varying N-body/J₂ trajectory.
5. Identical counts across sampling intervals do not prove the physical orbital model is accurate. They validate only the numerical sampling of this particular geometric model.

## 5. LIMITATIONS

This test does not include mutual planetary perturbations in the Keplerian planet tracks, the full time-varying 100-year J₂ lunar trajectory, coupled spin-axis precession, nutation, light-time, aberration, gravitational deflection, topocentric observer position, or uncertainty in the proposed orbital elements and epoch.

The crossing-time convergence values must not be presented as sub-ten-second astronomical accuracy. The dominant uncertainty is currently the physical/model specification, not the interpolation step.

## 6. NEXT VALIDATION

1. Repeat the cadence test using the full-system N-body planetary trajectory.
2. Replace the constant-period lunar path with the time-resolved J₂ lunar trajectory.
3. Integrate spin-axis and tropical/sidereal reference evolution.
4. Compare geometric and apparent positions.
5. Only after these steps should the crossing catalogue be promoted to a reference almanac.

**End of report.**
