"""Constructor K, scratch numerics (evidence only).

Direct test of (LG_kappa) of Theorem K.8 on the exact discretizations used there:
nu_star = Lebesgue + sum_j 2^{-j} delta_{r_j} (r_j: 0, 1/2, 1/3, 2/3, 1/4, 3/4, 1/5, ...),
level n: atoms r_1..r_n and one particle of weight 2^{-n} in each dyadic cell (at an irrational offset).
Only the cyclic order of the weights matters for the discrete minimizer.
Printed per level: min ratio over gaps with an endpoint atom r_j, j < n (the gaps of (LG));
min ratio over all gaps; min ratio over medium-medium gaps; one-sided PLG constant
(max over particles and sides of mass/distance, normalized total mass 1); punctured energy
sum_{i != j} c_i c_j |q_i - q_j|^{-beta} (normalized weights); field residual.
"""
import os
import sys
from math import gcd

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from dg_test import solve, ratios  # noqa: E402
from dg_refine import field_resid  # noqa: E402


def rationals(n):
    out, d = [], 1
    while len(out) < n:
        for a in range(d):
            if gcd(a, d) == 1:
                out.append(a / d)
                if len(out) == n:
                    break
        d += 1
    return out


def config(n):
    r = rationals(n)
    pos = list(r)
    w = [2.0 ** (-(j + 1)) for j in range(n)]
    kind = list(range(1, n + 1))
    off = 2.0 ** (-n) * (np.sqrt(2.0) - 1.0) / 10.0
    for i in range(2 ** n):
        pos.append((i + 0.5) * 2.0 ** (-n) + off)
        w.append(2.0 ** (-n))
        kind.append(0)
    order = np.argsort(pos, kind="stable")
    return np.array(w)[order], np.array(kind)[order]


def plg_one_sided(q, c):
    N = len(q)
    qq = np.concatenate([q, q + 1.0])
    cc = np.concatenate([c, c])
    best = 0.0
    for i in range(N):
        d = qq[i + 1:i + N] - q[i]
        m = np.cumsum(cc[i + 1:i + N])
        k = d <= 1.0
        best = max(best, np.max(m[k] / d[k]))
    return best


def punctured_energy(q, c, b):
    D = np.abs(q[:, None] - q[None, :])
    D = np.minimum(D, 1.0 - D)
    np.fill_diagonal(D, 1.0)
    E = np.outer(c, c) * D ** (-b)
    np.fill_diagonal(E, 0.0)
    return E.sum()


if __name__ == "__main__":
    b = float(sys.argv[1])
    nmax = int(sys.argv[2])
    for n in range(2, nmax + 1):
        c, kind = config(n)
        q, cc, gn = solve(c, b)
        r = ratios(q, cc)
        nxt = np.roll(kind, -1)
        heavy = ((kind >= 1) & (kind < n)) | ((nxt >= 1) & (nxt < n))
        med = (kind == 0) & (nxt == 0)
        i = int(np.where(heavy)[0][np.argmin(r[heavy])])
        plg = max(plg_one_sided(q, cc), plg_one_sided(np.sort(-q) + 1.0, cc[::-1]))
        print(f"beta={b} n={n:2d} N={len(c):5d} fieldres={field_resid(q, cc, b):.1e} "
              f"LG-min={r[heavy].min():.4f} (atoms {kind[i]},{nxt[i]}) all-min={r.min():.4f} "
              f"medium-min={r[med].min() if med.any() else float('nan'):.4f} "
              f"PLG1={plg:.3f} Epunct={punctured_energy(q, cc, b):.4f}", flush=True)
