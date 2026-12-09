"""Dyadic pieces over all frequency centres theta (Section 12 of the paper).

For a fixed pair (a,b) and spatial centre v, G_v(t) = sum_{k in R} betahat((k1-v1)/L1) betahat((k2-v2)/L2) e(k.t)
is evaluated exactly on the P x P grid (finite sum, exact window, no periodization).  The piece
Pi(theta) = int_{theta + S_a x S_b} |G_v| is a Riemann sum on the same grid, for all grid theta at once
(FFT cross-correlation with the indicator of S_a x S_b).

U = max over all theta; A = max over theta with theta + S'_a x S'_b disjoint from both axes
(i.e. ||theta_1|| not in [3/8, 9/8) 2^-a and ||theta_2|| not in [3/8, 9/8) 2^-b); Z = Pi(theta = 0).
Each maximum is also taken over the 15 centres v = v0 + (d1, d2), d1 in {-4,-2,0,2,4},
d2 in {-2^b/4, 0, 2^b/4}, around the centre v0 listed for each case below.

usage: python3 theta_check.py > theta_check.txt   (a few seconds, numpy FFT, single thread)
"""
import numpy as np

from pieces_check import betahat, build


def shell_mask(P, a):
    j = np.arange(P)
    d = np.minimum(j, P - j)
    return (d >= P / 2 ** (a + 1)) & (d < P / 2 ** a)


def prime_mask(P, a):
    j = np.arange(P)
    d = np.minimum(j, P - j)
    return (d >= 3 * P / 2 ** (a + 3)) & (d < 9 * P / 2 ** (a + 3))


def pieces_all_theta(R, o, v, a, b, P):
    L1, L2 = 2 ** a, 2 ** b
    k1 = np.arange(R.shape[0]) + o[0]
    k2 = np.arange(R.shape[1]) + o[1]
    c = R * np.outer(betahat((k1 - v[0]) / L1), betahat((k2 - v[1]) / L2))
    arr = np.zeros((P, P))
    np.add.at(arr, (np.mod(k1, P)[:, None] * np.ones_like(k2)[None, :],
                    np.ones_like(k1)[:, None] * np.mod(k2, P)[None, :]), c)
    G = np.abs(np.fft.ifft2(arr)) * P * P
    h = np.outer(shell_mask(P, a), shell_mask(P, b)).astype(float)
    corr = np.real(np.fft.ifft2(np.fft.fft2(G) * np.conj(np.fft.fft2(h)))) / (P * P)
    avoid = np.outer(~prime_mask(P, a), ~prime_mask(P, b))
    return corr.max(), corr[avoid].max(), corr[0, 0]


def run(kind, N, a, b, P, vs):
    R, o = build(kind, N)
    best = (-1, -1, -1, None, None)
    for v in vs:
        U, A, Z = pieces_all_theta(R, o, v, a, b, P)
        best = (max(best[0], U), max(best[1], A), max(best[2], Z),
                v if A >= best[1] else best[3], best[4])
    return best


if __name__ == "__main__":
    P = 1024
    cases = [("square", 64, 3, 5, (64, 32)), ("diamond", 64, 3, 5, (-10, 32)), ("octagon", 64, 3, 5, (76, 32)),
             ("square", 64, 3, 6, (64, 32)), ("diamond", 64, 3, 6, (46, 0)), ("octagon", 64, 3, 6, (-14, 32))]
    for kind, N, a, b, v0 in cases:
        vs = [(v0[0] + d1, v0[1] + d2) for d1 in range(-4, 5, 2) for d2 in (-2 ** b // 4, 0, 2 ** b // 4)]
        U, A, Z, vA, _ = run(kind, N, a, b, P, vs)
        print(f"{kind} N={N} (a,b)=({a},{b}) P={P}, centres near {v0}: U={U:.4f}  A={A:.4f} (at v={vA})  "
              f"Z(theta=0, these centres)={Z:.4f}", flush=True)
