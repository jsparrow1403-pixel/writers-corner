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
- The Moon is assigned new-Moon phase at the epoch, so its geocentric longitude is near the star's longitude. Its exact latitude depends on the lunar orbital orientation.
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
| Earth-2319 | 0.996290 | 0.0167 | 0.0 | — | ϖ = 102 | 76.1331 | Revised 100-year N-body calibrated reference orbit |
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


## 7. LEAP-YEAR ORBITAL REVISION

The Earth-2319 row has been updated to **0.996290 AU** following the 100-year full-system point-mass calibration. The two-body Keplerian period at this semi-major axis is approximately 363.21927 Earth-standard days; the 100-year numerical model measures a mean apparent solar-longitude cycle of 363.221996 Earth-standard days (396.242177 local days). This matches the calendar target of 396.2422 local days to within the present model's numerical resolution. The epoch phase and periapsis orientation remain design choices. Axial/equinox precession is not yet included, so this is not the final tropical-year solution.

## 8. GATE 2 AUDIT NOTE — MODEL B PERIOD AND SPACING CORRECTIONS

**Audit date:** 2026-12-03  
**Detailed report:** RESEARCH_ARCHIVE/05_GATE_2_ORBITAL_ARCHITECTURE_AND_STABILITY_SCREEN.md

The original period note above contains an incorrect two-body period value. Recalculation using the current Model B Earth-2319 mass (0.64 Earth masses), SUN-1268 mass (1.00 solar mass), and a = 0.996290 AU gives:

- Two-body Keplerian period: **363.225781 standard days**.
- Equivalent 22-hour local-day units: **396.246307 local days**.
- Calendar mean implied by 396 common days plus 31 intercalary days per 128 years: **363.222005 standard days**.
- Difference: **0.0037759 standard days**, approximately **5 minutes 26 seconds per mean year**.

The two-body semi-major axis corresponding exactly to the calendar mean is approximately **0.99628407 AU**. This is a diagnostic comparison only and is not approved as a replacement.

The earlier 100-year full-system apparent solar-longitude result near 363.221996 standard days is a different measurement from the two-body sidereal Keplerian period. Retain the registered 0.996290 AU as the active test value until the original full-system calibration is reproduced from its exact initial state and event definition. Do not treat the earlier apparent-solar result as a two-body period.

The Gate 2 first-pass screen also finds:
- No initial radial overlap among the eight planetary ellipses.
- Adjacent mutual-Hill spacing from 7.98 to 59.55; Planet V–Planet VI is the tightest pair.
- A 1,000-year Newtonian point-mass diagnostic integration without sampled close encounters or orbit crossing.
- The 5:2 Planet V–Planet VI and 2:1 Planet VII–Planet VIII relationships remain resonance candidates, not confirmed resonances.

These findings do not establish long-term or billion-year stability. See the detailed Gate 2 archive report for all eight periods, radial ranges, Hill radii, synodic periods, numerical method, diagnostics and limitations.

**Register status:** orbital elements retained as a provisional test architecture; year calibration and long-term stability remain open.
