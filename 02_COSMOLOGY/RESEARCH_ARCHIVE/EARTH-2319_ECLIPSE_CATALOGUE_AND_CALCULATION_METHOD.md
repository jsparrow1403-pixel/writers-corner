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


## 11. Reproducible Year 1 syzygy screen — first execution (December 2026)

A new script, `MODEL_B_YEAR1_ECLIPSE_SCREEN.py`, was added to the archive. It imports the committed Model B ten-body initial-state and force-model generator, integrates the full ten-body system, locates geocentric New/Full Moon events by root finding, and screens angular overlap.

### 11.1 Numerical method and convergence

- Force model: Newtonian mutual point-mass gravity, SUN-1268 + eight planets + Moon.
- Integrator: DOP853 with dense output.
- Baseline: max step 0.00008 Gaussian years, rtol 1e-9, atol 1e-11.
- Refined: max step 0.00004 Gaussian years, rtol 2.5e-11, atol 2.5e-13.
- Baseline function evaluations: 188,237.
- Refined function evaluations: 376,457.
- Both runs reached 400 local days successfully.
- Both runs found the same 24 syzygies: 12 New Moons and 12 Full Moons.
- Maximum corresponding event-time difference: approximately 0.000360 seconds.

This validates the event-time root finding to sub-millisecond agreement between these two numerical settings for the current force model. It does not validate missing physical effects such as J2, tides, GR, precession or an apparent/topocentric observer model.

### 11.2 Year 1 geocentric event screen

The event epoch is elapsed local days from the fictional Year 1 Day 1 epoch. The fractional part converts to local clock time by multiplying by 22 hours. The following are geocentric geometric screening results, not local surface visibility predictions.

| Elapsed local day | Civil day label* | Syzygy | Moon ecliptic latitude | Screen |
|---:|---:|---|---:|---|
| 32.632437 | Day 33 | New Moon | −0.0203° | Partial-overlap candidate |
| 65.128400 | Day 66 | New Moon | +2.4800° | No overlap |
| 97.518950 | Day 98 | New Moon | +4.2687° | No overlap |
| 129.860048 | Day 130 | New Moon | +4.9002° | No overlap |
| 162.215188 | Day 163 | New Moon | +4.2155° | No overlap |
| 194.646629 | Day 195 | New Moon | +2.3607° | No overlap |
| 227.205481 | Day 228 | New Moon | −0.2023° | Partial-overlap candidate |
| 259.920908 | Day 260 | New Moon | −2.7485° | No overlap |
| 292.791674 | Day 293 | New Moon | −4.4799° | No overlap |
| 325.781858 | Day 326 | New Moon | −4.8145° | No overlap |
| 358.820158 | Day 359 | New Moon | −3.6305° | No overlap |
| 391.810769 | Day 392 | New Moon | −1.3293° | No overlap |
| 15.205506 | Day 16 | Full Moon | +1.4187° | No umbral overlap |
| 47.905094 | Day 48 | Full Moon | −1.2022° | No umbral overlap |
| 80.674466 | Day 81 | Full Moon | −3.4508° | No umbral overlap |
| 113.492504 | Day 114 | Full Moon | −4.7252° | No umbral overlap |
| 146.330849 | Day 147 | Full Moon | −4.6977° | No umbral overlap |
| 179.158979 | Day 180 | Full Moon | −3.3608° | No umbral overlap |
| 211.945834 | Day 212 | Full Moon | −1.0437° | No umbral overlap |
| 244.665523 | Day 245 | Full Moon | +1.6165° | No umbral overlap |
| 277.307765 | Day 278 | Full Moon | +3.8196° | No umbral overlap |
| 309.882494 | Day 310 | Full Moon | +4.8650° | No umbral overlap |
| 342.412020 | Day 343 | Full Moon | +4.4127° | No umbral overlap |
| 374.919221 | Day 375 | Full Moon | +2.6155° | No umbral overlap |

*Day labels assume elapsed day 0 is the start of civil Day 1. The exact clock convention and local calendar epoch remain to be fixed.*

### 11.3 Candidate event details

**New Moon at elapsed day 32.632437 (civil Day 33)**

- Local time: approximately 13:54:49.
- Moon distance: approximately 323,195 km.
- Sun distance: approximately 149,761,813 km.
- Geocentric Sun–Moon centre separation: approximately 0.02027°.
- Apparent solar radius: approximately 0.266161°.
- Apparent lunar radius: approximately 0.265477°.
- The Moon is about 2.46 arcseconds smaller in apparent radius than the Sun.
- Geocentric axis offset at lunar distance: approximately 114 km.

This is a strong partial-overlap candidate. Since the apparent lunar radius is smaller than the solar radius in the geocentric solution, a total eclipse is not supported by this particular event. Surface parallax can alter the observer's apparent centre separation, so local central-path classification still needs a surface observer calculation.

**New Moon at elapsed day 227.205481 (civil Day 228)**

- Local time: approximately 04:31:14.
- Moon distance: approximately 325,822 km.
- Sun distance: approximately 148,548,560 km.
- Geocentric centre separation: approximately 0.20225°.
- Apparent solar radius: approximately 0.268335°.
- Apparent lunar radius: approximately 0.263336°.
- Moon is about 18.0 arcseconds smaller in apparent radius.
- Geocentric axis offset at lunar distance: approximately 1,150 km.

This is also a partial-overlap candidate. It is not a central eclipse in the geocentric screen; local visibility requires Earth-surface projection and rotation.

### 11.4 Corrected interpretation of eclipse types

The earlier broad statement that total solar eclipses are geometrically possible was too strong. Under the current Moon size and orbit, the geocentric Year 1 events found are partial-overlap candidates only. The Moon's apparent angular radius is smaller than the Sun's at both candidates.

The first-pass orbital-distance range alone does not prove a total eclipse impossible in every future epoch: lunar eccentricity, solar distance, orbital phase and surface parallax all matter. However, **no total or annular solar eclipse has been established** by this Year 1 screen. Do not include either as a confirmed event type until the full local cone/path calculation is done.

Likewise, no lunar eclipse candidate was found among the 12 Full Moons in this Year 1 screen. This does not mean lunar eclipses never occur; the nodal geometry moves over the longer regression cycle.

### 11.5 Deliverable and limitations

The script is committed as:
- `02_COSMOLOGY/RESEARCH_ARCHIVE/MODEL_B_YEAR1_ECLIPSE_SCREEN.py`

It writes:
- `02_COSMOLOGY/RESEARCH_ARCHIVE/EARTH-2319_YEAR1_SYZYGY_ECLIPSE_SCREEN.csv`

The numerical event results above were calculated in the analysis session using the same model and tolerances described. The CSV itself has not yet been generated and committed from the reproducible script, so it is not yet an archived data deliverable.

Remaining for full Task 3:
1. Run the committed script in a reproducible environment and commit its output CSV.
2. Calculate topocentric solar-eclipse paths on a rotating oblate Earth-2319.
3. Calculate accurate umbral/penumbral lunar eclipse contacts.
4. Extend the model through multiple eclipse seasons to identify actual recurrence intervals.
5. Attach Vāra/Tithi/Yoga/Karaṇa and Nakṣatra only after the civil-time and sidereal reference conventions are fixed.

**Task 3 status:** first-year geocentric syzygy and overlap screening calculated; exact local eclipse catalogue and longer-term recurrence remain open.


## 12. Archived Year 1 event table — committed

The refined 24-event table has now been archived at:

`02_COSMOLOGY/RESEARCH_ARCHIVE/EARTH-2319_YEAR1_SYZYGY_ECLIPSE_SCREEN.csv`

- Commit: `431e80e55716de160adb02c875e9541978498679`
- 24 records: 12 New Moon and 12 Full Moon events.
- Includes event epoch in local days, provisional civil-day label, 22-hour local clock time, Moon ecliptic latitude, geocentric centre separation, apparent angular radii, eclipse-overlap screen and Sun/Moon distances.
- The data were produced from the refined ten-body DOP853 solution using rtol 2.5e-11, atol 2.5e-13 and max_step 0.00004 Gaussian years. Corresponding event times agreed with the baseline run to a maximum of about 0.000360 seconds.
- The civil-day labels assume elapsed day 0 is the start of Day 1; the final calendar epoch convention remains subject to Task 2.
- This is a geocentric geometric screening table. It is not a topocentric visibility catalogue and does not include local contact paths.

The committed Python script `MODEL_B_YEAR1_ECLIPSE_SCREEN.py` is the reproducible generator. The CSV is an archived numerical result from the same integration and screening method. Re-run the script in the repository environment to independently reproduce and compare the output before treating the artifact as a release-grade build.

**Task 3 update:** Year 1 syzygy event dates and first-pass geocentric overlap candidates are now calculated and archived. Local visibility/contact geometry and multi-year eclipse recurrence remain open.


## 13. Corrected Year 1 event epochs — 3D minimum-separation method (2026-12-08)

**This section supersedes the event epochs and times in Sections 11.2–11.3 and the earlier CSV summary in Section 12.** Those earlier epochs were longitude-equality times. They are retained as historical diagnostics, not final syzygy minima.

The event script now uses longitude crossings only to bracket each New/Full Moon, then minimises the true three-dimensional geocentric angular separation. The archived CSV has been replaced with the corrected 24-event table and includes both the longitude-equality seed and the minimum-separation epoch.

- Baseline: 188,237 function evaluations.
- Refined: 376,457 function evaluations.
- Both integrations reach 400 local days and return 24 events.
- Maximum baseline/refined difference in minimum-separation epoch: approximately **0.000659 seconds**.
- The two geocentric partial-overlap candidates remain near elapsed local days **32.632603** and **227.203795**.
- No Full Moon in this first-year screen reaches geocentric umbral overlap.
- These remain geocentric point-mass geometric screens, not surface visibility or contact predictions.

The corrected CSV is the active Year 1 geocentric event table. The older event-time values printed earlier in this document must not be used for clock-time or calendar assignment.
