# EARTH-2319 — CELESTIAL ATLAS AND 27-SECTOR FRAMEWORK

**Model:** B — Solar System mirror  
**Status:** First-pass coordinate framework and epoch sky snapshot  
**Canon status:** Proposed; sector and celestial names deliberately deferred  
**Related files:** `../EARTH-2319_ORBITAL_ELEMENTS_AND_EPOCH_REGISTER.md`, `../EARTH-2319_CIVIL_CALENDAR_AND_ASTRONOMICAL_SEASONS.md`

## 1. PURPOSE AND SCOPE

This document establishes the mathematical sky grid needed for later planetary naming, Nakshatra-inspired sectors, navigation and a visual celestial atlas. It does not assign cultural names, mythological meanings or astrological effects.

The grid is an observational coordinate system. Planetary positions are calculated from orbital mechanics; weather and physical events are not caused by sector labels.

## 2. REFERENCE EPOCH AND COORDINATE FRAME

Use the current proposed epoch:
- Calendar Year 1, Day 1.
- Northern vernal equinox.
- Apparent star longitude = 0°.
- Right-handed ecliptic coordinate frame.
- +X is the vernal-equinox direction; +Y is 90° east along the ecliptic; +Z is north of the reference plane.

Earth-2319's heliocentric true longitude is 180° at the equinox, because the apparent star is in the opposite direction. The active orbital-element register uses periapsis longitude 102° and mean anomaly 76.1331°, which gives a true anomaly close to 78° at the epoch. This satisfies the selected equinox geometry.

This epoch is fictional. Absolute standard time and the civil reference meridian remain open.

## 3. THE 27 PRINCIPAL SECTORS

A direct mathematical analogue to the traditional 27 Nakshatra division is 27 equal sectors around the ecliptic:

`360° / 27 = 13°20′ per sector`

Rules:
1. Each sector is 13°20′ wide.
2. Sector 1 begins at longitude 0°.
3. Intervals are start-inclusive and end-exclusive.
4. Longitude is reduced to the range 0° to less than 360°.
5. Sector number is calculated as floor(longitude / 13°20′) + 1.
6. Ecliptic latitude is recorded separately; it does not change the longitude-sector index.

This is a coordinate convention, not a claim that the real visible constellations are equal-sized. The 27 sectors form a regular reference grid, while real star groups have irregular shapes and boundaries.

### 3.1 Sector boundary register

| Sector | Start longitude | End longitude |
|---:|---:|---:|
| 01 | 0°00′ | 13°20′ |
| 02 | 13°20′ | 26°40′ |
| 03 | 26°40′ | 40°00′ |
| 04 | 40°00′ | 53°20′ |
| 05 | 53°20′ | 66°40′ |
| 06 | 66°40′ | 80°00′ |
| 07 | 80°00′ | 93°20′ |
| 08 | 93°20′ | 106°40′ |
| 09 | 106°40′ | 120°00′ |
| 10 | 120°00′ | 133°20′ |
| 11 | 133°20′ | 146°40′ |
| 12 | 146°40′ | 160°00′ |
| 13 | 160°00′ | 173°20′ |
| 14 | 173°20′ | 186°40′ |
| 15 | 186°40′ | 200°00′ |
| 16 | 200°00′ | 213°20′ |
| 17 | 213°20′ | 226°40′ |
| 18 | 226°40′ | 240°00′ |
| 19 | 240°00′ | 253°20′ |
| 20 | 253°20′ | 266°40′ |
| 21 | 266°40′ | 280°00′ |
| 22 | 280°00′ | 293°20′ |
| 23 | 293°20′ | 306°40′ |
| 24 | 306°40′ | 320°00′ |
| 25 | 320°00′ | 333°20′ |
| 26 | 333°20′ | 346°40′ |
| 27 | 346°40′ | 360°00′ |

## 4. WHAT TO DO WITH A POSSIBLE 28TH SECTOR

**Recommendation:** retain 27 equal principal longitude sectors and, if desired, define a special 28th asterism as a named stellar region that overlays part of the 27-sector grid.

Why:
- 27 equal sectors preserve the exact 13°20′ geometry of the 27-fold system.
- A 28th equal sector would require every sector to become 12°51′25.7″, changing the entire reference grid.
- The Hindu tradition includes a recognised 27-Nakshatra framework and a special Abhijit tradition in some 28-Nakshatra enumerations; the special asterism is not simply a 28th equal 13°20′ slice.
- A culturally special 28th asterism can therefore be treated as an overlay or exceptional star group, not as an extra equal coordinate division.

This is a structural recommendation only. The creator may choose 27 alone, 27 plus a special overlay, or a fully redivided 28-sector grid later. No names are assigned here.

## 5. FIRST-PASS PLANETARY SKY AT YEAR 1, DAY 1

The following positions are recomputed geometrically from the active Model B orbital elements. The method solves Kepler's equation, rotates each planet's perifocal position into the common ecliptic frame, subtracts Earth-2319's heliocentric vector and converts the result to geocentric ecliptic longitude and latitude.

| Body | Geocentric longitude | Geocentric latitude | Sector |
|---|---:|---:|---:|
| SUN-1268 (apparent star direction) | 0.000° | 0.000° | 01 boundary |
| Planet I | 359.154° | +0.244° | 27 |
| Planet II | 34.666° | +0.060° | 03 |
| Planet IV | 37.937° | −1.100° | 03 |
| Planet V | 79.131° | −0.851° | 06 |
| Planet VI | 26.769° | +1.421° | 03 |
| Planet VII | 346.831° | +0.502° | 27 |
| Planet VIII | 253.115° | −1.512° | 19 |
| Earth-2319 Moon | New-Moon direction targeted near 0° | Depends on selected lunar node/phase | Not fixed |

These are geometric positions at the epoch, not precision apparent positions. They exclude light-time, aberration, gravitational deflection, full N-body perturbations and precession. Planet II and Planet IV are both in Sector 03; multiple bodies may occupy the same sector.

A body at 359.154° is in Sector 27, not Sector 01. Sector 01 begins at 0°.

## 6. HOW THE SKY MOVES

- The star advances eastward through the 27-sector grid over the year.
- The planets move at different angular rates and can appear to slow, become stationary, and retrograde against the background.
- Inner planets remain near the star in angular separation because their orbits lie inside Earth-2319's orbit.
- Outer planets can appear at opposition and quadrature relative to the star.
- Ecliptic latitude matters: two bodies can share a longitude sector while appearing north/south of the ecliptic.
- A sector label is only a coarse bin. Always retain exact longitude, latitude, epoch and uncertainty in navigational records.

## 7. PRECESSION AND REFERENCE-STAR ISSUE

The sector grid is tied to a stated epoch and coordinate frame. Over long times, the spin axis and orbital reference directions can precess. If the sectors are meant to track fixed background stars, the system must distinguish:
- Ecliptic longitude at the fixed epoch.
- Equinox-based longitude at a later epoch.
- Stellar positions corrected for proper motion.
- The precession transformation between epochs.

For the initial worldbuilding atlas, freeze the reference grid at Year 1 Day 1. A later ephemeris can apply precession corrections without changing the sector definitions.

The actual background-star map must use a plausible local star catalogue for the system's location in galaxy E-2319. The Solar System's constellations should not be copied as though Earth-2319 sees the same stellar sky.

## 8. NAVIGATION USE

For a 22-hour solar day:
- Earth-2319 rotates 16.3636° per local hour.
- 1° of longitude corresponds to 3 min 40 sec of local solar time.
- A known reference meridian and accurate time standard allow longitude estimation from local solar noon.
- Latitude can be estimated from celestial-pole altitude, subject to the local horizon and refraction.

The 27-sector grid can help record celestial positions, but it is not sufficiently precise by itself for navigation. Navigators need actual angular measurements and ephemeris tables.

## 9. WHAT IS COMPLETE AND WHAT REMAINS

**Completed first pass**
- 27 equal sectors and exact angular width.
- Full 27-sector boundary table.
- Clear recommendation for a possible 28th special overlay rather than an extra equal slice.
- Epoch and coordinate conventions.
- Recomputed geometric positions for all seven other planets at Year 1 Day 1.
- Sector assignments for the epoch snapshot.
- Navigation and precession cautions.

**Open before the atlas is considered physically finished**
1. Add the Moon's final six orbital elements and phase at epoch.
2. Generate a daily or suitably sampled ephemeris across the 396-day year.
3. Calculate planetary stationary points and retrograde intervals.
4. Add apparent-position corrections (light-time and aberration) at the precision required.
5. Define the reference meridian and time standard.
6. Build the local background-star catalogue and visible constellation map.
7. Select whether the special 28th asterism overlay is part of the culture's system.
8. Only then proceed to naming the planets, moons, sectors and star groups.

## 10. REFERENCES

- NASA/JPL Horizons Manual — ephemeris, observer and coordinate conventions: https://ssd.jpl.nasa.gov/horizons/manual.html
- NASA/JPL Horizons API: https://ssd-api.jpl.nasa.gov/doc/horizons.html
- IAU — The Constellations: https://www.iau.org/public/themes/constellations/
- Indian Institute of Astrophysics — astronomy and Indian sky traditions: https://www.iiap.res.in/
- US Naval Observatory — Astronomical Applications: https://aa.usno.navy.mil/

The 27-sector arithmetic and fictional planetary positions are derived from the project's chosen framework and Model B elements. References support coordinate and observational methods; they do not validate the fictional sky catalogue.
