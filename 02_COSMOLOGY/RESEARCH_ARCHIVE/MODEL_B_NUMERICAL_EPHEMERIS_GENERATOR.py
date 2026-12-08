#!/usr/bin/env python3
"""Generate an interacting Newtonian Year-1 geocentric ephemeris for Model B.

Requirements: Python 3.10+, numpy, scipy.
Run from any directory:
    python MODEL_B_NUMERICAL_EPHEMERIS_GENERATOR.py

Output:
    ../EARTH-2319_CELESTIAL_EPHEMERIS_YEAR_1_NUMERICAL.csv

This is a geometric Newtonian point-mass ephemeris, not an apparent/topocentric
almanac. It excludes J2, tides, GR, light-time, aberration and precession.
"""
from __future__ import annotations
import csv
import math
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp

G = 4.0 * math.pi**2
EARTH_MASS_SOLAR = 3.0034896149156e-6
GAUSSIAN_YEAR_DAYS = 365.256898359
AU_KM = 149_597_870.7

# name, mass in Earth masses, a AU, e, i deg, Omega deg, omega deg, M0 deg
BODIES = [
    ("Planet I", 0.055274, 0.39000, 0.0200, 0.7, 35.0, 110.0, 35.0),
    ("Planet II", 0.814999, 0.70000, 0.0250, 1.1, 82.0, 245.0, 118.0),
    ("Earth-2319", 0.640000, 0.996290, 0.0167, 0.0, 0.0, 102.0, 76.1331),
    ("Planet IV", 0.107447, 1.52000, 0.0350, 1.6, 140.0, 35.0, 250.0),
    ("Planet V", 317.828361, 5.20000, 0.0450, 1.0, 210.0, 160.0, 75.0),
    ("Planet VI", 95.160888, 9.60000, 0.0350, 2.0, 260.0, 300.0, 190.0),
    ("Planet VII", 14.535738, 19.20000, 0.0500, 1.2, 320.0, 70.0, 320.0),
    ("Planet VIII", 17.147737, 30.10000, 0.0400, 1.8, 15.0, 220.0, 15.0),
]
# Moon relative elements at epoch: mass Earth, a AU, e, i, Omega, omega, M0
MOON = (0.007872, 336_425.083 / AU_KM, 0.055, 5.1, 30.0, 60.0, 276.29935677463675)
STAR_MASS = 1.0


def solve_kepler(M: float, e: float) -> float:
    M = M % (2.0 * math.pi)
    E = M
    for _ in range(100):
        step = (E - e * math.sin(E) - M) / (1.0 - e * math.cos(E))
        E -= step
        if abs(step) < 1e-14:
            return E
    raise RuntimeError("Kepler solver failed to converge")


def rotation_matrix(i_deg: float, node_deg: float, peri_deg: float) -> np.ndarray:
    O, I, w = np.radians([node_deg, i_deg, peri_deg])
    RzO = np.array([[np.cos(O), -np.sin(O), 0.0],
                    [np.sin(O),  np.cos(O), 0.0],
                    [0.0, 0.0, 1.0]])
    RxI = np.array([[1.0, 0.0, 0.0],
                    [0.0, np.cos(I), -np.sin(I)],
                    [0.0, np.sin(I),  np.cos(I)]])
    Rzw = np.array([[np.cos(w), -np.sin(w), 0.0],
                    [np.sin(w),  np.cos(w), 0.0],
                    [0.0, 0.0, 1.0]])
    return RzO @ RxI @ Rzw


def relative_state(elements: tuple[float, ...], mu: float) -> tuple[np.ndarray, np.ndarray]:
    mass_e, a, e, inc, node, peri, M0 = elements
    E = solve_kepler(math.radians(M0), e)
    n = math.sqrt(mu / a**3)
    den = 1.0 - e * math.cos(E)
    r_pf = np.array([a * (math.cos(E) - e),
                     a * math.sqrt(1.0 - e*e) * math.sin(E), 0.0])
    v_pf = np.array([-a*n*math.sin(E)/den,
                     a*n*math.sqrt(1.0-e*e)*math.cos(E)/den, 0.0])
    R = rotation_matrix(inc, node, peri)
    return R @ r_pf, R @ v_pf


def build_initial_state() -> tuple[np.ndarray, np.ndarray]:
    masses = [STAR_MASS] + [b[1] * EARTH_MASS_SOLAR for b in BODIES]
    rel = []
    for b in BODIES:
        mass_e, a, e, inc, node, peri, M0 = b[1:]
        rel.append(relative_state((mass_e, a, e, inc, node, peri, M0),
                                 G * (STAR_MASS + mass_e * EARTH_MASS_SOLAR)))
    total = sum(masses)
    star_r = -sum(masses[j+1] * rel[j][0] for j in range(8)) / total
    star_v = -sum(masses[j+1] * rel[j][1] for j in range(8)) / total
    positions = [star_r] + [star_r + x[0] for x in rel]
    velocities = [star_v] + [star_v + x[1] for x in rel]

    moon_mass = MOON[0] * EARTH_MASS_SOLAR
    moon_r_rel, moon_v_rel = relative_state(MOON, G * (masses[3] + moon_mass))
    # Preserve the Earth-Moon pair barycentre at the original Earth
    # analogue state. The earlier version placed Earth at the pair barycentre
    # and Moon at Earth + r_rel, which displaced the pair COM by
    # moon_mass/(earth_mass + moon_mass) * r_rel.
    earth_mass = masses[3]
    pair_mass = earth_mass + moon_mass
    earth_r = positions[3].copy()
    earth_v = velocities[3].copy()
    positions[3] = earth_r - (moon_mass / pair_mass) * moon_r_rel
    velocities[3] = earth_v - (moon_mass / pair_mass) * moon_v_rel
    positions.append(earth_r + (earth_mass / pair_mass) * moon_r_rel)
    velocities.append(earth_v + (earth_mass / pair_mass) * moon_v_rel)
    masses.append(moon_mass)

    m = np.asarray(masses)
    r = np.asarray(positions)
    v = np.asarray(velocities)
    r -= np.sum(m[:, None] * r, axis=0) / np.sum(m)
    v -= np.sum(m[:, None] * v, axis=0) / np.sum(m)
    return m, np.concatenate([r.ravel(), v.ravel()])


def acceleration_rhs(masses: np.ndarray):
    n = len(masses)
    def rhs(_t: float, y: np.ndarray) -> np.ndarray:
        r = y[:3*n].reshape(n, 3)
        v = y[3*n:].reshape(n, 3)
        acc = np.zeros_like(r)
        for i in range(n):
            dr = r - r[i]
            d2 = np.sum(dr * dr, axis=1)
            d2[i] = np.inf
            acc[i] = G * np.sum((masses[:, None] * dr) / (d2[:, None] ** 1.5), axis=0)
        return np.concatenate([v.ravel(), acc.ravel()])
    return rhs


def lon_lat(v: np.ndarray) -> tuple[float, float]:
    lon = math.degrees(math.atan2(v[1], v[0])) % 360.0
    lat = math.degrees(math.atan2(v[2], math.hypot(v[0], v[1])))
    return lon, lat


def sector(lon: float) -> int:
    return int(math.floor((lon % 360.0) / (360.0 / 27.0))) + 1


def main() -> None:
    masses, y0 = build_initial_state()
    # Civil Year 1 is exactly 396 local days: elapsed day 0 through
    # elapsed day 396 gives 397 daily samples (Day 1 start through the
    # following New Year boundary). The astronomical orbital period is
    # metadata only and must not be appended as a fractional civil-day row.
    period_local_days = 396.24630654545456
    civil_year_end_local_day = 396.0
    end_time = (civil_year_end_local_day * 22.0 / 24.0) / GAUSSIAN_YEAR_DAYS
    sample_days = list(range(397))
    sample_times = np.asarray([(d * 22.0 / 24.0) / GAUSSIAN_YEAR_DAYS
                               for d in sample_days])
    result = solve_ivp(acceleration_rhs(masses), (0.0, end_time), y0,
                       method="DOP853", rtol=5e-11, atol=5e-13,
                       max_step=0.00004, t_eval=sample_times)
    if not result.success:
        raise RuntimeError(result.message)

    names = ["SUN", "Planet I", "Planet II", "Planet IV", "Planet V",
             "Planet VI", "Planet VII", "Planet VIII", "MOON"]
    out_path = Path(__file__).resolve().parent.parent / "EARTH-2319_CELESTIAL_EPHEMERIS_YEAR_1_NUMERICAL.csv"
    with out_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        header = ["elapsed_local_day"]
        for name in names:
            header.extend([f"{name}_longitude_deg", f"{name}_latitude_deg", f"{name}_sector"])
        header.append("Moon_star_elongation_deg")
        writer.writerow(header)
        for day, y in zip(sample_days, result.y.T):
            r = y[:3*len(masses)].reshape(len(masses), 3)
            earth = r[3]
            vectors = [r[0] - earth, r[1] - earth, r[2] - earth,
                       r[4] - earth, r[5] - earth, r[6] - earth,
                       r[7] - earth, r[8] - earth, r[9] - earth]
            values = []
            sun_lon = None
            moon_lon = None
            for name, vec in zip(names, vectors):
                lon, lat = lon_lat(vec)
                values.extend([f"{lon:.8f}", f"{lat:.8f}", sector(lon)])
                if name == "SUN":
                    sun_lon = lon
                elif name == "MOON":
                    moon_lon = lon
            elong = (moon_lon - sun_lon) % 360.0
            writer.writerow([f"{day:.8f}", *values, f"{elong:.8f}"])
    print(f"Wrote {out_path}")
    print(f"Rows: {len(sample_days)}; bodies: 10; solver evaluations: {result.nfev}")
    print(f"Civil-year endpoint: {civil_year_end_local_day:.1f} local days")
    print(f"Mean two-body orbital period metadata: {period_local_days:.9f} local days")
    print("Geometric Newtonian positions only; not apparent/topocentric positions.")


if __name__ == "__main__":
    main()
