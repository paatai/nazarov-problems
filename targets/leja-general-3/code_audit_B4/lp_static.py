# Curated by Paata Ivanisvili
# Own LP test of the static form (N_e) of the criterion: for z in Gamma and A = Gamma minus B(z,rho) is there a probability kappa on A with
#     int |w-X|^e dkappa(w) <= |z-X|^e  for all X in A ?     (dual: a positive nu on A with p_nu(w) > p_nu(z) for all w in A)
# Gamma = union of segments, cut into cells of length <= max(rho, distance to z)/m; kappa has a constant density on every cell (no atoms), X = midpoints.
import numpy as np, sys
from scipy.optimize import linprog
gx, gw = np.polynomial.legendre.leggauss(6); gx = gx/2; gw = gw/2
def cells(segs, z, rho, m):
    out = []; stack = list(segs)
    while stack:
        a, b = stack.pop(); L = abs(b-a); t = np.clip((np.conj(b-a)*(z-a)).real/L**2, 0, 1); dist = abs(a+t*(b-a)-z)
        if L > max(rho, dist)/m: c = (a+b)/2; stack += [(a, c), (c, b)]
        elif dist >= rho: out.append((a, b))
    return np.array(out)
def matrix(C, z, e):
    a, b = C[:, 0], C[:, 1]; X = (a+b)/2; L = abs(b-a); W = X[:, None]+(b-a)[:, None]*gx[None, :]           # nodes in the cells
    D = np.abs(W[None, :, :]-X[:, None, None]); R = abs(X-z)
    if e == 0:
        M = (np.log(D)*gw).sum(-1); np.fill_diagonal(M, np.log(L/2)-1); return M-np.log(R)[:, None], X, R
    M = (D**e*gw).sum(-1); np.fill_diagonal(M, (L/2)**e/(1+e)); return (M/R[:, None]**e-1)/e, X, R
def solve(C, z, e, rho, gam=1.0):
    M, X, R = matrix(C, z, e); n = len(X); s = (R/rho)**gam
    r = linprog(np.r_[np.zeros(n), 1.0], A_ub=np.c_[M*s[:, None], -np.ones(n)], b_ub=np.zeros(n), A_eq=np.r_[np.ones(n), 0.0][None, :], b_eq=[1.0], bounds=[(0, None)]*n+[(None, None)], method='highs')
    return r.fun, r.x[:-1], X, -r.ineqlin.marginals
def emax(C, z, rho, hi=.9, n=7):
    if solve(C, z, hi, rho)[0] <= 0: return hi
    lo = 0.0
    for _ in range(n):
        mid = (lo+hi)/2
        if solve(C, z, mid, rho)[0] <= 0: lo = mid
        else: hi = mid
    return lo
def poly(P, closed=True):
    P = list(P); return [(P[i], P[i+1]) for i in range(len(P)-1)]+([(P[-1], P[0])] if closed else [])
