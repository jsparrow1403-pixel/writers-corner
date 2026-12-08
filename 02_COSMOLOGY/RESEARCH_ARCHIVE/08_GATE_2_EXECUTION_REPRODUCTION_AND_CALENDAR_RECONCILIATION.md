# GATE 2 — EXECUTION REPRODUCTION AND CALENDAR RECONCILIATION

**Model:** B — Solar System mirror with selective Earth-2319 scaling  
**Prepared:** 2026-12-08  
**Status:** Major numerical cross-checks reproduced; final physical/calendar freeze still has explicit limits  
**Canon status:** Research and validation record only. No creator decision is promoted to canon.

## 1. Executive result

The Model B architecture remains coherent as a Solar-System-like working system. This pass reproduced the principal finite-duration numerical screens and corrected two data-method issues:

1. The daily ephemeris generator now samples the 396-day civil year only (elapsed days 0 through 396, 397 rows); the fractional two-body orbital period is retained as metadata, not appended as a non-civil extra row.
2. The Year 1 eclipse screen now uses longitude equality only to bracket each event, then minimises the actual three-dimensional geocentric angular separation. The archived 24-event CSV has been replaced with the corrected event epochs.

The 100-year planetary and two-year Moon-inclusive calculations remain finite-duration Newtonian point-mass screens. They do not prove geological-time stability, formation history, or the behaviour of an interior with realistic J2 and tides.

## 2. Calendar arithmetic reconciliation

### 2.1 Current period quantities

- Model B isolated two-body orbital period: **396.246306545 local days**.
- 63 intercalary days per 256 years: **396.246093750 local days** mean civil year.
- Difference: **0.000212795 local days/year = 18.3855 seconds/year**.
- 57 intercalary days per 230 years: **396.247826087 local days** mean civil year.

The earlier shorthand that the 63/256 difference was about 16.85 seconds/year was an arithmetic error. The corrected value is **18.39 seconds/year**.

The 57/230 rule is 131.29 seconds/year longer than the isolated two-body period. It was previously attractive because it matched a reported fixed-reference seasonal estimate, but the raw ephemeris behind that estimate was invalid and has not been reproduced in this pass. That match therefore cannot be used as evidence.

### 2.2 Decision status

- Keep the 396-day common civil year and the month sum 2×32 + 8×33 + 2×34 unchanged.
- Keep 63/256 as the leading *provisional* leap-rule candidate because it is close to the current isolated orbital period.
- Do not mark 63/256 final until the seasonal-year convention and calculation are independently reproduced.
- Do not promote 57/230; it remains an unverified alternative.
- Keep sidereal orbital year, fixed-reference seasonal cycle, and tropical/apparent solar year as separate quantities.

The target 33-local-day synodic month is a useful calendar design alignment: 12 × 33 = 396 local days. It does not make the synodic month identical to the orbital year.

## 3. Year 1 eclipse event reconciliation

### 3.1 Method

- Ten-body Newtonian point-mass model: SUN-1268, eight planets and Moon.
- DOP853 integration over 400 local days.
- Baseline: max step 0.00008 Gaussian years, rtol 1e-9, atol 1e-11; 188,237 function evaluations.
- Refined: max step 0.00004 Gaussian years, rtol 2.5e-11, atol 2.5e-13; 376,457 function evaluations.
- Both runs found 24 events (12 New Moon, 12 Full Moon).
- Longitude equality was used only as a bracket. A bounded scalar minimisation then found the true minimum 3D geocentric angular separation for each event.
- Maximum corresponding baseline/refined event-time difference: **0.000659 seconds**.

### 3.2 Corrected event findings

The corrected event epochs are in `EARTH-2319_YEAR1_SYZYGY_ECLIPSE_SCREEN.csv`.

- Two New Moon events are geocentric partial-overlap candidates:
  - elapsed local day **32.632603** (civil Day 33), minimum centre separation **0.020171°**;
  - elapsed local day **227.203795** (civil Day 228), minimum centre separation **0.201288°**.
- No other New Moon in the 400-local-day screen has geocentric disk overlap.
- None of the 12 Full Moon events has geocentric umbral overlap in this first-year screen.
- The apparent lunar radius is smaller than the solar radius at both candidate events. These are not central/total solar-eclipse confirmations.
- No local visibility path, contact time, magnitude or settlement-specific prediction is supplied.

The earlier event epochs in the eclipse report and earlier CSV were longitude-equality epochs. They are now historical/superseded values; the corrected CSV is authoritative for this first-pass geocentric minimum-separation screen.

### 3.3 Limitations

This is still not a topocentric eclipse catalogue. Earth-2319 rotation, oblateness/J2, a surface observer, conical shadow contacts, light-time and apparent-position corrections are not included. The absence of a Year 1 lunar-eclipse candidate does not imply lunar eclipses never occur; the lunar node cycle must be followed across multiple seasons.

## 4. Planetary numerical screen — 100 years

An independent local reproduction of the committed Model B input constants and Newtonian acceleration equations was integrated using DOP853:

- Nine bodies: SUN-1268 plus all eight planets.
- Duration: 100 Gaussian years.
- Baseline max step: 0.0015 Gaussian years.
- Refined max step: 0.00075 Gaussian years.
- Both: rtol 1e-11, atol 1e-13.
- Output sampling: 2,001 epochs in this cross-check.
- Baseline evaluations: 806,009.
- Refined evaluations: 1,606,013.

Results:

- Relative energy change: baseline **−5.25×10⁻¹⁴**; refined **+3.26×10⁻¹⁴**.
- Relative angular-momentum change: baseline **1.48×10⁻¹⁴**; refined **1.31×10⁻¹⁴**.
- Closest sampled pair: Planet II–Earth-2319, approximately **0.265556 AU**.
- No sampled collision, ejection or radial orbit crossing occurred during the 100-year interval.
- Maximum baseline/refined difference across sampled osculating semimajor-axis/eccentricity envelope values: approximately **8.49×10⁻¹³** in the units of the compared quantity.

This is a strong numerical-integrity and short-duration orbital screen. It is not a million-year or billion-year stability proof. The repository runner should still be executed in its own Python environment to produce its standard JSON artifact and independently confirm the report.

## 5. Candidate resonance-angle screen

The four documented critical-angle forms were evaluated over the 100-year planetary solution. Their sampled unwrapped angular spans were:

| Candidate critical angle | Sampled span |
|---|---:|
| Planet V–VI 5:2, periapsis type V | 12.12° |
| Planet V–VI 5:2, periapsis type VI | 45.14° |
| Planet VII–VIII 2:1, periapsis type VII | 14.01° |
| Planet VII–VIII 2:1, periapsis type VIII | 17.80° |

All four looked bounded over this 100-year window. **None is declared a confirmed resonance.** A bounded-looking angle over a short interval can be slow circulation. The Planet VII–VIII pair has not completed even one full outer-planet orbit in this interval. Longer integrations, valid resonant-angle analysis and timestep/physical-model refinement are required.

## 6. Moon-inclusive numerical screen — two years

The ten-body Newtonian point-mass model (star, eight planets, Moon) was independently reproduced with DOP853 over two Gaussian years:

- Baseline: max step 0.00008 Gaussian years, rtol 2e-10, atol 2e-12.
- Refined: max step 0.00004 Gaussian years, rtol 5e-11, atol 5e-13.
- Both sampled at 2,001 epochs.

Refined run results:

- Relative energy change: **2.18×10⁻¹⁴**.
- Relative angular-momentum change: **8.12×10⁻¹⁵**.
- Moon remained bound.
- Osculating semimajor axis range: approximately **329,616–337,128 km**.
- Osculating eccentricity range: approximately **0.03761–0.09405**.
- Instantaneous Earth–Moon distance range: approximately **304,005–358,964 km**.
- Baseline/refined lunar envelope differences were negligible at the displayed precision.

The eccentricity range is materially wider than the initial 0.055 value. This does not show immediate instability, but it is a clear reason not to treat the Moon's current osculating elements as a final long-term lunar solution. J2, tidal evolution and longer perturbation cycles remain open.

## 7. Earth-2319 interior, J2 and atmosphere

The creator-established bulk scale remains:
- Radius = 0.80 Earth radii.
- Mass = 0.64 Earth masses.
- Mean density = approximately 6.8917 g/cm³.
- Surface gravity = approximately Earth-like.

This arithmetic is internally consistent, but the density is high and demands a metal-rich differentiated interior. The earlier two-layer core-fraction estimate is not an equation-of-state solution.

Still not validated:
- Pressure-dependent mantle/core equations of state.
- Hydrostatic pressure and density profile.
- Core size/composition and thermal evolution.
- Dynamo sustainability.
- Moment of inertia, flattening and J2.
- Tidal dissipation and atmospheric/volatile retention.

The 22-hour solar day is a creator-established civil/rotation design constraint. The derived sidereal rotation period is approximately 21 h 56 min 40.6 s. No J2 value is invented in this report.

An Earth-like dry-air composition and near-Earth surface pressure would require roughly 0.64 Earth atmospheric mass at the smaller surface area and near-Earth gravity. This remains a proposal, not canon.

## 8. Acceptance board

| Workstream | Current status |
|---|---|
| Star and eight-planet architecture | Stable working baseline; all eight planets retained |
| Earth-2319 size/mass arithmetic | Established; interior physics open |
| 396-day month structure | Arithmetic complete |
| Leap rule | 63/256 leading provisional candidate; seasonal-year reconciliation open |
| Civil-year ephemeris generator | Corrected to 397 daily samples; generated CSV still to be run/inspected |
| Year 1 eclipse screen | 3D minimum epochs calculated; corrected 24-event CSV committed |
| Planetary 100-year screen | Independently reproduced; finite-duration only |
| Candidate resonances | Bounded-looking in 100 years; not confirmed |
| Moon 2-year screen | Independently reproduced; bound, but eccentricity varies materially |
| J2/interior/tides | Open; no fabricated values |
| Satellite families/rings/small bodies | Architectural proposals; not fully integrated |
| Vedic overlay | Framework established; sidereal epoch/zero point pending |
| Naming | Deferred until creator review of a clearly labelled naming-ready proposal |

## 9. What is genuinely left before naming

The cosmos does not need another redesign. The remaining technical work is finite and clearly identified:

1. Run the corrected civil-year ephemeris generator and inspect its 397 rows.
2. Run the committed repository verification and resonance scripts in the repository environment and archive their JSON outputs.
3. Extend the lunar model with a defensible Earth-2319 J2 and tidal assumptions; first solve the interior/figure problem.
4. Reproduce the seasonal-year convention before selecting the final leap rule.
5. Complete a final consistency pass across the master blueprint and archive, then present the physical baseline as a naming-ready proposal.

Topocentric eclipse paths, billion-year stability, full satellite/ring integrations and geological interior evolution are valuable later research, but they need not block the first creator naming review if clearly labelled as future refinements.

**Bottom line:** Model B is sufficiently assembled to stop redesigning the cosmos. The remaining unresolved items are validation limits, not missing planets or missing architecture. Creator approval remains required before any proposal becomes canon.
