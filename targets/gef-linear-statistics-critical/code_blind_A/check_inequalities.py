# Curated by Paata Ivanisvili
"""Numerical sanity checks (evidence only) of the exact inequalities used in
blind_reconstruction_A.md, for centred circular complex Gaussian vectors in C^n, n = 3.

(I1) alpha -> log E prod |X_j|^{-alpha_j} is supermodular on [0,2)^n  (quadrature of the Laplace formula)
(I2) E e^{u+v} >= E e^u E e^v for u = sum a_j log|X_j|, v = sum b_j log|X_j|, a_j, b_j >= 0
(I3) E e^{u-v} <= E e^u E e^{-v}
Exact values: Monte Carlo is avoided where possible; for n = 3 we integrate the radial part exactly
and the direction on the sphere S^5 with a large quasi-random sample common to all exponents.
"""
import numpy as np
from scipy.special import gammaln
from scipy.stats import qmc, norm

rng = np.random.default_rng(5)
n = 3
M = 2 ** 19
S = qmc.Sobol(2 * n, seed=1).random(M)
G = norm.ppf(np.clip(S, 1e-12, 1 - 1e-12))
Z = G[:, :n] + 1j * G[:, n:]
W = Z / np.linalg.norm(Z, axis=1, keepdims=True)


def moment(logabs, al):
    """log E prod |X_j|^{al_j}; X = B zeta; homogeneous of degree s = sum al: E|zeta|^s = Gamma(n+s/2)/Gamma(n)"""
    s = al.sum()
    v = logabs @ al
    m = v.max()
    return gammaln(n + s / 2) - gammaln(n) + m + np.log(np.mean(np.exp(v - m)))


worst = dict(I1=np.inf, I2=np.inf, I3=np.inf)
for trial in range(60):
    k = int(rng.integers(3, 5))            # number of linear forms, possibly more than n
    B = rng.normal(size=(k, n)) + 1j * rng.normal(size=(k, n))
    B /= np.linalg.norm(B, axis=1, keepdims=True)
    L = np.log(np.abs(W @ B.T))
    a, b, w = (rng.uniform(0, 0.45, k) for _ in range(3))
    worst["I1"] = min(worst["I1"], moment(L, -a - b - w) + moment(L, -a) - moment(L, -a - b) - moment(L, -a - w))
    a2, b2 = rng.uniform(0, 3, k), rng.uniform(0, 3, k)
    worst["I2"] = min(worst["I2"], moment(L, a2 + b2) - moment(L, a2) - moment(L, b2))
    worst["I3"] = min(worst["I3"], moment(L, a2) + moment(L, -a) - moment(L, a2 - a))
print("minimal slack over 60 random configurations (must be >= 0 up to sampling error ~1e-3):")
for key, val in worst.items():
    print("  ", key, "%.5f" % val)

# regularisation identity  E log|a + eta xi| = log|a| + E_1(|a|^2/eta^2)/2
from scipy.special import exp1
xi = (norm.ppf(np.clip(S[:, 0], 1e-12, 1 - 1e-12)) + 1j * norm.ppf(np.clip(S[:, 1], 1e-12, 1 - 1e-12))) / np.sqrt(2)
for aa, eta in ((0.5, 0.3), (0.1, 0.5), (1.3, 1.0)):
    print("   E log|a+eta xi| - log|a| = %.6f,  E_1/2 = %.6f" % (np.mean(np.log(np.abs(aa + eta * xi))) - np.log(aa),
                                                              exp1(aa ** 2 / eta ** 2) / 2))
