# Curated by Paata Ivanisvili
# Test of Theorem 8 and Corollary 9 with a map V that is not linear.
# A = B = {1..n}; kap(b)_j = b_j ln(|b|/|b_j|) (Kalton-Peck map), th(b) = b + eps*kap(b),
# beta(y) = y_B + th(y_A), V(y) = (th(beta(y)), beta(y)).
# The body K is the absolutely convex hull of (1/3)(th(b), b), |b| <= 1, and (1/3)(a, 0), |a| <= eps.
import numpy as np
rng = np.random.default_rng(1)
nrm = np.linalg.norm

def kap(b):
    s = nrm(b)
    out = np.zeros_like(b)
    i = b != 0
    out[i] = b[i]*np.log(s/np.abs(b[i]))
    return out

def vec(n):
    # random vectors with coordinates of very different sizes
    k = rng.integers(3)
    if k == 0:
        return rng.normal(size=n)
    if k == 1:
        return rng.normal(size=n)*np.exp(-rng.uniform(0, 8, size=n))
    v = np.zeros(n); i = rng.choice(n, rng.integers(1, n+1), replace=False)
    v[i] = rng.choice([-1., 1.], len(i)); return v

# 1. constants of the map kap: additivity (families) and symmetry
for n in (8, 64, 512):
    add = sym = 0.
    for _ in range(3000):
        fam = [vec(n)*np.exp(-rng.uniform(0, 4)) for _ in range(rng.integers(2, 12))]
        s = sum(nrm(f) for f in fam)
        add = max(add, nrm(kap(sum(fam))-sum(kap(f) for f in fam))/s)
        # split one vector into equal and into disjoint pieces
        v = vec(n); cut = rng.integers(0, 6, n)
        fam = [v*(cut == i) for i in range(6) if np.any(v*(cut == i))]
        add = max(add, nrm(kap(v)-sum(kap(f) for f in fam))/sum(nrm(f) for f in fam))
        b, y = vec(n), vec(n)
        sym = max(sym, abs(kap(b) @ y-b @ kap(y))/(nrm(b)*nrm(y)))
    print(f"n={n:4d}: additivity error/sum of norms <= {add:.3f}, symmetry error <= {sym:.3f},"
          f" |kap(b)|/|b| for equal coordinates {nrm(kap(np.ones(n)))/n**.5:.3f}")

# 2. the process of Section 9.1
def run(n, eps, C, c0, a):
    th = lambda b: b+eps*kap(b)
    def V(y):
        be = y[n:]+th(y[:n]); return np.concatenate([th(be), be])
    m = 2*n; inA = np.arange(m) < n
    delta, rho = c0/4, 32*eps/c0
    y = a*rng.choice([-1., 1.], m)
    P = lambda y: .5*V(y) @ y
    phases = steps = 0; mingain = np.inf; minP = np.inf; low = np.inf
    while True:
        y0 = y.copy(); v = V(y0); H = 0.; W = 0.; Vs = V(y0)
        while True:
            S = np.sign(y)*v < delta*a
            if nrm(a[S]) < 2*rho:
                u = np.where(S, delta*a*np.where(v >= 0, 1., -1.), 0.)
                assert nrm(u) <= 16*eps*(1+1e-12) and np.all(np.abs(v+u) >= delta*a*(1-1e-12)) and H < 1
                return phases, steps, mingain, minP, nrm(a[S]), 2*rho
            Sp = S & inA if nrm(a[S & inA]) >= rho else S & ~inA
            assert nrm(a[Sp]) >= rho
            h = np.where(Sp, -2*y, 0.); Vh = V(h)
            w = v @ h+.5*Vh @ h
            mingain = min(mingain, w/(3*c0/8*(h @ h)))
            y = y+h; v = v+Vh; H += nrm(h); W += w; steps += 1
            if H >= 1:
                break
        phases += 1
        minP = min(minP, (P(y)-P(y0))/(16*eps)); assert H <= 3 and W >= 24*eps

for n in (5, 40, 300):
    for eps in (2e-3, 2e-4):
        # lower bound c0 for <V(y),y>/|y|^2 on A and on B
        th = lambda b: b+eps*kap(b)
        c0 = 1.
        for _ in range(2000):
            y = vec(n); y /= nrm(y)
            c0 = min(c0, th(th(y)) @ y, th(y) @ y)
        c0 = .9*c0
        res = []
        for _ in range(60):
            a = np.abs(np.concatenate([vec(n), vec(n)]))+1e-6; a /= nrm(a)
            res.append(run(n, eps, 6., c0, a))
        r = np.array(res)
        print(f"n={n:3d} eps={eps}: c0={c0:.3f}, complete phases <= {int(r[:,0].max())}, steps <= {int(r[:,1].max())},"
              f" min gain/bound {r[:,2].min():.3f}, min increase of P/(16 eps) {r[:,3].min():.1f}, |a_S| at the end <= {r[:,4].max():.4f} (< {r[0,5]:.4f})")
