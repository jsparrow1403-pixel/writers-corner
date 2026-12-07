# EARTH-2319 — EARTH–MOON BARYCENTRE INITIAL-STATE AUDIT

**Date:** 2026-12-07  
**Model:** B — selective Solar System mirror  
**Status:** Source-level defect identified and corrected; numerical rerun still required.

## Finding

A source review of `MODEL_B_NUMERICAL_EPHEMERIS_GENERATOR.py` found that the Moon was initially placed at the parent planet's position plus the relative Moon vector, while the planet itself was left at the pre-Moon state. This made the pre-existing Earth-analogue state act as the planet's position rather than the Earth–Moon pair barycentre.

For a satellite with non-negligible mass, the planet and Moon must be placed on opposite sides of their common barycentre. The previous construction displaced the pair centre of mass by:

`delta_r = m_moon / (m_planet + m_moon) * r_relative`

and similarly for velocity. This is a small but avoidable initial-condition inconsistency.

## Correction committed

The generator now preserves the original Earth-analogue state as the Earth–Moon pair barycentre:
- Planet position = pair barycentre − [Moon mass / total pair mass] × relative vector.
- Moon position = pair barycentre + [planet mass / total pair mass] × relative vector.
- The same mass-weighted split is applied to velocities.

This leaves the intended relative orbital vector unchanged while placing both bodies consistently around their common centre of mass. The final whole-system barycentric recentering remains in place.

## Commit

`0c745b218bd0659d2a850715b5ded51936697088` — Correct Earth-Moon barycentric initial-state construction.

## Consequences for prior numerical products

Any previous ephemeris, eclipse minima or ten-body integration that used the old generator initial-state construction must be treated as **pre-correction** and regenerated before being called current Model B output. The correction is small in scale but affects the Moon's initial absolute state and therefore the reproducibility chain.

## Required rerun and acceptance

1. Run the corrected generator and produce the 398-record CSV.
2. Verify the Earth–Moon pair barycentre at epoch matches the original Earth-analogue heliocentric state before whole-system recentering.
3. Verify total system barycentre position and velocity are numerically near zero after recentering.
4. Check that the initial relative Earth–Moon position and velocity reproduce the specified osculating elements.
5. Rerun Year 1 eclipse event detection from the corrected initial state.
6. Rerun the short lunar integration screen and compare with the pre-correction output.
7. Update hashes, solver metadata and acceptance report only after the outputs actually exist.

## Calendar terminology clarification

The current generator's fixed inertial ecliptic frame and two-body reference endpoint do not by themselves define a precision tropical year. A seasonal-year estimate requires an explicitly defined moving equinox/spin-axis model and a reproducible solar-longitude crossing algorithm. Until axial precession and the reference frame's time evolution are modelled, describe the result as a **fixed-reference-plane solar-longitude cycle estimate**, not a fully physical tropical year.

## Conclusion

The code-level barycentric placement has been corrected. This is a source correction, not a completed numerical validation. Regenerate all affected ephemeris and eclipse products before promoting their values to the active reference.
