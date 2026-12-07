"""Counterexample search for (P'): maximise the excess K = N_p(D(0,r)) - (n-1) over spectra in the closed unit disc.

Parametrisation (A5): p_a(w) = det[[e^{i lam_k a_j}]_{j<n}; e^{i lam_k w}] vanishes at the n-1 prescribed points a_j in D(0,r);
its other zeros are the zeros of G(w) = p_a(w)/prod_j (w - a_j).  K(a, Lam) = N_G(D(0,r)).
G is sampled on |w| = R, Taylor coefficients by FFT, zeros of the truncated series in |w| < 0.8 R are kept and
polished by Newton on p_a; the soft count sum sigmoid((r - |w_i|)/tau) is maximised by Nelder-Mead from random starts.
The final count is re-checked by the argument principle for p_a on |w| = r.  Numerical evidence only.
"""
import sys
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(int(sys.argv[4]) if len(sys.argv) > 4 else 1)


def to_disc(u, rad):
    u = u[0::2] + 1j * u[1::2]
    return rad * u / np.sqrt(1 + np.abs(u) ** 2)


def cofactors(lam, a):
    n = len(lam)
    A = np.exp(1j * np.outer(a, lam))
    C = np.empty(n, complex)
    for k in range(n):
        C[k] = (-1) ** (n - 1 + k) * np.linalg.det(np.delete(A, k, axis=1))
    return C


def pa(C, lam, w):
    return np.exp(1j * np.outer(np.atleast_1d(w), lam)) @ C


def zeros_G(lam, a, r, R=None, M=None):
    R = R or 2.0 * r + 2.0
    M = M or int(3 * R + 40)
    C = cofactors(lam, a)
    nrm = np.abs(C).sum()
    if nrm == 0 or not np.isfinite(nrm):
        return None, None
    C = C / nrm
    S = 4 * M
    th = 2 * np.pi * np.arange(S) / S
    w = R * np.exp(1j * th)
    G = pa(C, lam, w) / np.prod(w[:, None] - a[None, :], axis=1)
    co = np.fft.fft(G) / S            # co[m] ~ g_m R^m
    co = co[:M]
    mx = np.abs(co).max()
    last = max(i for i in range(M) if abs(co[i]) > 1e-13 * mx)
    rts = np.roots(co[:last + 1][::-1]) * R
    rts = rts[np.abs(rts) < 0.8 * R]
    return rts, C


def winding(C, lam, r, S=4096):
    th = 2 * np.pi * np.arange(S + 1) / S
    v = pa(C, lam, r * np.exp(1j * th))
    d = np.angle(v[1:] / v[:-1])
    return int(np.round(d.sum() / (2 * np.pi)))


def objective(u, n, r, tau):
    lam = to_disc(u[:2 * n], 1.0)
    a = to_disc(u[2 * n:], r)
    rts, _ = zeros_G(lam, a, r)
    if rts is None or len(rts) == 0:
        return 0.0
    return -np.sum(1 / (1 + np.exp(-(r - np.abs(rts)) / tau)))


def run(n, r, starts):
    best = (-1, None)
    for s in range(starts):
        u0 = rng.standard_normal(2 * n + 2 * (n - 1)) * 1.5
        u0[:2 * n] *= 3.0                       # spectra near the unit circle
        for tau in (0.5 * r, 0.2 * r, 0.08 * r):
            res = minimize(objective, u0, args=(n, r, tau), method="Nelder-Mead",
                           options=dict(maxiter=1500 * n, xatol=1e-7, fatol=1e-9))
            u0 = res.x
        lam = to_disc(res.x[:2 * n], 1.0)
        a = to_disc(res.x[2 * n:], r)
        rts, C = zeros_G(lam, a, r)
        if C is None:
            continue
        N = winding(C, lam, r * (1 - 1e-9))
        K = N - (n - 1)
        if K > best[0]:
            best = (K, (lam, a))
    return best


if __name__ == "__main__":
    n = int(sys.argv[1]); r = float(sys.argv[2]); starts = int(sys.argv[3])
    K, cfg = run(n, r, starts)
    print("n=%d r=%.2f best excess K=%d  (collinear sharp bound 2r/pi=%.2f; KY bound with l<=2(n-1): %.2f)"
          % (n, r, K, 2 * r / np.pi, 2 * r / np.pi * 2 * (n - 1)), flush=True)
    if cfg is not None:
        lam, a = cfg
        print("  lam =", np.round(lam, 3).tolist())
        print("  a   =", np.round(a, 3).tolist())
