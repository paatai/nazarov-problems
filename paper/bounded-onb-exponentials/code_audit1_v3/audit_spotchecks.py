"""Paper audit 1, version 3: numerical spot checks (floating point / mpmath; evidence only).

(1) (1.1) with constant 1: max_{x in I} K_{1_{3I}}(x,x) <= N for sample sets and multisets.
(2) Landau [La2, Theorem 2]: d/dnu [x J_nu(x)/J_{nu+1}(x)] >= 2 at sample points.
(3) Polynomial block of the construction for L = 1.24: max_{k<n} sup_{|t|<=1/1.24} |U_k(t)| and the good-pair constant.
Output: audit_spotchecks.txt next to this file.
"""
import os
import mpmath as mp
import numpy as np

out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "audit_spotchecks.txt"), "w")


def P(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    out.write(s + "\n")


mp.mp.dps = 60


def kernel_ratio(points, mults, ngrid=401):
    """max over x in I of K(x,x)/N for H(Xi) = span{x^j e^{i eta x}} in L^2([-1,2])."""
    funcs = [(eta, j) for eta, mlt in zip(points, mults) for j in range(mlt)]
    N = len(funcs)
    # Gauss-Legendre on [-1,2], composite with 6 panels
    xs, ws = [], []
    gl_x, gl_w = np.polynomial.legendre.leggauss(80)
    for a, b in [(-1 + 0.5 * i, -0.5 + 0.5 * i) for i in range(6)]:
        for xi, wi in zip(gl_x, gl_w):
            xs.append(mp.mpf(a + b) / 2 + mp.mpf(b - a) / 2 * mp.mpf(xi))
            ws.append(mp.mpf(b - a) / 2 * mp.mpf(wi))

    def f(k, x):
        eta, j = funcs[k]
        return x ** j * mp.expj(eta * x)

    F = [[f(k, x) for x in xs] for k in range(N)]
    G = mp.matrix(N, N)
    for a in range(N):
        for b in range(N):
            G[a, b] = mp.fsum(ws[i] * F[a][i] * mp.conj(F[b][i]) for i in range(len(xs)))
    Ginv = mp.inverse(G)
    best = 0
    for x in [mp.mpf(i) / (ngrid - 1) for i in range(ngrid)]:
        v = mp.matrix([f(k, x) for k in range(N)])
        # G[a,b] = <f_a, f_b>, K(x,x) = v^H G^{-1} v with v = (f_a(x))_a
        K = mp.re(sum(mp.conj(v[a]) * Ginv[a, b] * v[b] for a in range(N) for b in range(N)))
        best = max(best, K / N)
    return best, N


P("(1) (1.1) with constant 1, i.e. K_{1_3I}(x,x) <= N on I (grid of 401 points):")
rng = np.random.default_rng(7)
cases = [([0.0], [6], "point 0, multiplicity 6"),
         ([0.0, 5.0], [4, 4], "two clusters of 4 at distance 5"),
         ([0.0, 1.5], [5, 2], "clusters 5 and 2 at distance 1.5"),
         (list(np.round(rng.uniform(-20, 20, 7), 3)), [1] * 7, "7 random frequencies in [-20,20]"),
         (list(np.round(np.cumsum(rng.uniform(0.01, 0.2, 8)), 3)), [1] * 8, "8 random frequencies, gaps in [0.01,0.2]")]
for pts, ms, name in cases:
    r, N = kernel_ratio([mp.mpf(p) for p in pts], ms)
    P(f"   {name}: N={N}, max_I K/N = {mp.nstr(r, 6)}  (<= 1: {r <= 1})")

P("(2) Landau [La2, Thm 2]: d/dnu [x J_nu(x)/J_{nu+1}(x)] >= 2 (mpmath.diff, 60 digits):")
mn = mp.inf
for nu in [-0.7, 0, 0.3, 1, 2.5, 5, 10, 40]:
    for x in [0.1, 0.9, 2.0, 5.0, 11.3, 30.0]:
        if abs(mp.besselj(nu + 1, x)) < 1e-6:
            continue
        g = lambda v: x * mp.besselj(v, x) / mp.besselj(v + 1, x)
        d = mp.diff(g, nu)
        mn = min(mn, d)
P(f"   minimum over 48 sample points (nu in [-0.7,40], x in [0.1,30]) = {mp.nstr(mn, 8)}")

P("(3) Polynomial block, L = 1.24: sup_{|t|<=1/L} |U_k(t)| <= 1/sin(arccos(1/L)) = b_L:")
L = 1.24
bL = (1 - 1 / L ** 2) ** -0.5
t = np.linspace(-1 / L, 1 / L, 400001)
ph = np.arccos(t)
for n in (32, 128, 2048):
    s = max(np.abs(np.sin((k + 1) * ph) / np.sin(ph)).max() for k in range(n))
    P(f"   n={n}: max_(k<n) sup = {s:.6f} (b_L = {bL:.6f}); times (m_L M_L)^(1/4) = 0.8885793: {s * 0.8885793:.5f}")
out.close()
