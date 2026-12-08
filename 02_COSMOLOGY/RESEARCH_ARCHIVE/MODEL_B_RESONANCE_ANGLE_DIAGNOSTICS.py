#!/usr/bin/env python3
"""Screen candidate mean-motion resonance angles in the Model B planetary system.

Requires NumPy and SciPy. Place beside the Model B ephemeris generator.
Run: python MODEL_B_RESONANCE_ANGLE_DIAGNOSTICS.py

The 100-year integration is a screening interval only. A bounded angle over
a short interval is not sufficient proof of resonance; the output records
unwrapped angle ranges and whether a full 360-degree circulation was sampled.
"""
from __future__ import annotations
import importlib.util
import json
import math
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "MODEL_B_NUMERICAL_EPHEMERIS_GENERATOR.py"
spec = importlib.util.spec_from_file_location("model_b", SOURCE)
model = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(model)

G = model.G
N = 9  # star + eight planets


def elements(r: np.ndarray, v: np.ndarray, mu: float) -> dict:
    h = np.cross(r, v)
    hnorm = np.linalg.norm(h)
    hhat = h / hnorm
    rnorm = np.linalg.norm(r)
    evec = np.cross(v, h) / mu - r / rnorm
    e = float(np.linalg.norm(evec))
    energy = 0.5 * float(np.dot(v, v)) - mu / rnorm
    a = -mu / (2.0 * energy)
    nvec = np.cross([0.0, 0.0, 1.0], h)
    nnorm = np.linalg.norm(nvec)
    if e < 1e-12:
        raise RuntimeError("Periapsis is undefined for a nearly circular orbit")
    if nnorm < 1e-14:
        # Equatorial orbit: the ascending node is undefined, but longitude
        # of periapsis is well-defined in the reference plane. Set Omega=0
        # and measure omega directly from the reference x-axis.
        Omega = 0.0
        omega = math.atan2(float(evec[1]), float(evec[0]))
    else:
        nhat = nvec / nnorm
        Omega = math.atan2(nhat[1], nhat[0])
        omega = math.atan2(float(np.dot(np.cross(nhat, evec), hhat)),
                           float(np.dot(nhat, evec)))
    nu = math.atan2(float(np.dot(np.cross(evec, r), hhat)),
                    float(np.dot(evec, r)))
    E = 2.0 * math.atan2(math.sqrt(1-e) * math.sin(nu/2),
                         math.sqrt(1+e) * math.cos(nu/2))
    M = E - e * math.sin(E)
    varpi = Omega + omega
    lam = M + varpi
    return {"a": a, "e": e, "varpi": varpi, "lambda": lam}


def wrap_deg(x):
    return (np.degrees(x) + 180.0) % 360.0 - 180.0


def angle_summary(angle_rad: np.ndarray) -> dict:
    deg = np.degrees(np.unwrap(angle_rad))
    wrapped = wrap_deg(angle_rad)
    return {
        "wrapped_min_deg": float(np.min(wrapped)),
        "wrapped_max_deg": float(np.max(wrapped)),
        "unwrapped_start_deg": float(deg[0]),
        "unwrapped_end_deg": float(deg[-1]),
        "unwrapped_span_deg": float(np.max(deg) - np.min(deg)),
        "net_change_deg": float(deg[-1] - deg[0]),
        "sampled_full_circulation": bool(np.max(deg) - np.min(deg) >= 300.0),
        "warning": "A short bounded-looking interval is not proof of resonance."
    }


def main():
    masses10, y10 = model.build_initial_state()
    # Remove the Moon and rebuild a correctly packed nine-body state.
    r10 = y10[:3*len(masses10)].reshape(len(masses10), 3)
    v10 = y10[3*len(masses10):].reshape(len(masses10), 3)
    masses = masses10[:N].copy()
    r = r10[:N].copy()
    v = v10[:N].copy()
    r -= np.sum(masses[:, None] * r, axis=0) / np.sum(masses)
    v -= np.sum(masses[:, None] * v, axis=0) / np.sum(masses)
    y0 = np.concatenate([r.ravel(), v.ravel()])
    t_eval = np.linspace(0.0, 100.0, 20001)
    sol = solve_ivp(model.acceleration_rhs(masses), (0.0, 100.0), y0,
                    method="DOP853", rtol=1e-11, atol=1e-13,
                    max_step=0.00075, t_eval=t_eval)
    if not sol.success:
        raise RuntimeError(sol.message)

    # Index map: star 0, planets I..VIII are 1..8.
    lam = {i: [] for i in range(1, 9)}
    varpi = {i: [] for i in range(1, 9)}
    for k in range(sol.y.shape[1]):
        r = sol.y[:3*N, k].reshape(N, 3)
        v = sol.y[3*N:, k].reshape(N, 3)
        for i in range(1, 9):
            el = elements(r[i] - r[0], v[i] - v[0],
                          G * (masses[0] + masses[i]))
            lam[i].append(el["lambda"])
            varpi[i].append(el["varpi"])

    lam = {i: np.asarray(x) for i, x in lam.items()}
    varpi = {i: np.asarray(x) for i, x in varpi.items()}

    # 5:2 Jupiter/Saturn candidates: 5 lambda_S - 2 lambda_J - 3 varpi_J/S.
    # 2:1 Uranus/Neptune candidates: 2 lambda_N - lambda_U - varpi_U/N.
    angles = {
        "Planet_V_Planet_VI_5to2_eccentricity_type_V":
            5*lam[6] - 2*lam[5] - 3*varpi[5],
        "Planet_V_Planet_VI_5to2_eccentricity_type_VI":
            5*lam[6] - 2*lam[5] - 3*varpi[6],
        "Planet_VII_Planet_VIII_2to1_eccentricity_type_VII":
            2*lam[8] - lam[7] - varpi[7],
        "Planet_VII_Planet_VIII_2to1_eccentricity_type_VIII":
            2*lam[8] - lam[7] - varpi[8],
    }
    output = {
        "model": "Model B",
        "duration_GY": 100.0,
        "sample_count": int(len(t_eval)),
        "integrator": "DOP853",
        "rtol": 1e-11,
        "atol": 1e-13,
        "max_step_GY": 0.00075,
        "force_model": "Newtonian mutual point-mass gravity; star + eight planets",
        "candidate_angles": {name: angle_summary(angle)
                             for name, angle in angles.items()},
        "interpretation": (
            "Diagnostic only. A candidate resonance requires a sufficiently long "
            "integration showing bounded libration of a valid critical angle, "
            "with robustness to timestep refinement and physical-model changes."
        )
    }
    out = HERE / "MODEL_B_RESONANCE_ANGLE_DIAGNOSTICS.json"
    out.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
