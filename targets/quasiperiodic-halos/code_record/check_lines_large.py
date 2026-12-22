# Curated by Paata Ivanisvili
"""Lemma 4 (a), (b) of blind_reconstruction_A.md where they are not vacuous: large N, so that rho and lambda are small.
(In check_lines.py rho and lambda are of order 1, so the tests of (a), (b) there say nothing.)
Lines l_n = {k : det(w,k) = n} with uniformly random n; phases k.theta mod 1 in integer arithmetic with 200 binary digits.
Also: how fast the share of bad lines decreases, which is what the theorem needs, and the same for theta = 0 (no Diophantine condition).
Run: nice -n 10 python3 check_lines_large.py > check_lines_large.out"""
import math
import random
import numpy as np
from mpmath import mp, mpf, sqrt as msqrt, floor as mfloor
from check_lines_profiles import FS

mp.dps = 80
SC = 1 << 200
random.seed(5)
rng = np.random.default_rng(5)
TH = {"(sqrt2,sqrt3)": (msqrt(2), msqrt(3)), "(golden,0)": ((msqrt(5) - 1) / 2, mpf(0)), "(sqrt2,1/2)": (msqrt(2), mpf(1) / 2)}


def egcd(a, b):
    if b == 0: return (abs(a), 1 if a >= 0 else -1, 0)
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y


def run(tn, N, ex, P, nlines, zero=False):
    th = [int(mfloor(t * SC)) for t in TH[tn]] if not zero else [0, 0]
    Q = int(N ** ex)
    best = None
    for _ in range(40000):                                   # random primitive w, keep the smallest |w.theta|
        r, a = random.uniform(Q / 2, Q), random.uniform(0, math.pi)
        w = (int(r * math.cos(a)), int(r * math.sin(a)))
        if math.gcd(*w) != 1: continue
        z = (w[0] * th[0] + w[1] * th[1]) % SC
        d = z if z < SC // 2 else z - SC
        if best is None or abs(d) < abs(best[0]): best = (d, w)
        if zero: break
    d, (w1, w2) = best
    delta = d / SC
    W = math.hypot(w1, w2)
    g, x, y = egcd(w1, w2)                                    # w1*x + w2*y = 1 => det(w,(-y,x)) = 1
    wp = (-y * (1 if g == 1 else 1), x)
    assert w1 * wp[1] - w2 * wp[0] == 1
    out = []
    for fn, (F, L, A) in FS.items():
        I = int(A * N / W) + 2
        i = np.arange(-I, I + 1)
        ne = bad = va = vb = 0
        lam_ = 0
        rho = P * (abs(delta) + L * W / N)
        tau = 3 * A * N * abs(delta) / W
        lam = 2 * tau + rho + L * W / N
        for _ in range(nlines):
            n = random.randint(-int(A * N * W), int(A * N * W))
            k = (n * wp[0], n * wp[1])
            c = (k[0] * w1 + k[1] * w2) // (w1 * w1 + w2 * w2)
            k = (k[0] - c * w1, k[1] - c * w2)                # point of the line next to the foot of the perpendicular from 0
            u0 = ((k[0] * th[0] + k[1] * th[1]) % SC) / SC
            t = np.mod(u0 + i * delta, 1.0)
            Fk = F(k[0] / N + i * (w1 / N), k[1] / N + i * (w2 / N))
            m = int((t < Fk).sum())
            if m == 0: continue
            ne += 1
            if m >= P: continue
            bad += 1
            va += int((Fk > t + rho + 1e-9).sum())
            v = np.linspace(-I, I, 8 * I + 1)
            fm = F(k[0] / N + v * (w1 / N), k[1] / N + v * (w2 / N)).max()
            dd = np.abs(t - fm)
            vb += int((~((np.minimum(dd, 1 - dd) <= lam + L * W / N) | (np.minimum(t, 1 - t) <= lam))).sum())
        out.append("%s: rho=%.3f lambda=%.3f bad %d of %d, viol %d/%d" % (fn, rho, lam, bad, ne, va, vb))
    print("  theta=%-14s N=10^%-2d |w|=%.1e |w.theta|=%.0e P=%d  %s" % (tn if not zero else "0", round(math.log10(N)), W, abs(delta), P, " | ".join(out)))


for tn in TH:
    for N, nl, P in ((10 ** 7, 6000, 8), (10 ** 9, 6000, 8), (10 ** 9, 6000, 60), (10 ** 10, 4000, 150)):
        run(tn, N, .72, P, nl)
print("theta = 0 for comparison (here the theorem is not claimed; smooth and piecewise linear profiles)")
for N, nl in ((10 ** 7, 6000), (10 ** 9, 6000)):
    run("(golden,0)", N, .72, 60, nl, zero=True)
