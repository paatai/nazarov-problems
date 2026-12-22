"""Hostile audit A of part 2 (N203): Theorem O1 for all sign patterns of length L <= 7, and Lemma O2.
For Y ~ Bin(N,1/2) the smallest value over all sigma != 0 of N * max(max_h |g_1|, max_{h,D>=1} |g_2|) is computed; also the value at the two
points h = N//2, N//2 + ceil(sqrt N) that are used in the proof.  Evidence only."""
import itertools, math
import numpy as np
from scipy.special import gammaln
def bin_half(N):
    y = np.arange(N+1); return np.exp(gammaln(N+1)-gammaln(y+1)-gammaln(N-y+1)-N*math.log(2))
def conv(v, phi): return np.convolve(v, phi)          # h -> sum_z v(z) phi(h-z)
for N in (400, 1600, 6400):
    phi = bin_half(N); best = (9e9, None); bestp = (9e9, None); t = math.ceil(math.sqrt(N))
    for L in range(1, 8 if N < 6400 else 7):
        for s in itertools.product((-1, 0, 1), repeat=L):
            if s[0] == 0 or s[-1] == 0 or s[0] < 0: continue      # up to translation and sign
            a = np.array(s, float); c = np.abs(a)
            M0 = []; m = 0.; mp = 0.
            for D in range(0, L):
                G = np.zeros(L)
                for z in range(L):
                    if D == 0: G[z] = a[z]
                    elif z+D < L: G[z] += c[z]*a[z+D]+a[z]*c[z+D]
                    # for z+D >= L the second factor vanishes
                g = conv(G, phi) if G.any() else np.zeros(N+1)
                m = max(m, np.abs(g).max())
                mp = max(mp, abs(g[N//2]), abs(g[N//2+t]))
            if m*N < best[0]: best = (m*N, s)
            if mp*N < bestp[0]: bestp = (mp*N, s)
    print(f'N={N}: min over sigma of N*max(|g1|,|g2|) = {best[0]:.3f} at {best[1]};  at the two points of the proof: {bestp[0]:.3f} at {bestp[1]}')
# Lemma O2: overlap of the lengths, and exact overlap of the traces for small words
import collections
def trace_law(w, p):
    law = {(): 1.0}
    for b in w:
        new = collections.defaultdict(float)
        for u, v in law.items(): new[u] += v*(1-p); new[u+(b,)] += v*p
        law = new
    return law
worst = 0.
for p in (.3, .5, .8):
    for m in (1, 2, 3):
        for w in itertools.product((0, 1), repeat=m):
            for k in range(1, 12//m):
                A, B = trace_law(w*k, p), trace_law(w*(k+1), p); ov = sum(min(v, B.get(u, 0)) for u, v in A.items())
                bd = 4*(2*k+1)*(1-p)/(m*p); worst = max(worst, ov/min(bd, 1)); assert ov <= bd+1e-12
print('Lemma O2: no violation for short words; largest overlap / min(bound,1) =', round(worst, 3))
