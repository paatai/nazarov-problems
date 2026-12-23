# Curated by Paata Ivanisvili
"""Audit check (evidence only): an independent implementation of Sections 2, 5, 6 of constructor_A.md at a constant scale.
Every cell uses its OWN local Taylor expansion of T_mu F, so g(mu->nu) and g(nu->mu) are computed from different data.
Checks: g integer, antisymmetry, (2.2), zeros by polynomial roots = winding number, (6.1), export <= number of zeros,
and that after the exchange every zero of the inner blocks is used exactly once (b is a bijection)."""
import numpy as np, math, sys, time
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
H = int(sys.argv[2]) if len(sys.argv) > 2 else 20
rng = np.random.default_rng(seed); a = math.sqrt(math.pi); t0 = time.time()
rmax = a*(H+.5)*math.sqrt(2)+2.5; Nmax = int(rmax**2+9*rmax+60)
zeta = (rng.normal(size=Nmax)+1j*rng.normal(size=Nmax))/math.sqrt(2)
ns = np.arange(Nmax); lg = np.array([math.lgamma(n+1)/2 for n in range(Nmax)])
def Fstar(z):
    out = np.empty(z.size, complex)
    for i in range(0, z.size, 1500):
        w = z[i:i+1500]; r = np.abs(w)
        nz = max(1, int(r.max()**2+9*r.max()+50)); nz = min(nz, Nmax)
        out[i:i+1500] = np.exp(np.outer(np.log(r), ns[:nz])-lg[:nz]-(r*r/2)[:, None]+1j*np.outer(np.angle(w), ns[:nz])) @ zeta[:nz]
    return out
K = 80; rho = 2.3; circ = rho*np.exp(2j*np.pi*(np.arange(K)+.5)/K)
cells = [(p, q) for p in range(-H, H+1) for q in range(-H, H+1)]
idx = {c: i for i, c in enumerate(cells)}; mu = np.array([a*(p+1j*q) for p, q in cells])
Z = (mu[:, None]+circ[None, :]).ravel()
val = Fstar(Z).reshape(len(cells), K)*np.exp(-1j*np.imag(circ[None, :]*np.conj(mu)[:, None]))*math.exp(rho**2/2)   # T_mu F on the circle
b = np.fft.fft(val, axis=1)/K*np.exp(-2j*np.pi*.5*np.arange(K)/K)/rho**np.arange(K)                                    # Taylor coefficients
D = 45; b = b[:, :D]
print("variance of c_n sqrt(n!) coefficients (should be 1):", np.round([np.mean(np.abs(b[:, n])**2)*math.factorial(n) for n in (0, 1, 2, 5)], 2), "time %.0f s" % (time.time()-t0))
# sigma by the theta series
qn = math.exp(-math.pi)
def sigma(z):
    s = sum((-1)**n*qn**((n+.5)**2)*2*np.sin((2*n+1)*np.pi*z/a) for n in range(8)); d = sum((-1)**n*(2*n+1)*qn**((n+.5)**2)*2 for n in range(8))
    return a/np.pi*np.exp(z*z/2)*s/d
m = 400; t = np.linspace(0, 1, m+1); co = [a/2*(-1-1j), a/2*(1-1j), a/2*(1+1j), a/2*(-1+1j)]
sides = [co[i]+(co[(i+1) % 4]-co[i])*t for i in range(4)]; nb = [(0, -1), (1, 0), (0, 1), (-1, 0)]
sg = [sigma(s) for s in sides]
g = np.zeros((len(cells), 4), int); n = np.zeros(len(cells), int); err = 0; zeros = []
for i, (p, q) in enumerate(cells):
    eps = 1 if p % 2 == 0 and q % 2 == 0 else -1; wind = 0
    for k in range(4):
        v = np.polyval(b[i][::-1], sides[k]); M = eps*v/sg[k]
        f = np.sum(np.angle(M[1:]/M[:-1]))/(2*np.pi); h = np.mod(np.angle(M[[0, -1]])/(2*np.pi), 1)
        x = f-h[1]+h[0]; err = max(err, abs(x-round(x))); g[i, k] = round(x); wind += np.sum(np.angle(v[1:]/v[:-1]))/(2*np.pi)
    r = np.roots(b[i][::-1]); r = r[(r.real >= -a/2) & (r.real < a/2) & (r.imag >= -a/2) & (r.imag < a/2)]
    zeros.append(r); n[i] = len(r); mism = globals().get("mism", 0)+(round(wind) != len(r))
print("cells where polynomial roots and winding number disagree:", mism)
bad = sum(1 for i in range(len(cells)) if g[i].sum() != n[i]-1)
anti = sum(1 for i, (p, q) in enumerate(cells) for k, d in enumerate(nb) if (p+d[0], q+d[1]) in idx and g[i, k] != -g[idx[(p+d[0], q+d[1])], (k+2) % 4])
print("cells %d, zeros %d, |g-integer| <= %.1e, violations of (2.2): %d, of antisymmetry: %d, mean|g| %.3f, max|g| %d" % (len(cells), n.sum(), err, bad, anti, np.abs(g).mean(), np.abs(g).max()))
P = np.array(cells, float)*a
for R0 in ((4*a, 5*a) if H < 25 else (4*a, 5*a, 7*a)):
    tau = rng.random(len(cells)); beta = rng.random(len(cells))*2*np.pi
    dist = lambda c: np.hypot(*(P-P[c]).T)
    net = []; blocked = np.zeros(len(cells), bool)
    for i in np.argsort(tau):
        if not blocked[i]: net.append(i); blocked |= dist(i) <= R0/2
    def W(A):
        s = 0
        for i in np.flatnonzero(A):
            p, q = cells[i]
            for k, d in enumerate(nb):
                j = idx.get((p+d[0], q+d[1]))
                if j is None or not A[j]: s += abs(g[i, k])
        return s
    own = -np.ones(len(cells), int); small = -np.ones(len(cells), int)
    big = {}
    for c in net:
        dc = dist(c)
        for lo, hi, st in ((R0, 2*R0, 'A'), (R0/8, R0/4, 'a')):
            rs = [lo]+sorted(set(np.round(dc[(dc >= lo) & (dc <= hi)], 9)))
            best = min(rs, key=lambda s: (W(dc <= s+1e-9), s)); S = dc <= best+1e-9
            if st == 'A': big[c] = S
            else: small[S] = c
    for c in sorted(net, key=lambda c: tau[c]): own[(own < 0) & big[c]] = c
    own = np.where(small >= 0, small, own); assert (own >= 0).all()
    edge = np.array([max(abs(p), abs(q)) == H for p, q in cells])
    inner = {c for c in net if not edge[own == c].any()}
    G = {}
    for i, (p, q) in enumerate(cells):
        for k, d in enumerate(nb):
            j = idx.get((p+d[0], q+d[1]))
            if j is not None and own[i] != own[j]: G[own[i], own[j]] = G.get((own[i], own[j]), 0)+g[i, k]
    good = tot = 0; held = {c: [] for c in net}; okblock = set()
    for c in net:
        order = []
        for i in np.flatnonzero(own == c):                       # cells are listed in lexicographic order
            order += [(i, r) for r in np.argsort((np.exp(-1j*beta[i])*zeros[i]).real)]
        out = sorted([d for (x, d) in G if x == c and G[x, d] > 0], key=lambda d: tau[d])
        E = sum(G[c, d] for d in out)
        if c in inner:
            tot += 1; good += E <= len(order)
            assert len(order)-(own == c).sum() == sum(v for (x, d), v in G.items() if x == c)     # (6.1)
        if E <= len(order): okblock.add(c)
        pos = 0
        for d in out: held[d] += [(tau[c], x) for x in order[pos:pos+G[c, d]]]; pos += G[c, d]
        held[c] += [(tau[c], x) for x in order[pos:]]
    nbrs = {c: {d for (x, d) in G if x == c} for c in net}
    core = [c for c in inner if c in okblock and all(d in inner and d in okblock for d in nbrs[c])]
    used = {}; disp = []
    for c in core:
        z = sorted(held[c], key=lambda u: u[0]); B = np.flatnonzero(own == c); assert len(z) == len(B)          # |B(c)| zeros are held
        for lam, (_, (i, r)) in zip(B, z):
            assert (i, r) not in used; used[i, r] = lam; disp.append(abs(mu[i]+zeros[i][r]-mu[lam]))
    print("R0 = %.0f cells: inner blocks %d (mean size %.1f), export possible in %d; core blocks %d, matched points %d, no zero used twice; |xi|: mean %.2f, max %.2f (bound 13 R0 = %.0f)"
          % (R0/a, tot, np.mean([(own == c).sum() for c in inner]), good, len(core), len(used), np.mean(disp), np.max(disp), 13*R0))
print("time %.0f s" % (time.time()-t0))
