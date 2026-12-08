"""Evidence for Lemma 1 / Theorem 1 of blind_reconstruction_B.md (rotation averaging).

For a head pattern (distances m_j = N - k_j) build mu = mu_1 * ... * mu_n,
mu_j = (delta_0 - e^{-i k_j eps_j} delta_{eps_j})/2, eps_j = min(pi/m_j, Delta/n), and check:
  * mu-hat(k_j) = 0, |mu-hat| <= 1, atoms in [0, Delta], total variation <= 1;
  * 1/|mu-hat(N)| <= (e*pi/Delta)^n;
  * for a random h (polynomial of degree N+T) that is small on the arc I, T_mu h has no head,
    (T_mu h)^(N) = mu-hat(N) * h^(N), and ||T_mu h||_{L2(I')} <= ||h||_{L2(I)}.
Single-threaded numpy.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np

rng = np.random.default_rng(1)


def build_mu(ks, N, Delta):
    n = len(ks)
    atoms = {0.0: 1.0 + 0j}
    for k in ks:
        m = N - k
        eps = min(np.pi / m, Delta / n)
        new = {}
        for phi, c in atoms.items():
            new[phi] = new.get(phi, 0) + 0.5 * c
            p2 = phi + eps
            new[p2] = new.get(p2, 0) - 0.5 * c * np.exp(-1j * k * eps)
        atoms = new
    phis = np.array(list(atoms.keys()))
    cs = np.array(list(atoms.values()))
    return phis, cs


def muhat(phis, cs, k):
    return np.sum(cs * np.exp(1j * np.outer(np.atleast_1d(k), phis)), axis=1)


def l2_on_arc(coef, t0, length, M=1 << 15):
    """L2(arc) norm (normalized measure) of the polynomial with coefficients coef on
    the arc {e^{2 pi i t}: t0 < t < t0+length}, by midpoint rule on M points of the arc."""
    t = t0 + (np.arange(M) + 0.5) * length / M
    z = np.exp(2j * np.pi * t)
    vals = np.polynomial.polynomial.polyval(z, coef)
    return np.sqrt(np.mean(np.abs(vals) ** 2) * length)


def check(ks, N, ell, T=40, label=""):
    n = len(ks)
    Delta = np.pi * ell
    phis, cs = build_mu(ks, N, Delta)
    tv = np.sum(np.abs(cs))
    mh_head = np.max(np.abs(muhat(phis, cs, ks)))
    mhN = abs(muhat(phis, cs, [N])[0])
    bound = (np.e * np.pi / Delta) ** n
    # random h: head + tail of length T, normalized
    coef = np.zeros(N + T + 1, complex)
    coef[ks] = rng.normal(size=n) + 1j * rng.normal(size=n)
    coef[N:] = rng.normal(size=T + 1) + 1j * rng.normal(size=T + 1)
    coef /= np.linalg.norm(coef)
    kk = np.arange(N + T + 1)
    tcoef = coef * muhat(phis, cs, kk)
    # arc I = (0, ell) in normalized angle t; rotations by phi (radians) = phi/(2 pi) in t
    I_norm = l2_on_arc(coef, 0.0, ell)
    Ip_norm = l2_on_arc(tcoef, 0.0, ell - Delta / (2 * np.pi))
    print(f"{label:>10s} n={n:2d} N={N:6d} ell={ell:.3f} atoms={len(phis):5d} "
          f"max|phi|/Delta={phis.max()/Delta:.3f} TV={tv:.3f} max|muhat(k_j)|={mh_head:.1e} "
          f"1/|muhat(N)|={1/mhN:.3e} bound(e pi/Delta)^n={bound:.3e} "
          f"head of T_mu h={np.max(np.abs(tcoef[ks])):.1e} "
          f"coefN ratio={abs(tcoef[N]/coef[N]/muhat(phis, cs, [N])[0]):.6f} "
          f"||T h||_L2(I')/||h||_L2(I)={Ip_norm/I_norm:.3f}")


if __name__ == "__main__":
    for n in [2, 4, 6, 8, 10]:
        N = 2 ** (n + 1)
        check([N - 2 ** j for j in range(n, 0, -1)], N, 0.5, label="lacunary")
    for n in [2, 4, 6, 8, 10]:
        N = 3 * n
        check(list(range(N - n, N)), N, 0.5, label="dense")
    for n in [4, 8, 12]:
        N = 5000
        ks = sorted(rng.choice(N, size=n, replace=False))
        check(ks, N, 0.5, label="random")
    for ell in [0.05, 0.2, 1.0]:
        n = 8
        N = 2 ** (n + 1)
        check([N - 2 ** j for j in range(n, 0, -1)], N, ell, label="lac/ell")
        check(list(range(N - n, N)), N, ell, label="dense/ell")
