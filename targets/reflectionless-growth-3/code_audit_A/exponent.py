# Curated by Paata Ivanisvili
"""[A2], Theorem 1 for equal weights on a half-line (evidence only): doubling exponent log2(p_(2j)/p_j) in the harmonic equilibrium of n+1 unit
weights; the limit n->infinity, then j->infinity, should be 1/(1+beta/2)."""
import warnings; warnings.filterwarnings("ignore")
import numpy as np
from gaps import solve
for b in (.5, .85):
    print("beta=%.2f expected %.4f" % (b, 1/(1+b/2)))
    g0 = None
    for n in (100, 300, 900):
        g, r = solve(np.ones(n+1), b, tol=1e-8, g0=g0); p = np.r_[0, np.cumsum(g)]
        print("  n=%4d  j=5,10,20,40: %s  residual %.0e" % (n, " ".join("%.4f" % np.log2(p[2*j]/p[j]) for j in (5, 10, 20, 40)), r), flush=True)
