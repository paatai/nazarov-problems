# Curated by Paata Ivanisvili
"""Role of the quartic term: mean of D/n^2 over up to nmax eigenfunctions of Pi_n V Pi_n with shift between 3% and 30% of the way from the saddle value to the maximum of the average,
V = x2^2 + 2 x3^2 + eps x1^4, for several eps and n.  For eps = 0 the operator is separable (Neumann system) and the crossings are exact:
there a larger tolerance for exact crossings is used."""
import sys, numpy as np
from main_counts import eigen
from sphere_nodal import count
ns = [int(x) for x in sys.argv[1].split(",")]; epss = [float(x) for x in sys.argv[2].split(",")]; ppw = int(sys.argv[3]); nmax = int(sys.argv[4])
for eps in epss:
    for n in ns:
        B, mu, vec = eigen(n, [(1.0, (0, 2, 0)), (2.0, (0, 0, 2)), (eps, (4, 0, 0))], 1.0, 0)
        s = 1.0 + 3 / 8 * eps
        R = 1.5 - s                      # maximum of the average (at e1) minus saddle value (at e2)
        if R <= 0: print("eps", eps, ": e2 is not a saddle below e1, skipped"); continue
        sel = np.nonzero((mu > s + 0.03 * R) & (mu < s + 0.3 * R))[0]
        if len(sel) > nmax: sel = sel[np.linspace(0, len(sel) - 1, nmax).astype(int)]
        r = [count(B, vec[j][1], ppw, ctol=(3e-4 if eps == 0 else 1e-7)) for j in sel]
        D = np.array([x[1]["resolved"] for x in r]); full = np.array([x[0] for x in r]); un = max(x[1]["unresolved_area"] for x in r)
        print(f"eps={eps:6.2f} n={n:4d}: {len(sel):2d} functions, D/n^2 mean {D.mean()/n**2:.4f} min {D.min()/n**2:.4f} max {D.max()/n**2:.4f};  D/n mean {D.mean()/n:.2f};  all labels: D/n^2 mean {full.mean()/n**2:.4f}; max fraction of the area with |f| < 1e-10 max: {un:.3f}", flush=True)
