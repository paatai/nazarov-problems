"""Scalar sanity checks for the reconstruction (evidence only; every step is also proved by hand).

(1) kappa_n = int_0^1 n u^(n-1)/(1+u) du equals the ray integral int_0^1 n u^(n-1) (2-u)^(-n) du and the
    value at the centre of K for U = int K, int_0^(1/2) n s^(n-1) (1-s)^(-n) ds; kappa_n > 1/2.
(2) layer-cake kernels: int_0^a l^(p-2) (a-l) dl = a^p/(p(p-1)).
(3) final algebra: if X >= 1 and X(X-1) >= t then X >= 1 + t/(1+t); if X^(s-1)(X-1) >= t then
    X >= 1 + t/(t + 2^(s-1)).  Checked at the smallest admissible X (the root), on log grids of t and s.
(4) one-dimensional coverage: int_0^1 ((1/2) log(1/(y(1-y))))^2 dy = 2 - pi^2/12 (so R1 with q = 2
    forces A_{K,2}^2 >= 2 - pi^2/12 for every K = cube, via the slab of R4 with R -> infinity).
"""
import mpmath as mp
import sympy as sp

mp.mp.dps = 30

print("(1) kappa_n")
for n in [1, 2, 3, 5, 10, 50, 200]:
    k1 = mp.quad(lambda u: n * u ** (n - 1) / (1 + u), [0, 1])
    k2 = mp.quad(lambda u: n * u ** (n - 1) * (2 - u) ** (-n), [0, 1])
    k3 = mp.quad(lambda s: n * s ** (n - 1) * (1 - s) ** (-n), [0, mp.mpf(1) / 2])
    print("  n=%4d kappa=%s  ray-diff=%.1e  centre-diff=%.1e  kappa-1/2=%s"
          % (n, mp.nstr(k1, 12), float(abs(k1 - k2)), float(abs(k1 - k3)), mp.nstr(k1 - mp.mpf(1) / 2, 6)))

print("(2) layer-cake kernel")
a, lam, r = sp.symbols("a lambda r", positive=True)
p = 1 + r
expr = sp.integrate(lam ** (p - 2) * (a - lam), (lam, 0, a), conds="none")
print("  p = 1 + r, r > 0: int_0^a l^(p-2)(a-l) dl - a^p/(p(p-1)) =", sp.simplify(expr - a ** p / (p * (p - 1))))

print("(3) final algebra")
worst2 = mp.inf
for e in range(-80, 81):
    t = mp.mpf(10) ** (mp.mpf(e) / 10)
    X = (1 + mp.sqrt(1 + 4 * t)) / 2
    worst2 = min(worst2, (X - 1) - t / (1 + t))
print("  s=2: min over t of root-1 - t/(1+t) =", mp.nstr(worst2, 6), "(must be >= 0)")
worst = mp.inf
for s in [1.01, 1.1, 1.5, 2, 3, 5, 10, 30]:
    s = mp.mpf(s)
    for e in range(-60, 61):
        t = mp.mpf(10) ** (mp.mpf(e) / 10)
        X = mp.findroot(lambda x: x ** (s - 1) * (x - 1) - t, (mp.mpf(1), 1 + t + 1), solver="bisect")
        worst = min(worst, (X - 1) - t / (t + 2 ** (s - 1)))
print("  general s: min over (s,t) of root-1 - t/(t+2^(s-1)) =", mp.nstr(worst, 6), "(must be >= 0)")

print("(4) 1D coverage L^2 mass")
v = mp.quad(lambda y: (mp.log(1 / (y * (1 - y))) / 2) ** 2, [0, mp.mpf(1) / 2, 1])
print("  int rho^2 =", mp.nstr(v, 15), " 2-pi^2/12 =", mp.nstr(2 - mp.pi ** 2 / 12, 15))
