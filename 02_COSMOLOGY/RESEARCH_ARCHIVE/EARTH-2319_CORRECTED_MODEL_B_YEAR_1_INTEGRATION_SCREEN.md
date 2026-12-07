# EARTH-2319 — CORRECTED MODEL B YEAR 1 INTEGRATION SCREEN

**Execution date:** 2026-12-07  
**Source:** `MODEL_B_NUMERICAL_EPHEMERIS_GENERATOR.py` after Earth–Moon barycentric correction  
**Model:** Ten-body Newtonian point-mass system: SUN-1268, eight planets and Earth-2319's Moon  
**Status:** Corrected integration executed in an analysis environment; source-output CSV has not yet been committed to GitHub. Fixed-reference-plane cycle estimate is preliminary and not a tropical-year result.

## 1. Corrected initial-state construction

The corrected source was independently reproduced. The Moon and Earth-2319 were placed on opposite sides of their pair barycentre using their mass fractions, preserving the specified relative orbital vector and velocity. The complete ten-body state was then recentered.

At epoch:
- Number of gravitating bodies: 10.
- Earth–Moon pair barycentre displacement from the original Earth-analogue state before global recentering: numerical zero in the reproduced construction.
- Total-system barycentre position norm after recentering: approximately (1.17\times10^{-18}) AU.
- Total-system barycentre velocity norm after recentering: approximately (5.70\times10^{-19}) AU/Gaussian-year.
- Instantaneous Earth–Moon separation at the selected eccentric orbital phase: approximately 335,407.4 km. This is not the semi-major axis; the specified semi-major axis remains 336,425.083 km.

## 2. One-reference-year numerical integration

A corrected ten-body DOP853 integration was run over the generator's 398 requested sample epochs, from local day 0 through local day 396 plus the fractional isolated two-body reference endpoint 396.24630654545456.

Settings:
- Relative tolerance: (5\times10^{-11}).
- Absolute tolerance: (5\times10^{-13}).
- Maximum step: 0.00004 Gaussian years.
- Solver success: true.
- Function evaluations: 299,528.
- Returned state array: 60 state variables × 398 epochs.

The 60 state variables are 30 Cartesian position components and 30 velocity components for ten bodies.

Across the 398 returned epochs:
- Maximum relative energy deviation from the initial value: approximately (1.15\times10^{-14}).
- Maximum relative angular-momentum vector deviation: approximately (4.45\times10^{-15}).
- All nine geocentric target-body longitude series were finite.
- Sector indices computed from the 27 equal longitude sectors remained in the valid 1–27 range.

These are integration-quality checks for this finite model and interval. They do not establish long-term dynamical stability.

## 3. Fixed-reference-plane solar-longitude cycle estimate

A separate corrected integration was extended to 400 local days with the same DOP853 tolerances and maximum step, using dense output. The geocentric Sun direction was measured in the model's fixed inertial XY reference plane. The next northward 0°/360° longitude crossing after epoch was root-refined.

Preliminary crossing:
- Epoch: approximately **396.24784136 local days**.
- Difference from the isolated two-body endpoint used by the generator: approximately **0.00153482 local day**, or **121.56 seconds** in 22-hour local-day units.

**Critical limitation:** this is a fixed-reference-plane geometric solar-longitude cycle for the current point-mass model. The model does not include a physically evolving equinox caused by spin-axis precession/nutation. Therefore, do not label this value the fully physical tropical year or use it as a final seasonal calendar calibration.

A half-maximum-step convergence rerun was attempted but did not complete within the available execution window. The 121.56-second offset is therefore a preliminary model result, not a converged final correction.

## 4. Daily CSV status

The integration returned the 398 requested states successfully, and the coordinate series were checked in memory. However, the exact 398-row CSV artifact and its hash have **not** yet been committed to the repository. The daily ephemeris acceptance gate remains open until the actual CSV is generated from the archived source, committed, and checked against the acceptance protocol.

## 5. Eclipse status

The previous Year 1 eclipse screen predates the barycentric source correction. It remains preserved as historical evidence only. No corrected eclipse contact/event catalogue is claimed by this report. Recompute syzygy and node-distance geometry from the corrected trajectory before updating eclipse counts.

## 6. Reproducibility and next steps

To make this run fully reproducible in the repository:
1. Execute the archived generator in a controlled Python 3.10+ environment with recorded NumPy and SciPy versions.
2. Commit the exact CSV output and calculate its SHA-256 hash.
3. Repeat with half maximum step and compare the fixed-plane crossing epoch and selected state vectors.
4. Archive the run log, package versions, solver evaluations and output hash.
5. Rerun eclipse-event detection from the corrected state.
6. Keep tropical-year and calendar status open until a moving-equinoctial reference model or an explicitly accepted fixed-plane seasonal convention is defined and converged.

## Conclusion

The corrected ten-body Year 1 integration has been numerically executed and shows excellent short-interval conservation behaviour. The fixed-plane solar-longitude crossing is estimated at 396.24784136 local days, but timestep convergence and a physical moving-equinox model remain outstanding. The full CSV is not yet archived. The cosmos remains in first-pass verification, not naming-ready status.
