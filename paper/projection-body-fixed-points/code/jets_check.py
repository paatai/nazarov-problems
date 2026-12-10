"""Check the jet identities of Proposition 6.2 on the computed sign-changing solutions S1, S2:
   psi(1) = psi(0)^2,  psi'(1) = -psi(0) psi'(0),  psi''(1) = (3/4) psi(0) psi''(0) + (3/8) psi'(0)^2.
Starts are Chebyshev fits of the saved profiles, refined by Newton (signed_solution.refine)."""
import json, os, sys
import numpy as np
from numpy.polynomial import chebyshev as C
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from signed_solution import refine

out = {}
for name, fn in (("S1", "signed_solution.json"), ("S2", "second_signed.json")):
    prof = np.array(json.load(open(os.path.join(HERE, fn)))["profile_t_psi"])
    c0 = C.chebfit(2 * prof[:, 0] - 1, prof[:, 1], len(prof) - 1)
    c = np.zeros(80); c[:len(c0)] = c0
    (c, nr, it, ok), _ = refine(c, 80)
    d1 = C.chebder(c) * 2; d2 = C.chebder(c, 2) * 4          # d/dt = 2 d/dx, x = 2t - 1
    p0, p1 = C.chebval(-1, c), C.chebval(1, c)
    q0, q1 = C.chebval(-1, d1), C.chebval(1, d1)
    r0, r1 = C.chebval(-1, d2), C.chebval(1, d2)
    out[name] = {"converged": bool(ok), "residual": float(nr), "psi(0)": float(p0),
                 "psi(1)-psi(0)^2": float(p1 - p0 ** 2),
                 "psi'(1)+psi(0)psi'(0)": float(q1 + p0 * q0), "psi'(0)": float(q0),
                 "psi''(1)-(3/4)psi(0)psi''(0)-(3/8)psi'(0)^2": float(r1 - 0.75 * p0 * r0 - 0.375 * q0 ** 2),
                 "psi''(1)": float(r1)}
    print(name, out[name])
json.dump(out, open(os.path.join(HERE, "jets_check.json"), "w"), indent=1)
