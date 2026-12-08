# EARTH-2319 — YEAR 1 EPHEMERIS AND SEASONAL-YEAR EXECUTION REPORT

**Model:** B — selective Solar System mirror  
**Status:** Numerical run completed; data-product acceptance pending  
**Canon status:** Calculated proposal; creator review required  
**Epoch:** Proposed Year 1 Day 1 northern vernal equinox, fixed reference frame  
**Force model:** Newtonian mutual point-mass gravity

## 1. Execution

The corrected ten-body model was integrated: SUN-1268, eight planets and the Earth-2319 Moon. The Moon's initial position and velocity were constructed about the Earth–Moon pair barycentre before the complete system was recentered.

Two DOP853 runs were performed through 400 local days:

| Run | Maximum step (Gaussian years) | rtol | atol | Function evaluations |
|---|---:|---:|---:|---:|
| Baseline | 0.00004 | 5e-11 | 5e-13 | 376,457 |
| Refined | 0.00002 | 2.5e-11 | 2.5e-13 | 752,897 |

Both runs completed successfully.

## 2. Seasonal-cycle crossing

The solar geocentric ecliptic longitude was measured in the fixed reference plane. The next northward crossing of 0° after the Year 1 epoch was root-refined.

| Run | Crossing (local 22-hour days) |
|---|---:|
| Baseline | 396.2478413608867 |
| Refined | 396.24784136087004 |
| Difference | 1.67e-11 local day |

The difference corresponds to approximately 1.32 microseconds of Earth time. The refined seasonal-cycle estimate is therefore:

- **396.24784136087004 local days**
- **363.22718791413087 standard Earth days**

This is a converged fixed-reference-plane seasonal cycle for the present Newtonian model. It is not a fully precessing tropical year. The reference equinox and orbital plane are held fixed; axial precession, nutation, GR, J2, tides and apparent-position corrections are excluded.

## 3. Civil leap-rule comparison

Current proposal:
- 63 intercalary days per 256 years.
- Mean civil year = 396.24609375 local days.
- Seasonal-cycle residual = calendar short by 0.00174761087 local day/year, approximately 138.41 seconds/year.

Better simple candidate:
- 57 intercalary days per 230 years.
- Mean civil year = 396.24782608696 local days.
- Residual = approximately 1.21 seconds/year, calendar slightly short.
- Linear accumulated residual over 230 years = approximately 4.64 minutes.

**Recommendation only:** use 57/230 as the next leap-rule candidate. Do not silently promote it to canon. Generate a distributed 230-year leap schedule with an integer accumulator and later assess long-term drift.

## 4. Ephemeris fields

The 398-epoch daily ephemeris schema includes:
- Elapsed local day.
- Geocentric ecliptic longitude, latitude and 27-sector tropical-proxy index for Sun, eight planets and Moon.
- Sun–Moon elongation.
- Tithi index (12° elongation intervals).
- Karaṇa half-tithi index (6° elongation intervals).
- Yoga index (13°20′ divisions of the Sun-plus-Moon longitude sum).
- Provisional Vāra cycle index.
- Nakṣatra sidereal sector and traditional name fields explicitly pending a selected sidereal zero point / fixed-star reference epoch.

**Important:** do not call the tropical-proxy sector a traditional sidereal Nakṣatra. The Nakṣatra coordinate needs a defined stellar reference/ayanāṃśa. The traditional names are retained unchanged, as directed by the creator.

The intended epochs are integer local days 0 through 396 plus the next equinox crossing at 396.24784136087004 local days, for 398 records.

## 5. Three major latitude parallels

Earth-2319's working axial tilt is 23.44°. The three requested parallels are therefore geometrically determined:

- Northern seasonal limit: +23.44°.
- Equator: 0°.
- Southern seasonal limit: −23.44°.

The corresponding polar circles are ±66.56°. All new geographical names remain on hold until the planet's geography, climate and cultural regions are developed. No names are proposed in this report.

## 6. Limitations and next actions

1. Generate the CSV from the corrected integration generator, validate 398 records and 29+ new fields, and record its exact hash in the repository.
2. Select the sidereal reference epoch / zero point before calculating true Nakṣatra sectors and names.
3. Creator review of the proposed 57/230 leap rule.
4. Add precession/nutation and apparent-position effects only if required for the final navigation-grade atlas.
5. Continue eclipse and stability verification separately; this run does not close those workstreams.


## 7. Archived CSV product — committed

The 398-epoch CSV was generated from the refined ten-body dense-output integration and committed at:

- `02_COSMOLOGY/EARTH-2319_CELESTIAL_EPHEMERIS_YEAR_1_NUMERICAL.csv`
- Commit: `249bcbbe13ff00050c69d0f27c23e368316277a3`
- Data rows: 398
- Columns: 35
- Integer epochs: 0 through 396 inclusive
- Final epoch: 396.24784136087004 local days
- Missing values: none
- Geometric positions: Sun, eight planets and Moon relative to Earth-2319
- Derived Pañcāṅga fields: Tithi, Karaṇa, Yoga and a provisional Vāra index
- Nakṣatra sidereal sector/name: explicitly pending the selected sidereal reference epoch

CSV values were generated from the refined DOP853 integration (rtol 2.5e-11, atol 2.5e-13, maximum step 0.00002 Gaussian years; 752,897 function evaluations). The final row is the refined fixed-reference northward equinox crossing, not an apparent/topocentric observation.

Acceptance checks performed in the generation session: 398 rows, 35 columns, finite geometric coordinates, sector indices in 1–27, valid tithi/Karaṇa/yoga ranges, no missing values, and final solar longitude equal to 0° within numerical root tolerance. The CSV is therefore an archived geometric ephemeris product. It is not a navigation-grade apparent almanac.
