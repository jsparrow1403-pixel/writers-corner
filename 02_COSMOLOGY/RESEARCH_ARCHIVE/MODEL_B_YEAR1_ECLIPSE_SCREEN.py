#!/usr/bin/env python3
"""Reproducible Year-1 syzygy/eclipse screening for Earth-2319 Model B.

Requires Python 3.10+, NumPy and SciPy. Place beside
MODEL_B_NUMERICAL_EPHEMERIS_GENERATOR.py and run:
    python MODEL_B_YEAR1_ECLIPSE_SCREEN.py

Outputs a CSV of geocentric New/Full Moon events and first-pass eclipse
candidates. This is NOT a local contact/path calculator.
"""
from __future__ import annotations
import csv
import importlib.util
import math
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize_scalar

HERE = Path(__file__).resolve().parent
GENERATOR = HERE / "MODEL_B_NUMERICAL_EPHEMERIS_GENERATOR.py"
spec = importlib.util.spec_from_file_location("model_b", GENERATOR)
model = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(model)

AU_KM = model.AU_KM
GY_DAYS = model.GAUSSIAN_YEAR_DAYS
LOCAL_DAY_HOURS = 22.0
EARTH_RADIUS_KM = 5096.807
MOON_RADIUS_KM = 1497.5
STAR_RADIUS_KM = 695700.0
END_LOCAL_DAY = 400.0


def vector_at(solution, local_day):
    t = (local_day * LOCAL_DAY_HOURS / 24.0) / GY_DAYS
    y = solution.sol(t)
    n = len(model.build_initial_state()[0])
    r = y[:3*n].reshape(n, 3)
    earth = r[3]
    return r[0] - earth, r[9] - earth


def longitude_latitude(v):
    lon = math.degrees(math.atan2(v[1], v[0])) % 360.0
    lat = math.degrees(math.atan2(v[2], math.hypot(v[0], v[1])))
    return lon, lat


def unit(v):
    return v / np.linalg.norm(v)


def signed_difference(angle, target):
    return (angle - target + 180.0) % 360.0 - 180.0


def true_angular_separation(solution, day, kind):
    sun, moon = vector_at(solution, day)
    sun_u, moon_u = unit(sun), unit(moon)
    target = moon_u if kind == "New" else -moon_u
    return math.acos(float(np.clip(np.dot(sun_u, target), -1.0, 1.0)))


def event_geometry(solution, day, kind):
    sun, moon = vector_at(solution, day)
    sun_distance = float(np.linalg.norm(sun) * AU_KM)
    moon_distance = float(np.linalg.norm(moon) * AU_KM)
    _, moon_lat = longitude_latitude(moon)
    sun_u, moon_u = unit(sun), unit(moon)
    if kind == "New":
        separation = math.degrees(math.acos(float(np.clip(np.dot(sun_u, moon_u), -1, 1))))
        sun_radius = math.degrees(math.asin(STAR_RADIUS_KM / sun_distance))
        moon_radius = math.degrees(math.asin(MOON_RADIUS_KM / moon_distance))
        overlap_limit = sun_radius + moon_radius
        candidate = separation <= overlap_limit
        # Centrality is only geocentric disk containment. Surface-path
        # classification requires the separate observer/limb calculation.
        contained = separation <= abs(sun_radius - moon_radius)
        category = "geocentric partial-overlap candidate" if candidate and not contained else (
            "geocentric containment; surface type unresolved" if candidate else "no geocentric overlap")
        axis_offset = moon_distance * math.tan(math.radians(separation))
        return {
            "local_day": day, "syzygy": kind, "moon_ecliptic_lat_deg": moon_lat,
            "geocentric_separation_deg": separation, "sun_angular_radius_deg": sun_radius,
            "moon_angular_radius_deg": moon_radius, "umbral_radius_deg": "",
            "geocentric_overlap_limit_deg": overlap_limit,
            "axis_offset_at_moon_km": axis_offset,
            "candidate": candidate, "screen_result": category,
            "sun_distance_km": sun_distance, "moon_distance_km": moon_distance,
        }
    separation = math.degrees(math.acos(float(np.clip(np.dot(-sun_u, moon_u), -1, 1))))
    moon_radius = math.degrees(math.asin(MOON_RADIUS_KM / moon_distance))
    umbra_radius_km = EARTH_RADIUS_KM - moon_distance * (STAR_RADIUS_KM - EARTH_RADIUS_KM) / sun_distance
    umbra_radius = math.degrees(math.atan2(umbra_radius_km, moon_distance))
    overlap_limit = umbra_radius + moon_radius
    candidate = separation <= overlap_limit
    return {
        "local_day": day, "syzygy": kind, "moon_ecliptic_lat_deg": moon_lat,
        "geocentric_separation_deg": separation, "sun_angular_radius_deg": "",
        "moon_angular_radius_deg": moon_radius, "umbral_radius_deg": umbra_radius,
        "geocentric_overlap_limit_deg": overlap_limit,
        "axis_offset_at_moon_km": "",
        "candidate": candidate,
        "screen_result": "geocentric umbral-overlap candidate" if candidate else "no geocentric umbral overlap",
        "sun_distance_km": sun_distance, "moon_distance_km": moon_distance,
    }


def screen(max_step, rtol, atol):
    masses, y0 = model.build_initial_state()
    end = (END_LOCAL_DAY * LOCAL_DAY_HOURS / 24.0) / GY_DAYS
    solution = solve_ivp(model.acceleration_rhs(masses), (0.0, end), y0,
                         method="DOP853", rtol=rtol, atol=atol,
                         max_step=max_step, dense_output=True)
    if not solution.success:
        raise RuntimeError(solution.message)

    grid = np.linspace(0.0, END_LOCAL_DAY, 4001)
    phases = []
    for day in grid:
        sun, moon = vector_at(solution, day)
        sun_lon, _ = longitude_latitude(sun)
        moon_lon, _ = longitude_latitude(moon)
        phases.append((moon_lon - sun_lon) % 360.0)
    unwrapped = np.unwrap(np.radians(phases)) * 180.0 / math.pi

    records = []
    for kind, offset in (("New", 0.0), ("Full", 180.0)):
        k0 = math.floor((float(unwrapped.min()) - offset) / 360.0) - 1
        k1 = math.ceil((float(unwrapped.max()) - offset) / 360.0) + 1
        for k in range(k0, k1 + 1):
            target = offset + 360.0 * k
            crossings = np.where((unwrapped[:-1] - target) * (unwrapped[1:] - target) <= 0)[0]
            for idx in crossings:
                a, b = float(grid[idx]), float(grid[idx + 1])
                longitude_root = brentq(lambda d: signed_difference(
                    (longitude_latitude(vector_at(solution, d)[1])[0] -
                     longitude_latitude(vector_at(solution, d)[0])[0]) % 360.0,
                    offset), a, b, xtol=1e-11)
                # Longitude equality is only a bracket seed. With a tilted
                # lunar orbit it is not the exact 3-D conjunction/opposition.
                # Minimise the geocentric angular separation locally instead.
                half_window = 0.75
                lo = max(0.0, longitude_root - half_window)
                hi = min(END_LOCAL_DAY, longitude_root + half_window)
                minimum = minimize_scalar(
                    lambda d: true_angular_separation(solution, d, kind),
                    bounds=(lo, hi), method="bounded",
                    options={"xatol": 1e-11})
                event_day = float(minimum.x)
                if not minimum.success:
                    raise RuntimeError("3-D syzygy minimisation failed")
                if event_day > 1e-8:
                    record = event_geometry(solution, event_day, kind)
                    record["longitude_equality_seed_local_day"] = longitude_root
                    record["minimum_separation_local_day"] = event_day
                    record["minimisation_offset_seconds"] = (
                        event_day - longitude_root) * LOCAL_DAY_HOURS * 3600.0
                    records.append(record)
    records.sort(key=lambda x: x["local_day"])
    return solution.nfev, records


def main():
    # Baseline and refined steps/tolerances provide a convergence screen.
    nfev_base, base = screen(0.00008, 1e-9, 1e-11)
    nfev_ref, refined = screen(0.00004, 2.5e-11, 2.5e-13)
    if len(base) != len(refined):
        raise RuntimeError("Baseline/refined syzygy counts disagree")
    max_time_difference_seconds = max(
        abs(a["local_day"] - b["local_day"]) * LOCAL_DAY_HOURS * 3600.0
        for a, b in zip(base, refined))
    out = HERE / "EARTH-2319_YEAR1_SYZYGY_ECLIPSE_SCREEN.csv"
    fields = list(refined[0].keys())
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(refined)
    print(f"Baseline evaluations: {nfev_base}")
    print(f"Refined evaluations: {nfev_ref}")
    print(f"Syzygies: {len(refined)}")
    print(f"Maximum event-time difference: {max_time_difference_seconds:.9g} seconds")
    print(f"Geocentric eclipse candidates: {sum(bool(x['candidate']) for x in refined)}")
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
