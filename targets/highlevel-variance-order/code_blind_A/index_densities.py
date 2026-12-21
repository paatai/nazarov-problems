# Curated by Paata Ivanisvili
"""Monte Carlo check of P2/P3 (blind reconstruction A): signs of p_d - sum_{k<d} p_k for isotropic and anisotropic fields.

For the covariance K(x) = exp(-x.Bx/2) with B positive definite (spectral measure N(0, B)) one has sigma = 1, Lambda = B and
Cov(d_ij F, d_kl F) = B_ij B_kl + B_ik B_jl + B_il B_jk, so Cov(Z_ij, Z_kl) = B_ik B_jl + B_il B_jk with Z = Hess F + F B.
Writing B = C C^T, Z = C G C^T with G symmetric, Cov(G_ij, G_kl) = delta_ik delta_jl + delta_il delta_jk.
Only the conditional expectations E[|det H_u| ; ind H_u = k] are computed (the common factor of all p_k is dropped).
"""
import math

import numpy as np


def sample_G(d, n, rng):
    A = rng.normal(size=(n, d, d))
    return (A + np.transpose(A, (0, 2, 1))) / math.sqrt(2) * 1.0


def ell_star(B, d):
    # s^2 = E|Z|_F^2 = sum_ij (B_ii B_jj + B_ij^2) = (tr B)^2 + |B|_F^2
    ev = np.linalg.eigvalsh(B)
    mu, M = ev[0], ev[-1]
    s = math.sqrt(np.trace(B) ** 2 + np.sum(B * B))
    dfact = math.prod(range(1, 2 * d, 2))
    return s / mu * max(2 * math.sqrt(2), (2 ** (d + 1) * (1 + M / mu) ** d * dfact) ** (1 / (2 * d))), s


def densities(B, u, G):
    d = B.shape[0]
    C = np.linalg.cholesky(B)
    Z = C @ G @ C.T
    H = -u * B + Z
    ev = np.linalg.eigvalsh(H)
    ind = (ev < 0).sum(axis=1)
    det = np.abs(np.prod(ev, axis=1))
    return [float(np.mean(det * (ind == k))) for k in range(d + 1)]


def main():
    rng = np.random.default_rng(20261221)
    cases = [("isotropic d=2", np.eye(2)), ("isotropic d=3", np.eye(3)), ("isotropic d=4", np.eye(4)),
             ("anisotropic d=2", np.diag([1.0, 4.0])), ("anisotropic d=3", np.diag([1.0, 2.0, 4.0]))]
    for name, B in cases:
        d = B.shape[0]
        G = sample_G(d, 400000, rng)
        chk = np.mean(np.sum((np.linalg.cholesky(B) @ G @ np.linalg.cholesky(B).T) ** 2, axis=(1, 2)))
        ls, s = ell_star(B, d)
        print(f"{name}: s^2 formula {s*s:.4f}, Monte Carlo {chk:.4f}; ell_* = {ls:.3f}")
        for u in [0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0, ls]:
            p = densities(B, u, G)
            tot = sum(p[:-1])
            print(f"   u={u:6.3f}  E_k={['%.4g' % x for x in p]}  p_d-sum>0: {p[-1] > tot}   "
                  f"p_d-p_(d-1)>0: {p[-1] > p[-2]}   p_d-p_(d-1)-p_0>0: {p[-1] > p[-2] + p[0]}")
    # isotropic formula of P3 against the general one, Bargmann-Fock: k(r) = exp(-r/2)
    for d in (2, 3, 4, 5):
        k1, k2 = -0.5, 0.25
        dfact = math.prod(range(1, 2 * d, 2))
        iso = 2 * (2 * dfact) ** (1 / (2 * d)) * math.sqrt(d * (d + 2) * k2 - d * k1 ** 2) / abs(k1)
        print(f"d={d}: isotropic formula {iso:.6f}, general formula {ell_star(np.eye(d), d)[0]:.6f}")


if __name__ == "__main__":
    main()
