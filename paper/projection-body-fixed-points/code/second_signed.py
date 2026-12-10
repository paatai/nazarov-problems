"""Second sign-changing solution (found by deflation in signed_solution.py): refine and test coefficient decay."""
import json, os, sys
import numpy as np
from numpy.polynomial import chebyshev as C
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from newton_search import Disc, fit
from signed_solution import deflated_newton, refine

HERE = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(1)
n = 48
D = Disc(n=n)
tt = np.linspace(0, 1, 2001)
known = [np.zeros(n), np.eye(n)[0].copy()]
out = {}
for i in range(400):
    amp = [0.3, 0.8, 1.5, 3.0][i % 4]; deg = 1 + (i // 4) % 8
    a = rng.normal(0, amp, deg + 1)
    c0 = fit(n, lambda t: np.exp(C.chebval(2 * t - 1, a)))
    if i % 3 == 2:
        c0 = fit(n, lambda t: C.chebval(2 * t - 1, a))
    c, nr, ok = deflated_newton(D, c0, known)
    if ok:
        v = C.chebval(2 * tt - 1, c)
        if abs(v[0] + 1.5250987) < 1e-3:
            for m in (48, 64, 96):
                (cm, nrm, itm, okm), _ = refine(c, m)
                out[f"n={m}"] = {"converged": bool(okm), "res": float(nrm),
                                 "abs_coef": [float(abs(x)) for x in cm[:40]],
                                 "psi(0)": float(C.chebval(-1, cm)), "psi(1)": float(C.chebval(1, cm)),
                                 "min": float(C.chebval(2 * tt - 1, cm).min()),
                                 "int_psi": float(np.trapezoid(C.chebval(2 * tt - 1, cm), tt))}
            out["profile_t_psi"] = [[float(x), float(C.chebval(2 * x - 1, cm))] for x in np.linspace(0, 1, 11)]
            break
        known.append(c)
json.dump(out, open(os.path.join(HERE, "second_signed.json"), "w"), indent=1)
for k, v in out.items():
    if k.startswith("n="):
        print(k, v["converged"], v["res"], v["psi(0)"], v["psi(1)"], v["min"], v["int_psi"])
        print("  |c_k| k=0..39 step 4:", ["%.1e" % x for x in v["abs_coef"][::4]])
print(out.get("profile_t_psi"))
