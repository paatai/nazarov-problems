# Curated by Paata Ivanisvili
# Own implementation of mu_delta(c), E_delta, zeta_delta, B_delta (DEFECT_FINAL_D.md) and the test of Lemma 8delta.
import math, functools, numpy as np
from martin import Martin
def mu(delta, c):                                   # mu_delta(c) = omega_1/u, int_{omega_c}^{omega_1} R = u-1, u = 1/(1-delta)
    if c == math.inf: return 1.
    al = 2/math.pi*math.acos(1/c)
    if delta >= 1: return 1/al
    wc = c/math.sqrt(c*c-1); u = 1/(1-delta)
    if delta <= 0: return wc
    top = math.sqrt(2*(u/al+2)+1); v = np.linspace(0, top, 20001); om = wc+v*v; R = 2/math.pi*np.arccos(np.minimum(om/np.sqrt(om*om-1)/c, 1.)); f = R*2*v; I = np.concatenate([[0], np.cumsum((f[1:]+f[:-1])/2)*(v[1]-v[0])]); return float(np.interp(u-1, I, om))/u
def level(S, c, M=None):                            # |{x not in S: X_S(x) >= c}|
    M = M or Martin(S); X = lambda x: float(M.X([x])[0]); L = S[-1][1]-S[0][0]; tot = 0.
    def end(e, sg, far):
        lo, hi = 1e-13*L, far
        if X(e+sg*hi) >= c: return hi
        for _ in range(60): m = math.sqrt(lo*hi); lo, hi = (m, hi) if X(e+sg*m) >= c else (lo, m)
        return math.sqrt(lo*hi)
    tot += end(S[-1][1], 1, 1e4*L)+end(S[0][0], -1, 1e4*L)
    for (a, b), (p, q) in zip(S, S[1:]):
        g = p-b; lo, hi = b+1e-9*g, p-1e-9*g
        for _ in range(80):                         # minimum of the convex function X on the gap
            m1, m2 = lo+(hi-lo)*.382, lo+(hi-lo)*.618; lo, hi = (lo, m2) if X(m1) < X(m2) else (m1, hi)
        x0 = (lo+hi)/2; tot += g if X(x0) >= c else end(b, 1, x0-b)+end(p, -1, p-x0)
    return tot
def mk(l, g): l = np.array(l, float); l = l/l.sum(); S = []; y = 0.; [S.append((y+(float(g[i-1]) if i else 0.), (y := y+(float(g[i-1]) if i else 0.)+float(l[i])))) for i in range(len(l))]; return S
if __name__ == '__main__':
    print('table: g/h, V, mu for delta = 0, .05, .1, .2, .3, 1:')
    for x in (1/3, 1, 2, 5): print('  ', round(x, 3), round(math.sqrt(1+1/x), 2), [round(mu(d, 1+2*x), 3) for d in (0, .05, .1, .2, .3, 1)])
    rng = np.random.default_rng(3); best = (0,)
    def ratio(l, g, c): S = mk(l, g); M = Martin(S); d = 1-2*M.max(); return (1+level(S, c, M))/mu(max(d, 0.), c), d
    print('interval:', [round(ratio([1.], [], c)[0], 6) for c in (1.05, 1.5, 3, 10)])
    for it in range(1500):
        n = int(rng.integers(2, 8)); l = np.exp(rng.uniform(-5, 0, n)); g = np.exp(rng.uniform(-7, 1.5, n-1)); c = 1+float(np.exp(rng.uniform(-4, 2.5))); r, d = ratio(l, g, c)
        if r > best[0]: best = (r, d, c, l, g)
    print(f'Lemma 8delta: 1500 random S (2 to 7 components), random c: largest measure/mu = {best[0]:.5f} (d = {best[1]:.4f}, c = {best[2]:.3f}, n = {len(best[3])})')
    top = []
    for start in range(4):
        n = 3+2*start; l = np.exp(rng.uniform(-3, 0, n)); l[0] = 5; g = np.exp(rng.uniform(-4, 0, n-1)); c = 1.8; cur = ratio(l, g, c)
        for it in range(900):
            l2, g2, c2 = l*np.exp(rng.normal(0, .2, n)), g*np.exp(rng.normal(0, .2, n-1)), 1+(c-1)*float(np.exp(rng.normal(0, .1))); r = ratio(l2, g2, c2)
            if r[0] > cur[0] and r[1] > .02: cur, l, g, c = r, l2, g2, c2
        top.append((round(cur[0], 5), round(cur[1], 3), round(c, 3), n))
    print('hostile search with d >= .02 (quotient, d, c, number of components):', top)
