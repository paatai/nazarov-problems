# Curated by Paata Ivanisvili
# Hostile audit of constructor_A.md (target leja-complex-2): the switching strategy of Section 6 is run on adversarial tau-Leja sequences of the closed disc.
# For each run: number of events E, sum of the costs of events and of kept nodes, all divided by log(4n/d); check of Lemma 5/(6.4) for sampled paths;
# exponent of Proposition 6 and of |w_n'(x_k)|/||w_n||.  Evidence only.    usage: python3 check_path.py [seed]      (one process, a few minutes)
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
MB = 8192; TB = np.exp(2j*np.pi*(np.arange(MB)+.5)/MB)
rad = 1-np.concatenate([[.5, .3, .2, .1], 10.0**-np.linspace(1.2, 3.2, 9)]); GI = (rad[:, None]*np.exp(2j*np.pi*(np.arange(720)+rng.random())/720)[None, :]).ravel()
def sequence(n, tau, mode, x0):
    X = [x0]; lb = np.log(np.abs(TB-x0)); li = np.log(np.abs(GI-x0)+1e-300); l0 = np.log(1/tau)
    for m in range(1, n):
        M = max(lb.max(), li.max()); ai = np.flatnonzero(li >= M-l0*.999); ab = np.flatnonzero(lb >= M-l0*.999); u = rng.random()
        if mode == 'inner' and len(ai): c = GI[ai[np.argmin(np.abs(GI[ai])+1e-6*rng.random(len(ai)))]]
        elif mode == 'close' and len(ab)+len(ai):                      # the admissible point closest to the previous points
            P = np.concatenate([GI[ai], TB[ab]]); P = P[rng.permutation(len(P))[:400]]; D = np.abs(P[:, None]-np.array(X[-60:])[None, :]).min(1); c = P[np.argmin(D)]
        elif mode == 'low':                                             # the smallest admissible value of |w_m|
            P = np.concatenate([GI[ai], TB[ab]]); v = np.concatenate([li[ai], lb[ab]]); c = P[np.argmin(v)]
        elif mode == 'mix':
            P = np.concatenate([GI[ai], TB[ab]]); c = P[rng.integers(len(P))]
        else: c = TB[np.argmax(lb)]
        X.append(c)
        with np.errstate(divide='ignore'): lb = np.maximum(lb+np.log(np.abs(TB-c)), -1e4); li = np.maximum(li+np.log(np.abs(GI-c)), -1e4)
    return np.array(X), max(lb.max(), li.max()), TB[np.argmax(lb)]
def logw(X, m, pts):                                                    # log|w_m| at pts
    with np.errstate(divide='ignore'): return np.log(np.abs(pts[:, None]-X[None, :m])).sum(1)
def run(X, tau, y0, k, zeta, Mn):
    n = len(X); idx = np.array([j for j in range(n) if j != k]); d = np.abs(y0-X[idx]).min()
    for a in np.linspace(-4/n, 4/n, 41):
        p = -y0*np.exp(1j*a*.99)
        if abs(p-zeta) >= n**-2.0 and np.abs(p-X).min() >= n**-2.0 and abs(p+y0) <= 4/n: break
    else: raise SystemExit('no p')
    ph0 = lambda z: abs(y0-p)*(z-y0)/(z-p); w = ph0(zeta); rot = abs(w)/w
    if (ph0(0)*rot).imag < 0: rot = -rot
    phi = lambda z: ph0(z)*rot; inv = lambda s: (p*s/(abs(y0-p)*rot)-y0)/(s/(abs(y0-p)*rot)-1)
    Z = phi(X); Z = np.where(np.abs(np.abs(X)-1) < 1e-12, Z.real+0j, Z); xi = phi(zeta).real; assert d/2*(1-1e-9) <= np.abs(np.delete(Z, k) if k is not None else Z).min() and np.abs(Z).max() <= 4*n*n*(1+1e-9) and abs(xi) <= 4*n*n
    lt = 100*np.log(tau); normcache = {}
    def pick(j, u, v):                                                  # a reference in phi(G_j) inside (u, v), chosen at random among 60 candidates
        s = u+(v-u)*rng.random(60); s = np.append(s, Z[j].real if Z[j].imag == 0 and u < Z[j].real < v else s[0]); T = inv(s+0j)
        if j == 0: return s[rng.integers(60)]
        lw = logw(X, j, T); nb = logw(X, j, TB[::4]).max(); ok = lw >= nb+lt; assert ok.any(), 'Lemma 8 fails'
        return s[rng.choice(np.flatnonzero(ok))]
    st = ('S', xi); E = 0; ce = ck = 0.0; NP = 40; pos = np.full(NP, xi); S = np.zeros(NP); tot = np.zeros(NP)
    for j in range(n-1, -1, -1):
        if j == k: continue
        z = Z[j]; r = abs(z); t = np.angle(z); x = z.real; tot += np.log(np.abs(pos-z)/r); ev = None
        if st[0] == 'S':
            c = st[1]; s = np.sign(c); b = abs(c); xx = s*x; tt = t if s > 0 else np.pi-t; cost = np.log(abs(z-c)/r)
            if xx >= b/2: ck += cost; assert cost <= 1e-12; continue
            if tt <= np.pi/3: b2 = s*pick(j, *sorted((s*r/8, s*1.25*xx))) if True else 0; new = ('S', s*abs(b2)); npos = np.full(NP, new[1])
            elif r >= b/8: a2 = pick(j, *sorted((-s*4*r, -s*r/8))); A2 = abs(a2); new = ('P', A2, b) if s > 0 else ('P', b, A2); npos = np.where(rng.random(NP) < b/(A2+b), a2, c)
            else: a2 = pick(j, *sorted((-s*4*r, -s*r/8))); new = ('S', a2); npos = np.full(NP, a2)
        else:
            a, b = st[1], st[2]; cost = (b*np.log(abs(z+a)/r)+a*np.log(abs(z-b)/r))/(a+b); al = b/(a+b)
            if t <= np.pi/3 and r <= .9*b: b2 = pick(j, r/8, 1.05*r); new = ('P', a, b2); al2 = b2/(a+b2); npos = np.where(pos > 0, b2, np.where(rng.random(NP) < al2/al, pos, b2))
            elif t >= 2*np.pi/3 and r <= .9*a: a2 = -pick(j, -1.05*r, -r/8); new = ('P', a2, b); be2 = a2/(a2+b); npos = np.where(pos < 0, -a2, np.where(rng.random(NP) < be2/(1-al), pos, -a2))
            elif np.pi/3 < t < 2*np.pi/3 and r <= max(a, b):
                ra, rb = a >= r, b >= r; a2 = -pick(j, -r/2, -r/8) if ra else a; b2 = pick(j, r/8, r/2) if rb else b; new = ('P', a2, b2)
                if ra and rb: npos = np.where(rng.random(NP) < b2/(a2+b2), -a2, b2)
                elif rb: npos = np.where(pos > 0, b2, np.where(rng.random(NP) < (b2/(a+b2))/al, pos, b2))
                else: npos = np.where(pos < 0, -a2, np.where(rng.random(NP) < (a2/(a2+b))/(1-al), pos, -a2))
            else: ck += cost; continue
        E += 1; ce += cost; S += npos != pos; pos = npos; st = new
    L = np.log(4*n/d); lhs = Mn-np.log(np.abs(y0-X[idx])).sum(); rhs = np.log(2)+4-lt*S+tot
    assert (rhs >= lhs-.05).all(), '(6.4) fails'
    return E/L, ce/L, ck/L, lhs/L, (tot.mean()-(ce+ck))/max(1, tot.std()/np.sqrt(NP)), L
print("columns: tau, mode, n | largest E/L, events cost/L, kept cost/L, log(||w_n||/|P(y0)|)/L over all y0, k tried (L = log(4n/d)) | -log min_k |w_n'(x_k)|/||w_n|| / log n | nodes in D")
for tau in (.9, .6, .3, .1):
    for mode in ('inner', 'close', 'low', 'mix'):
        for n in (60, 240):
            x0 = [0.0, .5, .9, 1.0][rng.integers(4)]+0j; X, Mn, zeta = sequence(n, tau, mode, x0); R = []
            Mn = max(Mn, logw(X, n, TB).max()); zeta = TB[np.argmax(logw(X, n, TB))]
            for _ in range(24):
                k = None if rng.random() < .3 else int(rng.integers(n))
                if k is None: y0 = np.exp(2j*np.pi*rng.random())
                else: y0 = X[k]/abs(X[k])*np.exp(1j*0) if abs(X[k]) > .2 else np.exp(2j*np.pi*rng.random())
                R.append(run(X, tau, y0, k, zeta, Mn))
            R = np.array(R); D = np.abs(X[:, None]-X[None, :])+np.eye(n); wp = np.log(D).sum(1)
            print("%.1f %-5s %4d | %5.2f %6.2f %6.2f %6.2f | %5.2f | %d   (z-score of mean path cost: max %.1f)" % (tau, mode, n, R[:, 0].max(), R[:, 1].max(), R[:, 2].max(), R[:, 3].max(), (Mn-wp.min())/np.log(n), (np.abs(X) < 1-1e-9).sum(), np.abs(R[:, 4]).max()), flush=True)
