"""max over spatial centres v of T_{a,b}(R, v) = int_{D_{a,b}} |sum_k 1_R(k) w_{a,b}(k - v) e(k.t)| dt   (evidence only).

Tests the hypothesis "at every dyadic scale pair some window centre sees corner-like structure" (constructor_B.md section 6) on
the square and on the dithered halos of dirty.py. Periodized windows on a P x P grid, P = 4 * side; the DFT of the periodized
window is exactly the sampled triangle 8L(1 - 8L||m/P||)_+ (Poisson summation). t is sampled on the P-grid (<= 8 points per
half-shell and coordinate), so a single forward FFT of 1_R serves all t.
Usage: python3 maxcentre.py kind N
"""
import sys
import numpy as np
from dirty import build


def tri(P, L):
    m = np.minimum(np.arange(P), P - np.arange(P)) / P
    return 8 * L * np.clip(1 - 8 * L * m, 0, None)


def shell_samples(P, a, n=8):
    lo, hi = P / 2 ** (a + 1), P / 2 ** a                       # j/P in [2^{-a-1}, 2^{-a})
    js = np.unique(np.floor(np.linspace(lo, hi, n, endpoint=False) + (hi - lo) / (2 * n)).astype(int))
    js = js[(js >= np.ceil(lo)) & (js < hi)]
    both = np.concatenate([js, P - js])
    return both, (2 * (hi - lo) / P) / len(both)                # samples, measure per sample


def run(kind, N):
    R, off = build(N, kind)
    side = R.shape[0]
    P = 4 * side
    A = np.zeros((P, P)); A[:side, :side] = R
    F0 = np.fft.fft2(A)
    amax = int(np.log2(N)) - 1
    out = {}
    for a in range(1, amax + 1):
        W1 = tri(P, 2 ** a); j1s, m1 = shell_samples(P, a)
        for b in range(1, amax + 1):
            W2 = tri(P, 2 ** b); j2s, m2 = shell_samples(P, b)
            W = np.outer(W1, W2)
            acc = np.zeros((side, side))
            for j1 in j1s:
                for j2 in j2s:
                    X = np.roll(np.roll(F0, j1, axis=0), j2, axis=1)       # X[m] = F0[m - j]
                    G = np.fft.ifft2(X * W)[:side, :side]
                    acc += np.abs(G)
            acc *= m1 * m2
            i = np.unravel_index(np.argmax(acc), acc.shape)
            out[(a, b)] = (acc.max(), (i[0] - off, i[1] - off), acc[off, off])
    return out


if __name__ == "__main__":
    kind, N = sys.argv[1], int(sys.argv[2])
    out = run(kind, N)
    amax = int(np.log2(N)) - 1
    tot = sum(v[0] for v in out.values())
    print(f"{kind} N={N}: (1/4) sum_(a,b) max_v T = {tot / 4:.3f}")
    print("rows a, cols b: max_v T_{a,b}  [T at corner v=(0,0)]  argmax v")
    for a in range(1, amax + 1):
        print("  " + " | ".join(f"{out[(a, b)][0]:.3f} [{out[(a, b)][2]:.3f}] {out[(a, b)][1]}" for b in range(1, amax + 1)))
