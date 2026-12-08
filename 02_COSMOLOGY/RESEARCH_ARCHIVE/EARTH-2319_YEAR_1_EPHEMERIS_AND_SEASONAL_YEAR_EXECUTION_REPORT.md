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


## 7. CSV acceptance correction — December 2026

A repository inspection found that the file previously labelled `EARTH-2319_CELESTIAL_EPHEMERIS_YEAR_1_NUMERICAL.csv` contained a literal placeholder string rather than the claimed numerical records. The file was removed in commit `f37d25c27d7fcfd06044b05d78f3c3add69b6145`.

Therefore, the earlier statement that a 398-row, 35-column numerical CSV had been committed and validated was incorrect. The integration and seasonal-crossing report above remains a reported calculation result, but the raw ephemeris data product is **not currently archived** and must be regenerated from a reproducible integration script before the daily ephemeris task can be considered fully accepted.

No eclipse event dates have been calculated from the invalid placeholder. The eclipse catalogue is currently limited to first-pass physical geometry and a calculation workflow.
