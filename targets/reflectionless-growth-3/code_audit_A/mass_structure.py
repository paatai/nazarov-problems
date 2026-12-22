# Curated by Paata Ivanisvili
"""[A3] (evidence only).
 1. Theorem 1: a_0=1, a_1=2 and S={(0.5,1.5],(2,4]} plus one interval (3m,3m+1] for each m>=2, non-atomic elsewhere.  Cells of length 1/n outside S,
    harmonic confinement of the masses in (0,L], first two points moved to 0 and 1.  Printed: X at five masses, and the left side of (4) (exact value a_0+a_1=3)
    with the part of the integral beyond L estimated by the last decade; two values of n, three of L.
 2. No merging (Lemma 1(v)): distance between the particles at the masses 1.6 and 1.9 (no atom there), and next to the atoms, for growing n.
 3. Theorem 3 for S empty: positions of equal small weights against (m/m_0)^(1/(1+beta/2)), the quantile function of t^(beta/2)dt."""
import warnings; warnings.filterwarnings("ignore")
import numpy as np
from gaps import solve
def cells(L, n):
    S = [(.5, 1.5), (2., 4.)]+[(3.*m, 3.*m+1) for m in range(2, int(L)//3+1)]
    e = [0.0]
    for s, t in S:
        if t > L: break
        k = max(1, int(np.ceil((s-e[-1])*n-1e-9))) if s > e[-1]+1e-12 else 0
        if k: e += list(e[-1]+(s-e[-1])*np.arange(1, k+1)/k)
        e.append(t)
    return np.array(e)
for b in (.4, .7):
    print("beta=%.1f   n    L | X(0.25) X(1) X(1.75) X(3) X(4.5) | X(1.9)-X(1.6), gap left of the atom (0.5,1.5], gap right of it | (4) up to L | residual" % b)
    for n in (8, 24):
        for L in (10.01, 28.01, 64.01):
            e = cells(L, n); w = np.r_[1., 2., np.diff(e)]; g, r = solve(w, b, tol=1e-9); g = g/g[0]; p = np.r_[0, np.cumsum(g)]
            X = lambda m: p[2+np.searchsorted(e, m)-1]
            i = np.searchsorted(e, 1.0)+1; q = p[2:]; I4 = np.sum(w[2:]*((q-1)**-b-q**-b))
            print("        %3d %6.1f | %.4f %.4f %.4f %.4f %.4f | %.4f %.4f %.4f | %.4f | %.0e" % (n, e[-1], *[X(m) for m in (.25, 1, 1.75, 3, 4.5)], X(1.9)-X(1.6), p[i]-p[i-1], p[i+1]-p[i], I4, r), flush=True)
print("3. S empty: X(m)/X(m0), m/m0 = 1/4, 1/2, 2 for m0 = 1/16 of the total mass; exact quantiles in brackets")
for b in (.4, .7):
    N = 640; g, r = solve(np.ones(N+1)/N, b, tol=1e-9); p = np.cumsum(g); m0 = N//16
    print("  beta=%.1f " % b, " ".join("%.4f [%.4f]" % (p[int(m0*c)-1]/p[m0-1], c**(1/(1+b/2))) for c in (.25, .5, 2)))
