# GATE 1 — SUN-1268 AND EIGHT PLANETS: FULL DERIVATION AND AUDIT NOTES

**Status:** Completed reference-register derivation; geophysics and orbital validation remain open  
**Model:** Model B — selective scaling  
**Related active register:** `../EARTH-2319_PLANETARY_DATA_AND_MOONS.md`  
**Historical source preserved:** `HISTORICAL_PLANETARY_DATA_AND_MOONS_PRE_MODEL_B.md`  
**Canon status:** Proposed values only; creator approval remains required.

---

## 1. QUESTION AND RESULT

Gate 1 asks: what are the consistent physical reference properties of SUN-1268 and all eight major planets, after applying the creator's 80%-diameter requirement to Earth-2319 and selecting Model B?

Result:
- SUN-1268 remains a one-solar-mass, one-solar-radius, one-solar-luminosity G2V solar-twin baseline.
- Planet I, Planet II, Planet IV, Planet V, Planet VI, Planet VII and Planet VIII begin with the physical properties of Mercury, Venus, Mars, Jupiter, Saturn, Uranus and Neptune respectively.
- Earth-2319 has 0.8 Earth mean radius and 0.64 Earth mass.
- All eight planets are listed with consistent radius convention, mass, density, gravity, escape speed, spin and axial tilt.
- The old 0.94-radius / 0.88-mass Earth-2319 and custom-reduced outer planet masses are preserved as historical, not silently erased.

This closes the **reference-register construction** part of Gate 1. It does not close Earth-2319 geophysics, atmospheric retention, magnetic dynamo, orbital stability or long-term habitability.

## 2. INPUT AUTHORITY AND TRACEABILITY

### 2.1 Creator-established constraints

| Input | Value | Source of authority |
|---|---|---|
| Central star designation | SUN-1268 | Creator's project decision |
| Number of major planets | Eight | Creator's project architecture |
| Planetary order | Mercury/Venus/Earth/Mars/Jupiter/Saturn/Uranus/Neptune analogue sequence | Creator-approved architecture |
| Earth-2319 diameter ratio | 80% of Earth | Creator's explicit scale decision |
| Working system calendar | 22-hour solar day; 396 common local days; 397th intercalary-day proposal | Existing project records; calendar gate remains open |
| Separate inner/outer planet groups | Four inner planets, asteroid belt, four outer planets | Creator-confirmed architecture |

### 2.2 Model B technical interpretation

Model B is selective, not universal scaling:
- Earth-2319 is scaled to 0.8 Earth radius.
- Its mass is initially set to 0.64 Earth masses to preserve approximately one-Earth surface gravity.
- The other seven planets initially retain analogue physical parameters.

The 0.64 Earth-mass value is an engineering/design choice derived from gravity, not a value directly specified by the creator. It is therefore a proposed model input pending creator review.

### 2.3 JPL data convention

Primary reference: NASA/JPL Solar System Dynamics, Planetary Physical Parameters:
https://ssd.jpl.nasa.gov/planets/phys_par.html

The JPL table distinguishes:
- Equatorial radius.
- Mean radius.
- Mass.
- Bulk density.
- Sidereal rotation period.
- Equatorial gravity.
- Escape velocity.

The active register uses mean radius for spherical volume and density. Equatorial radius is retained separately because rotation makes planets oblate. Equatorial gravity and escape velocity are reported from the JPL reference values for the analogue planets. Earth-2319 values are derived from its selected mass and scaled radius.

A mean radius is not interchangeable with an equatorial radius, particularly for Jupiter and Saturn. This was a source of inconsistency in earlier draft tables.

## 3. EARTH-2319 DERIVATION

### 3.1 Radius and diameter

JPL Earth mean radius:
[
R_E=6,371.0084\text{ km}
]

Creator's diameter ratio is 0.8. Since diameter and radius scale linearly:
[
R_{2319}=0.8R_E
]
[
R_{2319}=0.8\times6,371.0084=5,096.80672\text{ km}
]

Mean diameter:
[
D_{2319}=2R_{2319}=10,193.61344\text{ km}
]

JPL Earth equatorial radius is approximately 6,378.1366 km. Applying the same 0.8 scale:
[
R_{eq,2319}=5,102.50928\text{ km}
]
[
D_{eq,2319}=10,205.01856\text{ km}
]

Both diameters are correct under their stated conventions. The active register must not label one as the other.

### 3.2 Mass and surface gravity

Newton's surface gravity relation:
[
g=\frac{GM}{R^2}
]

For the same gravity ratio as Earth:
[
\frac{g_{2319}}{g_E}=\frac{M_{2319}/M_E}{(R_{2319}/R_E)^2}
]

Set (R_{2319}/R_E=0.8) and (M_{2319}/M_E=0.64):
[
\frac{g_{2319}}{g_E}=\frac{0.64}{0.8^2}=1
]

Using JPL Earth mass (M_E=5.97217\times10^{24}) kg:
[
M_{2319}=0.64M_E=3.8221888\times10^{24}\text{ kg}
]

The resulting first-order gravity is Earth-like. This calculation treats the body as spherical for the mass-radius relation; the final surface gravity map will account for rotation and oblateness when the interior model is built.

### 3.3 Density

For a spherical mean-radius model:
[
\rho=\frac{M}{(4/3)\pi R^3}
]

Relative density:
[
\frac{\rho_{2319}}{\rho_E}=\frac{0.64}{0.8^3}=1.25
]

Using JPL Earth bulk density near 5.5134 g/cm³:
[
\rho_{2319}\approx6.8917\text{ g/cm}^3
]

This is the most important geophysical consequence of Model B. Earth-2319 is not simply a smaller Earth. Its bulk composition or internal distribution must be denser.

### 3.4 Escape velocity

Escape speed from a spherical body:
[
v_{esc}=\sqrt{\frac{2GM}{R}}
]

Relative to Earth:
[
\frac{v_{esc,2319}}{v_{esc,E}}=\sqrt{\frac{0.64}{0.8}}=\sqrt{0.8}\approx0.894427
]

Using Earth's JPL escape velocity near 11.186 km/s:
[
v_{esc,2319}\approx10.005\text{ km/s}
]

Thus Earth-2319 can have Earth-like surface gravity while having lower escape velocity. This matters for long-term atmospheric retention, especially for light gases. It does not alone determine whether the atmosphere survives.

### 3.5 Stellar flux at the active orbital reference

The existing active orbital register has:
- (a=0.996290) AU.
- (e=0.0167).
- (L=1L_\odot) for the provisional solar-twin star.

At semi-major axis:
[
S/S_E=\frac{L/L_\odot}{a^2}=\frac{1}{0.996290^2}\approx1.0074615
]

Orbit-average inverse-square irradiance for a Kepler ellipse:
[
\langle S\rangle/S_E=\frac{L/L_\odot}{a^2\sqrt{1-e^2}}
\approx1.0076020
]

This is approximately 0.76% higher than Earth's reference irradiance. It is not a surface temperature prediction. Atmospheric composition, pressure, cloud cover, albedo, ocean circulation, axial tilt and greenhouse feedbacks dominate the climate response.

## 4. STAR MODEL

The active repository's home-system document already used a one-solar-mass, one-solar-luminosity G2V star. The later 0.98-solar-mass comparison was a separate exploratory model. To avoid mixing generations, this audit retains the established one-solar-mass baseline.

A solar twin is the least disruptive option because:
- It preserves the current orbital calibration framework.
- It keeps stellar flux close to the reference used by existing climate work.
- It avoids inventing a new mass-luminosity relation before it is needed.
- It reduces the number of coupled variables while the planetary model is being corrected.

The values must still be treated as one linked stellar model. A future change to stellar mass, age, metallicity or evolutionary state requires recalculating luminosity, radius, temperature and habitable-zone context together.

## 5. PLANETARY DATA TABLE — WHY THESE VALUES

The seven analogue planets use the JPL table's physical reference data. The active register reports both mean and equatorial diameters so that density calculations and visible shape are not conflated.

| E-2319 body | Analogue | Mass (10²⁴ kg) | Mass (Earth masses) | Mean diameter (km) | Mean density (g/cm³) |
|---|---|---:|---:|---:|---:|
| Planet I | Mercury | 0.330103 | 0.055274 | 4,878.8 | 5.4289 |
| Planet II | Venus | 4.86731 | 0.814999 | 12,103.6 | 5.2430 |
| Earth-2319 | Earth-derived | 3.822189 | 0.640000 | 10,193.61 | 6.8917 |
| Planet IV | Mars | 0.641691 | 0.107447 | 6,779.0 | 3.9340 |
| Planet V | Jupiter | 1,898.125 | 317.828361 | 139,822 | 1.3262 |
| Planet VI | Saturn | 568.317 | 95.160888 | 116,464 | 0.6871 |
| Planet VII | Uranus | 86.8099 | 14.535738 | 50,724 | 1.2700 |
| Planet VIII | Neptune | 102.4092 | 17.147737 | 49,244 | 1.6380 |

### 5.1 Why include Venus explicitly?

Venus is the second planet in the reference order and maps to Planet II. It is included as a full physical row and in all eight-planet totals and future integrations. It is not omitted or treated as a moon or minor body.

### 5.2 Gravity interpretation

For terrestrial planets, the quoted gravity is the surface equatorial reference value. For giant planets, there is no solid surface; gravity is quoted at a conventional reference level near the visible cloud tops/equatorial reference radius. It must not be described as gravity on a rocky surface.

### 5.3 Rotation and obliquity

Sidereal rotation is measured relative to distant stars, not relative to the Sun. Retrograde rotation is represented with a negative period under the chosen sign convention:
- Venus analogue: retrograde.
- Uranus analogue: extreme axial obliquity; its spin orientation is effectively unusual relative to the orbit.
- Other analogues: prograde.

Earth-2319's 22-hour solar day is a solar-day requirement. For a prograde planet orbiting the star, the sidereal rotation period is slightly shorter:
[
\frac{1}{P_{sid}}=\frac{1}{P_{solar}}+\frac{1}{P_{year}}
]

With (P_{solar}=22/24) standard Earth days and (P_{year}=363.221996) standard Earth days:
[
P_{sid}\approx0.9143591\text{ days}
\approx21\text{ h }56\text{ min }40.6\text{ s}
]

The final value must be recomputed from the final apparent solar-day definition after Gate 2.

## 6. WHAT THIS REGISTER DOES NOT PROVE

The table is not an N-body simulation. It does not establish:
- Long-term orbital stability.
- A stable resonant chain.
- Stable moons or rings.
- A viable iron-core size.
- A persistent magnetic field.
- Atmospheric retention over billions of years.
- Plate tectonics or volcanism.
- Surface climate, rainfall, ocean circulation or habitability.
- A fixed axial tilt over geological time.

These are separate work packages. No result should be promoted beyond its evidence.

## 7. REPRODUCIBILITY

Constants:
- (G=6.67430\times10^{-11}\text{ m}^3\text{ kg}^{-1}\text{ s}^{-2}).
- (M_E=5.97217\times10^{24}\text{ kg}).
- (R_{E,mean}=6,371.0084\text{ km}).
- (R_{E,equatorial}=6,378.1366\text{ km}).

Calculation recipes:
1. Earth-2319 radius = 0.8 × Earth mean radius.
2. Earth-2319 mass = 0.64 × Earth mass.
3. Density = mass / (4π × mean radius³ / 3).
4. Gravity = GM / radius²; compare like radius conventions.
5. Escape velocity = square root of (2GM / mean radius).
6. Stellar flux at semi-major axis = luminosity ratio / a².
7. Orbit-average flux = luminosity ratio / (a² × square root of (1 − e²)).
8. Earth-2319 sidereal spin = reciprocal of (1 / solar-day + 1 / orbital-year) for prograde rotation.

The active planetary register is the compact reference. This report is the explanation and audit trail.

## 8. REFERENCES

1. NASA/JPL Solar System Dynamics — Planetary Physical Parameters: https://ssd.jpl.nasa.gov/planets/phys_par.html  
   Primary planetary masses, mean/equatorial radii, density, rotation, equatorial gravity and escape speed.

2. NASA/NSSDC — Planetary Fact Sheet (Metric): https://nssdc.gsfc.nasa.gov/planetary/factsheet/  
   Independent cross-check for planetary physical properties.

3. NASA/NSSDC — Planetary Fact Sheet Notes: https://nssdc.gsfc.nasa.gov/planetary/factsheet/planetfact_notes.html  
   Definitions and notes for obliquity, rotation and physical quantities.

4. NASA/JPL — Astrodynamic Parameters: https://ssd.jpl.nasa.gov/astro_par.html  
   Standard astronomical and physical constants.

5. NASA — The Sun: https://science.nasa.gov/sun/  
   Solar properties and G-type main-sequence reference.

6. NASA — Orbits and Kepler's Laws: https://science.nasa.gov/solar-system/orbits-and-keplers-laws/  
   Orbital geometry and inverse-square context.

---

## 9. DECISION LOG

| Decision | Reason | Status |
|---|---|---|
| Model B selected as working model | User selected Model B as winner | Active project direction |
| Earth-2319 radius = 0.8 Earth | Creator's scale requirement | Creator-established |
| Earth-2319 mass = 0.64 Earth | Preserves approximately Earth surface gravity | Technical proposal |
| Other seven planets retain analogue masses | Keeps a Solar System-like physical baseline | Technical proposal |
| SUN-1268 = 1 solar mass and luminosity | Existing active repository baseline | Provisional working assumption |
| Mean radius used for density | Correct volume-equivalent convention | Technical convention |
| Equatorial radius shown separately | Prevents oblateness confusion | Technical convention |
| Old 0.94R / 0.88M register archived | Preserve provenance without mixing models | Completed archive action |

**Gate 1 deliverable:** A consistent physical reference register for the star and all eight planets.  
**Next gate:** Reconcile orbital elements and the solar-year calibration using this mass register.
