"""Exact extremal value V = sup |B(0)| for W = sum_j a_j conj(z)^{m_j} + B on an arc (evidence for Theorem 1).

W = bar z^N h. Constraints: ||W||_2 <= 1, ||W||_{L2(I)} <= rho, I = arc of normalized length ell centred at 1.
B is truncated to a polynomial of degree <= D (V_D increases to V as D -> infinity).
Convex duality (linear objective, two ellipsoids, Slater point x = 0):
    V_D^2 = min_{0<tau<1} (tau + (1-tau) rho^2) * c^T (tau I + (1-tau) A)^{-1} c,
A = Gram matrix of the frequencies {-m_j} u {0..D} in L2(I): A_pq = ell * sinc(ell (p - q)), c = e_{freq 0}.
Single-threaded numpy/scipy.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import minimize_scalar


def spectral_data(ms, D, ell):
    freqs = np.concatenate([-np.array(sorted(ms), dtype=float), np.arange(D + 1, dtype=float)])
    A = ell * np.sinc(ell * (freqs[:, None] - freqs[None, :]))
    lam, U = np.linalg.eigh(A)
    i0 = len(ms)  # index of frequency 0
    w = U[i0, :] ** 2
    return np.clip(lam, 0.0, None), w


def V_of(lam, w, rho):
    def f(s):
        tau = 1.0 / (1.0 + np.exp(-s))
        return np.log(tau + (1 - tau) * rho ** 2) + np.log(np.sum(w / (tau + (1 - tau) * lam)))
    grid = np.linspace(-40, 10, 501)
    vals = [f(s) for s in grid]
    s0 = grid[int(np.argmin(vals))]
    res = minimize_scalar(f, bracket=(s0 - 0.2, s0, s0 + 0.2))
    tau = 1.0 / (1.0 + np.exp(-res.x))
    return float(np.exp(0.5 * res.fun)), tau


if __name__ == "__main__":
    ell = 0.5
    print("Half circle (ell = 1/2). Theorem 1 bound: sqrt2 (2e)^n rho^(1/4).")
    print("Columns: head, n, D, rho, V_D, tau*, V_D/rho^(1/4), bound, V_D/bound")
    for label, msfun in [("lacunary", lambda n: [2 ** j for j in range(1, n + 1)]),
                         ("dense", lambda n: list(range(1, n + 1)))]:
        for n in [0, 1, 2, 3, 4, 5, 6, 7]:
            ms = msfun(n)
            for D in [512, 1536]:
                lam, w = spectral_data(ms, D, ell)
                for rho in [1e-2, 1e-4, 1e-6]:
                    V, tau = V_of(lam, w, rho)
                    bound = np.sqrt(2) * (2 * np.e) ** n * rho ** 0.25
                    print(f"{label:>8s} n={n} D={D:5d} rho={rho:.0e} V={V:.4e} tau*={tau:.1e} "
                          f"V/rho^.25={V / rho ** 0.25:.4f} bound={bound:.3e} V/bound={V / bound:.2e}")
    print()
    print("Exponent check, no head and lacunary n=4: log V vs log rho slope (expect about ell = 1/2 for n = 0;"
          " Theorem 1 guarantees >= ell/2 = 1/4 for n >= 1).")
    for ms in [[], [2, 4, 8, 16]]:
        lam, w = spectral_data(ms, 1536, ell)
        rhos = np.array([1e-2, 1e-3, 1e-4, 1e-5, 1e-6])
        Vs = np.array([V_of(lam, w, r)[0] for r in rhos])
        slopes = np.diff(np.log(Vs)) / np.diff(np.log(rhos))
        print(f"head={ms}: V={np.array2string(Vs, precision=3)} local slopes={np.array2string(slopes, precision=3)}")
    print()
    print("Short arcs, lacunary n=5 (Theorem 1 bound sqrt2 (e/ell)^n rho^(ell/2)):")
    for ell2 in [0.1, 0.25]:
        ms = [2 ** j for j in range(1, 6)]
        lam, w = spectral_data(ms, 1536, ell2)
        for rho in [1e-3, 1e-6]:
            V, tau = V_of(lam, w, rho)
            bound = np.sqrt(2) * (np.e / ell2) ** 5 * rho ** (ell2 / 2)
            print(f"ell={ell2} rho={rho:.0e} V={V:.4e} tau*={tau:.1e} bound={bound:.3e} V/bound={V / bound:.2e}")
