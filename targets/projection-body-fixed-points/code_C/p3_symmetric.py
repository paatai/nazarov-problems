"""S_3-symmetric sub-family of the finite (P_3) system, s_i = 1:
w^i_j = w, z_i = z, a_i = a, zeta_i = zeta = a + d.
  A = a + 8w + 4, H = z + 2w + 1, nu = z + w, sigma = c/(4A), kappa = sigma - 4H.
  (A): c = 16 zeta + 32 A nu + 4 A^2            ->  sigma = 4 zeta/A + 8 nu + A,  kappa = 4 zeta/A + 4 z + 8 w + a
  (L): kappa w = d + 4 w nu + 4 z              ->  4 z = 4 w^2 + a w + 4 zeta w / A - d
  (D): 4 A sigma z = sigma^2 a - 16 zeta + 32 sigma nu w + 64 nu^2
Scan (w, a/(4w^2), d) and report the sign of (D) residual on the realizable region.
"""
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def evaluate(w, a, d):
    zeta = a + d
    A = a + 8 * w + 4
    z = (4 * w * w + a * w + 4 * zeta * w / A - d) / 4
    if z <= 0:
        return None
    nu = z + w
    sigma = 4 * zeta / A + 8 * nu + A
    Dres = 4 * A * sigma * z - (sigma ** 2 * a - 16 * zeta + 32 * sigma * nu * w + 64 * nu ** 2)
    real = {
        "R1": 4 * w * w - a,
        "R2": 4 * nu * nu - zeta,
        "R3": sigma ** 2 * a - 16 * zeta,
        "R4": 4 * z * z + 8 * z * w - d,
    }
    return z, Dres, real, sigma


def scan():
    out = {"min_Dres_over_scale": None, "count_real": 0, "count_sign_change": 0}
    best = np.inf
    worst = -np.inf
    argmax = None
    ws = np.exp(np.linspace(np.log(1e-3), np.log(1e3), 121))
    ts = np.linspace(0.01, 0.99, 50)
    for w in ws:
        for tt in ts:
            a = tt * 4 * w * w
            ds = np.exp(np.linspace(np.log(1e-8), np.log(1e4), 200)) * (a + w * w)
            prev = None
            for d in ds:
                ev = evaluate(w, a, d)
                if ev is None:
                    prev = None
                    continue
                z, Dres, real, sigma = ev
                ok = all(v > 0 for v in real.values())
                scale = 4 * (a + 8 * w + 4) * sigma * z + 64 * (z + w) ** 2
                r = Dres / scale
                if ok:
                    out["count_real"] += 1
                    if r < best:
                        best = r
                    if r > worst:
                        worst = r
                        argmax = {"w": float(w), "a": float(a), "d": float(d), "z": float(z),
                                  "real": {k: float(v) for k, v in real.items()}}
                    if prev is not None and np.sign(prev) != np.sign(r):
                        out["count_sign_change"] += 1
                    prev = r
                else:
                    prev = None
    out["min_Dres_over_scale"] = float(best)
    out["max_Dres_over_scale"] = float(worst)
    out["argmax"] = argmax
    return out


if __name__ == "__main__":
    res = scan()
    print(json.dumps(res, indent=1))
    with open(os.path.join(HERE, "p3_symmetric.json"), "w") as fh:
        json.dump(res, fh, indent=1)
