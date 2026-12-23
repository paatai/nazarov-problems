# Curated by Paata Ivanisvili
"""Test of Proposition 8.5 for the cube K = [-1,1]^3 (own code; evidence only).  F(x) = |x|^(-beta) with beta = 0.5: first a check on a grid that
A_r F <= F for the averages over x + rK (so F is in S_K, numerically), then sup of the averages of F^theta over a + rK, |x - a|_inf <= lambda r,
against F(x)^theta.  Averages of |y|^(-g) over a box: exact splitting at the origin and Gauss-Legendre after a Duffy substitution."""
import numpy as np
from numpy.polynomial.legendre import leggauss
X, W = leggauss(14); X = (X + 1)/2; W = W/2

def corner(L, g):
    """int over [0,L1]x[0,L2]x[0,L3] of |y|^-g, homogeneous of degree 3 - g: sum over the three faces y_i = L_i (cone over the face)"""
    L = np.asarray(L, float)
    if min(L) <= 0: return 0.0
    tot = 0.0
    for i in range(3):
        j, k = [m for m in range(3) if m != i]
        # the cone over a face is graded geometrically towards the point of the face nearest to the origin
        for (a, b) in panels(L[j], L[i]):
            u = a + (b - a)*X
            for (c, d) in panels(L[k], L[i]):
                v = c + (d - c)*X
                tot += L[i]/(3 - g)*(b - a)*(d - c)*np.einsum('i,j,ij', W, W, (L[i]**2 + u[:, None]**2 + v[None, :]**2)**(-g/2))
    return tot

def panels(L, h):
    out, a, step = [], 0.0, h
    while a < L:
        b = min(L, a + step); out.append((a, b)); a = b; step *= 2
    return out

def avg(a, r, g):
    lo, hi = np.asarray(a) - r, np.asarray(a) + r
    tot = 0.0
    for s in np.ndindex(2, 2, 2):
        e = [hi[i] if s[i] else lo[i] for i in range(3)]
        sg = np.prod([1 if s[i] else -1 for i in range(3)])*np.prod([np.sign(t) for t in e])
        tot += sg*corner(np.abs(e), g)
    return tot/(2*r)**3

beta = 0.5
dirs = [np.array(d, float)/np.linalg.norm(d) for d in ((1, 0, 0), (1, 1, 0), (1, 1, 1), (2, 1, 0), (3, 2, 1), (3, 1, 1))]
rs = np.geomspace(0.03, 20, 45)
print("beta = 0.5, largest A_r F(x)/F(x) - 1 on the grid (<= 0 means F in S_K):", f"{max(avg(d, r, beta) - 1 for d in dirs for r in rs):.2e}")
for theta in (0.5, 0.9):
    row = []
    for lam in (0.2, 0.1, 0.05, 0.025, 0.0125):
        best = -1
        for d in dirs:
            shifts = [-d/np.abs(d).max(), -np.sign(d), -d*0 - np.eye(3)[np.argmax(np.abs(d))]]
            for v in shifts:
                for r in rs: best = max(best, avg(d + lam*r*v, r, beta*theta) - 1)
        row.append(best)
    print(f"theta = {theta}: sup (average/F^theta - 1)/lambda^2 for lambda = 0.2 ... 0.0125: " + "  ".join(f"{b/l**2:.3f}" for b, l in zip(row, (0.2, 0.1, 0.05, 0.025, 0.0125))))
