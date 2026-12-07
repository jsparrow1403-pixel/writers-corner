# EARTH-2319 — PLANETARY DATA AND MOONS

**Project:** Writer's Corner  
**Department:** 02 — Cosmology  
**Document status:** ACTIVE WORKING REGISTER — Gate 1  
**Canon status:** Model B selected as working architecture; numerical values remain proposals pending creator review  
**Central star:** SUN-1268  
**Physical reference:** NASA/JPL Solar System Dynamics — Planetary Physical Parameters  
**Data convention:** JPL mean radius for volume/density and escape-velocity calculations; JPL equatorial radius and equatorial gravity reported separately.

> **Model B is now the active construction model.** Earth-2319 has 80% of Earth's mean radius and 64% of Earth's mass. The other seven planets initially retain the mass and size of their real Solar System analogues. Do not mix this register with the historical 0.94-radius / 0.88-mass Earth-2319 model or the earlier custom-reduced giant-planet masses.

---

## 1. GATE 1 — PURPOSE AND COMPLETION CRITERIA

This register establishes the star and physical properties of all eight major planets before the next orbital-stability recalculation.

Gate 1 covers:
- Star mass, luminosity, radius, spectral type and age assumption.
- Planetary classification, mean/equatorial radius, diameter, mass and density.
- Surface gravity and escape velocity.
- Sidereal rotation and axial obliquity.
- The special Earth-2319 scale and gravity calculation.
- A consistent source and unit convention.

Gate 1 does **not** settle:
- Orbital elements, long-term stability or resonance behaviour (Gate 2 and Gate 5).
- Atmospheric composition, climate or surface pressure.
- Internal structure and magnetic dynamo (Gate 3).
- Satellite populations, rings, dwarf planets and small-body masses (Gates 4 and 6–9).

## 2. MODEL B RULES

### 2.1 Selective scaling

Let Earth's mean radius be (R_E=6,371.0084) km and Earth's mass be (M_E=5.97217\times10^{24}) kg, using the JPL physical-parameter table.

Earth-2319 is defined for this working model as:
[
R_{2319}=0.80R_E
]
[
M_{2319}=0.64M_E
]

Therefore:
[
R_{2319}=5,096.80672\text{ km}
]
[
D_{2319}=10,193.61344\text{ km}
]
[
M_{2319}=3.8221888\times10^{24}\text{ kg}
]

The equatorial radius is also scaled by 0.8:
[
R_{eq,2319}=0.8(6,378.1366)=5,102.50928\text{ km}
]
and the equatorial diameter is 10,205.01856 km.

### 2.2 Why 0.64 Earth masses?

Surface gravity at a given radius is:
[
g=\frac{GM}{R^2}
]

Relative to Earth:
[
\frac{g_{2319}}{g_E}=\frac{0.64}{0.80^2}=1
]

So the selected radius/mass combination gives approximately Earth-like surface gravity, before allowing for differences in shape, rotation and internal mass distribution.

Mean density scales as mass divided by volume:
[
\frac{\rho_{2319}}{\rho_E}=\frac{0.64}{0.80^3}=1.25
]

Using JPL's Earth mean density of 5.5134 g/cm³:
[
\rho_{2319}=6.89175\text{ g/cm}^3
]

This is a **25% higher mean density than Earth**. It is a demanding but not automatically impossible geophysical design. Gate 3 must determine whether a plausible iron-rich interior, core fraction, mantle, heat budget and magnetic dynamo can produce it.

### 2.3 What Model B does to the other planets

The seven non-home planets initially keep the physical parameters of their Solar System analogues:
- Planet I — Mercury analogue.
- Planet II — Venus analogue.
- Planet IV — Mars analogue.
- Planet V — Jupiter analogue.
- Planet VI — Saturn analogue.
- Planet VII — Uranus analogue.
- Planet VIII — Neptune analogue.

This is a starting physical register, not a claim that their orbits, atmospheres, moons or histories must be identical to our Solar System. Their masses may be adjusted later only if the full-system dynamical tests demonstrate a need, and any adjustment must be documented.

## 3. SUN-1268 — CENTRAL STAR

| Property | Working value | Status / explanation |
|---|---:|---|
| Stellar class | G2V | Near-solar main-sequence star |
| Mass | 1.000 solar mass | Retained from active repository baseline |
| Mass in kg | ~1.98847 × 10³⁰ kg | Solar reference value |
| Radius | 1.000 solar radius | Working assumption |
| Radius in km | ~695,700 km | Solar reference value |
| Luminosity | 1.000 solar luminosity | Working assumption |
| Effective temperature | ~5,772 K | Solar reference analogue |
| Colour | Yellow-white | Consistent with G-type photosphere |
| Multiplicity | Single star | Keeps planetary architecture simpler |
| Age | ~4.6 billion years | Provisional solar-age analogue |
| Activity | Ordinary mature main-sequence star | No extreme activity assumed |

**Decision:** Retain the one-solar-mass, one-solar-luminosity star from the existing project baseline. The later 0.98-solar-mass comparison is treated as a sensitivity experiment, not the active baseline.

**Caution:** Mass, luminosity, radius and temperature are related by stellar evolution and cannot be selected independently without limit. The values above intentionally use a solar twin as the baseline. If the star's age or composition is later changed substantially, a consistent stellar-evolution model should update all four quantities together.

## 4. MASTER PHYSICAL REGISTER — ALL EIGHT PLANETS

All masses, radii, densities, rotation periods, equatorial gravities and escape velocities for the seven analogue planets are taken from the JPL physical-parameter table. Earth-2319 is calculated from the Model B scale.

| Order / body | Analogue / class | Mean diameter (km) | Equatorial diameter (km) | Mass (Earth masses) | Mass (10²⁴ kg) | Mean density (g/cm³) |
|---|---|---:|---:|---:|---:|---:|
| Planet I | Mercury / rocky | 4,878.8 | 4,881.06 | 0.055274 | 0.330103 | 5.4289 |
| Planet II | Venus / rocky | 12,103.6 | 12,103.6 | 0.814999 | 4.86731 | 5.2430 |
| Earth-2319 | Earth / terrestrial | **10,193.61** | **10,205.02** | **0.640000** | **3.822189** | **6.8917** |
| Planet IV | Mars / rocky | 6,779.0 | 6,792.38 | 0.107447 | 0.641691 | 3.9340 |
| Planet V | Jupiter / gas giant | 139,822 | 142,984 | 317.828361 | 1,898.125 | 1.3262 |
| Planet VI | Saturn / gas giant | 116,464 | 120,536 | 95.160888 | 568.317 | 0.6871 |
| Planet VII | Uranus / ice giant | 50,724 | 51,118 | 14.535738 | 86.8099 | 1.2700 |
| Planet VIII | Neptune / ice giant | 49,244 | 49,528 | 17.147737 | 102.4092 | 1.6380 |

**Radius convention:** Mean radius is the radius of a sphere with the same volume as the planet. Equatorial radius is the radius at the equator. Giant planets are noticeably oblate, so their equatorial and mean diameters are not interchangeable. Density is calculated from total mass and the volume corresponding to mean radius.

### 4.1 Gravity and escape velocity

| Body | Equatorial gravity (m/s²) | Gravity (Earth = 1) | Escape velocity (km/s) | Interpretation |
|---|---:|---:|---:|---|
| Planet I | 3.70 | 0.378 | 4.25 | Low-gravity rocky world |
| Planet II | 8.87 | 0.905 | 10.36 | Near-Earth gravity, dense rocky world |
| Earth-2319 | **~9.80** | **~1.000** | **~10.01** | Earth-like surface gravity, lower escape speed |
| Planet IV | 3.71 | 0.378 | 5.03 | Mars-like low-gravity world |
| Planet V | 24.79 | 2.530 | 60.20 | Gravity quoted at the equatorial reference level; no solid surface |
| Planet VI | 10.44 | 1.065 | 36.09 | Gravity quoted at the equatorial reference level; no solid surface |
| Planet VII | 8.87 | 0.905 | 21.38 | Gravity quoted at the equatorial reference level; no solid surface |
| Planet VIII | 11.15 | 1.138 | 23.56 | Gravity quoted at the equatorial reference level; no solid surface |

The Earth-gravity comparison uses JPL's Earth equatorial gravity of 9.80 m/s². For Earth-2319, the equatorial radius is scaled by 0.8 and mass by 0.64, so the first-order equatorial gravity remains the same. Its escape velocity is lower because escape velocity scales as (sqrt{M/R}), giving (sqrt{0.64/0.80}=0.8944) of Earth's escape velocity.

**Important distinction:** Escape velocity is not the same as atmospheric retention. Atmospheric retention also depends on gas molecular mass, upper-atmosphere temperature, stellar activity, magnetic environment, impacts and geological replenishment. Earth-2319's atmosphere is examined in Gate 3.

## 5. ROTATION AND AXIAL TILT REGISTER

Rotation periods below are sidereal rotation periods: one spin relative to distant stars. A negative sign indicates retrograde rotation relative to the adopted prograde convention. Axial obliquity is measured relative to the perpendicular to the orbital plane.

| Body | Sidereal rotation period | Approx. hours | Axial tilt / obliquity | Spin sense | Working treatment |
|---|---:|---:|---:|---|---|
| Planet I | +58.6462 Earth days | +1,407.51 h | 0.034° | Prograde | Mercury analogue |
| Planet II | −243.018 Earth days | −5,832.43 h | 177.36° | Retrograde | Venus analogue |
| Earth-2319 | **~0.9143591 Earth days** | **21 h 56 min 40.6 s** | **23.44°** | Prograde | 22-hour mean solar day |
| Planet IV | +1.02595676 Earth days | +24.62296 h | 25.19° | Prograde | Mars analogue |
| Planet V | +0.41354 Earth days | +9.92496 h | 3.13° | Prograde | Jupiter analogue |
| Planet VI | +0.44401 Earth days | +10.65624 h | 26.73° | Prograde | Saturn analogue |
| Planet VII | −0.71833 Earth days | −17.23992 h | 97.77° | Retrograde / extreme obliquity | Uranus analogue |
| Planet VIII | +0.67125 Earth days | +16.1100 h | 28.32° | Prograde | Neptune analogue |

The seven analogue planets inherit their reference spin and obliquity as initial physical proposals. They can be changed later if story/world requirements demand it, but changes must be tested against angular-momentum history, satellite tides, seasons and climate.

### 5.1 Earth-2319: 22-hour solar day versus sidereal rotation

The 22-hour day is a **mean solar day**, not the rotation period relative to distant stars. Because Earth-2319 also orbits SUN-1268, its prograde sidereal rotation must be slightly shorter.

Using the active repository's 100-year mean apparent solar-longitude cycle as the first approximation, (P_{year}=363.221996) standard Earth days:

[
\frac{1}{P_{sid}}=\frac{1}{P_{solar}}+\frac{1}{P_{year}}
]

with (P_{solar}=22/24) standard Earth days, giving:
[
P_{sid}\approx0.9143591\text{ days}=21\text{ h }56\text{ min }40.6\text{ s}
]

This is the correct first-order conversion for a prograde planet. The final value will be refined with the actual apparent-solar-day definition and integrated orbit.

### 5.2 Axial tilt and seasons

Earth-2319's 23.44° tilt is retained as a near-Earth starting choice. It provides a familiar seasonal mechanism. The final climate and seasonal severity will also depend on:
- Orbital eccentricity.
- Precession of the rotational axis.
- Atmospheric composition and pressure.
- Ocean heat transport and land distribution.
- Cloud, ice and surface albedo.
- Solar luminosity and stellar activity.

The 27-sector celestial grid is a sky-coordinate framework; it does not determine axial tilt or seasons.

## 6. EARTH-2319 PHYSICAL CONSEQUENCES

### 6.1 Compact but dense terrestrial planet

The selected Model B values imply:
- Mean radius: 5,096.807 km.
- Mean diameter: 10,193.613 km.
- Mass: 3.82219 × 10²⁴ kg.
- Mean density: 6.8917 g/cm³.
- Equatorial surface gravity: approximately 9.80 m/s².
- Escape velocity: approximately 10.01 km/s.

This creates a smaller planet with familiar surface gravity, but it does not create an Earth clone. Lower escape velocity and higher mean density affect atmosphere retention, interior pressure, tectonics and long-term thermal evolution.

### 6.2 Interior implications — first-pass Gate 3 model now available

A 25% density increase over Earth cannot be explained by merely shrinking Earth's materials uniformly. Earth-2319 needs a metal-rich differentiated composition.

The first-pass two-layer screening model uses effective mean densities of 10.5 g/cm³ for the iron-alloy core and 4.2 g/cm³ for the silicate mantle. It requires approximately:
- 65.1% of total mass in the core (about 2.488 × 10²⁴ kg).
- 34.9% of total mass in the mantle (about 1.334 × 10²⁴ kg).
- Core radius about 3,839 km.
- Mantle thickness about 1,258 km before crust.

These are transparent illustrative values, not a pressure-dependent equation-of-state solution. The likely formation route is substantial early mantle stripping, but this remains a hypothesis.

The 22-hour rotation gives a rotational parameter q ≈ 0.00327. This is close to Earth's order of magnitude; J₂ must not be copied from Earth because the interior density profile differs.

A conducting liquid outer core with sustained thermal/compositional convection is a plausible dynamo route. Inner-core size/state, heat budget, tectonic regime, exact field strength and atmospheric escape remain open. The complete first-pass assumptions and calculations are in:
`RESEARCH_ARCHIVE/EARTH-2319_GEOPHYSICAL_MODEL_FIRST_PASS.md`.

### 6.3 Stellar energy at the current orbit

The active orbital register currently places Earth-2319 at (a=0.996290) AU around a one-solar-luminosity star, with (e=0.0167).

At the semi-major axis, the inverse-square irradiance factor is:
[
S/S_E=1/a^2\approx1.00746
]

The orbit-averaged inverse-square factor, including eccentricity, is approximately:
[
\langle S\rangle/S_E=\frac{1}{a^2\sqrt{1-e^2}}\approx1.00760
]

So the first-order mean incident stellar energy is about **0.76% higher than Earth's present solar reference**. This is a geometric flux calculation, not a climate simulation. The orbital baseline itself remains subject to Gate 2's calibration audit.

## 6.4 EARTH-2319 MOON — ACTIVE MODEL B FIRST-PASS REGISTER

The earlier full-system lunar calibration at approximately 376,706 km belongs to the superseded 0.88-Earth-mass model. It is historical and must not be used for active Model B.

The active Model B first-pass analytic lunar values are:

| Property | Working value | Basis |
|---|---:|---|
| Mass ratio to Earth-2319 | 0.0123 | Earth–Moon analogue |
| Mass | 4.7013 × 10²² kg | Calculated from 0.0123 × Earth-2319 mass |
| Mass in Earth masses | 0.007872 | Calculated |
| Mean density | ~3.34 g/cm³ | Lunar-like assumption |
| Mean diameter | ~2,995 km | Mass and density scaling |
| Semi-major axis | ~336,424 km | Two-body solution for 33-local-day synodic target |
| Eccentricity | 0.055 | Working lunar analogue |
| Pericentre | ~317,921 km | a(1−e) |
| Apocentre | ~354,928 km | a(1+e) |
| Sidereal period | ~27.9244 standard days | Synodic/sidereal relation |
| Synodic period | 30.25 standard days = 33 local days | Design target |
| Inclination | ~5.1° to orbital reference plane | Working analogue; plane convention must be maintained |

The orbit is inside the approximate Earth-2319 prograde Hill-sphere screening limit of 629,000 km and comfortably outside the rough fluid Roche limit of about 16,000 km. These are first-pass checks, not a full coupled integration.

The lunar apparent diameter ranges approximately from 0.483° at apocentre to 0.540° at pericentre. SUN-1268's apparent diameter varies approximately from 0.526° at Earth-2319 aphelion to 0.544° at perihelion. The ranges overlap: a total eclipse is possible when the Moon is near pericentre while Earth-2319 is nearer aphelion; an annular eclipse is possible when the Moon is near apocentre. These are geometric possibilities only and still require alignment near a lunar node. This is a geometry screen, not an eclipse ephemeris.

The simple lunar tidal-forcing scale is about 96% of the present Earth–Moon lunar contribution. Actual tide heights depend on ocean basins, coastlines, depth and resonance.

Detailed equations and the satellite/ring architecture are recorded in:
- `RESEARCH_ARCHIVE/EARTH-2319_MOON_SYSTEMS_AND_RING_ARCHITECTURE_FIRST_PASS.md`
- `EARTH-2319_COSMOS_MASTER_BLUEPRINT.md`

## 7. IMPORTANT CORRECTIONS TO THE OLD REGISTER

The former working document used a different physical design:
- Earth-2319: 0.94 Earth radii and 0.88 Earth masses.
- Planet II: 0.65 Earth masses.
- Planet IV: 0.18 Earth masses.
- Planet V: 220 Earth masses.
- Planet VI: 85 Earth masses.

Those are now **historical pre-Model-B values**. They are preserved in:
`RESEARCH_ARCHIVE/HISTORICAL_PLANETARY_DATA_AND_MOONS_PRE_MODEL_B.md`.

The new Model B register uses the analogue masses for all seven non-home planets and 0.64 Earth masses for Earth-2319. Do not carry forward old Hill radii, resonance spacing, lunar calibrations, satellite stability results or J₂ values without recalculation.

## 8. GATE 1 STATUS

| Subtask | Status | Result |
|---|---|---|
| Select working star baseline | COMPLETE — proposal | 1.00 solar mass, luminosity and radius; G2V |
| Establish Model B scale | COMPLETE — proposal | 0.80 Earth radius, 0.64 Earth mass |
| Include all eight planets | COMPLETE — proposal | Mercury through Neptune analogues, Venus included |
| Standardise physical data | COMPLETE — proposal | JPL mean/equatorial radius convention |
| Calculate mass and density register | COMPLETE — proposal | All eight bodies tabulated |
| Calculate gravity and escape velocity | COMPLETE — proposal | All eight bodies tabulated |
| Set spin and obliquity references | COMPLETE — proposal | Analogue values; Earth-2319 sidereal conversion derived |
| Earth-2319 interior first-pass model | COMPLETE — first-pass proposal | Two-layer density screen; full EOS/thermal validation remains open |
| Validate stellar evolution consistency | OPEN — sensitivity check | Solar-twin baseline retained |
| Validate orbital stability with new masses | OPEN — Gates 2 and 5 | Two-year numerical integrity screen only; long-term stability remains open |

**Gate 1 is complete as a consistent reference register, not as final canon or proof of habitability.** The mass/radius inputs are now ready to be passed to Gate 2 and Gate 5. Geophysical and dynamical validation remain separate gates.

## 9. REPRODUCIBLE CALCULATION NOTES

Constants and formulae:
- Gravitational constant: (G=6.67430\times10^{-11}\text{ m}^3\text{ kg}^{-1}\text{ s}^{-2}).
- Earth mass: (5.97217\times10^{24}\) kg.
- Earth mean radius: 6,371.0084 km.
- Earth equatorial radius: 6,378.1366 km.
- Density: (ho=M/(4\pi R_{mean}^3/3)).
- Equatorial gravity approximation: (g_{eq}=GM/R_{eq}^2); JPL's published equatorial gravity is used for the seven analogue planets.
- Escape speed: (v_{esc}=\sqrt{2GM/R_{mean}}).
- Mass in Earth units: (M/M_E).
- Earth-2319's Model B scale: (R/R_E=0.8), (M/M_E=0.64).

The table is intentionally not a complete planetary ephemeris. Orbital periods, semi-major axes, eccentricities, inclinations and angular phases remain in the orbital-element and orbital-period registers and will be reconciled under Gate 2.

## 10. SOURCES AND REFERENCES

### Primary source — planetary physical parameters

1. NASA/JPL Solar System Dynamics, **Planetary Physical Parameters**: https://ssd.jpl.nasa.gov/planets/phys_par.html  
   Used for equatorial radius, mean radius, mass, bulk density, sidereal rotation period, equatorial gravity and escape velocity. JPL defines mean radius as the radius of a sphere with equivalent volume and equatorial gravity as gravitational acceleration at the equator. The page also documents the underlying references for its physical values.

2. NASA/NSSDC, **Planetary Fact Sheet — Metric**: https://nssdc.gsfc.nasa.gov/planetary/factsheet/  
   Independent cross-check for planetary mass, diameter, density, gravity, escape velocity, rotation, axial tilt and orbital reference values.

3. NASA/NSSDC, **Planetary Fact Sheet Notes**: https://nssdc.gsfc.nasa.gov/planetary/factsheet/planetfact_notes.html  
   Used for the definition of obliquity to orbit and the distinction between retrograde Venus rotation and the usual prograde convention.

### Constants and stellar reference

4. NASA/JPL Solar System Dynamics, **Astrodynamic Parameters**: https://ssd.jpl.nasa.gov/astro_par.html  
   Used for the astronomical unit, Julian year, gravitational constant and related standard astrodynamic constants.

5. NASA Sun overview: https://science.nasa.gov/sun/  
   General reference for solar properties and the Sun as a G-type main-sequence star.

### Scope note

These sources provide real Solar System reference measurements and physical definitions. They do not prove that a fictional system with these values will remain stable, that Earth-2319's interior is viable, or that the proposed star's full evolutionary history matches every adopted value. Those questions are addressed in later gates.

---

**End of active planetary physical register.**  
**Next:** Detailed Model B orbital and satellite validation; long-term stability and tropical-year calibration remain open.
