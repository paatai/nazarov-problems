# Curated by Paata Ivanisvili
# N045K2, paper audit 1: an attempt to refute the Liouville theorem (Theorem 1.3).
# Lattice of equal droplets in R^k: for alpha<2 the kernel g=|x|^{-(k-alpha)} is subharmonic off 0
# (Lap g = (k-alpha)(2-alpha)|x|^{-(k-alpha)-2} > 0), so the other droplets confine each droplet, and a
# droplet with the density (rho^2-|x|^2)_+^{1-alpha/2} (regular edge) could be in equilibrium.
# Energy per cell (renormalized): E(rho) = sum_{xi != 0} |xi|^{-alpha} F(rho|xi|)^2, F = Fourier transform of the
# normalized profile.  An equilibrium of disjoint droplets needs a critical point rho < (half of the
# distance of neighbours).  Theorem 1.3 (V const on the support, frequency argument) says: there is none.
import itertools
import numpy as np
from scipy.special import jv, gammaln

def F(t, mu):
    """Gamma(mu+1) (2/t)^mu J_mu(t), mu = k/2+nu; F(0)=1"""
    t = np.asarray(t, float)
    return np.exp(gammaln(mu + 1) + mu * np.log(2 / t)) * jv(mu, t)

def dual_norms(basis, n):
    k = basis.shape[0]
    D = 2 * np.pi * np.linalg.inv(basis).T
    rng = np.arange(-n, n + 1)
    G = np.array(np.meshgrid(*[rng] * k, indexing="ij")).reshape(k, -1).T
    G = G[np.any(G != 0, axis=1)]
    q = np.sqrt(np.sum((G @ D) ** 2, axis=1))
    cut = 2 * np.pi * n * np.min(np.linalg.norm(D, axis=1)) / (2 * np.pi) * 0.86
    q = q[q < cut]
    u, m = np.unique(np.round(q, 9), return_counts=True)
    return u, m

LAT = {
    "square": np.eye(2),
    "hexagonal": np.array([[1.0, 0.0], [0.5, np.sqrt(3) / 2]]),
    "cubic": np.eye(3),
    "fcc": np.array([[0.0, 1, 1], [1, 0, 1], [1, 1, 0]]) / np.sqrt(2),
}

for name, B in LAT.items():
    k = B.shape[0]
    q, mult = dual_norms(B, 60 if k == 2 else 22)
    for alpha in (1.05, 1.25, 1.5, 1.75, 1.95):
        mu = k / 2 + 1 - alpha / 2
        rhos = np.linspace(0.15, 0.9, 76)        # neighbours have distance 1: disjoint iff rho<0.5
        En = np.array([np.sum(mult * q ** (-alpha) * F(r * q, mu) ** 2) for r in rhos])
        d = np.diff(En)
        first = np.argmax(d > 0) if np.any(d > 0) else None
        crit = rhos[first] if first is not None else np.inf
        print("%-9s k=%d alpha=%.2f: E(0.3)=%.5f E(0.5)=%.5f; first critical point of E at rho = %.3f  (disjoint needs < 0.5): %s"
              % (name, k, alpha, np.interp(0.3, rhos, En), np.interp(0.5, rhos, En), crit, "consistent" if crit >= 0.5 else "PROBLEM"), flush=True)
