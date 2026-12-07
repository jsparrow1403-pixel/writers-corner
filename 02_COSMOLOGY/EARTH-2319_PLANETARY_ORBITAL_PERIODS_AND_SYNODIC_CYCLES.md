# EARTH-2319 — PLANETARY ORBITAL PERIODS, ASTEROID BELT AND SYNODIC CYCLES

**Department:** 02 — Cosmology  
**Status:** FIRST-PASS CALCULATION — PROPOSAL  
**Canon status:** NOT APPROVED — creator review pending  
**Central star:** SUN-1268  
**System architecture:** Eight major planets orbit SUN-1268; the main asteroid belt lies between the inner and outer planetary groups.  
**Names:** Planet catalogue labels remain temporary. No planet, asteroid family or celestial division is named here.

## 1. CREATOR'S SYSTEM INSTRUCTION

The central star is **SUN-1268**. All eight major planets, including EARTH-2319, revolve around SUN-1268.

The proposed architecture is divided into two planetary groups by the main asteroid belt:
- **Inner planetary group:** Planet I, Planet II, EARTH-2319 and Planet IV.
- **Main asteroid belt:** approximately 2.2–3.4 AU from SUN-1268.
- **Outer planetary group:** Planet V, Planet VI, Planet VII and Planet VIII.

The asteroid belt is a broad region containing many separate objects, not a solid wall or a single orbit. Each asteroid has its own orbit and orbital period.

## 2. CALCULATION METHOD

SUN-1268 currently has a proposed mass of 1.00 solar mass. For a planet orbiting a one-solar-mass star, the two-body form of Kepler's third law is:

`P² = a³`

where P is the orbital period in Earth-standard years and a is the orbital semi-major axis in AU.

The calculation uses 365.256363 Earth-standard days per Julian year. The local-day equivalent is:

`P(local days) = P(Earth days) × 24 / 22`

The semi-major axis is the average orbital scale, not the planet's fixed distance at every point. A planet travels faster near periapsis and slower near apoapsis. NASA's explanation of Kepler's laws describes this elliptical motion and the period–semi-major-axis relationship.

**Scope:** These are first-pass Keplerian two-body periods. They are suitable as a baseline for the system architecture and first estimates of repeating configurations. The final ephemeris must integrate mutual planetary perturbations, actual orbital elements and the time-dependent reference frame.

## 3. ORBITAL PERIODS OF THE EIGHT MAJOR PLANETS

| Order | Body | Semi-major axis | Orbital period (Earth days) | Equivalent 22-hour local days | Approx. EARTH-2319 orbital years |
|---:|---|---:|---:|---:|---:|
| 1 | Planet I | 0.390 AU | 88.959985 | 97.0473 | 0.24492 |
| 2 | Planet II | 0.700 AU | 213.916779 | 233.3638 | 0.58894 |
| 3 | EARTH-2319 | 0.996290 AU | 363.225598 | 396.2461 | 1.00000 |
| 4 | Planet IV | 1.520 AU | 684.483797 | 746.7096 | 1.88448 |
| 5 | Planet V | 5.200 AU | 4,331.145821 | 4,724.8864 | 11.92424 |
| 6 | Planet VI | 9.600 AU | 10,864.372309 | 11,852.0425 | 29.91111 |
| 7 | Planet VII | 19.200 AU | 30,729.085331 | 33,522.6385 | 84.60139 |
| 8 | Planet VIII | 30.100 AU | 60,318.083446 | 65,801.5456 | 166.06396 |

The local-day figures are elapsed orbital time expressed in 22-hour day units. They are not the number of calendar days on each other planet.

### Earth-2319 calibration discrepancy

At the current listed semi-major axis of **0.996290 AU**, the strict one-star Keplerian period is **363.225598 Earth days**, or **396.246107 local 22-hour days**.

The separate 100-year interacting model reports a mean apparent solar-longitude cycle of approximately **363.221992 Earth days**, or **396.242173 local days**.

These are close but not identical (difference about 5.2 Earth-standard minutes per cycle). They are also not exactly the same physical quantity: one is the two-body Keplerian sidereal orbit period; the other is a measured mean apparent solar-longitude cycle from the integrated model. The repository must retain this distinction. Before final ephemerides are locked, the orbital-element fit and the definition of the calendar's tropical/apparent year must be reconciled.

**Calendar distinction:** the common civil year remains 396 local days; the proposed leap year has 397. The mean astronomical year is approximately 396.242 local days. The fractional remainder is why a leap correction is needed. The orbit does not physically stop at the end of civil day 396.

## 4. THE MAIN ASTEROID BELT

**Current proposed radial range:** 2.2–3.4 AU from SUN-1268.

This region lies outside Planet IV's 1.52 AU orbit and inside Planet V's 5.20 AU orbit. It therefore divides the eight major planets into four inner and four outer planets.

| Belt boundary | Semi-major axis | Approx. orbital period | Equivalent 22-hour local days |
|---|---:|---:|---:|
| Inner edge | 2.2 AU | 1,191.878 Earth days | 1,300.23 |
| Outer edge | 3.4 AU | 2,289.898 Earth days | 2,498.07 |

There is no single asteroid-belt orbital period. Objects nearer the inner edge complete an orbit sooner; objects nearer the outer edge take longer. Individual resonances, eccentricities and inclinations create gaps and concentrations in the belt.

The belt is a broad population of rocky and metallic bodies, including smaller asteroids, rubble-pile objects, collision fragments and possible larger differentiated bodies. It is not a solid wall. Most of its volume is empty space.

## 5. SYNODIC PERIODS RELATIVE TO EARTH-2319

A synodic period is the time required for two orbiting bodies to repeat the same relative orbital configuration in a simplified mean-motion model. For two planets with orbital periods P1 and P2:

`1 / S = |1 / P1 − 1 / P2|`

The following values use the Keplerian periods in Section 3. They estimate how often each planet repeats a same-longitude relationship relative to EARTH-2319.

| Planet | Approx. Earth-standard days between repeating relative configurations | Equivalent 22-hour local days |
|---|---:|---:|
| Planet I | 117.8148 | 128.5252 |
| Planet II | 520.3983 | 567.7072 |
| Planet IV | 773.9010 | 844.2556 |
| Planet V | 396.4755 | 432.5187 |
| Planet VI | 375.7893 | 409.9519 |
| Planet VII | 367.5704 | 400.9859 |
| Planet VIII | 365.4261 | 398.6467 |

For inner planets, the repeating relative configuration includes successive conjunction cycles. For outer planets, it includes successive opposition/conjunction cycles. Exact event times must come from the geocentric ephemeris, not this mean-period shortcut.

### Pairwise synodic periods — all eight planets

These are approximate mean intervals in Earth-standard days.

| Pair | Synodic interval | Pair | Synodic interval |
|---|---:|---|---:|
| I – II | 152.293 | I – Earth-2319 | 117.815 |
| I – IV | 102.249 | I – V | 90.826 |
| I – VI | 89.694 | I – VII | 89.218 |
| I – VIII | 89.091 | II – Earth-2319 | 520.398 |
| II – IV | 311.162 | II – V | 225.031 |
| II – VI | 218.213 | II – VII | 215.416 |
| II – VIII | 214.678 | Earth-2319 – IV | 773.901 |
| Earth-2319 – V | 396.476 | Earth-2319 – VI | 375.789 |
| Earth-2319 – VII | 367.570 | Earth-2319 – VIII | 365.426 |
| IV – V | 812.962 | IV – VI | 730.508 |
| IV – VII | 700.078 | IV – VIII | 692.340 |
| V – VI | 7,202.441 | V – VII | 5,041.763 |
| V – VIII | 4,666.203 | VI – VII | 16,806.295 |
| VI – VIII | 13,251.141 | VII – VIII | 62,642.186 |

These are not guarantees of exact three-dimensional alignments. They are mean relative-longitude recurrence intervals under a simplified two-body model.

## 6. WHAT COUNTS AS A PLANETARY ALIGNMENT?

The phrase “planets in one straight line” can describe different geometries:
1. **Same-side heliocentric alignment:** planets lie in a similar direction from SUN-1268.
2. **Opposition across the star:** planets occupy approximately opposite directions as seen from the star.
3. **Geocentric conjunction:** two or more planets appear close together in EARTH-2319's sky.
4. **Ecliptic-longitude alignment:** planets have similar longitude values but may be at different ecliptic latitudes.
5. **True three-dimensional near-collinearity:** the star and selected planets fall close to one physical line in 3D space.

Pairwise synodic periods can estimate repeating two-body configurations. They cannot by themselves establish a rare all-planet straight-line event. That requires full position vectors at a common time, a stated angular/distance tolerance and a defined observer or reference origin.

A future alignment search should report which bodies are included, whether the alignment is heliocentric or geocentric, maximum angular separation from the best-fit line or plane, ecliptic latitude offsets, time of closest approach, recurrence intervals over a long integration and sensitivity to the chosen tolerance. No “once in X years” claim should be made until this search has been run.

## 7. VISIBILITY FROM EARTH-2319

Orbital period alone cannot tell us when a planet is visible. For each observation date, the visibility calculation needs:
- Geocentric apparent position and angular separation from SUN-1268 (elongation).
- Planet–EARTH-2319 distance.
- Planet–star distance and illuminated phase.
- Apparent magnitude / brightness model.
- Ecliptic latitude and observer latitude.
- Local horizon, season, atmospheric extinction and twilight.
- Whether the planet is in conjunction, opposition, greatest elongation or another useful viewing geometry.

The visibility calendar should distinguish morning visibility, evening visibility, opposition, conjunction and greatest elongation. Inner planets never stray far from their star; outer planets can be especially well placed near opposition.

The first visibility calendar should be calculated for a defined reference location on EARTH-2319, then extended to regional variants for different latitudes.

## 8. CONSEQUENCES FOR THE 27-DIVISION CELESTIAL GRID

The 27 equal divisions remain fixed angular sectors in the chosen sidereal reference frame. Planetary motion does not move the divisions themselves.

What changes continuously is the location of each body within the grid:
- The star's apparent annual path moves through the sectors.
- The Moon crosses sectors rapidly.
- Inner planets cross and may revisit sectors during retrograde loops.
- Outer planets move more slowly and can remain within one sector for extended periods.
- Conjunctions, oppositions and multi-planet configurations can occur within or across sectors.

Planetary orbital periods and ephemerides are essential to the eventual celestial calendar, observational traditions and any proposed special 28th event. The grid is the coordinate framework; planetary positions provide the time-varying sky events recorded against it.

## 9. NEXT CALCULATION STAGES

1. Reconcile EARTH-2319's Keplerian semi-major axis with the 100-year integrated apparent-year calibration.
2. Fit consistent osculating orbital elements for all eight planets at one shared epoch.
3. Run a full-system N-body integration and measure each planet's actual sidereal and anomalistic periods.
4. Calculate all pairwise conjunction/opposition events over a long interval.
5. Search for multi-planet longitude alignments and true 3D near-collinear events under explicit tolerances.
6. Generate EARTH-2319 sky visibility calendars for each planet.
7. Overlay all positions on the unnamed 27-sector grid.
8. Test whether any rare alignment could provide a measurable trigger for the proposed special 28th occurrence.

## 10. SOURCES AND METHOD REFERENCES

- NASA Science, “Orbits and Kepler's Laws”: https://science.nasa.gov/solar-system/orbits-and-keplers-laws/
- NASA NTRS, “Introduction to Orbital Flight Engineering Charts,” Kepler's third-law derivation and worked examples: https://ntrs.nasa.gov/api/citations/20205004141/downloads/Introduction%20to%20Orbitalaft%20Engineers%20CHARTS%20REV%20A.pdf
- OpenStax Astronomy, “The Laws of Planetary Motion”: https://openstax.org/books/astronomy/pages/3-1-the-laws-of-planetary-motion

These sources support the underlying physics. All Earth-2319 values remain proposed model calculations, not observations or approved canon.

**Creator authority:** SUN-1268 is the designated central star. The orbital architecture and all numerical values remain proposals until reviewed and approved by the creator.


## 11. MASS-CORRECTED PERIOD REVIEW — LATEST REFERENCE

The first version of this report used the massless-planet approximation (P^2=a^3). The planetary masses in the current planetary register are not all negligible, especially Planet V (220 Earth masses). A mass-corrected isolated two-body recalculation is now recorded in [EARTH-2319_ORBITAL_PERIOD_RECONCILIATION_AND_VISIBILITY_GEOMETRY.md](EARTH-2319_ORBITAL_PERIOD_RECONCILIATION_AND_VISIBILITY_GEOMETRY.md). **Use that newer report as the current period reference.** The tables above are retained as the original first-pass values for audit history; they are superseded for current numerical work.


## 12. MODEL B MASS-CORRECTED PERIOD TABLE — CURRENT ANALYTIC REFERENCE

**Audit date:** 2026-12-03  
**Status:** Analytic two-body periods only; full-system numerical calibration remains open.

The previous mass-corrected review used an inconsistent time conversion. The values below consistently use the solar gravitational parameter and the AU to define the Gaussian dynamical year, approximately 365.256898359 standard days. For each isolated star–planet pair:

`P = 365.256898359 × sqrt[a³ / (Mstar + mplanet)]`

where masses are in solar masses and (a) is in AU. One Earth mass is taken as 3.0034896149 × 10⁻⁶ solar masses.

| Body | a (AU) | Mass (Earth masses) | Period (standard days) | Equivalent 22-hour local days |
|---|---:|---:|---:|---:|
| Planet I | 0.39000 | 0.055274 | 88.960108 | 97.047391 |
| Planet II | 0.70000 | 0.814999 | 213.916831 | 233.363815 |
| Earth-2319 | 0.996290 | 0.640000 | 363.225781 | 396.246307 |
| Planet IV | 1.52000 | 0.107447 | 684.484690 | 746.710571 |
| Planet V | 5.20000 | 317.828361 | 4,329.086402 | 4,722.639711 |
| Planet VI | 9.60000 | 95.160888 | 10,862.835964 | 11,850.366506 |
| Planet VII | 19.20000 | 14.535738 | 30,728.459607 | 33,521.955935 |
| Planet VIII | 30.10000 | 17.147737 | 60,316.618629 | 65,799.947595 |

These are isolated two-body periods. They are not measured periods of the fully interacting nine-body system.

### Corrected adjacent synodic periods

| Adjacent pair | Synodic period (standard days) | Equivalent 22-hour local days |
|---|---:|---:|
| Planet I–Planet II | 152.293242 | 166.138082 |
| Planet II–Earth-2319 | 520.398192 | 567.707118 |
| Earth-2319–Planet IV | 773.900674 | 844.255280 |
| Planet IV–Planet V | 813.036265 | 886.948653 |
| Planet V–Planet VI | 7,197.422400 | 7,851.733528 |
| Planet VI–Planet VII | 16,802.805798 | 18,330.333598 |
| Planet VII–Planet VIII | 62,641.165940 | 68,335.817390 |

### Earth-2319 calendar comparison — active Model B proposal

- Common year: 396 local solar days.
- Proposed leap rule: 63 intercalary days per 256 years.
- Mean civil year: 396.24609375 local days.
- Active isolated two-body period: 363.225781 standard days = 396.246307 local days.
- Difference: approximately 16.85 seconds per year, or about 72 minutes over 256 years.

This is an approximate civil-calendar fit to the current two-body period. The final seasonal calendar must track the tropical year, including the selected equinox/precession model. The former 31/128 leap rule is superseded. The old 100-year apparent-solar-longitude result is not accepted for Model B because its underlying mass configuration was not reproducibly archived and it conflicts with the current model's calibration provenance.


**Use this Section 12 table instead of the earlier tables for the current Model B analytic baseline.** Older tables remain for provenance only.
