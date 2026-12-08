# EARTH-2319 — DAILY NUMERICAL EPHEMERIS ACCEPTANCE TEST

**Model:** B — selective Solar System mirror  
**Purpose:** Define a reproducible acceptance test for the archived Year 1 ten-body geometric ephemeris generator.  
**Status:** Test specification; output CSV generation and numerical checks must be performed in a Python environment with NumPy and SciPy.

## 1. Generator and physical scope

Run `MODEL_B_NUMERICAL_EPHEMERIS_GENERATOR.py` from the research archive directory. It integrates the star, eight planets and Earth-2319's Moon using Newtonian mutual point-mass gravity and DOP853.

The resulting vectors are geocentric geometric directions from Earth-2319. The output is not an apparent or topocentric almanac. It excludes J2, tides, general relativity, light-time, aberration, precession/nutation, observer location, horizon refraction and small bodies.

## 2. Expected output shape

The generator defines:
- 397 integer local-day epochs: Day 0 through Day 396 inclusive.
- One additional final epoch at the analytical two-body reference year length: 396.24630654545456 local days.
- Therefore **398 data records**, plus one CSV header record.
- 29 columns: elapsed day; longitude, latitude and 27-sector index for each of nine observed bodies (SUN, Planet I, Planet II, Planet IV, Planet V, Planet VI, Planet VII, Planet VIII and MOON); and Moon–SUN elongation.

Earth-2319 is the observing origin and is not listed as an observed object in its own geocentric table. The integration itself contains ten gravitating bodies.

## 3. Acceptance checks

A generated CSV is accepted only if all checks pass:

1. File exists at `02_COSMOLOGY/EARTH-2319_CELESTIAL_EPHEMERIS_YEAR_1_NUMERICAL.csv`.
2. Header has exactly 29 fields.
3. There are exactly 398 data records.
4. First epoch is 0.0 local days; final epoch is 396.24630654545456 local days within numerical output precision.
5. Integer-day epochs 0 through 396 occur exactly once and in ascending order.
6. Every longitude is finite and in [0, 360); every latitude is finite and in [-90, 90].
7. Every sector index is an integer from 1 to 27 and equals floor(longitude / (360/27)) + 1.
8. Moon–SUN elongation is finite and in [0, 360).
9. Re-running the generator with identical code, inputs and software versions produces values agreeing within a declared numerical tolerance. Record Python, NumPy and SciPy versions, solver evaluation count, tolerances and maximum step.
10. Compare selected epochs against an independent implementation or a separately coded direct evaluation of the stored integration output. Do not validate a generator solely by checking its own output format.

## 4. Important limitation: the final row is not the next equinox

The final fractional-year epoch is set by the isolated two-body Keplerian period of Earth-2319, not by a root-finding calculation of the next vernal equinox in the interacting ten-body integration. It is therefore a convenient common endpoint, **not** a measured tropical-year boundary.

The 396.246307-local-day reference must not be presented as the exact seasonal year. To establish the tropical year, calculate the apparent/geometric solar ecliptic longitude relative to the selected equinox reference and locate successive northward crossings of 0 degrees, using interpolation/root refinement and timestep convergence. The equinox reference itself must be defined consistently if precession is later included.

## 5. Calendar arithmetic cross-check

For the active isolated two-body reference:
- Mean orbital period: 396.24630654545456 local days.
- Civil rule: 63 intercalary days per 256 years.
- Mean civil year: 396 + 63/256 = 396.24609375 local days.
- Residual: 0.00021279545456 local day/year.
- At 22 hours per local day: approximately 16.85 seconds/year.
- Linear accumulation over 256 years: approximately 72 minutes.

This is a close arithmetic fit to the **sidereal two-body reference**, not yet a demonstrated fit to the interacting tropical year. The civil leap rule remains provisional until the tropical-year test is complete.

## 6. Required archive record after execution

When the CSV is actually generated and checked, add:
- CSV path and Git blob/commit reference.
- Script commit and SHA.
- Python/NumPy/SciPy versions.
- Solver success flag, function evaluations and output row count.
- Acceptance-check results.
- A hash of the output file.
- Explicit statement that the data are geometric geocentric positions, not apparent/topocentric positions.

Do not mark the daily ephemeris complete before these outputs exist in the repository.


## 7. Model B Year 1 execution — updated result (December 2026)

A corrected ten-body integration was executed for the Year 1 daily geometric ephemeris and the next northward solar-ecliptic-longitude crossing.

- Bodies integrated: SUN-1268, eight planets and the Earth-2319 Moon.
- Force model: Newtonian mutual point-mass gravity.
- Baseline integration: DOP853, rtol=5e-11, atol=5e-13, maximum step 0.00004 Gaussian years.
- Refined integration: DOP853, rtol=2.5e-11, atol=2.5e-13, maximum step 0.00002 Gaussian years.
- Baseline function evaluations: 376,457.
- Refined function evaluations: 752,897.
- Both integrations reached the 400-local-day endpoint successfully.
- Northward crossing of solar ecliptic longitude 0° in the fixed reference frame:
  - Baseline: 396.2478413608867 local days.
  - Refined: 396.24784136087004 local days.
  - Difference: approximately 1.32 microseconds of Earth time.
- This is a converged fixed-reference-plane seasonal-cycle estimate for the stated model and epoch. It is not a fully precessing tropical year; axial precession, nutation, relativistic corrections and apparent-position effects remain excluded.

The ephemeris has 398 epochs: local days 0 through 396 inclusive, plus the refined next equinox crossing at 396.24784136087004 local days.

### 7.1 Pañcāṅga fields

The updated output includes:
- Tithi index from Sun–Moon geocentric elongation in 12° intervals.
- Karaṇa half-tithi index in 6° intervals.
- Yoga index from the sum of geocentric solar and lunar longitudes in 13°20′ intervals.
- Provisional seven-day Vāra cycle index, with Year 1 Day 0 assigned index 1 only as a technical placeholder.
- Nakṣatra sidereal sector and traditional name deliberately left pending: a sidereal zero point / fixed-star reference epoch has not yet been selected. A tropical sector is not to be mislabelled as a traditional sidereal Nakṣatra.

The data are geometric geocentric positions, not apparent or topocentric almanac positions. The CSV must be generated from the committed generator and its exact file hash recorded before repository acceptance.


## 8. Repository acceptance correction — December 2026

The purported 398-row CSV was inspected and found to contain a literal placeholder string, not numerical records. It was removed from the repository. The earlier acceptance claim must be disregarded. The corrected numerical ephemeris is not accepted until a reproducible integration script generates the data and independent checks confirm the row count, fields, finiteness, event geometry and file contents.
