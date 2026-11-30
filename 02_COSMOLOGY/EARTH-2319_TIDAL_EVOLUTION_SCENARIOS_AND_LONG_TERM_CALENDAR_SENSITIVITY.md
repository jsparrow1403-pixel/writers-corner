# EARTH-2319 — TIDAL EVOLUTION SCENARIOS AND LONG-TERM CALENDAR SENSITIVITY

**Department:** 02 — Cosmology  
**Status:** FIRST-PASS SENSITIVITY MODEL — PROPOSAL  
**Canon status:** NOT APPROVED — creator review pending  
**Baseline:** 100-year full-system J₂ lunar calibration  
**Purpose:** Bound plausible tidal evolution without pretending that the fictional world's unknown ocean basins and interior determine one known tidal dissipation value.

---

## 1. CURRENT BASELINE

The best current short-term lunar baseline is the 100-year full-system J₂ model:
- Earth-2319 mass: 0.88 Earth masses.
- Earth-2319 mean radius: 5,989 km.
- Mean solar day: 22 hours.
- Sidereal rotation period: approximately 21 h 56 min 40.6 s.
- Moon mass: 0.0123 Earth masses.
- Lunar semi-major axis: approximately 376,706.18 km.
- Lunar eccentricity: 0.055 (initial osculating value).
- Mean synodic interval: 30.2499999 Earth-standard days = 32.9999999 local solar days.
- Provisional J₂: 0.00122.
- Planetary spin-axis orientation: provisional, as documented in the J₂ integration report.

The 33-local-day value is a mean near the reference epoch, not a promise that every lunation lasts 33 days or that it remains constant over geological time.

---

## 2. WHY TIDES ARE NOT YET A SINGLE NUMBER

Tidal evolution depends on:
- The planet's Love number (k₂), describing its deformability.
- The effective tidal quality factor (Q), or a more detailed frequency-dependent dissipation model.
- Ocean depth, basin shape, coastlines and resonance.
- Seafloor friction and continental shelves.
- The planet's internal structure and mantle response.
- Lunar eccentricity and inclination.
- The evolving planetary spin and lunar orbit.

Earth-2319's oceans and continents are unlike Earth's. Copying a single terrestrial Q value would be unjustified. This report therefore uses **three phenomenological present-epoch migration scenarios** rather than claiming a known Earth-2319 k₂/Q.

---

## 3. IMPORTANT CORRECTION TO THE EARLIER TIDAL ESTIMATE

The earlier sensitivity note quoted approximately 3.3 cm/year using a simplified rate that did not explicitly include the spin-to-orbit frequency factor. That number should be treated as a chosen illustrative benchmark, not as a result derived from a specified physical k₂/Q.

For a conventional constant-phase-lag style estimate, the leading expression contains the factor (Ω/n − 1), where Ω is planetary spin rate and n is lunar mean motion. The coefficient must be calibrated consistently with that factor. A literal k₂/Q cannot be inferred from the earlier simplified number.

To avoid false precision, the scenarios below are defined directly by their assumed present-epoch lunar recession rates. A full tidal model must later select and document the dissipation law and parameters.

---

## 4. THREE PRESENT-EPOCH SCENARIOS

| Scenario | Assumed current lunar recession | Interpretation |
|---|---:|---|
| Weak | 0.33 mm/year | Low dissipation / weak net transfer |
| Moderate | 3.3 cm/year | Illustrative Earth-like order-of-magnitude benchmark |
| Strong | 13.2 cm/year | Four times the moderate benchmark |

These are deliberately scenario inputs, not measured values or claims about the real planet.

A coupled first-order calculation was made with:
- Circular-orbit angular-momentum scaling as the leading approximation.
- Fixed lunar eccentricity for the short sensitivity comparison.
- Conservation of total planetary-spin plus lunar-orbit angular momentum.
- Planetary moment of inertia approximated as I = 0.33 M R².
- No external torque from the star, no ocean resonance transitions, and no evolution of internal dissipation parameters.

The orbital distance and spin period were updated together in this simplified isolated planet–Moon sensitivity model. It is not a replacement for a full N-body + tides integration.

---

## 5. ESTIMATED CHANGES FROM THE REFERENCE EPOCH

### Lunar semi-major-axis increase

| Elapsed time | Weak | Moderate | Strong |
|---|---:|---:|---:|
| 100 years | 0.33 m | 3.30 m | 13.20 m |
| 10,000 years | 33 m | 330 m | 1.32 km |
| 1 million years | 3.30 km | 32.99 km | 131.84 km |

Rounded values are sensitivity outputs from the stated simplified model. They should not be extrapolated indefinitely: dissipation, eccentricity, ocean response and system geometry evolve.

### Planetary solar-day lengthening from angular-momentum exchange

| Elapsed time | Weak | Moderate | Strong |
|---|---:|---:|---:|
| 100 years | ~0.00019 s | ~0.00185 s | ~0.00741 s |
| 10,000 years | ~0.0185 s | ~0.185 s | ~0.741 s |
| 1 million years | ~1.85 s | ~18.5 s | ~74.0 s |

The model uses an assumed moment-of-inertia factor of 0.33. A different internal structure changes the spin response. The table gives change in the **sidereal rotation period**; the mean solar day also depends on the orbital mean motion and must be recalculated from both.

---

## 6. CALENDAR CONSEQUENCES

At the 100-year and 10,000-year scales, even the strong scenario changes the lunar semi-major axis by only metres to about a kilometre. The present-era 33-local-day synodic calibration is therefore a useful short- and medium-term reference for the fictional world's recorded history.

Over a million years, the strong scenario becomes materially different. The lunar phase cycle, nodal regression, eclipse-year and sector-crossing times would need recalculation.

The civil leap-year rule is a separate issue:
- The 396-day common year and proposed 397-day leap year correct seasonal/calendar drift.
- Lunar tidal evolution changes the Moon's phase timing and cannot be corrected by the solar leap day alone.
- If the culture wants months tied to observed lunar phases, a separate lunisolar intercalation rule will be needed.
- If the culture wants fixed 32/33/34-day civil months, lunar phases should be recorded within those months rather than forced to begin at each month boundary.

---

## 7. WHAT THIS MODEL DOES NOT ESTABLISH

It does not establish:
- Earth-2319's actual k₂, Q or frequency-dependent dissipation.
- The real present-day lunar recession rate.
- A reliable million-year prediction of lunar distance or planetary day length.
- The future eccentricity and inclination evolution.
- The long-term eclipse catalogue.
- A geological-time stable calendar.
- Any supernatural or astrological cause of tides or weather.

A full physical model requires a chosen tidal prescription, explicit parameter values, ocean/solid-body dissipation assumptions, and a numerical integration that evolves both spin and orbit while including the star and other planets.

---

## 8. NEXT NUMERICAL TESTS

1. Choose whether the fictional civilisation's calendar represents a present-era epoch or a long-term averaged state.
2. Define a reference ocean/solid-body tidal scenario only after the continent and ocean basins are more developed.
3. Implement a coupled tidal force and spin-angular-momentum exchange in the N-body integrator.
4. Run weak, moderate and strong scenarios with timestep convergence.
5. Recalculate lunar phase events, nodal/apsidal precession and eclipse seasons for each scenario.
6. Regenerate the unnamed-sector crossing catalogue from the selected reference model.
7. Extend only the selected model to 1,000 and 10,000 years; treat million-year projections as exploratory.

---

## 9. REFERENCES FOR METHOD

- NASA / JPL, *The Earth-Moon System*: https://science.nasa.gov/moon/the-moon-earth-moon-system/
- Daher et al. (2021), *Long-Term Earth-Moon Evolution With High-Level Orbit and Ocean Tide Models*: https://web.stanford.edu/~fringer/publications/daher-etal-jgr-earth-2021.pdf
- *Tides on the Moon: Theory and determination of dissipation* (2015): https://agupubs.onlinelibrary.wiley.com/doi/full/10.1002/2014JE004755
- Murray & Dermott, *Solar System Dynamics* (1999), tidal evolution and secular orbital mechanics.

These sources support the general mechanics and parameter sensitivity; they do not fix Earth-2319's unknown tidal parameters.

---

**End of report.**  
**Status reminder:** Scenario analysis only. Creator review required; no scenario is canon.
