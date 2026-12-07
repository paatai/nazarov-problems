"""Numerical check of Lemma 5.2 (period Parseval) of blind_B2.md:

    |int_W |P|^2 - int_W ||h||^2|  <=  2T int_W ||h'(t)|| ||h(t)|| dt,   W = [a, a+T], T = 2pi/D,

for P(t) = sum_{j<m} e^{ijDt} h_j(t), h_j in E_{s0} with frequencies in [0, Lambda0].
Reports the worst ratio LHS/RHS over random and structured trials (must be <= 1).
Quadrature: Gauss-Legendre on W with enough nodes for (m-1)+Lambda0*T/(2pi) oscillations.
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")

import numpy as np
from scipy.special import roots_legendre

rng = np.random.default_rng(20261207)


def make_h(m, s0, lam0, mode):
    """Return (rho, c) arrays of shape (m, s0): h_j(t) = sum_k c[j,k] exp(i rho[j,k] t)."""
    rho = rng.uniform(0.0, lam0, size=(m, s0))
    c = rng.normal(size=(m, s0)) + 1j * rng.normal(size=(m, s0))
    if mode == "sparse":
        c[rng.random(m) < 0.5, :] = 0.0
    elif mode == "aligned":
        # near-confluent frequencies, coefficients making h_j close to linear functions with aligned phases
        eps = 1e-3 * max(lam0, 1e-9)
        rho = np.tile(np.array([0.0, eps] + [0.0] * (s0 - 2))[:s0], (m, 1)) if s0 >= 2 else rho
        if s0 >= 2:
            amp = 1.0 / np.sqrt(np.arange(1, m + 1))
            c = np.zeros((m, s0), complex)
            # h_j(t) ~ amp_j * ( beta_j + (e^{i eps t}-1)/(i eps) ) ~ amp_j (beta_j + t)
            beta = -0.5 + 0.1 * rng.normal(size=m)
            c[:, 0] = amp * (beta - 1.0 / (1j * eps))
            c[:, 1] = amp * (1.0 / (1j * eps))
    elif mode == "hilbert":
        # coefficient vector near the extremal of the Hilbert form: phases e^{i j theta}, theta small
        theta = 1e-2
        ph = np.exp(1j * theta * np.arange(m))
        c = c * ph[:, None]
    return rho, c


_GL = {}


def gauss_legendre(n):
    """Cached nodes; n is rounded up to a multiple of 100 to keep the cache small."""
    n = 100 * ((n + 99) // 100)
    if n not in _GL:
        _GL[n] = roots_legendre(n)
    return _GL[n]


def check(m, s0, lam0, D, a, mode, nodes=None):
    T = 2 * np.pi / D
    rho, c = make_h(m, s0, lam0, mode)
    if nodes is None:
        nodes = int(6 * m + 4 * lam0 * T + 200)
    x, w = gauss_legendre(nodes)
    t = a + T * (x + 1) / 2
    w = w * T / 2
    E = np.exp(1j * rho[:, :, None] * t[None, None, :])  # (m, s0, N)
    h = np.einsum("jk,jkn->jn", c, E)
    hp = np.einsum("jk,jkn->jn", c * 1j * rho, E)
    P = np.sum(np.exp(1j * np.arange(m)[:, None] * D * t[None, :]) * h, axis=0)
    lhs = abs(np.sum(w * (np.abs(P) ** 2 - np.sum(np.abs(h) ** 2, axis=0))))
    nh = np.sqrt(np.sum(np.abs(h) ** 2, axis=0))
    nhp = np.sqrt(np.sum(np.abs(hp) ** 2, axis=0))
    rhs = 2 * T * np.sum(w * nh * nhp)
    scale = np.sum(w * nh**2)
    return lhs, rhs, scale


if __name__ == "__main__":
    worst = 0.0
    worst_case = None
    count = 0
    for mode in ["random", "sparse", "aligned", "hilbert"]:
        for s0 in [1, 2, 3, 4]:
            for lam0 in [0.5, 3.0, 10.0]:
                for m in [2, 5, 20, 100, 300]:
                    for _ in range(4):
                        D = rng.uniform(8 * np.pi, 8 * np.pi * 20)
                        T = 2 * np.pi / D
                        a = rng.uniform(0, 1 - T)
                        lhs, rhs, scale = check(m, s0, lam0, D, a, mode)
                        if rhs <= 1e-14 * max(scale, 1e-300):
                            # h' == 0 (s0 = 1 with zero frequency etc.): then LHS must vanish
                            ratio = 0.0 if lhs <= 1e-9 * max(scale, 1e-300) else np.inf
                        else:
                            ratio = lhs / rhs
                        count += 1
                        if ratio > worst:
                            worst = ratio
                            worst_case = (mode, s0, lam0, m, D, a, lhs, rhs)
    print(f"trials={count}  worst ratio |O| / (2T int ||h'|| ||h||) = {worst:.4f}")
    print("worst case (mode, s0, Lambda0, m, D, a, |O|, RHS):", worst_case)
    # quadrature sanity: refine nodes on one case
    rng2_state = rng.bit_generator.state
    l1 = check(100, 3, 3.0, 300.0, 0.3, "random", nodes=800)
    rng.bit_generator.state = rng2_state
    l2 = check(100, 3, 3.0, 300.0, 0.3, "random", nodes=1600)
    print(f"quadrature refinement: |O| = {l1[0]:.12e} (800 nodes), {l2[0]:.12e} (1600 nodes)")
