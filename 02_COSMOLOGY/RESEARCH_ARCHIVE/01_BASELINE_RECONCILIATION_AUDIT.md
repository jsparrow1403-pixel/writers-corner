# EARTH-2319 — BASELINE RECONCILIATION AUDIT

**Status:** OPEN — critical model-input conflicts identified  
**Canon status:** NOT APPROVED  
**Audit scope:** Existing home-galaxy, planetary-data, orbital-elements, lunar, J₂, stability, resonance and calendar reports.  
**Purpose:** Prevent calculations from different model generations from being combined as if they described one physical system.

---

## 1. Executive finding

The repository contains a substantial body of work, including 10,000-year and 100,000-year integrations. However, those reports do not all use the same physical parameters. The most important inconsistency is Earth-2319's radius and mass.

The creator's stated scale is **Earth-2319 diameter = 80% of Earth's diameter**. The selective-scaling Model B agreed in the recent discussion therefore means:

- Earth-2319 radius = 0.8 Earth radii.
- Earth-2319 mass = 0.64 Earth masses as a first-pass same-surface-gravity choice.
- The other seven planets retain approximately the masses and dimensions of their real Solar System analogues.
- The central star is provisionally kept at 1.00 solar mass while the active orbital baseline is reconciled.

The current repository's planetary table instead lists Earth-2319 at 0.94 Earth radii and 0.88 Earth masses. That is a different model and cannot be called the selected Model B.

**Consequence:** The existing 10,000-year and 100,000-year leap + J₂ results are valuable historical model results, but they do not validate the newly selected Model B mass architecture. They must be rerun with the new mass register.

---

## 2. Creator constraints versus provisional AI inputs

| Item | Current interpretation | Authority |
|---|---|---|
| Earth-2319 is smaller than Earth | Diameter ratio 100:80 | Creator-established |
| SUN-1268 is the central star | Keep designation | Creator-established |
| Eight major planets | Mercury/Venus/Earth/Mars/Jupiter/Saturn/Uranus/Neptune analog order | Established project architecture |
| Inner/outer groups | Four inner planets, asteroid belt, four outer planets | Creator-confirmed architecture |
| 22-hour solar day | Retain as the lived local day | Creator-established project constraint |
| 12 civil months | Retain | Creator-established project constraint |
| 396 common local days | Current calendar design | Creator-selected direction in tracker |
| 397-day leap year | Proposed intercalary-day convention; 128-year/31-leap-day rule | Recorded proposal; preserve pending audit |
| 27 equal celestial divisions | Unnamed observation grid | Recorded project direction |
| 27/28 special event concept | Historical 28-member traditions distinguished from a special 28th event | Research framework, not final canon |
| Planet masses, radii, eccentricities, inclinations | Model parameters | AI proposals until creator approval |
| Star mass/luminosity | Keep 1.00 solar mass/luminosity as current baseline pending stellar calibration | AI proposal in existing home-system file |
| Moon mass/orbit, J₂, tides | Must be recalculated after Model B mass decision | AI technical proposals |

---

## 3. Critical numerical conflicts

### 3.1 Earth-2319 radius and mass

The existing `EARTH-2319_PLANETARY_DATA_AND_MOONS.md` lists:
- Mean radius: 5,989 km, approximately 0.94 Earth radii.
- Mass: 0.88 Earth masses.
- Gravity: approximately 0.996 g.

This does not implement an 80%-diameter world.

For the agreed Model B starting model:
- Earth mean radius reference: 6,371.0084 km.
- Earth-2319 radius: 0.8 × 6,371.0084 = **5,096.807 km**.
- Earth-2319 diameter: **10,193.613 km** using mean diameter; equatorial diameter must be separately reported if used.
- Earth-2319 mass: **0.64 Earth masses**.
- Surface gravity ratio: (g'/g = 0.64/(0.8^2) = 1.00).
- Mean density ratio: (ho'/ho = 0.64/(0.8^3) = 1.25).

The earlier 10,205 km figure used 80% of Earth's equatorial diameter. This audit standardises physical comparison to **mean radius/mean diameter** when comparing density and volume. If equatorial diameters are used in a separate table, that convention must be stated.

This density is 25% above Earth's mean density. It is not automatically impossible, but the interior model must demonstrate a plausible iron/silicate distribution, core fraction, mantle composition, heat flow and magnetic dynamo.

### 3.2 Other seven planets

The current project table uses several deliberately reduced masses:
- Planet II: 0.65 Earth masses rather than Venus's approximately 0.815.
- Planet IV: 0.18 Earth masses rather than Mars's approximately 0.10745.
- Planet V: 220 Earth masses rather than Jupiter's approximately 317.83.
- Planet VI: 85 Earth masses rather than Saturn's approximately 95.16.
- Planet VII: 15 Earth masses (close to Uranus).
- Planet VIII: 17 Earth masses (close to Neptune).

Those are custom masses, not strict Model B selective scaling. For Model B, use the real analogue mass as the first reference value for all seven non-Earth planets, then test stability and adjust only when the physical architecture requires it. Any adjustment must be recorded and justified.

### 3.3 Star mass

The repository's home-galaxy/system file uses 1.00 solar mass, 1.00 solar luminosity and approximately 5,770 K. The recent simplified comparison report used 0.98 solar mass and 0.92 solar luminosity. These belong to different assumptions.

**Working reconciliation:** retain 1.00 solar mass and 1.00 solar luminosity for the next baseline build because this is the active repository's established system assumption and makes the current orbital-element table interpretable. A 0.98-solar-mass star may be tested later as a sensitivity case, not mixed into the baseline.

### 3.4 Earth-2319 orbit and year

The active repository's orbital register uses:
- (a = 0.996290) AU.
- (e = 0.0167).
- A 1.00-solar-mass central star.
- A 100-year point-mass model with mean apparent solar-longitude cycle reported near 363.221996 Earth-standard days (396.242177 local 22-hour days).

The recent simplified comparison used 0.989194 AU around a 0.98-solar-mass star to force a 363-day two-body period. That is a separate pre-leap model and must not be used in the active system.

The repository also records a first-year solar-longitude return discrepancy between the first-year N-body trajectory and the earlier 100-year calibration. This discrepancy remains unresolved. Do not change the 0.996290-AU register value or approve the diagnostic 0.996283355861-AU refit until the exact initial state, event definition and integration code are reproduced.

### 3.5 Moon mass and orbital distance

The active lunar model uses:
- Moon mass = 0.0123 Earth masses.
- Lunar semi-major axis ≈376,706 km.
- Mean synodic phase cycle ≈30.25 Earth-standard days = 33 local days.
- Earth-2319 mass in that model = 0.88 Earth masses.

If Earth-2319 mass changes to 0.64 Earth masses, retaining the same 0.0123 Earth-mass Moon changes the satellite-to-primary mass ratio from approximately 1.40% to 1.92%. That is a materially different system.

A same-relative-mass first candidate is:
- Moon mass = 0.0123 × 0.64 = **0.007872 Earth masses**.
- At lunar-like density, its diameter is approximately (0.64^{1/3}) times the real Moon's diameter, about **2,990 km**.
- To preserve a 33-local-day synodic target with a 363.221996-day Earth-standard year, the two-body sidereal lunar period is approximately **27.9244 Earth-standard days**.
- The corresponding first-order two-body semi-major axis is approximately **336,120 km**, using the combined Earth-2319 + Moon mass.

This is a recalculated analytical starting estimate, not a full N-body calibration. It replaces neither the old 376,706-km result nor the old Moon data until a new matched integration is run. The old result remains archived as the 0.88-Earth-mass model.

### 3.6 J₂ and spin

The existing (J_2 approx 0.00122) estimate was derived for the older 0.94-radius / 0.88-mass planet. It must not be transferred unchanged to the 0.8-radius / 0.64-mass Model B planet.

A first-order rotational parameter scales as:
[
q propto rac{omega^2 R^3}{GM}.
]
If the planet retains a 22-hour solar day, and uses (R=0.8R_oplus), (M=0.64M_oplus), then the simple same-structure scaling relative to Earth gives:
[
q'/q_oplus approx (24/22)^2(0.8^3/0.64) approx 0.952.
]
Using Earth's (J_2 approx 1.08263	imes10^{-3}) and assuming the same dimensionless interior response gives a rough first-pass (J_2 approx 1.031	imes10^{-3}).

This is only an analytical estimate. The true (J_2) depends on the interior density profile, elastic response, rotation state and hydrostatic equilibrium. Recompute and sensitivity-test it before using it in the lunar integrator.

### 3.7 Stability and resonance reports

The current 10,000-year leap + J₂ screen uses the older:
- Earth-2319 mass 0.88 Earth masses.
- Moon mass 0.0123 Earth masses.
- Old custom planetary masses.
- (J_2=0.00122).

It reports no sampled close encounters, energy drift around (3.4	imes10^{-10}) in the finer 90-minute run, and a minimum Planet V–VI separation around 7.89 mutual Hill radii.

The 100,000-year report uses the same older physical model, with a 6-hour timestep and energy drift around (1.8	imes10^{-8}). It reports no sampled close encounters, but does not confirm stable 5:2 libration for Planet V–VI; candidate 2:1 angles for Planet VII–VIII circulate.

These are useful historical results for the old model only. Because Model B changes the planet and moon masses, the mutual Hill radii, perturbation strengths, resonance behaviour, lunar orbit and J₂ are all different. Rerun them under the corrected mass register.

### 3.8 Ring, moon and dwarf-planet catalogue

The existing `EARTH-2319_SATELLITES_RINGS_AND_DWARF_PLANETS.md` contains useful candidate designs, but the moons and rings are not yet validated against the corrected Model B masses and Hill spheres. Dwarf planet candidates have proposed sizes but not complete mass/density/orbital-element sets. No ring-particle or moon-moon N-body stability result is currently established by the catalogue alone.

Do not promote these candidates to final values before the new primary-planet model is frozen.

---

## 4. PROVISIONAL MODEL B INPUT REGISTER — VERSION 0.1

### 4.1 Star

| Parameter | Working value | Status |
|---|---:|---|
| Mass | 1.00 solar mass | Existing baseline proposal |
| Luminosity | 1.00 solar luminosity | Existing baseline proposal |
| Spectral class | G2V | Existing baseline proposal |
| Age | 4.6 billion years | Existing rough analogue, not essential to orbital mechanics |
| Multiplicity | Single star | Existing baseline proposal |

### 4.2 Planets

Masses use JPL's current planetary physical parameter table as analogue values. Earth-2319 is custom.

| Order | E-2319 body | Analogue | Mass (Earth masses) | Radius ratio | Working radius |
|---:|---|---|---:|---:|---:|
| 1 | Planet I | Mercury | 0.05527 | 1.000 | Mercury reference |
| 2 | Planet II | Venus | 0.8150 | 1.000 | Venus reference |
| 3 | Earth-2319 | Earth | **0.6400** | **0.800** | **5,096.807 km mean radius** |
| 4 | Planet IV | Mars | 0.10745 | 1.000 | Mars reference |
| 5 | Planet V | Jupiter | 317.83 | 1.000 | Jupiter reference |
| 6 | Planet VI | Saturn | 95.16 | 1.000 | Saturn reference |
| 7 | Planet VII | Uranus | 14.54 | 1.000 | Uranus reference |
| 8 | Planet VIII | Neptune | 17.15 | 1.000 | Neptune reference |

The radii and masses for the seven analogue planets must be copied from one consistent JPL table version. The table above uses mean radii for terrestrial density comparisons and should not be mixed with equatorial radii in a single derived density calculation.

### 4.3 Active orbital architecture to test

The current orbital-element register is retained as the geometric starting proposal:
- Planet I: (a=0.39000) AU, (e=0.020), (i=0.7°), (Omega=35°), (omega=110°), (M_0=35°).
- Planet II: (a=0.70000) AU, (e=0.025), (i=1.1°), (Omega=82°), (omega=245°), (M_0=118°).
- Earth-2319: (a=0.996290) AU, (e=0.0167), (i=0°), (arpi=102°), (M_0=76.1331°).
- Planet IV: (a=1.52000) AU, (e=0.035), (i=1.6°), (Omega=140°), (omega=35°), (M_0=250°).
- Planet V: (a=5.20000) AU, (e=0.045), (i=1.0°), (Omega=210°), (omega=160°), (M_0=75°).
- Planet VI: (a=9.60000) AU, (e=0.035), (i=2.0°), (Omega=260°), (omega=300°), (M_0=190°).
- Planet VII: (a=19.20000) AU, (e=0.050), (i=1.2°), (Omega=320°), (omega=70°), (M_0=320°).
- Planet VIII: (a=30.10000) AU, (e=0.040), (i=1.8°), (Omega=15°), (omega=220°), (M_0=15°).

All angles are degrees. The epoch is Calendar Year 1, Day 1 at the northern vernal equinox, with a proposed geometric Sun longitude of 0°. These elements are first-pass design choices. They must be converted into a single consistent barycentric Cartesian state vector and validated before a new long integration.

### 4.4 Moon candidate for Model B

| Parameter | Candidate value | Status |
|---|---:|---|
| Mass | 0.007872 Earth masses | Scaled mass ratio from Earth-Moon analogue |
| Diameter | ~2,990 km | Same-density first-order estimate |
| Sidereal period | ~27.9244 Earth-standard days | Derived from 33-local-day synodic target |
| Semi-major axis | ~336,120 km | Two-body first-order estimate |
| Eccentricity | To be retuned | Old 0.055 is not automatically transferable |
| Inclination | To be reselected | Old 5.145° belongs to prior model |
| J₂ | ~0.001031 | First-order same-structure estimate only |
| Mean synodic phase | 33 local days at reference epoch | Calendar design target |

---

## 5. WHAT IS CURRENTLY TRUSTWORTHY, HISTORICAL OR OPEN?

| Topic | Status after audit |
|---|---|
| Creator's 80% diameter scale | Creator-established input |
| Model B selective scaling | Selected working architecture; technical revalidation required |
| Eight-planet ordering | Established project architecture |
| SUN-1268 designation | Creator-established |
| One-solar-mass star | Existing baseline proposal; retain provisionally |
| Existing orbital-element geometry | Useful first-pass geometry; must be rerun with new masses |
| 0.996290-AU orbit | Current repository reference proposal; calibration discrepancy remains open |
| 396-day common civil year | Current calendar design |
| 397-day leap year / 128-year cycle | Proposed rule; verify against exact fractional-year model |
| 0.88 Earth-mass / 0.94-radius planet | Historical superseded model for Model B purposes |
| 0.64 Earth-mass / 0.8-radius planet | New Model B candidate |
| 376,706-km Moon | Historical calibration for 0.88 Earth-mass model |
| 336,120-km Moon | New two-body candidate, not yet N-body validated |
| J₂=0.00122 | Historical old-planet estimate |
| J₂≈0.001031 | New analytical estimate; not yet integrated |
| Existing 10,000-year stability result | Historical old-mass-model result |
| Existing 100,000-year resonance screen | Historical old-mass-model result |
| Satellite and ring catalogue | Candidate design, needs recalculation |
| Dwarf planet sizes and regions | Candidate design, needs orbital/mass specification |
| Apparent-sky and sector tables | Historical until baseline and epoch are reproduced |

---

## 6. CRITICAL NEXT ACTIONS

1. Freeze the corrected Model B mass/radius register and all eight planetary analog masses.
2. Recompute all Keplerian periods using the same star GM and each planet's mass.
3. Reproduce the active 0.996290-AU year calibration discrepancy using one shared state-vector input and event definition.
4. Refit the Moon to the 33-local-day mean synodic target under the 0.64 Earth-mass primary.
5. Recompute Earth-2319 J₂ and test a plausible range around the first-order estimate.
6. Run the full star + eight planets + Moon N-body model at multiple timesteps and initial-phase perturbations.
7. Recalculate mutual Hill separations and resonance angles using the corrected masses.
8. Only then add major satellites, rings, dwarf planets and representative asteroid populations.

---

## 7. REFERENCES

### Primary numerical reference
- JPL Solar System Dynamics, Planetary Physical Parameters: https://ssd.jpl.nasa.gov/planets/phys_par.html
  - Use the mean radius, mass, bulk density, sidereal rotation and orbital period columns consistently.
- JPL Horizons manual: https://ssd.jpl.nasa.gov/horizons/manual.html
  - Reference frames, epochs, state vectors, osculating elements and observer ephemerides.
- JPL Horizons API: https://ssd-api.jpl.nasa.gov/doc/horizons.html
  - Reproducible vector, element and observer requests; document time scale, frame and corrections.

### Classification and system architecture
- IAU Resolution 5A/6A (2006): https://www.iau.org/static/resolutions/Resolution_GA26-5-6.pdf
  - Dwarf planet definition and distinction from satellites and small Solar System bodies.
- NASA Solar System: https://science.nasa.gov/solar-system/
  - Planet, satellite, asteroid, comet and Kuiper-belt background.

### Numerical dynamics
- Murray & Dermott, *Solar System Dynamics* (1999).
- Wisdom & Holman (1991), symplectic maps for the N-body problem.
- Rein & Spiegel (2015), IAS15 integrator for gravitational dynamics.

---

## 8. AUDIT DECISION

**Model B is the working architecture from this point forward, but the old numerical stability results are not transferable.** The 0.8-radius / 0.64-mass Earth-2319 and the corrected seven-planet mass set must be used for all future runs.

No naming work begins until the ten completion gates in the companion document are closed or consciously accepted by the creator.

**End of audit.**
