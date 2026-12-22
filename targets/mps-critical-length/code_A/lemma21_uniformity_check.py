# Curated by Paata Ivanisvili
"""Uniformity check of Lemma 2.1 (constructor_A4.md) for random sets of the class of Theorem 16 (constructor_A5.md): theta = 0,
integer runs of random length, separated by defect blocks which are short (<= K elements) or sparse (one gap >= 1+eta among any K
consecutive gaps).  For growing |S| the script prints
  C1 = max over lambda in S and y of |E_lambda(y)| (1 + (y - lambda)^2)   (y on a grid of step 1/8 within +-60 of lambda, plus a coarse far grid),
  the operator norm of b -> sum b_lambda Psi_lambda (coefficients Psi_lambda^(n) at the missing integers n), and max ||Psi_lambda||_1-type sums.
Floating point, evidence only."""
import numpy as np
from combined_dual_check import algo_matching


def random_set(rng, n_blocks, K, eta):
    A = []; x = 1.0
    for _ in range(n_blocks):
        A += list(x + np.arange(rng.integers(1, 30)))            # integer run
        f = rng.uniform(0.02, 0.98); y = A[-1] + 1 + f            # defect block
        if rng.random() < 0.5:
            m = rng.integers(1, K + 1)
            for _ in range(m): A.append(y); y += 1 + max(0.0, rng.uniform(-0.3, 0.6)) * (rng.random() < 0.5)
        else:
            m = rng.integers(10, 60); since = 0
            for _ in range(m):
                A.append(y)
                if since >= K - 1: g = 1 + eta + rng.uniform(0, 0.5); since = 0
                else: g = 1.0 + (rng.uniform(0, 0.3) if rng.random() < 0.2 else 0.0); since += 1
                y += g
        x = np.ceil(A[-1]) + 1 + (rng.random() < 0.3)
    A = np.array(A); assert np.diff(A).min() >= 1 - 1e-12
    nonint = np.abs(A - np.round(A)) > 1e-9
    for i in range(len(A) - K):                                   # hypothesis of Theorem 16
        if nonint[i:i + K + 1].all(): assert A[i + K] - A[i] >= K + eta - 1e-9
    return A


def check(lam, rng, name):
    isR = np.abs(lam - np.round(lam)) < 1e-9; m, spare = algo_matching(lam, isR); S = np.where(~isR)[0]
    lS = lam[S]; mS = m[S]; sp = np.array([spare[j] for j in S], float)
    logc = np.log(np.abs(lS - mS)) + np.log(np.abs(lS - sp)) - np.log(np.abs(np.sin(np.pi * lS)))
    D = lS[:, None] - lS[None, :]; M = lS[:, None] - mS[None, :]
    np.fill_diagonal(D, 1.0); np.fill_diagonal(M, 1.0)
    logPhi_self = np.log(np.abs(D)).sum(1) - np.log(np.abs(M)).sum(1)
    logc -= logPhi_self
    C1 = 0.0
    for a in range(len(S)):
        y = np.concatenate([lS[a] + np.arange(-480, 481) / 8.0 + 1e-6, lS[a] + (np.array([-1, 1])[:, None] * np.geomspace(60, 5000, 200)[None, :]).ravel() + 0.37])
        num = np.log(np.abs(y[:, None] - np.delete(lS, a)[None, :])).sum(1); den = np.log(np.abs(y[:, None] - np.delete(mS, a)[None, :])).sum(1)
        E = np.exp(logc[a] + np.log(np.abs(np.sin(np.pi * y)) + 1e-300) + num - den - np.log(np.abs(y - mS[a])) - np.log(np.abs(y - sp[a])))
        C1 = max(C1, (E * (1 + (y - lS[a]) ** 2)).max())
    # coefficient matrix at the integers n in m(S) u spares (near all blocks), entries Psi_lambda^(n) via the residue formula
    ints = np.unique(np.concatenate([mS, sp])).astype(float); X = np.empty((len(ints), len(S)))
    for a in range(len(S)):
        P = np.append(mS, sp[a]); lnum = np.log(np.abs(ints[:, None] - np.delete(lS, a)[None, :])).sum(1)
        Dn = ints[:, None] - P[None, :]; hit = np.abs(Dn) < 0.5
        lden = np.where(hit, 0.0, np.log(np.abs(Dn) + hit)).sum(1); is_pole = hit.any(1)
        X[:, a] = np.where(is_pole, np.pi * np.exp(logc[a] + lnum - lden), 0.0)
    op = np.linalg.norm(X, 2); l1 = X.sum(0).max()
    print(f"{name}: N={len(lam)}, |S|={len(S)}: C1 = {C1:.2f}, operator norm = {op:.2f}, max sum_n |Psi^(n)| = {l1:.2f}", flush=True)


if __name__ == '__main__':
    rng = np.random.default_rng(6)
    for K, eta in [(3, 0.3), (6, 0.2)]:
        for nb in [5, 15, 45]:
            check(random_set(rng, nb, K, eta), rng, f"K={K}, eta={eta}, blocks={nb}")
