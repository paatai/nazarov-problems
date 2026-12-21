"""Numerical checks for the finite-range truncation of Kostlan's ensemble (constructor_A.md, Sections 5-6).

Curated by Paata Ivanisvili.

Checks (all [numerical], evidence only):
  (1) the eigenvector bound  sin angle(x, l(z)) <= 2|zeta|/|w|  on random samples (z = w x + zeta);
  (2) the remainder variance  Var G_r(x) = E_tilted (1 - chi(kappa))^2,  kappa = n sin^2 angle(x, l(z)) / r^2,
      by Monte Carlo under the tilted law (|w|^2 ~ Gamma(n+1), zeta ~ N_C(0, I_m)), against the proved bound
      P_tilted(kappa >= 1) <= (2^m + 1) exp(-r^2/16);
  (3) the covariance bound  sum_{j=0}^n a^j b^(n-j) <= 3 exp(-n delta^2 / (2 pi^2)),  a = cos^2(delta/2), b = sin^2(delta/2);
  (4) the Gamma moment bound  n^(2j) E |w|^(-4j) <= 16^j  for n >= 4j.

Run:  OMP_NUM_THREADS=1 nice -n 10 python3 check_truncation.py
"""
import math
import numpy as np

rng = np.random.default_rng(20261221)


def chi(t):
    """Smooth cut-off: 1 on [0,1], 0 on [4,inf), C^infinity in between."""
    t = np.asarray(t, dtype=float)
    out = np.zeros_like(t)
    out[t <= 1] = 1.0
    mid = (t > 1) & (t < 4)
    s = (t[mid] - 1.0) / 3.0

    def e(u):
        return np.where(u > 0, np.exp(-1.0 / np.maximum(u, 1e-300)), 0.0)

    out[mid] = e(1 - s) / (e(1 - s) + e(s))
    return out


def top_eigvec(z):
    """Top unit eigenvector of Re z Re z^T + Im z Im z^T, for a batch z of shape (N, m+1)."""
    a, b = z.real, z.imag
    M = a[:, :, None] * a[:, None, :] + b[:, :, None] * b[:, None, :]
    w, v = np.linalg.eigh(M)
    return v[:, :, -1]


def sample_tilted(n, m, N):
    """z = w e_0 + zeta under the tilted law |e_0.z|^(2n) dgamma / n!."""
    R2 = rng.gamma(n + 1, 1.0, size=N)
    th = rng.uniform(0, 2 * np.pi, size=N)
    w = np.sqrt(R2) * np.exp(1j * th)
    zeta = (rng.normal(size=(N, m)) + 1j * rng.normal(size=(N, m))) / np.sqrt(2)
    z = np.concatenate([w[:, None], zeta], axis=1)
    return z, w, zeta


def check_eigvec(m=2, N=20000):
    worst = 0.0
    for n in (5, 50, 500):
        z, w, zeta = sample_tilted(n, m, N)
        l = top_eigvec(z)
        cos = np.abs(l[:, 0])
        sin = np.sqrt(np.maximum(0.0, 1 - cos ** 2))
        bound = 2 * np.linalg.norm(zeta, axis=1) / np.abs(w)
        ratio = np.max(sin / bound)
        worst = max(worst, ratio)
        print(f"(1) m={m} n={n}: max sin/(2|zeta|/|w|) = {ratio:.4f}  (must be <= 1)")
    # adversarial-ish: random z from the untilted Gaussian (small |w| allowed)
    z = (rng.normal(size=(N, m + 1)) + 1j * rng.normal(size=(N, m + 1))) / np.sqrt(2)
    w, zeta = z[:, 0], z[:, 1:]
    l = top_eigvec(z)
    sin = np.sqrt(np.maximum(0.0, 1 - l[:, 0] ** 2))
    ratio = np.max(sin / (2 * np.linalg.norm(zeta, axis=1) / np.abs(w)))
    print(f"(1) m={m} untilted: max ratio = {ratio:.4f}")
    return max(worst, ratio)


def check_remainder(m=2, N=200000):
    print("(2) Var G_r(x) = E_tilted (1-chi(kappa))^2 versus the proved bound on P(kappa>=1)")
    for n in (100, 1000, 10000):
        z, w, zeta = sample_tilted(n, m, N)
        l = top_eigvec(z)
        sin2 = np.maximum(0.0, 1 - l[:, 0] ** 2)
        for r in (1.0, 2.0, 3.0, 4.0, 6.0):
            if r * r >= n:
                continue
            kappa = n * sin2 / r ** 2
            var = np.mean((1 - chi(kappa)) ** 2)
            p = np.mean(kappa >= 1)
            bound = min(1.0, (2 ** m + 1) * math.exp(-r * r / 16))
            print(f"    m={m} n={n:6d} r={r:3.1f}: VarG_r~{var:.2e}  P(kappa>=1)~{p:.2e}  bound {bound:.2e}")


def check_cov_bound():
    worst = 0.0
    for n in list(range(1, 60)) + [100, 300, 1000, 5000]:
        for delta in np.linspace(0, np.pi / 2, 400):
            a, b = math.cos(delta / 2) ** 2, math.sin(delta / 2) ** 2
            s = sum(a ** j * b ** (n - j) for j in range(n + 1))
            rhs = 3 * math.exp(-n * delta ** 2 / (2 * math.pi ** 2))
            worst = max(worst, s / rhs)
    print(f"(3) max over n, delta of sum a^j b^(n-j) / (3 exp(-n delta^2/(2 pi^2))) = {worst:.4f}  (must be <= 1)")
    return worst


def check_gamma_moments():
    worst = 0.0
    for j in (1, 2, 3):
        for n in range(4 * j, 400):
            # E Gamma(n+1)^(-2j) = Gamma(n+1-2j)/Gamma(n+1)
            val = n ** (2 * j) * math.exp(math.lgamma(n + 1 - 2 * j) - math.lgamma(n + 1))
            worst = max(worst, val / 16 ** j)
    print(f"(4) max n^(2j) E|w|^(-4j) / 16^j over j<=3, 4j<=n<400: {worst:.4f}  (must be <= 1)")
    return worst


if __name__ == "__main__":
    check_eigvec(m=2)
    check_eigvec(m=3)
    check_cov_bound()
    check_gamma_moments()
    check_remainder(m=2)
    check_remainder(m=3, N=100000)
