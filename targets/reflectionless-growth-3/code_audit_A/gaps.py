# Curated by Paata Ivanisvili
"""Own solver for equilibria on the line, written from the gap identity (1) of the audited file; unknowns u_i = log g_i:
   (w_i+w_{i+1}) g_i^-b = conf_i + sum_{j>i+1} w_j[(p_j-p_{i+1})^-b-(p_j-p_i)^-b] + sum_{j<i} w_j[(p_i-p_j)^-b-(p_{i+1}-p_j)^-b].
conf_i = f(p_{i+1})-f(p_i) for an increasing confining force f (p_0 = 0), or an arbitrary given vector (for example a push on the last particle).
Every increasing f is allowed: then F_i - f(p_i) is constant, an equilibrium in the force f + const."""
import numpy as np

def system(g, w, b):
    """compression terms T[i,j] and their derivatives; distances are sums of gaps (no cancellation)."""
    n = len(g); P = np.r_[0.0, np.cumsum(g)]
    i = np.arange(n)[:, None]; j = np.arange(n+1)[None, :]
    right = j > i+1; left = j < i
    D = np.where(right, P[None, :]-P[1:][:, None], np.where(left, P[:-1][:, None]-P[None, :], 1.0))
    G = g[:, None]; W = np.where(right | left, w[None, :], 0.0)
    T = W*D**(-b)*(-np.expm1(-b*np.log1p(G/D)))
    far = W*b*(D+G)**(-1-b); dif = W*b*D**(-1-b)-far
    return T, far, dif, right, left, P

def solve(w, b, f=None, df=None, push=None, g0=None, tol=1e-12, itmax=300):
    w = np.asarray(w, float); n = len(w)-1; lw = np.log(w[:-1]+w[1:])
    u = np.log((w[:-1]+w[1:]))/(1+b) if g0 is None else np.log(g0)
    tri = np.tri(n, n, 0)                                   # tri[i,l] = 1 for l <= i
    def ev(u):
        g = np.exp(u); T, far, dif, right, left, P = system(g, w, b)
        c = push if push is not None else (g if f is None else f(P[1:])-f(P[:-1]))
        R = T.sum(1)+c
        return lw-b*u-np.log(R), R, g, far, dif, right, left, P
    e, R, g, far, dif, right, left, P = ev(u)
    for it in range(itmax):
        if not np.all(np.isfinite(e)) or np.max(np.abs(e)) < tol: break
        cr = np.cumsum((dif*right)[:, ::-1], 1)[:, ::-1]; cl = np.cumsum(dif*left, 1)
        J = -np.where(np.arange(n)[None, :] > np.arange(n)[:, None], cr[:, 1:], np.where(np.arange(n)[None, :] < np.arange(n)[:, None], cl[:, :-1], 0.0))*g[None, :]
        J[np.arange(n), np.arange(n)] = far.sum(1)*g
        if push is None:
            if f is None: J[np.arange(n), np.arange(n)] += g
            else: J += (df(P[1:])[:, None]*tri-df(P[:-1])[:, None]*(tri-np.eye(n)))*g[None, :]
        s = np.linalg.solve(b*np.eye(n)+J/R[:, None], e); t = min(1.0, 1.5/np.max(np.abs(s))); m0 = np.max(np.abs(e))
        while True:
            new = ev(u+t*s)
            if np.max(np.abs(new[0])) < m0 or t < 1e-7: break            # nan counts as "not smaller"
            t /= 2
        u = u+t*s; e, R, g, far, dif, right, left, P = new
    return g, np.max(np.abs(e))
