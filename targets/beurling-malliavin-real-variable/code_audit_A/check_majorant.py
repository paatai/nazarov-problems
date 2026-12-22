# Curated by Paata Ivanisvili
# Audit A of constructor_A.md (N151): the construction of Theorem B on one normalized block J = [1,2), |J| = 1, eta = 1.
# Checks: heavy cells, (4.4), (4.5), (4.6), (4.7), (4.8), Lemma 4 (exact recursion with piecewise linear functions), mu(a) <= w(a),
# Omega_1 >= <Omega>_I on the leaves, (H F_J)' >= -C, int F_J <= C s_J, and the bound far away from J.
import numpy as np, sys, time
from capfun import Table
T = Table(400.0)
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 5)
D = 12; M = 2**D; x = 1+(np.arange(M)+.5)/M

def make(kind):
    Om = np.zeros(M)
    if kind == 'spikes':
        for _ in range(7):
            p = 1+rng.integers(0, 2**9)/2**9 + rng.choice([0, .37/2**9]); h = rng.uniform(.004, .016); L = rng.uniform(2, 6)
            Om += h*np.minimum(1, np.maximum(0, np.log(.12/np.maximum(np.abs(x-p), .3/M)))/L)
    elif kind == 'noise':
        v = np.array([.004])
        for i in range(D):
            d = np.minimum(v, .011*rng.exponential(size=v.size)*2**(-i/2)*rng.choice([0, 1, 2], size=v.size)); s = rng.choice([-1, 1], size=v.size)
            v = np.column_stack([v+s*d, v-s*d]).ravel()
        Om = v
    elif kind == 'jump':
        Om = .012*((x > 1.3) & (x < 1.300+2**-8)) + .006*(np.abs(x-1.7) < 2**-7) + .003*(np.sin(400*x) > .9)
    elif kind == 'train':
        for i in range(1, 9): Om += .012*np.maximum(0, 1-np.abs(x-1-2.0**-i)*2**(i+3))**.5
    return Om

def solve_tree(V):
    """Lemma 4: exact solution.  Every subtree is represented by the decreasing convex piecewise linear M(s) (breakpoints s, values m)."""
    n = int(np.log2(len(V))); levels = [[(np.array([v]), np.array([0.0]), np.array([-1.0])) for v in V]]
    # representation: function on (-inf, inf): given breakpoints b_0<...<b_r with values m_i; slope before b_0 is sl
    def ev(f, s):
        b, m, sl = f; s = np.asarray(s, float)
        return np.where(s < b[0], m[0]+sl[0]*(s-b[0]), np.interp(s, b, m))
    lev = levels[0]
    for _ in range(n):
        new = []
        for i in range(0, len(lev), 2):
            f, h = lev[i], lev[i+1]; t = np.unique(np.concatenate([f[0], h[0]])); S = ev(f, t)+ev(h, t)
            sl = f[2]+h[2]                        # slope of S for t -> -inf (all leaves active)
            # s = t - S(t), m = S(t); slope of m in s before the first breakpoint: sl/(1-sl)
            new.append((t-S, S, sl/(1-sl)))
        levels.append(new); lev = new
    def down(k, i, s):
        if k == 0: out[i] = max(V[i]-s, 0.0); return
        f, h = levels[k-1][2*i], levels[k-1][2*i+1]
        m = float(ev(levels[k][i], s)); down(k-1, 2*i, s+m); down(k-1, 2*i+1, s+m)
    out = np.zeros(len(V)); down(n, 0, 0.0); return out

def run(kind):
    t0 = time.time(); Om = make(kind)
    mean = [None]*(D+1); mean[D] = Om
    for i in range(D-1, -1, -1): mean[i] = .5*(mean[i+1][0::2]+mean[i+1][1::2])
    dl = [.5*np.abs(mean[i+1][0::2]-mean[i+1][1::2]) for i in range(D)]
    e2 = [None]*(D+1); e2[D] = np.zeros(M)
    for i in range(D-1, -1, -1): e2[i] = dl[i]**2+e2[i+1][0::2]+e2[i+1][1::2]
    w = [mean[i]+np.sqrt(e2[i]) for i in range(D+1)]
    heavy = []; cov = np.zeros(M, bool)
    for i in range(D+1):
        for k in np.nonzero(w[i] >= 2.0**-i)[0]:
            r = slice(k*2**(D-i), (k+1)*2**(D-i))
            if not cov[r].any(): heavy.append((i, k)); cov[r] = True
            else: assert cov[r].all()
    # below the resolution every cell with Omega > 0 is heavy (Omega is constant there): cells of length <= Omega
    fine = np.nonzero(~cov & (Om > 0))[0]; tiny = 0
    for k in fine:
        i = int(np.ceil(-np.log2(Om[k]))); cnt = 2**(i-D)
        heavy += [(i, k*cnt+q) for q in range(cnt)] if cnt <= 64 else []
        tiny += cnt > 64
    cl = np.array([2.0**-i for i, k in heavy]); cc = np.array([1+(k+.5)*2.0**-i for i, k in heavy]); sJ = np.sum(cl**2)
    imax = cl.max()
    # ell on a grid of cell end points and midpoints
    gx = 1+np.arange(2*M+1)/(2*M); ell = np.zeros_like(gx)
    for a, b in zip(np.array_split(cl, max(1, len(cl)//200)), np.array_split(cc, max(1, len(cl)//200))):
        ell = np.maximum(ell, np.max(a[:, None]*(1+np.abs(gx[None, :]-b[:, None])/a[:, None])**-1.5, axis=0))
    # (4.4) on random pairs
    I, Jx = rng.integers(0, gx.size, 200000), rng.integers(0, gx.size, 200000); dd = np.abs(gx[I]-gx[Jx])
    r44 = np.max(ell[I]/np.maximum(ell[Jx], ell[Jx]**.4*dd**.6))
    # (4.5)
    xt = np.concatenate([gx[::97], cc[:60], [0.2, .8, .99, 2.01, 2.3, 4]]); r45 = max(np.sum(ell/(ell**2+(a-gx)**2))*(gx[1]-gx[0]) for a in xt)
    # tau_J
    tau = []; res = 0; st = [(0, 0)]
    while st:
        i, k = st.pop(); q = 2**(D-i); m = ell[2*k*q:2*(k+1)*q+1].min()
        if 2.0**-i <= 4*m: tau.append((i, k))
        elif i == D: tau.append((i, k)); res += 1
        else: st += [(i+1, 2*k), (i+1, 2*k+1)]
    la = np.array([2.0**-i for i, k in tau]); xa = np.array([1+(k+.5)*2.0**-i for i, k in tau])
    r47 = max(np.sum(la**2/(la**2+(a-xa)**2)) for a in xt)
    plus = [t for t in tau if any((i >= t[0] and (k >> (i-t[0])) == t[1]) for i, k in heavy)]
    r48 = max(w[i][k]/2.0**-i for i, k in plus)
    # measures and caps
    dens = np.zeros(M); recs = []; mr = 0; mw = 0
    for i, k in plus:
        q = 2**(D-i); V = mean[D][k*q:(k+1)*q]; mu = solve_tree(V)
        # verify (4.1)
        S = np.zeros(q); lev = mu.copy(); n = D-i
        for d in range(n+1): S += np.repeat(lev, 2**d); lev = lev[0::2]+lev[1::2] if lev.size > 1 else lev
        assert np.all(S >= V-1e-12) and np.all(np.abs(S-V)[mu > 1e-15] < 1e-10), (S-V).min()
        beta2 = (mean[i][k]+(dl[i][k] if i < D else 0))**2+(e2[i][k]-(dl[i][k]**2 if i < D else 0))
        if mu.sum() > 0: mr = max(mr, mu.sum()/np.sqrt(beta2)); mw = max(mw, mu.sum()/2.0**-i)
        dens[k*q:(k+1)*q] = mu*M; recs.append((2.0**-i, k*q, mu*M))
    def F(xx):
        out = np.zeros_like(xx)
        for L, k0, m in recs:
            idx = np.nonzero(m > 0)[0]
            if not idx.size: continue
            l = 1+(k0+idx)/M; c = 1+(k0+m.size/2)/M; s = np.nonzero(np.abs(xx-c) < 2.6*L)[0]
            for part in np.array_split(s, max(1, s.size*idx.size//2000000)):
                z = xx[part][:, None]-l[None, :]; out[part] += L*((T.IPhi(z/L)-T.IPhi((z-1/M)/L))@m[idx])
        return out/np.log(2)
    def dHF(xx):
        out = np.zeros_like(xx)
        for L, k0, m in recs:
            idx = np.nonzero(m > 0)[0]
            if not idx.size: continue
            l = 1+(k0+idx)/M
            for part in np.array_split(np.arange(xx.size), max(1, xx.size*idx.size//2000000)):
                z = xx[part][:, None]-l[None, :]; out[part] -= (T.Irho(z/L)-T.Irho((z-1/M)/L))@m[idx]
        j = np.floor((xx-1)*M).astype(int); ins = (j >= 0) & (j < M); out[ins] += np.pi*dens[j[ins]]
        return out/np.log(2)
    y = 1+(np.arange(M)[:, None]+np.array([[1e-6, .5, 1-1e-6]])).ravel()/M; Fy = F(y); O3 = np.repeat(Om, 3); gap = (Fy-O3).min(); ratio = (Fy[O3 > 0]/O3[O3 > 0]).min()
    grid = np.concatenate([x[::3], np.linspace(.5, 1, 200), np.linspace(2, 2.6, 200), [-3, 0, 4, 10.]]); d = dHF(grid)
    X = np.linspace(.6, 2.4, 20001); intF = np.sum(F(X))*(X[1]-X[0])
    print(f'{kind:7s}: e_J={np.sqrt(e2[0][0]):.4f} mean={mean[0][0]:.4f} heavy={len(heavy)} (cells below 2^-18 left out at {tiny} places) max|c|={imax:.4f} s_J={sJ:.2e} | (4.4) {r44:.2f}<=2.83 (4.5) {r45:.2f} (4.7) {r47:.2f}'
          f' (4.8) w/|a|={r48:.2f}<=4 | #tau={len(tau)} (at resolution {res}) #tau+={len(plus)} mu/|beta|={mr:.3f}<=1 mu/|a|={mw:.2f}<=4 | min(Omega_1-<Omega>)={gap:.2e}, min ratio where Omega>0: {ratio:.2f} | min (HF)\'={d.min():.2f} max={d.max():.1f}'
          f' | intF/sum|a|^2={intF/np.sum(la**2):.2f} | far: (HF)\'(4)={d[-2]:.1e} [{time.time()-t0:.0f}s]')
if __name__ == '__main__':
    for kind in ('spikes', 'noise', 'jump', 'train'): run(kind)
