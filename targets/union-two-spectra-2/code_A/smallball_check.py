# Evidence only. (1) Small-ball probabilities P(|f| <= eps) of the quadratic chaos f = sum c_i z_i + sum_{ij in G} d_ij z_i z_j
# (independent uniform z_i on the circle), G = incidence graph of the projective plane over F_p (C4-free, degree p+1), ||f||_2 = 1:
# random coefficients, and coefficients pushed towards small values by a crude local search. No trend with p is expected (Theorem B).
# (2) Clustering obstruction: average degree of G is p+1.
import numpy as np, sys
def plane(p):
    pts = []
    for v in [(1, a, b) for a in range(p) for b in range(p)]+[(0, 1, a) for a in range(p)]+[(0, 0, 1)]: pts.append(v)
    L = len(pts); E = [(i, L+j) for i in range(L) for j in range(L) if sum(a*b for a, b in zip(pts[i], pts[j])) % p == 0]
    return 2*L, np.array(E)
def sb(c, d, E, Z, eps):
    f = Z@c+(Z[:, E[:, 0]]*Z[:, E[:, 1]])@d; a = np.abs(f); return [(a <= e).mean() for e in eps], a
rng = np.random.default_rng(1); eps = (.02, .1, .3); S = 40000
for p in (2, 3, 5, 7):
    n, E = plane(p); Z = np.exp(2j*np.pi*rng.random((S, n)))
    codeg = max(np.bincount([a*n+b for a in range(n) for b in range(n) if a != b and len(set(E[E[:, 0] == a, 1]) & set(E[E[:, 0] == b, 1])) > 0 or False], minlength=1)) if n <= 60 else 'n/a'
    best = (0, None)
    for t in range(12):
        c = rng.normal(size=n)+1j*rng.normal(size=n); d = rng.normal(size=len(E))+1j*rng.normal(size=len(E))
        if t % 3 == 1: c *= .1
        if t % 3 == 2: d *= .1
        nr = np.sqrt((abs(c)**2).sum()+(abs(d)**2).sum()); c, d = c/nr, d/nr
        q, a = sb(c, d, E, Z, eps)
        for it in range(30):                                                    # gradient step on E log(|f|^2+h^2), keeps ||f||=1
            f = Z@c+(Z[:, E[:, 0]]*Z[:, E[:, 1]])@d; w = 1/(np.abs(f)**2+.05**2)
            gc = (Z.conj()*(f*w)[:, None]).mean(0); gd = ((Z[:, E[:, 0]]*Z[:, E[:, 1]]).conj()*(f*w)[:, None]).mean(0)
            c2, d2 = c-.5*gc, d-.5*gd; nr = np.sqrt((abs(c2)**2).sum()+(abs(d2)**2).sum()); c, d = c2/nr, d2/nr
        q, a = sb(c, d, E, Z, eps)
        if q[1] > best[0]: best = (q[1], q)
    print('p=%d vertices=%d edges=%d avg degree=%.1f: largest P(|f|<=eps) found for eps=%s: %s' % (p, n, len(E), 2*len(E)/n, eps, np.round(best[1], 4)), flush=True)
