# EARTH-2319 — TASK 4 ANALYTICAL STABILITY SCREEN

**Model:** Model B selective Solar System mirror  
**Status:** First-pass analytical screen; N-body integrations and long-term stability remain open  
**Canon status:** Working calculations, not creator-approved canon  
**Central star:** SUN-1268, 1 solar mass  
**Force-law baseline:** Newtonian gravity

## 1. Purpose and limits

This report performs fast physical screens before committing to longer numerical stability runs. It checks adjacent planetary spacing using mutual Hill radii and the provisional Earth-2319 Moon orbit using the planet's Hill sphere and a fluid Roche-limit estimate.

These tests can identify obviously crowded or physically implausible configurations. They do not prove long-term stability in a multi-planet system, establish resonance protection, or replace N-body integrations.

## 2. Adjacent planetary mutual-Hill spacing

For adjacent planets with semimajor axes a1 and a2 and masses m1 and m2 orbiting a star of mass M*, the mutual Hill radius is approximated by:

`R_{H,m}=\left(\frac{m_1+m_2}{3M_*}\right)^{1/3}\frac{a_1+a_2}{2}`

The separation in mutual Hill radii is:

`\Delta=\frac{a_2-a_1}{R_{H,m}}`

For two circular, coplanar planets, the classical sufficient Hill-stability threshold is `2\sqrt{3}\approx3.464`. This is a two-planet criterion and is not a guarantee of long-term stability for the full eight-planet system.

| Adjacent pair | Mutual Hill radius (AU) | Separation (mutual Hill radii) |
|---|---:|---:|
| Planet I – Planet II | 0.005205 | 59.55 |
| Planet II – Earth-2319 | 0.009614 | 30.82 |
| Earth-2319 – Planet IV | 0.011422 | 45.85 |
| Planet IV – Planet V | 0.229414 | 16.04 |
| Planet V – Planet VI | 0.551289 | 7.98 |
| Planet VI – Planet VII | 0.689597 | 13.92 |
| Planet VII – Planet VIII | 0.780303 | 13.97 |

### Interpretation

- Every adjacent pair is more widely separated than the classical two-planet circular/coplanar threshold.
- The tightest pair by this metric is Planet V–Planet VI at approximately 7.98 mutual Hill radii.
- This is encouraging for the first-pass architecture.
- The criterion assumes simplified circular/coplanar two-planet dynamics. The actual model has eccentricities, inclinations, multiple planets and a Moon. Numerical integration remains necessary.

## 3. Earth-2319 Hill sphere and Moon

Using the Earth-2319 semimajor axis `a=0.996290 AU`, eccentricity `e=0.0167`, mass `0.64 M_E`, and a 1-solar-mass star, the approximate Hill radius at planetary perihelion is:

`R_H\approx a(1-e)\left(\frac{m_p}{3M_*}\right)^{1/3}`

Result:
- Earth-2319 perihelion Hill radius: approximately **1,263,452 km**.
- Approximate prograde satellite outer stability screen `0.4895 R_H`: approximately **618,460 km**.
- Moon semimajor axis: **336,425 km**.
- Moon apocentre at e=0.055: approximately **354,929 km**.
- Apocentre / approximate prograde limit: approximately **0.574**.

The Moon remains inside the approximate prograde stability boundary, with a margin of roughly 263,500 km to that simplified limit. This is a useful first-pass result, not a satellite-integration proof. Solar perturbations, Earth-2319's J2, other planets and tides must be included in a stronger test.

## 4. Roche-limit screen

For a fluid satellite, a commonly used first-order Roche-limit approximation is:

`d_R\approx2.44R_p\left(\frac{\rho_p}{\rho_s}\right)^{1/3}`

Using:
- Earth-2319 mean radius: 5,096.807 km.
- Earth-2319 mean density: 6.8917 g/cm³.
- Lunar density assumed equal to Earth's Moon: 3.34 g/cm³.

Estimated fluid Roche limit:
- **Approximately 15,832 km from Earth-2319's centre.**

The Moon's pericentre is approximately 317,921 km, far outside this limit. The Moon is not close to fluid tidal disruption under this simple model.

The Roche formula is a screening approximation. A rigid-body limit differs, and the actual early formation / tidal history is a separate question.

## 5. Near-resonance ratios to monitor

The current isolated two-body period estimates suggest:
- Planet V / Planet VI period ratio near 2.51, close to but not exactly 5:2.
- Planet VIII / Planet VII period ratio near 1.96, close to but not exactly 2:1.

These are proximity indicators only. A resonance is not established by a period ratio alone. Confirming resonance requires integrating the system and examining the appropriate critical resonant angles for bounded libration rather than circulation.

## 6. First-pass result

| Check | Result |
|---|---|
| Adjacent planetary Hill spacing | Passes simplified two-planet threshold for every adjacent pair |
| Tightest planetary pair | Planet V–Planet VI, 7.98 mutual Hill radii |
| Earth-2319 Moon within approximate prograde Hill boundary | Passes first-pass screen |
| Moon outside fluid Roche limit | Passes by a wide margin |
| Resonance identification | Not established |
| Multi-planet 100-year/1,000-year integration | Open |
| Long-term chaotic diffusion / geological-time stability | Open |

**Task 4 status:** analytical first-pass screen complete; numerical integration and long-term stability assessment remain open.

## 7. Next numerical work

1. Run the committed 100-year planetary baseline/refined N-body verification pair.
2. Compare osculating semimajor-axis and eccentricity envelopes, minimum pair separations, and energy/angular-momentum conservation.
3. Run the Moon-inclusive short and medium-duration integrations with Earth-2319's J2 once Gate 3 supplies a defensible value.
4. Track candidate resonant critical angles; do not call a resonance from period ratios alone.
5. Extend to longer integrations only after timestep convergence and energy/angular-momentum behaviour are documented.

