# Curated by Paata Ivanisvili
"""Own computation of h_{m,d} (floating point, no proof): T concave on a lattice of the m-simplex, 0 <= T <= sqrt(q_m); ascent for int T^(N+1)/int T^N (N = d-m) by linear programs (linearised functional over the convex set of discrete
concave functions) with line search.  Compared with c_d/2 from the equation of the sheet and with Eggleston's planar constant."""
import itertools, numpy as np
from scipy.optimize import linprog, brentq
from scipy.integrate import quad
from scipy.sparse import coo_matrix
def cd(d): f = lambda g: quad(lambda t: (t-g)*t**(d-2)*np.sqrt(1-t*t), (d+1)/d*g, 1)[0]-((d+1)/d*g)**d/((d-1)*d*(d+1)); return brentq(f, .2, d/(d+1)-1e-6)
q = brentq(lambda q: np.sin(2*q)*(2*q+np.sin(2*q)-np.pi/2)-1+2*np.cos(q)**4, 1., 1.4); print("Eggleston: (1/3) sin 2q = %.6f ; c_2/2 = %.6f ; c_3/2 = %.5f ; c_4/2 = %.5f ; c_5/2 = %.5f"%(np.sin(2*q)/3, cd(2)/2, cd(3)/2, cd(4)/2, cd(5)/2))
def h(m, d, n, starts=3, reach=2):
    W = np.array([w for w in itertools.product(range(n+1), repeat=m+1) if sum(w) == n]); ix = {tuple(w): i for i, w in enumerate(W)}; N = d-m; w = W/n; up = np.sqrt(np.maximum(0, (1-(w**2).sum(1))/2))
    fac = np.array([{0: 1.}.get((u == 0).sum(), None) or 1/ {1: 2, 2: 6, 3: 24}.get((u == 0).sum(), 120) for u in W]) if m > 1 else np.where((W == 0).any(1), .5, 1.)     # weights of the composite rule on the lattice (interior 1, facets 1/2, ...)
    D = {tuple(v) for v in itertools.product(range(-reach, reach+1), repeat=m+1) if sum(v) == 0 and any(v) and np.gcd.reduce(v) == 1}; D = [v for v in D if v > tuple(-x for x in v)]; r = []; c = []; s = []; k = 0
    for i, u in enumerate(W):
        for v in D:
            a, b = ix.get(tuple(u+v)), ix.get(tuple(u-np.array(v)))
            if a is not None and b is not None: r += [k]*3; c += [a, b, i]; s += [1, 1, -2]; k += 1
    A = coo_matrix((s, (r, c)), shape=(k, len(W))).tocsr(); I = lambda T, p: (fac*T**p).sum(); R = lambda T: I(T, N+1)/I(T, N); best = 0; rng = np.random.default_rng(0)
    for st in range(starts):
        T = up.copy() if st == 0 else np.minimum(up, w.min(1)*rng.uniform(1., 3.)) if st == 1 else np.minimum(up, (w @ rng.uniform(.2, 1.5, m+1)))
        for it in range(60):
            lam = R(T); g = fac*((N+1)*T**N-lam*N*T**max(N-1, 0)); sol = linprog(-g, A_ub=A, b_ub=np.zeros(k), bounds=np.c_[np.zeros(len(W)), up], method="highs"); S = sol.x; al = np.linspace(0, 1, 41)[1:]; v = [R(np.maximum(0, T+a*(S-T))) for a in al]; j = int(np.argmax(v))
            if v[j] < lam+1e-8: break
            T = np.maximum(0, T+al[j]*(S-T))
        best = max(best, R(T))
    return N/(N+1)*best
print("h_{1,d}, lattice of 200/400 intervals:", ["d=%d: %.5f, %.5f (c_d/2 = %.5f)"%(d, h(1, d, 200, 2), h(1, d, 400, 1), cd(d)/2) for d in (2, 3, 4, 5)], flush=True)
for m, d, ns in ((2, 3, (12, 20, 28)), (2, 4, (12, 20, 28)), (2, 5, (12, 20)), (3, 4, (6, 9, 12))):
    v = [h(m, d, n, 2) for n in ns]; up = (d-m)/(d-m+1)*np.sqrt(m/(2*(m+1))); lo = (d-m)/(d-m+1)*np.sqrt(m/(2*(m+2))); print("h_{%d,%d}: "%(m, d)+", ".join("n=%d: %.5f"%(n, x) for n, x in zip(ns, v))+" ; Corollary 3: %.5f < h < %.5f ; c_d/2 = %.5f"%(lo, up, cd(d)/2), flush=True)
