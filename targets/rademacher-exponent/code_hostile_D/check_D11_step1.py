"""Hostile audit D: Theorem D11, Step 1 (the new ingredient), exact finite-model check.

Model: signs xi_0..xi_{N-1} (all 2^N patterns, exact), frequencies 0..N-1, T split into R equal cells;
on cell r the theta-section E^theta = E_r is an arbitrary event measurable w.r.t. sigma(xi_j : j in J_r),
with J_r a random set of size <= s (DIFFERENT for different cells), so the sections vary with theta.
Claim checked (Step 1): int_E |f|^2 >= nu * ||r||^2, r = f minus its s largest coefficients,
both cell by cell (int_{cell} int_{E_r} |f|^2 >= P(E_r) m(cell) ||r||^2) and in total, for random f and
for the bottom eigenvector of T_E (the worst f).  Exact up to double rounding.
"""
import itertools
import numpy as np

rng = np.random.default_rng(31337)


def run(N, s, R, trials):
    pats = np.array(list(itertools.product([1.0, -1.0], repeat=N)))  # 2^N x N
    P = 1.0 / len(pats)
    k = np.arange(N)
    worst_cell, worst_tot, worst_eig = np.inf, np.inf, np.inf
    for _ in range(trials):
        cells = []
        for r in range(R):
            size = rng.integers(0, s + 1)
            J = rng.choice(N, size=size, replace=False)
            # random event depending on xi_J: random subset of the 2^|J| patterns of xi_J
            keys = [tuple(row) for row in pats[:, J]] if size > 0 else [()] * len(pats)
            uniq = sorted(set(keys))
            chosen = {u for u in uniq if rng.random() < rng.choice([0.2, 0.5, 0.8])}
            ind = np.array([kk in chosen for kk in keys])
            cells.append(ind)
        nu = sum(ind.mean() for ind in cells) / R
        if nu == 0:
            continue
        # T_E matrix: <T_E phi_l, phi_k> = sum_r Bcell_r(l-k) * E[xi_l xi_k 1_{E_r}]
        T = np.zeros((N, N), complex)
        th0 = np.arange(R) / R
        for r, ind in enumerate(cells):
            d = k[:, None] - k[None, :]  # (l-k) with rows l?  use H[k,l] = int e((l-k)theta) E[xi_k xi_l 1]
            dd = k[None, :] - k[:, None]
            with np.errstate(invalid="ignore", divide="ignore"):
                B = np.where(dd == 0, 1.0 / R,
                             (np.exp(2j * np.pi * dd * (th0[r] + 1.0 / R)) - np.exp(2j * np.pi * dd * th0[r]))
                             / (2j * np.pi * np.where(dd == 0, 1, dd)))
            Mxi = (pats[ind].T @ pats[ind]) * P  # E[xi_k xi_l 1_{E_r}]
            T += B * Mxi
        T = 0.5 * (T + T.conj().T)
        # quadratic form a^* T a with a_k coefficient of phi_k:  int_E |f|^2 = sum_{k,l} a_k conj(a_l) <phi_k 1_E, phi_l>
        # <phi_k 1_E, phi_l> = int_E xi_k xi_l e((k-l)theta) = conj(B[k,l]) * Mxi ... use T^T convention
        def energy(a):
            return float(np.real(np.conj(a) @ (T.T @ a)))
        def remainder(a):
            idx = np.argsort(-np.abs(a))[:s]
            r_ = a.copy(); r_[idx] = 0
            return float(np.sum(np.abs(r_) ** 2))
        fs = [rng.standard_normal(N) + 1j * rng.standard_normal(N) for _ in range(5)]
        w, V = np.linalg.eigh(T.T)
        fs.append(V[:, 0])
        for j, a in enumerate(fs):
            a = a / np.linalg.norm(a)
            e_tot, rem = energy(a), remainder(a)
            ratio = e_tot / (nu * rem) if rem > 1e-14 else np.inf
            worst_tot = min(worst_tot, ratio)
            if j == len(fs) - 1:
                worst_eig = min(worst_eig, ratio)
            # cell by cell: int_{cell r} int_{E_r} |f|^2 exactly (closed form per cell)
            for r, ind in enumerate(cells):
                if ind.sum() == 0:
                    continue
                dd = k[None, :] - k[:, None]
                with np.errstate(invalid="ignore", divide="ignore"):
                    B = np.where(dd == 0, 1.0 / R,
                                 (np.exp(2j * np.pi * dd * (th0[r] + 1.0 / R)) - np.exp(2j * np.pi * dd * th0[r]))
                                 / (2j * np.pi * np.where(dd == 0, 1, dd)))
                Mxi = (pats[ind].T @ pats[ind]) * P
                Tr = 0.5 * ((B * Mxi) + (B * Mxi).conj().T)
                ecell = float(np.real(np.conj(a) @ (Tr.T @ a)))
                bound = ind.mean() * (1.0 / R) * rem
                if bound > 1e-15:
                    worst_cell = min(worst_cell, ecell / bound)
    return worst_cell, worst_tot, worst_eig


print("Theorem D11 Step 1: min over trials of [int_E|f|^2 / (nu ||r||^2)] (must be >= 1)")
for N, s, R, trials in [(6, 1, 16, 60), (8, 2, 32, 40), (10, 3, 24, 15), (10, 1, 64, 10)]:
    wc, wt, we = run(N, s, R, trials)
    print(f"N={N:2d} s={s} R={R:3d} trials={trials:3d}: cellwise min ratio={wc:.4f}  total min ratio={wt:.4f}"
          f"  (bottom eigenvector of T_E: {we:.4f})")
