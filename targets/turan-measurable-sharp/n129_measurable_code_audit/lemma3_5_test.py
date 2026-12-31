# Curated by Paata Ivanisvili
"""Hostile audit A of N129 (measurable sets).  Direct test of Lemmas 2-5 on explicit sums.

f has N+1 random real frequencies in [-kappa N/2, kappa N/2] and N prescribed zeros: N-K of them at Chebyshev nodes of [y - r, y + r] (y = 0), K others
at given distances (complex).  Then
    B_0(s) = sum_l c_l prod_{m != l}(s - m),  S_0 = max_{|s| = R1}|B_0|,  b_0 = (N!/S_0)^{1/N}.
Printed:
  z      = number of zeros of B_0 in |s| < N/(4 r)^{1/2}         (Lemma 2(c): close to K, not to N)
  up     = max over a grid of real tau, r^{1/2} <= |tau| <= 6, of  |f(tau)|^{1/N} b_0/|tau|     (Lemma 3: <= 1 + small)
  meas   = |{|t| <= 4 r : |f(t)| <= q}| / (4 b_0 q^{1/N}),  q = max_{|t| <= r}|f|              (Lemma 5: <= 1 + small)
"""
import math
import random
import sys
from flint import acb, acb_mat, acb_poly, arb, ctx

ctx.prec = 4000


def run(N, K, kappa, r, far, rnd):
    # frequencies, some of them very close to each other
    lam = []
    while len(lam) < N + 1:
        x = kappa * N * (rnd.random() - 0.5)
        if lam and rnd.random() < 0.3:
            x = rnd.choice(lam) + 10 ** rnd.uniform(-6, -2)
        if all(abs(x - l) > 1e-9 for l in lam):
            lam.append(x)
    L = [arb(x) for x in lam]
    n0 = N - K
    pi = arb.pi()
    zs = [acb(arb(r) * (pi * (2 * k + 1) / (2 * n0)).cos()) for k in range(n0)]
    zs += [acb(far * rnd.choice([-1, 1]) * (0.3 + rnd.random()), far * (rnd.random() - 0.5)) for _ in range(K)]
    # coefficients: null vector, normalise c_N = 1
    A = acb_mat([[(acb(0, 1) * L[j] * z).exp() for j in range(N)] for z in zs])
    b = acb_mat([[-(acb(0, 1) * L[N] * z).exp()] for z in zs])
    sol = A.solve(b)
    c = [sol[j, 0] for j in range(N)] + [acb(1)]
    m = max(float(abs(x).mid().log()) for x in c)
    c = [x / acb(arb(m).exp()) for x in c]
    # B_0 as a polynomial: sum c_l prod_{m != l}
    full = acb_poly([acb(1)])
    for l in L:
        full = full * acb_poly([-acb(l), acb(1)])
    B = acb_poly([acb(0)])
    for l, cl in zip(L, c):
        q, rem = divmod(full, acb_poly([-acb(l), acb(1)]))
        B += cl * q
    R1 = 6 * kappa * N
    S0 = max(float(abs(B(acb(arb(R1)) * acb(0, 2 * pi * k / 48).exp())).mid().log()) for k in range(48))
    logb = (math.lgamma(N + 1) - S0) / N
    # zeros of B_0 in |s| < R4 by the argument principle (winding number on a fine grid)
    R4 = N / math.sqrt(4 * r)
    M = 64 * N
    ang = 0.0
    prev = None
    for k in range(M + 1):
        v = B(acb(arb(R4)) * acb(0, 2 * pi * k / M).exp())
        if prev is not None:
            w = v / prev
            ang += math.atan2(float(w.imag.mid()), float(w.real.mid()))
        prev = v
    z = round(ang / (2 * math.pi))

    def lf(t):
        s = acb(0)
        for l, cl in zip(L, c):
            s += cl * (acb(0, 1) * l * arb(t)).exp()
        return float(abs(s).mid().log()) if abs(s) > 0 else -1e30
    up = -1e9
    for k in range(160):
        t = math.sqrt(r) * (6 / math.sqrt(r)) ** (k / 159)
        for sg in (1, -1):
            up = max(up, lf(sg * t) / N + logb - math.log(t))
    G = 600
    inner = [lf(-r + 2 * r * k / 200) for k in range(201)]
    q = max(inner)
    cnt = sum(1 for k in range(G) if lf(-4 * r + 8 * r * (k + 0.5) / G) <= q + 1e-9)
    meas = cnt * 8 * r / G
    return z, math.exp(up), meas / (4 * math.exp(logb) * math.exp(q / N)), math.exp(logb), -q / N


def main():
    rnd = random.Random(11)
    print('Curated by Paata Ivanisvili')
    print('  N  K kappa      r      far |  z(B_0)   up(Lemma 3)   meas(Lemma 5)  2^(-1/N) |   b_0      h')
    for N, K, kappa, r, far in [(24, 0, 1.0, 1e-3, 1.0), (24, 0, 4.0, 1e-3, 1.0), (24, 1, 1.0, 1e-3, 0.5), (24, 1, 2.0, 1e-4, 0.02), (40, 0, 2.0, 1e-4, 1.0), (40, 2, 1.0, 1e-4, 0.5),
                                (40, 2, 2.0, 1e-4, 0.01), (40, 4, 1.0, 1e-5, 0.3), (60, 3, 1.0, 1e-5, 0.3), (60, 3, 2.0, 1e-5, 0.003), (60, 6, 1.0, 1e-6, 0.05)]:
        for _ in range(2):
            z, up, me, b, h = run(N, K, kappa, r, far, rnd)
            print('%3d %2d %5.1f %8.0e %7.3f | %4d %14.5f %14.5f %11.5f | %8.4f %7.3f' % (N, K, kappa, r, far, z, up, me, 2 ** (-1.0 / N), b, h))
            sys.stdout.flush()


if __name__ == '__main__':
    main()
