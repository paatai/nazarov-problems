# Curated by Paata Ivanisvili
"""[A2], Proposition 3 and Theorem 2 (evidence only).  Normalized gaps g_i/g_0, i=-3..3, for blocks of a two-sided sequence of weights in a
harmonic confinement: the block {-m..M} with M>>m ("left end near", approximates P^(m)), its mirror image, and the symmetric block.
For light weights the three must approach one limit; g_i(left)/g_i(right) must be monotone in i.  For w_j=r^|j| (not light) uniqueness is open."""
import warnings; warnings.filterwarnings("ignore")
import numpy as np
from gaps import solve
rng = np.random.default_rng(5); N = 160
R = np.exp(rng.uniform(-1.5, 1.5, 2*N+1))
W = {"random, bounded": lambda j: R[j+N], "|j|^0.7+1": lambda j: np.abs(j)**.7+1, "1 (j<0), 9 (j>=0)": lambda j: np.where(j < 0, 1., 9.),
     "1.5^|j|": lambda j: 1.5**np.abs(j), "2^|j|, 3^|j|": lambda j: np.where(j < 0, 2.**np.abs(j), 3.**np.abs(j)), "spikes 4^k at +-2^k": None}
def spikes(j):
    a = np.abs(j); p = (a > 0) & (a & (a-1) == 0); return np.where(p, 2.*a.astype(float)**2, 1.)
W["spikes 4^k at +-2^k"] = spikes
print("beta weights | blocks | max |log ratio| of the normalized gaps i=-3..3: left/right, left/symmetric, right/symmetric | g_i(left)/g_i(right), i=-3..3, normalized at 0")
for b in (.4, .8):
    for name, f in W.items():
        geo = "^|j|" in name
        for (m, M) in (((6, 40), (12, 80), (24, 120)) if not geo else ((6, 14), (10, 24), (16, 34))):
            out = []
            for (x, y) in ((m, M), (M, m), ((m+M)//2, (m+M)//2)):
                j = np.arange(-x, y+1); g, r = solve(f(j), b, tol=1e-9); G = g[x-3:x+4]; out.append(G/G[3])
            l = [np.max(np.abs(np.log(out[p]/out[q]))) for p, q in ((0, 1), (0, 2), (1, 2))]
            print("%.1f %-20s | {-%d..%d} | %.1e %.1e %.1e | %s" % (b, name, m, M, *l, " ".join("%.4f" % v for v in out[0]/out[1])), flush=True)
