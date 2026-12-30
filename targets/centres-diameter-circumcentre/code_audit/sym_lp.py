# Curated by Paata Ivanisvili
"""How much can be gained over family2.py?  (floating point)  Symmetric concave T (allowed: Steiner symmetrisation, see the report) on the lattice w in Z^(m+1)/n, one node per orbit; ascent of int T^(N+1)/int T^N by linear programs
started at the best T of family2.py; both ratios with the same lattice rule, so that the error of the rule cancels.  Discrete concavity along the lattice directions is weaker than concavity, so the gain is over-estimated."""
import sys, itertools, math, numpy as np
from collections import Counter
from scipy.optimize import linprog, minimize
from scipy.sparse import coo_matrix
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    src = open("family2.py").read().split("GUESS = {}")[0]; exec(src)
def parts(n, k, mx):
    if k == 1: 
        if n <= mx: yield (n,)
        return
    for a in range(min(n, mx), -1, -1):
        if a*k < n: break
        for r in parts(n-a, k-1, a): yield (a,)+r
def run(m, d, n, verbose=True):
    N = d-m; nod = list(parts(n, m+1, n)); ix = {u: i for i, u in enumerate(nod)}; w = np.array(nod)/n; s2 = (w*w).sum(1); mn = w.min(1); up = np.sqrt((1-s2)/2)
    mult = np.array([math.factorial(m+1)/np.prod([math.factorial(c) for c in Counter(u).values()]) for u in nod]); fac = mult*np.array([1/math.factorial(u.count(0)+1) for u in nod])
    dirs = {v for v in itertools.product((-1, 0, 1), repeat=m+1) if sum(v) == 0 and any(v)}
    if m <= 4: dirs |= {v for v in itertools.product((-2, -1, 0, 1, 2), repeat=m+1) if sum(v) == 0 and any(v) and np.gcd.reduce(v) == 1}
    dirs = [v for v in dirs if v > tuple(-x for x in v)]; rows = set()
    for i, u in enumerate(nod):
        for v in dirs:
            a = tuple(x+y for x, y in zip(u, v)); b = tuple(x-y for x, y in zip(u, v))
            if min(a) >= 0 and min(b) >= 0: rows.add((i,)+tuple(sorted((ix[tuple(sorted(a, reverse=True))], ix[tuple(sorted(b, reverse=True))]))))
    rows = [r for r in rows if not (r[0] == r[1] == r[2])]; k = len(rows); r = np.repeat(np.arange(k), 3); c = np.array([[a, b, i] for i, a, b in rows]).ravel(); s = np.tile([1., 1., -2.], k); A = coo_matrix((s, (r, c)), shape=(k, len(nod))).tocsr()
    R = lambda T: (fac*T**(N+1)).sum()/(fac*T**N).sum(); D = np.sqrt(2+2/m)
    def fam(e, c):
        T = None; beta = 1-2*(e/D)**2; T = np.sqrt((1-s2)/2); o = np.where(s2 > beta)[0]; x = w[o]; lo = x.min(1); hi = x.max(1)
        for _ in range(40): kk = (lo+hi)/2; z = np.minimum(x, kk[:, None]); ok = (z*z).sum(1) <= beta*z.sum(1)**2; lo = np.where(ok, kk, lo); hi = np.where(ok, hi, kk)
        T[o] = np.minimum(T[o], e/D*np.minimum(x, lo[:, None]).sum(1)); return np.minimum(T, mn/c) if c > 1e-9 else T
    t = minimize(lambda p: -R(fam(p[0], abs(p[1]))) if .3 < p[0] < .97 else 0, [(d+1)/d*D*R0[(m, d)], .04], method="Nelder-Mead", options=dict(maxfev=200)); T = fam(t.x[0], abs(t.x[1])); a0 = R(T)
    for it in range(40):
        lam = R(T); g = fac*((N+1)*T**N-lam*N*T**(N-1)); S = linprog(-g/abs(g).max(), A_ub=A, b_ub=np.zeros(k), bounds=np.c_[np.zeros(len(nod)), up], method="highs").x; al = np.linspace(0, 1, 101)[1:]; v = [R(np.maximum(0, T+x*(S-T))) for x in al]; j = int(np.argmax(v))
        if v[j] < lam+1e-8: break
        T = np.maximum(0, T+al[j]*(S-T))
    f = N/(N+1); print("m=%d d=%d n=%d (%d nodes, %d rows): family on the lattice %.5f, after the ascent %.5f, gain %.5f"%(m, d, n, len(nod), k, f*a0, f*R(T), f*(R(T)-a0)), flush=True)
R0 = {(2, 4): .3433, (2, 5): .3925, (3, 7): .4505, (3, 9): .4904, (4, 9): .4905, (4, 11): .5202, (5, 11): .5196, (5, 13): .5425, (6, 13): .5418, (2, 6): .425, (3, 8): .473, (4, 10): .507, (5, 12): .532}
if __name__ == "__main__":
    for m, d, ns in ((2, 4, (24, 48)), (2, 5, (24, 48)), (3, 7, (20, 32)), (3, 9, (20, 32)), (4, 9, (20, 30)), (4, 11, (20, 30)), (5, 11, (18, 24)), (5, 13, (18, 24)), (6, 13, (21,))):
        for n in ns: run(m, d, n)
