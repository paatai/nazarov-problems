"""Re-review check of the proof of Theorem 1.10 (count-free bound for Y).

For random Lambda' (dense and sparse), random unions F of k arcs, 2L <= W and random c:
  (8.2)  int phi|g|^2 = W^{-1} sum_b int phi|g_b|^2 + <Yc,c>,
  shift-averaging  <Yc,c> = W^{-1} sum_{u<W} X_u,
  |X_u| <= sum_{nu in Z_u} |c_nu|^2,   |<Yc,c>| <= (2L/W) ||c||^2,
where phi is the Fejer mean sigma_L chi_F (phi_hat(r) = (1-|r|/(L+1)) chi_F_hat(r), |r| <= L).
Usage: OMP_NUM_THREADS=2 python3 ynorm_identity_check.py > ynorm_identity_check.txt
"""
import numpy as np

rng = np.random.default_rng(20261207)


def chi_hat(arcs, r):
    r = np.asarray(r, dtype=float)
    out = np.zeros(r.shape, dtype=complex)
    nz = r != 0
    for a, b in arcs:
        out[~nz] += b - a
        out[nz] += (np.exp(-2j * np.pi * r[nz] * a) - np.exp(-2j * np.pi * r[nz] * b)) / (2j * np.pi * r[nz])
    return out


def random_arcs(k, m):
    cuts = np.sort(rng.uniform(0, 1, 2 * k))
    lens = np.diff(np.concatenate([cuts, [cuts[0] + 1]]))[0::2]
    scale = m / lens.sum()
    return [(cuts[2 * i], cuts[2 * i] + lens[i] * min(scale, 1.0)) for i in range(k)]


def form(nus, c, phat):
    D = nus[None, :] - nus[:, None]          # D[i, j] = nu_j - nu_i
    return np.real(np.conj(c)[:, None] * phat(D) * c[None, :]).sum(), D


worst = {"id82": 0.0, "shift": 0.0, "Xu_ratio": 0.0, "Y_ratio": 0.0}
cases = 0
for trial in range(120):
    L = int(rng.integers(1, 25))
    W = int(rng.integers(2 * L, 5 * L + 3))
    n = int(rng.integers(W, 5 * W))
    dens = (1.0, 0.4, 0.08)[trial % 3]
    nus = np.arange(1, n + 1) if dens == 1.0 else np.sort(rng.choice(np.arange(1, n + 1), max(2, int(dens * n)), replace=False))
    k = int(rng.integers(1, 60))
    arcs = random_arcs(k, float(rng.uniform(0.05, 0.95)))

    def phat(D):
        return np.where(np.abs(D) <= L, 1 - np.abs(D) / (L + 1), 0.0) * chi_hat(arcs, D)

    c = rng.normal(size=nus.size) + 1j * rng.normal(size=nus.size)
    total, D = form(nus, c, phat)
    P = phat(D)
    Yform = np.real(np.conj(c)[:, None] * (np.abs(D) / W) * P * c[None, :]).sum()
    # (8.2): windows I_b = {b, ..., b+W-1} meeting the support
    wsum = 0.0
    for b in range(nus.min() - W + 1, nus.max() + 1):
        sel = (nus >= b) & (nus <= b + W - 1)
        if sel.any():
            wsum += np.real(np.conj(c[sel])[:, None] * P[np.ix_(sel, sel)] * c[sel][None, :]).sum()
    id82 = abs(total - (wsum / W + Yform)) / max(1e-300, abs(total))
    # shift averaging
    Xs = []
    for u in range(W):
        blk = np.floor_divide(nus - u, W)
        diff = blk[:, None] != blk[None, :]
        Xu = np.real(np.conj(c)[:, None] * np.where(diff, P, 0) * c[None, :]).sum()
        res = np.mod(nus - u, W)
        inZ = (res < L) | (res >= W - L)
        bound = np.sum(np.abs(c[inZ]) ** 2)
        if bound > 0:
            worst["Xu_ratio"] = max(worst["Xu_ratio"], abs(Xu) / bound)
        elif abs(Xu) > 1e-12:
            worst["Xu_ratio"] = np.inf
        Xs.append(Xu)
    shift = abs(Yform - np.sum(Xs) / W) / max(1e-12, np.sum(np.abs(c) ** 2))
    Yratio = abs(Yform) / ((2 * L / W) * np.sum(np.abs(c) ** 2))
    worst["id82"] = max(worst["id82"], id82)
    worst["shift"] = max(worst["shift"], shift)
    worst["Y_ratio"] = max(worst["Y_ratio"], Yratio)
    cases += 1

print(f"cases = {cases} (2L <= W; densities 1, 0.4, 0.08; up to 59 arcs)")
print(f"max relative error of (8.2)                         = {worst['id82']:.2e}")
print(f"max |<Yc,c> - W^-1 sum_u X_u| / ||c||^2              = {worst['shift']:.2e}")
print(f"max |X_u| / sum_(Z_u) |c_nu|^2                       = {worst['Xu_ratio']:.4f}  (must be <= 1)")
print(f"max |<Yc,c>| / ((2L/W)||c||^2)                       = {worst['Y_ratio']:.4f}  (must be <= 1)")
