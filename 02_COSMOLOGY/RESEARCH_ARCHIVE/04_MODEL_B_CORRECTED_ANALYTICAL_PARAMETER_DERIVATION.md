# MODEL B — CORRECTED ANALYTICAL PARAMETER DERIVATION (VERSION 0.1)

**Status:** ANALYTICAL BASELINE PROPOSAL — NOT YET DYNAMICALLY VALIDATED  
**Applies to:** Eight-planet architecture using existing orbital-element geometry as a starting hypothesis  
**Star:** SUN-1268, provisionally 1.00 solar mass  
**Critical distinction:** This report performs analytical calculations only. It does not claim a new N-body integration.

---

## 1. PURPOSE AND INPUTS

This report translates the selected Model B concept into one consistent preliminary physical register.

### 1.1 Model B rule

- Earth-2319 radius = 0.8 Earth mean radius.
- Earth-2319 mass = 0.64 Earth masses.
- The other seven planets use the mass and radius of their real Solar System analogues as first-pass values.
- SUN-1268 remains 1.00 solar mass and 1.00 solar luminosity as the existing system baseline.
- Existing orbital elements are retained as a geometric starting configuration only. They are not yet certified stable under the new masses.

### 1.2 Constants and reference convention

For reproducibility:
- Earth mean radius: 6,371.0084 km.
- Earth mass: 5.9722 × 10^24 kg.
- Earth mean density: approximately 5.514 g/cm³.
- Earth surface gravity: approximately 9.80665 m/s².
- Astronomical unit: 149,597,870.7 km.
- Solar mass parameter for the first-order Kepler calculations: 1.00 solar mass.
- Earth mass / solar mass: approximately 3.00349 × 10^-6.
- One Earth-standard day: 86,400 seconds.
- Earth-2319 local solar day: 22 hours.

Planetary mass references should be taken from one dated JPL planetary physical parameter dataset when the final machine-readable register is frozen. Values below are rounded for the current comparison.

---

## 2. EARTH-2319 PHYSICAL SCALING

### 2.1 Radius and diameter

[
R_{2319}=0.8R_oplus
]

[
R_{2319}=0.8(6371.0084)=5096.807	ext{ km}
]

Mean diameter:

[
D_{2319}=2R_{2319}=10193.613	ext{ km}
]

This is the mean-diameter convention. Do not mix this with the equatorial diameter in the same physical-density calculation.

### 2.2 Mass and surface gravity

For a spherical first-order estimate:

[
rac{g_{2319}}{g_oplus}=
rac{M_{2319}/M_oplus}{(R_{2319}/R_oplus)^2}
]

[
rac{g_{2319}}{g_oplus}=rac{0.64}{0.8^2}=1.00
]

Therefore the proposed surface gravity is approximately:

[
g_{2319}approx9.80665	ext{ m/s}^2
]

This is the reason 0.64 Earth masses is a useful Model B starting point.

### 2.3 Mean density

[
rac{ho_{2319}}{ho_oplus}=
rac{M_{2319}/M_oplus}{(R_{2319}/R_oplus)^3}
]

[
rac{ho_{2319}}{ho_oplus}=rac{0.64}{0.8^3}=1.25
]

[
ho_{2319}approx1.25(5.514)=6.893	ext{ g/cm}^3
]

Mass in kilograms:

[
M_{2319}=0.64(5.9722	imes10^{24})
=3.8222	imes10^{24}	ext{ kg}
]

### 2.4 Escape velocity

[
rac{v_{esc,2319}}{v_{esc,oplus}}=
sqrt{rac{M_{2319}/M_oplus}{R_{2319}/R_oplus}}
=sqrt{rac{0.64}{0.8}}=sqrt{0.8}
]

[
v_{esc,2319}approx0.8944v_{esc,oplus}approx10.03	ext{ km/s}
]

Surface gravity can be Earth-like while escape velocity is about 10.6% lower. Atmospheric retention therefore cannot be inferred from surface gravity alone.

### 2.5 Physical interpretation

The density is 25% above Earth's mean density. This is a demanding but potentially plausible compositional design. It likely requires a larger iron-rich fraction and/or different compression profile. A layered interior model is needed before the planet's core size, mantle chemistry, magnetic dynamo and tectonic behaviour can be accepted.

---

## 3. CORRECTED EIGHT-PLANET MASS REGISTER

The values below are approximate analogue masses in Earth masses. Planet II (Venus) is explicitly included.

| Order | Body | Analogue | Model B mass (Earth masses) | Approx. mass (10^24 kg) |
|---:|---|---|---:|---:|
| 1 | Planet I | Mercury | 0.05527 | 0.330 |
| 2 | Planet II | Venus | 0.8150 | 4.867 |
| 3 | Earth-2319 | Earth, selective scale | **0.6400** | **3.822** |
| 4 | Planet IV | Mars | 0.10745 | 0.642 |
| 5 | Planet V | Jupiter | 317.83 | 1,898 |
| 6 | Planet VI | Saturn | 95.16 | 568.3 |
| 7 | Planet VII | Uranus | 14.54 | 86.8 |
| 8 | Planet VIII | Neptune | 17.15 | 102.4 |

The planetary masses in this table are the working Model B reference masses. If later orbital stability requires a change, document the smallest adjustment that solves the issue and test the revised architecture again.

The previous repository table's 0.65 Venus, 0.18 Mars and 220 Jupiter masses are custom values. They are not the strict selective-scaling Model B described here. They are retained as historical proposals, not current default values.

---

## 4. KEPLERIAN PERIODS USING THE EXISTING ORBITAL GEOMETRY

### 4.1 Formula

For a planet orbiting a star, the two-body period is:

[
P=2pisqrt{rac{a^3}{G(M_star+m_p)}}
]

In AU, solar masses and Earth years, the equivalent approximation is:

[
P_{m days}=365.256363
sqrt{rac{a_{m AU}^3}{M_star+m_p}}
]

where the planet mass is converted to solar masses. Planet mass has a small but measurable effect for giant planets.

### 4.2 Existing proposed semi-major axes

The current orbital-element register uses these semi-major axes:
- Planet I: 0.39000 AU
- Planet II: 0.70000 AU
- Earth-2319: 0.996290 AU
- Planet IV: 1.52000 AU
- Planet V: 5.20000 AU
- Planet VI: 9.60000 AU
- Planet VII: 19.20000 AU
- Planet VIII: 30.10000 AU

These are retained as test inputs, not certified final values.

### 4.3 Recomputed two-body periods

Using 1.00 solar mass and the corrected Model B masses:

| Body | Semi-major axis (AU) | Two-body period (Earth-standard days) | Approx. local-day units (22 h) |
|---|---:|---:|---:|
| Planet I | 0.39000 | 88.960 | 97.047 |
| Planet II | 0.70000 | 213.917 | 233.364 |
| Earth-2319 | 0.996290 | 363.225 | 396.246 |
| Planet IV | 1.52000 | 684.484 | 746.710 |
| Planet V | 5.20000 | 4,329.080 | 4,722.633 |
| Planet VI | 9.60000 | 10,862.820 | 11,850.349 |
| Planet VII | 19.20000 | 30,728.414 | 33,522.998 |
| Planet VIII | 30.10000 | 60,316.530 | 65,799.851 |

The local-day conversion is Earth-standard period × 24/22. It does not mean the other planets share Earth-2319's rotation period.

These periods are analytical two-body values. The full N-body mean apparent solar-longitude cycle for Earth-2319 is a different quantity and remains subject to the repository's open first-year/100-year reconciliation.

---

## 5. MUTUAL HILL SPACING — UPDATED ANALYTICAL SCREEN

For two adjacent planets, the mutual Hill radius is approximated by:

[
R_{H,m}=left(rac{m_1+m_2}{3M_star}ight)^{1/3}
rac{a_1+a_2}{2}
]

Their nominal spacing in mutual Hill radii is:

[
Delta=rac{a_2-a_1}{R_{H,m}}
]

Using the corrected Model B masses and the existing semi-major axes:

| Adjacent pair | Separation (mutual Hill radii) |
|---|---:|
| Planet I – Planet II | 59.55 |
| Planet II – Earth-2319 | 30.82 |
| Earth-2319 – Planet IV | 45.85 |
| Planet IV – Planet V | 16.04 |
| Planet V – Planet VI | **7.98** |
| Planet VI – Planet VII | 13.92 |
| Planet VII – Planet VIII | 13.97 |

Planet V–VI is the tightest pair in this simple spacing screen. For two circular, coplanar planets, the classical sufficient Hill-stability separation is (2sqrt{3}approx3.464) mutual Hill radii. The nominal spacing of 7.98 is above that idealised threshold.

**Limitations:** The criterion is not a proof of stability for an eccentric, inclined, interacting eight-planet system. Resonances, secular interactions, phase choices and other planets can alter long-term behaviour. The existing orbital eccentricities are not zero. A numerical Model B integration is still mandatory.

---

## 6. EARTH-2319 PRIMARY MOON — ANALYTICAL STARTING ESTIMATE

### 6.1 Calendar target

The repository's present-era lunar target is a mean synodic phase cycle of 33 local solar days.

[
P_{syn}=33	imes22/24=30.25	ext{ Earth-standard days}
]

Using the repository's current approximate mean apparent solar-longitude year:

[
P_{year}=363.221996	ext{ Earth-standard days}
]

For a prograde moon:

[
rac{1}{P_{syn}}=rac{1}{P_{sid}}-rac{1}{P_{year}}
]

Thus:

[
P_{sid}=rac{1}{1/P_{syn}+1/P_{year}}
approx27.92439	ext{ Earth-standard days}
]

### 6.2 Provisional moon mass

The old lunar mass was 0.0123 Earth masses, corresponding to an old 0.88 Earth-mass primary. Preserve the old primary-to-moon mass ratio as the first Model B trial:

[
M_{moon}=0.0123	imes0.64=0.007872M_oplus
]

This is a design choice for the first trial, not a physical requirement. It gives a satellite-to-primary mass ratio close to the old Earth-Moon analogue ratio.

If the moon has the same mean density as Earth's Moon, its diameter scales with the cube root of its mass:

[
D_{moon}approx D_{m Moon}left(rac{0.007872}{0.0123}ight)^{1/3}
approx0.862D_{m Moon}
]

Using 3,474.8 km for the real Moon gives a candidate diameter near **2,995 km**.

### 6.3 Semi-major axis

Use Kepler's third law for the two-body Earth-2319–Moon system:

[
a^3=rac{G(M_{2319}+M_{moon})P_{sid}^2}{4pi^2}
]

With (M_{2319}=0.64M_oplus), (M_{moon}=0.007872M_oplus) and (P_{sid}=27.92439) Earth-standard days:

[
aapprox336,120	ext{ km}
]

This is an analytical initial guess. It is not yet tuned by a full N-body integration with J₂, the star, the other seven planets and a fixed epoch.

### 6.4 Hill sphere and rough prograde region

Earth-2319's approximate Hill radius around a 1-solar-mass star is:

[
R_Happrox a_pleft(rac{M_p}{3M_star}ight)^{1/3}
]

Using (a_p=0.996290) AU and (M_p=0.64M_oplus):

[
R_Happrox1.27	imes10^6	ext{ km}
]

A rough prograde satellite stability screen of 0.49 Hill radii gives about **620,000 km**. The candidate moon at 336,120 km is about 0.54 of that rough prograde boundary.

This is a broad screening rule, not a precise stability limit. The true stable region depends on eccentricity, inclination, stellar perturbations and the moon's orbital phase.

### 6.5 Roche limit

For a fluid satellite of density (ho_s) around a primary of density (ho_p), the classical estimate is:

[
d_Rapprox2.44R_pleft(rac{ho_p}{ho_s}ight)^{1/3}
]

With Earth-2319 density about 6.893 g/cm³ and a lunar-like satellite density about 3.34 g/cm³, the fluid Roche limit is approximately **18,500 km** from the planet's centre. The earlier 23,700-km value in the initial audit used a 1,000-kg/m³ icy particle density and is not the correct density assumption for this rocky moon.

The Moon candidate at 336,120 km is well outside this rough fluid Roche limit.

### 6.6 Tidal evolution warning

Earth-2319's 22-hour solar day implies a sidereal spin period slightly shorter than 22 hours. The Moon's sidereal orbit is approximately 27.924 days. The planet rotates much faster than the Moon orbits, so a prograde moon is expected to migrate outward under ordinary dissipative tidal conditions.

The migration rate cannot be fixed without a tidal prescription and effective dissipation parameters (e.g. Love number and quality factor), plus ocean-basin and interior information. The old tidal rates must not be copied unchanged.

---

## 7. J₂ — UPDATED FIRST-ORDER ESTIMATE

The old J₂≈0.00122 estimate was derived for the 0.94-radius / 0.88-mass planet. It is not transferable unchanged.

The rotational parameter is:

[
q=rac{omega^2R^3}{GM}
]

For a first-order comparison using the 22-hour rotation as the same solar-day approximation:

[
rac{q_{2319}}{q_oplus}
approxleft(rac{24}{22}ight)^2
rac{0.8^3}{0.64}
approx0.9521
]

If the dimensionless interior response were identical to Earth's, scale Earth's J₂≈0.00108263:

[
J_{2,2319}approx0.001031
]

This is an analytical same-structure estimate only. The denser planet's internal density distribution may change its response coefficient. The actual sidereal spin period, not solar day, should be used in the final q calculation. The planet's moment of inertia and hydrostatic equilibrium must also be modelled. Test a sensitivity range rather than treating 0.001031 as a fixed constant.

---

## 8. WHAT HAS BEEN CORRECTED AND WHAT HAS NOT

### Corrected analytically in this report
- Earth-2319 radius: 0.8 Earth mean radii.
- Earth-2319 mass: 0.64 Earth masses.
- Earth-2319 mean density: approximately 6.893 g/cm³.
- Earth-2319 surface gravity: approximately 1 g.
- Earth-2319 escape velocity: approximately 10.03 km/s.
- Seven analogue-planet masses, including Venus.
- Two-body orbital periods using the corrected masses.
- Mutual Hill spacings using the corrected masses.
- First-order lunar mass, diameter, sidereal period and semi-major axis.
- First-order Hill and Roche screens.
- First-order J₂ estimate.

### Not yet performed
- New N-body integration under Model B.
- Independent-integrator comparison.
- Multi-phase stability ensemble.
- 100,000-year Model B resonance test.
- Tidal evolution integration.
- Geophysical interior model.
- Full satellite systems for other planets.
- Ring-particle integrations.
- Asteroid-belt and dwarf-planet integrations.
- Final apparent-sky and calendar ephemeris.

No result in the "not yet performed" list may be described as complete.

---

## 9. REFERENCES

### Primary physical parameters
1. JPL Solar System Dynamics — Planetary Physical Parameters: https://ssd.jpl.nasa.gov/planets/phys_par.html
2. NASA Solar System Exploration — Planets: https://science.nasa.gov/solar-system/planets/

### Orbital mechanics and ephemerides
3. NASA/JPL Horizons Manual: https://ssd.jpl.nasa.gov/horizons/manual.html
4. NASA/JPL Horizons API: https://ssd-api.jpl.nasa.gov/doc/horizons.html
5. Murray, C. D. & Dermott, S. F. (1999), *Solar System Dynamics*, Cambridge University Press.

### Satellite and classification background
6. NASA — Moons: https://science.nasa.gov/solar-system/moons/
7. NASA — Dwarf Planets: https://science.nasa.gov/dwarf-planets/
8. IAU Resolution 5A/6A (2006): https://www.iau.org/static/resolutions/Resolution_GA26-5-6.pdf

### Numerical methods
9. Wisdom, J. & Holman, M. (1991), symplectic maps for the N-body problem.
10. Rein, H. & Spiegel, D. S. (2015), IAS15: a high-order integrator for gravitational dynamics.

---

## 10. NEXT STEP

Use this corrected analytical register as the input proposal for the next numerical stage. First archive the exact input JSON/CSV and state vectors. Then reproduce the year-calibration event definition before running the Model B integrations. Do not alter the existing 0.996290-AU value solely to force a calendar match until the first-year/100-year discrepancy is explained.

**End of analytical parameter derivation.**
