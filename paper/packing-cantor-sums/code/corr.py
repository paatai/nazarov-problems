"""Correlation integral of nu = mu_a * mu_b (numerical evidence only).

C(r) = P(|A + B| <= r), A = (1-a) sum eps_j a^j, B = (1-b) sum eps'_j b^j,
eps i.i.d. with P(+-1) = 1/4, P(0) = 1/2 (the difference variables of Section 2.2 of the paper).
Truncating A after N digits and B after M digits moves A + B by at most
e = a^N + b^M, so
    P(|A_N + B_M| <= r - e) <= C(r) <= P(|A_N + B_M| <= r + e).
Both sides are computed exactly (sorted atoms + cumulative weights).
Output: E(r) = r^{-s} C(r), as lower/upper bounds.
"""
import sys
import numpy as np


def atoms(a, n):
    v = np.zeros(1)
    w = np.ones(1)
    for j in range(n):
        h = (1 - a) * a ** j
        v = np.concatenate((v - h, v, v + h))
        w = np.concatenate((0.25 * w, 0.5 * w, 0.25 * w))
    return v, w


def corr(a, b, N, M, radii):
    va, wa = atoms(a, N)
    vb, wb = atoms(b, M)
    order = np.argsort(vb, kind="stable")
    vb, wb = vb[order], wb[order]
    cw = np.concatenate(([0.0], np.cumsum(wb)))
    e = a ** N + b ** M
    out = []
    for r in radii:
        res = []
        for rr in (r - e, r + e):
            if rr <= 0:
                res.append(0.0)
                continue
            lo = np.searchsorted(vb, -va - rr, side="left")
            hi = np.searchsorted(vb, -va + rr, side="right")
            res.append(float(np.dot(wa, cw[hi] - cw[lo])))
        out.append(tuple(res))
    return out, e


def dims(a, b):
    da = np.log(2) / np.log(1 / a)
    db = np.log(2) / np.log(1 / b)
    return da, db, da + db


def run(a, b, N, M, base, nmax, label):
    da, db, s = dims(a, b)
    radii = [base ** n for n in range(1, nmax + 1)]
    res, e = corr(a, b, N, M, radii)
    print(f"# {label}: a={a} b={b} d_a={da:.4f} d_b={db:.4f} s={s:.4f} "
          f"theta=log b/log a={np.log(b)/np.log(a):.6f} N={N} M={M} trunc e={e:.2e}")
    print("# n  r=base^n  E_lo(r)  E_hi(r)")
    for n, (r, (lo, hi)) in enumerate(zip(radii, res), start=1):
        if r < 20 * e:
            break
        print(f"{n:3d} {r:.3e} {lo / r ** s:9.4f} {hi / r ** s:9.4f}")
    sys.stdout.flush()


if __name__ == "__main__":
    cases = {
        "irr1": (0.1, 0.13, 12, 13, 0.1, 12),
        "irr2": (0.15, 0.27, 14, 15, 0.15, 12),
        "irr3": (0.05, 0.07, 9, 10, 0.05, 10),
        "rat1": (0.01, 0.1, 6, 12, 0.1, 12),
        "rat2": (1 / 9, 1 / 3, 12, 15, 1 / 3, 14),
        "near": (0.01, 0.1001, 6, 12, 0.1001, 12),
        "crit": (0.2, 2 ** (-1 / (1 - np.log(2) / np.log(5))), 14, 15, 0.2, 12),
    }
    which = sys.argv[1:] or list(cases)
    for k in which:
        a, b, N, M, base, nmax = cases[k]
        run(a, b, N, M, base, nmax, k)
