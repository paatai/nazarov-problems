"""Exact dyadic constants for piecewise-constant weights on [0,1) at depth N.

v, w: arrays of length 2**N (values on the cells of generation N).
All suprema over J range over dyadic J of depth 0..N (cells included; for cells all sums are empty).
"""
import numpy as np


def averages(f, N):
    """List A[d] (d=0..N) of averages of f over the 2**d intervals of depth d."""
    return [f.reshape(2 ** d, 2 ** (N - d)).mean(axis=1) for d in range(N + 1)]


def chain(arr_by_depth, N):
    """Broadcast per-interval arrays (depth d, length 2**d) to per-cell arrays (shape (D, 2**N))."""
    out = np.empty((len(arr_by_depth), 2 ** N))
    for d, a in enumerate(arr_by_depth):
        out[d] = np.repeat(a, 2 ** (N - d))
    return out


def all_constants(v, w, p):
    v = np.asarray(v, float)
    w = np.asarray(w, float)
    N = int(np.log2(len(v)))
    assert 2 ** N == len(v)
    pp = p / (p - 1.0)
    r = p / (p - 2.0)
    V = averages(v, N)
    W = averages(w, N)
    # differences at depths 0..N-1
    a = [0.5 * (V[d + 1][0::2] - V[d + 1][1::2]) for d in range(N)]
    b = [0.5 * (W[d + 1][0::2] - W[d + 1][1::2]) for d in range(N)]
    P = [2 * a[d] / V[d] for d in range(N)]
    Qq = [2 * b[d] / W[d] for d in range(N)]
    cell = 1.0 / 2 ** N
    # per-cell chains (depth index d = 0..N-1)
    beta = chain([b[d] ** 2 * V[d] / W[d] for d in range(N)], N)  # C_LT summand
    s3 = chain([(2 * a[d]) ** 2 for d in range(N)], N)  # |Delta v|^2
    s5 = chain([np.abs(P[d] * Qq[d]) * V[d] for d in range(N)], N)  # |p q| <v>
    Vc = chain(V[:N], N)
    Phi = [V[d] ** (1 + 2 / p) * W[d] ** (2 - 2 / p) for d in range(N + 1)]
    car = [Qq[d] ** 2 * Phi[d] for d in range(N)]  # per-interval Carleson summand (times |I|)
    crs = [np.abs(P[d] * Qq[d]) * Phi[d] for d in range(N)]
    # suffix sums over depth (from d to N-1)
    def suffix_sum(c):
        return np.cumsum(c[::-1], axis=0)[::-1]

    def suffix_max(c):
        return np.maximum.accumulate(c[::-1], axis=0)[::-1]

    S = suffix_sum(beta)
    S3 = suffix_sum(s3)
    S5 = suffix_sum(s5)
    Mv = np.maximum(suffix_max(Vc), v[None, :])
    res = dict(C1=max(np.max(V[d] * W[d] ** (p - 1)) for d in range(N + 1)))
    CLT = C3 = C5 = CM = K = KX = 0.0
    for d in range(N):
        vJ = V[d] * 2.0 ** (-d)
        X = (S[d] ** r * w * cell).reshape(2 ** d, -1).sum(1)
        Y3 = (S3[d] ** (pp / 2) * w * cell).reshape(2 ** d, -1).sum(1)
        Y5 = (S5[d] ** pp * w * cell).reshape(2 ** d, -1).sum(1)
        YM = (Mv[d] ** pp * w * cell).reshape(2 ** d, -1).sum(1)
        # Carleson sums over I subset J: sum over depths d'>=d of car[d'] * |I|
        cs = np.zeros(2 ** d)
        cx = np.zeros(2 ** d)
        for dd in range(d, N):
            cs += car[dd].reshape(2 ** d, -1).sum(1) * 2.0 ** (-dd)
            cx += crs[dd].reshape(2 ** d, -1).sum(1) * 2.0 ** (-dd)
        CLT = max(CLT, np.max(X / vJ))
        C3 = max(C3, np.max(Y3 / vJ))
        C5 = max(C5, np.max(Y5 / vJ))
        CM = max(CM, np.max(YM / vJ))
        K = max(K, np.max(cs / vJ))
        KX = max(KX, np.max(cx / vJ))
    # cells: maximal function testing on a cell equals v*w/v = w... include it
    CM = max(CM, np.max(v ** pp * w / v))
    res.update(CLT=CLT, C3=C3, C5=C5, CM=CM, K=K, KX=KX, N=N, p=p)
    return res


def bounds(res):
    """Explicit constants of the reconstructed proof."""
    p = res["p"]
    pp = p / (p - 1.0)
    r = p / (p - 2.0)
    al, be = 1 + 2 / p, 2 - 2 / p
    c1 = be * (be - 1) * 2 ** (be - 3)
    c2 = 2 * al * be
    C1, C3, C5, CM = res["C1"], res["C3"], res["C5"], res["CM"]
    CM_bound = 3 ** (pp - 1) * (C1 ** (1 / (p - 1)) + (p * (p - 1)) ** pp * C3 + 4 ** (-pp) * C5)
    KX_bound = C1 ** ((p - 2) / (p * (p - 1))) * C5 ** (1 / pp) * CM ** (1 / p)
    K_bound = (4 / c1) * (C1 ** (2 / p) + (c2 / 4) * res["KX"])  # uses actual KX
    K_bound_full = (4 / c1) * (C1 ** (2 / p) + (c2 / 4) * KX_bound)
    CLT_bound = (r / 4 * res["K"]) ** r
    return dict(CM_bound=CM_bound, KX_bound=KX_bound, K_bound=K_bound, K_bound_full=K_bound_full, CLT_bound=CLT_bound)
