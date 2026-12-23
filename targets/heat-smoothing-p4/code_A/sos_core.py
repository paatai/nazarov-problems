# Curated by Paata Ivanisvili
# Core of the dimension-free sum-of-squares program for p = 4 in Gauss space (see constructor_A2.md, Section 3), as functions:
#   build(d, D)        -> targets, blocks, exact contributions of all channel forms, scalings;
#   margin(P, lam)     -> largest s such that all (scaled) B_{l,j} >= s I and all orbit equations hold for lambda = lam;
#   lam_max(P, lo, hi) -> bisection for the largest lambda with margin > tol.
# usage: python3 sos_core.py d D lo hi   (lo, hi: bracket for lambda / d)
import sys
from fractions import Fraction as Fr
from math import comb, factorial
import numpy as np
import cvxpy as cp
from sos_all_dim import canon

_kc = {}


def h_exact(l, j):
    h = [Fr((-1) ** t * comb(l - 2 * j + t, t), comb(j, t)) for t in range(j + 1)]
    return [x / h[j] for x in h]


def kernel(l, j, p, p2, i):
    key = (l, j, p, p2, i)
    if key not in _kc:
        hr = h_exact(l, j)
        s = Fr(0)
        for t in range(min(i, j) + 1):
            for u in range(min(i - t, j - t) + 1):
                if j - t - u > p - i:
                    continue
                for v in range(min(i - t - u, j - t) + 1):
                    if j - t - v > p2 - i:
                        continue
                    s += hr[t] * comb(i, t) * comb(i - t, u) * comb(p - i, j - t - u) * comb(i - t - u, v) * comb(p2 - i, j - t - v)
        _kc[key] = s
    return _kc[key]


def patterns(d, D):
    for k12 in range(D + 1):
        for k13 in range(D + 1 - k12):
            for k14 in range(max(0, d - k12 - k13), D + 1 - k12 - k13):
                for k23 in range(D + 1 - max(k12, k13)):
                    for k24 in range(max(0, d - k12 - k23), D + 1 - k12 - k23):
                        for k34 in range(max(0, d - k13 - k23, d - k14 - k24), D + 1 - max(k13 + k23, k14 + k24)):
                            yield (k12, k13, k14, k23, k24, k34)


class Problem:
    pass


def build(d, D, jmax=99, keep=None):
    P = Problem()
    P.d, P.D = d, D
    coef = {}        # orbit -> |orbit| N(k) (exact, T-convention)
    K = {}
    for k in patterns(d, D):
        c, size = canon(k)
        if c not in coef:
            n = (k[0] + k[1] + k[2], k[0] + k[3] + k[4], k[1] + k[3] + k[5], k[2] + k[4] + k[5])
            num = den = 1
            for v in n:
                num *= factorial(v)
            for v in k:
                den *= factorial(v)
            coef[c] = size * Fr(num, den)
            K[c] = sum(k)
    P.orb = list(coef)
    P.oi = {o: i for i, o in enumerate(P.orb)}
    P.coef = [coef[o] for o in P.orb]
    P.K = [K[o] for o in P.orb]
    blocks = {}
    for a in range(d, D + 1):
        for b in range(d, a + 1):
            for k in range(b + 1):
                p, q = a - k, b - k
                for j in range(min(p, q, jmax) + 1):
                    if a == b and j % 2:
                        continue
                    if keep is None or keep(p + q, j, a, b, k):
                        blocks.setdefault((p + q, j), []).append((a, b, k))
    P.blocks = blocks
    P.contrib = {}
    P.scale = {}
    for key, idx in blocks.items():
        l, j = key
        s = []
        for (a, b, k) in idx:
            p, q = a - k, b - k
            v = sum(abs(kernel(l, j, p, p, i) * Fr(factorial(l), factorial(i) * factorial(p - i) ** 2 * factorial(q - p + i)))
                    for i in range(max(0, p - q), p + 1)) or Fr(1)
            s.append(float(np.sqrt(float(Fr(factorial(a) * factorial(b)) / v))))
        P.scale[key] = np.array(s)
        for I, (a, b, k) in enumerate(idx):
            p, q = a - k, b - k
            for J in range(I, len(idx)):
                c, e, k2 = idx[J]
                p2, q2 = c - k2, e - k2
                acc = {}
                dirs = ((p, q, p2, q2, k, k2), (p2, q2, p, q, k2, k)) if I != J else ((p, q, p2, q2, k, k2),)
                for (P1, Q1, P2, Q2, kk, kk2) in dirs:
                    for i in range(max(0, P2 - Q1), min(P1, P2) + 1):
                        w = kernel(l, j, P1, P2, i) * Fr(factorial(l), factorial(i) * factorial(P1 - i) * factorial(P2 - i) * factorial(Q1 - P2 + i))
                        if w:
                            o = P.oi[canon((kk, i, P1 - i, P2 - i, Q1 - P2 + i, kk2))[0]]
                            acc[o] = acc.get(o, Fr(0)) + w
                acc = {o: v for o, v in acc.items() if v}
                if acc:
                    P.contrib[(key, I, J)] = acc
    # normalized equations: sum coeff * B~ = (K/2 - lam) with B~ = scaled matrices
    P.lhs = [[] for _ in P.orb]
    for (key, I, J), acc in P.contrib.items():
        for o, v in acc.items():
            P.lhs[o].append((float(v / P.coef[o]) * P.scale[key][I] * P.scale[key][J], key, I, J))
    return P


def margin(P, lam, solver=cp.CLARABEL, extra=None):
    B = {key: cp.Variable((len(v), len(v)), PSD=True) for key, v in P.blocks.items()}
    s = cp.Variable()
    cons = [cp.sum(cp.hstack([c * B[key][I, J] for c, key, I, J in row])) == P.K[o] / 2 - lam if row else P.K[o] / 2 == lam
            for o, row in enumerate(P.lhs)]
    cons += [B[key] >> s * np.eye(len(v)) for key, v in P.blocks.items()] + [s <= 1]
    if extra:
        cons += extra(B)
    prob = cp.Problem(cp.Maximize(s), cons)
    try:
        prob.solve(solver=solver)
    except cp.error.SolverError:
        return None, None
    return (s.value if prob.status in ("optimal", "optimal_inaccurate") else None), {k: v.value for k, v in B.items()}


def lam_max(P, lo, hi, steps=9, tol=1e-6, verbose=True):
    best = None
    for _ in range(steps):
        mid = (lo + hi) / 2
        m, _B = margin(P, mid)
        ok = m is not None and m > tol
        if verbose:
            print("   lambda/d = %.5f: margin %s" % (mid / P.d, "%.2e" % m if m is not None else "solver failed"), flush=True)
        if ok:
            lo, best = mid, mid
        else:
            hi = mid
    return best


if __name__ == "__main__":
    d, D = int(sys.argv[1]), int(sys.argv[2])
    lo, hi = float(sys.argv[3]) * d, float(sys.argv[4]) * d
    P = build(d, D)
    print("d=%d D=%d: %d orbits, %d blocks, largest %d, %d Gram entries"
          % (d, D, len(P.orb), len(P.blocks), max(len(v) for v in P.blocks.values()), len(P.contrib)), flush=True)
    b = lam_max(P, lo, hi, steps=int(sys.argv[5]) if len(sys.argv) > 5 else 7)
    print("d=%d D=%d: feasible lambda/d = %s" % (d, D, "%.5f" % (b / d) if b else None))
