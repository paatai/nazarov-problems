"""Numerical evidence for the blind reconstruction of R1/R2 (evidence only, not proof).

Single-threaded. Run: python3 checks.py
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import itertools
import numpy as np

rng = np.random.default_rng(20261207)


def arc_gram(freqs, center, half):
    """G[k,l] = int_{center-half}^{center+half} e((f_l - f_k) t) dt."""
    f = np.asarray(freqs, dtype=float)
    d = f[None, :] - f[:, None]
    with np.errstate(divide="ignore", invalid="ignore"):
        G = np.where(d == 0, 2 * half, np.sin(2 * np.pi * d * half) / (np.pi * d))
    return G * np.exp(2j * np.pi * d * center)


def example_pairs(d, eps=0.25):
    """E = {xi_{2j} = xi_{2j+1}, j<d} x [-eps, eps]; T_E on span{phi_0..phi_{2d-1}} exactly.

    For E = A x I with A depending only on xi_0..xi_{m-1}, T_E = T_1 (+) nu*Id, where
    T_1[k,l] = E[1_A xi_k xi_l] * int_I e((l-k)t) dt  (k,l < m).
    """
    m = 2 * d
    signs = np.array(list(itertools.product([-1, 1], repeat=m)), dtype=float)
    A = np.all(signs[:, 0::2] == signs[:, 1::2], axis=1)
    pA = A.mean()
    S = signs[A]
    corr = (S.T @ S) / len(signs)  # E[1_A xi_k xi_l]
    T1 = corr * arc_gram(range(m), 0.0, eps)
    nu = pA * 2 * eps
    ev = np.linalg.eigvalsh(T1)
    return nu, int(np.sum(ev < nu / 2)), ev.min() / nu


def example_poly(L):
    """E = {xi_0=...=xi_{L-1}=1} x [-eps, eps], eps = L^{-3/2}/10; T_E = 2^{-L} B (+) nu*Id."""
    eps = 1.0 / (10 * L ** 1.5)
    B = arc_gram(range(L), 0.0, eps)
    ev = np.linalg.eigvalsh(B)
    # nu = 2^{-L} * 2 eps; T_E eigenvalue < nu/2  <=>  eig(B) < eps
    cnt = int(np.sum(ev < eps))
    # compression of B/(2 eps) to V = {sum c_k = 0}
    Qv, _ = np.linalg.qr(np.vstack([np.ones(L), np.eye(L)[: L - 1] - np.eye(L)[1:L]]).T)
    V = Qv[:, 1:]
    top = np.linalg.eigvalsh(V.conj().T @ B @ V).max() / (2 * eps)
    lognu = L * np.log(2) - np.log(2 * eps)
    return cnt, lognu, top


def scan_product_family(Lmax=60):
    """E = {xi_0..xi_{L-1} fixed} x arc of length 2 eps; dim = #{eig(B) < eps}. Ratio to log(6/nu)."""
    best = []
    for L in range(4, Lmax + 1, 4):
        r = 0.0
        for eps in np.geomspace(1e-9, 0.49, 120):
            ev = np.linalg.eigvalsh(arc_gram(range(L), 0.0, eps))
            cnt = int(np.sum(ev < eps))
            nu = 2.0 ** (-L) * 2 * eps
            r = max(r, cnt / np.log(6 / nu))
        best.append((L, r))
    return best


def random_sign_dependent_arcs(L=8, trials=300):
    """E = union_s {xi_S = s} x I_s with random arcs on a random subset of sign patterns.
    Returns the max over trials of dim(spectral subspace [0,nu/2)) / log(6/nu)."""
    pats = np.array(list(itertools.product([-1, 1], repeat=L)), dtype=float)
    best = (0.0, None)
    for _ in range(trials):
        k = rng.integers(1, len(pats) + 1)
        idx = rng.choice(len(pats), size=k, replace=False)
        T1 = np.zeros((L, L), dtype=complex)
        meas = 0.0
        for i in idx:
            half = rng.uniform(0.001, 0.5)
            c = rng.uniform(0, 1)
            s = pats[i]
            T1 += np.outer(s, s) * arc_gram(range(L), c, half)
            meas += 2 * half
        T1 /= len(pats)
        nu = meas / len(pats)
        cnt = int(np.sum(np.linalg.eigvalsh(T1) < nu / 2))
        r = cnt / np.log(6 / nu)
        if r > best[0]:
            best = (r, (k, cnt, nu))
    return best


def mc_lower_tail(dims=(4, 8, 16, 32, 64), N=256, samples=4000):
    """Monte Carlo of mu{K < 3d/4}, K = sum_j |g_j|^2, for (i) the pair-difference basis
    (g_j = (phi_{2j}-phi_{2j+1})/sqrt2) and (ii) a random orthonormal d-frame in span{phi_0..phi_{N-1}}."""
    out = []
    for d in dims:
        # (i) pair differences: K = d - cos(2 pi t) * sum_j eta_j, eta_j iid Rademacher
        eta = rng.choice([-1.0, 1.0], size=(samples, d)).sum(axis=1)
        t = rng.uniform(0, 1, size=samples)
        Kp = d - np.cos(2 * np.pi * t) * eta
        p_pair = np.mean(Kp < 0.75 * d)
        # (ii) random frame
        Z = rng.standard_normal((N, d)) + 1j * rng.standard_normal((N, d))
        Qf, _ = np.linalg.qr(Z)  # columns orthonormal; g_j = sum_k Qf[k,j] phi_k
        xi = rng.choice([-1.0, 1.0], size=(samples, N))
        t = rng.uniform(0, 1, size=samples)
        ph = np.exp(2j * np.pi * np.outer(t, np.arange(N)))
        vals = (xi * ph) @ Qf
        Kr = np.sum(np.abs(vals) ** 2, axis=1)
        p_rand = np.mean(Kr < 0.75 * d)
        out.append((d, p_pair, p_rand))
    return out


if __name__ == "__main__":
    print("R2, pair-difference example (exact T_E on span phi_0..phi_{2d-1}):")
    for d in (2, 3, 4, 5, 6):
        nu, cnt, rmin = example_pairs(d)
        print(f"  d={d}: nu={nu:.3e} (= 2^-d/2: {2.0**-d/2:.3e}), dim[0,nu/2)={cnt}, "
              f"min eig/nu={rmin:.4f} (1-2/pi={1-2/np.pi:.4f}), log2(1/nu)={np.log2(1/nu):.2f}")
    print("R2, fixed-signs + polynomial example:")
    for L in (10, 20, 40, 80, 160):
        cnt, lognu, top = example_poly(L)
        print(f"  L={L}: dim[0,nu/2)={cnt} (>= L-1={L-1}), ln(1/nu)={lognu:.1f}, "
              f"dim/ln(1/nu)={cnt/lognu:.3f}, max_V int_E|g|^2/(nu|g|^2)={top:.2e}")
    print("R1 sanity, product family max_eps dim/log(6/nu) (1/ln2 = %.4f):" % (1 / np.log(2)))
    for L, r in scan_product_family():
        print(f"  L={L}: {r:.4f}")
    print("R1 sanity, random sign-dependent arcs (L=8): best ratio, (k patterns, dim, nu):",
          random_sign_dependent_arcs())
    print("R1 lower tail Monte Carlo mu{K<3d/4}: (d, pair-difference basis, random frame)")
    for row in mc_lower_tail():
        print("  ", row)
