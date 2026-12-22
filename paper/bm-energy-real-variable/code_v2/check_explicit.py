# Curated by Paata Ivanisvili
# Version 2 of the paper, Section 6: the explicit majorant on one normalized block J = [1,2), |J| = 1, eta = 1 (evidence only).
# A_J = maximal heavy cells c with |c| >= 2^-n (n = 12), r_c = ell(x_c), measure mu_c by the recursion of Lemma 6.1,
# F = (1/log 2) sum_c int Phi((x-t)/r_c) dmu_c(t), Omega_1 = 1 + F.
# Checked: (6.7) slow variation, (6.8), r_c/4 <= ell <= 2 r_c on c, the sum over c of |c| r_c/(r_c^2+(x-x_c)^2), mass <= w(c) <= 4|c|,
# F + 2^-n >= <Omega>_I on the cells of length 2^-n, (HF)' >= -C, int F <= C sum |c| r_c.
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
    A = []; cov = np.zeros(M, bool)
    for i in range(D+1):
        for k in np.nonzero(w[i] >= 2.0**-i)[0]:
            r = slice(k*2**(D-i), (k+1)*2**(D-i))
            if not cov[r].any(): A.append((i, k)); cov[r] = True
            else: assert cov[r].all()
    cl = np.array([2.0**-i for i, k in A]); cc = np.array([1+(k+.5)*2.0**-i for i, k in A]); sJ = np.sum(cl**2)
    def ell(z):
        z = np.atleast_1d(z); out = np.zeros_like(z)
        for a, b in zip(np.array_split(cl, max(1, len(cl)//200)), np.array_split(cc, max(1, len(cl)//200))):
            out = np.maximum(out, np.max(a[:, None]*(1+np.abs(z[None, :]-b[:, None])/a[:, None])**-1.5, axis=0))
        return out
    rc = ell(cc); assert np.all(rc >= cl*(1-1e-12))
    q0 = np.array([-.5, -.25, 0, .25, .5]); on = np.array([ell(cc+q*cl)/rc for q in q0]); lo, hi = on.min(), on.max()
    gx = 1+np.arange(2*M+1)/(2*M); el = ell(gx)
    I, Jx = rng.integers(0, gx.size, 200000), rng.integers(0, gx.size, 200000); dd = np.abs(gx[I]-gx[Jx])
    slow = np.max(el[I]/np.maximum(el[Jx], el[Jx]**.4*dd**.6))
    xt = np.concatenate([gx[::37], cc[:200], [0.2, .8, .99, 2.01, 2.3, 4]])
    wide = np.concatenate([1-np.logspace(-6, 4, 4000)[::-1], gx, 2+np.logspace(-6, 4, 4000)]); ew = ell(wide); mw_ = .5*(wide[1:]+wide[:-1]); em = .5*(ew[1:]+ew[:-1]); dw = np.diff(wide)
    r66 = max(np.sum(em/(em**2+(a-mw_)**2)*dw) for a in xt)
    r69 = max(np.sum(cl*rc/(rc**2+(a-cc)**2)) for a in xt); s2 = np.sum(cl*rc)/sJ
    wmax = max(w[i][k]/2.0**-i for i, k in A)
    dens = np.zeros(M); recs = []; mr = 0; mm = 0
    for (i, k), r in zip(A, rc):
        q = 2**(D-i); V = mean[D][k*q:(k+1)*q]; mu = solve_tree(V)
        S = np.zeros(q); lev = mu.copy(); n = D-i
        for d in range(n+1): S += np.repeat(lev, 2**d); lev = lev[0::2]+lev[1::2] if lev.size > 1 else lev
        assert np.all(S >= V-1e-12) and np.all(np.abs(S-V)[mu > 1e-15] < 1e-10), (S-V).min()
        mr = max(mr, mu.sum()/w[i][k]); mm = max(mm, mu.sum()/2.0**-i)
        dens[k*q:(k+1)*q] = mu*M; recs.append((r, k*q, mu*M))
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
    y = 1+(np.arange(M)[:, None]+np.array([[1e-6, .5, 1-1e-6]])).ravel()/M; Fy = F(y); O3 = np.repeat(Om, 3); gap = (Fy+2.0**-D-O3).min()
    cv = np.repeat(cov, 3); ratio = (Fy[cv & (O3 > 0)]/O3[cv & (O3 > 0)]).min()
    grid = np.concatenate([x[::3], np.linspace(.5, 1, 200), np.linspace(2, 2.6, 200), [-3, 0, 4, 10.]]); d = dHF(grid)
    X = np.linspace(.4, 2.6, 24001); intF = np.sum(F(X))*(X[1]-X[0])
    print(f'{kind:7s}: e_J={np.sqrt(e2[0][0]):.4f} mean={mean[0][0]:.4f} #A={len(A)} max|c|={cl.max():.4f} s_J={sJ:.2e} max r_c/|c|={np.max(rc/cl):.0f} | (6.7) {slow:.2f}<=3 (6.8) {r66:.2f} ell/r_c on c in [{lo:.2f},{hi:.2f}] '
          f'sum |c|r_c/(r_c^2+..)={r69:.2f} sum|c|r_c/s_J={s2:.2f}<=16 | w/|c|={wmax:.2f}<=4 mu/w={mr:.2f}<=1 mu/|c|={mm:.2f} | min(F+2^-n-<Omega>)={gap:.1e}, ratio on A: {ratio:.2f} | min (HF)\'={d.min():.2f} max={d.max():.1f}'
          f' | intF/sum|c|r_c={intF/np.sum(cl*rc):.2f} | (HF)\'(4)={d[-2]:.1e} [{time.time()-t0:.0f}s]')
def families():
    """(6.9) for families of pairwise disjoint intervals with lengths on up to 45 dyadic scales that accumulate at 0"""
    worst = 0; big = 0; plain = 0
    for trial in range(400):
        m = rng.integers(0, 12); step = rng.integers(1, 4); I = np.arange(1, 46, step)
        l = 2.0**(-I-m-rng.integers(0, 3, I.size)); left = 2.0**-I; cen = left+l/2
        rc = np.max(l[:, None]*(1+np.abs(cen[None, :]-cen[:, None])/l[:, None])**-1.5, axis=0)
        z = np.concatenate([[0.0], cen, -left, left*.7, 3*left])[:, None]
        worst = max(worst, np.max(np.sum(l*rc/(rc**2+(z-cen)**2), axis=1))); plain = max(plain, np.max(np.sum(l*l/(l**2+(z-cen)**2), axis=1)))
        big = max(big, np.max(rc/l))
    print(f'accumulating families: sum |c| r_c/(r_c^2+(x-x_c)^2) <= {worst:.2f}, the same sum with |c| instead of r_c: {plain:.1f}; max r_c/|c| = {big:.1e}')
if __name__ == '__main__':
    for kind in ('spikes', 'noise', 'jump', 'train'): run(kind)
    families()
