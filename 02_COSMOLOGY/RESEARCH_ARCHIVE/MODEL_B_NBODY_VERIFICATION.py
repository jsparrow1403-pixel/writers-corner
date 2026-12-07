#!/usr/bin/env python3
"""Reproduce the Model B Newtonian verification screens.

Requirements: Python 3.10+, numpy, scipy.
Default runs:
  1) SUN-1268 + eight planets for 100 Gaussian dynamical years.
  2) SUN-1268 + eight planets + Earth-2319 Moon for 2 Gaussian years.

This is a point-mass Newtonian model. It excludes J2, tides, GR, rings,
asteroids, dwarf planets and all satellites except the Earth-2319 Moon.
"""
from __future__ import annotations
import argparse, csv, math
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp

G = 4.0 * math.pi**2
EARTH_MASS_IN_SOLAR = 3.0034896149156e-6
AU_KM = 149_597_870.7
EARTH_MOON_MASS_RATIO = 0.0123
MOON_E = 0.055
MOON_A_KM = 336_425.083
MOON_I_DEG, MOON_NODE_DEG, MOON_ARGP_DEG = 5.1, 30.0, 60.0
MOON_TRUE_ANOMALY_DEG = 270.0

# name, mass(Earth masses), a(AU), e, i(deg), Omega(deg), omega(deg), M0(deg)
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

def rotation_matrix(i_deg, node_deg, argp_deg):
    I, O, W = map(math.radians, (i_deg, node_deg, argp_deg))
    RzO = np.array([[math.cos(O), -math.sin(O), 0.0],
                    [math.sin(O),  math.cos(O), 0.0],
                    [0.0, 0.0, 1.0]])
    RxI = np.array([[1.0, 0.0, 0.0],
                    [0.0, math.cos(I), -math.sin(I)],
                    [0.0, math.sin(I),  math.cos(I)]])
    RzW = np.array([[math.cos(W), -math.sin(W), 0.0],
                    [math.sin(W),  math.cos(W), 0.0],
                    [0.0, 0.0, 1.0]])
    return RzO @ RxI @ RzW

def solve_kepler(M, e):
    M = M % (2.0 * math.pi)
    E = M
    for _ in range(100):
        d = (E - e * math.sin(E) - M) / (1.0 - e * math.cos(E))
        E -= d
        if abs(d) < 1e-14:
            return E
    raise RuntimeError("Kepler equation failed to converge")

def orbital_state(a, e, i, node, argp, M_deg, mu):
    M = math.radians(M_deg)
    E = solve_kepler(M, e)
    n = math.sqrt(mu / a**3)
    den = 1.0 - e * math.cos(E)
    r_pf = np.array([a * (math.cos(E) - e),
                     a * math.sqrt(1.0 - e*e) * math.sin(E), 0.0])
    v_pf = np.array([-a*n*math.sin(E)/den,
                     a*n*math.sqrt(1.0-e*e)*math.cos(E)/den, 0.0])
    R = rotation_matrix(i, node, argp)
    return R @ r_pf, R @ v_pf

def planet_initial_state():
    masses = np.array([1.0] + [b[1] * EARTH_MASS_IN_SOLAR for b in BODIES])
    helio = []
    for name, me, a, e, inc, node, argp, M0 in BODIES:
        helio.append(orbital_state(a, e, inc, node, argp, M0,
                                  G * (1.0 + me * EARTH_MASS_IN_SOLAR)))
    star_r = -sum(masses[j+1] * helio[j][0] for j in range(8)) / masses.sum()
    star_v = -sum(masses[j+1] * helio[j][1] for j in range(8)) / masses.sum()
    r = np.vstack([star_r] + [star_r + x[0] for x in helio])
    v = np.vstack([star_v] + [star_v + x[1] for x in helio])
    return masses, np.concatenate([r.ravel(), v.ravel()])

def moon_initial_state(masses, y_planets):
    earth_index = 3
    moon_mass = 0.64 * EARTH_MASS_IN_SOLAR * EARTH_MOON_MASS_RATIO
    a = MOON_A_KM / AU_KM
    f = math.radians(MOON_TRUE_ANOMALY_DEG)
    e = MOON_E
    E = 2.0 * math.atan2(math.sqrt(1-e)*math.sin(f/2),
                         math.sqrt(1+e)*math.cos(f/2))
    M0 = (E - e*math.sin(E)) % (2.0*math.pi)
    rrel, vrel = orbital_state(a, e, MOON_I_DEG, MOON_NODE_DEG,
                              MOON_ARGP_DEG, math.degrees(M0),
                              G * (masses[earth_index] + moon_mass))
    r = y_planets[:27].reshape(9,3)
    v = y_planets[27:].reshape(9,3)
    r10 = np.vstack([r, r[earth_index] + rrel])
    v10 = np.vstack([v, v[earth_index] + vrel])
    m10 = np.append(masses, moon_mass)
    r10 -= np.sum(m10[:,None]*r10, axis=0)/m10.sum()
    v10 -= np.sum(m10[:,None]*v10, axis=0)/m10.sum()
    return m10, np.concatenate([r10.ravel(), v10.ravel()]), math.degrees(M0)

def rhs_factory(masses):
    n = len(masses)
    @__import__("numba").njit
    def acceleration_rhs(t, y):
        out = np.zeros_like(y)
        for i in range(n):
            out[3*i:3*i+3] = y[3*n+3*i:3*n+3*i+3]
            ax = ay = az = 0.0
            xi, yi, zi = y[3*i], y[3*i+1], y[3*i+2]
            for j in range(n):
                if i == j:
                    continue
                dx = y[3*j] - xi
                dy = y[3*j+1] - yi
                dz = y[3*j+2] - zi
                d2 = dx*dx + dy*dy + dz*dz
                fac = G * masses[j] * d2**(-1.5)
                ax += fac*dx; ay += fac*dy; az += fac*dz
            out[3*n+3*i] = ax
            out[3*n+3*i+1] = ay
            out[3*n+3*i+2] = az
        return out
    return acceleration_rhs

def invariants(y, masses):
    n = len(masses)
    r = y[:3*n].reshape(n,3)
    v = y[3*n:].reshape(n,3)
    energy = 0.5*np.sum(masses[:,None]*v*v)
    for i in range(n):
        for j in range(i+1,n):
            energy -= G*masses[i]*masses[j]/np.linalg.norm(r[j]-r[i])
    angular = np.sum(masses[:,None]*np.cross(r,v),axis=0)
    return energy, angular

def osculating_a_e(r, v, mu):
    h = np.cross(r,v)
    eps = 0.5*np.dot(v,v) - mu/np.linalg.norm(r)
    a = -mu/(2.0*eps)
    evec = np.cross(v,h)/mu - r/np.linalg.norm(r)
    return a, np.linalg.norm(evec)

def integrate(label, masses, y0, duration, max_step, rtol, atol, outdir):
    rhs = rhs_factory(masses)
    # Warm up Numba compilation before timing the integration.
    rhs(0.0, y0)
    sol = solve_ivp(rhs, (0.0,duration), y0, method="DOP853",
                    rtol=rtol, atol=atol, max_step=max_step)
    if not sol.success:
        raise RuntimeError(sol.message)
    E0,L0 = invariants(y0,masses)
    E1,L1 = invariants(sol.y[:,-1],masses)
    summary = {
        "run": label, "success": sol.success, "duration_GY": duration,
        "function_evaluations": sol.nfev, "output_states": sol.t.size,
        "relative_energy_change": (E1-E0)/abs(E0),
        "relative_angular_momentum_change": np.linalg.norm(L1-L0)/np.linalg.norm(L0),
    }
    n=len(masses)
    names=["SUN-1268"]+[b[0] for b in BODIES]+(["Earth-2319 Moon"] if n==10 else [])
    ranges={name:[math.inf,0.0,math.inf,0.0] for name in names[1:]}
    stride=max(1,sol.t.size//100000)
    for k in range(0,sol.t.size,stride):
        rr=sol.y[:3*n,k].reshape(n,3)
        vv=sol.y[3*n:,k].reshape(n,3)
        for j,name in enumerate(names[1:],start=1):
            aa,ee=osculating_a_e(rr[j]-rr[0],vv[j]-vv[0],
                                 G*(masses[0]+masses[j]))
            z=ranges[name]
            z[0]=min(z[0],aa); z[1]=max(z[1],aa)
            z[2]=min(z[2],ee); z[3]=max(z[3],ee)
    with (outdir/f"{label}_summary.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.writer(f); w.writerow(["body","a_min_AU","a_max_AU","e_min","e_max"])
        for name,z in ranges.items(): w.writerow([name,*z])
    return summary

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--outdir",default="model_b_verification_output")
    ap.add_argument("--skip-100y",action="store_true")
    ap.add_argument("--skip-moon",action="store_true")
    args=ap.parse_args()
    outdir=Path(args.outdir); outdir.mkdir(parents=True,exist_ok=True)
    masses,y0=planet_initial_state()
    reports=[]
    if not args.skip_100y:
        reports.append(integrate("planetary_100y",masses,y0,100.0,0.001,2e-10,2e-12,outdir))
    if not args.skip_moon:
        m10,y10,M0=moon_initial_state(masses,y0)
        reports.append(integrate("lunar_2y",m10,y10,2.0,0.00004,5e-11,5e-13,outdir))
        print(f"Moon epoch mean anomaly: {M0:.10f} deg")
    with (outdir/"run_summary.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=reports[0].keys()); w.writeheader(); w.writerows(reports)
    for report in reports: print(report)

if __name__ == "__main__":
    main()
