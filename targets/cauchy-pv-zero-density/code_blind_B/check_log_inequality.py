# Numerical sanity check (not a proof) of the log inequality of Section 3 of blind_reconstruction_B.md:
#   int log|C(rho)| rho dA >= M log M - M - min U,   rho >= 0, M = int rho, U = int log|z-w| rho(w) dA(w),
# and of the exact form with + int (N(s) - 1) ds, where N(s) is the number of components of {U < s}.
# (max N = 1 is the case of equality; there lhs and rhs agree up to the quadrature error).
# rho is a sum of Gaussians (not compactly supported, but the tails are negligible); their potentials are explicit:
#   C of a mass-m Gaussian of variance parameter s centred at p:  m (1 - exp(-|z-p|^2/s^2)) / (z-p)
#   U of it: m ( log|z-p| + E1(|z-p|^2/s^2)/2 ).
import numpy as np
from scipy.special import exp1
from scipy.ndimage import label

rng = np.random.default_rng(1)
EULER = 0.5772156649015329


def fields(Z, P, S, M):
    f = np.zeros_like(Z)
    U = np.zeros(Z.shape)
    rho = np.zeros(Z.shape)
    for p, s, m in zip(P, S, M):
        d = Z - p
        r2 = np.abs(d) ** 2 / s ** 2
        small = r2 < 1e-12
        d1 = np.where(small, 1.0, d)
        f += np.where(small, 0.0, m * (-np.expm1(-r2)) / d1)
        U += m * np.where(small, np.log(s) - EULER / 2,
                          np.log(np.abs(d1)) + 0.5 * exp1(np.where(small, 1.0, r2)))
        rho += m * np.exp(-r2) / (np.pi * s ** 2)
    return f, U, rho


def run(k, n=900, R=4.0):
    P = rng.uniform(-1, 1, k) + 1j * rng.uniform(-1, 1, k)
    S = rng.uniform(0.12, 0.4, k)
    M = rng.uniform(0.3, 1.5, k)
    x = (np.arange(n) + 0.5) / n * 2 * R - R
    X, Y = np.meshgrid(x, x)
    h = x[1] - x[0]
    f, U, rho = fields(X + 1j * Y, P, S, M)
    m = M.sum()
    lhs = np.sum(np.log(np.abs(f)) * rho) * h * h
    rhs = m * np.log(m) - m - U.min()
    # int (N(s)-1) ds up to a level above all saddles
    lev = np.linspace(U.min(), U[np.abs(X + 1j * Y) < 2].max(), 1200)
    N = np.array([label(U < s)[1] for s in lev[1:]])
    extra = np.sum((N - 1) * np.diff(lev))
    return lhs, rhs, extra, N.max()


if __name__ == "__main__":
    print("bumps    lhs        rhs     rhs + int(N-1)ds   max N")
    for k in [1, 2, 3, 4, 6, 8]:
        for _ in range(2):
            a, b, e, nm = run(k)
            # quadrature error: log|f| is singular at the zeros of f, and U.min() is taken on the grid
            tol = 5e-3 * (1 + abs(b))
            print(f"{k:4d} {a:10.4f} {b:10.4f} {b + e:14.4f} {nm:8d}   {'ok' if a >= b - tol else 'VIOLATION'}", flush=True)
