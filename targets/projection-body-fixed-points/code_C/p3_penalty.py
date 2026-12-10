"""Penalty search for a feasible point of the finite (P_3) system (Prop. 2.2 of constructor_C.md), s_i = 1.

Unknowns (all > 0, log-parametrized): c, a(3), w(6), z(3), d(3)   [zeta = a + d, so d > 0 is built in].
Residuals: (A_i), (L_ij), (D_i), scaled to be dimensionless.
Inequalities (need > 0): kappa_i, 4 w^i_j w^i_k - a_i, 4 nu_ij nu_ik - zeta_i, sigma_i^2 a_i - 16 zeta_i.
Objective: sum res^2 + lam * sum max(0, tau - margin)^2.
Prints the best objective; objective ~ 0 with tau > 0 means a strictly feasible point of the finite system.
"""
import json
import os
import sys
import warnings

import numpy as np
from scipy.optimize import least_squares

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
PAIRS6 = [(i, j) for i in range(3) for j in range(3) if i != j]


def unpack(lx):
    x = np.exp(np.clip(lx, -30, 30))
    c = x[0]
    a = x[1:4]
    w = np.zeros((3, 3))
    for n, (i, j) in enumerate(PAIRS6):
        w[i, j] = x[4 + n]
    z = x[10:13]
    d = x[13:16]
    return c, a, w, z, d


def quantities(lx, s=np.ones(3)):
    c, a, w, z, d = unpack(lx)
    zeta = a + d
    A = np.zeros(3)
    H = np.zeros(3)
    nu = np.zeros((3, 3))
    for i in range(3):
        j, k = [x for x in range(3) if x != i]
        A[i] = a[i] + 4 * s[j] * w[i, k] + 4 * s[k] * w[i, j] + 4 * s[j] * s[k]
        H[i] = z[i] + w[j, i] + w[k, i] + s[i]
        for jj in (j, k):
            nu[i, jj] = z[jj] + w[i, jj]
    sig = c / (4 * A)
    kap = sig - 4 * H
    res = []
    for i in range(3):
        j, k = [x for x in range(3) if x != i]
        l = c * s[i]
        r = 16 * s[i] ** 2 * zeta[i] + 16 * s[i] * (A[j] * nu[i, j] + A[k] * nu[i, k]) + 4 * A[j] * A[k]
        res.append((l - r) / (l + r))
    for (i, j) in PAIRS6:
        k = 3 - i - j
        l = kap[i] * w[i, j]
        r = d[k] + 4 * w[j, i] * nu[k, j] + 4 * s[i] * z[j]
        res.append((l - r) / (abs(l) + r + sig[i] * w[i, j]))
    for i in range(3):
        j, k = [x for x in range(3) if x != i]
        l = c * z[i]
        t1 = sig[i] ** 2 * a[i]
        t2 = 16 * s[i] ** 2 * zeta[i]
        t3 = 16 * sig[i] * (s[k] * nu[k, i] * w[i, j] + s[j] * nu[j, i] * w[i, k]) + 64 * s[j] * s[k] * nu[k, i] * nu[j, i]
        res.append((l - (t1 - t2 + t3)) / (l + t1 + t2 + t3))
    marg = []
    for i in range(3):
        j, k = [x for x in range(3) if x != i]
        marg.append(kap[i] / (abs(kap[i]) + 4 * H[i]))
        bc = 4 * w[i, j] * w[i, k]
        marg.append((bc - a[i]) / (bc + a[i]))
        bn = 4 * nu[i, j] * nu[i, k]
        marg.append((bn - zeta[i]) / (bn + zeta[i]))
        g = sig[i] ** 2 * a[i]
        marg.append((g - 16 * zeta[i]) / (g + 16 * zeta[i]))
    return np.array(res), np.array(marg), dict(c=c, a=a, w=w, z=z, d=d, zeta=zeta, A=A, H=H, sig=sig, kap=kap)


def fun(lx, lam, tau):
    r, m, _ = quantities(lx)
    pen = np.sqrt(lam) * np.maximum(0.0, tau - m)
    out = np.concatenate([r, pen])
    out[~np.isfinite(out)] = 1e3
    return out


def run(seed, ntrial, lam=10.0, tau=0.02):
    rng = np.random.default_rng(seed)
    best = None
    hist = []
    for t in range(ntrial):
        lx0 = rng.normal(-1.0, 1.5, 16)
        lx0[0] = np.log(64.0) + rng.normal(0, 1.0)
        sol = least_squares(fun, lx0, args=(lam, tau), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=6000)
        r, m, q = quantities(sol.x)
        obj = float(np.sum(sol.fun ** 2))
        hist.append(obj)
        if best is None or obj < best["obj"]:
            best = {"obj": obj, "res_max": float(np.max(np.abs(r))), "marg_min": float(np.min(m)),
                    "marg": [float(v) for v in m], "lx": [float(v) for v in sol.x],
                    "q": {k: (np.asarray(v).tolist()) for k, v in q.items()}}
    return best, hist


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    ntrial = int(sys.argv[2]) if len(sys.argv) > 2 else 50
    tau = float(sys.argv[3]) if len(sys.argv) > 3 else 0.02
    best, hist = run(seed, ntrial, tau=tau)
    hist = np.sort(hist)
    print("objective quantiles:", np.round(hist[:10], 6), "...")
    print("best obj", best["obj"], "res_max", best["res_max"], "marg_min", best["marg_min"])
    print("margins", np.round(best["marg"], 4))
    with open(os.path.join(HERE, f"p3_penalty_seed{seed}_tau{tau}.json"), "w") as fh:
        json.dump({"best": best, "sorted_objectives": [float(h) for h in hist]}, fh, indent=1)
