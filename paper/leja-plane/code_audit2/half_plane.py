# Curated by Paata Ivanisvili
# Paper audit 2 of leja-plane, Section 5.
#  (1) (F1)-(F6) for Phi_{a,b} on dense random samples, critical ranges included;
#  (2) Lemma 5.4 (kept nodes): sum over a dense hyperbolic net, for ratios a/b between 2^-14 and 2^14;
#  (3) Lemma 5.5: angles of the target intervals;  Lemma 5.6: costs of the events against log R + log 9;
#  (4) the whole switching procedure for tau-Leja sequences of the closed disc with nodes in the open disc.
import numpy as np
np.seterr(divide='ignore')
rng = np.random.default_rng(5)
lam = 0.24565978
EL = np.exp(-lam)

def Phi(a, b, z):
    r = np.abs(z)
    with np.errstate(divide='ignore'):
        return b/(a+b)*np.log(np.abs(z+a)/r)+a/(a+b)*np.log(np.abs(z-b)/r)

def lemma_F(N=4_000_000):
    b = np.ones(N); a = np.exp(rng.uniform(-9, 9, N)); M = np.maximum(a, b); m = np.minimum(a, b)
    x = np.where(rng.random(N) < .5, EL*b*np.exp(rng.exponential(2, N)), -EL*a*np.exp(rng.exponential(2, N)))
    f1 = np.nanmax(Phi(a, b, x+0j))
    r = np.exp(rng.uniform(-12, 12, N)); t = rng.uniform(0, np.pi, N); z = r*np.exp(1j*t)
    f2 = np.nanmax(Phi(a, b, z)-np.log1p(2*m/r))
    r3 = 8*M*np.exp(rng.exponential(1, N)); z = r3*np.exp(1j*t); p = Phi(a, b, z)
    q = r3**2/(a*b); acc = q < 1e11                       # rounding error of Phi times q below 1e-4
    f3 = np.nanmax((p*q)[acc]); k = acc & ((t <= .73) | (t >= np.pi-.73)); f3b = np.nanmax((p*q)[k])
    a4 = 64*np.exp(rng.exponential(1.5, N)); r4 = np.exp(rng.uniform(np.log(8), np.log(a4/8+1e-12))); t4 = rng.uniform(0, np.pi/3, N)
    f4 = np.nanmax(Phi(a4, b, r4*np.exp(1j*t4))*(a4+b)/b)
    z5 = 1+.2*np.sqrt(rng.random(N))*np.exp(1j*rng.uniform(0, np.pi, N)); f5 = np.nanmax(Phi(a, b, z5)*(a+b)/a)
    s = np.minimum(np.minimum(np.abs(x), np.abs(x-b)), np.abs(x+a)); y = s*rng.random(N)/2
    f6 = np.nanmax(Phi(a, b, x+1j*y)*s**2/y**2)
    print('(F1) max Phi on the real set: %.3e  (<= 0)' % f1)
    print('(F2) max Phi-log(1+2m/r): %.3e  (<= 0)' % f2)
    print('(F3) max Phi r^2/(ab): %.4f (<= 1), and %.5f for t<=0.73 or t>=pi-0.73 (<= 0)' % (f3, f3b))
    print('(F4) max Phi (a+b)/b: %.4f (< 0)' % f4)
    print('(F5) max Phi (a+b)/a: %.4f (<= 0)' % f5)
    print('(F6) max Phi s^2/y^2: %.4f (<= 4 stated, <= 1 proved)' % f6)

def kept_sum(a, b, eps=.5):
    """Hyperbolic net: rows y=e^{eps k}, spacing eps*y. Number of points in a unit ball is bounded."""
    M, m = max(a, b), min(a, b); tot = 0.
    for k in range(int(np.floor(np.log(m*1e-7)/eps)), int(np.ceil(np.log(M*4e3)/eps))):
        y = np.exp(eps*k)
        X = M*2e3 if y > M/50 else 9*M
        nmax = 400_000
        h = eps*y
        if 2*X/h > nmax:
            # near the real axis: sample the row and rescale
            x = rng.uniform(-X, X, nmax); w = 2*X/h/nmax
        else:
            x = np.arange(-X, X, h); w = 1.
        z = x+1j*y; r = np.abs(z); t = np.angle(z)
        ok = ((t <= np.pi/3) & (r > .9*b)) | ((t >= 2*np.pi/3) & (r > .9*a)) | ((t > np.pi/3) & (t < 2*np.pi/3) & (r > M))
        p = Phi(a, b, z[ok]); tot += w*p[p > 0].sum()
    return tot

def angles(N=1_000_000):
    t = rng.uniform(1e-4, np.pi/3, N); z = np.exp(1j*t)
    ang = lambda z, u, v: np.angle((v-z)/(u-z))
    s2 = np.abs(ang(z, 1/8, 5*z.real/4)).min(); rr = np.abs(ang(z, 1/8, 1.05)).min()
    t = rng.uniform(np.pi/3, 2*np.pi/3, N); z = np.exp(1j*t); u = np.abs(ang(z, 1/8, 1/2)).min()
    t = rng.uniform(np.pi/3, np.pi-1e-4, N); z = np.exp(1j*t); s3 = np.abs(ang(z, -4, -1/8)).min()
    print('Lemma 5.5: smallest angles (S2) %.4f (>0.4), (R) %.4f (>0.4), (U) %.4f (>0.19), (S3),(S4) %.4f (>0.6); pi/100 = %.4f' % (s2, rr, u, s3, np.pi/100))

# ---------- tau-Leja sequences of the closed disc and the full switching procedure
Tgrid = np.exp(2j*np.pi*(np.arange(20000)+.5)/20000)

def leja_disc(n, tau, x0, inside, mode):
    """random tau-Leja sequence of the closed disc; with probability `inside` a point of the open disc is taken."""
    x = np.zeros(n, complex); x[0] = x0
    lw = np.log(np.abs(Tgrid-x0))
    for m in range(1, n):
        top = lw.max(); thr = top+np.log(tau); done = False
        if tau < 1 and rng.random() < inside:
            for _ in range(200):
                d = np.exp(rng.uniform(-3*np.log(n+1)-1, 0)); c = (1-d)*np.exp(2j*np.pi*rng.random())
                if np.sum(np.log(np.abs(c-x[:m]))) >= thr: done = True; break
        if not done:
            if tau == 1 or mode == 'max': c = Tgrid[np.argmax(lw)]
            else: c = Tgrid[rng.choice(np.flatnonzero(lw >= thr))]
        x[m] = c; lw = lw+np.log(np.abs(Tgrid-c))
    return x

def procedure(x, tau, y0, k):
    """Runs (S1)-(S4), (R), (L), (U), (K); returns E, sum of kept costs, sum of event costs, max(cost-log R)."""
    n = len(x); LT = np.cumsum(np.log(np.abs(Tgrid[None, :]-x[:, None])), axis=0)
    lwn = LT[n-1]; zeta = Tgrid[np.argmax(lwn)]
    dd = [abs(y0-x[j]) for j in range(n) if j != k]; d = min(dd)
    cand = -y0*np.exp(1j*np.linspace(-3.9/n, 3.9/n, 4001))
    good = (np.abs(cand-zeta) >= n**-2.) & (np.min(np.abs(cand[None, :]-x[:, None]), axis=0) >= n**-2.)
    p = cand[np.flatnonzero(good)[0]]
    f = lambda z: abs(y0-p)*(z-y0)/(z-p)
    g = f(np.array([0j]))[0]
    a1 = f(np.array([y0*np.exp(.3j)]))[0]; ph = np.exp(-1j*np.angle(a1))
    if (ph*g).imag < 0: ph = -ph
    phi = lambda z: ph*f(z)
    z = phi(x); TR = phi(Tgrid).real; xs = phi(np.array([zeta]))[0].real
    assert np.all(z.imag > -1e-6)
    state = [xs]; E = 0; kept = 0.; ev = 0.; worst = -9.; nk = 0; miss = 0
    for j in range(n-1, -1, -1):
        if j == k: continue
        zz = z[j]; onT = abs(abs(x[j])-1) < 1e-12
        if onT: zz = complex(zz.real, 0.)
        def pick(lo, hi):
            nonlocal miss
            if onT and lo < zz.real < hi: return zz.real
            ok = (TR > lo) & (TR < hi)
            if j >= 1: ok &= LT[j-1] >= LT[j-1].max()+100*np.log(tau)
            c = TR[ok]
            if len(c) == 0: miss += 1; return (lo+hi)/2
            return c[rng.integers(len(c))]
        r, t = abs(zz), np.angle(zz)
        if len(state) == 1:
            q = state[0]; sg = 1 if q > 0 else -1; b = abs(q)
            if sg < 0: xx, tt = -zz.real, np.pi-t
            else: xx, tt = zz.real, t
            cost = np.log(abs(zz-q)/r) if zz != q else -np.inf
            tgt = lambda lo, hi: pick(lo, hi) if sg > 0 else -pick(-hi, -lo)
            if xx >= b/2: assert cost <= 1e-9; kept += min(cost, 0); continue
            E += 1
            if tt <= np.pi/3: b1 = tgt(r/8, 5*xx/4); R = b/b1; state = [sg*b1]
            elif r >= b/8: a1_ = -tgt(-4*r, -r/8); R = 1.; state = [-a1_, b] if sg > 0 else [-b, a1_]
            else: a1_ = -tgt(-4*r, -r/8); R = b/a1_; state = [-sg*a1_]
        else:
            a, b = -state[0], state[1]; M = max(a, b); cost = Phi(a, b, np.array([zz]))[0]
            if t <= np.pi/3 and r <= .9*b: b1 = pick(r/8, 1.05*r); R = b/b1; state = [-a, b1]
            elif t >= 2*np.pi/3 and r <= .9*a: a1_ = -pick(-1.05*r, -r/8); R = a/a1_; state = [-a1_, b]
            elif np.pi/3 < t < 2*np.pi/3 and r <= M:
                R = 1.; na, nb = a, b
                if b >= r: nb = pick(r/8, r/2); R *= b/nb
                if a >= r: na = -pick(-r/2, -r/8); R *= a/na
                state = [-na, nb]
            else:
                kept += max(cost, 0); nk += 1; continue
            E += 1
        assert R >= 1-1e-9
        ev += cost if cost > -50 else 0; worst = max(worst, cost-np.log(R))
    return E, kept, ev, worst, np.log(4*n/d), miss, lwn.max()-sum(np.log(dd))

if __name__ == '__main__':
    lemma_F()
    print('Lemma 5.4, net with spacing 1/2: sum of the positive parts of Phi for a/b = 2^k')
    print('  ', ', '.join('%d: %.1f' % (k, kept_sum(2.**k, 1.)) for k in range(-14, 15, 2)))
    angles()
    print('switching procedure: tau, n, nodes in D, max E/log(4n/d), max sum of kept positive costs/(E+1), max(cost-log R) in Lemma 5.6 (<= log 9 = %.3f), max log(||w_n||/|P(y0)|)/log(4n/d), missing targets' % np.log(9))
    for tau in (1., .9, .5, .1, .01):
        for n in (20, 80, 240):
            res = []; inn = 0
            for rep in range(6):
                x0 = [1., 0j, .7*np.exp(1j), .999, .3j, np.exp(2j)][rep]
                x = leja_disc(n, tau, x0, .7, 'rand'); inn = max(inn, int(np.sum(np.abs(x) < 1-1e-12)))
                for _ in range(8):
                    k = None if rng.random() < .3 else int(rng.integers(n))
                    y0 = np.exp(2j*np.pi*rng.random()) if (k is None or rng.random() < .4) else x[k]/max(abs(x[k]), 1e-9)
                    if abs(abs(y0)-1) > 1e-6: y0 = 1j
                    if min(abs(y0-x[j]) for j in range(n) if j != k) < 1e-9: continue
                    res.append(procedure(x, tau, y0, k))
            A = np.array(res)
            print('  %.2f %4d %4d   %.2f   %.3f   %.3f   %.3f   %d' % (tau, n, inn, (A[:, 0]/A[:, 4]).max(), (A[:, 1]/(A[:, 0]+1)).max(), A[:, 3].max(), (A[:, 6]/A[:, 4]).max(), A[:, 5].sum()))
