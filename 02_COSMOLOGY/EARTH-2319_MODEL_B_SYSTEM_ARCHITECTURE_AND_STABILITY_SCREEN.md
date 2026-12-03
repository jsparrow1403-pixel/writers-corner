# EARTH-2319 — MODEL B SYSTEM ARCHITECTURE & STABILITY SCREEN

> [!CAUTION]
> **BASELINE RECONCILIATION REQUIRED — THIS DOCUMENT IS NOT THE CURRENT PROJECT EPHEMERIS.**
>
> This report was assembled before reconciling all later cosmology records in the repository. The project tracker and calibration audit show a more developed working baseline: Earth-2319 at approximately **0.996290 AU**, a calibrated 396-local-day civil year with leap intercalation, and an existing full-system lunar/J2 model whose candidate lunar distance is approximately **376,706 km**. This report's 0.989194-AU orbit, 363-standard-day sidereal assumption, and 336,109-km moon are from a separate earlier simplified baseline. **Do not merge these values into the active model or treat this report's 10,000-year screen as validation of the active leap/J2 system.**
>
> The planetary-only integration below is retained as a diagnostic comparison of Model A and Model B mass scaling under its stated assumptions. Its result is not a substitute for the repository's existing 10,000-year and 100,000-year leap/J2 stability work. The active model must be re-run with the exact registered orbital elements, reference epoch, Moon state vector, J2 convention and calendar calibration. Any conflicts must be reconciled before selecting final values.
>
> The Model B mass register and physical scaling are proposed independently of the orbital baseline. They still require comparison against the project's latest mass register before adoption. All values in this report remain proposals, not canon.

**Department:** 02 — Cosmology  
**Status:** TECHNICAL PROPOSAL — CREATOR REVIEW PENDING  
**Canon status:** NOT APPROVED  
**Working model:** Model B — selective scaling  
**Purpose:** Establish a coherent reference architecture for SUN-1268, eight planets, Earth-2319's moon, satellite systems, rings, belts, dwarf planets and distant small-body populations. Record analytical calculations and the first reproducible numerical screening without overstating stability.

---

## 1. DESIGN RULES

1. Use the real Solar System as the physical reference.
2. Model B is the selected working architecture: Earth-2319 has 80% of Earth's diameter; the other seven planets begin near their real-world counterparts in size and mass.
3. Earth-2319's mass is provisionally 0.64 Earth masses, giving approximately Earth-like surface gravity at 80% Earth radius. This requires a mean density 1.25 times Earth's.
4. The other planets retain reference masses and sizes for the first model.
5. SUN-1268 is provisionally 0.98 solar masses.
6. Preserve the intended 22-hour local day and 396-local-day common year. A 396-day year is 363 standard Earth days. Calendar intercalation is a separate problem; the existing 128-year / 31-leap-day proposal remains the reference, not a 397-day year every year.
7. The Golden Ratio is optional design inspiration only. It does not override gravitational mechanics.
8. All values remain proposals until the creator approves them.

## 2. CORRECTION TO THE EARLIER COMPARISON

The earlier comparison table mixed mass units: some values in 10^24 kg were labelled as Earth masses. This was an error. The corrected Model B masses are listed below in Earth masses and must replace the mislabeled values in any future derivative tables.

## 3. STAR — SUN-1268

| Property | Working value | Status |
|---|---:|---|
| Mass | 0.98 solar masses | Assumption |
| Luminosity | ~0.92 solar luminosities | Approximate main-sequence estimate |
| Radius | ~0.984 solar radii | Approximate main-sequence estimate |
| Effective temperature | ~5,700 K | Approximate derived estimate |
| Classification | Near-solar G-type main-sequence star | Working classification |
| Planetary architecture | Single central star | Working choice |

The mass-luminosity and mass-radius estimates are approximate. A consistent stellar model should be used before final approval. The luminosity estimate gives Earth-2319 approximately 94% of Earth's present solar irradiance at its proposed orbit, before atmospheric and albedo effects.

## 4. PLANETARY PHYSICAL REGISTER

Reference data are based on JPL Solar System Dynamics and NASA's planetary fact sheet. Model B keeps the real-world reference values for the seven non-Earth planets. Earth-2319 is 0.8 Earth diameter and 0.64 Earth mass.

| E-2319 body | Reference | Model B mean/equatorial diameter basis (km) | Mass (Earth masses) | Approx. mass (10^24 kg) | Density (g/cm³) | Surface gravity |
|---|---|---:|---:|---:|---:|---:|
| Planet I | Mercury | 4,879 | 0.05527 | 0.330 | 5.429 | ~3.70 m/s² |
| Planet II | Venus | 12,104 | 0.8150 | 4.867 | 5.243 | ~8.87 m/s² |
| Earth-2319 | Earth × 0.8 diameter | 10,205 | 0.6400 | 3.822 | ~6.89 | ~9.81 m/s² |
| Planet IV | Mars | 6,792 | 0.10745 | 0.642 | 3.934 | ~3.71 m/s² |
| Planet V | Jupiter | 142,984 | 317.83 | 1,898.1 | 1.326 | ~24.79 m/s² |
| Planet VI | Saturn | 120,536 | 95.16 | 568.3 | 0.687 | ~10.44 m/s² |
| Planet VII | Uranus | 51,118 | 14.54 | 86.81 | 1.270 | ~8.87 m/s² |
| Planet VIII | Neptune | 49,528 | 17.15 | 102.41 | 1.638 | ~11.15 m/s² |

Notes:
- Earth-2319's 10,205 km diameter is 80% of Earth's 12,756 km equatorial diameter.
- Earth-2319's mass is 0.64 Earth masses, not 3.821 Earth masses. 3.822 is its approximate mass in 10^24 kg.
- Earth-2319's higher density is a major geophysical constraint. Interior composition, core fraction, heat flow, magnetic field and tectonic activity require a separate consistency study.
- The table's giant-planet gravity values are equatorial reference values and reflect rapid rotation/oblateness.

## 5. ORBITAL REGISTER

The target orbit is derived from Kepler's third law using a 0.98-solar-mass star and a 363-standard-day Earth-2319 orbital period. Planetary masses are included in the two-body period calculation.

Earth-2319 target semi-major axis: **0.989194 AU**.

The other orbital radii preserve the real Solar System's approximate semi-major-axis ratios, scaled so Earth-2319 occupies the target orbit.

| Body | Semi-major axis (AU) | Mean distance from SUN-1268 (million km) | Approx. sidereal period (standard Earth days) | Approx. local days (22 h) |
|---|---:|---:|---:|---:|
| Planet I | 0.382915 | 57.3 | 87.43 | 95.38 |
| Planet II | 0.715516 | 107.0 | 223.31 | 243.61 |
| Earth-2319 | 0.989194 | 148.0 | 363.00 | 396.00 |
| Planet IV | 1.507214 | 225.5 | 682.73 | 744.80 |
| Planet V | 5.146381 | 769.9 | 4,306 | 4,697 |
| Planet VI | 9.451650 | 1,414.0 | 10,720 | 11,695 |
| Planet VII | 19.010726 | 2,844.0 | 30,583 | 33,363 |
| Planet VIII | 29.785027 | 4,456.0 | 59,976 | 65,428 |

These are mean orbital radii, not fixed planet-to-planet distances. Relative distance changes continuously with orbital phase and eccentricity.

Approximate differences between adjacent mean orbital radii:
- Planet I–II: 49.8 million km
- Planet II–Earth-2319: 40.9 million km
- Earth-2319–Planet IV: 77.5 million km
- Planet IV–V: 544.4 million km
- Planet V–VI: 644.1 million km
- Planet VI–VII: 1,430 million km
- Planet VII–VIII: 1,612 million km

The mean orbital-radius difference is not the minimum close-approach distance.

## 6. PLANETARY STABILITY SCREEN

### 6.1 Method

A Newtonian point-mass model was integrated for the star and eight planets. The integration used a kick-drift-kick (leapfrog) scheme in barycentric coordinates, with a 0.0005-year timestep (~0.183 standard Earth day). One illustrative set of initial orbital phases and approximate real-Solar-System eccentricities/inclinations was used for both models.

The run is a screening experiment, not a validated long-term ephemeris. It does not include planetary oblateness, relativistic corrections, moons, rings, asteroids or dwarf planets.

### 6.2 Results

| Diagnostic | Model A | Model B |
|---|---:|---:|
| Integration duration | 10,000 years | 10,000 years |
| Maximum relative energy deviation sampled | ~9.24 × 10^-8 | ~9.18 × 10^-8 |
| Planetary close encounter detected | No | No |
| Bound planetary orbits retained | Yes | Yes |
| Largest sampled eccentricity | ~0.2057 | ~0.2057 |
| Largest semi-major-axis range | Neptune ~0.206 AU | Neptune ~0.401 AU |

Model B displayed larger outer-planet orbital variations than Model A, as expected from its larger planetary masses. No collision or planetary close encounter was detected in this one phase realization over 10,000 years.

A separate 1,000-year timestep-halving check used 0.00025 years (~0.091 standard Earth day). The maximum sampled relative energy deviation fell to approximately 2.30 × 10^-8, about four times smaller than the coarser-step result.

### 6.3 Mutual Hill spacing

Adjacent-planet separations in mutual Hill radii:

| Pair | Model A | Model B |
|---|---:|---:|
| I–II | 78.72 | 62.98 |
| II–Earth-2319 | 32.67 | 28.13 |
| Earth-2319–IV | 49.79 | 45.41 |
| IV–V | 19.89 | 15.91 |
| V–VI | 9.83 | 7.86 |
| VI–VII | 17.42 | 13.93 |
| VII–VIII | 17.32 | 13.86 |

Planet V–VI is the tightest adjacent pair. This resembles the relatively compact Jupiter–Saturn spacing in our Solar System and deserves additional resonance and long-term testing.

### 6.4 Stability conclusion

**Preliminary result: Model B passes this one 10,000-year planetary-only screening. It is not yet certified stable over geological timescales.**

Required follow-up:
- Repeat with multiple randomized initial mean anomalies.
- Use a high-accuracy independent integrator and compare state vectors.
- Run 100,000-year and 1-million-year tests where practical.
- Test timestep convergence and conservation of energy/angular momentum.
- Include major moons and the most massive dwarf/asteroid populations.
- Test close encounters, resonance angles and secular eccentricity cycles.

## 7. EARTH-2319'S PRIMARY MOON — FIRST CONSISTENT CANDIDATE

The old 376,706 km lunar orbit belongs to a previous model and should not be carried forward automatically.

A new candidate is derived from the desired 33-local-day synodic phase cycle:

| Property | Candidate |
|---|---:|
| Earth-2319 mass | 0.640 Earth masses |
| Moon mass | 0.00787 Earth masses |
| Moon mass in kg | ~4.70 × 10^22 kg |
| Moon diameter, if same density as our Moon | ~2,996 km |
| Sidereal orbital period | ~27.923 standard Earth days |
| Synodic phase cycle | 30.25 standard Earth days = 33 local days |
| Semi-major axis | ~336,109 km |
| Earth-2319 Hill radius | ~1.284 million km |
| Approx. prograde stability screen (0.49 Hill) | ~629,000 km |
| Candidate orbit / prograde screen | ~0.534 |

The candidate is comfortably within the approximate prograde satellite stability region. Its orbit is far outside the estimated fluid Roche limit for a rocky moon (~15,800 km). A separate 1,000-year star–eight-planet–Earth-2319-moon integration at a 0.00005-year timestep (~0.0183 standard Earth day) retained the moon; the sampled minimum planet–moon separation was about 327,000 km. This was one simplified orbital-plane realization and does not yet include the moon's full inclination, J2, tides or perturbing satellite systems.

Earth-2319's 22-hour spin gives a synchronous radius of approximately 34,400 km. The moon orbits outside this radius, so tides are expected to transfer angular momentum outward and gradually slow the planet's rotation. The rate depends on the unknown tidal quality factors and interior/ocean properties.

This candidate is a much better internally consistent starting point than retaining the previous lunar distance without recalculation. It is not yet a final approved moon orbit.

## 8. OTHER PLANETARY SATELLITES

Use the Solar System as a structural reference. Do not force every known moon into the new system, and do not decide final moon counts before Hill-sphere, Roche, resonance and tidal checks.

Suggested major-satellite families to investigate:
- Planet IV: two small captured/irregular satellites, Mars-like in scale.
- Planet V: four major regular moons analogous in role to Io, Europa, Ganymede and Callisto, plus inner small moons and irregular captures.
- Planet VI: one major atmosphere-bearing moon candidate, several mid-sized icy moons, inner shepherd moons and a distant irregular population.
- Planet VII: a compact family of medium icy moons.
- Planet VIII: one large captured retrograde moon candidate and smaller inner satellites.

JPL satellite physical parameters and mean elements are reference sources. JPL explicitly warns that mean satellite elements are not sufficient for precision ephemerides; Horizons or a numerical integration is required.

## 9. RINGS

Ring existence and location must be evaluated against:
- Roche limits for the ring-particle density and planet density.
- Planetary oblateness and equatorial gravity field.
- Shepherd moons and resonances.
- Tidal disruption, collisional spreading and ring-particle lifetime.

For a first fluid Roche-limit estimate using 1,000 kg/m³ icy particles, Model B's approximate values are:
- Planet V: ~192,000 km from centre.
- Planet VI: ~130,000 km.
- Planet VII: ~67,500 km.
- Planet VIII: ~71,200 km.
- Earth-2319: ~23,700 km.

These are approximate reference boundaries, not selected ring edges. Ring systems may lie inside or partly near these limits; ring gaps and edges require detailed modelling. Working design: faint rings for Planet V, a prominent ring system for Planet VI, narrow dark rings for Planet VII, faint rings for Planet VIII; no major ring for Earth-2319 unless later justified.

## 10. ASTEROID BELTS, DWARF PLANETS AND COMET RESERVOIRS

### Inner belt
Use an asteroid belt broadly between Planet IV and Planet V. A first scaled reference interval is approximately **2.08–3.26 AU**. It should contain rocky/metallic bodies, resonant gaps, families, Trojans and one Ceres-like dwarf planet candidate.

### Outer icy belt
Use a Kuiper-like region broadly around **29.7–49.5 AU**, with resonant populations and scattered objects. Pluto-like, Haumea-like and Makemake-like dwarf planet candidates may be included.

### Distant scattered population and comet reservoir
A scattered-disc population and an Oort-cloud-like distant reservoir are plausible additions. Their detailed boundaries and population distributions remain open; do not assign a sharp outer edge without a formation model.

Dwarf-planet candidate reference orbital distances, scaled by the same approximate 0.9892 factor:
- Ceres-like: ~2.74 AU
- Pluto-like: ~39.05 AU
- Haumea-like: ~42.66 AU
- Makemake-like: ~45.30 AU
- Eris-like: ~67.05 AU

These are analogy-based starting points, not a stability-tested final catalogue. Dwarf planets should be treated as individual massive bodies in later integrations; a belt's full population is better represented statistically or through selected massive members plus a debris model.

## 11. WIDER STELLAR ENVIRONMENT

Keep SUN-1268 as a single star for the home planetary system. The wider galaxy may contain:
- Single stars of varied spectral types.
- Binary and multiple-star systems, with planets on S-type or P-type orbits where dynamically allowed.
- Open clusters and stellar associations.
- Molecular clouds and star-forming nebulae.
- Supernova remnants and planetary nebulae.
- Interstellar gas and dust.

A mature planetary system does not need to sit inside a visible nebula. Nebulae belong to the wider galactic environment and to particular evolutionary stages.

## 12. CALENDAR AND OBSERVATIONAL CONSEQUENCES

- 22-hour local solar day remains a creator requirement.
- 396 local days = 363 standard Earth days; the proposed orbit was calculated for this period.
- The prior 128-year / 31-leap-day calendar proposal remains the relevant intercalation reference. Do not assume every leap year has 397 days.
- A 33-local-day lunar synodic cycle is the current target and gives the candidate moon orbit above.
- Month boundaries, solar seasons, eclipses, moonrise/set and apparent planetary positions must be regenerated from the final integrated ephemeris.
- Do not use mean orbital-radius gaps as fixed distances in the sky.

## 13. REMAINING COSMOLOGY ACCEPTANCE GATES BEFORE NAMING

The naming phase should begin only after these technical tasks are closed or explicitly accepted as controlled approximations:

1. Freeze one machine-readable mass/radius/orbital-element input register and reference epoch.
2. Run multi-phase 100,000-year and longer planetary integrations; test Model B outer pair and secular resonances.
3. Add the primary moon and major moons of giant planets; test satellite stability and resonance chains.
4. Add ring-particle test populations and shepherd moons.
5. Add the most massive dwarf planets, Ceres-like body and representative Trojans; assess belt architecture.
6. Model tidal evolution, spin evolution, obliquity and Earth-2319's long-term day length.
7. Check Earth-2319's interior-density plausibility, magnetic field, atmosphere retention and climate-energy balance.
8. Rebuild the 396-day civil calendar, 27-sector observation grid, lunar phase and eclipse catalogues from a reproducible final ephemeris.
9. Archive source code, exact input vectors, raw outputs, numerical tolerances and independent validation.
10. Only then freeze the unnamed cosmological atlas and proceed to naming.

## 14. SOURCES

- JPL Solar System Dynamics — Planetary Physical Parameters: https://ssd.jpl.nasa.gov/planets/phys_par.html
- JPL Solar System Dynamics — Planetary Satellite Physical Parameters: https://ssd.jpl.nasa.gov/sats/phys_par/
- JPL Solar System Dynamics — Planetary Satellite Mean Elements (includes a warning that mean elements are not precision ephemerides): https://ssd.jpl.nasa.gov/sats/elem/
- JPL Solar System Dynamics — Orbits & Ephemerides / Horizons: https://ssd.jpl.nasa.gov/orbits.html
- NASA Planetary Fact Sheet: https://nssdc.gsfc.nasa.gov/planetary/factsheet/

**End of technical proposal. No canon changes are made by this document.**
