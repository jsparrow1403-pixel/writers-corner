# EARTH-2319 — ECLIPSE CATALOGUE: GEOMETRY, CYCLES AND CALCULATION PLAN

**Model:** B — selective Solar System mirror  
**Status:** First-pass physical eclipse assessment; event dates pending corrected lunar integration  
**Canon status:** Design proposal; creator review required  
**Primary source model:** SUN-1268 + Earth-2319 + provisional Moon  
**Civil time:** 22-hour local day; 396-day common year  
**Important data correction:** A previously committed file named `EARTH-2319_CELESTIAL_EPHEMERIS_YEAR_1_NUMERICAL.csv` was found to contain a literal placeholder, not numerical rows. It has been removed. No event dates are derived from that invalid file.

---

## 1. What makes an eclipse possible?

An eclipse requires more than a New Moon or Full Moon. The Sun, Earth-2319 and Moon must also align sufficiently close to the lunar orbital nodes, where the Moon's inclined orbit crosses Earth-2319's orbital plane.

- **Solar eclipse:** New Moon near either node; the Moon passes between SUN-1268 and Earth-2319.
- **Lunar eclipse:** Full Moon near either node; Earth-2319 passes between SUN-1268 and the Moon.
- The Moon's orbital inclination is provisionally 5.1° to Earth-2319's orbital plane.
- Therefore, most New Moons and Full Moons will not produce eclipses.

The catalogue must calculate actual angular separations and shadow geometry. Tithi and Nakṣatra are descriptive calendar labels, not substitutes for this geometry.

## 2. Active first-pass Earth–Moon inputs

| Parameter | Current proposal |
|---|---:|
| Earth-2319 mean radius | 5,096.807 km |
| Earth-2319 mass | 0.64 Earth masses |
| Moon mass | 4.7013 × 10²² kg |
| Moon mass ratio to Earth-2319 | 0.0123 |
| Moon mean diameter | ~2,995 km |
| Moon mean radius | ~1,497.5 km |
| Lunar semi-major axis | ~336,425 km |
| Lunar eccentricity | 0.055 |
| Lunar inclination | 5.1° |
| Lunar sidereal period | ~27.9244 standard days |
| Lunar synodic period | 30.25 standard days = 33 local days |
| Lunar pericentre | ~317,921 km |
| Lunar apocentre | ~354,929 km |
| SUN-1268 radius | ~695,700 km |
| Earth-2319 orbital semi-major axis | 0.996290 AU |
| Earth-2319 orbital eccentricity | 0.0167 |
| Solar-seasonal cycle (fixed reference frame) | 396.24784136 local days |

These are first-pass design values. The Moon's orbital node, apsidal orientation and epoch phase are provisional and have not yet been evolved through a coupled, high-accuracy lunar ephemeris.

## 3. Solar eclipse geometry — total and annular are both possible

The angular diameter of a spherical body is approximately:

`\theta = 2\arctan(R/d)`

For SUN-1268 at roughly 1 AU, its apparent angular diameter is close to the familiar half-degree scale, varying with Earth-2319's orbital distance.

For the Moon:
- At pericentre (~317,921 km), angular diameter ≈ 0.540°.
- At apocentre (~354,929 km), angular diameter ≈ 0.483°.

The solar angular diameter over Earth-2319's orbit is approximately 0.526°–0.544°.

**Result:** the lunar and solar angular-size ranges overlap.

- A **total solar eclipse** is geometrically possible when the Moon is sufficiently near pericentre and the alignment is close enough.
- An **annular solar eclipse** is geometrically possible when the Moon is sufficiently near apocentre and the alignment is close enough.
- A **partial solar eclipse** is possible for less exact apparent-disk overlap.
- A hybrid eclipse cannot be ruled in or out from this simple size screen; it depends on Earth curvature, observer path and the detailed umbral/antumbral cone.

These are physically supported possibilities, not a prediction that each type will occur in a particular year. A detailed contact-path calculation is still required.

## 4. Lunar eclipse geometry — umbral passage is possible

At a lunar distance of about 336,425 km, the approximate radius of Earth-2319's umbra can be screened by:

`R_{umbra} \approx R_{2319} - d\frac{R_{SUN}-R_{2319}}{D_{SUN}}`

Using the current mean values gives an umbral radius on the order of 3,500 km at the Moon's distance. This is substantially larger than the Moon's ~1,497.5 km radius.

Therefore:
- Total lunar eclipses are geometrically possible.
- Partial lunar eclipses are possible.
- Penumbral lunar eclipses are possible.
- The exact duration and contact geometry depend on the Moon's impact parameter through the shadow and the Sun–Earth–Moon distances at the event.

This is a cylindrical-cone approximation for screening. Final contacts require the conical shadow geometry, apparent solar radius, lunar radius, orbital perturbations and observer-independent geocentric event calculations.

## 5. Eclipse seasons and the lunar node cycle

Eclipse seasons occur when the Sun is near one of the Moon's orbital nodes. The node line regresses because of solar perturbations.

A useful first-order quadrupole estimate for the nodal regression rate of a satellite around a planet is:

`\dot{\Omega} \approx -\frac{3}{4}\frac{n_{star}^{2}}{n_{moon}}\cos i`

where:
- `n_star` is Earth-2319's mean orbital angular rate around SUN-1268.
- `n_moon` is the Moon's mean angular rate around Earth-2319.
- `i` is the lunar inclination to the reference plane.

Using the current orbital periods and inclination gives a rough nodal regression period of approximately **17.3 standard Earth years**. This is an order-of-magnitude analytical estimate only; the real value must be measured from the integrated lunar osculating node because eccentricity, planetary perturbations, Earth-2319's oblateness, tides and the lunar orbit's exact reference plane affect it.

The interval between successive eclipse seasons is approximately half the node-line cycle, near **8.6 standard Earth years** in this first-order estimate. The actual solar-node crossing interval must be measured from the integrated solution, not adopted as a fixed calendar rule.

## 6. What can be stated now, and what cannot

### Supported first-pass conclusions

1. Both total and annular solar eclipses are geometrically possible because the Moon's apparent size range overlaps the Sun's.
2. Total, partial and penumbral lunar eclipses are geometrically possible because Earth-2319's projected umbra is larger than the Moon at its orbit.
3. Eclipses are restricted to windows around lunar-node alignments; they do not occur at every New Moon or Full Moon.
4. The 33-local-day synodic month supplies the phase cycle, while the node cycle determines which phase cycles can produce eclipses.
5. The Vedic-inspired calendar can label an eclipse with its tithi, Nakṣatra, yoga and Karaṇa once the sidereal reference is selected.

### Not yet established

- Exact eclipse dates in Year 1 or later years.
- Number of solar and lunar eclipses per 396-day year.
- Exact eclipse-season start/end times.
- Greatest eclipse, contact times, duration, magnitude or visibility paths.
- Saros-like recurrence series.
- Long-term drift in eclipse seasons.
- Local visibility for any settlement.

No event date or count is invented in this report.

## 7. Required numerical workflow to produce the actual catalogue

1. Correctly regenerate the ten-body initial state and include the Moon's six osculating elements at the same epoch.
2. Integrate SUN-1268, all eight planets and the Moon using a validated high-accuracy N-body solver. For eclipse work, Earth-2319 and Moon must be separately integrated, not represented by a single Earth-2319 point mass.
3. Include Earth-2319's J2 once Gate 3 supplies a defensible value; add tidal evolution only for longer-term recurrence studies.
4. Record geocentric Sun and Moon vectors at dense output intervals.
5. Detect every new-Moon and full-Moon event by solving the geocentric elongation crossing:
   - New Moon: elongation 0° (mod 360°).
   - Full Moon: elongation 180° (mod 360°).
6. At each syzygy, calculate lunar ecliptic latitude and angular separation from the relevant node.
7. For candidates, calculate the full apparent solar/lunar disk overlap and conical umbra/penumbra geometry.
8. For solar eclipses, calculate the umbral/antumbral cone intersection with Earth-2319's rotating surface to determine path and local contacts.
9. For lunar eclipses, calculate penumbral, umbral and totality contacts.
10. Attach civil date, local time, tithi, Nakṣatra, yoga, Karaṇa and Vāra labels after the astronomical event times are solved.
11. Validate the event list with timestep refinement and independent geometric checks.

## 8. Reference conventions and quality control

- Geometric event calculations and apparent observer predictions must be stored separately.
- The event record must state whether it is geocentric, topocentric, geometric or apparent.
- The epoch, reference plane, equinox convention, time scale and rotation model must accompany every event.
- The 27 equal Nakṣatra sectors remain the cultural/coordinate overlay; their sidereal zero point is still pending.
- A tithi label is based on Sun–Moon elongation and can begin/end at any local clock time.
- The special 28th Nakṣatra remains a cultural overlay and does not change the 27-sector geometry.
- No eclipse is assigned a local visibility path without a specified observer location on Earth-2319.

## 9. Completion status

| Deliverable | Status |
|---|---|
| Eclipse physics and event definitions | First-pass complete |
| Solar angular-size feasibility | First-pass complete |
| Lunar umbra feasibility | First-pass complete |
| Approximate nodal-cycle estimate | Analytical screening only |
| Corrected lunar N-body ephemeris | Open |
| Year 1 eclipse event dates and types | Open |
| Contact times, magnitudes and visibility paths | Open |
| Long-term recurrence catalogue | Open |

**Task 3 status: first-pass physical architecture complete; event catalogue remains open pending a valid integrated lunar ephemeris.**

---

## 10. References

- NASA, *Eclipses*: https://science.nasa.gov/eclipses/
- NASA GSFC, *Five Millennium Canon of Solar Eclipses*: https://eclipse.gsfc.nasa.gov/SEcat5/SEcatalog.html
- NASA GSFC, *Five Millennium Canon of Lunar Eclipses*: https://eclipse.gsfc.nasa.gov/LEcat5/LEcatalog.html
- NASA/JPL Solar System Dynamics, *Horizons Manual*: https://ssd.jpl.nasa.gov/horizons/manual.html
- Meeus, *Astronomical Algorithms*, chapters on eclipses and lunar theory (method reference; numerical values must be recalculated for Earth-2319).

These references establish standard eclipse geometry and calculation conventions. They do not provide Earth-2319 event dates.
