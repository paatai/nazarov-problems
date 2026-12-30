# Curated by Paata Ivanisvili
# (P1) K = [0,1]^2, 10x10 cells, C = random cells, w = volume or random cell weights: primal and dual linear program solved separately (exact lengths of segments in cells).
# (P2) From functions to sets: Poisson balls of radius r for the optimal g (w = volume); largest excess mu_J(K\A)-delta over the tested J, for |J| >= 0.5 and for all |J| >= 0.09 (expected order sqrt(r/|J|)).
# (P3) Theorem 2 (a): disc with two arcs, E_1 = (1/2,1], E_2 = (1/4,1/2], delta = 1/2: area of the points of D_R that are not in the core, against b_R, and inequality (7).
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
rng = np.random.default_rng(1042); N = 10
def seg(x, y):
    d = y-x; ts = [0., 1.]
    for i in (0, 1):
        if abs(d[i]) > 1e-14: ts += [t for t in (np.arange(N+1)/N-x[i])/d[i] if 0 < t < 1]
    ts = np.unique(ts); m = x+np.outer((ts[1:]+ts[:-1])/2, d); ij = np.clip((m*N).astype(int), 0, N-1); v = np.zeros(N*N); np.add.at(v, ij[:, 0]*N+ij[:, 1], np.diff(ts)); return v
nodes = np.array([(i/N, j/N) for i in range(N+1) for j in range(N+1)])
def lp(cells, w, dl):
    X = np.unique([((i+a)/N, (j+b)/N) for i, j in cells for a, b in ((.001, .001), (.999, .001), (.001, .999), (.999, .999), (.5, .5))], axis=0)
    A = np.array([seg(x, y) for x in X for y in nodes]); free = np.ones(N*N, bool)
    for i, j in cells: free[i*N+j] = False
    p = linprog(-w, A_ub=A, b_ub=np.full(len(A), dl), bounds=[(0, float(f)) for f in free], method='highs')
    fr = np.where(free)[0]; q = linprog(np.r_[np.full(len(A), dl), np.ones(len(fr))], A_ub=-np.hstack([A[:, fr].T, np.eye(len(fr))]), b_ub=-w[fr], method='highs'); return -p.fun, q.fun, p.x, X
keep = None
for case in range(6):
    cells = [tuple(rng.integers(0, N, 2)) for _ in range(rng.integers(1, 4))]; cells = sorted(set((int(a), int(b)) for a, b in cells)); dl = float(rng.choice([.2, .5, .8])); vol = case % 2 == 0
    w = np.full(N*N, 1/N**2) if vol else rng.random(N*N)**3; w = w/w.sum(); p, q, g, X = lp(cells, w, dl)
    print('P1 cells %s, delta %.1f, %s: primal %.6f, dual %.6f%s' % (cells, dl, 'volume' if vol else 'random w', p, q, ', bound 1-Phi_{1/2} = %.6f' % (1-(dl*np.sqrt(len(cells))/N+1-dl)**2) if vol else ''), flush=True)
    if vol and keep is None: keep = (cells, dl, g, X, p)
cells, dl, g, X, p = keep; J = [(x, y) for x in X for y in nodes[rng.random(len(nodes)) < .5]]; t = (np.arange(4000)+.5)/4000; J = [j for j in J if np.linalg.norm(j[1]-j[0]) >= .09]
for r in (.016, .008, .004, .002, .001):
    G = lambda z: np.maximum(g[np.clip((z[:, 0]*N).astype(int), 0, N-1)*N+np.clip((z[:, 1]*N).astype(int), 0, N-1)], 1e-3)
    M = np.log(1e3)*(1+2*r)**2/(np.pi*r*r); P = rng.random((rng.poisson(M), 2))*(1+2*r)-r; P = P[rng.random(len(P)) < np.log(1/G(np.clip(P, 0, 1)))/np.log(1e3)]; T = cKDTree(P)
    out = lambda z: T.query(z, distance_upper_bound=r)[0] == np.inf; ex = [(np.linalg.norm(y-x), out(x+np.outer(t, y-x)).mean()-dl) for x, y in J]; z = rng.random((40000, 2)); print('P2 r = %.4f: volume of K\\A = %.4f (LP %.4f), largest excess over delta: %.4f for |J| >= 0.5, %.4f for all J' % (r, out(z).mean(), p, max(e for l, e in ex if l >= .5), max(e for l, e in ex)), flush=True)
def bad(R, dep, tx, dl=.5):          # z = point at depth dep, tangential coordinate tx (> 0: arc 1), local coordinates at the arc end alpha = (0, R)
    zy = np.sqrt((R-dep)**2-tx*tx); worst = -1.
    for s in np.r_[-np.geomspace(.05, 4*np.sqrt(2*R+1), 45), np.geomspace(.05, 4*np.sqrt(2*R+1), 45)]:
        for h in (.5, .75, 1.):
            ex = tx+s
            if abs(ex) > .9*R: continue
            ey = np.sqrt((R+h)**2-ex*ex); u = (np.arange(1200)+.5)/1200; x = tx+u*(ex-tx); y = zy+u*(ey-zy); rr = np.hypot(x, y)-R
            worst = max(worst, np.mean((rr > 0)&np.where(x > 0, (rr > .5)&(rr <= 1), (rr > .25)&(rr <= .5)))-dl)
    return worst > 2e-3
for R in (100, 400, 1600):
    deps = (np.arange(8)+.5)*6/8; L = np.pi/2*np.sqrt(2*R+1)/.5; tx = (np.arange(-30, 30)+.5)*L/30; B = np.array([[bad(R, d, a) for a in tx] for d in deps]); area = 2*B.sum()*(6/8)*(L/30)
    lhs = (.5*(R+.75)*.5+.5*(R+.375)*.25)*2*np.pi; print('P3 R = %5d: area outside the core %.1f, b_R = %.1f, area/sqrt(R) = %.2f; sum p_i mu_i = %.3f <= bound of (7) with this area %.4f' % (R, area, 3*np.pi*2*4*np.sqrt(2*R+1), area/np.sqrt(R), .375, (lambda Y: .5*(2*R+1+area/np.pi)/(2*R*(1-Y)))((2*R+1+area/np.pi)/(R+1)**2)), flush=True)
