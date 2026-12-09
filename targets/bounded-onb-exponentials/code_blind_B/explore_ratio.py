"""Numerical exploration (evidence only) for R1.

Construction: weight W_L = semicircle on J_L = [(1-L)/2,(1+L)/2], t = (2x-1)/L,
basis U_0(t),...,U_{n-1}(t) and r/||r||, r = e^{i Lam t} - Pi e^{i Lam t}, Lam = L D/2.
In L^2(W_L): e^{i Lam t} = sum_k gamma_k U_k(t), gamma_k = i^k 2(k+1) J_{k+1}(Lam)/Lam,
so r = sum_{k>=n} gamma_k U_k and ||r||^2 = sum_{k>=n} |gamma_k|^2.
We report R = sup_{|t|<=1/L} |r(t)| / ||r|| and the resulting good-pair constant
C = max{ b_L^{1/2}, max(b_L, R) (m_L M_L)^{1/4} }.
"""
import sys
import numpy as np
import mpmath as mp

mp.mp.dps = 40


def consts(L):
    bL = L / np.sqrt(L * L - 1.0)
    M = 4.0 / (np.pi * L)
    m = M * np.sqrt(1.0 - 1.0 / L**2)
    return bL, m, M


def gammas(n, Lam, extra=60):
    """gamma_k / scale for k = n..K, as complex floats, plus ||r||/scale."""
    K = int(max(n, Lam)) + extra + int(3 * Lam ** (1 / 3.0)) + 10
    vals = []
    for k in range(n, K + 1):
        v = mp.mpf(2) * (k + 1) * mp.besselj(k + 1, Lam) / Lam
        vals.append(v)
    scale = max(abs(v) for v in vals)
    g = np.array([float(v / scale) for v in vals])
    ph = np.array([1j ** (k % 4) for k in range(n, K + 1)])
    return g * ph, scale


def sup_ratio(n, D, L, npts=4001):
    Lam = L * D / 2.0
    g, scale = gammas(n, Lam)
    nr = np.sqrt(np.sum(np.abs(g) ** 2))
    t = np.linspace(-1.0 / L, 1.0 / L, npts)
    phi = np.arccos(t)
    ks = np.arange(n, n + len(g))
    # U_k(cos phi) = sin((k+1)phi)/sin(phi)
    U = np.sin(np.outer(ks + 1, phi)) / np.sin(phi)[None, :]
    r = g @ U
    R = np.max(np.abs(r)) / nr
    return R


def good_const(R, L):
    bL, m, M = consts(L)
    return max(np.sqrt(M / m), max(bL, R) * (m * M) ** 0.25)


if __name__ == "__main__":
    L1 = float(sys.argv[1]) if len(sys.argv) > 1 else 1.24
    th1 = float(sys.argv[2]) if len(sys.argv) > 2 else 1.17
    worst = (0, None)
    for n in [2, 3, 4, 5, 6, 8, 10, 13, 16, 20, 25, 32, 40, 50, 64]:
        rows = []
        Ds = np.concatenate([np.linspace(0.05, 4.0, 80) * (n + 1)])
        for D in Ds:
            L = L1 if D <= th1 * (n + 1) else 3.0
            R = sup_ratio(n, D, L)
            C = good_const(R, L)
            rows.append((C, D, L, R))
            if C > worst[0]:
                worst = (C, (n, D, L, R))
        rows.sort(reverse=True)
        C, D, L, R = rows[0]
        print(f"n={n:3d}  max C={C:.4f} at D={D:.3f} (D/(n+1)={D/(n+1):.3f}), L={L}, R={R:.4f}", flush=True)
    print("worst", worst)
