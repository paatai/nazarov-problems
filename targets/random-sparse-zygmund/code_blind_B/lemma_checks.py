"""Checks of two lemmas of the R3 proof (evidence only).

(1) Lattice count: for M in Z^{s x K}, #(M Z^K cap [-n,n]^s) <= (2n+1)^{rank M}.
(2) Fejer smoothing of a k-grid set B in T^K composed with x -> Dx:
    |chi_E(x) - phi(x)| <= sum_j e_j(D_j x)  pointwise, and
    ||chi_E - phi||_2 <= K * sqrt(6k / (pi^2 (L+1))).
"""
import itertools
import numpy as np

rng = np.random.default_rng(11)

# ---------- (1) lattice count ----------
worst = 0.0
for trial in range(300):
    s, K, n = int(rng.integers(2, 5)), int(rng.integers(1, 4)), int(rng.integers(3, 9))
    M = rng.integers(-3, 4, size=(s, K))
    if trial % 3 == 0 and K >= 2:          # force rank deficiency sometimes
        M[:, -1] = M[:, 0] * int(rng.integers(-2, 3))
    rk = np.linalg.matrix_rank(M)
    R = 6 * n
    grids = np.meshgrid(*([np.arange(-R, R + 1)] * K), indexing="ij")
    Ds = np.stack([g.ravel() for g in grids], axis=1)
    B = Ds @ M.T
    B = B[np.all(np.abs(B) <= n, axis=1)]
    npts = len(np.unique(B, axis=0)) if len(B) else 0
    worst = max(worst, npts / (2 * n + 1) ** rk)
print(f"(1) max over 300 trials of #points/(2n+1)^rank = {worst:.3f}  (must be <= 1)")


# ---------- (2) Fejer smoothing ----------
def arc_hat(a, b, nu):
    """hat chi_[a,b)(nu), nu integer array (nu=0 -> b-a)."""
    nu = np.asarray(nu, dtype=float)
    out = np.empty(nu.shape, dtype=complex)
    z = nu == 0
    out[z] = b - a
    nz = ~z
    out[nz] = (np.exp(-2j * np.pi * nu[nz] * a) - np.exp(-2j * np.pi * nu[nz] * b)) / (2j * np.pi * nu[nz])
    return out


def smoothed_arcs(cuts, L, t):
    """u_i(t) = sigma_L chi_{I_i}(t) for the partition of T by sorted cuts (arcs [c_i, c_{i+1}))."""
    k = len(cuts)
    nu = np.arange(-L, L + 1)
    w = 1 - np.abs(nu) / (L + 1)
    U = np.empty((k, len(t)))
    E = np.exp(2j * np.pi * np.outer(nu, t))
    for i in range(k):
        a = cuts[i]
        b = cuts[i + 1] if i + 1 < k else cuts[0] + 1.0
        U[i] = np.real((w * arc_hat(a, b, nu)) @ E)
    return U


worst_pt, worst_l2 = -1.0, 0.0
for trial in range(40):
    K = int(rng.integers(1, 4)); k = int(rng.integers(2, 6)); L = int(rng.integers(5, 60))
    D = rng.integers(1, 40, size=K) * rng.choice([-1, 1], size=K)
    cuts = [np.sort(rng.random(k)) for _ in range(K)]
    cellset = rng.random((k,) * K) < 0.5
    Mx = 2 ** 15
    x = (np.arange(Mx) + 0.5) / Mx
    chiB = np.ones(Mx, bool)
    idx, Us, ej = [], [], []
    for j in range(K):
        y = np.mod(D[j] * x, 1.0)
        ii = np.searchsorted(cuts[j], y, side="right") - 1
        ii[ii < 0] = k - 1
        idx.append(ii)
        U = smoothed_arcs(cuts[j], L, y)
        Us.append(U)
        ej.append(1.0 - U[ii, np.arange(Mx)])
    chiE = cellset[tuple(idx)].astype(float)
    phi = np.zeros(Mx)
    for c in itertools.product(range(k), repeat=K):
        if cellset[c]:
            term = np.ones(Mx)
            for j in range(K):
                term *= Us[j][c[j]]
            phi += term
    psi = chiE - phi
    bound_pt = np.sum(ej, axis=0)
    worst_pt = max(worst_pt, float(np.max(np.abs(psi) - bound_pt)))
    l2 = np.sqrt(np.mean(psi ** 2))
    worst_l2 = max(worst_l2, l2 / (K * np.sqrt(6 * k / (np.pi ** 2 * (L + 1)))))
    assert phi.min() > -1e-9 and phi.max() < 1 + 1e-9
print(f"(2) max over 40 trials of (|psi| - sum_j e_j) = {worst_pt:.2e}  (must be <= ~0)")
print(f"(2) max over 40 trials of ||psi||_2 / (K sqrt(6k/(pi^2(L+1)))) = {worst_l2:.3f}  (must be <= 1)")
