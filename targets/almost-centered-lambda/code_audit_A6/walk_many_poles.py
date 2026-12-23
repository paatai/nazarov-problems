# Curated by Paata Ivanisvili
"""Lemma B of constructor_A6.md, one stage, with MANY poles (the constructor tested one pole at y = z).  Monte Carlo, evidence only.
Lambda = 4, L = 9, s = 1, d = 36 = 4 L s, G = B(0, 20 d), steps uniform in B(x, max(dist(x,Y), s)/10).
Printed: d * W_0 * max(delta, s)^2 in shells of delta (claim (3.3): bounded above; (3.4): bounded below near Y), the exit mass and radius, and the
largest c_* for which the mean of W_1 over B(y, s) is >= 0 for every y (claim: bounded below, independently of the number of poles)."""
import numpy as np
rng = np.random.default_rng(2)
eps, s, Lam = .1, 1.0, 4.0; L = 2*Lam + 1; d = 4*L*s; RG = 20*d

def ball(n, r):
    x = rng.normal(size=(n, 3)); return x/np.linalg.norm(x, axis=1)[:, None]*(r*rng.random(n)**(1/3))[:, None]

def visits(X, Y, edges, nmax=60000):
    """occupation of the shells in delta, visits to every B(y,s), exit radii"""
    occ, near, ext, tot = np.zeros(len(edges) - 1), np.zeros(len(Y)), [], 0
    N = len(X)
    for it in range(nmax):
        D = np.sqrt(((X[:, None, :] - Y[None, :, :])**2).sum(2)); k = D.argmin(1); de = D[np.arange(len(X)), k]
        occ += np.histogram(de, edges)[0]; near += np.bincount(k[de < s], minlength=len(Y))
        X = X + ball(len(X), 1.0)*(eps*np.maximum(de, s))[:, None]
        r = np.linalg.norm(X, axis=1); out = r > RG
        if out.any(): ext.append(r[out]); X = X[~out]
        if len(X) == 0: break
    return occ/N, near/N, np.concatenate(ext), len(X)

def volumes(Y, edges, n=3_000_000):
    v = np.zeros(len(edges) - 1)
    # importance sampling: half uniform in B(0,2d) and a uniform sample of G
    for R in (2*d, RG):
        X = ball(n, R); de = np.full(n, np.inf)
        for y in Y: de = np.minimum(de, np.linalg.norm(X - y, axis=1))
        h = np.histogram(de[np.linalg.norm(X, axis=1) >= (0 if R == 2*d else 2*d)], edges)[0]; v += h/n*4/3*np.pi*R**3
    return v

g = np.arange(-2, 3)*2*L*s
lat = np.array([(a, b, c) for a in g for b in g for c in g if a*a + b*b + c*c <= d*d + 1e-9])
print("number of lattice poles:", len(lat))
edges = np.array([0, 1, 2, 4, 9, 18, 36, 100, 300, 760.])
for name, Y in (("one pole at distance d from z", np.array([[d*.999, 0, 0]])), ("full lattice of poles, spacing 2Ls", lat)):
    occ, near, ext, left = visits(ball(8000, 2*d), Y, edges); vol = volumes(Y, edges)
    mid = np.maximum(np.sqrt(edges[1:]*np.maximum(edges[:-1], .5)), s)
    print(f"{name}: d*W_0*max(delta,s)^2 in the shells {edges.astype(int).tolist()}: " + " ".join(f"{q:6.1f}" for q in d*occ/vol*mid**2) + f";  exit radius/(20d) in [{ext.min()/RG:.3f}, {ext.max()/RG:.3f}], not yet out: {left}")
    q = []
    for y in Y[:1] if len(Y) == 1 else Y[[0, len(Y)//2, len(Y)//2 + 1]]:
        i = int(np.argmin(np.linalg.norm(Y - y, axis=1)))
        nu = visits(y + ball(3000, s), Y, edges)[1][i]; no = visits(y + ball(3000, s) + ball(3000, Lam*s) + ball(3000, Lam*s), Y, edges)[1][i]
        q.append(near[i]/((s/d)*(nu - no)))
    print("    mean of W_1 over B(y,s) >= 0 for c_* up to about: " + " ".join(f"{t:.2f}" for t in q))
