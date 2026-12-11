# EARTH-2319 — ACTIVE MODEL B PLANETARY N-BODY SCREEN (STAR + EIGHT PLANETS)

**Date:** 11 December 2026  
**Status:** FIRST ACTIVE-MODEL-B NUMERICAL SCREEN COMPLETE  
**Model:** SUN-1268 + eight major planets; Newtonian point-mass gravity  
**Earth-2319 mass:** 0.640000 Earth masses  
**Integrator:** Fixed-step velocity-Verlet (leapfrog)  
**Purpose:** Test the inherited common-epoch planetary elements using the selected Model B masses, rather than borrowing older 0.88-Earth-mass reports.

## 1. Scope and exclusions

Included:
- SUN-1268 at 1.000 solar mass.
- All eight planets at the masses in the active Model B planetary data register.
- Mutual Newtonian gravitational forces among the star and eight planets.
- The common reference epoch and orbital elements from `EARTH-2319_ORBITAL_ELEMENTS_AND_EPOCH_REGISTER.md`.
- Barycentric initial state conversion.

Not included:
- Any of the 106 moons.
- Dwarf planets YAMA, RAHU and KETU.
- Asteroid belt, Trojans, Centaurs or comets.
- Planetary J₂, stellar oblateness, general relativity, tides, spin-axis precession or non-gravitational forces.

This is a planetary-only screen. It cannot certify moon systems, dwarf-planet resonances, comet paths, ring dynamics or geological-time stability.

## 2. Numerical setup

- Gravitational constant in AU³ / solar-mass / day² units: 2.9591220828559093 × 10⁻⁴.
- Integrator: velocity-Verlet / leapfrog.
- Main timestep: 0.25 standard Earth day.
- Duration: 1,000 Julian years = 365,250 standard days.
- Steps: 1,461,000.
- Orbital-element output cadence: approximately one standard year.
- A separate 100-year run was repeated at 0.125-day timestep for a step-size comparison.
- Energy diagnostic: Newtonian kinetic plus pairwise gravitational potential energy.

The model starts from the existing osculating elements. Those elements are design choices, not observationally fitted real-world values.

## 3. Energy behaviour and numerical comparison

| Run | Duration | Timestep | Steps | Relative total-energy change |
|---|---:|---:|---:|---:|
| Coarse comparison | 100 yr | 0.25 day | 146,100 | +5.03 × 10⁻⁹ |
| Fine comparison | 100 yr | 0.125 day | 292,200 | +1.33 × 10⁻⁹ |
| Main screen | 1,000 yr | 0.25 day | 1,461,000 | −3.74 × 10⁻⁹ |

The 100-year coarse/fine runs produced very closely matching orbital-element envelopes. The 1,000-year run retained bounded sampled semi-major axes and eccentricities. The energy diagnostic is small and consistent with a useful first-pass numerical screen.

This does not replace a higher-order independent integrator comparison or a longer sensitivity ensemble.

## 4. Sampled orbital-element envelopes — 1,000-year run

Semi-major axis is in AU. Eccentricity is dimensionless.

| Planet | a minimum | a maximum | e minimum | e maximum |
|---|---:|---:|---:|---:|
| BUDH-2311 | 0.389999 | 0.390004 | 0.019774 | 0.020152 |
| SHUKRA-9058 | 0.699991 | 0.700009 | 0.024976 | 0.025312 |
| EARTH-2319 | 0.996276 | 0.996325 | 0.016096 | 0.016766 |
| MANGAL-7682 | 1.519851 | 1.520101 | 0.034550 | 0.035103 |
| BRIHASPATI-1432 | 5.199311 | 5.203045 | 0.042987 | 0.045589 |
| SHANI-7714 | 9.535748 | 9.614528 | 0.031184 | 0.043742 |
| ARUN-1332 | 19.087540 | 19.303674 | 0.042686 | 0.055885 |
| VARUN-3324 | 30.093464 | 30.486653 | 0.037092 | 0.052262 |

No planetary collision, ejection or close-encounter event was detected in this 1,000-year planetary-only screen. The osculating semi-major axes remained near their initial orbital scales and sampled eccentricities remained bounded.

## 5. Interpretation

The inherited eight-planet architecture is numerically well-behaved over this 1,000-year first-pass test when the active 0.64-Earth-mass Model B is used.

The most dynamically sensitive adjacent giant-planet pair remains BRIHASPATI-1432 / SHANI-7714 by mutual-Hill spacing. The pair is near a 5:2 period commensurability, but the archived 100,000-year angle analysis did not demonstrate stable resonant libration. The ARUN / VARUN pair is near 2:1, but its tested angles circulated in the older screen. Those resonance results came from a different 0.88-Earth-mass Earth branch and should be revisited only if precision resonance classification becomes important.

## 6. What this result does and does not establish

**Supports:**
- The eight-planet Model B initial configuration is a coherent first-pass dynamical architecture.
- Planetary osculating elements remain bounded over 1,000 years in this point-mass model.
- The numerical energy behaviour is small, and the 100-year timestep comparison is close.

**Does not establish:**
- Stability over 10,000, 100,000, million or billion years.
- Stability with all moons, dwarf planets, asteroids and comets included.
- Resonance capture or long-term resonance protection.
- Tropical-year / equinox-return calibration for the 396/397-day calendar.
- Moon orbital stability, ring stability, tides or geological-time forcing.

## 7. Required next tests if ever needed

1. Integrate the 106-moon architecture after masses, sizes, parent J₂ values and spin poles are assigned.
2. Add YAMA-6821 and explicitly test its Pluto-like 3:2 resonant angle with VARUN-3324.
3. Test RAHU-3553's near-2:1 relationship with VARUN-3324; do not call it resonant without libration.
4. Test KETU-4958's detached orbit and secular perturbations.
5. Perform active-Model-B multi-year equinox-return calibration separately from the sidereal Keplerian period.
6. Add tides and spin-axis evolution only when the physical interior and ocean assumptions justify them.

**Conclusion:** First active-Model-B planetary-only N-body screen passes for 1,000 years. This is a bounded short/medium-term screen, not a full-system or geological-time stability certificate.

**End of report.**
