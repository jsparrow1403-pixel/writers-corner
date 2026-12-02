# EARTH-2319 — EPHEMERIS DATA ARCHIVE

This folder contains provisional numerical outputs derived from the current Earth-2319 cosmology proposal.

## Files

- [EARTH-2319_396_DAY_GEOMETRIC_EPHEMERIS.csv](EARTH-2319_396_DAY_GEOMETRIC_EPHEMERIS.csv) — 396 daily samples of geometric geocentric ecliptic longitude, latitude and unnamed 27-sector assignments for the star, Moon and seven other planets. Also includes a first-pass solar declination and daylight-duration estimates at selected latitudes.
- [EARTH-2319_27_SECTOR_BOUNDARY_CROSSINGS.csv](EARTH-2319_27_SECTOR_BOUNDARY_CROSSINGS.csv) — 463 approximate interpolated sector-boundary crossing events for the star, Moon and planets from the full-system Year 1 integration.
- [EARTH-2319_YEAR1_LUNAR_PHASE_EVENTS.csv](EARTH-2319_YEAR1_LUNAR_PHASE_EVENTS.csv) — 49 first-pass Year 1 lunar phase events calculated from the calibrated full star + eight planets + Earth-2319 + Moon model.
- [EARTH-2319_YEAR1_PLANETARY_STATIONS_AND_SOLAR_ASPECTS.csv](EARTH-2319_YEAR1_PLANETARY_STATIONS_AND_SOLAR_ASPECTS.csv) — 32 approximate Year 1 planetary stationary points and geocentric solar conjunction/opposition events.

## Data interpretation

- Day 1 sample is at elapsed local day 0, the proposed reference epoch.
- Each subsequent row is one local solar day later (22 hours).
- Earth-standard elapsed time is shown separately.
- Sector IDs are purely numerical labels; no division names are assigned.
- Planetary positions are geometric, not precision apparent positions.
- The original 396-day geometric ephemeris uses a fixed Keplerian two-body Moon model with no solar/planetary perturbations. It is superseded for lunar phase timing by the Year 1 lunar phase event file, which includes the star and all eight planets in the full-system model.
- The sector-boundary crossing file is based on the full-system Year 1 integration sampled every 0.5 Earth day, with linear interpolation between samples. Times are approximate.
- Daylight values use a simplified spherical-planet sunrise geometry with 23.5° axial tilt; terrain, refraction, atmospheric twilight and local horizon are omitted.
- The data are suitable for structural exploration and rough calendar planning, not precision navigation or weather prediction.

## Model and status

All orbital parameters remain PROPOSAL — creator review pending. The dataset must be regenerated if the orbital elements, reference epoch, planet masses, Moon model, axial tilt or calendar design changes.

No celestial configuration is asserted to cause rainfall. Weather correlations, if explored later, must be tested against meteorological mechanisms and records.


The planetary station/aspect table is derived from the first-year full-system integration, sampled every 0.5 Earth day. Stationary times are estimated by interpolating sign changes in apparent geocentric longitude rate. Solar aspects are longitude conjunctions/oppositions; inner-planet conjunctions are not classified as inferior or superior. Times are preliminary and should be refined with a higher-resolution apparent ephemeris.


## Calendar-model revision notice

The existing 396-row daily geometric ephemeris and the Year 1 event datasets were generated using the earlier 363.000-Earth-day / 396-exact-local-day orbital-year model. They remain archived as historical test outputs. The revised proposal uses a mean orbital year of 363.2220167 Earth-standard days (396.2422 local solar days), a 396-day common civil year and a 128-year leap cycle. All event dates, sector crossings, lunar phases, stations, eclipse timings and season boundaries must be regenerated against the revised orbital elements before these CSVs are used as a current almanac. A 397-day leap-year ephemeris will also be required for leap years.


## Revised leap-model numerical reports

- [EARTH-2319_LUNAR_NBODY_RECALIBRATION_100_YEAR_REPORT.md](../EARTH-2319_LUNAR_NBODY_RECALIBRATION_100_YEAR_REPORT.md) — New 100-year full-system point-mass integration for the 0.996290-AU orbit; Moon calibrated near 376,706 km to a 33-local-day mean synodic period; updated node/apsis cycles and first-year lunar/solar sector crossings.
- [EARTH-2319_YEAR1_PLANETARY_STATIONS_AND_ASPECTS_LEAP_MODEL.md](../EARTH-2319_YEAR1_PLANETARY_STATIONS_AND_ASPECTS_LEAP_MODEL.md) — Updated Year 1 geometric planetary stations and conjunction/opposition events.
- [EARTH-2319_LEAP_YEAR_RECALCULATION_AND_SECTOR_CROSSINGS.md](../EARTH-2319_LEAP_YEAR_RECALCULATION_AND_SECTOR_CROSSINGS.md) — First-order derivation and audit history; corresponding values superseded by the 100-year model where available.

The original CSV files listed above remain historical outputs generated under the earlier 363-day orbital model. The new reports are updated calculation records, but the full daily common-year and 397-day leap-year CSV datasets have not yet been regenerated. Do not use the old CSV event dates as the current leap-model almanac.

- [EARTH-2319_YEAR1_LUNAR_PHASE_EVENTS_LEAP_MODEL.md](../EARTH-2319_YEAR1_LUNAR_PHASE_EVENTS_LEAP_MODEL.md) — 49 revised Year 1 New Moon, first-quarter, Full Moon and last-quarter events from the 100-year leap-model integration. This report supersedes the old Year 1 lunar-phase CSV for current design work; a refreshed CSV remains pending.

- [EARTH-2319_YEAR1_LUNAR_PHASE_EVENTS_J2_MODEL.md](../EARTH-2319_YEAR1_LUNAR_PHASE_EVENTS_J2_MODEL.md) — Current first-year 49-event lunar phase table from the 100-year J₂ integration. This supersedes the point-mass-only phase table for current design work; tides and apparent corrections remain pending.


## Revised leap-model geometric test outputs

- [Daily geometric positions, elapsed local-day boundaries 0–397](EARTH-2319_LEAP_MODEL_GEOMETRIC_EPHEMERIS_DAY0_TO397.csv) — 398 snapshots covering the reference epoch, common-year boundary and leap-year end.
- [Unnamed 27-sector crossing events, elapsed local days 0–397](EARTH-2319_LEAP_MODEL_27_SECTOR_CROSSINGS_DAY0_TO397.csv) — 464 crossings detected from 0.05-local-day samples with linear interpolation.
- [First-pass geometric ephemeris and sector-crossing report](../EARTH-2319_FIRST_PASS_GEOMETRIC_EPHEMERIS_AND_SECTOR_CROSSING_TEST.md) — method, event counts, corrections and limitations.

The revised model uses the 100-year J₂ measured mean solar cycle of 363.221992 Earth-standard days (396.242173 local days), Earth-2319 semi-major axis 0.996290 AU, and the 100-year J₂ lunar calibration of 376,706.18 km. The new geometric files are a first-pass Keplerian sky test: they do not replace the time-resolved full-system lunar/J₂ integration and do not yet include apparent-position corrections or a coupled spin-axis precession solution.

**Important correction:** planetary synodic periods describe repeating configurations relative to the star; they are not the time for geocentric longitude to cross the 27 fixed-star sectors. Use the actual longitude-crossing event file for sector ingress/egress.

- [Sector-crossing sampling convergence test](../EARTH-2319_SECTOR_CROSSING_SAMPLING_CONVERGENCE_TEST.md) — compares 0.05, 0.025 and 0.0125-local-day sampling; all crossing counts match in the current geometric model, with maximum event-time difference about 9.42 seconds.

- [Leap-model full-system first-year Moon and star sector crossings](EARTH-2319_LEAP_MODEL_NBODY_FIRST_YEAR_MOON_STAR_SECTOR_CROSSINGS.csv) — 27 first lunar-orbit boundary crossings and 27 annual star-longitude boundary crossings extracted from the 100-year full-system Newtonian point-mass recalibration report. This is a higher-fidelity event source than the constant-period Moon track in the geometric CSV, but it does not provide a complete all-planet crossing catalogue.


## SUN-1268 planetary orbital periods

- [EARTH-2319_PLANETARY_ORBITAL_PERIODS_AND_SYNODIC_CYCLES.md](../EARTH-2319_PLANETARY_ORBITAL_PERIODS_AND_SYNODIC_CYCLES.md) — Keplerian periods for all eight planets, orbital-period ranges across the main asteroid belt, all 28 pairwise synodic estimates, and the requirements for alignment and visibility searches. These are first-pass two-body estimates, not precision event predictions.

- [EARTH-2319_PLANETARY_PERIODS_AND_SYNODIC_CYCLES.csv](EARTH-2319_PLANETARY_PERIODS_AND_SYNODIC_CYCLES.csv) — Machine-readable table of all eight Keplerian orbital periods, 22-hour local-day equivalents, asteroid-belt boundary periods and all 28 pairwise synodic cycles.


## First-year full-system trajectory validation

- [EARTH-2319_YEAR1_NBODY_TRAJECTORY_AND_VALIDATION_REPORT.md](../EARTH-2319_YEAR1_NBODY_TRAJECTORY_AND_VALIDATION_REPORT.md) — first-year SUN-1268 + eight planets + Moon integration with provisional Earth-2319 J₂. The numerical integration is well behaved, but the first geometric solar-longitude return differs from the intended 396.2422-local-day mean-year target. Treat this as a diagnostic run, not a final almanac.
- Companion state-vector and geocentric-sky CSV exports were generated with the report in the working session. They have not yet been committed to this repository; do not mistake the older CSV datasets above for this new N-body output.

**Validation gate:** reconcile the nominal gravitational parameters and osculating Earth-2319 orbit, then run a consistent 100-year integration to distinguish individual annual intervals from the long-term mean. Regenerate the common-year/leap-year apparent ephemeris only after that test passes.
