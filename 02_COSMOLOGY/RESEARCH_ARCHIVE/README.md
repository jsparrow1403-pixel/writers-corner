# EARTH-2319 COSMOLOGY — RESEARCH ARCHIVE

**Purpose:** Preserve the full reasoning behind the cosmology project so every result can be audited, reproduced, challenged and corrected without losing prior work.

**Status:** ARCHIVE OPEN — consolidated cosmos blueprint assembled; first-pass geophysics, satellite/ring and small-body architecture added; detailed validation remains in progress  
**Canon status:** Research records and proposals only; Creator's Law remains in force.  
**Working architecture direction:** Model B — selective scaling; old 0.88-Earth-mass lunar calibration is historical and not valid for active Model B.

## Why this folder exists

The main `02_COSMOLOGY` directory is the working reference. It should make the current state easy to understand. This archive is the detailed record behind it.

Every archive report should include:
1. The question being answered.
2. Creator-established inputs and design constraints.
3. External scientific references and what each source supports.
4. Definitions, equations, units and constants.
5. Step-by-step derivations.
6. Input tables and reference epoch.
7. Numerical method, integrator, timestep, duration and tolerances.
8. Results, uncertainty and limitations.
9. Conflicts with earlier reports.
10. Decision status: accepted working value, proposal, historical, superseded or unresolved.
11. Reproduction instructions and file locations.
12. What must happen next.

## Archive rules

- Never silently overwrite historical calculations.
- Never call an analytical estimate an N-body simulation.
- Never call a short numerical screen proof of billion-year stability.
- Every numerical output must identify the exact mass set, orbital elements, epoch, force model, timestep and integrator.
- A result from a different model generation must not be blended into the current model.
- All eight planets must appear in every complete planetary register. Venus / Planet II must never be omitted.
- Final astronomical names remain deferred until the physical blueprint is complete.
- Creator approval is required before proposals become canon.

## Archive index

| File | Purpose |
|---|---|
| [01 — Baseline reconciliation audit](01_BASELINE_RECONCILIATION_AUDIT.md) | Explains the conflicting model generations and establishes the corrected Model B starting register |
| [02 — Ten completion gates](02_TEN_COSMOLOGY_COMPLETION_GATES.md) | The ten remaining workstreams from physical architecture to naming-ready atlas |
| [03 — Source and document audit register](03_SOURCE_DOCUMENT_AUDIT_REGISTER.md) | Index of existing cosmology reports and the line-by-line review status |
| [04 — Gate 1 full derivation](04_GATE_1_STAR_AND_PLANETARY_PHYSICS_FULL_DERIVATION.md) | Full equations, source conventions, physical derivations and correction history for SUN-1268 and all eight planets |
| [05 — Gate 2 orbital architecture and first stability screen](05_GATE_2_ORBITAL_ARCHITECTURE_AND_STABILITY_SCREEN.md) | Analytic periods, radial ranges, mutual-Hill spacing, synodic periods, resonance candidates and the corrected calibration status; no verified Model B N-body run claimed |
| [06 — Gate 2 calibration provenance audit](06_GATE_2_CALIBRATION_PROVENANCE_AUDIT.md) | Audits old-vs-Model-B mass conflicts, the unverified 100-year solar-year result, reproducibility gaps and the required calibration protocol |
| [07 — Gate 2 analytic arithmetic reconciliation](07_GATE_2_ANALYTIC_ARITHMETIC_RECONCILIATION.md) | Reconciles the Model B two-body period, calendar difference and diagnostic semi-major axis; explicitly separates arithmetic from unrun numerical validation |
| [Earth-2319 geophysical model — first pass](EARTH-2319_GEOPHYSICAL_MODEL_FIRST_PASS.md) | Two-layer density screen, core/mantle estimates, dynamo feasibility, rotation parameter and atmosphere-mass implications |
| [Moon systems and ring architecture — first pass](EARTH-2319_MOON_SYSTEMS_AND_RING_ARCHITECTURE_FIRST_PASS.md) | Hill-sphere screening for all eight planets, satellite-family architecture and ring constraints |
| [Asteroid, dwarf-planet and comet architecture](EARTH-2319_ASTEROID_DWARF_PLANET_AND_COMET_ARCHITECTURE.md) | Small-body populations, dwarf-planet analogue periods, resonance candidates and formation framework |
| [Model B numerical verification](EARTH-2319_MODEL_B_NUMERICAL_VERIFICATION_REPORT.md) | 100-year nine-body Newtonian planetary screen, two-year ten-body lunar screen, timestep refinement and conservation checks |
| [Model B Year 1 numerical ephemeris generator](MODEL_B_NUMERICAL_EPHEMERIS_GENERATOR.py) | Reproducible ten-body Newtonian integration and daily geocentric coordinate/sector CSV generation |
| [Model B resonance-angle diagnostics](MODEL_B_RESONANCE_ANGLE_DIAGNOSTICS.py) | Rebuilds the nine-body state and evaluates candidate 5:2 and 2:1 critical angles over 100 years; diagnostic only |
| [Model B N-body verification runner](MODEL_B_NBODY_VERIFICATION_RUNNER.py) | Reproduces the 100-year nine-body planetary screen and two-year ten-body lunar screen, with timestep pairs and conservation summaries |
| [Year 1 eclipse geometry screen](EARTH-2319_YEAR_1_ECLIPSE_GEOMETRY_SCREEN.md) | First-year solar/lunar syzygy search, apparent disk overlap, eclipse candidates and limitations |
| [Local stellar neighbourhood and sky model](EARTH-2319_LOCAL_STELLAR_NEIGHBOURHOOD_AND_SKY_MODEL.md) | Statistical 10/25/50 pc stellar census baseline, coordinate framework, population mix and catalogue schema |
| [Satellite orbits and ring limits](EARTH-2319_SATELLITE_ORBITS_AND_RING_LIMITS_MODEL_B.md) | First-pass major moon orbital distances/periods for all outer planets, inner Mars-like moons and fluid Roche-limit ring screens |
| [Celestial atlas and 27-sector framework](EARTH-2319_CELESTIAL_ATLAS_AND_27_SECTOR_FRAMEWORK.md) | 27 equal sectors, proposed special 28th overlay, epoch sky snapshot and navigation/precession rules |
| [Year 1 syzygy/eclipses screen CSV](EARTH-2319_YEAR1_SYZYGY_ECLIPSE_SCREEN.csv) | 24 refined New/Full Moon events, local-time labels and geocentric overlap screening |
| [Final cosmos consistency audit](EARTH-2319_COSMOS_FINAL_CONSISTENCY_AUDIT.md) | Cross-document audit of the Model B star/planet baseline, calendar conflicts, ephemeris/eclipses, stability, Vedic overlay and remaining completion order |
| [Gate 2 execution and calendar reconciliation](08_GATE_2_EXECUTION_REPRODUCTION_AND_CALENDAR_RECONCILIATION.md) | Independent 100-year planetary and two-year lunar numerical reproduction, true 3D Year 1 eclipse epochs, corrected calendar arithmetic, resonance caution and remaining acceptance gates |
| [Task 4 analytical stability screen](EARTH-2319_TASK_4_ANALYTICAL_STABILITY_SCREEN.md) | Adjacent mutual-Hill spacing, Earth-2319 Hill sphere, Moon Roche-limit screen and resonance cautions |
| [Year 1 syzygy/eclipses screening script](MODEL_B_YEAR1_ECLIPSE_SCREEN.py) | Reproducible DOP853 integration, New/Full Moon event root finding, geocentric eclipse overlap screen |
| [Eclipse catalogue and calculation method](EARTH-2319_ECLIPSE_CATALOGUE_AND_CALCULATION_METHOD.md) | Solar/lunar eclipse geometry, total/annular feasibility, first-order node-cycle estimate and numerical event-catalogue workflow |
| [Year 1 ephemeris and seasonal-year execution report](EARTH-2319_YEAR_1_EPHEMERIS_AND_SEASONAL_YEAR_EXECUTION_REPORT.md) | Corrected ten-body integration, timestep refinement, fixed-reference seasonal crossing and leap-rule comparison |
| [Vedic astronomical framework integration](EARTH-2319_VEDIC_ASTRONOMICAL_FRAMEWORK_INTEGRATION.md) | Research-backed adaptation of Vedāṅga Jyotiṣa, Pañcāṅga, tithi, Nakṣatra, yoga, Karaṇa and Siddhānta concepts to the unchanged 396-day / 22-hour Model B calendar; separates historical sources from modern physical calculations |
| [Year 1 interacting ephemeris — 10-day sample](../EARTH-2319_CELESTIAL_EPHEMERIS_YEAR_1_NUMERICAL_10DAY_SAMPLE.csv) | Ten-body Newtonian geocentric longitude sample, Moon phase elongation and sector positions across the year |
| [Celestial motion and station register](../EARTH-2319_CELESTIAL_MOTION_AND_STATION_REGISTER.md) | Year-1 direct/retrograde stationary points from the interacting ten-body geometric ephemeris |



| [Model B input manifest](MODEL_B_INPUT_MANIFEST.json) | Machine-readable star/planet masses, orbital elements, epoch, units and frame for the current initial-state build |
| [Model B initial-state generator](MODEL_B_INITIAL_STATE_GENERATOR.py) | Python source that converts the orbital elements into a barycentric Cartesian state; this is not an N-body integrator |
| [Model B initial Cartesian state](MODEL_B_INITIAL_CARTESIAN_STATE.csv) | Nine-body barycentric positions and velocities generated from the manifest |

## Existing working folder

The main reports remain in `../` (the parent `02_COSMOLOGY` directory). Historical and diagnostic files are retained there until their status is explicitly updated. This archive does not replace them.

## Current authoritative caution

The recent file `EARTH-2319_MODEL_B_SYSTEM_ARCHITECTURE_AND_STABILITY_SCREEN.md` is a simplified comparison from a different baseline. It is **not** the current active orbital model and its 10,000-year run must not be cited as validation of the leap-year/J₂ Model B system. See the reconciliation audit before using any number from it.

## Reference sources

- JPL planetary physical parameters: https://ssd.jpl.nasa.gov/planets/phys_par.html
- JPL Horizons manual: https://ssd.jpl.nasa.gov/horizons/manual.html
- JPL Horizons API: https://ssd-api.jpl.nasa.gov/doc/horizons.html
- IAU 2006 planet and dwarf-planet definition: https://www.iau.org/static/resolutions/Resolution_GA26-5-6.pdf
- NASA Solar System overview: https://science.nasa.gov/solar-system/

**Archive principle:** If a result cannot be traced to its inputs and method, it is not ready to become a reference value.
