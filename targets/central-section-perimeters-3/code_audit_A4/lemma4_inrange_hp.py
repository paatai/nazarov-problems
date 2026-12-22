# Curated by Paata Ivanisvili
# Audit of NOTE_A4.md, 6.3: violations of "P is allowed as one more vertex" with the slope bound and the region of 6.3, in 50 digits (rounded parameters).
# Compared with: all chains A0,W,E (P inserted if needed) on a fine scan, A0,P,E, and the best chain with up to four boundary vertices from a continuous optimization.
import numpy as np, mpmath as mp
from lemma4_counterexample import best_boundary
mp.mp.dps = 50; m = mp.mpf
def run(lab, r0, re, te, R, lam, P):
    r0, re, te, R, lam = map(m, (r0, re, te, R, lam)); P = tuple(map(m, P)); t0 = min(mp.sqrt(r0 ** 2 / m('.56') ** 2 - 1), r0 / re); E = (re, m(0)); A0 = (m(0), r0)
    I = lambda a, b: (a[1] * b[0] - b[1] * a[0]) / (b[0] - a[0]) * mp.log(b[0] / a[0])
    def val(c): return -r0 * mp.log(c[0][0] / (2 * r0)) + lam * mp.hypot(c[0][0], c[0][1] - r0) + sum(-I(a, b) + lam * mp.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(c[:-1], c[1:]))
    def B(th):
        S, C = mp.sin(th), mp.cos(th); r = R
        if C - t0 * S > 0: r = min(r, r0 / (C - t0 * S))
        if S - te * C > 0: r = min(r, re / (S - te * C))
        return (r * S, r * C)
    above = lambda a, b: (b[0] - a[0]) * (P[1] - a[1]) - (b[1] - a[1]) * (P[0] - a[0]) <= 0
    tb = P[1] / (re - P[0]); sig = re * tb; b = mp.atan(tb); g = lambda a: lam * mp.cos(a) * mp.tan((a + b) / 2) - 1
    amax = mp.atan(t0); xs = [amax * k / 400 for k in range(200, 401)]; k = max(i for i in range(200) if g(xs[i]) > 0 >= g(xs[i + 1])); a = mp.findroot(g, (xs[k], xs[k + 1]), solver='anderson'); z = (sig - r0) / (mp.tan(a) + tb); V = (z, r0 + z * mp.tan(a)); v2 = val([V, E])
    best = val([P, E]); aP = mp.atan2(*P); G = [m(x) for x in np.unique(np.r_[np.geomspace(1e-4, .3, 1500), np.linspace(.3, 1.56, 120)])]; ze = (sig - r0) / (t0 + tb); G.append(mp.atan2(ze, r0 + t0 * ze)); zc = (-r0 * t0 + mp.sqrt(r0 ** 2 * t0 ** 2 - (1 + t0 ** 2) * (r0 ** 2 - R ** 2))) / (1 + t0 ** 2); G.append(mp.atan2(zc, r0 + t0 * zc))
    for t in G:
        W = B(t); c = ([W, E] if above(W, E) else [W, P, E]) if t < aP else ([W, E] if above(A0, W) else [P, W, E]); best = max(best, val(c))
    bb = best_boundary((float(r0), float(re), float(t0), float(te), float(R)), float(lam), np.array([float(P[0]), float(P[1])]), np.random.default_rng(1), starts=40); 
    B4 = [B(m(x)) for x in bb[1]] if len(bb[1]) else []; vb = None
    print('%s: rho0 %s rho_e %s slope bound %s tilt %s R %s lambda %s P (%s,%s) |P| %s' % (lab, r0, re, mp.nstr(t0, 5), te, R, lam, P[0], P[1], mp.nstr(mp.hypot(*P), 6)))
    print('   V = (%s, %s), |V| = %s, slope of A0V %s; value %s' % (mp.nstr(V[0], 7), mp.nstr(V[1], 7), mp.nstr(mp.hypot(*V), 6), mp.nstr(mp.tan(a), 6), mp.nstr(v2, 12)))
    print('   boundary chains: scan of one vertex %s ; optimization with up to 4 vertices (double precision) %.10f, angles %s ;  EXCESS %s' % (mp.nstr(best, 12), bb[0], np.round(bb[1], 5), mp.nstr(v2 - max(best, m(bb[0])), 4)))
run('right arc, |P| close to R', '1.0684', '.5930', '-.114', '1.1451', '1.012', ('.0544', '1.1235'))
run('right arc, |P| close to R', '1.0823', '.6920', '-.482', '1.1555', '1.089', ('.0530', '1.1325'))
run('left arc, |P| = beta(R)', '.9530', '.7103', '-.366', '1.2103', '1.195', ('.0223', '.9746'))
