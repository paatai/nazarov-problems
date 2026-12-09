"""Evidence for constructor_B2.md, section 7; no proof depends on it.

For each dyadic pair (a, b), 3 <= a, b <= amax = log2(N) - 1, computes
    M_{a,b}(R) = max_v  T_{a,b}(R, v),    T_{a,b}(R, v) = int_{D_{a,b}} |sum_k 1_R(k) w_{a,b}(k - v) e(k.t)| dt    (theta = 0),
by the method of code_B/maxcentre.py: periodized windows on a P x P grid (P = 4 * side), whose DFT is exactly the sampled triangle
8L(1 - 8L||m/P||)_+; one inverse FFT per sample point t gives T for all centres v at once; the box integral is a Riemann sum over
n x n sample points per quarter of D_{a,b} (n per half-shell and coordinate).
Kinds (all with Q_N inside, inside [-N/2, 3N/2)^2):
  square  : Q_N = {0..N-1}^2
  diamond : |k1 - c| + |k2 - c| <= N - 1, c = (N - 1)/2           (convex, no horizontal or vertical edge; Theorem 1)
  octagon : Q_N with its four corners extended by 45-degree edges: |k1 - c| + |k2 - c| <= 3(N - 1)/4 + (N - 1)/2 intersected with
            the box [-(N-1)/4, 5(N-1)/4]^2                         (axis-parallel and slanted edges; corners at 135 degrees)
  halo    : random, P(k in R) = phi(k/N), phi = chi(dist(x, [0,1]^2) / 0.45), chi smooth, chi(0) = 1, chi(1) = 0   (Theorem 2)
Usage: python3 mlb_pieces.py kinds N [n] [seed]
"""
import sys
import numpy as np
import scipy.fft as sfft


def chi(s):
    s = np.clip(s, 0.0, 1.0)
    with np.errstate(divide="ignore", over="ignore"):
        f = np.where(s < 1, np.exp(-1.0 / np.maximum(1 - s, 1e-300)), 0.0)
        g = np.where(s > 0, np.exp(-1.0 / np.maximum(s, 1e-300)), 0.0)
    return f / (f + g)


def build(N, kind, seed=1):
    side = 2 * N
    off = N // 2
    k1, k2 = np.meshgrid(np.arange(side) - off, np.arange(side) - off, indexing="ij")
    c = (N - 1) / 2.0
    if kind == "square":
        R = (k1 >= 0) & (k1 < N) & (k2 >= 0) & (k2 < N)
    elif kind == "diamond":
        R = 2 * (np.abs(k1 - c) + np.abs(k2 - c)) <= 2 * (N - 1)
    elif kind == "octagon":
        lo, hi = -(N - 1) / 4.0, 5 * (N - 1) / 4.0
        R = (4 * (np.abs(k1 - c) + np.abs(k2 - c)) <= 5 * (N - 1)) & (k1 >= lo) & (k1 <= hi) & (k2 >= lo) & (k2 <= hi)
    elif kind == "halo":
        x1, x2 = k1 / N, k2 / N
        d = np.hypot(x1 - np.clip(x1, 0, (N - 1) / N), x2 - np.clip(x2, 0, (N - 1) / N))
        phi = chi(d / 0.45)
        R = np.random.default_rng(seed).random(phi.shape) < phi
    else:
        raise ValueError(kind)
    sq = (k1 >= 0) & (k1 < N) & (k2 >= 0) & (k2 < N)
    assert np.all(R[sq]), "Q_N must be inside R"
    return R, off


def tri(P, L):
    m = np.minimum(np.arange(P), P - np.arange(P)) / P
    return 8 * L * np.clip(1 - 8 * L * m, 0, None)


def shell_samples(P, a, n):
    lo, hi = P / 2 ** (a + 1), P / 2 ** a
    js = np.unique(np.floor(np.linspace(lo, hi, n, endpoint=False) + (hi - lo) / (2 * n)).astype(int))
    js = js[(js >= np.ceil(lo)) & (js < hi)]
    both = np.concatenate([js, P - js])
    return both, (2 * (hi - lo) / P) / len(both)


def run(kind, N, n=8, seed=1):
    R, off = build(N, kind, seed)
    side = R.shape[0]
    P = 4 * side
    A = np.zeros((P, P)); A[:side, :side] = R
    F0 = sfft.fft2(A, workers=2)
    amax = int(np.log2(N)) - 1
    out = {}
    for a in range(3, amax + 1):
        W1 = tri(P, 2 ** a); j1s, m1 = shell_samples(P, a, n)
        for b in range(3, amax + 1):
            W2 = tri(P, 2 ** b); j2s, m2 = shell_samples(P, b, n)
            W = np.outer(W1, W2)
            acc = np.zeros((side, side))
            for j1 in j1s:
                for j2 in j2s:
                    X = np.roll(np.roll(F0, j1, axis=0), j2, axis=1)
                    acc += np.abs(sfft.ifft2(X * W, workers=2)[:side, :side])
            acc *= m1 * m2
            i = np.unravel_index(np.argmax(acc), acc.shape)
            out[(a, b)] = (acc.max(), (i[0] - off, i[1] - off))
    return out, int(R.sum())


if __name__ == "__main__":
    kinds = sys.argv[1].split(",")
    N = int(sys.argv[2])
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    amax = int(np.log2(N)) - 1
    for kind in kinds:
        out, size = run(kind, N, n, seed)
        print(f"{kind} N={N} |R|={size} (theta = 0, {n} samples per half-shell); rows a, cols b = 3..{amax}: max_v T_ab  (argmax v)")
        for a in range(3, amax + 1):
            print("  a=%d: " % a + " | ".join(f"{out[(a, b)][0]:.4f} ({out[(a, b)][1][0]},{out[(a, b)][1][1]})"
                                             for b in range(3, amax + 1)), flush=True)
