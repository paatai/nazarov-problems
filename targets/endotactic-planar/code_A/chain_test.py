# Curated by Paata Ivanisvili
"""Sanity test (floating point, not part of the proof) of Lemmas 2 and 3 of constructor_A.md.

For random endotactic networks and for the three kinds of corners (vertex; infinity with a two-dimensional recession cone;
infinity with parallel edges) the test computes the exponents w(rho), the critical values rho_j, chooses the numbers m_j and
sigma_i as in the proof, builds the chain L_0, ..., L_N at a very small level (all quantities are kept as logarithms), samples
points on the used part of every line and evaluates the worst-case velocity min_kappa V_l over rates in [eta, 1/eta].
A violation would be a point of the chain where the velocity in the direction of the inward conormal is not positive."""
from fractions import Fraction
import numpy as np
rng = np.random.default_rng(int(__import__('sys').argv[1]) if len(__import__('sys').argv) > 1 else 0)
ETA = 0.2

def corner(kind, d):
    """returns (dxi, dzeta, w0, w1 per affine piece, rho_min, logx): x = const + xi*dxi + zeta*dzeta"""
    while True:
        if kind == 'vertex':                                   # x = z + y1 a + y2 b, half-corner at {y1 = 0}: xi = y1, zeta = y2
            typ = rng.integers(0, 4, d)                         # 0: x_i>0 at z; 1: b_i=0<a_i; 2: a_i=0<b_i; 3: both > 0
            if not (1 in typ and 2 in typ): continue
            a = np.where((typ == 1) | (typ == 3), rng.integers(1, 4, d), 0) + np.where(typ == 0, rng.integers(-2, 3, d), 0)
            b = np.where((typ == 2) | (typ == 3), rng.integers(1, 4, d), 0) + np.where(typ == 0, rng.integers(-2, 3, d), 0)
            const = np.where(typ == 0, 1.0, 0.0); w = lambda r: np.where(typ == 0, 0.0, np.where(typ == 1, r, 1.0))
            return a, b, const, w, 1.0, [], typ
        if kind == 'infinity':                                 # x = x8 + s1 r1 + s2 r2, half-corner at {s2 = 0}: xi = s2, zeta = s1
            typ = rng.integers(0, 6, d)                         # 0: const; 1: r2=0; 2: r1=0, vanishing on the edge; 3: r1=0, x8>0; 4,5: both>0
            if not (1 in typ and 2 in typ): continue
            r1 = np.where((typ == 1) | (typ >= 4), rng.integers(1, 4, d), 0); r2 = np.where((typ == 2) | (typ == 3) | (typ >= 4), rng.integers(1, 4, d), 0)
            const = np.where((typ == 0) | (typ == 3), 1.0, 0.0)
            w = lambda r: np.where(typ == 0, 0.0, np.where((typ == 1) | (typ >= 4), -1.0, np.where(typ == 2, r, np.minimum(r, 0.0))))
            return r2, r1, const, w, -1.0, [0.0], typ
        if kind == 'strip':                                    # x = x8 + s r + y b, 0<y<1, half-corner at {y = 0}: xi = y, zeta = s
            typ = rng.integers(0, 4, d)                         # 0: const (r=b=0); 1: r_i>0; 2: r_i=0, x_i = b_i y; 3: r_i=0, x_i = 1-y
            if not (1 in typ and 2 in typ and 3 in typ): continue
            r = np.where(typ == 1, rng.integers(1, 4, d), 0); b = np.where(typ == 1, rng.integers(-2, 3, d), 0) + np.where(typ == 2, rng.integers(1, 4, d), 0) - np.where(typ == 3, 1, 0)
            const = np.where((typ == 0) | (typ == 3), 1.0, 0.0); w = lambda rr: np.where(typ == 1, -1.0, np.where(typ == 2, rr, 0.0))
            return b, r, const, w, 0.0, [], typ

def network(u, v, d):
    """random weakly reversible network with linkage classes in translates of span(u,v), complexes in Z^d (any sign: real exponents)"""
    R = []
    for _ in range(rng.integers(2, 5)):
        base = rng.integers(-1, 4, d); m = rng.integers(2, 5)
        pts = list({tuple(base + rng.integers(-2, 3) * u + rng.integers(-2, 3) * v) for _ in range(m)})
        if len(pts) < 2: continue
        pts = [np.array(p, float) for p in pts]
        for i in range(len(pts)): R.append((pts[i], pts[(i + 1) % len(pts)] - pts[i]))
    return R

def planar_endotactic():
    """random endotactic networks with d = 2 that are not weakly reversible (exact finite test of the definition)"""
    while True:
        P = rng.integers(-1, 4, (rng.integers(3, 7), 2)); V = rng.integers(-2, 3, (len(P), 2))
        if (np.abs(V).sum(1) == 0).any() or np.linalg.matrix_rank(V) < 2: continue
        dirs = [np.array([-x[1], x[0]]) for x in list(V) + [p - q for p in P for q in P if (p != q).any()]]; dirs += [-x for x in dirs]
        ang = sorted({round(float(np.arctan2(x[1], x[0])), 12) for x in dirs}); mids = [(s + t) / 2 for s, t in zip(ang, ang[1:] + [ang[0] + 2 * np.pi])]
        W = [np.array(x, float) for x in dirs] + [np.array([np.cos(t), np.sin(t)]) for t in mids]
        ok = True
        for wv in W:
            l = V @ wv; act = np.abs(l) > 1e-9
            if not act.any(): continue
            lev = P @ wv; mn = lev[act].min()
            if (l[act & (lev < mn + 1e-9)] < 0).any(): ok = False; break
        if ok: return [(p.astype(float), v.astype(float)) for p, v in zip(P, V)]

def check(kind, net_kind):
    d = 2 if net_kind == 'planar' else int(rng.integers(3, 6))
    while True:
        dxi, dze, const, w, rmin, kinks, typ = corner(kind, d)
        if np.linalg.matrix_rank(np.array([dxi, dze])) == 2: break
    R = planar_endotactic() if net_kind == 'planar' else network(dxi, dze, d)
    if not R or np.linalg.matrix_rank(np.array([v for _, v in R])) < 2: return None
    P = np.array([p for p, _ in R]); V = np.array([v for _, v in R])
    # critical values: rho_min, kinks, zeros of <w(rho), P-Q> on the affine pieces
    pieces = [rmin] + [k for k in kinks if k > rmin] + [np.inf]; crit = set(pieces[:-1])
    for lo, hi in zip(pieces, pieces[1:]):
        r0 = lo + 0.1 if hi == np.inf else lo + 0.3 * (hi - lo); r1 = r0 + (0.1 if hi == np.inf else 0.3 * (hi - lo))
        g0, g1 = P @ w(r0), P @ w(r1)
        for i in range(len(P)):
            for j in range(i):
                s = ((g1[i] - g1[j]) - (g0[i] - g0[j])) / (r1 - r0); c = g0[i] - g0[j]
                if abs(s) > 1e-9:
                    z = r0 - c / s
                    z = float(Fraction(z).limit_denominator(2000))          # exact rational zero
                    if lo + 1e-7 < z < hi - 1e-7: crit.add(z)
    rho = sorted(crit)
    mu, sig = [rho[0]], []
    for j in range(len(rho)):
        nxt = rho[j + 1] if j + 1 < len(rho) else rho[j] + 2.0
        gap = nxt - rho[j]; sig.append(rho[j] + 0.06 * gap); mu.append(rho[j] + 0.5 * gap)
        if j + 1 < len(rho): sig.append(nxt - 0.06 * gap); mu.append(nxt)
    A = [float(w(m) @ dxi) for m in mu]; B = float(w(rmin) @ dze)
    assert all(x < y for x, y in zip(A, A[1:])), 'A not increasing'
    mingap = min([y - x for x, y in zip(rho, rho[1:])] + [2.0]); logt = -3000.0 / mingap     # log(theta_*)
    iota = 1 if kind == 'vertex' else -1
    worst = np.inf
    for i, m in enumerate(mu):
        lo = sig[i - 1] if i else rmin; hi = sig[i] if i < len(sig) else sig[-1] + 6.0
        lw = w(m); lv = V @ lw                                                               # conormal applied to the reaction vectors
        for q in np.linspace(0, 1, 60):
            r = lo + q * (hi - lo)
            lz = iota * logt; lx_i = r * logt                                                # log zeta, log xi  (D_i/D_0 -> 1)
            if kind == 'strip': lx_i = min(lx_i, np.log(0.5))
            # log of x_i: sums of positive terms (types with sign changes are dominated by the constant or by zeta)
            lx = []
            for c, a, b, t in zip(const, dxi, dze, typ):
                terms = [np.log(c)] if c > 0 else []
                if kind == 'strip' and t == 3: lx.append(np.log1p(-np.exp(lx_i))); continue
                if kind == 'vertex' and t == 0: lx.append(0.0); continue
                if a > 0 and not (kind == 'strip' and t == 1): terms.append(np.log(a) + lx_i)
                if b > 0: terms.append(np.log(b) + lz)
                lx.append(np.logaddexp.reduce(terms))
            e = P @ np.array(lx); act = np.abs(lv) > 1e-8; top = e[act].max()
            val = float(np.sum(np.exp(e[act] - top) * np.where(lv[act] > 0, ETA, 1 / ETA) * lv[act]))
            worst = min(worst, val)
    return worst

for kind in ('vertex', 'infinity', 'strip'):
    for net in ('weakly reversible', 'planar'):
        if kind == 'strip' and net == 'planar': continue
        res = []
        while len(res) < 400:
            r = check(kind, net)
            if r is not None: res.append(r)
        res = np.array(res); print(f"{kind:9s} {net:18s} networks {len(res)}  violations {int((res <= 0).sum())}  min normalized inward velocity {res.min():.4f}")
