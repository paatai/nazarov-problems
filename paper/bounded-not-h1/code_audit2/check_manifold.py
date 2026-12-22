"""Audit 2: Theorems 1, 2, 3 and Lemma 4.1 on explicit indefinite diagonal operators.

H = R^N + R^N, A = diag(2^-k ; -2^-n), k,n = 0..N-1.  B(x,y) = (l(x) M y + l(y) M x)/2 with
l(x) = (p_0+q_0)/sqrt2 and M = (1/pi)(1/(i-j))_{i != j} in the interleaved order p_0,q_0,p_1,q_1,...
|M| <= 1 (Hilbert's inequality), so |B| <= 1; M couples all scales and both signs of A.
Solve x = U kappa + S(G(x)) by iteration, G(x) = L x + B(x,x), L = m M.
The convolutions with k_a are exact for forcing that is piecewise linear in t.
Evidence only.
"""
import numpy as np, sys
np.set_printoptions(precision=4, suppress=True)

def setup(N, ap=None, an=None):
    ap = 2.0**-np.arange(N) if ap is None else ap
    an = 2.0**-np.arange(N) if an is None else an
    order = [('p', k) for k in range(len(ap))]+[('n', k) for k in range(len(an))]
    pos = np.array([2*k if t == 'p' else 2*k+1 for t, k in order], float)
    d = pos[:, None]-pos[None, :]
    M = np.where(d != 0, 1/np.where(d == 0, 1, d), 0)/np.pi
    a = np.concatenate([ap, -an])
    l = np.zeros(len(a)); l[0] = l[len(ap)] = 1/np.sqrt(2)
    return a, M, l

def grid(amin, T=60.0, ratio=1.03):
    t0 = amin*1e-3
    n = int(np.ceil(np.log(T/t0)/np.log(ratio)))
    return np.concatenate([[0.0], t0*np.exp(np.linspace(0, np.log(T/t0), n+1))])

def Ssolve(a, t, f, kappa):
    """U kappa + S f for f (time x modes), piecewise linear f, f = 0 after the last point."""
    h = np.diff(t)[:, None]; pos = a > 0; x = np.zeros_like(f)
    aa = np.abs(a)[None, :]; r = h/aa
    e = np.exp(-r); one = -np.expm1(-r)
    phi = np.where(r < 1e-5, r/2-r*r/6, 1-one/r)       # weight of the increment
    x[0, pos] = kappa[pos]+f[0, pos]
    for j in range(len(t)-1):
        x[j+1, pos] = (e[j]*x[j]+one[j]*f[j]+(f[j+1]-f[j])*phi[j])[pos]
    neg = ~pos
    x[-1, neg] = f[-1, neg]
    for j in range(len(t)-2, -1, -1):
        x[j, neg] = (e[j]*x[j+1]+one[j]*f[j+1]+(f[j]-f[j+1])*phi[j])[neg]
    return x

def integ(t, y):
    return np.sum(np.diff(t)*(y[1:]+y[:-1])/2)

def seminorm2(t, x, s):
    hs = np.exp(np.linspace(np.log(t[1]*0.1), np.log(t[-1]), 260))
    v = []
    for h in hs:
        th = t+h
        xh = np.stack([np.interp(th, t, x[:, i], right=0.0) for i in range(x.shape[1])], 1)
        v.append(integ(t, np.sum((xh-x)**2, 1)))
    v = np.array(v)*2*hs**(-2*s)
    # tails: v ~ h^{2-2s} or h^{1-2s}.. near 0 is negligible; large h: |x(.+h)-x|^2 = |x|^2
    return np.sum(np.diff(np.log(hs))*(v[1:]+v[:-1])/2)+2*integ(t, np.sum(x**2, 1))*hs[-1]**(-2*s)/(2*s)

def run(N, beta, m=0.0, ap=None, an=None, kap=None, verbose=True):
    a, M, l = setup(N, ap, an); t = grid(np.abs(a).min())
    npos = np.sum(a > 0)
    kappa = np.zeros(len(a))
    kappa[:npos] = beta*np.sqrt(a[:npos]) if kap is None else kap
    G = lambda x: m*(x@M.T)+(x@l)[:, None]*(x@M.T)
    x = np.zeros((len(t), len(a)))
    for it in range(400):
        y = Ssolve(a, t, G(x), kappa)
        err = np.max(np.abs(y-x)); x = y
        if err < 1e-13: break
    return a, t, x, G(x), kappa, it, err

if __name__ == '__main__':
    print("Theorems 1 and 3: kappa = beta*sum a_k^{1/2} e_k, so |kappa|_{K_1}^2 = beta^2 N is unbounded in N")
    print("  N  m    beta  sup|x|  [x]_{3/4}  |x|_{L2}  |x'|_{L2}  lower   upper (6.2)  sup e^{ct}|x|/sup|x|  max t*int_t|x'|^2/bound(ii)")
    for m, beta in ((0.0, 0.05), (0.0, 0.2), (0.5, 0.05)):
        for N in (5, 10, 20, 40):
            a, t, x, f, kappa, it, err = run(N, beta, m)
            assert err < 1e-12
            nx = np.sqrt(np.sum(x**2, 1)); sup = nx.max(); gam = m+2*sup; assert gam < 1
            xp = (-x+f)/a; dx2 = integ(t, np.sum(xp**2, 1))
            K1 = np.sqrt(np.sum(kappa[a > 0]**2/a[a > 0]))
            lo, up = K1/np.sqrt(2)/(1+gam), K1/np.sqrt(2)/(1-gam)
            c = (1-gam)/np.abs(a).max()
            tail = np.concatenate([np.cumsum((np.diff(t)*(np.sum(xp[1:]**2, 1)+np.sum(xp[:-1]**2, 1))/2)[::-1])[::-1], [0]])
            b2 = np.max(t*tail)/(((1+gam)/(2*(1-gam)))**2*sup**2)
            b1 = integ(t, nx**2)/(np.abs(a).max()/(2*(1-gam))*sup**2)
            assert lo*(1-2e-3) <= np.sqrt(dx2) <= up*(1+2e-3) and b2 <= 1 and b1 <= 1
            print(" %3d %.1f %.2f  %.4f   %.4f     %.4f    %.4f    %.4f  %.4f       %.3f                 %.3f"
                  % (N, m, beta, sup, np.sqrt(seminorm2(t, x, .75)), np.sqrt(integ(t, nx**2)), np.sqrt(dx2), lo, up,
                     np.max(np.exp(c*t)*nx)/sup, b2))
    print("\nTheorem 2: spectrum of A_+ = {1,1/2,1/4} (eps = 1/4), A_- = -2^-n, random data")
    rng = np.random.default_rng(1)
    for N in (10, 20, 40):
        for r in range(3):
            kap = rng.normal(size=3)*0.1
            a, t, x, f, kappa, it, err = run(N, 0, 0.3, ap=2.0**-np.arange(3), an=2.0**-np.arange(N), kap=kap)
            nx = np.sqrt(np.sum(x**2, 1)); sup = nx.max(); gam = 0.3+2*sup; eps = .25
            if gam >= 1: continue
            xp = (-x+f)/a
            q1 = integ(t, nx**2)/(1/(2*(1-gam))*sup**2); q2 = integ(t, np.sum(xp**2, 1))/((1+gam)**2/(2*(1-gam)*eps)*sup**2)
            print("  N=%2d sup|x|=%.3f gamma=%.3f   int|x|^2/bound=%.3f   int|x'|^2/bound=%.3f" % (N, sup, gam, q1, q2))
            assert q1 <= 1 and q2 <= 1
