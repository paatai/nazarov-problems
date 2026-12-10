"""Gaussian limit of the symmetric difference ratio.

For fixed k and n -> infinity, sqrt(n) * max ||D_1 g||_p/||g||_p over symmetric g of degree <= k should tend to
F_p(k) = sup_{deg H <= k} ||H'||_{L^p(gamma)} / ||H||_{L^p(gamma)},  gamma = standard Gaussian.
We compute F_p(k) with Gauss-Hermite quadrature (exact for p = 6, where |H|^6 = H^6 is a polynomial) in the
orthonormal Hermite basis He_l/sqrt(l!), He_l' = l He_{l-1}, maximising with L-BFGS-B from random starts.
Usage: python3 gauss_limit.py p k1,k2,... [starts]
"""
import json
import sys

import numpy as np
from numpy.polynomial import hermite_e as He
from scipy.optimize import minimize


def setup(kmax, nodes=300):
    x, wq = He.hermegauss(nodes)
    wq = wq / wq.sum()
    V = np.zeros((nodes, kmax + 1))
    dV = np.zeros((nodes, kmax + 1))
    fact = 1.0
    for l in range(kmax + 1):
        if l > 0:
            fact *= l
        c = np.zeros(l + 1); c[l] = 1.0
        V[:, l] = He.hermeval(x, c) / np.sqrt(fact)
        if l > 0:
            c1 = np.zeros(l); c1[l - 1] = 1.0
            dV[:, l] = l * He.hermeval(x, c1) / np.sqrt(fact)
    return x, wq, V, dV


def best_ratio(p, k, x, wq, V, dV, starts, rng):
    A = dV[:, : k + 1]; B = V[:, : k + 1]

    def obj(c):
        a = A @ c; b = B @ c
        na = np.sum(wq * np.abs(a) ** p); nb = np.sum(wq * np.abs(b) ** p)
        val = -(np.log(na) - np.log(nb)) / p
        ga = (A.T @ (wq * np.abs(a) ** (p - 1) * np.sign(a))) / na
        gb = (B.T @ (wq * np.abs(b) ** (p - 1) * np.sign(b))) / nb
        return val, -(ga - gb)

    best = 0.0
    for s in range(starts):
        c0 = rng.standard_normal(k + 1) / np.sqrt(1.0 + np.arange(k + 1))
        res = minimize(obj, c0, jac=True, method="L-BFGS-B", options={"maxiter": 3000})
        best = max(best, float(np.exp(-res.fun)))
    return best


def main():
    p = float(sys.argv[1])
    ks = [int(t) for t in sys.argv[2].split(",")]
    starts = int(sys.argv[3]) if len(sys.argv) > 3 else 12
    rng = np.random.default_rng(1)
    x, wq, V, dV = setup(max(ks))
    for k in ks:
        F = best_ratio(p, k, x, wq, V, dV, starts, rng)
        print(json.dumps({"p": p, "k": k, "F": F, "F_over_sqrtk": F / np.sqrt(k)}), flush=True)


if __name__ == "__main__":
    main()
