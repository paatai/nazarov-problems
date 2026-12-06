r"""Random tests of the counting lemma (Lemma A of blind_reconstruction.md).

Lemma A: let 0 <= i < k, let G be a union of level-(i+1) cells (or empty),
A = Q0 \ (G u P_{i+1} u ... u P_k).  For every axis-parallel box R,
   |R n A| <= D_i |R n Q0 \ G| + lam_i * min side of (R n Q0)      (n = 2)
   |R n A| <= D_i |R n Q0 \ G| + lam_i                              (n = 1)
with D_i = prod_{j>i}(1-rho_j), lam_i = 2 sum_{j>i} rho_j ell_j.
Integrals are computed exactly (pixel set, bilinear prefix sums).
"""
import numpy as np
from swiss import build, periodic_holes

rng = np.random.default_rng(1)


def prefix(A):
    if A.ndim == 1:
        return np.concatenate([[0.0], np.cumsum(A, dtype=float)])
    S = np.zeros((A.shape[0] + 1, A.shape[1] + 1))
    S[1:, 1:] = np.cumsum(np.cumsum(A, axis=0, dtype=float), axis=1)
    return S


def F1(S, x):
    P = len(S) - 1
    x = min(max(x, 0.0), P)
    i0 = min(int(np.floor(x)), P - 1)
    f = x - i0
    return (1 - f) * S[i0] + f * S[i0 + 1]


def F2(S, x, y):
    P = S.shape[0] - 1
    x = min(max(x, 0.0), P)
    y = min(max(y, 0.0), P)
    i0 = min(int(np.floor(x)), P - 1)
    j0 = min(int(np.floor(y)), P - 1)
    fx, fy = x - i0, y - j0
    return ((1 - fx) * (1 - fy) * S[i0, j0] + fx * (1 - fy) * S[i0 + 1, j0]
            + (1 - fx) * fy * S[i0, j0 + 1] + fx * fy * S[i0 + 1, j0 + 1])


def box2(S, x1, x2, y1, y2):
    return F2(S, x2, y2) - F2(S, x1, y2) - F2(S, x2, y1) + F2(S, x1, y1)


def random_G(Sw, i):
    """Union of level-(i+1) cells: either a level-i subsquare or a random union."""
    n, P, L, G = Sw['n'], Sw['P'], Sw['L'], Sw['G']
    Gset = np.zeros((P,) * n, dtype=bool)
    if i == 0:
        return Gset
    if rng.random() < 0.6:
        c = [rng.integers(0, P // G[i]) * G[i] for _ in range(n)]
        sl = tuple(slice(cc, cc + G[i]) for cc in c)
        Gset[sl] = True
    else:
        cs = L[i + 1]
        nc = P // cs
        mask = rng.random((nc,) * n) < 0.3
        Gset = np.kron(mask, np.ones((cs,) * n, dtype=bool)).astype(bool)
    return Gset


def run(n, m, N, trials=4000):
    Sw = build(n, m, N)
    P, k = Sw['P'], Sw['k']
    holes = {j: periodic_holes(Sw, j) for j in range(1, k + 1)}
    worst = -np.inf
    tight = 0.0
    for t in range(trials // 50):
        i = int(rng.integers(0, k))
        Gset = random_G(Sw, i)
        A = ~Gset.copy()
        for j in range(i + 1, k + 1):
            A &= ~holes[j]
        SA = prefix(A)
        SQG = prefix(~Gset)
        D, lam = Sw['D'][i], Sw['lam'][i] * P  # lam in pixel units
        for _ in range(50):
            if n == 2:
                w = P * np.exp(rng.uniform(np.log(1e-3), np.log(1.3)))
                h = P * np.exp(rng.uniform(np.log(1e-3), np.log(1.3)))
                x1 = rng.uniform(-0.2 * P, 1.2 * P - w)
                y1 = rng.uniform(-0.2 * P, 1.2 * P - h)
                x2, y2 = x1 + w, y1 + h
                lhs = box2(SA, x1, x2, y1, y2)
                base = box2(SQG, x1, x2, y1, y2)
                wq = max(0.0, min(x2, P) - max(x1, 0.0))
                hq = max(0.0, min(y2, P) - max(y1, 0.0))
                err = lam * min(wq, hq)
            else:
                w = P * np.exp(rng.uniform(np.log(1e-4), np.log(1.3)))
                x1 = rng.uniform(-0.2 * P, 1.2 * P - w)
                x2 = x1 + w
                lhs = F1(SA, x2) - F1(SA, x1)
                base = F1(SQG, x2) - F1(SQG, x1)
                err = lam if (min(x2, P) > max(x1, 0)) else 0.0
            rhs = D * base + err
            worst = max(worst, lhs - rhs)
            if err > 0:
                tight = max(tight, (lhs - D * base) / err)
    return worst, tight


if __name__ == '__main__':
    for n, m, N in [(1, 2, [2, 2, 2, 2]), (1, 3, [3, 2, 3]), (1, 4, [2, 3, 2]),
                    (2, 2, [2, 2, 2]), (2, 3, [2, 2, 2]), (2, 2, [3, 2, 2]),
                    (2, 4, [2, 2])]:
        worst, tight = run(n, m, N)
        print(f"n={n} m={m} N={N}: max(LHS-RHS) = {worst:.3e} (pixel^n units); "
              f"max (LHS-D|R\\G|)/error-term = {tight:.3f}")
