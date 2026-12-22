# Curated by Paata Ivanisvili
"""Numerical checks (evidence only) for the kernel  B_s = (2 area)^{-(s-sigma)} * B^{(sigma)},  1 < sigma <= 3 < s < d.
(1) vertex sum = 2(sigma-1) * sum over the vertices of (pq)^{-s} cos(th) sin(th)^{-(s-sigma)};
(2) multipliers b_l(tau) of B_s in R^d by direct quadrature on the cylinder: positive, and >= the multiplier of B^{(sigma)}.
"""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import numpy as np
from mpmath import mp, mpf
from scipy.special import eval_gegenbauer, roots_jacobi

mp.dps = 40
rng = np.random.default_rng(5)


def Bsig(p, q, r, sg):
    """kernel of targets/riesz-square-function, Theorem 2, at the vertex x; p=|x-y|, q=|x-z|, r=|y-z|"""
    Ky = (p * p + r * r - q * q) / (2 * p ** (sg + 1) * r ** (sg + 1))
    Kz = (q * q + r * r - p * p) / (2 * q ** (sg + 1) * r ** (sg + 1))
    return p ** (-sg - 1) * (r ** (1 - sg) - q ** (1 - sg)) + q ** (-sg - 1) * (r ** (1 - sg) - p ** (1 - sg)) + (sg - 1) * (Ky + Kz)


worst = 0
for s, sg in ((mpf('15.3'), mpf(2)), (mpf('31.7'), mpf(3)), (mpf('80.5'), mpf('1.5')), (mpf('4.2'), mpf('2.5'))):
    for _ in range(200):
        z = rng.normal(size=(3, 3)); p, q, r = [mp.sqrt(sum(mpf(float(v)) ** 2 for v in z[i] - z[j])) for i, j in ((0, 1), (0, 2), (1, 2))]
        co = lambda a, b, c: (a * a + b * b - c * c) / (2 * a * b)           # cosine of the angle between the sides a, b
        A = p * q * mp.sqrt(1 - co(p, q, r) ** 2)
        lhs = A ** (sg - s) * (Bsig(p, q, r, sg) + Bsig(p, r, q, sg) + Bsig(q, r, p, sg))
        O = lambda a, b, c: (a * b) ** (-s) * co(a, b, c) * (1 - co(a, b, c) ** 2) ** ((sg - s) / 2)
        rhs = 2 * (sg - 1) * (O(p, q, r) + O(p, r, q) + O(q, r, p))
        worst = max(worst, abs(lhs - rhs) / (abs(O(p, q, r)) + abs(O(p, r, q)) + abs(O(q, r, p))))
print('(1) vertex sums, 800 random triangles: largest relative error', mp.nstr(worst, 3))

print('(2) multipliers by quadrature (normalized by the integral of the absolute value)')
g, w = np.polynomial.legendre.leggauss(16)
seg = [0, .02, .05, .1, .2, .35, .5, .75, 1, 1.5, 2, 3, 4, 6, 9, 14, 20]
t = np.concatenate([(b - a) / 2 * g + (a + b) / 2 for a, b in zip(seg, seg[1:])]); wt = np.concatenate([(b - a) / 2 * w for a, b in zip(seg, seg[1:])])


def beta(t, c, sg):
    r2 = 4 * np.sinh(t / 2) ** 2 + 2 - 2 * c
    p, q, r = np.exp(t / 2), np.exp(-t / 2), np.sqrt(r2)
    return Bsig(p, q, r, sg)


for s, sg, d in ((4.5, 2.0, 9), (15.5, 2.0, 31), (15.5, 3.0, 60), (33.3, 2.0, 70), (33.3, 3.0, 34), (62.5, 2.5, 99)):
    out = []
    for l in (0, 1, 2, 3, 4):
        res = []
        for e in (sg, s):                                   # e = sigma: kernel B^(sigma); e = s: kernel B_s
            a = (d - 3 - (e - sg)) / 2
            x, wx = roots_jacobi(220, a, a)
            P = eval_gegenbauer(l, (d - 2) / 2, x) / eval_gegenbauer(l, (d - 2) / 2, 1.0)
            F = np.array([np.sum(wx * P * beta(tt, x, sg)) for tt in t])
            N = np.array([np.sum(wx * abs(P) * abs(beta(tt, x, sg))) for tt in t])
            res.append([2 * np.sum(wt * np.cos(tau * t) * F) for tau in (.5, 1, 2, 4)] + [2 * np.sum(wt * N)])
        A, B = np.array(res[0]), np.array(res[1])
        out.append((l, B[:4] / B[4], bool(np.all(B[:4] >= A[:4] * (1 - 1e-6)))))
    print(f's={s} sigma={sg} d={d}: ' + '; '.join(f'l={l}: ' + ' '.join(f'{v:.1e}' for v in b) + (' >=b_sigma' if ok else ' NOT >= b_sigma') for l, b, ok in out), flush=True)
