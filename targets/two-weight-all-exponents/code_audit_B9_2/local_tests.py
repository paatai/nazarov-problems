# Curated by Paata Ivanisvili
# Theorem B20 on finite measures.  T without truncation (a -> 0, b -> infinity); TL^2 = largest quotient of the LOCAL tests ||1_R T(1_R q)||^2/||1_R q||^2, q in span{1,x_1}, over all squares R and both operators.
# For every pair of measures the theorem bounds  r1 = ||T||^2/TL^2  and (with the necessity of the tail condition)  r2 = A_P^2/TL^2.  Hill climbing tries to make r1 or r2 large.
# Model 'plane': n = 2, K = |x-y|^-3, arbitrary points in the plane, all squares.
# Model 'flat' : limit of almost planar measures orthogonal to e_1: heights infinitesimal, k = (v(x)-u(y))|x-y|^-3 with x, y on the x_2-axis, all intervals; test functions 1, u (for sigma) and 1, v (for w).
import numpy as np, sys, time
def top(G11, G12, G22, H11, H12, H22):          # largest generalized eigenvalue of [G] against [H] (2x2 Gram matrices, H possibly singular), vectorized
    ok = H11 > 0; h = np.where(ok, H11, 1.); m = H12/h; V = H22-m*H12; a = G11/h; two = V > 1e-9*(np.abs(H22)+1e-300)
    v = np.where(two, V, 1.); g12 = G12-m*G11; g22 = G22-2*m*G12+m*m*G11; b = g12/np.sqrt(h*v); c = np.maximum(g22, 0)/v
    return np.where(ok, np.where(two, (a+c)/2+np.sqrt((a-c)**2/4+b*b), a), 0.)
def tests(Mt, ms, mw, s, w, qs, qw, k):         # ms, mw: membership of the sigma- and w-points in the sets; k[i,j] = k(x_i,y_j)
    F1 = (ms*s) @ k.T; F2 = (ms*(s*qs)) @ k.T; W = mw*w; f = top((W*F1*F1).sum(1), (W*F1*F2).sum(1), (W*F2*F2).sum(1), (ms*s).sum(1), (ms*(s*qs)).sum(1), (ms*(s*qs*qs)).sum(1))
    B1 = (mw*w) @ k; B2 = (mw*(w*qw)) @ k; S = ms*s; g = top((S*B1*B1).sum(1), (S*B1*B2).sum(1), (S*B2*B2).sum(1), (mw*w).sum(1), (mw*(w*qw)).sum(1), (mw*(w*qw*qw)).sum(1))
    return max(f.max(), g.max())
def squares(P):                                 # all subsets cut out by squares: side = a coordinate difference, one side of the square through a point in each direction
    n = len(P); D = np.unique(np.r_[np.abs(P[:, 0, None]-P[:, 0])[np.triu_indices(n)], np.abs(P[:, 1, None]-P[:, 1])[np.triu_indices(n)]]); out = []
    for l in D:
        e = 1e-9*(1+l); ax = np.r_[P[:, 0], P[:, 0]-l]; ay = np.r_[P[:, 1], P[:, 1]-l]
        mx = (P[:, 0] >= ax[:, None]-e) & (P[:, 0] <= ax[:, None]+l+e); my = (P[:, 1] >= ay[:, None]-e) & (P[:, 1] <= ay[:, None]+l+e)
        bx = np.unique(mx @ (1 << np.arange(n))); by = np.unique(my @ (1 << np.arange(n))); out.append(np.unique(bx[:, None] & by[None]))
    b = np.unique(np.concatenate(out)); b = b[b > 0]; return ((b[:, None] >> np.arange(n)) & 1).astype(float)
def plane(z, ns, nw, common):
    X = z[:2*nw].reshape(nw, 2); Y = z[2*nw:2*nw+2*ns].reshape(ns, 2).copy(); Y[:common] = X[:common]; w = np.exp(z[2*nw+2*ns:3*nw+2*ns]); s = np.exp(z[3*nw+2*ns:])
    d = X[:, None]-Y[None]; r = np.hypot(d[..., 0], d[..., 1]); k = np.where(r > 1e-12, d[..., 0]/np.where(r > 1e-12, r, 1)**3, 0.); M = squares(np.r_[X, Y]); TL = tests(None, M[:, nw:], M[:, :nw], s, w, Y[:, 0], X[:, 0], k)
    A = np.sqrt(w)[:, None]*k*np.sqrt(s); N = np.linalg.norm(A, 2)**2; tail = max((A*A).sum(0).max(), (A*A).sum(1).max()); return N/TL, tail/TL
def flat(z, ns, nw, common):
    x = z[:nw]; y = z[nw:nw+ns].copy(); y[:common] = x[:common]; v = z[nw+ns:2*nw+ns]; u = z[2*nw+ns:2*nw+2*ns].copy(); u[:common] = v[:common]; w = np.exp(z[2*nw+2*ns:3*nw+2*ns]); s = np.exp(z[3*nw+2*ns:])
    d = x[:, None]-y[None]; r = np.abs(d); k = np.where(r > 1e-12, (v[:, None]-u[None])/np.where(r > 1e-12, r, 1)**3, 0.); p = np.unique(np.r_[x, y]); i, j = np.triu_indices(len(p)); lo, hi = p[i][:, None], p[j][:, None]
    TL = tests(None, ((y >= lo) & (y <= hi)).astype(float), ((x >= lo) & (x <= hi)).astype(float), s, w, u, v, k); A = np.sqrt(w)[:, None]*k*np.sqrt(s); N = np.linalg.norm(A, 2)**2; return N/TL, max((A*A).sum(0).max(), (A*A).sum(1).max())/TL
def climb(model, ns, nw, common, goal, sec, rng):
    t0 = time.time(); best = 0; it = 0; q = {'plane': 2, 'flat': 2}[model]; f = globals()[model]
    while time.time()-t0 < sec:
        if model == 'plane': z = np.r_[rng.normal(size=2*(nw+ns))*np.exp(rng.normal(size=2*(nw+ns))*rng.uniform(0, 2)), rng.normal(size=nw+ns)*2]
        else: z = np.r_[np.cumsum(np.exp(rng.normal(size=nw+ns)*rng.uniform(0, 3)))[rng.permutation(nw+ns)], rng.normal(size=nw+ns)*np.exp(rng.normal(size=nw+ns)), rng.normal(size=nw+ns)*2]
        c = f(z, ns, nw, common)[goal]; bad = 0; h = 1.
        while bad < 220 and time.time()-t0 < sec:
            y = z.copy(); m = rng.random(len(z)) < rng.choice([1.5/len(z), 4/len(z)]); y[m] += h*rng.normal(size=m.sum())*np.where(rng.random(m.sum()) < .5, 1, np.abs(y[m])); it += 1; n = f(y, ns, nw, common)[goal]
            if np.isfinite(n) and n > c*(1+1e-6): z, c, bad = y, n, 0; h = min(h*1.3, 2)
            else: bad += 1; h = max(h*.97, 1e-3)
        best = max(best, c)
    return best, it
if __name__ == '__main__':
    model, sec = sys.argv[1], float(sys.argv[2]); rng = np.random.default_rng(int(sys.argv[3])); cases = [tuple(map(int, c.split(','))) for c in sys.argv[4:]]
    for ns, nw, common in cases:
        for goal, name in ((0, '||T||^2/TL^2'), (1, 'A_P^2/TL^2')): b, it = climb(model, ns, nw, common, goal, sec, rng); print('%s: %2d + %2d points, %d common: largest %s = %.3f (%d evaluations)' % (model, ns, nw, common, name, b, it), flush=True)
