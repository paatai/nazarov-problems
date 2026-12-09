"""Blind reconstruction D, sanity checks (not part of the proof) for the m = 2 argument.

(S) L = 1.1, Lambda = 0.55 D <= 0.9 (n+1): checks that q_nu = J_{nu+1}/J_nu is nonincreasing for nu >= n+1,
    that d_nu = q_nu - q_{nu+1} <= 2 r^2 / ((1-r^2) Lambda), and computes the actual
    max over v in V of ||a(v)||_1 / ||a(v)||_2 (proved bound: K <= 85.0).
(P) L = 3, D >= (n+2)/0.855: lambda_min of the Gram matrix of r_0, r_1 (proved bound >= 0.121)
    and the Frobenius/Watson bound (20/pi) F((n+2)/Lambda).
"""
import numpy as np
from scipy.special import jv
from scan_V import bessel_rel

theta = 0.9
r = (1 - np.sqrt(1 - theta ** 2)) / theta


def coeff_V(n, lam, K):
    lo = max(0, n - 2)
    J, _ = bessel_rel(lam, lo, K + 6)
    c = lambda j: (1j) ** (abs(j) % 4) * J[abs(j) - lo]
    ks = np.arange(n, K + 1)
    A = np.array([[c(k - l) - c(k + l + 2) for l in range(2)] for k in ks])
    return A, J, lo


worst_ratio, worst_d, mono_ok = 0.0, 0.0, True
for n in [2, 3, 4, 6, 10, 20, 50, 100, 300, 1000]:
    for lam in np.concatenate([np.geomspace(1e-3, 0.3 * (n + 1), 8), np.linspace(0.3 * (n + 1), theta * (n + 1), 25)]):
        K = int(n + 200)
        A, J, lo = coeff_V(n, lam, K)
        nu = np.arange(n + 1, K)
        q = J[nu + 1 - lo] / J[nu - lo]
        keep = J[nu + 1 - lo] > 1e-250 * J[n + 1 - lo]
        q = q[keep]
        d = q[:-1] - q[1:]
        mono_ok &= bool(np.all(d >= -1e-12 * q[:-1]))
        worst_d = max(worst_d, (d * lam).max() / (2 * r * r / (1 - r * r)))
        Q, _ = np.linalg.qr(A / np.abs(A).max())
        best = 0.0
        for t in np.linspace(0, np.pi / 2, 91):
            for ph in np.linspace(0, 2 * np.pi, 72, endpoint=False):
                v = Q[:, 0] * np.cos(t) + Q[:, 1] * np.sin(t) * np.exp(1j * ph)
                best = max(best, np.abs(v).sum())
        worst_ratio = max(worst_ratio, best)
print(f"(S) theta=0.9 r={r:.5f}: q nonincreasing: {mono_ok};  max of Lambda*d_nu / (2r^2/(1-r^2)) = {worst_d:.4f} (<=1 required)")
print(f"(S) max over sampled (n, Lambda, v) of ||a||_1/||a||_2 = {worst_ratio:.4f}   (proved bound K <= 85.0)")

F = lambda v: np.arcsin(v) - v * np.sqrt(1 - v * v)
worst_lmin, worst_frob = 1.0, 0.0
for n in [2, 3, 4, 6, 10, 20, 50, 100, 300, 1000]:
    D0 = (n + 2) / 0.855
    for D in np.concatenate([np.linspace(D0, 2 * D0, 30), np.geomspace(2 * D0, 50 * D0, 10)]):
        lam = 1.5 * D
        Jt = jv(np.arange(n + 4), lam)
        c = lambda j: (1j) ** (abs(j) % 4) * Jt[abs(j)]  # c_{-j} = c_j
        X = np.array([[c(k - l) - c(k + l + 2) for l in range(2)] for k in range(n)])
        G = np.eye(2) - X.conj().T @ X
        lmin = np.linalg.eigvalsh(G)[0]
        worst_lmin = min(worst_lmin, lmin)
        worst_frob = max(worst_frob, (20 / np.pi) * F((n + 2) / lam))
print(f"(P) min lambda_min over sampled (n, D) = {worst_lmin:.4f}   (proved: >= 1 - (20/pi)F(0.57) = {1 - 20 / np.pi * F(0.57):.4f}); max Frobenius bound = {worst_frob:.4f}")
