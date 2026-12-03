# EARTH-2319 — SOURCE DOCUMENT AUDIT REGISTER

**Status:** INITIAL INVENTORY COMPLETE — LINE-BY-LINE VALIDATION IN PROGRESS  
**Scope:** Files in the main `02_COSMOLOGY` directory as returned by the GitHub repository contents listing.  
**Rule:** Inventory does not mean every line has been independently reproduced. This register distinguishes read, cross-checked, and pending work.

## Audit key

- **READ / TRIAGED:** Document retrieved and its role or major assumptions inspected.
- **CONFLICT FOUND:** At least one material value conflicts with the selected Model B baseline or another report.
- **RECHECK REQUIRED:** Calculations depend on older masses, old orbital conditions or incomplete source inputs.
- **PENDING LINE AUDIT:** Full section-by-section reconciliation still required.
- **HISTORICAL:** Retain for provenance; do not use as current physical input unless explicitly revalidated.

## Critical baseline documents

| File | Initial audit finding | Next action |
|---|---|---|
| `EARTH-2319_HOME_GALAXY_AND_STELLAR_SYSTEM.md` | Uses 1.00-solar-mass star; contains broad galaxy and small-body proposals | Retain as design source; align star and orbital architecture to frozen register |
| `EARTH-2319_PLANETARY_DATA_AND_MOONS.md` | Earth-2319 is 0.94 Earth radii / 0.88 Earth masses; not Model B | Rebuild all eight-planet physical table using consistent JPL reference values |
| `EARTH-2319_ORBITAL_ELEMENTS_AND_EPOCH_REGISTER.md` | Contains current 0.996290-AU reference proposal and designed orbital elements | Convert to exact Cartesian initial state using corrected masses; reproduce year calibration |
| `EARTH-2319_ORBITAL_MECHANICS_CALENDAR_AND_NAVIGATION.md` | Contains 396-day civil calendar, 22-hour day, and 33-local-day lunar design | Separate civil, sidereal, apparent and tropical definitions; reconcile exact year |
| `EARTH-2319_SATELLITES_RINGS_AND_DWARF_PLANETS.md` | Candidate systems lack full Model B satellite/dwarf masses and stability proof | Recalculate Hill/Roche limits, moon masses, orbital periods and ring constraints |
| `EARTH-2319_LEAP_YEAR_AND_SOLAR_DAY_CALIBRATION.md` | 128-year / 31-leap-day proposal; 100-year apparent solar-longitude calibration | Reproduce from archived state vectors and common event definition |
| `EARTH-2319_YEAR1_VS_100YEAR_CALIBRATION_RECONCILIATION.md` | Documents unresolved ~0.57-local-day first-year return discrepancy | Keep as active blocker; do not change registered orbit until reproduced |

## Stability, resonance and lunar reports

| File | Initial audit finding | Next action |
|---|---|---|
| `EARTH-2319_10000_YEAR_STABILITY_SCREEN_LEAP_J2_MODEL.md` | Uses old 0.88M Earth-2319, old moon mass and old custom planet masses | Historical only; rerun under Model B |
| `EARTH-2319_100000_YEAR_RESONANCE_SCREEN_LEAP_J2_MODEL.md` | Same old mass baseline; 5:2 libration not confirmed | Historical only; rerun with multiple phases and finer timestep |
| `EARTH-2319_NBODY_SCREENING_REPORT_10000_YEAR.md` | Earlier generation stability screen | Compare force model and inputs; mark historical |
| `EARTH-2319_RESONANCE_ANGLE_TEST_10000_YEAR.md` | Resonance-angle diagnostic from earlier baseline | Recompute critical angles under Model B |
| `EARTH-2319_RESONANCE_CANDIDATE_ANALYSIS.md` | Candidate resonance discussion | Recalculate with Model B periods and elements |
| `EARTH-2319_LUNAR_NBODY_RECALIBRATION_100_YEAR_REPORT.md` | 376,706-km moon calibration belongs to 0.88M primary | Refit lunar mass and orbit for 0.64M primary |
| `EARTH-2319_J2_INTEGRATION_AND_LUNAR_RECALIBRATION.md` | J2=0.00122 and old planet interior assumptions | Recompute J2, spin pole and satellite response |
| `EARTH-2319_OBLATENESS_AND_TIDAL_SENSITIVITY.md` | J2 and tides estimated for older radius/mass | Rebuild with Model B interior scenarios |
| `EARTH-2319_TIDAL_EVOLUTION_SCENARIOS_AND_LONG_TERM_CALENDAR_SENSITIVITY.md` | Explicit recession-rate scenarios, not derived physical k2/Q | Retain as scenario methodology; choose physical dissipation only after interior/ocean model |
| `EARTH-2319_TIDAL_EVOLUTION_SCENARIO_TEST.md` | Earlier tidal scenario test | Compare with later sensitivity report; reconcile assumptions |

## Calendar, sky and apparent-position reports

| File | Initial audit finding | Next action |
|---|---|---|
| `EARTH-2319_CIVIL_CALENDAR_AND_ASTRONOMICAL_SEASONS.md` | 12-month and 5-season structure | Reconcile civil blocks with exact tropical/apparent year |
| `EARTH-2319_VARIABLE_MONTH_AND_INTERCALATION_MODEL.md` | 2×32 + 8×33 + 2×34 distribution and leap-day model | Recheck month order and 128-year cycle |
| `EARTH-2319_TROPICAL_SIDEREAL_PRECESSION_AND_27_SECTOR_CADENCE.md` | Defines distinctions and sector cadence | Verify reference frame and precession assumptions |
| `EARTH-2319_27_SECTOR_GEOMETRY_AND_REFERENCE_FRAME.md` | Unnamed 27 equal sectors | Preserve unnamed status; rebuild from final apparent ephemeris |
| `EARTH-2319_NAKSHATRA_GRID_AND_CELESTIAL_OBSERVATION_FRAMEWORK.md` | Cultural reference and unnamed grid | Preserve naming deferral; verify geometry only |
| `EARTH-2319_NAKSHATRA_REFERENCE_AND_27_28_FRAMEWORK.md` | 27/28 historical comparison | Maintain distinction between 27 divisions and special 28th event |
| `EARTH-2319_27_PLUS_SPECIAL_28TH_CELESTIAL_DIVISION_MODEL.md` | Special 28th concept | Creator decision remains open; no names assigned |
| `EARTH-2319_CELESTIAL_ATLAS_AND_CONSTELLATIONS.md` | Provisional atlas concept | Rebuild star catalogue for chosen galaxy location |
| `EARTH-2319_CELESTIAL_OBSERVATION_CALENDAR.md` | Event calendar from earlier ephemeris | Recompute after orbital calibration |
| `EARTH-2319_FIRST_PASS_GEOMETRIC_EPHEMERIS_AND_SECTOR_CROSSING_TEST.md` | First-pass geometric ephemeris | Historical; regenerate from final state vectors |
| `EARTH-2319_SECTOR_CROSSING_SAMPLING_CONVERGENCE_TEST.md` | Sampling convergence for geometric crossings | Preserve method; repeat after final ephemeris |
| `EARTH-2319_LEAP_YEAR_RECALCULATION_AND_SECTOR_CROSSINGS.md` | Leap-model crossing tables | Rebuild after calibration gate |
| `EARTH-2319_LUNAR_PHASE_AND_SECTOR_CROSSING_RECALCULATION.md` | Lunar phase/sector crossings | Refit Moon and regenerate |
| `EARTH-2319_YEAR1_LUNAR_PHASE_EVENTS_J2_MODEL.md` | J2 phase events under old Moon | Historical; regenerate |
| `EARTH-2319_YEAR1_LUNAR_PHASE_EVENTS_LEAP_MODEL.md` | Leap-model phase events under old Moon | Historical; regenerate |
| `EARTH-2319_YEAR1_ECLIPSE_OPPORTUNITIES_LEAP_MODEL.md` | Candidate eclipse opportunities | Recompute after lunar and orbital baseline freeze |
| `EARTH-2319_ECLIPSE_GEOMETRY_AND_SEASON_WINDOWS.md` | Eclipse-year and windows | Recalculate geometry and observer visibility |
| `EARTH-2319_YEAR1_PLANETARY_STATIONS_AND_ASPECTS_LEAP_MODEL.md` | Stations/aspects based on prior planetary mass set | Rebuild apparent geocentric positions |
| `EARTH-2319_YEAR1_PLANETARY_27_SECTOR_CROSSINGS_LEAP_MODEL.md` | Planet sector crossings | Rebuild after final apparent ephemeris |
| `EARTH-2319_PLANETARY_ORBITAL_PERIODS_AND_SYNODIC_CYCLES.md` | Orbital periods and synodic cycles from previous mass register | Recalculate with Model B masses and common GM |

## Climate, galaxy and consolidated summaries

| File | Initial audit finding | Next action |
|---|---|---|
| `EARTH-2319_GLOBAL_CLIMATE_AND_MONSOON_FRAMEWORK.md` | Climate framework depends on star flux, axial tilt and geography | Recalculate stellar flux after star/orbit freeze; later couple to geography/ocean model |
| `EARTH-2319_NEARBY_STARS_NEBULAE_AND_GALACTIC_LANDMARKS.md` | Wider-galaxy proposal | Check consistency with galaxy size and chosen galactic coordinates |
| `EARTH-2319_CONSOLIDATED_ORBITAL_AND_APPARENT_SKY_PROGRESS.md` | Summary of earlier progress | Update only after detailed source reports are reconciled |
| `EARTH-2319_YEAR1_NBODY_TRAJECTORY_AND_CALIBRATION_AUDIT.md` | First-year trajectory discrepancy | Keep as active calibration audit |
| `EARTH-2319_YEAR1_NBODY_TRAJECTORY_AND_VALIDATION_REPORT.md` | First-year trajectory under a diagnostic model | Historical validation output; not final almanac |

## Audit execution order

1. Freeze the corrected Model B physical input register.
2. Reconcile star and planet masses/radii against one JPL data version.
3. Resolve orbital period/year calibration and publish one exact state vector.
4. Refit Earth-2319's Moon and J2.
5. Re-run stability and resonance tests.
6. Revalidate satellites and rings.
7. Rebuild asteroid and dwarf-planet populations.
8. Regenerate all sky, calendar and eclipse products.
9. Update the consolidated working summary and tracker.
10. Close the naming-ready audit only when all ten completion gates are satisfied.

**Important:** This is the initial triage register. A file marked "read/triaged" has not necessarily been reproduced line by line. The status must be upgraded only after each equation, table and claim has been checked.
