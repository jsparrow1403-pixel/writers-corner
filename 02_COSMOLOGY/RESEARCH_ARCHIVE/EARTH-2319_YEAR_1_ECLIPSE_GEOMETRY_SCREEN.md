# EARTH-2319 — YEAR 1 ECLIPSE GEOMETRY SCREEN

**Model:** B — selective scaling / Solar System mirror  
**Epoch:** Fictional Year 1 Day 1 northern vernal equinox  
**Input:** Current ten-body Newtonian point-mass integration (SUN-1268, eight planets, Earth-2319 Moon)  
**Status:** First-year geometric screen; candidate event minima calculated  
**Canon status:** Calculated consequences of provisional orbital elements, not a permanent eclipse calendar

## 1. RESULT SUMMARY

The current Year 1 model produces:

- **Two partial solar-eclipse candidates**, near local days 32.632 and 227.231.
- **No total or annular solar eclipse** in the tested year.
- **No lunar eclipse** in the tested year.
- The closest full-Moon alignment misses the geometric umbra by about 0.17°.

This does not mean the system can never have total, annular or lunar eclipses. It describes only the current Moon orbit, epoch orientation and first 396.246 local days. Nodal and apsidal precession can change the alignment in later years.

## 2. METHOD AND ASSUMPTIONS

The calculation uses the integrated three-dimensional positions of SUN-1268, Earth-2319 and its Moon. The integration includes the mutual Newtonian point-mass gravity of the star, eight planets and Moon.

The event search:
1. Finds each new-Moon and full-Moon conjunction/opposition from the geocentric vectors.
2. Refines the minimum angular separation around each syzygy using dense-output interpolation.
3. Compares apparent angular radii and angular separation.
4. For lunar eclipses, estimates the Earth's umbral cone at the Moon's distance.

Adopted radii:
- SUN-1268: 695,700 km (solar analogue).
- Earth-2319: 5,096.80672 km mean radius.
- Earth-2319 Moon: 1,497.5 km mean radius (from the first-pass 2,995 km diameter estimate).

The solar eclipse condition for any overlap is angular separation less than the sum of the apparent solar and lunar radii. A central total/annular classification additionally depends on which apparent disk is larger and whether the centre separation is smaller than the difference of the apparent radii.

For lunar eclipses, the umbral radius is approximated by the straight-cone relation:
`R_umbra ≈ R_planet − d_moon (R_star − R_planet)/d_star`.
Atmospheric refraction, penumbral brightness, limb profiles, topocentric parallax, J₂, tides and relativistic corrections are not included.

## 3. SOLAR ECLIPSE CANDIDATES

| Event | Minimum separation (deg) | Solar angular radius (deg) | Lunar angular radius (deg) | Centre-to-centre geometry | Result |
|---|---:|---:|---:|---|---|
| New Moon 1 | 0.02021 | 0.26619 | 0.26548 | Strong disk overlap; apparent sizes almost equal | Partial |
| New Moon 2 | 0.22967 | 0.26875 | 0.26327 | Partial disk overlap | Partial |

Approximate event epochs:
- **Year 1, local day 32.632** — first partial solar eclipse candidate.
- **Year 1, local day 227.231** — second partial solar eclipse candidate.

Neither event is central: the centre separation is larger than the difference between the apparent angular radii. Therefore neither totality nor annularity occurs in this particular Year 1 integration.

These are geometric event minima, not contact-time predictions. Exact first, second, third and fourth contacts require a dedicated contact-function search with observer location and the full apparent-position model.

## 4. LUNAR ECLIPSE SCREEN

Twelve full-Moon alignments were examined. None intersected the estimated Earth-2319 umbra.

The closest approach occurs near:
- **Year 1, local day 211.979**
- Moon's geocentric latitude: approximately −1.011°
- Angular separation from the anti-solar direction: approximately 1.015°
- Combined umbra-plus-Moon angular threshold: approximately 0.843°

The Moon therefore misses the umbra by approximately 0.172° at the closest full-Moon alignment. No penumbral lunar eclipse is predicted by the adopted simple geometric screen at that event.

## 5. WHY ECLIPSES ARE NOT MONTHLY

The Moon's orbit is inclined by about 5.1° to the planetary reference plane. Most new and full moons therefore pass north or south of the exact star–planet line.

An eclipse requires syzygy to occur close enough to one of the Moon's orbital nodes. The node line moves under perturbations, so eclipse seasons shift relative to the civil calendar. The Year 1 result is a consequence of the chosen epoch orientation and provisional orbital elements, not a fixed repeating two-event rule.

## 6. IMPORTANT CORRECTION TO THE EARLIER GENERAL STATEMENT

The first-pass planetary register noted that the Moon's apparent diameter can be slightly larger or smaller than SUN-1268's apparent diameter across its orbit. That alone shows that total and annular eclipses are **size-geometrically possible in principle**, but it does not show that the Moon reaches the required distance at a node.

The present Year 1 integration finds only partial solar eclipses. Total and annular events remain possible in later years if nodal and apsidal geometry align appropriately, but they are not yet demonstrated by this first-year screen.

## 7. LIMITATIONS AND NEXT STEP

Before producing a final eclipse almanac:
- Integrate a longer interval with a physically specified Earth-2319 J₂ and spin-axis orientation.
- Add a tidal model for the Moon's orbital and rotational evolution.
- Search eclipse contacts with geocentric and topocentric observer geometry.
- Add light-time and apparent-position corrections.
- Check convergence of event times against tighter integration and root-finding tolerances.

The current output is sufficient for the Year 1 worldbuilding reference: two partial solar eclipses and no lunar eclipse. It is not a permanent eclipse cycle.

## 8. REPRODUCIBILITY

The source integration and ephemeris generator are archived in this folder:
- `MODEL_B_NUMERICAL_EPHEMERIS_GENERATOR.py`
- `MODEL_B_NBODY_VERIFICATION_RUNNER.py`

The eclipse screen used the same Model B initial conditions and Newtonian force model, with a finer 0.05-local-day sampling pass followed by dense-output minimisation around each syzygy.
