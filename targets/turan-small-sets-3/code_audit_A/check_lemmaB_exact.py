"""Lemma B, exact (up to rounding): X is a finite union of intervals, the probabilities are measures of unions of intervals in s.
Checks (i) E#{k>=3 in J_s} <= 4N|F| (exact sum), (ii) P(outer hole) <= 4|N_{2 eps w}(X) cap A|/w,
(iii) if |N_{2 eps w}(X) cap A| <= w/16 then some s has no outer hole and |J_s| <= 4 + 8N xi."""
import numpy as np
rng = np.random.default_rng(7)

def merge(L):
    out = []
    for a, b in sorted((a, b) for a, b in L if b > a):
        if out and a <= out[-1][1]: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return out
meas = lambda L: sum(b - a for a, b in L)
clip = lambda L, a, b: [(max(x, a), min(y, b)) for x, y in L if min(y, b) > max(x, a)]

w1 = w2 = 0; bad = 0; tested = 0
for trial in range(4000):
    n = int(rng.integers(1, 7)); N = int(16 * n * 2 ** rng.uniform(0, 6)) + int(rng.integers(0, 3)); eps = 8 * n / N; w = 1.0
    m = int(rng.integers(1, 40)); L = 10 ** rng.uniform(-6, -1.5)
    if trial % 3 == 0:                                   # intervals close to the outer lattice points for some s
        s = rng.uniform(.75, 1); k = rng.integers(max(1, N - 8 * n - 2), N + 1, m); c = s * k / N * rng.choice([-1, 1], m)
    else: c = rng.uniform(-1.2, 1.2, m)
    X = merge([(a - L * rng.exponential(), a + L * rng.exponential()) for a in c])
    F = merge([(a, b) for a, b in clip(X, 0, 1)] + [(-b, -a) for a, b in clip(X, -1, 0)]); xi = meas(clip(X, -1, 1))
    S = {}
    mean = 0
    for k in range(1, N + 1):
        T = merge(clip([(a * N / k, b * N / k) for a, b in F], .75, 1)); S[k] = T; p = 4 * meas(T); mean += p if k >= 3 else 0
    w1 = max(w1, mean / (4 * N * meas(F) + 1e-300))
    outer = merge([z for k in range(N - 8 * n + 3, N + 1) for z in S[k]]); pout = 4 * meas(outer)
    nb = merge([(a - 2 * eps * w, b + 2 * eps * w) for a, b in X]); A = meas(clip(nb, .75, 1)) + meas(clip(nb, -1, -.75))
    if pout > 4 * A * (1 + 1e-9) + 1e-12: bad += 1
    w2 = max(w2, pout / (4 * A)) if A > 0 else w2
    if A <= 1 / 16:
        tested += 1; ends = sorted({.75, 1.0} | {x for k in S for a, b in S[k] for x in (a, b)}); mids = [(x + y) / 2 for x, y in zip(ends, ends[1:])]
        cnt = lambda s: sum(any(a < s < b for a, b in S[k]) for k in S); out = lambda s: any(a < s < b for a, b in outer)
        if not any((not out(s)) and cnt(s) <= 4 + 8 * N * xi for s in (mids if len(mids) < 3000 else rng.choice(mids, 3000))): bad += 1
print(f'(i) sum_k>=3 P(k in J_s) / (4N|F|) <= {w1:.4f}; (ii) P(outer hole) / (4|N(X) cap A|/w) <= {w2:.4f}; (iii) tested {tested} configurations with |N(X) cap A| <= w/16; violations {bad}')
