"""Driver: rho at adversarial points. Usage: nice -n 10 timeout 580 python3 run_rho.py > run_rho.txt"""
import numpy as np, json, time, sys
from rho_indep import Vox, ray, cart, gamma

rng = np.random.default_rng(20261210)
t_all = time.time()


def c5(n, m, r):
    L = 2 * m + 1
    V = np.ones((L,) * n, bool)
    for i in range(n):
        for sg in (-1, 1):
            idx = [m] * n
            idx[i] = m + sg * r
            V[tuple(idx)] = False
    return V


def points(S, k_rand, rng, extra=()):
    V = S.V
    cells = np.argwhere(V)
    pts = [np.asarray(e, float) for e in extra]
    d = S.delta(cells + 0.5)
    for c in cells[np.argsort(-d)[:3]]:          # deepest cell centres
        pts.append(c + 0.5)
    for c in cells[rng.integers(0, len(cells), k_rand)]:   # uniform points
        pts.append(c + rng.random(S.n))
    # near-boundary points: random point of a boundary cell pushed close to a complement face
    bd = cells[d < 0.51]
    for c in bd[rng.integers(0, len(bd), 3)]:
        y = c + rng.random(S.n)
        dy = S.delta(y[None])[0]
        pts.append(y)
    # coarse adversarial search: cheap ray estimate on 60 candidates, keep the 3 smallest
    cand = [c + rng.random(S.n) for c in cells[rng.integers(0, len(cells), 60)]]
    sc = [ray(S, y, 1.0, m=40, rng=rng, grid=150, panels=3, nodes=6)[0] for y in cand]
    for i in np.argsort(sc)[:3]:
        pts.append(cand[i])
    return [p for p in pts if S.delta(p[None])[0] > 1e-9]


sets = []
for t in range(3):
    sets.append((f"2D random 18x18 dens .8 #{t}", rng.random((18, 18)) < 0.8))
sets.append(("2D Prop C5 m=5 r=2", c5(2, 5, 2)))
Lsh = np.ones((12, 12), bool); Lsh[6:, 6:] = False
sets.append(("2D L-shape 12", Lsh))
th = np.ones((24, 24), bool); th[11, 8] = False; th[11, 15] = False
sets.append(("2D 24^2 two unit holes gap 6", th))
sets.append(("3D random 7^3 dens .85", rng.random((7, 7, 7)) < 0.85))
sets.append(("3D Prop C5 m=3 r=2", c5(3, 3, 2)))

for name, V in sets:
    for norm in (('inf', '2') if V.ndim == 2 else ('inf',)):
        S = Vox(V, norm)
        n = S.n
        lams = (1.0, 0.5, 0.25) if n == 2 else (1.0,)
        extra = [np.full(n, 5.5)] if 'C5' in name and n == 2 else ([np.full(n, 3.5)] if 'C5' in name else [])
        t0 = time.time()
        pts = points(S, 6 if n == 2 else 3, rng, extra)
        for lam in lams:
            g = gamma(n, lam)
            rows = []
            for y in pts:
                est, se, mn = ray(S, y, lam, m=200 if n == 2 else 120, rng=rng)
                rows.append((est, se, mn, y))
            i = int(np.argmin([r[0] for r in rows]))
            out = dict(set=name, norm=norm, n=n, lam=lam, gamma=round(g, 6), npts=len(rows),
                       min_mean=round(rows[i][0], 5), se=round(rows[i][1], 5),
                       argmin=[round(v, 3) for v in rows[i][3]],
                       min_ray_over_all=round(min(r[2] for r in rows), 6),
                       min_ray_minus_gamma=float('%.2e' % (min(r[2] for r in rows) - g)))
            if lam == 1.0 and norm == 'inf':
                ce, cse = cart(S, rows[i][3], lam, N=200000 if n == 2 else 120000, rng=rng)
                out['cart_at_argmin'] = [round(ce, 5), round(cse, 5)]
            out['sec'] = round(time.time() - t0, 1)
            print(json.dumps(out), flush=True)
print('total sec', round(time.time() - t_all, 1))
