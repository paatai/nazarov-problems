r"""Random tests of the n-dimensional counting lemma (Lemma 4.1 of constructor_C.md), n = 3 (and n = 2).

Lemma 4.1: let 0 <= i < k, G a union of level-(i+1) cells (possibly empty), A = Q0 \ (G u P_{i+1} u ... u P_k).
For every box R with R n Q0 = I_1 x ... x I_n and every direction q:
    |R n A| <= D_i |(R n Q0) \ G| + lam_i * prod_{l != q} |I_l|,
strongest for q = the longest side of R n Q0.  Integrals are exact (pixel sets, multilinear prefix sums).
Boxes: log-uniform sides in [1e-3, 1.3] (aspect ratios up to 1e3), partly outside Q0.
"""
import numpy as np
from numba import njit
from swiss_nd import build, hole_mask
from ms3d import prefix3, box_mass

rng = np.random.default_rng(11)


def prefix2(A):
    S = np.zeros((A.shape[0] + 1, A.shape[1] + 1))
    S[1:, 1:] = A.astype(float).cumsum(0).cumsum(1)
    return S


@njit(cache=True)
def bil(S, x, y):
    P = S.shape[0] - 1
    x = min(max(x, 0.0), float(P))
    y = min(max(y, 0.0), float(P))
    i = min(int(np.floor(x)), P - 1)
    j = min(int(np.floor(y)), P - 1)
    fx = x - i
    fy = y - j
    return ((1 - fx) * (1 - fy) * S[i, j] + fx * (1 - fy) * S[i + 1, j]
            + (1 - fx) * fy * S[i, j + 1] + fx * fy * S[i + 1, j + 1])


def mass(S, lo, hi):
    if len(lo) == 3:
        return box_mass(S, lo[0], hi[0], lo[1], hi[1], lo[2], hi[2])
    return bil(S, hi[0], hi[1]) - bil(S, lo[0], hi[1]) - bil(S, hi[0], lo[1]) + bil(S, lo[0], lo[1])


def random_G(Sw, i):
    n, P, L, G = Sw['n'], Sw['P'], Sw['L'], Sw['G']
    Gset = np.zeros((P,) * n, dtype=bool)
    u = rng.random()
    if i == 0 or u < 0.15:
        return Gset, 'empty'
    if u < 0.6:
        c = [rng.integers(0, P // G[i]) * G[i] for _ in range(n)]
        Gset[tuple(slice(cc, cc + G[i]) for cc in c)] = True
        return Gset, 'level-i subcube'
    cs = L[i + 1]
    nc = P // cs
    mask = rng.random((nc,) * n) < 0.3
    for ax in range(n):
        mask = np.repeat(mask, cs, axis=ax)
    return mask, 'random union of level-(i+1) cells'


def run(n, m, N, groups=60, per=200):
    Sw = build(n, m, N)
    P, k = Sw['P'], Sw['k']
    holes = {j: hole_mask(n, m, Sw['G'], Sw['L'], P, j) for j in range(1, k + 1)}
    pre = prefix3 if n == 3 else prefix2
    worst, tight, cnt = -np.inf, 0.0, 0
    for _ in range(groups):
        i = int(rng.integers(0, k))
        Gset, kind = random_G(Sw, i)
        A = ~Gset
        for j in range(i + 1, k + 1):
            A = A & ~holes[j]
        SA, SQG = pre(A), pre(~Gset)
        D, lam = Sw['D'][i], Sw['lam'][i] * P          # lam in pixel units
        for t in range(per):
            if t % 2 == 0:
                w = P * np.exp(rng.uniform(np.log(1e-3), np.log(1.3), size=n))
                lo = rng.uniform(-0.2 * P, 1.2 * P - w)
                hi = lo + w
            else:   # grid-aligned boxes (edges on pixel lines), widths from 1 pixel to > P
                lo = rng.integers(-P // 5, P, size=n).astype(float)
                w = np.exp(rng.uniform(0, np.log(1.3 * P), size=n)).round()
                w = np.maximum(w, 1.0)
                hi = lo + w
            lhs = mass(SA, lo, hi)
            base = mass(SQG, lo, hi)
            I = np.maximum(0.0, np.minimum(hi, P) - np.maximum(lo, 0.0))
            if I.min() <= 0:
                continue
            sigma = np.prod(I) / I.max()
            rhs = D * base + lam * sigma
            worst = max(worst, (lhs - rhs) / P ** n)
            if lam * sigma > 0:
                tight = max(tight, (lhs - D * base) / (lam * sigma))
            cnt += 1
    return Sw, worst, tight, cnt


if __name__ == '__main__':
    for n, m, N in [(3, 2, [1, 2, 2]), (3, 2, [2, 2, 2]), (3, 3, [1, 2]), (3, 4, [1, 2]),
                    (3, 2, [1, 4, 2]), (3, 3, [1, 1, 2]), (2, 2, [2, 2, 2]), (2, 3, [2, 3])]:
        Sw, worst, tight, cnt = run(n, m, N)
        print(f"n={n} m={m} N={N} P={Sw['P']}: {cnt} boxes; max(LHS-RHS)/|Q0| = {worst:.2e}; "
              f"max (LHS - D|R\\G|)/(lam*sigma) = {tight:.3f}")
