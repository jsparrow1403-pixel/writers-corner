# EARTH-2319 — ORBITAL STABILITY AND TIDAL MECHANICS AUDIT

**Department:** 02 — Cosmology  
**Status:** HISTORICAL FIRST-PASS AUDIT — REVALIDATION REQUIRED AFTER LEAP-YEAR ORBIT REVISION  
**Canon status:** PROPOSAL — Creator review pending  
**Scope:** First-pass mathematical consistency check of the eight-planet architecture, major satellite orbits and the 33-day lunar calendar.

> This audit uses analytical approximations. It is not a full N-body integration and does not prove billion-year stability. All parameters remain proposals. Where the existing design is inconsistent, the correction is identified rather than hidden.

---

## 1. EXECUTIVE RESULT

The broad eight-planet architecture is mathematically plausible as a starting design:
- The orbital periods are consistent with the listed semi-major axes to rounding precision under a one-solar-mass star.
- Adjacent planets are separated by many mutual Hill radii in the low-eccentricity, nearly coplanar starting model.
- All currently listed major moons are well inside the approximate outer prograde-stability boundary of their parent planet.
- The 33-local-day lunar phase cycle can be made consistent with a 396-local-day year, but the lunar orbital distance needs a small correction.
- The satellite catalogue's earlier orbital periods for several moons were not calculated from the stated parent masses and distances. They have now been replaced with first-pass Keplerian estimates.

This is a **green light for further modelling**, not a final stability certification.

---

## 2. PLANETARY ORBIT CHECK

For a planet orbiting a star, the Newtonian form of Kepler's third law is:

\[
P^2 = \frac{4\pi^2 a^3}{G(M_\star + M_p)}
\]

For this system, the planet masses are small relative to the one-solar-mass star, so the familiar approximation \(P^2=a^3\) is adequate when P is in Earth years and a in AU.

| Planet | Semi-major axis | Listed period | Audit result |
|---|---:|---:|---|
| I | 0.39 AU | 88.96 Earth days | Consistent |
| II | 0.70 AU | 213.92 Earth days | Consistent |
| Earth-2319 | 0.99588 AU | 363.00 Earth days | Consistent |
| IV | 1.52 AU | 684.48 Earth days | Consistent |
| V | 5.20 AU | 4,331.15 Earth days | Consistent |
| VI | 9.60 AU | 10,864.37 Earth days | Consistent |
| VII | 19.20 AU | 30,729.09 Earth days | Consistent |
| VIII | 30.10 AU | 60,318.08 Earth days | Consistent |

The semi-major axis is the average orbital scale, not a constant planet-star distance. Each planet moves faster near periapsis and slower near apoapsis.

---

## 3. PLANET-TO-PLANET SPACING

A useful first-pass spacing diagnostic is the mutual Hill radius:

\[
R_{H,m}=\frac{a_1+a_2}{2}
\left(\frac{m_1+m_2}{3M_\star}\right)^{1/3}
\]

The separation is then expressed as the gap between the planets' semi-major axes divided by this mutual Hill radius.

| Adjacent pair | Separation in mutual Hill radii |
|---|---:|
| I – II | 63.9 |
| II – Earth-2319 | 30.3 |
| Earth-2319 – IV | 40.8 |
| IV – V | 18.1 |
| V – VI | 8.8 |
| VI – VII | 14.4 |
| VII – VIII | 13.9 |

For two planets on initially circular, coplanar orbits, a separation greater than roughly 3.46 mutual Hill radii is a commonly used sufficient condition for Hill stability in the idealised two-planet problem.

Every adjacent pair in the proposed architecture exceeds that basic threshold. The closest pair is V–VI at about 8.8 mutual Hill radii.

**Interpretation:** The planets are not obviously packed too tightly. However, the simple two-planet criterion does not prove the stability of the full eight-planet system over billions of years. Eccentricities, inclinations, resonances, secular interactions and the system's formation history matter.

---

## 4. PLANETARY HILL SPHERES AND MAJOR MOONS

A planet's Hill radius is an approximate measure of the region in which its gravity can dominate over the star's tidal influence:

\[
R_H=a_p\left(\frac{M_p}{3M_\star}\right)^{1/3}
\]

For a prograde satellite, a rough outer stability guide is around 0.5 of the planet's Hill radius. The actual boundary depends on eccentricity, inclination, the star-planet mass ratio and perturbations.

| Parent | Hill radius (approx.) | Approx. 0.49 Hill radius |
|---|---:|---:|
| Planet I | 221,960 km | 108,761 km |
| Planet II | 907,457 km | 444,654 km |
| Earth-2319 | 1,428,208 km | 699,822 km |
| Planet IV | 1,284,373 km | 629,343 km |
| Planet V | 46,978,700 km | 23,019,563 km |
| Planet VI | 63,168,559 km | 30,952,594 km |
| Planet VII | 70,863,360 km | 34,723,047 km |
| Planet VIII | 115,826,046 km | 56,754,762 km |

The listed major moons lie well inside these approximate outer limits. Earth-2319's Moon, at a calibrated semi-major axis of about 376,697 km, lies at roughly 0.264 of the planet's Hill radius. The earlier 374,295 km value was the isolated two-body estimate and is superseded by the star–Earth-2319–Moon calibration.

This is encouraging, but it does not test collisions or resonances among moons.

---

## 5. ROCHE-LIMIT SCREENING

The Roche limit is an approximate inner boundary inside which tidal forces can disrupt a satellite whose self-gravity is not strong enough to hold it together.

For a fluid satellite, one common approximation is:

\[
d_R \approx 2.44R_p\left(\frac{\rho_p}{\rho_s}\right)^{1/3}
\]

The exact limit depends on the planet and satellite densities, internal structure, strength and spin. The current moon catalogue does not yet specify densities for every satellite, so a definitive Roche-limit calculation is not possible.

A simple distance-to-parent-radius screening shows:
- Planet IV's innermost moon is at about 3.36 parent radii.
- Planet VI's innermost major moon is at about 4.68 parent radii.
- Planet V's innermost major moon is at about 6.10 parent radii.
- The other listed major moons are farther out in parent-radius units.

These do not immediately look like impossible placements, but Planet IV-a and the innermost moons of the giant planets should be revisited once satellite densities and ring edges are assigned.

---

## 6. EARTH-2319'S MOON — CALENDAR MATCH

The proposed calendar has:
- 22 hours per local solar day.
- 33 local days per month.
- 12 months per year.
- 396 local solar days per year.

Therefore:

\[
396\times22=8,712\text{ hours}=363\text{ Earth days}
\]

A 33-local-day lunar phase cycle is 726 hours, or 30.25 Earth-standard days.

Because Earth-2319 itself moves around its star, the Moon's sidereal orbital period must be shorter than its phase-to-phase synodic period:

\[
\frac{1}{P_{sid}}=\frac{1}{P_{syn}}+\frac{1}{P_{year}}
\]

Using 30.25 Earth days for the synodic month and 363 Earth days for the year gives a sidereal month of approximately **27.923 Earth days**.

For a Moon mass of 0.0123 Earth masses and an Earth-2319 mass of 0.88 Earth masses, the isolated two-body distance is approximately 374,295 km. A later star–Earth-2319–Moon integration recalibrated the semi-major axis to approximately **376,697 km** to match the 33-local-day mean synodic target; see the dedicated lunar perturbation report.

### Corrected working lunar values

| Property | Working value |
|---|---:|
| Calendar / synodic month | 33 local days |
| Synodic period in Earth hours | 726 hours |
| Synodic period in Earth days | 30.25 days |
| Sidereal orbital period | 27.923 Earth days |
| Calibrated semi-major axis | 376,697 km |
| Eccentricity | 0.055 (provisional) |
| Approximate periapsis | 353,709 km |
| Approximate apoapsis | 394,881 km |

The lunar distance was corrected in the planetary data and orbital mechanics documents, and the satellite periods were recalculated in the satellite catalogue.

**Calendar caveat:** A real Moon's orbit evolves due to tides and gravitational perturbations. An exact 33-day phase cycle will not remain mathematically exact over geological time without a specified tidal history or periodic calendar corrections. It is a workable present-day design target; the ancient calendar and long-term lunar evolution remain to be developed.

---

## 7. RECALCULATED SATELLITE PERIODS

The periods in the satellite catalogue are now calculated from the listed orbital distances and proposed parent-planet masses using the two-body approximation:

\[
P=2\pi\sqrt{\frac{a^3}{G(M_p+M_s)}}
\]

Because satellite masses are not yet specified, the first-pass estimates use the parent-planet mass as the dominant term.

The revised periods are recorded directly in **EARTH-2319_SATELLITES_RINGS_AND_DWARF_PLANETS.md**. They are rounded estimates, not final ephemerides.

---

## 8. TIDAL MECHANICS AND ROTATION

Tides arise because gravity is slightly stronger on the near side of an extended body than on its far side. Tidal forces can:
- Raise ocean and solid-body tides.
- Transfer rotational energy and angular momentum.
- Change a moon's orbit over long timescales.
- Slow a planet's rotation.
- Heat a moon internally when orbital eccentricity and gravitational interactions sustain flexing.
- Help synchronise a moon's rotation with its orbital period.

### Earth-2319 and its Moon
A large Moon at the proposed distance can produce meaningful tides. The exact ocean tide heights cannot be inferred from Moon mass and distance alone; they also depend on ocean depth, basin shape, coastlines, seafloor topography, rotation and resonance.

The planet's 22-hour rotation and the Moon's orbital period imply tidal evolution. The direction and rate of orbital migration depend on the relative spin and orbital angular velocities and on the dissipation properties of the planet and Moon.

### Other moons
The proposed active moon V-d around Planet V could receive tidal heating if its orbit is maintained with sufficient eccentricity, potentially through resonant interactions with neighbouring moons. That activity remains a candidate, not an established fact.

---

## 9. ROTATION AND YEAR CONSISTENCY

The 22-hour value is treated as the **solar day**. For prograde rotation, the sidereal rotation period is slightly shorter because the planet advances along its orbit while rotating.

With a 22-hour solar day and a 363-Earth-day orbital period, the sidereal rotation is approximately **21 hours, 56 minutes, 40 seconds**.

This is consistent with the 396-day calendar when a local day is defined as the solar day.

The 23.5° axial tilt is a design choice that supports familiar hemispheric seasonal contrasts. It does not, by itself, establish the climate of every continent or guarantee that the five named seasons have equal lengths.

---

## 10. WHAT IS STILL NOT PROVEN

The following require a future numerical or physical model:
1. Full N-body integration of all eight planets over millions to billions of years.
2. Satellite-system integrations including moon masses, eccentricities and inclinations.
3. Resonance checks among the moons of Planets V and VI.
4. Tidal dissipation and lunar orbital evolution over the planet's geological history.
5. Axial-tilt stability and possible effects of the Moon and other planets.
6. Ring particle dynamics and the locations of Roche zones and shepherd moons.
7. Climate response to stellar flux, axial tilt, day length, oceans and atmospheric circulation.
8. Exact planetary ephemerides and the future navigation almanac.

No claim of permanent stability should be made until these checks are completed.

---

## 11. REFERENCES

- NASA — Orbits and Kepler's Laws: https://science.nasa.gov/solar-system/orbits-and-keplers-laws/
- NASA — Gravity and Mechanics: https://science.nasa.gov/learn/basics-of-space-flight/chapter3-3/
- OpenStax Astronomy — Laws of Planetary Motion: https://openstax.org/books/astronomy/pages/3-1-the-laws-of-planetary-motion
- Gravitational influence / Hill sphere and satellite stability discussion, Monthly Notices of the Royal Astronomical Society: https://academic.oup.com/mnras/article/527/3/4371/7424981
- Satellite Roche and Hill limits, Monthly Notices of the Royal Astronomical Society: https://academic.oup.com/mnras/article/530/4/3606/7656418

These references support the real physical principles. They do not validate the fictional parameter choices.

---

**End of document.**  
**Status reminder:** This is a first-pass technical audit, not a full dynamical simulation. All parameters remain proposals pending creator review.


## 10. STATUS AFTER THE 100-YEAR LEAP-MODEL RECALIBRATION

This audit's planetary spacing, Hill-radius, Roche and satellite screens were calculated for the earlier 0.995889-AU / 363-day Earth-2319 orbit and the earlier 376,681 km lunar calibration. The revised leap-model orbit is 0.996290 AU, and the Moon has been recalibrated near 376,706 km in a 100-year full-system point-mass integration.

The small change in Earth-2319's semi-major axis does not suggest a dramatic change to the first-pass mutual Hill-spacing picture, but this document is now a historical screening report. The previous 10,000-year lunar stability result and earlier planetary N-body tests do not automatically validate the revised initial conditions. They must be repeated using the new orbital elements and lunar state before any long-term stability claim is made.

Current numerical results are recorded in [EARTH-2319_LUNAR_NBODY_RECALIBRATION_100_YEAR_REPORT.md](EARTH-2319_LUNAR_NBODY_RECALIBRATION_100_YEAR_REPORT.md). Required next work: repeat the planetary and lunar integrations with timestep convergence, then add oblateness and tidal evolution. The present 100-year point-mass run is not a billion-year stability proof.
