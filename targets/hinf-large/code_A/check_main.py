"""Numerical sanity check (evidence only) of the analytic smooth Bang argument of constructor_A.md, Section 3.

Discrete model: M-point grid on the circle, normalized counting measure; "analytic" = Fourier frequencies 0..M/2-1,
"anti-analytic" = frequencies -M/2..-1.  phi(z) = Phi0(|z|), Phi0' = arctan.
For every sign pattern eps we compute Phi(f_eps) = min over anti-analytic k of mean(phi(f_eps + k)),
take the maximizing pattern, F = grad phi(g) (analytic by optimality, |F| <= pi/2), and report
min_j |<F, psi_j>| / a_j together with beta_j = (discrete) dual norm of psi_j on the analytic sup-norm ball.
Single-threaded; runtime a few minutes.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import itertools
import sys
import numpy as np
from scipy.optimize import minimize
import cvxpy as cp

M = 256
HALF = M // 2
ANTI = np.arange(HALF, M)          # indices of anti-analytic frequencies (n = -HALF..-1 mod M)
ZETA = np.exp(2j * np.pi * np.arange(M) / M)


def vals(coef):
    return np.fft.ifft(coef) * M


def coefs(v):
    return np.fft.fft(v) / M


def phi(z):
    r = np.abs(z)
    return r * np.arctan(r) - 0.5 * np.log1p(r * r)


def gphi(z):
    r = np.abs(z)
    out = np.zeros_like(z)
    nz = r > 0
    out[nz] = np.arctan(r[nz]) * z[nz] / r[nz]
    return out


def partial_min(fv, x0=None):
    """min over anti-analytic k of mean phi(f + k); returns (value, g values, x)."""
    def obj(x):
        kc = np.zeros(M, complex)
        kc[ANTI] = x[:HALF] + 1j * x[HALF:]
        g = fv + vals(kc)
        val = phi(g).mean()
        gc = coefs(gphi(g))[ANTI]
        return val, np.concatenate([gc.real, gc.imag])
    if x0 is None:
        x0 = np.zeros(2 * HALF)
    res = minimize(obj, x0, jac=True, method="L-BFGS-B", options={"maxiter": 5000, "gtol": 1e-12, "ftol": 1e-15})
    kc = np.zeros(M, complex)
    kc[ANTI] = res.x[:HALF] + 1j * res.x[HALF:]
    g = fv + vals(kc)
    return res.fun, g, res.x


def dual_norm(psic):
    """max |<psi, tau>| over analytic tau (freq 0..HALF-1) with |tau| <= 1 on the grid."""
    E = ZETA[:, None] ** np.arange(HALF)[None, :]
    c = cp.Variable(HALF, complex=True)
    prob = cp.Problem(cp.Maximize(cp.real(cp.sum(cp.multiply(np.conj(psic[:HALF]), c)))), [cp.abs(E @ c) <= 1])
    prob.solve(solver=cp.CLARABEL)
    return prob.value


def inner(u, v):  # <u, v> = mean(u conj v) on values
    return np.mean(u * np.conj(v))


def run(seed, n=8, deg=10, spiky=False):
    rng = np.random.default_rng(seed)
    C = rng.normal(size=(n, deg)) + 1j * rng.normal(size=(n, deg))
    if spiky:  # a few nearly parallel functions with wild phases: stress test
        C[1:4] = C[0] + 0.3 * C[1:4]
    C = C / np.linalg.norm(C, 2)          # synthesis operator norm 1 => Bessel constant 1
    psic = np.zeros((n, M), complex)
    psic[:, :deg] = C
    psiv = np.array([vals(p) for p in psic])
    a = rng.uniform(0.05, 1.0, size=n)
    a = a / np.linalg.norm(a)
    beta = np.array([dual_norm(p) for p in psic])
    best = None
    vals_eps = {}
    for eps in itertools.product([1, -1], repeat=n):
        e = np.array(eps)
        fv = (e * a) @ psiv
        val, g, x = partial_min(fv)
        vals_eps[eps] = (val, g)
        if best is None or val > best[0]:
            best = (val, eps, g, fv)
    val, eps, g, fv = best
    F = gphi(g)
    Fc = coefs(F)
    anti_leak = np.linalg.norm(Fc[ANTI]) / np.linalg.norm(Fc)
    coef = np.array([inner(F, psiv[j]) for j in range(n)])
    # Bregman check for each j
    rows = []
    for j in range(n):
        e2 = list(eps)
        e2[j] = -e2[j]
        val2, g2 = vals_eps[tuple(e2)]
        D = np.mean(phi(g2) - phi(g) - np.real(F * np.conj(g2 - g)))
        lhs = val - val2
        rhs = np.real(inner(F, 2 * eps[j] * a[j] * psiv[j])) - D
        rows.append((j, a[j], beta[j], abs(coef[j]), abs(coef[j]) / a[j], abs(coef[j]) / (a[j] * beta[j] ** 4),
                     D / (4 * a[j] ** 2 * beta[j] ** 4), lhs - rhs))
    print(f"seed={seed} spiky={spiky} max|F|={np.abs(F).max():.4f} (pi/2={np.pi/2:.4f}) anti-leak={anti_leak:.1e}")
    print(" j    a_j    beta_j  |<F,psi_j>|  ratio/a  ratio/(a b^4)  D/(t^2 b^4)  identity-err")
    for r in rows:
        print(" %d  %.4f  %.4f   %.4f     %.3f    %9.2f     %9.3f   %.1e" % r)
    return min(r[4] for r in rows), min(r[5] for r in rows)


if __name__ == "__main__":
    seeds = [int(s) for s in sys.argv[1:]] or [0, 1]
    for s in seeds:
        run(s)
        run(s, spiky=True)
