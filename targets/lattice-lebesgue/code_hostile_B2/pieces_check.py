"""Hostile audit B2: independent computation of theta = 0 dyadic pieces
    T_{a,b}(R, v) = int_{D_{a,b}} | sum_{k in R} w_{a,b}(k - v) e(k.t) | dt
for all centres v in [-N, 2N]^2 at once.  Method (different from code_B2/mlb_pieces.py): exact window values
betahat(j/L) on a box |j| <= J (no periodization), LINEAR convolution by zero-padded FFT, and Gauss-Legendre
quadrature (n nodes on each of the two intervals of S_a and of S_b).  Evidence only.
Usage: python3 pieces_check.py kind N n pairs        e.g.  python3 pieces_check.py diamond 64 10 3:3,3:4,3:5
kinds: square, diamond, octagon (as in code_B2/mlb_pieces.py), checker (Q_N u [N,2N)x[-N,0): a corner with Delta=-2).
"""
import sys
import numpy as np
import scipy.fft as sfft


def betahat(x):
    y = np.pi * np.asarray(x, dtype=float) / 8.0
    out = np.ones_like(y)
    nz = y != 0
    out[nz] = (np.sin(y[nz]) / y[nz]) ** 2
    return out


def build(kind, N):
    k0 = -N
    ks = np.arange(k0, k0 + 3 * N + 1)
    k1, k2 = np.meshgrid(ks, ks, indexing="ij")
    if kind == "square":
        R = (k1 >= 0) & (k1 < N) & (k2 >= 0) & (k2 < N)
    elif kind == "diamond":   # |k1-c|+|k2-c| <= N-1, c=(N-1)/2, in integer arithmetic
        R = np.abs(2 * k1 - (N - 1)) + np.abs(2 * k2 - (N - 1)) <= 2 * (N - 1)
    elif kind == "octagon":   # 4(|k1-c|+|k2-c|) <= 5(N-1) and -(N-1)/4 <= k_i <= 5(N-1)/4
        R = (2 * (np.abs(2 * k1 - (N - 1)) + np.abs(2 * k2 - (N - 1))) <= 5 * (N - 1)) \
            & (4 * k1 >= -(N - 1)) & (4 * k1 <= 5 * (N - 1)) & (4 * k2 >= -(N - 1)) & (4 * k2 <= 5 * (N - 1))
    elif kind == "checker":
        R = ((k1 >= 0) & (k1 < N) & (k2 >= 0) & (k2 < N)) | ((k1 >= N) & (k1 < 2 * N) & (k2 >= -N) & (k2 < 0))
    else:
        raise ValueError(kind)
    assert np.all(R[(k1 >= 0) & (k1 < N) & (k2 >= 0) & (k2 < N)])
    # trim to the bounding box of R
    i1 = np.where(R.any(axis=1))[0]
    i2 = np.where(R.any(axis=0))[0]
    R = R[i1[0]:i1[-1] + 1, i2[0]:i2[-1] + 1]
    return R, (k0 + i1[0], k0 + i2[0])


def gl_shell(L, n):
    x, wts = np.polynomial.legendre.leggauss(n)
    lo, hi = 1.0 / (2 * L), 1.0 / L
    t = (hi - lo) / 2 * x + (hi + lo) / 2
    w = (hi - lo) / 2 * wts
    return np.concatenate([t, -t]), np.concatenate([w, w])


def pieces(kind, N, a, b, n, vrange=None):
    R, (o1, o2) = build(kind, N)
    L1, L2 = 2.0 ** a, 2.0 ** b
    if vrange is None:
        vrange = (-N, 2 * N)
    vlo, vhi = vrange
    n1, n2 = R.shape
    J1 = max(vhi - o1, o1 + n1 - 1 - vlo) + 1
    J2 = max(vhi - o2, o2 + n2 - 1 - vlo) + 1
    w = np.outer(betahat(np.arange(-J1, J1 + 1) / L1), betahat(np.arange(-J2, J2 + 1) / L2))
    s1 = n1 + 2 * J1
    s2 = n2 + 2 * J2
    f1, f2 = sfft.next_fast_len(s1), sfft.next_fast_len(s2)
    Wf = sfft.fft2(w, s=(f1, f2), workers=2)
    t1s, w1s = gl_shell(L1, n)
    t2s, w2s = gl_shell(L2, n)
    kk1 = o1 + np.arange(n1)
    kk2 = o2 + np.arange(n2)
    acc = None
    for t1, wt1 in zip(t1s, w1s):
        e1 = np.exp(2j * np.pi * kk1 * t1)
        for t2, wt2 in zip(t2s, w2s):
            X = R * np.outer(e1, np.exp(2j * np.pi * kk2 * t2))
            C = sfft.ifft2(sfft.fft2(X, s=(f1, f2), workers=2) * Wf, workers=2)
            # C[m] <-> v = o + m - J
            G = C[vlo - o1 + J1:vhi - o1 + J1 + 1, vlo - o2 + J2:vhi - o2 + J2 + 1]
            if acc is None:
                acc = np.zeros(G.shape)
            acc += wt1 * wt2 * np.abs(G)
    i = np.unravel_index(np.argmax(acc), acc.shape)
    return acc, (vlo + i[0], vlo + i[1])


if __name__ == "__main__":
    kind, N, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    pairs = [tuple(int(x) for x in p.split(":")) for p in sys.argv[4].split(",")]
    for a, b in pairs:
        acc, vmax = pieces(kind, N, a, b, n)
        line = f"{kind} N={N} (a,b)=({a},{b}) GL n={n}: max_v T = {acc.max():.4f} at v=({int(vmax[0])},{int(vmax[1])})"
        if kind == "checker":
            vv = (N - (-N), 0 - (-N))
            line += f"; at the checkerboard corner v=({N},0): T = {acc[vv]:.4f}; at the corner v=(0,{N - 1}) of Q_N: T = {acc[N, 2 * N - 1]:.4f}"
        print(line, flush=True)
