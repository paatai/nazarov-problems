# Curated by Paata Ivanisvili
# Audit of NOTE_A4.md, Section 8, item 1 (error analysis of the lower bound):
# (a) "for fixed vertices the functional is convex in rho_0 and rho_e, so the ends of the cells suffice" fails if P lies on the first or last edge (concave kink);
# (b) "vertices can be moved to neighbouring nodes at a cost of second order" fails at the corner of dR (support line at A0 / circle).
import numpy as np
from lemma4_example import I
def chain(pts, r0, lam):
    v = -r0 * np.log(pts[0][0] / (2 * r0)) + lam * np.hypot(pts[0][0], pts[0][1] - r0)
    for a, b in zip(pts[:-1], pts[1:]): v += -I(*a, *b) + lam * np.hypot(b[0] - a[0], b[1] - a[1])
    return v
def withP(r0, V1, rest, P, lam):   # the convention of lower_cells.c: P is inserted iff the first edge passes below P
    h = r0 + (V1[1] - r0) * P[0] / V1[0]; return chain([V1] + rest, r0, lam) if h >= P[1] - 1e-15 else chain([P, V1] + rest, r0, lam)
print('(a) first or last edge touches P: excess of the value inside a cell over the larger corner value (convention of lower_cells.c)')
rng = np.random.default_rng(0); worst = (0,)
for _ in range(200000):
    r0 = rng.uniform(.9, 1.2); w = .012; aV = rng.uniform(.3, 1.5); RV = rng.uniform(max(.8, r0 * .8), 1.2114); V1 = np.array([RV * np.sin(aV), RV * np.cos(aV)]); re = rng.uniform(.65, 1.2); lam = rng.uniform(.6, 2.3)
    rP = r0 + w * rng.uniform(.05, .95); zP = V1[0] * rng.uniform(.02, .9); P = np.array([zP, rP + (V1[1] - rP) * zP / V1[0]]); E = [np.array([re, 0.])] if abs(re - V1[0]) > 1e-3 else [np.array([re + .01, 0.])]
    if np.hypot(*P) < .63: continue
    ex = withP(rP, V1, E, P, lam) - max(withP(r0, V1, E, P, lam), withP(r0 + w, V1, E, P, lam))
    if ex > worst[0]: worst = (ex, r0, rP, V1, P, re, lam)
print('   rho0: largest excess', worst[0], '(none found: the functional increases with rho0, derivative ln(2 rho0/z_1)+1+lam*sin m_1)')
worst = (0,)
for _ in range(400000):
    w = .05; re0 = rng.uniform(.65, 1.15); lam = rng.uniform(.6, 2.3); aV = rng.uniform(.05, 1.3); RV = rng.uniform(.75, 1.2114); V = np.array([RV * np.sin(aV), RV * np.cos(aV)]); rP = re0 + w * rng.uniform(.05, .95)
    t = rng.uniform(.1, .98); P = V + t * (np.array([rP, 0.]) - V)
    if np.hypot(*P) < .63: continue
    ed = lambda a, b: -I(*a, *b) + lam * np.hypot(b[0] - a[0], b[1] - a[1])
    def g(re):
        E = np.array([re, 0.]); h = (V[0] * E[1] - V[1] * E[0]) / ((P[0] * (E[1] - V[1]) - P[1] * (E[0] - V[0]))); return ed(V, E) if h >= 1 - 1e-12 else ed(V, P) + ed(P, E)   # h = radius of the edge in the direction of P, divided by |P|
    ex = g(rP) - max(g(re0), g(re0 + w))
    if ex > worst[0]: worst = (ex, re0, rP, V, P, lam)
if len(worst) > 1: print('   rho_e: largest excess %.5f, cell [%.4f, %.4f] (width .05), kink at %.4f, V = (%.3f, %.3f), P = (%.3f, %.3f), |P| = %.3f, lambda = %.2f' % (worst[0], worst[1], worst[1] + .05, worst[2], *worst[3], *worst[4], np.hypot(*worst[4]), worst[5]))
print('   It is absorbed if |P| is lowered by at least the change of the radius of the last edge over the cell in rho_e, in addition to the node distance.')
print('(b) one vertex at the corner of dR, nodes every 1 degree; loss when the vertex is moved to the better neighbouring node on dR')
worst = (0,)
for _ in range(200000):
    r0 = rng.uniform(.64, 1.15); re = rng.uniform(.64, min(1.2, np.sqrt(np.pi ** 2 / 4 - r0 ** 2))); R = rng.uniform(max(r0, re), 1.2114); t0 = min(np.sqrt(r0 ** 2 / .63 ** 2 - 1), r0 / re) * rng.uniform(.2, 1); lam = rng.uniform(.6, 2.3)
    A = 1 + t0 ** 2; z = (-r0 * t0 + np.sqrt(max(r0 ** 2 * t0 ** 2 - A * (r0 ** 2 - R ** 2), 0))) / A
    if z < .02: continue
    V = np.array([z, r0 + t0 * z]); a = np.arctan2(*V); lo = np.floor(np.degrees(a)); nodes = []
    for d in (lo, lo + 1):
        th = np.radians(d); S, C = np.sin(th), np.cos(th); q = C - t0 * S; r = min(R, r0 / q if q > 0 else 9); nodes.append(np.array([r * S, r * C]))
    if nodes[0][0] <= 1e-9: continue
    E = np.array([re, 0.]); f = lambda W: chain([W, E], r0, lam); loss = f(V) - max(f(nodes[0]), f(nodes[1])); fl = f(V) - f(np.array([re * .5, r0 * .5]))
    # corner is a local maximum on dR (both one-sided differences negative at distance 1e-5)
    e = 1e-5; L = V - e * np.array([1, t0]) / np.hypot(1, t0); tC = np.array([V[1], -V[0]]) / R; Rr = V + e * tC
    if f(V) > f(L) and f(V) > f(Rr) and loss > worst[0]: worst = (loss, r0, re, R, t0, lam, V)
print('   largest loss found %.5f (rho0 %.3f, rho_e %.3f, R %.3f, slope %.3f, lambda %.2f, corner (%.3f, %.3f)); slack SL of lower_cells.c for all errors: 0.002 for the sum of both halves' % (*worst[:6], *worst[6]))
