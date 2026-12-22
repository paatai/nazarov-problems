# Curated by Paata Ivanisvili
# Second check of optional addition 4 (a single weight, no rearrangement), exact integer arithmetic.
# The weight has 2^D pieces with integer values, T is a set of pieces. ALL configurations whose positions (p,q) on the
# pieces lie in (1/N)Z^2 and in the box [-L,L+1]^2 are enumerated: a node of height h has its positions in
# (1/(N 2^h))Z^2, so no midpoint is lost. The cost on a piece is w*g with g = |q-p| if the piece is not in T or P is in R,
# and in S: g = p+q (one-sided), g = p+q-2pq (two-sided); g is the smallest cost for a constant weight.
# At a node K with P_K in R one may also stop, with the cost m_K|q-p| (the configurations of the proof).
# Output: (A) mean of psi prescribed: number of values of <psi> for which multipliers in [-1,1] are strictly better than signs;
#         (B) both means prescribed (positive control): number of weights for which this happens at some start in S.
# usage: python3 single_weight_enumeration.py SIDES D N L TRIALS SEED      (SIDES = 1 or 2)
import sys, numpy as np
sides, D, N, L, trials, seed = map(int, sys.argv[1:7])
rng = np.random.default_rng(seed)
BIG = np.int64(1) << 60
M0 = (2 * L + 1) * N + 1

def leaf(w, inT):
    c = np.arange(M0, dtype=np.int64) - L * N           # coordinate times N
    p, q = np.meshgrid(c, c, indexing='ij')
    g = N * np.abs(q - p)                                # cost times N^2
    if inT:
        if sides == 1:
            S = (p > 0) & (q > 0); val = N * (p + q)
        else:
            S = (p > 0) & (p < N) & (q > 0) & (q < N); val = N * (p + q) - 2 * p * q
        g = np.where(S, val, g)
    return w * g

def combine(a, b, mult):
    m = a.shape[0]; out = np.full((2 * m - 1, 2 * m - 1), BIG, dtype=np.int64)
    for i in range(-(m - 1), m):                         # p_+ - p_- = i, q_+ - q_- = j
        js = range(-(m - 1), m)
        for j in js:
            if (i * j > 0) if mult else (i * j != 0): continue
            ia0, ia1 = max(0, i), min(m, m + i); ja0, ja1 = max(0, j), min(m, m + j)
            A = a[ia0:ia1, ja0:ja1]; B = b[ia0 - i:ia1 - i, ja0 - j:ja1 - j]
            s = slice(2 * ia0 - i, 2 * (ia1 - 1) - i + 1, 2); t = slice(2 * ja0 - j, 2 * (ja1 - 1) - j + 1, 2)
            np.minimum(out[s, t], A + B, out=out[s, t])
    return out

def node(h, k, W, T, mult):
    if h == 0: return leaf(W[k], T[k])
    out = combine(node(h - 1, 2 * k, W, T, mult), node(h - 1, 2 * k + 1, W, T, mult), mult)
    # a strategy may also stop at this node if P is in R: cost m_K |q-p|, m_K the smallest value of the weight on the node
    m = out.shape[0]; u = N * 2 ** h; c = np.arange(m, dtype=np.int64) - L * u
    p, q = np.meshgrid(c, c, indexing='ij')
    R = ((p <= 0) | (q <= 0)) if sides == 1 else ((p <= 0) | (q <= 0) | (p >= u) | (q >= u))
    stop = min(W[k * 2 ** h:(k + 1) * 2 ** h]) * N * np.abs(q - p)
    return np.where(R, np.minimum(out, stop), out)

nA = dA = dB = 0
for t in range(trials):
    n = 2 ** D
    W = [int(x) for x in rng.integers(1, 10, n)]; T = [bool(x) for x in rng.random(n) < rng.choice([0.4, 0.6, 0.9])]
    if not any(T): T[int(rng.integers(n))] = True
    s_, m_ = node(D, 0, W, T, False), node(D, 0, W, T, True)
    size = s_.shape[0]; unit = N * 2 ** D; off = L * unit   # coordinate = (index-off)/unit
    fl_s, fl_m = np.fliplr(s_), np.fliplr(m_)
    hi = (2 * unit if sides == 2 else 2 * unit)
    for r in range(1, hi):                                   # p+q = r/unit, 0 < p+q < 2
        d = size - 1 - (r + 2 * off)
        x, y = fl_s.diagonal(d).min(), fl_m.diagonal(d).min()
        nA += 1
        if y < x: dA += 1; print('DIFFERENCE', W, T, r, unit, x, y)
    lo, up = off + 1, (off + unit if sides == 2 else size)
    if (m_[lo:up, lo:up] < s_[lo:up, lo:up]).any(): dB += 1
print(f'sides={sides} D={D} N={N} box=[{-L},{L+1}]^2 weights={trials} seed={seed}: (A) <psi> prescribed: {dA} differences in {nA} cases; '
      f'(B) both means prescribed: {dB} of {trials} weights with a difference')
