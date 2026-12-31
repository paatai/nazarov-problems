# Curated by Paata Ivanisvili
# Theorem 1delta: E_delta, zeta_delta, B_delta (own implementation) against the largest solution of the constraints (4.8) for given S (solver lcp.py), delta = d(S).  S an interval: equality for B_0 expected.
import math, sys, time, numpy as np
from martin import Martin
from defect import mu, mk
from lcp import solve
from bound import logcot
class E:                                            # E_delta(y;tau) for hull lengths h1, M, distances X, g
    def __init__(s, delta, h1, M, X, g, m=260):
        D = h1-M; s.g, s.M, s.cap = g, M, math.sqrt((X+h1)/(X+M))*(g+M); v = (np.arange(m)+.5)/m*math.sqrt(g+M); s.w = 2*v*math.sqrt(g+M)/m; a = v*v; s.mu = np.array([mu(delta, 1+2*(x+X-g)/D) if D > 1e-12 else 1. for x in a])
    def __call__(s, y): return np.minimum((np.minimum(np.atleast_1d(y)[:, None], s.mu)*s.w).sum(1), s.cap)
    def zeta(s, tau):
        lo, hi = 1e-6, s.cap/(s.g+tau)*1.0001; ys = np.linspace(lo, hi, 4001); ok = np.flatnonzero(s(ys) >= (s.g+tau)*ys); return float(ys[ok[-1]])
    def B(s, tau):                                  # the integral is concave in e (E_delta is concave): ternary search
        z = s.zeta(tau); ph = (np.arange(400)+.5)*np.pi/800; sn = np.sin(ph); I = lambda e: float((s(2*e*sn)/sn-2*e*(s.g+tau)).sum()*np.pi/800); lo, hi = 0., z/2
        for _ in range(60):
            p, q = lo+(hi-lo)/3, hi-(hi-lo)/3; lo, hi = (p, hi) if I(p) < I(q) else (lo, q)
        return max(I((lo+hi)/2), I(z/2))/math.pi
def lcp(S, h1, M, X, g, tau, h): m = sum(q-p for p, q in S); W = min(.55*m*math.sqrt((X+h1)/(X+M))*(g+M)/(g+tau)+.1, 6.); x, hh, inS, w, act = solve(S, h1, M, X, g, tau, h, W); ms = inS.sum()*hh; return ((act | inS).sum()*hh)/ms, w.max()/ms
if __name__ == '__main__':
    rng = np.random.default_rng(5)
    for h1, M, X, g, tau in ((1., .3, .2, .2, 0.), (1., .05, .1, .1, 0.), (.8, .3, .5, .15, .1), (1., .43, 1/3, 1/3, 0.)):
        e = E(0., h1, M, X, g); z, w = lcp([(0., 1.)], h1, M, X, g, tau, .002); V = math.sqrt((X+h1)/(X+M)); print(f'S = interval, h1={h1} M={M} X={X:.3f} g={g:.3f} tau={tau}: max w = {w:.5f}, B_0 = {e.B(tau):.5f} (old bound {V*(g+M)/math.pi*logcot(math.pi*(g+tau)/(4*(g+M))):.5f}); |Z| = {z:.4f} <= zeta_0 = {e.zeta(tau):.4f}', flush=True)
    M, g = .43, 1/3; print('remark (2): 2B/M for delta = 0, .05, .1, 1:', [round(2*E(d, 1., M, g, g).B(0.)/M, 3) for d in (0., .05, .1, 1.)], '; Corollary 2:', round(2*math.sqrt((g+1)*(g+M))/math.pi*logcot(math.pi*g/(4*(g+M)))/M, 3))
    print('remark (1): zeta_delta(0)/mu_delta(1+2g/h1) for M = 1e-3, g = .2, delta = 0, .1, 1:', [round(E(d, 1., 1e-3, .2, .2).zeta(0.)/mu(d, 1.4), 4) for d in (0., .1, 1.)])
    a = b = (0,); t0 = time.time()
    while time.time()-t0 < float(sys.argv[1]):
        h1 = float(rng.uniform(.4, 1)); M = h1*float(np.exp(rng.uniform(-3, 0))); g = float(np.exp(rng.uniform(-2.3, .3))); X = g*float(np.exp(rng.uniform(0, 1.2))) if rng.random() < .5 else g; tau = M*float(rng.uniform(0, .8)) if rng.random() < .4 else 0.
        n = int(rng.integers(2, 6)); l = np.exp(rng.uniform(-3, 0, n)); l[0] *= float(np.exp(rng.uniform(0, 3))); S = mk(l, np.exp(rng.uniform(-4, .3, n-1)))
        if S[-1][1] > 3: continue
        d = max(1-2*Martin(S).max(), 0.); e = E(d, h1, M, X, g); z, w = lcp(S, h1, M, X, g, tau, .006); P = (round(d, 3), n, round(h1, 2), round(M, 3), round(X, 3), round(g, 3), round(tau, 3)); a = max(a, (z/e.zeta(tau),)+P); b = max(b, (w/e.B(tau),)+P)
    print(f'random S, 2 to 5 components: largest |Z|/zeta_d = {a[0]:.4f} at (d, n, h1, M, X, g, tau) = {a[1:]}; largest max w/B_d = {b[0]:.4f} at {b[1:]}')
