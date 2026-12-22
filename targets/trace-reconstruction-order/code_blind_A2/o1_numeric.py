# Curated by Paata Ivanisvili
"""Numerical illustration of Theorem O1 (evidence only).
(1) for all sigma of length L <= 6 with sigma_0 != 0: N * max(max|g_1|, max|g_2|) over all h, and over the window
    J_N = {h : sqrt(N)/2 <= 2h - N - 1 <= sqrt(N)} used in the proof;
(2) the 'moreover' part for Thue-Morse words (s = 1, 2, 3, 4 vanishing moments): N^{(s+1)/2} max|g_1|;
(3) sup |Delta b_N| * N and sup |Delta^2 b_N| * N^{3/2}."""
import itertools, math
import numpy as np
from scipy.stats import binom

def pmf(N):
    return binom.pmf(np.arange(N + 1), N, 0.5)

def g_all(b, sig):
    s = np.array(sig, float); chi = np.abs(s); L = len(s); N = len(b) - 1
    H = np.arange(-L, N + 2 * L)                               # range of h that covers all supports
    def conv(f):                                               # G(h) = sum_z f(z) b(h - z), z from -L..L-1 stored in f
        out = np.zeros(len(H))
        for idx, z in enumerate(range(-L, L)):
            if f[idx]:
                k = H - z; ok = (k >= 0) & (k <= N)
                out[ok] += f[idx] * b[k[ok]]
        return out
    ext = lambda a: np.concatenate([np.zeros(L), a, np.zeros(L)])
    S, X = ext(s), ext(chi)                                    # index z + L
    at = lambda a, z: a[z + L] if -L <= z < 2 * L else 0.0
    g1 = conv([at(S, z) for z in range(-L, L)])
    g2 = {D: conv([at(S, z) * at(X, z + D) + at(X, z) * at(S, z + D) for z in range(-L, L)]) for D in range(1, L)}
    return H, g1, g2

print("(1) N * max(|g_1|, |g_2|) minimized over sigma (L <= 6, sigma_0 != 0)")
for N in (400, 1600, 6400):
    b = pmf(N); worst = (9, None); worstJ = (9, None)
    for L in range(1, 7):
        for sig in itertools.product((-1, 0, 1), repeat=L):
            if sig[0] != 1:
                continue
            H, g1, g2 = g_all(b, sig)
            J = (2 * H - N - 1 >= math.sqrt(N) / 2) & (2 * H - N - 1 <= math.sqrt(N))
            tot = max([np.abs(g1).max()] + [np.abs(x).max() for x in g2.values()])
            loc = max([np.abs(g1)[J].min()] + [np.abs(x)[J].min() for x in g2.values()])
            if N * tot < worst[0]: worst = (N * tot, sig)
            if N * loc < worstJ[0]: worstJ = (N * loc, sig)
    print(f"  N={N}: global min {worst[0]:.3f} at {worst[1]};  min over sigma of max_D min_(h in J_N) N|g| = {worstJ[0]:.3f} at {worstJ[1]}", flush=True)

print("(2) 'moreover': N^{(s+1)/2} max|g_1| for Thue-Morse words of length 2^s (s vanishing moments)")
tm = [1]
for s in range(1, 5):
    tm = tm + [-x for x in tm]
    assert all(sum(x * z ** i for z, x in enumerate(tm)) == 0 for i in range(s))
    row = []
    for N in (100, 1000, 10000, 100000):
        H, g1, _ = g_all(pmf(N), tm) if len(tm) < 9 else (None, np.convolve(pmf(N), tm), None)
        row.append(N ** ((s + 1) / 2) * np.abs(g1).max())
    print(f"  s={s} L={len(tm)}: " + "  ".join(f"{x:.3f}" for x in row), flush=True)

print("(3) N sup|Delta b_N| and N^{3/2} sup|Delta^2 b_N| (bounds in the proof: 2/pi * ... and 3.2)")
for N in (10, 100, 1000, 10000):
    b = np.concatenate([[0], pmf(N), [0]])
    print(f"  N={N}: {N * np.abs(np.diff(b)).max():.4f}  {N ** 1.5 * np.abs(np.diff(b, 2)).max():.4f}")
