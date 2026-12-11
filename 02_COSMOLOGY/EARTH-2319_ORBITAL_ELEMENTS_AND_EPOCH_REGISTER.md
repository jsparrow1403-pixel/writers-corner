# EARTH-2319 — ORBITAL ELEMENTS AND REFERENCE EPOCH REGISTER

**Department:** 02 — Cosmology  
**Status:** PROPOSAL — First-pass orbital configuration  
**Canon status:** NOT APPROVED — Creator review pending  
**Purpose:** Supply the missing orbital orientation and epoch data needed to calculate the apparent planetary sky from Earth-2319 and place bodies on the unnamed 27-sector grid.

> This is a deliberately explicit starting configuration. Orbital periods and semi-major axes come from the current planetary-system proposal, including the revised leap-year calibration. Eccentricities, inclinations, angular orientations and starting phases below are design choices for a first-pass model, not values discovered by calculation. They must be tested with numerical integration before any claim of long-term stability.

---

## 1. REFERENCE EPOCH

### Proposed epoch

**Calendar Year 1, Day 1, local sunrise / civil-day boundary:** the northern vernal equinox.

For a clean starting sky:
- The apparent star (Sun) is assigned ecliptic longitude 0° at the equinox.
- The Moon is provisionally assigned a near-new-Moon phase at the epoch. Its latitude is intentionally offset from the ecliptic so the epoch does not automatically imply a solar eclipse; the candidate lunar elements are in Section 9.
- The equinox direction and Earth-2319 orbital plane at this epoch define the fixed base coordinate frame for the unnamed 27-sector grid.
- The absolute time standard and exact civil meridian remain open and must be fixed before local clock times can be generated.

The epoch is a fictional astronomical reference instant. It does not need to correspond to a Gregorian date.

### Coordinate convention

Use a right-handed ecliptic Cartesian frame:
- XY plane: Earth-2319's orbital plane at the reference epoch.
- +X direction: the epoch's northern vernal-equinox direction as seen on the celestial sphere.
- +Y direction: 90° eastward along the ecliptic.
- +Z direction: north of the reference orbital plane.

For each body, calculate heliocentric position in this common frame, then subtract Earth-2319's heliocentric position to obtain a first-pass geocentric vector. Convert that vector to geocentric ecliptic longitude and latitude.

The 27-sector index is assigned from longitude only. Latitude remains recorded separately.

---

## 2. ORBITAL ELEMENTS — FIRST-PASS DESIGN VALUES

The standard osculating-element set is:
- **a** — semi-major axis, in AU.
- **e** — orbital eccentricity.
- **i** — inclination relative to Earth-2319's reference orbital plane.
- **Ω** — longitude of ascending node, measured from the reference +X direction.
- **ω** — argument of periapsis, measured in the orbital plane from the ascending node.
- **M₀** — mean anomaly at the reference epoch.

The Earth-2319 orbit defines the reference plane. Its inclination is therefore 0° by definition; its longitude of periapsis (ϖ) is used instead of a separately meaningful Ω and ω.

| Body | a (AU) | e | i (°) | Ω (°) | ω (°) | M₀ (°) | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| Planet I | 0.39000 | 0.020 | 0.7 | 35 | 110 | 35 | Proposed |
| Planet II | 0.70000 | 0.025 | 1.1 | 82 | 245 | 118 | Proposed |
| Earth-2319 | 0.996290 | 0.0167 | 0.0 | — | ϖ = 102 | 76.1331 | Active Model B provisional reference orbit |
| Planet IV | 1.52000 | 0.035 | 1.6 | 140 | 35 | 250 | Proposed |
| Planet V | 5.20000 | 0.045 | 1.0 | 210 | 160 | 75 | Proposed |
| Planet VI | 9.60000 | 0.035 | 2.0 | 260 | 300 | 190 | Proposed |
| Planet VII | 19.20000 | 0.050 | 1.2 | 320 | 70 | 320 | Proposed |
| Planet VIII | 30.10000 | 0.040 | 1.8 | 15 | 220 | 15 | Proposed |

### Earth-2319 epoch-phase calculation

At the northern vernal equinox, the star's apparent geocentric ecliptic longitude is 0°. The planet's heliocentric true longitude is therefore 180°.

With the proposed Earth-2319 longitude of periapsis ϖ = 102°, the true anomaly at the epoch is 78°. For e = 0.0167, solving Kepler's equation gives M₀ ≈ 76.1331°. The leap-year calibration changes the semi-major axis and mean motion but does not by itself change this chosen epoch geometry.

This is a calculated phase consistent with the selected epoch and the chosen periapsis direction. The periapsis direction itself is a design choice.

---

## 3. FIRST-PASS GEOMETRIC SKY AT YEAR 1, DAY 1

Using the orbital elements above, Kepler's equation and the first-pass heliocentric-to-geocentric vector conversion, the following approximate positions result.

**Important:** These are geometric positions at the epoch. They do not yet include light-time, aberration, gravitational deflection, a full perturbation model or a numerically integrated N-body solution. They are a reproducible starting snapshot, not a precision almanac.

| Body | Geocentric ecliptic longitude | Geocentric ecliptic latitude | Unnamed sector |
|---|---:|---:|---:|
| Star (Sun) | 0.000° | 0.000° | 01 boundary |
| Planet I | 359.153° | +0.245° | 27 |
| Planet II | 34.677° | +0.060° | 03 |
| Planet IV | 37.944° | −1.100° | 03 |
| Planet V | 79.136° | −0.851° | 06 |
| Planet VI | 26.770° | +1.421° | 03 |
| Planet VII | 346.831° | +0.502° | 27 |
| Planet VIII | 253.114° | −1.512° | 19 |
| Moon | Near 0° at new-Moon phase | To be calculated from lunar elements | Near 01 |

The sector assignment follows the 27 equal sectors of 13°20′ each, with each interval start-inclusive and end-exclusive. A body extremely close to a sector boundary should always be published with its numerical longitude and uncertainty, not just a sector label.

### Interpretation

- Multiple planets can occupy the same sector at the same time; a sector is a coordinate interval, not a one-body slot.
- A planet near 360° belongs to Sector 27, not Sector 01, unless its longitude has crossed 0°.
- Ecliptic latitude distinguishes bodies that share similar longitudes but lie north or south of the reference plane.
- The Sun's sector advances through the grid over the year; it does not stay in Sector 01.

---

## 4. WHAT THIS SNAPSHOT DOES NOT CLAIM

1. It does not prove that the proposed eight-planet system is stable over geological time.
2. It does not predict exact apparent positions at the precision required for navigation.
3. It does not define the visible star groups of Earth-2319's different galaxy.
4. It does not set final names, stories, deities, meanings or interpretations for any sector.
5. It does not establish that planetary configurations cause rainfall or other weather.
6. It does not establish any supernatural influence.

The angular values are an initial design configuration. The orbital architecture must next be tested for mutual perturbations, resonance behaviour and long-term stability. The Moon needs its own orbital elements and perturbation model.

---

## 5. NEXT CALCULATION STAGES

1. Check the chosen eccentricities and inclinations against the first-pass mutual Hill-spacing analysis.
2. Run a numerical N-body stability test for the eight planets, initially over a shorter diagnostic interval and then longer intervals if the configuration behaves well.
3. Add the Moon's full orbital elements: semi-major axis, eccentricity, inclination, node, argument of periapsis and mean anomaly at epoch.
4. Generate daily geocentric positions for the star, Moon and planets across the 396-day year.
5. Record sector ingress and egress times, stationary points and retrograde loops.
6. Add apparent-position corrections and quantify the difference from the geometric model.
7. Build the actual background-star map from Earth-2319's home-galaxy location.
8. Only after the grid, coordinate frame and ephemeris are stable should cultural naming begin.

---

## 6. METHOD REFERENCES

- NASA/JPL Horizons Manual — observer, vector, element and apparent ephemeris conventions: https://ssd.jpl.nasa.gov/horizons/manual.html
- NASA/JPL Horizons API — reference planes and ephemeris parameters: https://ssd-api.jpl.nasa.gov/doc/horizons.html
- U.S. Naval Observatory — sidereal and synodic month definitions: https://aa.usno.navy.mil/faq/asa_glossary

These references support the calculation methods. They do not validate the fictional orbital parameters.

---

**Creator review note:** All values in this register are proposals. The creator may approve, revise or reject any of them. Sector names remain intentionally deferred.


## 7. ACTIVE MODEL B YEAR AND LEAP-CALENDAR REFERENCE

Earth-2319's active provisional semi-major axis remains **0.996290 AU**. With the current 0.64-Earth-mass planet and one-solar-mass star, the isolated two-body period is approximately **363.225781 standard Earth days**, or **396.246307 22-hour local-day units**.

The working civil calendar remains 396 days in common years, with a proposed 63 leap days per 256 years (every fourth year except the 256th year). This gives a mean civil year of 396.24609375 local days, differing from the isolated two-body reference by about 16.85 seconds per year.

The civil calendar ultimately needs to track the tropical year (equinox-to-equinox). The former 100-year apparent-solar result near 363.221996 days is retired: its original run used a superseded 0.88-Earth-mass Earth-2319 model and is not current Model B evidence. Do not use it to calibrate the active calendar.

## 8. GATE 2 AUDIT NOTE — ACTIVE MODEL B ANALYTIC REFERENCE

The current Model B Earth-2319 two-body period at 0.996290 AU is:
- **363.225781 standard days**.
- **396.246307 local 22-hour days**.

The 63/256 leap rule averages 396.24609375 local days, about 16.85 seconds/year shorter than this isolated two-body period. The exact seasonal-year match remains open pending a reproducible Model B apparent-solar/tropical-year calculation.

The original orbital-element set remains a provisional test architecture. Its initial radial bands do not overlap; adjacent mutual-Hill spacing and period ratios are documented in the Gate 2 archive. Period ratios near 5:2 (Planet V–Planet VI) and 2:1 (Planet VII–Planet VIII) are candidates only. No resonance is confirmed without critical-angle libration evidence.

The prior 1,000-year stability statement and any resonance-angle claims without reproducible Model B source, initial states and raw output are withdrawn. The available two-year numerical run is only a short numerical integrity screen, not long-term stability proof.



## 9. EARTH-2319 MOON — PROVISIONAL OSCULATING ELEMENTS

The Moon's first-pass mean orbit is derived from the 33-local-day synodic target and the active Model B orbital period:

- Synodic period: **30.25 standard days** = 33 local days.
- Sidereal period: **27.924412 standard days**.
- Semi-major axis: **336,425 km** from Earth-2319's centre.
- Eccentricity: **0.055**.
- Pericentre / apocentre: approximately **317,921 / 354,929 km**.

To make the epoch snapshot reproducible without forcing an eclipse on Year 1 Day 1, use this **candidate** orientation in the ecliptic reference plane:

| Element | Candidate value | Meaning |
|---|---:|---|
| Inclination | 5.1° | To Earth-2319's orbital plane |
| Longitude of ascending node Ω | 30° | From the epoch +X direction |
| Argument of periapsis ω | 60° | In the lunar orbital plane |
| True anomaly at epoch | 270° | Places the Moon near the star-facing direction, away from a node |
| Mean anomaly at epoch M₀ | 276.2994° | Eccentric-anomaly conversion for e = 0.055 and true anomaly 270° |

This is a phase/orientation proposal, not a fitted long-term lunar orbit. The corrected Kepler conversion gives M₀ = 276.2994° for true anomaly 270° and e = 0.055. At the epoch, the Moon's geometric geocentric longitude is approximately 0.098° and latitude −2.547°: near new phase, but far enough from the ecliptic for no solar eclipse at that instant. A two-year ten-body Newtonian screen has now been completed; it shows bounded lunar motion with short-period osculating variations. This is not a long-term tidal or billion-year stability proof. If the creator prefers Year 1 Day 1 to include an eclipse, the node can instead be aligned with the star direction.

## 10. CELESTIAL ATLAS REFERENCE

The 27-sector longitude grid, boundary table, epoch sky snapshot and treatment of a possible special 28th asterism are documented in [Celestial Atlas and 27-Sector Framework](RESEARCH_ARCHIVE/EARTH-2319_CELESTIAL_ATLAS_AND_27_SECTOR_FRAMEWORK.md). The 27 equal sectors remain the coordinate grid; a special 28th asterism, if adopted, should overlay it rather than silently changing all sector widths.


## 11. NUMERICAL VERIFICATION REPORT

The reproducible Model B short/medium numerical screens are recorded in [Model B Numerical Verification — 100-Year Planetary and 2-Year Lunar Screens](RESEARCH_ARCHIVE/EARTH-2319_MODEL_B_NUMERICAL_VERIFICATION_REPORT.md). The report includes the exact integrator settings, timestep refinement, conservation errors, orbital-element ranges and limitations. The 100-year planetary screen is a bounded first-pass test, not proof of geological-time stability.


---

## 12. ACTIVE MODEL B TECHNICAL AUTHORITY — 11 DECEMBER 2026

For the current working system, use `EARTH-2319_WORKING_SYSTEM_DYNAMICAL_ARCHITECTURE.md` for the planetary orbital configuration and `EARTH-2319_MOON_ORBITAL_CATALOGUE_106.csv` for the 106 canon-named moons' assigned working orbits.

The active Earth branch is 0.64 Earth masses / 0.80 Earth radii, a=0.996290 AU, e=0.0167, and CHANDRA-2357 a=336,425 km / e=0.055. The 0.88-Earth-mass / 376,706-km Moon branch remains historical and is not to be mixed with the active Model B.

The active planetary-only 1,000-year screen is `EARTH-2319_ACTIVE_MODEL_B_1000_YEAR_PLANETARY_NBODY_SCREEN.md`. It supports bounded planetary elements over that finite interval only. It does not validate all moons, dwarf planets, comets, ring dynamics, resonances or geological-time stability.

The active Model B tropical/equinox-year calibration remains open. This register's original orbital elements and phase values remain preserved as the common reference-epoch input set; the new architecture documents the derived periods, perihelia/aphelia, Hill scales, moon orbits and open validation gates.
