# ARENA AI REVIEW 02 — SYSTEM ARCHITECTURE & PHYSICAL PLAUSIBILITY

**Project:** Writer's Corner — Earth-2319 / SUN-1268  
**Source:** Creator-supplied Arena AI technical red-team report (pasted text attachment)  
**Review date:** 2026-12-09  
**Review status:** ANALYSED — useful architectural audit; several numerical and source-of-truth corrections required  
**Canon status:** No new canon approved. This review does not alter Model B or creator-established worldbuilding.

---

## 1. Executive verdict

Arena provides a useful whole-system checklist: it inventories the eight major planets, asteroid belt, trans-Neptunian reservoir, Moon and ring systems; identifies missing physical inputs; and correctly insists that long-term stability must be demonstrated rather than asserted.

Its central recommendation to retain Model B is reasonable as a working architecture, but its statement that Model B is already "dynamically sound" is stronger than the evidence allows. The repository's orbital elements are explicitly a provisional test configuration. The existing short integrations and diagnostics are not a substitute for the required long-term, reproducible stability campaign.

**Disposition:** retain Arena's architecture inventory, dependency map and red-team questions. Do not adopt its proposed semi-major-axis change, lunar distance, unverified Hill-spacing claims, stability thresholds or time estimate as decisions. Correct its conflicts with the active repository registers.

## 2. Findings retained

### 2.1 Earth-2319 scale and first-order gravity — VERIFIED

The active Model B physical register defines:
- Mass = 0.64 Earth masses.
- Mean radius = 0.80 Earth radii.
- Diameter scale = 80% of Earth's.
- Mean solar day = 22 hours.

The first-order gravity ratio is:

`g/g_E = 0.64 / 0.80^2 = 1.00`

The density ratio is:

`rho/rho_E = 0.64 / 0.80^3 = 1.25`

These calculations are correct. The active planetary register gives mean density approximately 6.8917 g/cm³ (the exact value depends on the adopted Earth reference density; Arena's 6.893 is a close rounding).

**Qualification:** density does not uniquely determine a 50–60% core mass fraction, prove a mantle-stripping history, or guarantee an active dynamo/magnetosphere. Those require an interior-structure and thermal-evolution model. Retain Arena's point as a Gate 3 research question, not a derived fact.

### 2.2 Broad system inventory — USEFUL

Arena's eight-planet inventory and categories are consistent with the project's Solar-System-inspired architecture:
- Planet I / Mercury analogue.
- Planet II / Venus analogue.
- Earth-2319 and its Moon.
- Planet IV / Mars analogue.
- Planet V / Jupiter analogue.
- Planet VI / Saturn analogue and ring-system candidate.
- Planet VII / Uranus analogue.
- Planet VIII / Neptune analogue.
- Main asteroid belt, dwarf planets, Kuiper/trans-Neptunian population and cometary reservoirs.

The active physical register already identifies Venus as Planet II. Keep this inclusion. The physical properties of the seven analogue planets are already registered; their orbital elements and stability remain a separate Gate 2 matter.

### 2.3 Asteroid-belt resonance framework — USEFUL WITH LIMITS

For a Jupiter-analogue at 5.20 AU, the familiar interior 3:1, 5:2 and 2:1 mean-motion resonance locations are approximately 2.50, 2.82 and 3.28 AU. Arena's arithmetic is a reasonable first-pass resonance-location calculation.

These locations do not by themselves prove that all intervening zones are stable for billions of years or that the belt's back-reaction is negligible for every assumed belt population. Belt mass, size distribution, inclinations, eccentricities, dwarf-planet masses and giant-planet perturbations must be specified.

### 2.4 Moon, rings and small bodies — KEEP AS OPEN DEPENDENCIES

Retain Arena's checklist of:
- Moon mass, radius, eccentricity, inclination, node, periapsis, phase and tidal parameters.
- Planetary J2 and spin-axis orientation where relevant.
- Roche limit and density assumptions for rings.
- Hill-sphere limits and satellite stability.
- Shepherd moons, resonant ring structure and ring-particle lifetime.
- Asteroid-belt and trans-Neptunian population mass distributions.

These are dependencies, not permission to invent new body values.

### 2.5 Four-ocean / five-name conflict — CONFIRMED OPEN

The project has an earlier four-ocean target but five established names: Kaal, Paschim, Uttar, Suvarna and Dakhkan Mahasagar. This remains a creator decision. Neither Arena nor this review changes it.

## 3. Critical corrections against active repository records

### 3.1 Arena's inner-system Venus orbit is not the current orbital-register value

Arena uses Venus at approximately 0.723 AU. The active orbital-elements register currently uses Planet II at **0.70000 AU**. The physical register identifies Planet II as the Venus analogue, but the orbital value is a first-pass proposal and not approved canon.

Do not replace 0.70000 AU with 0.723 AU based solely on Arena's report. If the creator later chooses a more literal Solar-System analogue, recalculate all adjacent spacings and the geocentric sky.

### 3.2 Arena's Venus–Earth mutual-Hill calculation is wrong

Arena reports a mutual Hill radius near 0.021 AU and spacing near 13.1 for Venus at 0.723 AU and Earth-2319 at 0.99629 AU. That does not follow from the stated masses when masses are converted from Earth masses to solar masses.

Using the active orbital register (Planet II: 0.814999 Earth masses at 0.70000 AU; Earth-2319: 0.64 Earth masses at 0.996290 AU; star: 1 solar mass), the standard mutual-Hill calculation gives approximately:
- Mutual Hill radius: **0.00961 AU**.
- Separation: **Delta ≈ 30.82**.

For Arena's alternate 0.723 AU Venus orbit, using the same masses, Delta is approximately **28.0**, not 13.1. The report appears to have mishandled the Earth-to-Solar-mass conversion or otherwise used inconsistent inputs.

### 3.3 Full adjacent-pair Hill-spacing check

Using the active provisional orbital-element register and the active physical mass register, with 1 solar mass for SUN-1268:

| Adjacent pair | Mutual-Hill spacing Delta (approx.) |
|---|---:|
| Planet I – Planet II | 59.55 |
| Planet II – Earth-2319 | 30.82 |
| Earth-2319 – Planet IV | 45.85 |
| Planet IV – Planet V | 16.04 |
| Planet V – Planet VI | **7.98** |
| Planet VI – Planet VII | 13.92 |
| Planet VII – Planet VIII | 13.97 |

These are first-pass geometric/analytic values from the current proposed masses and semi-major axes, not a proof of long-term stability. The Planet V–Planet VI pair at approximately 7.98 is the tightest pair and deserves particular scrutiny. Arena's blanket recommendation that every adjacent pair be at least 10 would require a change to that pair or a carefully justified exception; it is not currently satisfied.

### 3.4 Resonance labels need to be attached to the correct pairs

With the current provisional semi-major axes:
- Planet V / Planet VI: (9.60 / 5.20)^(3/2) ≈ **2.506**, a candidate near the 5:2 period ratio.
- Planet VII / Planet VIII: (30.10 / 19.20)^(3/2) ≈ **1.966**, a candidate near the 2:1 period ratio.

Arena's text groups 5:2 and 2:1 as if both were candidates for Planet V–Planet VI. The 2:1 candidate belongs to Planet VII–Planet VIII under the current orbital register. These are approximate period-ratio flags, not confirmed resonant angles or libration.

### 3.5 Calendar / semi-major-axis recommendation is stale

Arena recommends moving Earth-2319 from 0.996290 AU to 0.99628310 AU to match 396.242188 local days. That target is an older calendar comparison and conflicts with the active repository's more recent work.

Current records retain:
- Active provisional semi-major axis: **0.996290 AU**.
- Isolated two-body sidereal orbital period: **396.246307 local 22-hour days**.
- Refined interacting-model fixed-reference solar-longitude seasonal cycle: **396.24784136087004 local days**, with the explicit qualification that it is not yet a complete precessing tropical year.
- Current leap-rule candidate: **57 intercalary days per 230 years**, mean 396.24782608696 local days; creator approval and full tropical-year refinement remain pending.

Therefore Arena's 0.99628310 AU adjustment is **NOT ADOPTED**. Do not change the active orbit to satisfy the obsolete 396.242188-day target.

Also, matching a fixed-reference seasonal cycle is not the same as proving a complete tropical-year match. The latter requires the defined equinox reference and long-term precession treatment.

### 3.6 Moon distance in Arena's closeout checklist is obsolete

Arena's Phase 2 checklist proposes fixing the Moon at 376,706 km. The active repository distinguishes:
- 376,706 km: historical lunar integration associated with the superseded 0.88-Earth-mass / 0.0123-Earth-mass Moon model.
- Approximately 336,425 km: active Model B first-pass two-body value for the 0.64-Earth-mass planet, 0.007872-Earth-mass Moon and 33-local-day synodic target.

The 336,425 km figure is not yet full-system calibrated, but it is the correct active starting point. Arena's instruction to reinstate 376,706 km must be rejected. Preserve that older number only in historical records with its old mass assumptions.

### 3.7 Stellar classification is already a working assumption, not proven uniquely by orbital period

The repository's physical register already defines SUN-1268 as a provisional solar twin: 1 solar mass, 1 solar luminosity, G2V, approximately solar radius and temperature, with a provisional solar-age analogue. Arena's Kepler calculation is consistent with the one-solar-mass assumption but does not independently prove a unique G2V classification from the planet's period alone. Mass, luminosity, radius, temperature, age and composition must remain a mutually consistent stellar model.

### 3.8 Climate conclusions are hypotheses, not outputs of orbital architecture

The 22-hour rotation, axial tilt and land/ocean distribution are relevant climate inputs. They do not, by themselves, establish robust Hadley/Ferrel circulation, Wetland rainfall variability or Wasteland rain-shadow conditions. Those require final topography, ocean layout, atmospheric composition, insolation and at least a reasoned circulation model. Retain as Gate 3 / climate research.

## 4. Stability criteria — retain as proposed diagnostics, not universal pass/fail law

Arena recommends:
- Mutual-Hill spacing targets.
- Laplace–Lagrange secular-mode inspection.
- WHFast / Wisdom–Holman integration.
- Timestep convergence.
- Energy and angular-momentum conservation monitoring.
- MEGNO chaos diagnostics.
- 10,000- and 100,000-year integrations.

These are useful tools, but its numerical thresholds (for example, fixed Delta thresholds, energy/angular momentum tolerances and MEGNO exactly 2.000 ± 0.001) should not be treated as universal physical laws. Acceptance thresholds must be selected for the actual integrator, coordinate convention, timestep, duration, perturbation model and required accuracy. A MEGNO value near 2 is a diagnostic of quasi-periodic behaviour in the tested model, not a standalone guarantee of geological stability.

A 100,000-year run cannot definitively rule out all secular diffusion or establish multi-billion-year stability. Report exactly what duration and model were tested.

The repository contains short diagnostic work and numerical verification records, but the required reproducible long-term stability campaign remains open. Arena's blanket statement that no numerical work exists is too broad; equally, existing short-run work does not close the long-term requirement.

## 5. Audit of Arena's 40.5-hour estimate

Arena estimates 40.5 hours of remaining technical effort. Treat this as a rough task-budget proposal, not a reliable elapsed-time forecast.

The estimate depends on:
- Availability of a working numerical environment and validated scripts.
- Whether all eight planetary masses/elements are frozen.
- Whether the Moon and J2 are integrated explicitly.
- Timestep and output cadence.
- Whether convergence tests require reruns.
- How much of the current repository's prior diagnostics can be reused.
- Hardware performance and debugging.

In particular, a 100,000-year run with the Moon explicitly included may be much more expensive than the same planetary-only run. Conversely, some analytical setup and documentation already exist, so Arena may overcount work already performed. Re-estimate after the input manifest and simulation method are fixed.

## 6. Corrected disposition register

| Arena recommendation / claim | Disposition |
|---|---|
| Retain Model B as working architecture | RETAIN — not final stability approval |
| Earth-2319 gravity and density ratios | RETAIN — arithmetic verified |
| Infer 50–60% core and active dynamo from density | REJECT AS DERIVED; retain as Gate 3 hypothesis |
| Venus at 0.723 AU | ALTERNATIVE ONLY; active orbital register says 0.70000 AU |
| Venus–Earth Delta ≈ 13.1 | REJECT — incorrect mass conversion / inputs |
| Current Venus–Earth Delta ≈ 30.82 | DERIVED from active provisional inputs |
| Planet V–VI Delta ≈ 7.98 | DERIVED; tightest adjacent pair; investigate |
| 5:2 V–VI candidate | RETAIN as unconfirmed period-ratio candidate |
| 2:1 VII–VIII candidate | RETAIN as unconfirmed period-ratio candidate |
| Shift Earth-2319 to 0.99628310 AU | REJECT / stale calendar target |
| 376,706 km as active Moon orbit | REJECT; historical 0.88-mass model |
| 336,425 km as active first-pass Moon orbit | RETAIN provisionally; full-system calibration pending |
| Four oceans vs five names | OPEN creator decision |
| 10k / 100k integrations | RETAIN as outstanding validation work |
| Fixed energy / MEGNO thresholds | RECOMMENDATION ONLY; calibrate to method |
| 40.5-hour completion estimate | ROUGH PLANNING ESTIMATE ONLY |

## 7. Prioritised next actions

1. Freeze a versioned input manifest from the active physical and orbital registers (including star mass, all eight masses, all eight orbital elements, epoch, units and reference plane).
2. Recompute and document all adjacent mutual-Hill spacings; investigate Planet V–Planet VI at Delta ≈ 7.98.
3. Confirm resonance candidates by checking resonant angles/libration, not period ratios alone.
4. Keep Earth-2319 at 0.996290 AU pending a traceable updated seasonal-year and calendar decision.
5. Use 336,425 km as the lunar first-pass starting value; recalibrate with active Model B masses and the chosen perturbation model.
6. Audit ring and small-body assumptions at the appropriate subsystem level; do not simulate every particle unless needed.
7. Run timestep/convergence-tested planetary diagnostics, then 10k/100k-year screens; document exact scope and limitations.
8. Continue the four-versus-five-ocean issue as a creator decision, not a technical agent decision.
9. Keep naming frozen until the technical parameters and sky-coordinate framework are sufficiently stable.

---

**Final red-team conclusion:** Arena's report is valuable as a completeness checklist, but it contains stale calendar/lunar inputs and at least one materially incorrect mutual-Hill calculation. Model B remains the working architecture, not a proven stable final system. No canon changes are authorised by this review.
