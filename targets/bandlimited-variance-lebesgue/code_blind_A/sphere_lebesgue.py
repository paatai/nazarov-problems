"""Evidence only (not proof): L^1 norms of the band projector kernel on the round S^m, V=0, alpha=0.

K_T(x,y) = F_n(x.y), F_n = c_{m,n} P_n^{(m/2, m/2-1)}, n = n(T) = max{l : l(l+m-1) <= T^2},
c_{m,n} = dim(Pi_n|S^m) / (|S^m| P_n^{(m/2,m/2-1)}(1)).
Checks: (a) reproducing identity int |K(x,.)|^2 = K(x,x); (b) L^1 norm / n^{(m-1)/2} against
Kushpel's constant K(S^m) (arXiv:1505.00190, Theorem 1); (c) the annulus part used in the proof of P4.
Run: nice -n 10 python3 sphere_lebesgue.py   (single core)
"""
import numpy as np
from math import comb, gamma, pi
from scipy.special import eval_jacobi
from scipy.integrate import quad


def sphere_area(k):  # |S^k|
    return 2 * pi ** ((k + 1) / 2) / gamma((k + 1) / 2)


def F(n, m, t):
    a, b = m / 2, m / 2 - 1
    dim = comb(n + m, m) + comb(n + m - 1, m)
    c = dim / (sphere_area(m) * eval_jacobi(n, a, b, 1.0))
    return c * eval_jacobi(n, a, b, t), dim


def gl_integral(f, lo, hi, n_sub, order=16):
    x, w = np.polynomial.legendre.leggauss(order)
    edges = np.linspace(lo, hi, n_sub + 1)
    tot = 0.0
    for i in range(n_sub):
        aa, bb = edges[i], edges[i + 1]
        xx = 0.5 * (bb - aa) * x + 0.5 * (bb + aa)
        tot += 0.5 * (bb - aa) * np.sum(w * f(xx))
    return tot


def kushpel_const(d):
    val, _ = quad(lambda e: np.sin(e) ** ((d - 3) / 2) * np.cos(e) ** ((d - 1) / 2), 0, pi / 2, limit=200)
    return 4 / (pi ** 1.5 * gamma(d / 2)) * val


for m in (2, 3):
    Am1 = sphere_area(m - 1)
    print(f"m={m}  Kushpel constant K(S^m)={kushpel_const(m):.5f}")
    for n in (8, 16, 32, 64, 128, 256):
        Fn = lambda th, n=n, m=m: F(n, m, np.cos(th))[0]
        nsub = 40 * n
        L1 = Am1 * gl_integral(lambda th: np.abs(Fn(th)) * np.sin(th) ** (m - 1), 0.0, pi, nsub)
        L2sq = Am1 * gl_integral(lambda th: Fn(th) ** 2 * np.sin(th) ** (m - 1), 0.0, pi, nsub)
        F1 = F(n, m, 1.0)[0]
        eps = 0.3
        ann = Am1 * gl_integral(lambda th: np.abs(Fn(th)) * np.sin(th) ** (m - 1), eps, pi - eps, nsub)
        print(f"  n={n:4d}  int|K|^2/K(x,x)={L2sq / F1:.6f}  L1={L1:10.4f}  L1/n^((m-1)/2)={L1 / n ** ((m - 1) / 2):.4f}"
              f"  annulus[{eps},pi-{eps}]/n^((m-1)/2)={ann / n ** ((m - 1) / 2):.4f}")
