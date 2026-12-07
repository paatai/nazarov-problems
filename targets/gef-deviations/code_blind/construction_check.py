"""Evidence-only Monte Carlo check of the lower-bound construction (blind reconstruction, gef-deviations).

h(w) = (1-|w|^2)^3_+  (C^2, compact support), Delta h = 12(1-t)(3t-1), t=|w|^2;  A_+ = 12 (at 0), A_- = 4.
F^{(s)} = sum_{n<=N} e^{-s} zeta_n z^n/sqrt(n!) + sum_{n>N} zeta_n z^n/sqrt(n!),  N ~ rho^2 r^2.
X = int Delta h(z/r) (log|F^(s)(z)| e^{-|z|^2/2} + gamma/2) dm(z)   ( = 2 pi r^2 nbar(r,h) when s=0 ).
Compare the sample mean of X with  int Delta h(z/r) (1/2) log v_s(z) dm  and with the 'ideal' gain  pi A_+ s N,
and report the sample s.d.; the cost of the change of measure is 2 s (N+1).
"""
import numpy as np
from scipy.special import gammaln
from scipy.stats import poisson

rng = np.random.default_rng(7)
EG = 0.5772156649015329

def lap_h(w2):
    return np.where(w2 < 1, 12 * (1 - w2) * (3 * w2 - 1), 0.0)

def sample_X(r, N, s, n_grid=361, nsamp=40):
    L = r
    xs = np.linspace(-L, L, n_grid)
    dx = xs[1] - xs[0]
    Xg, Yg = np.meshgrid(xs, xs)
    Z = (Xg + 1j * Yg).ravel()
    w2 = np.abs(Z) ** 2 / r ** 2
    keep = w2 < 1
    Z = Z[keep]
    lh = lap_h(w2[keep])
    nmax = int(r * r + 12 * r + 60)
    n = np.arange(nmax)
    absz = np.abs(Z)
    absz[absz == 0] = 1e-300
    # log |z^n e^{-|z|^2/2}/sqrt(n!)| and phase
    logmod = np.outer(np.log(absz), n) - (absz ** 2 / 2)[:, None] - 0.5 * gammaln(n + 1)[None, :]
    basis = np.exp(logmod) * np.exp(1j * np.outer(np.angle(Z), n))
    scale = np.where(n <= N, np.exp(-s), 1.0)
    out = []
    for _ in range(nsamp):
        zeta = (rng.standard_normal(nmax) + 1j * rng.standard_normal(nmax)) / np.sqrt(2)
        Fh = basis @ (scale * zeta)
        u = np.log(np.abs(Fh))
        out.append(np.sum(lh * (u + EG / 2)) * dx * dx)
    # predicted mean
    Pz = poisson.cdf(N, np.abs(Z) ** 2)
    vs = np.exp(-2 * s) * Pz + (1 - Pz)
    pred = np.sum(lh * 0.5 * np.log(vs)) * dx * dx
    return np.array(out), pred

for (r, rho, s) in [(8.0, 0.0, 0.0), (8.0, 0.35, 3.0), (10.0, 0.35, 3.0), (10.0, 0.35, 6.0)]:
    N = int(rho ** 2 * r ** 2) if rho > 0 else -1
    X, pred = sample_X(r, N, s)
    ideal = np.pi * 12 * s * max(N, 0)
    print("r=%4.1f N=%3d s=%.1f : mean X = %8.2f  (pred %8.2f, ideal pi*A+*s*N = %8.2f), sd = %.2f, cost 2s(N+1) = %.1f"
          % (r, N, s, X.mean(), pred, ideal, X.std(ddof=1), 2 * s * (N + 1)))
