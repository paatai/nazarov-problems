# Curated by Paata Ivanisvili
# Own test of Lemmas 9.2, 9.3 (mps-critical-length, version 2), written from the text of the paper only.
import numpy as np
from scipy.special import gammaln
rng = np.random.default_rng(2212)
def Phi_log(y, q, g):
    """log|Phi(y)| from the product formula with quotients of reciprocal Gamma functions; h = 1/Gamma.
    log|h(x)| = -gammaln(x); used in the form sin * prod h(y-q+g)/h(y-q+1) with reflection for y < q."""
    y = np.asarray(y, float); L = np.log(np.abs(np.sin(np.pi*(q[-1]-y)))/np.pi)
    for qi, gi in zip(q, g):
        with np.errstate(all='ignore'):
            L += -gammaln(y-qi+gi)+gammaln(y-qi+1)      # gammaln = log|Gamma| for negative arguments too
    return L
def zeros_near(y, q, g):
    """distance from y to Z, computed from the definition of Z"""
    y = np.asarray(y, float); best = np.full(y.shape, np.inf)
    f = lambda p, lo, hi: np.minimum(np.abs(y-np.clip(p+np.floor(y-p), lo, hi)), np.abs(y-np.clip(p+np.ceil(y-p), lo, hi)))
    best = np.minimum(best, f(q[0]-g[0], -np.inf, q[0]-g[0]))
    best = np.minimum(best, f(q[-1], q[-1], np.inf))
    for i in range(len(q)-1):
        best = np.minimum(best, f(q[i], q[i], q[i+1]-g[i+1]))
    return best
# Lemma 9.2 with arbitrary junctions
worst = [np.inf, -np.inf]
for trial in range(300):
    n = rng.integers(1, 9); g = rng.uniform(0.25, 1.5, n); q = [rng.uniform(-5, 5)]
    for i in range(1, n):
        m = rng.integers(0, 30)
        while m+g[i] < 1: m += 1
        q.append(q[-1]+g[i]+m)
    q = np.array(q); s = 1-g
    y = np.concatenate([rng.uniform(q[0]-40, q[-1]+40, 400), (q[:, None]+rng.uniform(-2, 2, (1, 60))).ravel()])
    d = zeros_near(y, q, g); ok = d > 1e-6; y = y[ok]; d = d[ok]
    S = max(np.sum(1/(1+np.abs(y[:, None]-q[None])), 1).max(), 1)
    r = Phi_log(y, q, g)-np.log(d)-(np.log1p(np.abs(y[:, None]-q[None]))*s[None]).sum(1)
    worst[0] = min(worst[0], r.min()/S); worst[1] = max(worst[1], r.max()/S)
print('Lemma 9.2: log(ratio)/sup-sum in [%.3f, %.3f] over 300 random junction sets' % tuple(worst))
# Lemma 9.3
def build(p, gs, first, k, kappa):
    rho = (1+kappa)**0.25; t = []
    for a, gi in zip(p, gs): t += [(a/rho, -(1-gi)/2), (a*rho, -(1-gi)/2)]
    for h in (0, 1):
        lo, hi = rho**h*2.0**k, rho**(h+1)*2.0**k
        if not any(lo <= x < hi for x, _ in t): tau = lo; break
    else: raise ValueError('no free interval')
    t += [(tau*rho**(l/9), -0.25) for l in range(1, 9)]; t.sort()
    ref = p[0]-gs[0] if len(p) else first           # a zero: -t1' must lie in the same coset
    q = []; g = []
    for x, sg in t:
        tt = x+((-ref-x) % 1.0)                     # tt in [x,x+1), -tt = ref mod 1
        q.append(-tt); g.append(1-sg); ref = -tt-(1-sg)
    return np.array(q[::-1]+list(p)), np.array(g[::-1]+list(gs))
for kappa in (1.0, 0.5):
  for s in (3, 10, 25):
    k0 = 9 if kappa == 1 else 14
    p = []; gs = []; prev = 2.0**k0+rng.random(); base = prev
    for i in range(1, s):
        base = max(base, prev)*(1+kappa)*(1+0.0*rng.random())+2
        jump = 0.5 if i % 2 else rng.random()
        g0 = jump if jump > 0.25 else jump+1        # in (1/4,5/4]
        m = np.ceil(base-prev-g0); pi = prev+m+g0; p.append(pi); gs.append(g0); prev = pi; base = pi
    res = []
    top = np.log2(p[-1])
    for k in range(k0, int(top)+3, max(1, int((top-k0)//6))):
        q, g = build(p, gs, 2.0**k0, k, kappa); assert np.all(np.diff(q) >= 1)
        m = q[1:]-g[1:]-q[:-1]; assert np.all(np.abs(m-np.round(m)) < 1e-3*np.maximum(1, np.abs(q[1:])*1e-9)+1e-6) and np.all(m > -1e-6)
        sg = 1-g
        y = np.concatenate([rng.uniform(-2.0**(k+3), 2.0**(k+3), 3000), np.sign(rng.uniform(-1, 1, 6000))*2.0**rng.uniform(0, top+4, 6000),
                            (q[:, None]+np.concatenate([-np.logspace(-0.5, np.log10(2.0**min(k, 30)), 40), np.logspace(-0.5, np.log10(2.0**min(k, 30)), 40)])[None]).ravel()])
        P = k*np.log(4)+(np.log1p(np.abs(y[:, None]-q[None]))*sg[None]).sum(1)      # log Pi(y)
        D = np.abs(y[:, None]-q[None]); i = D.argmin(1); d = 1+np.minimum(np.abs(y), D.min(1))
        W = sg[i]*np.log(d/(1+np.abs(y)))-2*np.log1p(np.abs(y)/2.0**k)
        res.append((np.min(P-W), np.max(P-W)))
    res = np.array(res); print('Lemma 9.3 kappa=%.1f s=%2d: log(Pi/(w(1+2^-k|y|)^-2)) in [%.2f, %.2f] over %d values of k' % (kappa, s, res[:, 0].min(), res[:, 1].max(), len(res)))
