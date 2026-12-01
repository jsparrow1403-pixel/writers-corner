# EARTH-2319 — CONSOLIDATED ORBITAL AND APPARENT-SKY PROGRESS

**Department:** 02 — Cosmology  
**Status:** TECHNICAL WORKING REPORT — PROPOSAL  
**Canon status:** NOT APPROVED — creator review pending  
**Reference system:** SUN-1268 and the current leap-model orbital-element register  
**Purpose:** Consolidate the current planetary-system architecture, numerical checks, orbital-cycle results, 27-sector framework and the newly completed first light-time/apparent-geometry pass.

> **Creator authority:** This report records calculations and technical proposals only. It does not approve or alter canon. Names remain temporary except for creator-designated SUN-1268 and EARTH-2319. Nakshatra/sector names remain deferred.

---

## 1. EXECUTIVE STATUS

The current repository already contains a substantial cosmology model: the eight-planet architecture, a 396-day common civil year and 397-day intercalary year proposal, a 100-year full-system lunar recalibration, a provisional J₂ model, first-year planetary/lunar event tables, long-term numerical screening, and an unnamed 27-sector coordinate framework.

This report brings those strands together and records the next precision layer: a first-order **one-way light-time correction** to planetary geocentric positions at the proposed reference epoch. The resulting snapshot also includes solar elongation, phase angle, illuminated fraction and apparent angular diameter.

The new calculation is a diagnostic snapshot, not a complete apparent ephemeris or visibility almanac. It uses the current orbital-element register's Keplerian initial conditions and does not yet propagate the full N-body/J₂ model through the year.

### Current assessment

- **Planetary architecture:** defined as a proposal; four inner planets and four outer planets, with the main asteroid belt between Planet IV and Planet V.
- **396-day common year:** creator-selected design direction; the mean astronomical year is approximately 396.2422 local days, with a 397-day intercalary-year proposal under the 128-year correction scheme.
- **Moon:** calibrated in the 100-year full-system point-mass model to approximately 376,706 km, with a mean synodic phase cycle near 33 local days; J₂ refinements are recorded separately.
- **27 equal sectors:** working coordinate framework, each 13°20′; all names intentionally deferred.
- **Planetary stability:** encouraging numerical screens exist, but they do not prove geological-time stability.
- **Apparent sky:** first light-time-corrected epoch snapshot now calculated; full-year apparent positions, brightness and local visibility remain open.

---

## 2. CREATOR-ESTABLISHED DESIGN ANCHORS

| Item | Current direction |
|---|---|
| Central star | SUN-1268 |
| Home world | EARTH-2319 |
| Major planets | Eight, all orbiting SUN-1268 |
| System architecture | Four inner planets, asteroid belt, four outer planets |
| Asteroid belt | Proposed main belt at 2.2–3.4 AU |
| Local solar day | 22 hours |
| Common civil year | 396 local solar days |
| Civil months | Two 32-day, eight 33-day and two 34-day months |
| Intercalation | Proposed 397-day leap year within a 128-year correction cycle |
| Mean astronomical year | Approximately 396.2422 local days |
| Regular celestial divisions | 27 equal unnamed sectors, 13°20′ each |
| Special 28th | Separate rare-event idea; trigger not yet defined |

The 27-sector framework is not a claim that real nakshatra traditions consist only of 27 equal star groups. It is a mathematical ecliptic-coordinate grid inspired by the requested Hindu nakshatra reference. Historical 27- and 28-member traditions, unequal star groups, and the creator's rare special-28th concept must remain distinct.

---

## 3. PLANETARY SYSTEM — CURRENT WORKING REGISTER

The current proposed star is a near-solar G2V main-sequence star with 1.00 solar mass and 1.00 solar luminosity. The proposed planetary masses, radii and semi-major axes are recorded in `EARTH-2319_PLANETARY_DATA_AND_MOONS.md`.

| Body | Semi-major axis (AU) | Mass (Earth masses) | Radius (Earth radii) | Group |
|---|---:|---:|---:|---|
| Planet I | 0.39000 | 0.055 | 0.38 | Inner |
| Planet II | 0.70000 | 0.65 | 0.88 | Inner |
| EARTH-2319 | 0.996290 | 0.88 | 0.94 | Inner |
| Planet IV | 1.52000 | 0.18 | 0.56 | Inner |
| Main asteroid belt | 2.2–3.4 | — | — | Divider region |
| Planet V | 5.20000 | 220 | 10.8 | Outer |
| Planet VI | 9.60000 | 85 | 9.4 | Outer |
| Planet VII | 19.20000 | 15 | 3.9 | Outer |
| Planet VIII | 30.10000 | 17 | 4.0 | Outer |

### Mass-corrected isolated two-body period diagnostic

Using the star-plus-planet two-body form of Kepler's third law, with a 1.00-solar-mass star and the listed planet masses:

| Body | Isolated two-body period (Earth-standard days) |
|---|---:|
| Planet I | 88.959978 |
| Planet II | 213.916570 |
| EARTH-2319 | 363.225118 |
| Planet IV | 684.483612 |
| Planet V | 4,329.715589 |
| Planet VI | 10,862.985755 |
| Planet VII | 30,728.393146 |
| Planet VIII | 60,316.543605 |

These are isolated two-body diagnostics, not the measured periods of the interacting eight-planet system. They must not be mixed with the massless/test-particle values in older tables.

**Data consistency flag:** the current planetary-data document also contains an Earth-2319 two-body period printed as 363.225598 days. Recalculation from (a=0.996290) AU, (M_*=1.00,M_\odot), and (m_p=0.88,M_\oplus) gives approximately **363.225118 days**. The 363.225598 entry should be reconciled in the source document during the next consistency edit. The 100-year full-system model's mean apparent solar-longitude cycle, approximately 363.221996 Earth-standard days, is a different observable and should remain separately labelled.

---

## 4. CURRENT NUMERICAL VALIDATION — WHAT THE REPOSITORY RECORDS

### 4.1 Planetary-only 10,000-year screen

The corrected repository report compares two Newtonian point-mass integrations of the star plus eight planets:

| Diagnostic | 1.0-day step | 0.5-day step |
|---|---:|---:|
| Duration | 10,000 years | 10,000 years |
| Integration steps | 3,652,500 | 7,305,000 |
| Maximum relative energy deviation | 3.9185 × 10⁻⁷ | 9.7082 × 10⁻⁸ |

No sampled orbit crossing, close encounter or runaway eccentricity was detected. The finer timestep reduced the energy diagnostic error by about a factor of four. The model excludes the Moon, other satellites, dwarf planets, asteroids, comets, tides, relativistic effects and stellar oblateness. This is a short-term screening result, not proof of long-term stability.

### 4.2 Revised leap + J₂ screens

The suggestion and tracker records also document:
- A 10,000-year leap + J₂ screen using 3-hour and 90-minute steps, with no sampled close encounters and much smaller energy deviations.
- A 100,000-year resonance screen under the leap + J₂ model. Planet V/VI remains near 5:2, but stable libration is unconfirmed; tested Planet VII/VIII angles circulate near 2:1.
- A provisional J₂ value near 0.00122 and a retuned lunar semi-major axis near 376,706.18 km.

These results are separate from the older planetary-only 10,000-year report. Do not merge their diagnostics or imply they are one identical simulation.

### 4.3 Lunar and calendar calibration

The 100-year full-system point-mass model records:
- Mean apparent solar-longitude cycle: approximately 363.221996 Earth-standard days, or 396.242177 local days.
- Mean lunar synodic phase cycle: approximately 30.2499996 Earth-standard days, or 32.9999996 local days.
- Calibrated lunar semi-major axis: approximately 376,706 km.
- Mean geocentric sidereal-longitude cycle: approximately 27.9253 Earth-standard days.

The direct sidereal-longitude mean and the value inferred from mean synodic and solar rates differ slightly. Their averaging definitions and windows still require reconciliation before the lunar sector cadence is locked.

---

## 5. NEW WORK — LIGHT-TIME-CORRECTED APPARENT GEOMETRY AT THE REFERENCE EPOCH

### 5.1 Method

The calculation uses the current shared-epoch orbital elements in `EARTH-2319_ORBITAL_ELEMENTS_AND_EPOCH_REGISTER.md`.

At the observer's reception time (t_r=0):
1. Calculate EARTH-2319's heliocentric position at reception time.
2. Calculate each planet's heliocentric position at an estimated earlier emission time.
3. Iterate the planet's emission time using the one-way light travel time (\Delta t = d/c), where (d) is the planet-observer distance and (c) is the speed of light.
4. Subtract the observer's reception-time position from the planet's retarded position to form the apparent geocentric vector.
5. Derive geocentric ecliptic longitude/latitude, solar elongation, phase angle and illuminated-disc fraction.
6. Calculate apparent angular diameter from the proposed physical radius and retarded geocentric distance.

The illuminated-disc fraction is the geometric fraction of the visible planetary disc illuminated by the star:
[
k = \frac{1+\cos(\alpha)}{2}
]
where (\alpha) is the phase angle at the planet.

The angular diameter is:
[
\delta = 2\arctan\left(\frac{R_p}{d}\right)
]

The calculations use AU, Earth-standard days, the speed of light in AU/day and the proposed planetary radii. The epoch remains the proposed northern vernal-equinox reference instant.

### 5.2 Light-time-corrected epoch snapshot

| Body | Light-time emission offset (hours) | Geocentric distance (AU) | Apparent ecliptic longitude | Latitude | Solar elongation | Phase angle | Illuminated fraction | Angular diameter |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Planet I | −0.084 | 0.6091 | 359.1629° | +0.2445° | 0.8721° | 177.7433° | 0.0004 | 10.9608″ |
| Planet II | −0.173 | 1.2446 | 34.6621° | +0.0598° | 34.6621° | 52.8172° | 0.8022 | 12.4217″ |
| Planet IV | −0.304 | 2.1964 | 37.9331° | −1.0999° | 37.9467° | 23.3522° | 0.9590 | 4.4793″ |
| Planet V | −0.727 | 5.2435 | 79.1287° | −0.8509° | 79.1299° | 10.9116° | 0.9910 | 36.1860″ |
| Planet VI | −1.498 | 10.8071 | 26.7668° | +1.4215° | 26.8017° | 2.5829° | 0.9995 | 15.2812″ |
| Planet VII | −2.696 | 19.4507 | 346.8299° | +0.5023° | 13.1796° | 0.7015° | 1.0000* | 3.5226″ |
| Planet VIII | −3.969 | 28.6366 | 253.1135° | −1.5124° | 106.8805° | 1.8807° | 0.9997 | 2.4540″ |

*Planet VII's illuminated fraction rounds to 1.0000; the unrounded value is slightly below one.

### 5.3 Sector assignment at the epoch

Using the current 27 equal sectors of 13°20′ each and start-inclusive/end-exclusive boundaries:

| Body | Apparent longitude | Sector |
|---|---:|---:|
| Planet I | 359.1629° | 27 |
| Planet II | 34.6621° | 03 |
| Planet IV | 37.9331° | 03 |
| Planet V | 79.1287° | 06 |
| Planet VI | 26.7668° | 03 |
| Planet VII | 346.8299° | 27 |
| Planet VIII | 253.1135° | 19 |

Multiple planets can occupy the same sector. Sector membership is a coordinate label, not a claim of physical proximity or a unique slot.

### 5.4 What the first correction tells us

- The planet's emitted light is delayed by minutes for the inner planets and up to about four hours for Planet VIII.
- At this epoch, the longitude correction is small: approximately 0.001°–0.009° for the tested bodies.
- The correction is not identical for all planets and should be applied before publishing precision sector-crossing times or conjunction dates.
- Planet I is almost aligned with the star from Earth-2319 at this epoch: its elongation is under 1° and its phase angle is near 180°. It is therefore geometrically unfavourable for observation despite its calculated angular diameter.
- Angular diameter, phase and elongation are not enough to determine naked-eye visibility.

### 5.5 Important limits

This first pass:
- Uses the current Keplerian orbital-element register, not a full N-body/J₂ propagated state at each retarded time.
- Corrects the planet's one-way light time but does not include stellar aberration, gravitational deflection, relativistic terms, atmospheric refraction or topocentric parallax.
- Uses the proposed physical radii, which are themselves proposals.
- Does not calculate apparent magnitude because geometric albedos and a selected phase function are not yet specified.
- Does not determine local rise/set times, altitude, extinction, twilight contrast or visibility at a particular latitude/longitude.
- Is one epoch only; it is not a full 396-day or 397-day apparent ephemeris.

---

## 6. VISIBILITY MODEL — REMAINING INPUTS

A usable visibility catalogue needs more than orbital periods or conjunction dates.

| Required quantity | Current status | Next action |
|---|---|---|
| Geocentric apparent longitude/latitude | First light-time-corrected epoch snapshot | Extend to a full-year apparent ephemeris |
| Earth-planet distance | Calculated at the epoch | Recalculate at each ephemeris time |
| Solar elongation | Calculated at the epoch | Track through the year |
| Phase angle / illuminated fraction | Calculated at the epoch | Track through the year |
| Apparent angular diameter | Calculated using proposed radii | Retain as a physical-size diagnostic |
| Geometric albedo | Not specified for planets | Propose/approve albedo ranges or leave brightness unresolved |
| Phase function | Not selected | Choose a documented scattering model |
| Apparent magnitude | Not yet calculated | Calculate only after albedo and phase model are selected |
| Observer latitude/longitude | No global observer grid yet | Define representative observation sites |
| Horizon altitude / terrain | Not specified | Add local horizon masks where geography is available |
| Twilight / sky brightness | Not modelled | Calculate solar depression and twilight conditions |
| Atmospheric extinction / weather | Not modelled | Add climate and atmospheric visibility assumptions |
| Topocentric parallax | Not included | Add after observer locations are fixed |

**Key correction:** a planet can be fully illuminated and still be hard to see if it is close to the star, low over the horizon, intrinsically faint or viewed through a bright/turbulent sky. Conversely, a partly illuminated inner planet may be visible during twilight if its elongation and altitude are favourable.

---

## 7. ALIGNMENT DEFINITIONS — KEEP THEM DISTINCT

The next event search must not treat every use of the word “alignment” as the same geometry.

1. **Geocentric conjunction:** two bodies have nearly equal apparent geocentric ecliptic longitude as seen from Earth-2319.
2. **Geocentric angular conjunction:** two bodies have a small actual angular separation on the sky; this requires longitude and latitude together.
3. **Solar conjunction/opposition:** a planet is near the star's apparent longitude or approximately opposite it on the sky.
4. **Heliocentric longitude alignment:** planets occupy similar heliocentric longitudes around SUN-1268.
5. **Three-dimensional near-collinearity:** the star and planets lie close to a common spatial line in 3D; test with vectors and a stated angular/distance tolerance.

A synodic period predicts recurrence of a relative orbital configuration in a simplified model. It does not guarantee an exact multi-planet straight-line alignment. Any rare alignment claim needs an explicit geometric definition, tolerance, time span and recurrence search.

---

## 8. NAKSHATRA-INSPIRED REFERENCE GRID

The current working grid remains 27 equal divisions:
- Full circle: 360°.
- Number of regular divisions: 27.
- Width: 13°20′ each.
- Labels: Sector 01–Sector 27 only.
- Tropical seasonal longitude and sidereal stellar longitude must be stored separately once the precession model is fixed.
- The rare special 28th remains a separate proposed event, not an extra equal sector.

The grid is a coordinate system. Traditional cultural interpretation may later be built around it, but real rainfall and climate must be explained through atmospheric/oceanic mechanisms and tested records. No causal weather effect is established by the angular divisions themselves.

---

## 9. OPEN GAPS — PRIORITY ORDER

1. **Repair source-data consistency:** reconcile the 363.225598 vs 363.225118 Earth-2319 two-body period entry and ensure all reports refer to the same current orbital-element register.
2. **Apparent ephemeris:** propagate the current full N-body/J₂ model over a common year and calculate retarded positions, not just the Keplerian epoch snapshot.
3. **Brightness:** establish geometric albedo and phase-function assumptions for each planet before calculating apparent magnitudes.
4. **Observer grid:** choose representative latitudes/longitudes and add horizon, altitude, twilight and topocentric parallax.
5. **Conjunction refinement:** distinguish inferior/superior conjunction for inner planets and true angular conjunction from longitude-only conjunction.
6. **Sector catalogue:** regenerate common-year and leap-year sector crossings from the apparent ephemeris, preserving direct/retrograde recrossings.
7. **Reference frame:** complete the fixed stellar sidereal zero point and axial/equinox precession conversion.
8. **Dynamical robustness:** continue phase-ensemble and independent-integrator checks; include major satellites and tides only after their parameters are selected.
9. **Special 28th:** define a measurable trigger and calculate recurrence only after the creator clarifies what kind of event is intended.

---

## 10. SUGGESTION REGISTER ADDITIONS

| ID | Suggestion | Status | Record / next action |
|---|---|---|---|
| SG-COS-065 | Add one-way light-time correction before using planetary geocentric positions for precision sector crossings and conjunctions. | IMPLEMENTED FIRST EPOCH TEST | Current orbital-element register used; one-epoch retarded positions and angular corrections recorded. Full N-body apparent ephemeris pending. |
| SG-COS-066 | Record elongation, phase angle, illuminated fraction, distance and angular diameter as separate apparent-sky quantities. | IMPLEMENTED FIRST EPOCH TEST | All seven non-home planets evaluated at the reference epoch. Full-year curves pending. |
| SG-COS-067 | Do not calculate or claim planetary apparent magnitudes until geometric albedo and phase functions are specified. | OPEN — INPUT REQUIRED | Planetary radii exist; albedos and phase functions do not. |
| SG-COS-068 | Add observer latitude/longitude, horizon, twilight and topocentric parallax before publishing a local visibility calendar. | OPEN — INPUT REQUIRED | Global observer grid and terrain horizon model not yet defined. |
| SG-COS-069 | Keep geometric longitude conjunction, true angular conjunction and heliocentric 3D near-collinearity as separate event classes. | DOCUMENTED | Definitions and required tests recorded in this report; full event search pending. |
| SG-COS-070 | Reconcile the printed Earth-2319 two-body period against a fresh mass-corrected calculation. | OPEN — SOURCE CLEANUP | Formula gives approximately 363.225118 Earth-standard days at the current a and masses; one source table prints 363.225598. |
| SG-COS-071 | Regenerate common-year and leap-year sector crossings using the full apparent N-body/J₂ ephemeris. | NEXT MODEL REQUIREMENT | Current sector catalogues are geometric; light-time correction has only been tested at the reference epoch. |

---

## 11. SOURCE DOCUMENTS IN THIS REPOSITORY

- `EARTH-2319_HOME_GALAXY_AND_STELLAR_SYSTEM.md`
- `EARTH-2319_PLANETARY_DATA_AND_MOONS.md`
- `EARTH-2319_ORBITAL_ELEMENTS_AND_EPOCH_REGISTER.md`
- `EARTH-2319_PLANETARY_ORBITAL_PERIODS_AND_SYNODIC_CYCLES.md`
- `EARTH-2319_NBODY_SCREENING_REPORT_10000_YEAR.md`
- `EARTH-2319_LUNAR_NBODY_RECALIBRATION_100_YEAR_REPORT.md`
- `EARTH-2319_J2_INTEGRATION_AND_LUNAR_RECALIBRATION.md`
- `EARTH-2319_10000_YEAR_STABILITY_SCREEN_LEAP_J2_MODEL.md`
- `EARTH-2319_100000_YEAR_RESONANCE_SCREEN_LEAP_J2_MODEL.md`
- `EARTH-2319_CELESTIAL_OBSERVATION_CALENDAR.md`
- `EARTH-2319_27_SECTOR_GEOMETRY_AND_REFERENCE_FRAME.md`
- `EARTH-2319_NAKSHATRA_REFERENCE_AND_27_28_FRAMEWORK.md`

### Method references
- NASA/JPL Horizons Manual: https://ssd.jpl.nasa.gov/horizons/manual.html
- NASA/JPL Horizons API: https://ssd-api.jpl.nasa.gov/doc/horizons.html
- U.S. Naval Observatory — Astronomical glossary: https://aa.usno.navy.mil/faq/asa_glossary

These references support astronomical methods; they do not validate the fictional system's selected parameters.

---

**End of consolidated working report.**  
**Creator decision required:** none of the new apparent-sky values or proposals become canon until explicitly reviewed and approved.
