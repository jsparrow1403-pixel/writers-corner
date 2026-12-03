#!/usr/bin/env python3
"""Generate the Model B epoch Cartesian initial state for SUN-1268 + eight planets.

Units: AU, Gaussian dynamical years, solar masses. The Gaussian time unit is sqrt(AU^3 / (GM_sun / 4pi^2)) ≈ 365.256898 days.
Output: barycentric positions (AU) and velocities (AU / Gaussian dynamical year).
This script constructs an initial state only; it does NOT integrate the N-body system.
"""
from __future__ import annotations
import csv
import math
from pathlib import Path

G = 4.0 * math.pi**2
EARTH_MASS_IN_SOLAR = 3.0034896149156e-6
STAR_MASS = 1.0
OUTPUT = Path(__file__).with_name("MODEL_B_INITIAL_CARTESIAN_STATE.csv")

# name, mass(Earth masses), a(AU), e, i(deg), Omega(deg), omega(deg), M0(deg)
BODIES = [
    ("Planet I",     0.055274,   0.39000, 0.0200, 0.7,  35.0, 110.0,  35.0),
    ("Planet II",    0.814999,  0.70000, 0.0250, 1.1, 82.0, 245.0, 118.0),
    ("Earth-2319",   0.640000,  0.996290,0.0167, 0.0,  0.0, 102.0,  76.1331),
    ("Planet IV",    0.107447,  1.52000, 0.0350, 1.6,140.0,  35.0, 250.0),
    ("Planet V",   317.828361,  5.20000, 0.0450, 1.0,210.0, 160.0,  75.0),
    ("Planet VI",   95.160888,  9.60000, 0.0350, 2.0,260.0, 300.0, 190.0),
    ("Planet VII",  14.535738, 19.20000, 0.0500, 1.2,320.0,  70.0, 320.0),
    ("Planet VIII", 17.147737, 30.10000, 0.0400, 1.8, 15.0, 220.0,  15.0),
]

def solve_kepler(mean_anomaly_deg: float, eccentricity: float) -> float:
    M = math.radians(mean_anomaly_deg) % (2.0 * math.pi)
    E = M
    for _ in range(100):
        step = (E - eccentricity * math.sin(E) - M) / (1.0 - eccentricity * math.cos(E))
        E -= step
        if abs(step) < 1e-14:
            return E
    raise RuntimeError("Kepler solver did not converge")

def mat_vec(R, v):
    return tuple(sum(R[i][j] * v[j] for j in range(3)) for i in range(3))

def orbital_state(body):
    name, mass_earth, a, e, inc_deg, node_deg, peri_deg, M_deg = body
    mass_solar = mass_earth * EARTH_MASS_IN_SOLAR
    E = solve_kepler(M_deg, e)
    n = math.sqrt(G * (STAR_MASS + mass_solar) / a**3)
    denom = 1.0 - e * math.cos(E)
    r_pf = (a * (math.cos(E) - e), a * math.sqrt(1.0 - e*e) * math.sin(E), 0.0)
    v_pf = (-a*n*math.sin(E)/denom,
             a*n*math.sqrt(1.0-e*e)*math.cos(E)/denom, 0.0)
    O, I, w = map(math.radians, (node_deg, inc_deg, peri_deg))
    RzO = ((math.cos(O), -math.sin(O), 0.0),
           (math.sin(O),  math.cos(O), 0.0), (0.0, 0.0, 1.0))
    RxI = ((1.0, 0.0, 0.0),
           (0.0, math.cos(I), -math.sin(I)),
           (0.0, math.sin(I),  math.cos(I)))
    Rzw = ((math.cos(w), -math.sin(w), 0.0),
           (math.sin(w),  math.cos(w), 0.0), (0.0, 0.0, 1.0))
    r = mat_vec(RzO, mat_vec(RxI, mat_vec(Rzw, r_pf)))
    v = mat_vec(RzO, mat_vec(RxI, mat_vec(Rzw, v_pf)))
    return mass_solar, r, v

def main():
    states = [orbital_state(body) for body in BODIES]
    total_mass = STAR_MASS + sum(state[0] for state in states)
    star_r = tuple(-sum(states[k][0] * states[k][1][j] for k in range(8))/total_mass for j in range(3))
    star_v = tuple(-sum(states[k][0] * states[k][2][j] for k in range(8))/total_mass for j in range(3))
    rows = [("SUN-1268", STAR_MASS, star_r, star_v)]
    for body, state in zip(BODIES, states):
        name = body[0]
        mass, rel_r, rel_v = state
        rows.append((name, mass,
                     tuple(star_r[j] + rel_r[j] for j in range(3)),
                     tuple(star_v[j] + rel_v[j] for j in range(3))))
    with OUTPUT.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["body", "mass_solar", "x_AU", "y_AU", "z_AU",
                         "vx_AU_per_GY", "vy_AU_per_GY", "vz_AU_per_GY"])
        for name, mass, r, v in rows:
            writer.writerow([name, f"{mass:.15g}", *(f"{x:.15g}" for x in r),
                             *(f"{x:.15g}" for x in v)])
    print(f"Wrote {OUTPUT}")
    print(f"Total system mass: {total_mass:.15g} solar masses")
    print("This is an initial-state generator, not an N-body integrator.")

if __name__ == "__main__":
    main()
