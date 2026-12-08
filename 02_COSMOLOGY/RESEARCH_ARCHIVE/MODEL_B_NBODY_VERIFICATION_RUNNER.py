#!/usr/bin/env python3
"""Reproduce the Model B finite-duration Newtonian verification screens.

Requirements: Python 3.10+, numpy, scipy.
Place this file beside MODEL_B_NUMERICAL_EPHEMERIS_GENERATOR.py and run:
    python MODEL_B_NBODY_VERIFICATION_RUNNER.py

Writes MODEL_B_NUMERICAL_VERIFICATION_OUTPUT.json.
The runs are finite-duration numerical screens, not a billion-year stability proof.
"""
from __future__ import annotations
import importlib.util
import json
import math
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp

HERE = Path(__file__).resolve().parent
GENERATOR = HERE / "MODEL_B_NUMERICAL_EPHEMERIS_GENERATOR.py"
spec = importlib.util.spec_from_file_location("model_b_generator", GENERATOR)
model = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(model)

G = model.G
AU_KM = model.AU_KM


def energy(y: np.ndarray, masses: np.ndarray) -> float:
    n = len(masses)
    r = y[:3*n].reshape(n, 3)
    v = y[3*n:].reshape(n, 3)
    kinetic = 0.5 * np.sum(masses[:, None] * v * v)
    potential = 0.0
    for i in range(n):
        for j in range(i + 1, n):
            potential -= G * masses[i] * masses[j] / np.linalg.norm(r[j] - r[i])
    return float(kinetic + potential)


def angular_momentum(y: np.ndarray, masses: np.ndarray) -> np.ndarray:
    n = len(masses)
    r = y[:3*n].reshape(n, 3)
    v = y[3*n:].reshape(n, 3)
    return np.sum(masses[:, None] * np.cross(r, v), axis=0)


def conservation(initial: np.ndarray, final: np.ndarray, masses: np.ndarray) -> dict:
    e0, e1 = energy(initial, masses), energy(final, masses)
    l0, l1 = angular_momentum(initial, masses), angular_momentum(final, masses)
    return {
        "relative_energy_change": (e1 - e0) / abs(e0),
        "relative_angular_momentum_change": float(np.linalg.norm(l1 - l0) / np.linalg.norm(l0)),
    }


def osculating_a_e(r: np.ndarray, v: np.ndarray, mu: float) -> tuple[float, float]:
    h = np.cross(r, v)
    specific_energy = 0.5 * np.dot(v, v) - mu / np.linalg.norm(r)
    a = -mu / (2.0 * specific_energy)
    evec = np.cross(v, h) / mu - r / np.linalg.norm(r)
    return float(a), float(np.linalg.norm(evec))


def planet_envelopes(solution, masses: np.ndarray, stride: int = 1) -> dict:
    n = len(masses)
    result = {b[0]: [math.inf, 0.0, math.inf, 0.0] for b in model.BODIES}
    for k in range(0, solution.y.shape[1], stride):
        r = solution.y[:3*n, k].reshape(n, 3)
        v = solution.y[3*n:, k].reshape(n, 3)
        for j, body in enumerate(model.BODIES, start=1):
            a, e = osculating_a_e(r[j] - r[0], v[j] - v[0],
                                  G * (masses[0] + masses[j]))
            z = result[body[0]]
            z[0] = min(z[0], a)
            z[1] = max(z[1], a)
            z[2] = min(z[2], e)
            z[3] = max(z[3], e)
    return {k: {"a_min_AU": v[0], "a_max_AU": v[1],
                "e_min": v[2], "e_max": v[3]} for k, v in result.items()}


def min_pair_distance(solution, masses: np.ndarray, stride: int = 1) -> dict:
    n = len(masses)
    best = {"distance_AU": math.inf}
    for k in range(0, solution.y.shape[1], stride):
        r = solution.y[:3*n, k].reshape(n, 3)
        for i in range(n):
            for j in range(i + 1, n):
                d = float(np.linalg.norm(r[j] - r[i]))
                if d < best["distance_AU"]:
                    best = {"distance_AU": d, "body_1_index": i,
                            "body_2_index": j, "time_GY": float(solution.t[k])}
    return best


def moon_envelopes(solution, masses: np.ndarray, stride: int = 1) -> dict:
    n = len(masses)
    aa, ee, dd = [], [], []
    for k in range(0, solution.y.shape[1], stride):
        r = solution.y[:3*n, k].reshape(n, 3)
        v = solution.y[3*n:, k].reshape(n, 3)
        rel_r, rel_v = r[9] - r[3], v[9] - v[3]
        a, e = osculating_a_e(rel_r, rel_v, G * (masses[3] + masses[9]))
        aa.append(a * AU_KM)
        ee.append(e)
        dd.append(float(np.linalg.norm(rel_r) * AU_KM))
    return {
        "osculating_a_min_km": min(aa), "osculating_a_max_km": max(aa),
        "osculating_e_min": min(ee), "osculating_e_max": max(ee),
        "instantaneous_distance_min_km": min(dd),
        "instantaneous_distance_max_km": max(dd),
    }


def main() -> None:
    masses10, y10 = model.build_initial_state()
    n10 = len(masses10)
    r10 = y10[:3*n10].reshape(n10, 3)
    v10 = y10[3*n10:].reshape(n10, 3)

    # Planet-only state: discard the Moon and recenter the nine-body state.
    masses9 = masses10[:9].copy()
    r9, v9 = r10[:9].copy(), v10[:9].copy()
    r9 -= np.sum(masses9[:, None] * r9, axis=0) / np.sum(masses9)
    v9 -= np.sum(masses9[:, None] * v9, axis=0) / np.sum(masses9)
    y9 = np.concatenate([r9.ravel(), v9.ravel()])

    # 100-year planetary pair: identical tolerances and output epochs;
    # maximum internal step is halved in the refined run.
    epochs100 = np.linspace(0.0, 100.0, 10001)
    planetary_runs = {}
    for label, max_step in [("baseline", 0.0015), ("refined", 0.00075)]:
        sol = solve_ivp(model.acceleration_rhs(masses9), (0.0, 100.0), y9,
                        method="DOP853", rtol=1e-11, atol=1e-13,
                        max_step=max_step, t_eval=epochs100)
        if not sol.success:
            raise RuntimeError(sol.message)
        planetary_runs[label] = {
            "max_step_GY": max_step, "rtol": 1e-11, "atol": 1e-13,
            "function_evaluations": sol.nfev,
            "conservation": conservation(y9, sol.y[:, -1], masses9),
            "osculating_envelopes": planet_envelopes(sol, masses9),
            "minimum_sampled_pair_separation": min_pair_distance(sol, masses9),
        }

    # 2-year Moon-inclusive pair: same tolerances/output epochs; half step.
    epochs2 = np.linspace(0.0, 2.0, 2001)
    lunar_runs = {}
    for label, max_step, rtol, atol in [("baseline", 0.00008, 2e-10, 2e-12),
                                       ("refined", 0.00004, 5e-11, 5e-13)]:
        sol = solve_ivp(model.acceleration_rhs(masses10), (0.0, 2.0), y10,
                        method="DOP853", rtol=rtol, atol=atol,
                        max_step=max_step, t_eval=epochs2)
        if not sol.success:
            raise RuntimeError(sol.message)
        lunar_runs[label] = {
            "max_step_GY": max_step, "rtol": rtol, "atol": atol,
            "function_evaluations": sol.nfev,
            "conservation": conservation(y10, sol.y[:, -1], masses10),
            "moon_osculating_envelopes": moon_envelopes(sol, masses10),
        }

    output = {
        "model": "Model B selective scaling",
        "force_model": "Newtonian mutual point-mass gravity",
        "excluded": ["J2", "tides", "general relativity", "small bodies", "ring particles"],
        "planetary_100_year_screen": planetary_runs,
        "moon_inclusive_2_year_screen": lunar_runs,
        "interpretation": "Finite-duration numerical screens only; not proof of geological-time stability or resonance.",
    }
    out = HERE / "MODEL_B_NUMERICAL_VERIFICATION_OUTPUT.json"
    out.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
