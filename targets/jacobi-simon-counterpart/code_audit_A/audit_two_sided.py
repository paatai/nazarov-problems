# Curated by Paata Ivanisvili
"""Lemma 3.1 (two-sided sum rule) tested directly: H_A(x) from the traces (3.2) against (1/2pi) int a 4 sin^2 log|alpha| + sum G_A(E_j),
alpha from transfer matrices, eigenvalues from the zeros of alpha on the real axis; also |alpha| >= 1, and Lemma 6.2: |H^+(J(n)) - H_A(x^(n))| bounded."""
import numpy as np
from numpy.polynomial import polynomial as P
from scipy.optimize import brentq
from scipy.integrate import quad
from audit_theorem3 import H, svec

def alpha(z_of, zeta, p, q):
    """p[0..m], q[0..m-1] on sites 0..m-1 with p[0] coupling (-1,0), p[m] coupling (m-1,m); u_n = zeta^{-n} for n<=-1"""
    m = len(q); z = zeta + 1 / zeta
    um, u = zeta ** 2.0, zeta ** 1.0                  # u_{-2}, u_{-1}
    pl = 1.0
    for n in range(-1, m + 1):                        # step n -> n+1
        qn = q[n] if 0 <= n < m else 0.0; pn1 = p[n + 1] if 0 <= n + 1 <= m else 1.0
        um, u = u, ((z - qn) * u - pl * um) / pn1; pl = pn1
    n = m + 1                                         # u = u_{m+1}, um = u_m, beyond the support
    # u_n = A zeta^{-n} + B zeta^n
    return (um * zeta ** (n) - u * zeta ** (n - 1)) / (zeta ** (-(n - 1)) * zeta ** n - zeta ** (-n) * zeta ** (n - 1))

rng = np.random.default_rng(11)
for t in range(6):
    r = rng.normal(size=3); A = np.convolve(r, r)
    m = 5; q = rng.uniform(-1.3, 1.3, m); p = 1 + rng.uniform(-0.6, 0.8, m + 1)
    # series value: place the block far from the boundary of the half line
    off = 20; x = np.zeros(160)
    for i in range(m): x[2 * (off + i) + 1] = q[i]
    for i in range(m + 1): x[2 * (off + i)] = 2 * (p[i] - 1)
    h = H(A, x, 60)
    f = (np.arange(60000) + 0.5) * np.pi / 60000; al = abs(alpha(None, np.exp(1j * f), p, q))
    I = np.mean(P.polyval(2 * np.cos(f), A) * 4 * np.sin(f) ** 2 * np.log(al))
    S = 0; ne = 0
    for sg in (1, -1):
        g = lambda e: float(np.real(alpha(None, sg * np.exp(-e), p, q)))
        es = np.linspace(1e-5, 3, 30001); v = np.array([g(e) for e in es])
        for i in np.where(v[:-1] * v[1:] < 0)[0]:
            e0 = brentq(g, es[i], es[i + 1]); ne += 1; S += quad(lambda s: 4 * np.sinh(s) ** 2 * P.polyval(sg * 2 * np.cosh(s), A), 0, e0)[0]
    print("H_A series %.8f   sum rule %.8f   eigenvalues %d   min|alpha| %.6f" % (h, I + S, ne, al.min()))
print("Lemma 6.2: |H^+(J(n)) - H_A(x^(n))| for n_0 = 3 and a random slowly decaying x")
A = np.convolve([1.0, 0.5, -0.7], [1.0, 0.5, -0.7]); x = np.zeros(5000); j = np.arange(2, 4000); x[2:4000] = 0.9 * rng.uniform(-1, 1, 3998) * j ** -0.3
for n in (50, 200, 800, 1900):
    full = H(A, x, n); y = np.zeros(5200); y[40 + 6:40 + 2 * n] = x[6:2 * n]
    print(n, "%.6f" % (full - H(A, y, n + 20)))
