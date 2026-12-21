"""Checks (evidence only) of elementary identities used in blind_reconstruction_A.md.

(1) heat identity d/dt g_t = d^2/(da db) g_t for the standard bivariate normal density with correlation t;
(2) half-angle identity e^{i k x} (1 + s^2)^L = (1 + i s)^{L+k} (1 - i s)^{L-k}, s = tan(x/2), |k| <= L;
(3) det Sigma_t = (det A)^2 prod_i (1 - t^2 + t^2 sigma~_i) for Sigma_t = [[A, tB], [tB^T, A]], S~ = I - B~^T B~;
(4) the L = 1 cube relation  d_1 f(p) + d_1 f(p + (pi, 0, ..)) = 0  for every f with spectrum in {-1, 0, 1}^m;
(5) the Lebesgue-constant bound  int_{-pi}^{pi} |D_L| <= 6 + 2 pi log(pi L).

Usage: nice -n 10 python3 identities_check.py
"""
import itertools
import numpy as np
import sympy as sp

a, b, t = sp.symbols("a b t", real=True)
g = sp.exp(-(a ** 2 - 2 * t * a * b + b ** 2) / (2 * (1 - t ** 2))) / (2 * sp.pi * sp.sqrt(1 - t ** 2))
print("(1) heat identity residual:", sp.simplify(sp.diff(g, t) - sp.diff(g, a, b)))

rng = np.random.default_rng(0)
err = 0.0
for L in range(1, 6):
    for k in range(-L, L + 1):
        x = rng.uniform(-3.1, 3.1, 50)
        s = np.tan(x / 2)
        lhs = np.exp(1j * k * x) * (1 + s ** 2) ** L
        rhs = (1 + 1j * s) ** (L + k) * (1 - 1j * s) ** (L - k)
        err = max(err, np.max(np.abs(lhs - rhs) / np.abs(rhs)))
print("(2) half-angle identity, max relative error:", err)

m = 3
worst, in01 = 0.0, True
for _ in range(200):
    lam = rng.uniform(0.2, 2.0)
    Dm = 4 * m + 9
    Mp = np.diag(np.sqrt([1.0] + [lam] * m)) @ np.linalg.qr(rng.normal(size=(Dm, m + 1)))[0].T
    Mq = np.diag(np.sqrt([1.0] + [lam] * m)) @ np.linalg.qr(rng.normal(size=(Dm, m + 1)))[0].T
    A = Mp @ Mp.T
    B = Mp @ Mq.T
    Ai = np.diag(1 / np.sqrt(np.diag(A)))
    St = np.eye(m + 1) - (Ai @ B @ Ai).T @ (Ai @ B @ Ai)
    sig = np.linalg.eigvalsh(St)
    in01 &= bool(sig.min() > -1e-12 and sig.max() < 1 + 1e-12)
    tt = rng.uniform(0, 1)
    Sig = np.block([[A, tt * B], [tt * B.T, A]])
    lhs = np.linalg.det(Sig)
    rhs = np.linalg.det(A) ** 2 * np.prod(1 - tt ** 2 + tt ** 2 * sig)
    worst = max(worst, abs(lhs - rhs) / abs(rhs))
print("(3) det Sigma_t factorisation, max relative error:", worst, "  eigenvalues of S~ in [0,1]:", in01)

worst = 0.0
for m in (2, 3):
    K = np.array(list(itertools.product([-1, 0, 1], repeat=m)), dtype=float)
    for _ in range(20):
        c = rng.normal(size=len(K)) + 1j * rng.normal(size=len(K))
        p = rng.uniform(-np.pi, np.pi, m)
        q = p.copy(); q[0] += np.pi
        d1 = lambda y: np.real(np.sum(c * 1j * K[:, 0] * np.exp(1j * K @ y)))
        worst = max(worst, abs(d1(p) + d1(q)))
print("(4) L=1 cube relation d1 f(p) + d1 f(p + pi e1), max |value|:", worst)

ok = True
for L in [1, 2, 3, 5, 10, 100, 1000]:
    th = np.linspace(-np.pi, np.pi, 2_000_001)
    D = np.where(np.abs(th) < 1e-12, 2 * L + 1, np.sin((L + 0.5) * th) / np.sin(np.where(th == 0, 1, th) / 2))
    val = np.trapezoid(np.abs(D), th)
    ok &= val <= 6 + 2 * np.pi * np.log(np.pi * L)
    print(f"(5) L={L:5d}: int|D_L| = {val:8.4f} <= 6 + 2 pi log(pi L) = {6 + 2*np.pi*np.log(np.pi*L):8.4f}")
print("(5) all hold:", ok)
