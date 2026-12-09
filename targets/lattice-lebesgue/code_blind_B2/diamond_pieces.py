"""Dyadic pieces Pi_{a,b}(1_R; v, theta) of the diamond R = {|k1-c|+|k2-c| <= N-1},
c = (N-1)/2, computed on an M x M frequency grid (evidence only).

Pi_{a,b}(f; v, theta) = int_{theta + D_{a,b}} | sum_k f(k) w_{a,b}(k-v) e(k.t) | dt.

For each pair (a,b) and each centre v in a sample set V, the whole function
theta -> Pi(theta) on the grid is obtained by one FFT correlation of |F| with 1_D.
Reported per pair:
  P0      = max_v Pi(theta=0)
  Pmax    = max_{v, theta} Pi                       (shows that (ii) is essential)
  Pout(c) = max_{v, theta not in Z_{a,b}(c)} Pi      (Z = exceptional set of the proof)
  viol    = max (Pi - [model bound + sqrt(delta)])  (checks the key inequality, a != b)

Run: nice -n 10 timeout 600 python3 diamond_pieces.py N M
"""
import sys
import time
import numpy as np
import scipy.fft as sfft

W = 2  # fft workers


def bhat(x):
    y = np.pi * np.asarray(x, dtype=float) / 8
    out = np.ones_like(y)
    nz = y != 0
    out[nz] = (np.sin(y[nz]) / y[nz]) ** 2
    return out


def ann_mask(M, a):
    """grid indices j (mod M) with 2^{-a-1} <= ||j/M|| < 2^{-a}"""
    j = np.arange(M)
    d = np.minimum(j, M - j) / M
    return (d >= 2.0 ** (-a - 1)) & (d < 2.0 ** (-a))


def dist_to_annulus(M, b):
    """for theta2 = j/M: dist(theta2 + S_b, Z) = dist(||theta2||, [2^{-b-1}, 2^{-b}])"""
    j = np.arange(M)
    d = np.minimum(j, M - j) / M
    return np.maximum(0, np.maximum(2.0 ** (-b - 1) - d, d - 2.0 ** (-b)))


def hits_origin(M, a):
    """theta1 = j/M: theta1 + S_a meets [-2^{-a-3}, 2^{-a-3}]  <=>  ||theta1|| in [3/8, 9/8] 2^{-a}"""
    j = np.arange(M)
    d = np.minimum(j, M - j) / M
    return (d >= 3 / 8 * 2.0 ** (-a) - 1e-12) & (d <= 9 / 8 * 2.0 ** (-a) + 1e-12)


def main(N, M, pairs=None):
    c = (N - 1) / 2
    k0 = -N // 2 - 1
    n = 2 * N + 4
    ks = np.arange(k0, k0 + n)
    K1, K2 = np.meshgrid(ks, ks, indexing="ij")
    R = (np.abs(K1 - c) + np.abs(K2 - c) <= N - 1)
    assert R[0, :].sum() == 0 and R[-1, :].sum() == 0 and R[:, 0].sum() == 0 and R[:, -1].sum() == 0
    idx = ks % M
    amax = int(np.floor(np.log2(N)))
    lo = int(round(c - (N - 1)))
    V = {
        "centre": (int(round(c)), int(round(c))),
        "edge(0,0)": (0, 0),
        "edge_mid_UL": (int(round(c - (N - 1) / 2)), int(round(c + (N - 1) / 2))),
        "left_vertex": (lo, int(round(c))),
        "bottom_vertex": (int(round(c)), lo),
        "near_edge_in": (int(round(c - (N - 1) / 2)) + 3, int(round(c - (N - 1) / 2)) + 3),
        "outside": (lo - 6, int(round(c))),
    }
    print(f"N={N} M={M} c={c} |R|={R.sum()} centres={V}")
    t0 = time.time()
    rows = []
    if pairs is None:
        pairs = [(a, b) for a in range(3, amax + 1) for b in range(3, amax + 1)]
    for a, b in pairs:
        if True:
            L1, L2 = 2.0**a, 2.0**b
            dmin = np.inf
            Sa, Sb = ann_mask(M, a), ann_mask(M, b)
            D = np.outer(Sa, Sb).astype(float)
            Dhat_c = np.conj(sfft.fft2(D, workers=W))
            if a < b:
                Z = np.outer(hits_origin(M, a), np.ones(M, bool))
                dd = dist_to_annulus(M, b)
                Zc = {cc: Z & (dd <= 2.0 ** (1 - b) / cc)[None, :] for cc in (0.02, 0.05)}
            elif a > b:
                Z = np.outer(np.ones(M, bool), hits_origin(M, b))
                dd = dist_to_annulus(M, a)
                Zc = {cc: Z & (dd <= 2.0 ** (1 - a) / cc)[:, None] for cc in (0.02, 0.05)}
            else:
                Zc = {cc: np.ones((M, M), bool) for cc in (0.02, 0.05)}
            P0 = Pmax = 0.0
            Pout = {0.02: 0.0, 0.05: 0.0}
            viol = -np.inf
            argmax = None
            for name, (v1, v2) in V.items():
                w = np.outer(bhat((ks - v1) / L1), bhat((ks - v2) / L2))
                f = R * w
                A = np.zeros((M, M), complex)
                A[np.ix_(idx, idx)] = f
                F = sfft.ifft2(A, workers=W) * (M * M)
                aF = np.abs(F)
                Pi = np.real(sfft.ifft2(sfft.fft2(aF, workers=W) * Dhat_c, workers=W)) / (M * M)
                P0 = max(P0, Pi[0, 0])
                if Pi.max() > Pmax:
                    Pmax = Pi.max()
                    j = np.unravel_index(np.argmax(Pi), Pi.shape)
                    argmax = (name, j[0] / M, j[1] / M)
                for cc in Pout:
                    out = Pi[~Zc[cc]]
                    if out.size:
                        Pout[cc] = max(Pout[cc], out.max())
                if a != b:
                    # model bound: columns (a<b) or rows (a>b) frozen at the centre
                    if a < b:
                        Lx, Ly, vx, vy, sx, sy, colR = L1, L2, v1, v2, a, b, R
                    else:
                        Lx, Ly, vx, vy, sx, sy, colR = L2, L1, v2, v1, b, a, R.T
                    jx = vx - k0
                    B = colR[jx, :] if 0 <= jx < n else np.zeros(n, bool)
                    tgrid = np.arange(M) / M
                    du = np.minimum(tgrid, 1 - tgrid)
                    rho = Lx * 8 * np.clip(1 - 8 * Lx * du, 0, None)
                    rint = np.real(sfft.ifft(sfft.fft(rho) * np.conj(sfft.fft(ann_mask(M, sx).astype(float))))) / M
                    gB = np.zeros(M, complex)
                    gB[idx] = B * bhat((ks - vy) / Ly)
                    G = np.abs(sfft.ifft(gB) * M)
                    gint = np.real(sfft.ifft(sfft.fft(G) * np.conj(sfft.fft(ann_mask(M, sy).astype(float))))) / M
                    model = np.outer(rint, gint) if a < b else np.outer(gint, rint)
                    # delta over a wide strip of columns (tails beyond are < 1e-9)
                    kk = np.arange(vx - 60 * int(Lx), vx + 60 * int(Lx) + 1)
                    wx = bhat((kk - vx) / Lx) ** 2
                    wy = bhat((ks - vy) / Ly) ** 2
                    tot = 0.0
                    for kx, wxx in zip(kk, wx):
                        jj = kx - k0
                        col = colR[jj, :] if 0 <= jj < n else np.zeros(n, bool)
                        tot += wxx * np.sum(wy[col ^ B])
                    # part of Z x B outside the stored k2-range is empty (B inside range)
                    delta = tot / (L1 * L2)
                    dmin = min(dmin, delta)
                    viol = max(viol, np.max(Pi - model - np.sqrt(delta)))
            rows.append((a, b, P0, Pmax, Pout[0.02], Pout[0.05], viol, argmax))
            print(f"a={a} b={b}  P0={P0:.4f}  Pmax={Pmax:.4f} at {argmax}  "
                  f"Pout(0.02)={Pout[0.02]:.4f}  Pout(0.05)={Pout[0.05]:.4f}  "
                  f"viol={viol:+.2e}  min_v delta={dmin:.3e} (bound 28L1/L2={28*min(L1,L2)/max(L1,L2):.3f})"
                  f"   [{time.time()-t0:.0f}s]", flush=True)
    return rows


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 128
    M = int(sys.argv[2]) if len(sys.argv) > 2 else 2048
    pairs = None
    if len(sys.argv) > 3:
        pairs = [tuple(int(x) for x in p.split(",")) for p in sys.argv[3:]]
    main(N, M, pairs)
