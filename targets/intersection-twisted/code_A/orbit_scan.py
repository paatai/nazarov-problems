"""Amplitude scan for a single symmetric spike (evidence only).

rho_0(theta) = 1 + A * exp(-(1 - |<theta, e3>|) / s^2).  For each A: the orbit K_j = I^j K_0 (j <= NSTEPS),
D_j (upper bound for d_BM(K_j, B_3), inertia position), beta deficit, inertia condition number.
Usage: python3 orbit_scan.py L s A1 A2 ...
"""
import sys

L_arg, s_arg, amps = sys.argv[1], float(sys.argv[2]), [float(a) for a in sys.argv[3:]]
sys.argv = [sys.argv[0], L_arg]
import numpy as np
import orbit_sh as o

NSTEPS = 30
beta_ball = 3 * np.pi ** 2 / 4
print(f"L={o.L}, spike width s={s_arg}, steps={NSTEPS}")
for A in amps:
    rho = 1 + A * np.exp(-(1 - np.abs(o.X[..., 2])) / s_arg ** 2)
    a_rho = o.analysis(rho)
    Ds, defs, conds = [], [], []
    for j in range(NSTEPS + 1):
        D, cond = o.bm_proxy(rho, a_rho)
        a_next = o.MULT[:, None] * o.analysis(rho ** 2)
        rho_next = o.synthesis(a_next)
        defs.append(beta_ball - o.vol(rho_next) / o.vol(rho) ** 2)
        Ds.append(D)
        conds.append(cond)
        sc = 1.0 / np.mean(rho_next)
        rho, a_rho = rho_next * sc, a_next * sc
    Ds, defs = np.array(Ds), np.array(defs)
    first = next((j for j in range(len(Ds)) if Ds[j] < 1.05 and Ds[j:].max() < 1.05), None)
    print(f"\nA={A:5.2f}: beta-deficit j=0 {defs[0]:.3e}, j={NSTEPS} {defs[-1]:.3e}; monotone={bool(np.all(np.diff(defs) <= 1e-12))}; "
          f"max_j D_j={Ds.max():.3f}; D_j<1.05 for all j>={first}; inertia cond j=0 {conds[0]:.3f} -> j={NSTEPS} {conds[-1]:.3f}")
    print("   D_j: " + " ".join(f"{d:.3f}" for d in Ds))
    print("   cond_j: " + " ".join(f"{c:.2f}" for c in conds))
