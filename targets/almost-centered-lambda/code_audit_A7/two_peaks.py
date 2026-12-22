# Curated by Paata Ivanisvili
"""Attack on the theorem of constructor_A7.md with functions that have two peaks, n = 4, 5 (and 3), p = n/(n-2).  Evidence only.
f(x) = sum_i a_i |x - y_i|^(2-n) phi_i(log|x - y_i|), y_1 = e_1, y_2 = -e_1.  The mean of f over a ball is the sum of two means of radial functions; these are tabulated
(exact weights in the radial variable, bilinear interpolation of the smooth normalized table).  M_lambda f(x) = sup over radii and over centres x + r v, |v| in {0, lambda/2, lambda},
v in the half-plane through the axis and x.  The integral of F^p - f^p is taken in polar coordinates about the nearer peak.  A finite set of radii and shifts gives F from below, so the gain is not overestimated."""
import numpy as np, sys, time
from scipy.optimize import minimize
from radial_minimize_n import cellweights
rng = np.random.default_rng(5)

class Tables:
    def __init__(self, n, dl=.05, lo=-26.0, hi=14.0):
        self.n, self.dl, self.x = n, dl, np.arange(int(round((hi - lo)/dl)) + 1)*dl + lo; N = len(self.x)
        self.lr = np.concatenate([np.arange(-3.6, -.5, .1), np.arange(-.5, .5, .025), np.arange(.5, 3.0, .1), np.arange(3.0, 9.1, .5)])   # log(r/alpha)
        a, b = int(9.6/dl), int(9.4/dl); edges = (np.arange(-a, b + 1) - .5)*dl; self.size = 2*N + a + b
        K = np.array([cellweights(n, 1.0, np.exp(q), edges) for q in self.lr]); L = np.zeros((len(K), self.size))
        for m in range(K.shape[1]): L[:, (m - a) % self.size] += K[:, m]
        self.KFc = np.conj(np.fft.rfft(L, axis=1)); self.N = N
    def table(self, phi):           # alpha^(n-2) * mean over B(alpha e, r) of |z|^(2-n) phi(log|z|); rows: log(r/alpha), columns: log alpha
        return np.fft.irfft(np.fft.rfft(phi, self.size)[None, :]*self.KFc, self.size, axis=1)[:, :self.N]
    def mean(self, T, al, r):
        la = np.log(np.maximum(al, 1e-12)); la = np.maximum(la, np.log(r) - 9.0); u = np.clip((la - self.x[0])/self.dl, 0, self.N - 1.001); i = u.astype(int); u -= i
        q = np.clip(np.log(r) - la, self.lr[0], self.lr[-1] - 1e-9); j = np.searchsorted(self.lr, q, 'right') - 1; j = np.minimum(j, len(self.lr) - 2); w = (q - self.lr[j])/(self.lr[j + 1] - self.lr[j])
        return np.exp((2 - self.n)*la)*((1 - w)*((1 - u)*T[j, i] + u*T[j, i + 1]) + w*((1 - u)*T[j + 1, i] + u*T[j + 1, i + 1]))
    def value(self, phi, al): return al**(2.0 - self.n)*np.interp(np.log(al), self.x, phi, left=0, right=0)

def profile(x, a, g1, g2, ls, lR, w):
    """flux: a at |z| = 1, growth exponents g1 for |z| < 1 and g2 for |z| > 1, constant function f inside |z| < exp(ls), cut off outside exp(lR) (width w)"""
    e = np.where(x < 0, g1*x, g2*x); e = np.where(x < ls, g1*min(ls, 0) + g2*max(ls, 0) + (N0 - 2)*(x - ls), e)
    return a*np.exp(e)*np.exp(-np.maximum(x - lR, 0)/w)*(x < lR + 12*w)

def gain(tb, lam, phis, lmin, lmax, nl=70, nt=16, both=True, nr=30, npsi=8):
    """returns (int F^p - f^p, int f^p), the integrals over lmin < log(distance to the nearer peak) < lmax"""
    n = tb.n; p = n/(n - 2); Ts = [tb.table(f) for f in phis]; pos = (1.0, -1.0)
    gt, gw = np.polynomial.legendre.leggauss(nt); th = (gt + 1)*np.pi/2; wt = gw*np.pi/2*np.sin(th)**(n - 2)
    l = lmin + (np.arange(nl) + .5)*(lmax - lmin)/nl; dl = (lmax - lmin)/nl; tot = np.zeros(2)
    rr = np.exp(np.concatenate([np.linspace(-3.0, -.3, 8), np.linspace(-.2, .5, nr - 14), np.linspace(.7, 2.6, 6)]))
    psi = np.linspace(0, 2*np.pi, npsi, endpoint=False); V = [(0, 0)] + [(c*lam*np.cos(t), c*lam*np.sin(t)) for c in (.5, 1) for t in psi]
    for k in ((0, 1) if both else (0,)):
        R = np.exp(l)[:, None]; X = pos[k] + R*np.cos(th); Y = R*np.sin(th); near = (X > 0) if k == 0 else (X < 0)
        f = sum(tb.value(phis[i], np.hypot(X - pos[i], Y)) for i in range(2)); F = f.copy(); dist = np.broadcast_to(R, X.shape)
        for q in rr:
            r = q*dist
            for v in V:
                x1, y1 = X + r*v[0]*np.sign(pos[k]), np.abs(Y + r*v[1]); F = np.maximum(F, sum(tb.mean(Ts[i], np.hypot(x1 - pos[i], y1), r) for i in range(2)))
        meas = near*R**n*wt*dl; tot += (np.sum((F**p - f**p)*meas), np.sum(f**p*meas))
    return tot

def J(tb, lam, par, two=True, **kw):
    """par = (g1, g2, -ls, lR, log a2/a1) with g in units of lambda"""
    g1, g2, L, lR, la = par; x = tb.x
    ph = [profile(x, 1.0, g1*lam, g2*lam, -L, lR, .15), profile(x, np.exp(la) if two else 0.0, g1*lam, g2*lam, -L, lR, .15)]
    a, b = gain(tb, lam, ph, -L - 3.0, lR + 3.0, both=(la != 0 or not two), **kw); return a/b/lam

if __name__ == "__main__":
    for n in [int(q) for q in sys.argv[1].split(',')]:
        global N0; N0 = n; tb = Tables(n)
        for g in (0.,):      # control: superharmonic functions, lambda = 0: the gain must vanish away from the cut-off
            ph = [profile(tb.x, 1., 0, 0, -3., 12., .15), profile(tb.x, .4, 0, 0, -3., 12., .15)]; a, b = gain(tb, 0.0, ph, -6.0, 6.0); print(f"n={n} control, two superharmonic peaks, lambda=0: relative gain {a/b:.1e}", flush=True)
        for lam in [float(q) for q in sys.argv[2].split(',')]:
            t0 = time.time(); best = {}
            for two in (False, True):
                res = []
                for s in range(int(sys.argv[3])):
                    p0 = np.array([rng.uniform(2, 14), rng.uniform(2, 14), min(rng.uniform(.3, 2.)/lam/6, 18), min(rng.uniform(.3, 2.)/lam/6, 9), rng.choice([0, 0, -1, -3])*1.0])
                    if two and s == 0 and False in best: p0[:4] = best[False][1][:4]; p0[4] = 0.
                    fun = lambda q: J(tb, lam, (abs(q[0]), abs(q[1]), np.clip(abs(q[2]), 0, 20), np.clip(q[3], -2, 10), min(q[4], 0.) if p0[4] != 0 else 0.), two)
                    o = minimize(fun, p0, method='Nelder-Mead', options=dict(maxfev=int(sys.argv[4]), xatol=.02, fatol=1e-3, initial_simplex=np.vstack([p0] + [p0 + np.eye(5)[i]*(3, 3, 2, 1.5, -.7 if p0[4] else 0.)[i] for i in range(5)])))
                    res.append((o.fun, o.x))
                best[two] = min(res, key=lambda z: z[0])
            q1, q2 = best[False], best[True]
            print(f"n={n} lambda={lam:.3f}: one peak min J/lambda={q1[0]:.3f} (growth {abs(q1[1][0]):.1f}, {abs(q1[1][1]):.1f} lambda; log-range {abs(q1[1][2]):.1f}+{q1[1][3]:.1f});  two peaks min J/lambda={q2[0]:.3f} "
                  + f"(growth {abs(q2[1][0]):.1f}, {abs(q2[1][1]):.1f} lambda; log-range {abs(q2[1][2]):.1f}+{q2[1][3]:.1f}; ratio of fluxes {np.exp(min(q2[1][4], 0)):.2f});  {time.time() - t0:.0f} s", flush=True)
