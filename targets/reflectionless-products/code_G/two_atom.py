"""Symmetric self-similar clusters with two atoms per scale period (evidence only).

nu = sum_j lambda^{j kappa} [ (delta_{lambda^j} + delta_{-lambda^j}) + w (delta_{theta lambda^j} + delta_{-theta lambda^j}) ],
1 < theta < lambda, w > 0. The field is linear in nu: W(t) = f(t) + w g(t), where f and g are the fields of the
one-atom clusters through 1 and through theta (weight 1). By the scaling W(lambda t) = lambda^{kappa-beta} W(t) and
oddness, W = 0 on all atoms iff f(1) + w g(1) = 0 and f(theta) + w g(theta) = 0, i.e. iff
D(kappa) = f(1) g(theta) - f(theta) g(1) = 0 and w = -f(1)/g(1) > 0.
(H1) fails at 0 iff kappa <= beta/2. We scan kappa for zeros of D with w > 0.
"""
import numpy as np
from scipy.optimize import brentq
from sym_cluster import field


def parts(kap, lam, beta, th):
    f1 = field(1.0, lam, kap, beta, [1.0], [1.0])
    g1 = field(1.0, lam, kap, beta, [th], [1.0])
    f2 = field(th, lam, kap, beta, [1.0], [1.0])
    g2 = field(th, lam, kap, beta, [th], [1.0])
    return f1, g1, f2, g2


def D(kap, lam, beta, th):
    f1, g1, f2, g2 = parts(kap, lam, beta, th)
    return f1 * g2 - f2 * g1


if __name__ == "__main__":
    for beta in [0.3, 0.5, 0.8]:
        for lam in [2.0, 4.0, 20.0]:
            for e in [0.05, 0.25, 0.5, 0.75, 0.95]:
                th = lam ** e
                ks = np.linspace(0.005, 1 + beta - 0.005, 400)
                vals = np.array([D(k, lam, beta, th) for k in ks])
                found = []
                for i in range(len(ks) - 1):
                    if np.isfinite(vals[i]) and np.isfinite(vals[i + 1]) and vals[i] * vals[i + 1] < 0:
                        r = brentq(D, ks[i], ks[i + 1], args=(lam, beta, th), xtol=1e-13)
                        f1, g1, f2, g2 = parts(r, lam, beta, th)
                        w = -f1 / g1
                        res = max(abs(f1 + w * g1), abs(f2 + w * g2))
                        found.append((round(r, 7), float('%.6g' % w), float('%.1e' % res)))
                pos = [x for x in found if x[1] > 0]
                low = [x for x in pos if x[0] <= beta / 2]
                print(f"beta={beta} lam={lam:g} theta=lam^{e} ({th:.5g}): zeros (kappa, w, residual) = {found}; "
                      f"with w>0: {pos}; with w>0 and kappa<=beta/2: {low}")
