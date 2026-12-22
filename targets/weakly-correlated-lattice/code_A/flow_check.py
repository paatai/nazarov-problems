# Curated by Paata Ivanisvili
"""Sanity check (evidence only) for constructor_A.md, Sections 2, 5, 6.
Simulates a GEF, computes the integer flow g of (2.1) on a window of cells, checks (2.2) with an
independent count of zeros, and runs the block matching with a constant scale R0 on the window
(blocks that touch the border of the window are skipped)."""
import numpy as np, math, sys
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
rng = np.random.default_rng(seed)
a = math.sqrt(math.pi); H = 13; m = 48
Nmax = 2200
zeta = (rng.normal(size=Nmax) + 1j*rng.normal(size=Nmax))/math.sqrt(2)
lg = np.array([math.lgamma(n+1)/2 for n in range(Nmax)]); ns = np.arange(Nmax)
def Fstar(z):                      # F(z) exp(-|z|^2/2)
    z = np.asarray(z).ravel(); out = np.empty(z.size, complex)
    for i in range(0, z.size, 2000):
        w = z[i:i+2000]; r = np.maximum(np.abs(w), 1e-300)
        E = np.exp(np.outer(np.log(r), ns) - lg - (r*r/2)[:, None] + 1j*np.outer(np.angle(w), ns))
        out[i:i+2000] = E @ zeta
    return out
def TF(mu, x):                     # T_mu F(x) exp(-|x|^2/2) = F_*(mu+x) exp(-i Im(x conj(mu)))
    return Fstar(mu + x)*np.exp(-1j*np.imag(x*np.conj(mu)))
k = np.arange(-80, 81); K, L = np.meshgrid(k, k); om = (a*(K+1j*L)).ravel(); om = om[np.abs(om) > 1e-9]
def sigma(z):
    z = np.asarray(z); return np.array([w*np.exp(np.sum(np.log(1-w/om)+w/om+(w/om)**2/2)) for w in z.ravel()])
eps = lambda p, q: 1 if (p % 2 == 0 and q % 2 == 0) else -1
c = [a/2*(-1-1j), a/2*(1-1j), a/2*(1+1j), a/2*(-1+1j)]
t = np.linspace(0, 1, m+1)
sides = [c[i] + (c[(i+1) % 4]-c[i])*t for i in range(4)]   # bottom, right, top, left (counterclockwise)
sg = [sigma(s) for s in sides]
nb = [(0, -1), (1, 0), (0, 1), (-1, 0)]
def inc(v): return np.sum(np.angle(v[1:]/v[:-1]))
g = {}; n = {}; maxerr = 0
for p in range(-H, H+1):
    for q in range(-H, H+1):
        mu = a*(p+1j*q); w = 0
        for i in range(4):
            v = TF(mu, sides[i]); M = eps(p, q)*v/sg[i]
            f = inc(v)/(2*math.pi) - inc(sg[i])/(2*math.pi)
            h = np.mod(np.angle(M[[0, -1]])/(2*math.pi), 1.0)
            val = f - h[1] + h[0]; maxerr = max(maxerr, abs(val-round(val)))
            g[(p, q), i] = int(round(val)); w += inc(v)/(2*math.pi)
        # number of zeros from the flat winding number of T_mu F (no use of sigma)
        n[(p, q)] = int(round(w))
bad = sum(1 for x in n if sum(g[x, i] for i in range(4)) != n[x]-1)
anti = 0
for (p, q) in n:
    for i, (dp, dq) in enumerate(nb):
        y = (p+dp, q+dq)
        if y in n and g[(p, q), i] != -g[y, (i+2) % 4]: anti += 1
print("cells", len(n), "zeros", sum(n.values()), "max distance of g to integers %.1e" % maxerr,
      "violations of (2.2):", bad, "of antisymmetry:", anti)
G = lambda x, y: g[x, nb.index((y[0]-x[0], y[1]-x[1]))]
print("mean |g| %.3f, max |g| %d, distribution of n:" % (np.mean([abs(v) for v in g.values()]), max(abs(v) for v in g.values())),
      dict(zip(*np.unique(list(n.values()), return_counts=True))))
# blocks with constant scale R0 (in units of cells)
for R0 in (4.0, 5.0):
    pts = list(n); tau = {x: rng.random() for x in pts}
    net = []
    for x in sorted(pts, key=tau.get):
        if all(math.hypot(x[0]-y[0], x[1]-y[1]) > R0/2 for y in net): net.append(x)
    def W(A):
        A = set(A); return sum(abs(g[x, i]) for x in A for i, d in enumerate(nb) if (x[0]+d[0], x[1]+d[1]) not in A)
    ball = lambda x, r: [y for y in pts if math.hypot(x[0]-y[0], x[1]-y[1]) <= r+1e-9]
    big = {}; small = {}
    for x in net:
        rs = sorted({math.hypot(x[0]-y[0], x[1]-y[1]) for y in ball(x, 2*R0)})
        big[x] = set(min((ball(x, r) for r in rs if r >= R0/1.0), key=W))
        small[x] = set(ball(x, R0/4))
    own = {}
    for y in pts:
        s = [x for x in net if y in small[x]]
        own[y] = s[0] if s else min((x for x in net if y in big[x]), key=tau.get)
    B = {x: [y for y in pts if own[y] == x] for x in net}
    inner = [x for x in net if all(max(abs(y[0]), abs(y[1])) < H for y in B[x])]
    ok = tot = 0
    for x in inner:
        F = {}
        for y in B[x]:
            for i, d in enumerate(nb):
                z = (y[0]+d[0], y[1]+d[1])
                if own[z] != x: F[own[z]] = F.get(own[z], 0) + g[y, i]
        nB = sum(n[y] for y in B[x]); exp_ = sum(v for v in F.values() if v > 0); imp = -sum(v for v in F.values() if v < 0)
        assert nB - exp_ + imp == len(B[x])      # identity behind (6.1)
        tot += 1; ok += exp_ <= nB
    print("R0 =", R0, "blocks inside the window:", tot, "mean size %.1f" % np.mean([len(B[x]) for x in inner]), "export possible in", ok)
