# Curated by Paata Ivanisvili
"""N121 A3: exact verification of polynomial certificates (integer arithmetic only, no floating point).
Input: integer coefficients (divided by 2^den_log2) of alpha, beta1, bb, lam1, lam2 in the monomials t^i w^j, w = R^2 = |z|^2, x = (t,z).
With beta = beta1 v + bb z, q = s v + c u (u unit, orthogonal to v, <u,z> = c' R) one has
   <q, D beta q> - d alpha - x.grad alpha - (t - gamma) = s^2 P + s c c' X + c^2 (c'^2 Y + (1-c'^2) W) + b0,
   P = d_t beta1, X = R (2 d_w beta1 + d_t bb) =: R Xi, W = bb, Y = bb + 2 w d_w bb, b0 = -d alpha - t alpha_t - 2 w alpha_w - t + gamma.
Put base = b0 + s1^2 lam1 - s2^2 lam2, P' = P - lam1 + lam2.  Checked on {t^2 + w <= 1, 0 <= w}:
   (1) alpha > 0, alpha^2 - beta1^2 - w bb^2 > 0;  (2) lam1 >= 0, lam2 >= 0;  (3) W + base > 0;  (4) P' + Y + 2 base > 0, 4 (P'+base)(Y+base) - w Xi^2 > 0.
(3), (4) say that the quadratic form s^2 (P'+base) + s (c c') X + (c c')^2 (Y+base) + c^2 (1-c'^2) (W+base) is positive for all unit q; since lam1 (s^2-s1^2) >= 0 and lam2 (s2^2-s^2) >= 0
for s1^2 <= s^2 <= s2^2, the certificate inequality holds strictly for these q.
Positivity of a polynomial on a box: all Bernstein coefficients are positive; boxes are halved until this holds or the box lies outside t^2 + w <= 1."""
import json, sys
from fractions import Fraction as Fr
from math import comb, gcd
import numpy as np


def add(*ps):
    r = {}
    for p in ps:
        for k, v in p.items(): r[k] = r.get(k, 0) + v
    return {k: v for k, v in r.items() if v}
def sc(c, p): return {k: c * v for k, v in p.items()}
def mul(p, q):
    r = {}
    for (a, b), v in p.items():
        for (e, f), u in q.items(): r[a + e, b + f] = r.get((a + e, b + f), 0) + v * u
    return r
def dt(p): return {(i - 1, j): i * v for (i, j), v in p.items() if i}
def dw(p): return {(i, j - 1): j * v for (i, j), v in p.items() if j}
T, ONE, w = {(1, 0): Fr(1)}, {(0, 0): Fr(1)}, {(0, 1): Fr(1)}


def bernstein(p):                                              # integer Bernstein coefficients (common positive factor removed) on t in [-1,1], w in [0,1]
    n = max(i for i, j in p); m = max(j for i, j in p); a = [[Fr(0)] * (m + 1) for _ in range(n + 1)]
    for (i, j), v in p.items():                                # t = 2x - 1
        for k in range(i + 1): a[k][j] += v * comb(i, k) * 2 ** k * (-1) ** (i - k)
    b = [[sum(Fr(comb(i, k) * comb(j, l), comb(n, k) * comb(m, l)) * a[k][l] for k in range(i + 1) for l in range(j + 1)) for j in range(m + 1)] for i in range(n + 1)]
    L = 1
    for r in b:
        for x in r: L = L * x.denominator // gcd(L, x.denominator)
    return np.array([[int(x * L) for x in r] for r in b], dtype=object)


def halves(n):                                                 # 2^n * matrices of the two halves
    A = np.array([[2 ** (n - i) * comb(i, k) if k <= i else 0 for k in range(n + 1)] for i in range(n + 1)], dtype=object); return A, A[::-1, ::-1]


def positive(p, strict=True, maxdepth=40):
    if not p: return (not strict), 0
    B = bernstein(p); n, m = B.shape[0] - 1, B.shape[1] - 1; Ht, Hw = halves(n), halves(m); stack = [(Fr(-1), Fr(1), Fr(0), Fr(1), B, 0)]; cnt = 0
    while stack:
        t0, t1, w0, w1, B, dep = stack.pop(); mt = Fr(0) if t0 <= 0 <= t1 else min(abs(t0), abs(t1))
        if mt * mt + w0 > 1: continue
        cnt += 1
        if (B > 0).all() if strict else (B >= 0).all(): continue
        if dep >= maxdepth: return False, cnt
        tm, wm = (t0 + t1) / 2, (w0 + w1) / 2
        if (tm * tm + wm <= 1) and B[0, 0] <= 0 and t0 * t0 + w0 <= 1 and strict: return False, cnt      # value at a corner of the domain is not positive
        if t1 - t0 >= w1 - w0: stack += [(t0, tm, w0, w1, Ht[0].dot(B), dep + 1), (tm, t1, w0, w1, Ht[1].dot(B), dep + 1)]
        else: stack += [(t0, t1, w0, wm, B.dot(Hw[0].T), dep + 1), (t0, t1, wm, w1, B.dot(Hw[1].T), dep + 1)]
    return True, cnt


def check(c):
    d = c['d']; g = Fr(*c['gamma']); s1, s2 = Fr(*c['s1sq']), Fr(*c['s2sq']); D = 2 ** c['den_log2']; a, b1, bb, l1, l2 = ({tuple(k): Fr(v, D) for k, v in zip(c['mons'], cf) if v} for cf in c['coeff'])
    b0 = add(sc(-d, a), sc(-1, mul(T, dt(a))), sc(-2, mul(w, dw(a))), sc(-1, T), sc(g, ONE)); base = add(b0, sc(s1, l1), sc(-s2, l2)); P = add(dt(b1), sc(-1, l1), l2); Xi = add(sc(2, dw(b1)), dt(bb)); Y = add(bb, sc(2, mul(w, dw(bb)))); PB, YB = add(P, base), add(Y, base)
    tests = [('alpha > 0', a, True), ('alpha^2 - |beta|^2 > 0', add(mul(a, a), sc(-1, mul(b1, b1)), sc(-1, mul(w, mul(bb, bb)))), True), ('lam1 >= 0', l1, False), ('lam2 >= 0', l2, False), ('W + base > 0', add(bb, base), True), ('trace > 0', add(PB, YB), True), ('determinant > 0', add(sc(4, mul(PB, YB)), sc(-1, mul(w, mul(Xi, Xi)))), True)]
    ok = True
    for name, p, st in tests: r, k = positive(p, st); ok &= r; print('   %-24s %s  (%d boxes)' % (name, r, k), flush=True)
    return ok


if __name__ == '__main__':
    for f in sys.argv[1:]:
        for c in json.load(open(f)):
            print('d = %d, gamma = %d/%d, s^2 in [%d/%d, %d/%d]' % (c['d'], *c['gamma'], *c['s1sq'], *c['s2sq'])); print('   ==> certificate', 'VERIFIED' if check(c) else 'NOT verified', flush=True)
