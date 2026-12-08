"""Hostile audit B (evidence only): the exact (truncated) extremal value of the head problem (L*) for combs and arcs.

V(rho) = sup{ |hat h(N)| : ||h||_2 <= 1, int_F |h|^2 <= rho^2, hat h(p) = 0 for p < N outside the head }.
h is truncated to the positions S = head U {N, ..., N+T-1}; then (two Hermitian constraints, rank-one objective, lossless
S-procedure) V^2 = min_{0<t<1} sum_i |U_{N,i}|^2 / ((1-t) + (t/rho^2) g_i), where G_F = U diag(g) U^*, G_F[j,k] = hat{1_F}(k-j).
Truncation only decreases V. Double precision: eigenvalues g_i are accurate to ~1e-15 absolutely, so only
log(1/rho) <= 12 is used (rho^2 >= 3.8e-11).

Note: the bound of Theorem 1, sqrt2 * 51200^n rho^{1/32}, is >= 1 unless log(1/rho) > 32 n log 51200 (about 347 n), so it cannot
be tested numerically; the outputs below only describe the extremal problem in the accessible range.
Run: OMP_NUM_THREADS=1 python3 lstar_extremal.py
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import math

import numpy as np
from scipy.optimize import minimize_scalar


def fourier_comb(p, M):
    p = np.asarray(p)
    out = np.zeros(p.shape)
    out[p == 0] = 0.5
    mask = (p != 0) & (p % M == 0)
    q = p[mask] // M
    out[mask] = np.sin(np.pi * q / 2) / (np.pi * q)
    return out


def fourier_arc(p, ell):
    p = np.asarray(p, dtype=float)
    out = np.full(p.shape, float(ell))
    nz = p != 0
    out[nz] = np.sin(np.pi * p[nz] * ell) / (np.pi * p[nz])
    return out


def spectral_data(head, N, four, T):
    S = np.array(sorted(head) + list(range(N, N + T)))
    G = four(S[None, :] - S[:, None])
    g, U = np.linalg.eigh(G)
    w = np.abs(U[len(head), :]) ** 2
    return np.clip(g, 0.0, 1.0), w


def extremal_from(g, w, rho):
    def val(x):
        t = 1 / (1 + math.exp(-x))
        # at t == 1.0 in floating point, clipped zero eigenvalues give +inf, which is the correct limit value
        with np.errstate(divide="ignore"):
            return float(np.sum(w / ((1 - t) + (t / rho**2) * g)))

    xs = np.linspace(-20, 40, 121)
    vs = [val(x) for x in xs]
    i = int(np.argmin(vs))
    lo, hi = xs[max(i - 1, 0)], xs[min(i + 1, len(xs) - 1)]
    res = minimize_scalar(val, bounds=(lo, hi), method="bounded", options={"xatol": 1e-10})
    return math.sqrt(min(res.fun, min(vs)))


def lac(n, N):
    return [N - 2**j for j in range(1, n + 1)]


print("Theorem 1 bound is trivial (>= 1) unless log(1/rho) > 32 n log 51200 =", f"{32*math.log(51200):.1f} n")
print()
print("=== convergence in the truncation T (half circle, lacunary head n=4, N=64, rho=e^-10) ===")
for T in (100, 200, 400, 800):
    g, w = spectral_data(lac(4, 64), 64, lambda p: fourier_comb(p, 1), T)
    print(f"T={T}: V = {extremal_from(g, w, math.exp(-10)):.8e}")

T = 400
print()
print(f"=== dependence on the comb frequency M (T={T}); Theorem 1's bound is uniform in M ===")
for (label, head, N, lam) in (("lacunary n=3", lac(3, 16), 16, 10.0), ("lacunary n=5", lac(5, 64), 64, 12.0),
                              ("dense n=3", list(range(37, 40)), 40, 10.0), ("dense n=5", list(range(35, 40)), 40, 12.0)):
    row = []
    for M in (1, 2, 3, 4, 6, 8, 16):
        g, w = spectral_data(head, N, lambda p, M=M: fourier_comb(p, M), T)
        row.append(extremal_from(g, w, math.exp(-lam)))
    print(f"{label}, N={N}, rho=e^-{lam:.0f}: V(M=1,2,3,4,6,8,16) = " + ", ".join(f"{v:.3e}" for v in row))

print()
print(f"=== critical window: -log V / n at rho = e^(-A n), lacunary heads N = 2^(n+1), T={T} (only A n <= 12) ===")
for (label, four) in (("half circle (M=1)", lambda p: fourier_comb(p, 1)), ("comb M=2", lambda p: fourier_comb(p, 2)),
                      ("comb M=3", lambda p: fourier_comb(p, 3)), ("arc l=1/4", lambda p: fourier_arc(p, 0.25))):
    for A in (1.0, 2.0):
        out = []
        for n in range(1, 7):
            if A * n > 12:
                break
            N = 2 ** (n + 1)
            g, w = spectral_data(lac(n, N), N, four, T)
            out.append(-math.log(extremal_from(g, w, math.exp(-A * n))) / n)
        print(f"{label:>18}, A={A:.0f}: " + ", ".join(f"n={k+1}: {v:.3f}" for k, v in enumerate(out)))
