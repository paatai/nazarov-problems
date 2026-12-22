# Curated by Paata Ivanisvili
# Numerical sanity checks for blind_reconstruction_A.md (evidence only, never proof).
# (1) Lemma 3.3: length of the set of delta-near-critical values of a polynomial, divided by delta.
# (2) Lemma 7.1: n <= const * K * sum_b log2(d_b/r_b) for the selected points of a finite set.
# (3) Section 6: density of (F(z_v)) at separated points versus prod D_v^{-sigma}, m=2 Matern field.
import numpy as np, sys
rng = np.random.default_rng(20261221)

def union_length(vals, delta):
    if len(vals) == 0:
        return 0.0
    v = np.sort(vals); tot = 0.0; a = v[0]-delta; b = v[0]+delta
    for t in v[1:]:
        if t-delta > b:
            tot += b-a; a = t-delta
        b = max(b, t+delta)
    return tot+b-a

def check1():
    print("(1) near-critical values, m=2: max over samples of |V|/delta (degree k, coefficient size A)")
    g = np.linspace(-1, 1, 601); X, Y = np.meshgrid(g, g); disc = X**2+Y**2 <= 1
    X = X[disc]; Y = Y[disc]
    for k in (3, 4, 6, 8):
        for A in (1.0, 10.0, 100.0):
            worst = 0.0
            for rep in range(6):
                i, j = np.meshgrid(np.arange(k+1), np.arange(k+1)); ok = i+j <= k
                i = i[ok]; j = j[ok]; c = A*rng.standard_normal(len(i))
                P = np.zeros_like(X); Px = np.zeros_like(X); Py = np.zeros_like(X)
                for a, b, cc in zip(i, j, c):
                    P += cc*X**a*Y**b
                    if a: Px += cc*a*X**(a-1)*Y**b
                    if b: Py += cc*b*X**a*Y**(b-1)
                near = np.hypot(Px, Py) <= 1.0
                worst = max(worst, union_length(P[near], 1.0))
            print("   k=%d A=%6.1f  max |V|/delta = %.2f   (number of critical points <= %d)" % (k, A, worst, (k-1)**2))
    # degenerate family: P = A*(x-y^2)^2 + y : near-critical set is a thin curve-like set
    for A in (1e2, 1e4, 1e6):
        t = np.linspace(-1, 1, 20001); x0 = t**2
        vals = []
        for off in np.linspace(-3/np.sqrt(A), 3/np.sqrt(A), 201)/np.sqrt(A)*1.0:
            x = x0+off; q = x-t**2
            P = A*q**2+0.5*t; Px = 2*A*q; Py = -4*A*q*t+0.5
            m = (np.hypot(Px, Py) <= 1.0) & (x**2+t**2 <= 1); vals.append(P[m])
        print("   thin family A=%.0e: |V|/delta = %.2f" % (A, union_length(np.concatenate(vals), 1.0)))

def selection(Y, K):
    n = len(Y); D = np.sqrt(((Y[:, None, :]-Y[None, :, :])**2).sum(-1))
    r = np.sort(D, axis=1)[:, K-1]
    order = np.argsort(r, kind="stable"); sel = []
    for y in order:
        if all(D[y, z] >= 16*r[y] for z in sel):
            sel.append(y)
    sel = list(sel); L = len(sel); diam = 1.0
    chosen = [sel[0]]; d = [16*diam]; rest = set(sel[1:])
    dist = D[sel[0]].copy()
    while rest:
        b = max(rest, key=lambda y: dist[y]); d.append(dist[b]); chosen.append(b); rest.remove(b)
        dist = np.minimum(dist, D[b])
    d = np.array(d); rr = r[chosen]
    return L, float(np.sum(np.log2(d/rr))), float(np.min(d/rr))

def check2():
    print("(2) selection: n/(K*sum log2(d/r)) must stay bounded; min d/r must be >= 16")
    m = 2; K = 6
    def nested(n, ratio):
        pts = []; s = .7   # shrinking to the origin: full relative precision in double arithmetic
        while len(pts) < n:
            for _ in range(5): pts.append(s*(rng.random(2)-.5))
            s *= ratio
        return np.array(pts[:n])
    def cantor(n, lam, br=3):
        pts = [np.zeros(2)]; s = .7
        while len(pts) < n:
            off = [s*(rng.random(2)-.5) for _ in range(br)]
            pts = [p+o for p in pts for o in off]; s *= lam
        return np.array(pts[:n])+.5
    sets = {"uniform": rng.random((1500, 2))*.7, "line": np.c_[rng.random(1500)*.7, np.full(1500, .3)],
            "cluster": .5+1e-6*rng.random((1500, 2)), "nested .5": nested(400, .5), "nested .8": nested(1200, .8),
            "cantor .1": cantor(1500, .1), "cantor .02": cantor(1500, .02),
            "mixture": np.vstack([rng.random((700, 2))*.7]+[rng.random(2)*.7+10.0**(-e)*rng.random((100, 2)) for e in range(1, 8)])}
    for name, Y in sets.items():
        L, S, mn = selection(Y, K)
        print("   %-10s n=%4d selected L=%4d sum log2(d/r)=%8.1f  n/(K*sum)=%.3f  min d/r=%.1f" % (name, len(Y), L, S, len(Y)/(K*S), mn))

def check3():
    from mpmath import mp, mpf, besselk, gamma
    mp.dps = 60
    print("(3) Matern field m=2, s=3.5 (sigma=2.5): (1/L) log[density at (z_v) * prod D_v^sigma], should be bounded above")
    nu = mpf('2.5')
    def K(r):
        if r == 0: return mpf(1)
        r = mpf(r); return r**nu*besselk(nu, r)/(mpf(2)**(nu-1)*gamma(nu))
    from mpmath import matrix, cholesky, log
    for name in ("uniform", "clustered", "multi-scale"):
        out = []
        for rep in range(4):
            L = 14
            if name == "uniform": z = rng.random((L, 2))*.5
            elif name == "clustered": z = .3+1e-3*rng.random((L, 2))
            else:
                z = [np.array([.3, .3])]
                for q in range(L-1): z.append(z[rng.integers(len(z))]+10.0**(-4*rng.random())*rng.standard_normal(2)*.2)
                z = np.array(z)
            idx = [0]; dd = [.5]; rest = list(range(1, L)); dist = np.hypot(*(z-z[0]).T)
            while rest:
                b = max(rest, key=lambda y: dist[y]); dd.append(min(.5, dist[b])); idx.append(b); rest.remove(b)
                dist = np.minimum(dist, np.hypot(*(z-z[b]).T))
            C = matrix(L, L)
            for a in range(L):
                for b in range(L): C[a, b] = K(float(np.hypot(*(z[idx[a]]-z[idx[b]]))))
            ch = cholesky(C)
            val = sum(-log(ch[a, a])+mpf('2.5')*log(mpf(dd[a])) for a in range(L))/L-0.5*log(2*mp.pi)
            out.append(float(val))
        print("   %-12s" % name, " ".join("%.2f" % v for v in out))

if __name__ == "__main__":
    check1(); check2(); check3()
