"""Audit B: explicit formulas and inequalities used in constructor_A2.md (Sections 4.1-4.4, 4.6) and constructor_A3.md (Sections 4.1-4.6)."""
import numpy as np
from numpy.polynomial.hermite_e import hermegauss
rng = np.random.default_rng(20261222)


def lp(t, x):                       # log heat kernel p_t(x), x in R^d
    d = len(x)
    return -d / 2 * np.log(2 * np.pi * t) - (x @ x) / (2 * t)


err = {k: 0.0 for k in ('4.1', 'B7', 'cons', 'vi', 'dens')}
for _ in range(4000):
    d = int(rng.integers(3, 6))
    v, y, ze, om = (rng.normal(size=d) * s for s in (1.5, 2, 3, 2))
    T, tp = rng.uniform(5, 60), rng.uniform(-2, 2)
    # A2 (4.1)
    z = rng.normal(size=d) * 10
    vz = -z / T
    lhs = lp(T + tp, y - z) - lp(T, z)
    rhs = d / 2 * np.log(T / (T + tp)) + T / (T + tp) * (-vz @ y + 0.5 * (vz @ vz) * tp) - (y @ y) / (2 * (T + tp))
    err['4.1'] = max(err['4.1'], abs(lhs - rhs))
    # A2 Lemma B7: q_z(w)/q_{j-1}(w)
    L1 = rng.uniform(4, 10); L2 = L1 + rng.uniform(5, 50); te = rng.uniform(-1, 1); l = L2 - L1
    zz = y - v * (L2 + te) + ze; w = y - v * (L1 + te) + om
    lq = lp(l, w - zz) + lp(L1 + te, y - w) - lp(L2 + te, y - zz)
    lq0 = lp(L1 + te, w - y + v * (L1 + te))
    rhs = d / 2 * np.log((L2 + te) / l) - ((om - ze) @ (om - ze)) / (2 * l) + (ze @ ze) / (2 * (L2 + te))
    err['B7'] = max(err['B7'], abs(lq - lq0 - rhs))
    # A2 4.4: f(x) p(y-x) = exp(-b.y+|b|^2 T/2) p_T(z), z = x-y+bT
    x = rng.normal(size=d) * 10
    zz = x - y + v * T
    err['vi'] = max(err['vi'], abs(-v @ x + lp(T, y - x) - (-v @ y + (v @ v) * T / 2 + lp(T, zz))))
    # A3 (4.4): density of the two end pieces of the bridge 0->0 on [0,T]
    tau = np.sqrt(T) if T > 16 else T / 4
    x1, x2 = rng.normal(size=d) * np.sqrt(tau), rng.normal(size=d) * np.sqrt(tau)
    lhs = lp(tau, x1) + lp(T - 2 * tau, x2 - x1) + lp(tau, x2) - lp(T, 0 * x1) - lp(tau, x1) - lp(tau, x2)
    rhs = d / 2 * np.log(T / (T - 2 * tau)) - ((x2 - x1) @ (x2 - x1)) / (2 * (T - 2 * tau))
    err['dens'] = max(err['dens'], abs(lhs - rhs))
print('largest errors of the explicit formulas:', {k: f'{e:.1e}' for k, e in err.items()})

# order of the constants in A2, Section 4.2, for several (p, theta, alpha, C')
print('\nA2 Section 4.2: constants (d=3, m=2d+5)')
for p, th, al, Cp in [(2, 1 / 8, 1, 1), (2, 1 / 8, .25, 200), (1.7, .02, .5, 60)]:
    d = 3; m = 2 * d + 5
    c1 = th / 32; c2 = (1 - 1 / p) * th / 32
    m1 = m * (2 + 1 / al); M = int(np.ceil(2 * (Cp + d + 1) / c2)); C5 = 4 * m1 + 2
    n = int(np.ceil((C5 + 3 * d + Cp + 1) / c2)); N = M * (n + 1); ep = min(1 / (64 * N), c1 / 16, c2 / 16, 1 / 20)
    e1, e2 = d / 4 - M * c2 / 2, d / 4 + C5 + 2 * d - n * c2
    ok = (e1 <= -Cp, e2 <= -Cp, 2 * ep - 1 / (8 * N) <= -1 / (16 * N), 2 * ep <= c1 / 8, ep - c2 / 2 <= -c2 / 4, 2 * m1 - C5 <= -1,
          -1 / 8 + ep <= -1 / 16, 1 + (M - 1) * (n + 1) + n == N)
    print(f'  p={p} theta={th} alpha={al} C\'={Cp}: M={M} n={n} N={N}; all inequalities hold: {all(ok)}')

# A3 Lemma 9 on a finite mixture F_n(g) = sum m_i exp(g<h_i,x> - g^2|h_i|^2/2), x in R^2, Gauss-Hermite quadrature
X, W = hermegauss(90); W = W / W.sum()
G1, G2 = np.meshgrid(X, X, indexing='ij'); P = np.outer(W, W)
worst = [0, 0, 1e9, 0]
for _ in range(40):
    k = int(rng.integers(2, 6)); h = rng.normal(size=(k, 2)) * rng.uniform(.3, 1.3); mi = rng.dirichlet(np.ones(k))

    def quant(g):
        ex = [mi[i] * np.exp(g * (h[i, 0] * G1 + h[i, 1] * G2) - g * g * (h[i] @ h[i]) / 2) for i in range(k)]
        F = sum(ex); mu = [e / F for e in ex]
        b = [sum(mu[i] * h[i, a] for i in range(k)) for a in range(2)]
        O = b[0]**2 + b[1]**2; f = np.log(F)
        return -(P * f).sum(), (P * O).sum(), (P * f * f).sum() - (P * f).sum()**2, F
    g = rng.uniform(.2, 1.2); e = 1e-4
    G0, O0, V0, F0 = quant(g); dG = (quant(g + e)[0] - quant(g - e)[0]) / (2 * e)
    worst[0] = max(worst[0], abs(dG - g * O0) / max(1e-9, g * O0))          # G' = g E O
    worst[1] = max(worst[1], V0 / (g * g * O0))                             # Var f <= g^2 E O
    # hypercontractivity in (T3): ||F_b||_q <= ||F_b'||_p, q-1 = (p-1)(b'/b)^2
    b, bp, pp = .7 * g, g, rng.uniform(1.1, 2); q = 1 + (pp - 1) * (bp / b)**2
    nq = (P * quant(b)[3]**q).sum()**(1 / q); npp = (P * quant(bp)[3]**pp).sum()**(1 / pp)
    worst[2] = min(worst[2], npp / nq)
    # convex order: E F_b^{-q} <= E F_b'^{-q}
    worst[3] = max(worst[3], (P * quant(b)[3]**-3.).sum() / (P * quant(bp)[3]**-3.).sum())
print('\nA3 Lemma 9 / (T3), 40 random mixtures: rel. error of G\'=g E O: %.1e; max Var/(g^2 E O) = %.3f (<=1); min ||F_b\'||_p/||F_b||_q = %.4f (>=1); max ratio of E F^-3 = %.3f (<=1)' % tuple(worst))

# A3 Proposition 6: the interval for alpha is non-empty exactly for p* < 1+2/d, and all exponents have the right sign
bad = 0
for d in range(3, 9):
    for ps in np.linspace(1.001, 1 + 2 / d - 1e-3, 60):
        lo, hi = (d + 2) / (2 * ps), 1 / (ps - 1)
        if not lo < hi: bad += 1; continue
        al = (lo + hi) / 2 if hi < 1e3 else lo * 1.5
        p1 = ps - 1e-3 * (ps - (1 + d / 2) / al); xi = (0.5 + (al * p1 - 1) / d) / 2; ze = (ps + 1 + 1 / al) / 2
        if not (al * p1 > 1 + d / 2 and .5 < xi < (al * p1 - 1) / d and ps < ze < 1 + 1 / al and 1 + d * xi - al * p1 < 0 and al * (ze - 1) < 1): bad += 1
    assert (d + 2) / (2 * (1 + 2 / d)) >= 1 / (2 / d) - 1e-12      # at p* = 1+2/d the interval is empty
print('A3 Proposition 6: violated choices of exponents:', bad)
