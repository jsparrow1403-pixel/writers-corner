# EARTH-2319 — ORBITAL PERIOD RECONCILIATION AND PLANETARY VISIBILITY GEOMETRY

**Department:** 02 — Cosmology  
**Status:** TECHNICAL REVIEW — FIRST-PASS CALCULATIONS  
**Canon status:** PROPOSAL — creator review pending  
**Central star:** SUN-1268  
**Purpose:** Correct the first-pass period table for planet masses, reconcile the 396-day civil calendar with the mean astronomical year, and establish the geometry required for future alignment and visibility ephemerides.

## 1. EXECUTIVE FINDINGS

1. All eight major planets orbit SUN-1268.
2. The main asteroid belt remains provisionally between 2.2 and 3.4 AU, dividing four inner from four outer major planets.
3. The earlier period table used the simplified massless-planet approximation (P^2=a^3). Since Planet V has a proposed mass of 220 Earth masses and the other planets also have nonzero masses, the two-body relation should include each planet's mass:
   [
   P= T_Jsqrt{\frac{a^3}{1+m_p/M_*}}
   ]
   where (T_J=365.256363004) Earth-standard days, (a) is in AU, (m_p) is the planet's mass and (M_*=1) solar mass.
4. The correction is small for the rocky planets, but measurable for the massive outer planets. These are still isolated two-body periods, not the final osculating periods from a full interacting N-body integration.
5. The current Earth-2319 semi-major axis of 0.996290 AU does not exactly produce the 100-year model's target mean year under the isolated two-body relation. A small orbital-element reconciliation is required.
6. A real planetary alignment search and a reliable apparent-visibility calendar require complete initial orbital elements and time-resolved 3D positions. The current repository contains first-year event summaries but not a complete, verified all-planet state-vector ephemeris.

## 2. MASS-CORRECTED TWO-BODY PERIODS

The current planetary masses and semi-major axes from the planetary register were used. Solar mass conversion: 1 solar mass ≈ 332,946.0487 Earth masses.

| Body | a (AU) | Mass (Earth masses) | Period (Earth days) | 22-hour day units | EARTH-2319 years |
|---|---:|---:|---:|---:|---:|
| Planet I | 0.390000 | 0.055 | 88.959978 | 97.047248 | 0.244917 |
| Planet II | 0.700000 | 0.65 | 213.916570 | 233.363531 | 0.588937 |
| EARTH-2319 | 0.996290 | 0.88 | 363.225118 | 396.245583 | 1.000000 |
| Planet IV | 1.520000 | 0.18 | 684.483612 | 746.709395 | 1.884461 |
| Planet V | 5.200000 | 220 | 4329.715589 | 4723.326097 | 11.920199 |
| Planet VI | 9.600000 | 85 | 10862.985755 | 11850.529915 | 29.907033 |
| Planet VII | 19.200000 | 15 | 30728.393146 | 33521.883432 | 84.598756 |
| Planet VIII | 30.100000 | 17 | 60316.543605 | 65799.865751 | 166.058295 |

These are the periods of the isolated star–planet two-body problems using the currently proposed masses and semi-major axes. Mutual planetary perturbations, relativistic effects, oblateness and time-varying osculating elements are not included.

### Calendar reconciliation

Current 100-year interacting model:
- Mean apparent solar-longitude cycle: 363.221996 Earth-standard days.
- Equivalent 22-hour local days: 396.242177.
- Proposed civil common year: 396 local days.
- Proposed intercalary year: 397 local days.

At (a=0.996290\) AU and (m=0.88\) Earth masses, the isolated two-body period is approximately **363.225118 Earth-standard days**, or **396.245583 local days**. This is about 0.003121 day (4.49 minutes) longer than the measured mean apparent solar-longitude cycle.

To produce the target 363.2220167 Earth-standard-day period in the isolated two-body relation, the Earth-2319 semi-major axis would be approximately **0.99628433 AU** (holding the current star and planet masses fixed). This is only a diagnostic value. Do not change the approved/proposed orbital element automatically: the 100-year model's apparent solar-longitude cycle and the two-body sidereal period are not identical observables. The correct next step is to refit the osculating elements and measure both quantities from the same defined integration and epoch.

**Decision:** retain 0.996290 AU as the current model input pending a controlled refit. Do not silently replace it with the diagnostic 0.99628433 AU.

## 3. SYNODIC PERIODS

For two planets with mean sidereal periods (P_1) and (P_2), the simplified mean synodic interval is:
[
S=\frac{1}{|1/P_1-1/P_2|}
]
The table below uses the mass-corrected isolated two-body periods above. These values are mean relative-longitude recurrences, not exact future conjunction dates.

### Each planet relative to EARTH-2319

| Planet | Approx. repeating relative configuration (Earth days) | Local-day units |
|---|---:|---:|
| Planet I | 117.814821 | 128.525259 |
| Planet II | 520.398012 | 567.706922 |
| Planet IV | 773.899041 | 844.253499 |
| Planet V | 396.486886 | 432.531148 |
| Planet VI | 375.790403 | 409.953167 |
| Planet VII | 367.569980 | 400.985433 |
| Planet VIII | 365.425705 | 398.646223 |

### All 28 planet pairs

| Pair | Synodic interval (Earth days) | 22-hour day units |
|---|---:|---:|
| Planet I – Planet II | 152.292992 | 166.137809 |
| Planet I – EARTH-2319 | 117.814821 | 128.525259 |
| Planet I – Planet IV | 102.248917 | 111.544273 |
| Planet I – Planet V | 90.826126 | 99.083046 |
| Planet I – Planet VI | 89.694511 | 97.848557 |
| Planet I – Planet VII | 89.218268 | 97.329020 |
| Planet I – Planet VIII | 89.091377 | 97.190593 |
| Planet II – EARTH-2319 | 520.398012 | 567.706922 |
| Planet II – Planet IV | 311.161585 | 339.449002 |
| Planet II – Planet V | 225.034775 | 245.492482 |
| Planet II – Planet VI | 218.213687 | 238.051295 |
| Planet II – Planet VII | 215.416196 | 234.999486 |
| Planet II – Planet VIII | 214.677939 | 234.194116 |
| EARTH-2319 – Planet IV | 773.899041 | 844.253499 |
| EARTH-2319 – Planet V | 396.486886 | 432.531148 |
| EARTH-2319 – Planet VI | 375.790403 | 409.953167 |
| EARTH-2319 – Planet VII | 367.569980 | 400.985433 |
| EARTH-2319 – Planet VIII | 365.425705 | 398.646223 |
| Planet IV – Planet V | 813.012556 | 886.922788 |
| Planet IV – Planet VI | 730.513746 | 796.924087 |
| Planet IV – Planet VII | 700.078048 | 763.721507 |
| Planet IV – Planet VIII | 692.340423 | 755.280462 |
| Planet V – Planet VI | 7199.095947 | 7853.559214 |
| Planet V – Planet VII | 5039.843475 | 5498.011064 |
| Planet V – Planet VIII | 4664.552153 | 5088.602348 |
| Planet VI – Planet VII | 16803.184071 | 18330.746259 |
| Planet VI – Planet VIII | 13249.152993 | 14453.621447 |
| Planet VII – Planet VIII | 62640.970669 | 68335.604367 |

These pairwise intervals are useful for planning conjunction/opposition searches. They do not prove that all planets will align simultaneously. A multi-planet alignment is a higher-dimensional coincidence and must be tested against the actual orbital phases, eccentricities, inclinations and perturbations.

## 4. ASTEROID-BELT ORBITAL PERIODS

The belt has no single orbital period. Using the same isolated two-body formula:
- Inner edge, 2.2 AU: approximately 1,191.88 Earth-standard days.
- Outer edge, 3.4 AU: approximately 2,289.90 Earth-standard days.

Objects throughout the belt occupy different semi-major axes and therefore have different periods. Mean-motion resonances with Planet V and other planets may create gaps, concentrations and long-term structure. Resonance locations should be calculated after the giant planets' masses and orbital elements are fixed.

## 5. PLANETARY VISIBILITY FROM EARTH-2319

Visibility is not determined by orbital period alone. The relevant quantities are geocentric apparent angular separation from SUN-1268 (elongation), distance, illuminated phase, apparent brightness, ecliptic latitude, observer latitude, local horizon and twilight.

### 5.1 Inner planets: maximum elongation estimate

For circular, coplanar orbits, the maximum elongation of an inner planet is approximately:
[
\epsilon_{max}=\arcsin(a_p/a_E)
]
Using the current semi-major axes:
- Planet I: approximately **23.1°**.
- Planet II: approximately **44.7°**.

These are idealised circular-orbit estimates. Eccentricity and orbital inclination make actual greatest elongations vary from apparition to apparition. Inner planets never reach opposition and are best sought around greatest eastern or western elongation.

### 5.2 Outer planets

Planet IV and Planets V–VIII are outside EARTH-2319's orbit. Their principal observing geometries include:
- **Conjunction:** near SUN-1268 in the sky; usually lost in stellar glare.
- **Opposition:** opposite SUN-1268 in the sky; generally well placed for night observation.
- **Quadrature:** approximately 90° from SUN-1268; useful for evening or morning viewing.

The exact dates must be calculated from geocentric positions. An outer planet's opposition is not automatically its closest possible approach or brightest possible appearance; eccentricity and orbital geometry matter.

### 5.3 What is needed for an actual visibility calendar

For each planet and observation date:
- Geocentric apparent right ascension and declination.
- Apparent ecliptic longitude and latitude.
- Angular elongation from SUN-1268.
- Earth–planet distance.
- Planet–star distance and illuminated fraction.
- Planet radius, albedo and phase function for apparent magnitude.
- Observer latitude/longitude, local horizon, twilight and atmospheric extinction.

The first global sky calendar should state a reference observing location or provide a grid of representative latitudes. A single global “visible/not visible” answer is not physically adequate because the planet's altitude and twilight conditions depend on location.

## 6. ALIGNMENT DEFINITIONS — REQUIRED BEFORE SEARCHING

The word “alignment” must not be used without specifying the geometry:

1. **Geocentric conjunction:** two bodies have nearly the same apparent direction from EARTH-2319.
2. **Geocentric opposition:** their apparent directions differ by approximately 180°.
3. **Ecliptic-longitude grouping:** several planets have similar geocentric ecliptic longitudes; they can still have different latitudes and angular separations.
4. **Heliocentric same-side alignment:** several planet–star position vectors point in similar directions from SUN-1268.
5. **Three-dimensional near-collinearity:** the bodies' 3D position vectors lie close to a common line under a defined perpendicular-distance or angular tolerance.

A sky “parade” is often an apparent grouping along the ecliptic, not a literal straight line in three-dimensional space. The final search should report both the apparent sky separation and the heliocentric 3D geometry.

### Data required for a long-term search

For every planet at one common reference epoch:
- Semi-major axis.
- Eccentricity.
- Inclination.
- Longitude of ascending node.
- Argument of periapsis.
- Mean anomaly or an equivalent initial position/velocity vector.
- Mass.

Also required: a stated time span, numerical integrator, step-size/convergence test and alignment tolerance. The current repository's first-year station/conjunction/opposition summary is useful as a preliminary event list, but it is not enough to reconstruct a long-term all-planet alignment search.

## 7. EXISTING FIRST-YEAR EVENTS

The current file [EARTH-2319_YEAR1_PLANETARY_STATIONS_AND_ASPECTS_LEAP_MODEL.md](EARTH-2319_YEAR1_PLANETARY_STATIONS_AND_ASPECTS_LEAP_MODEL.md) records first-year geometric stations and solar conjunction/opposition events from the earlier 100-year point-mass integration.

These events can guide the first sky-observation almanac, but they must be regenerated after the orbital-element reconciliation and then corrected for apparent positions. The event table's longitude conjunctions are not all true minimum angular-separation events in 3D.

## 8. NAKSHATRA / 27-SECTOR CONNECTION

The 27 equal sectors remain fixed in the chosen sidereal reference frame. Planetary positions change with time and are recorded against those divisions.

For each body, the final ephemeris must record:
- Sidereal longitude and sector number.
- Tropical longitude and current precession offset.
- Geocentric apparent longitude and latitude.
- Retrograde/direct status for apparent geocentric motion.
- Conjunction/opposition and other relevant aspects.
- Crossing time into and out of each sector.

The 28th special occurrence remains a separate, creator-designed event concept. Candidate triggers may involve a defined planetary configuration, but no trigger or recurrence interval should be selected until a reproducible long-term event search exists.

## 9. NEXT ACTIONS

1. Publish a complete osculating-element table for all eight planets at one shared epoch.
2. Refit Earth-2319's semi-major axis so the chosen sidereal and apparent/tropical year definitions are both explicitly satisfied.
3. Run a full-system N-body integration with documented numerical convergence.
4. Export time-resolved state vectors for all planets and the Moon.
5. Calculate exact geocentric conjunctions, oppositions, greatest elongations and stationary points.
6. Calculate apparent magnitudes and visibility windows for representative latitudes.
7. Search for multi-planet sky groupings and heliocentric 3D near-alignments under explicit tolerances.
8. Overlay the apparent positions and sector crossings on the unnamed 27-sector reference grid.
9. Only after these tests, investigate candidate recurrence conditions for the special 28th occurrence.

## 10. SOURCES

- NASA, Planetary Alignments and Planet Parades — distinguishes apparent sky lineups from physical spatial alignments and discusses observing constraints: https://science.nasa.gov/solar-system/skywatching/planetary-alignments-and-planet-parades/
- Hong Kong Observatory, Apparent Motion of Planets Explained — conjunction, opposition and elongation definitions: https://my.weather.gov.hk/en/education/astronomy-and-time/astronomy/00405-apparent-motion-of-planets-explained.html
- National Astronomical Observatory of Japan, Glossary on Celestial Phenomena — stationary points, conjunction, greatest elongation and opposition: https://eco.mtk.nao.ac.jp/koyomi/faq/phenomena.html.en
- OpenStax Astronomy, Laws of Planetary Motion: https://openstax.org/books/astronomy/pages/3-1-the-laws-of-planetary-motion

These sources support real astronomical definitions. All Earth-2319 parameters and results remain proposals pending creator review.

**End of technical review.**
