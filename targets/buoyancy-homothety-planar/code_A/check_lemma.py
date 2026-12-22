# Curated by Paata Ivanisvili
"""Checks for the planar buoyancy theorem (evidence only).
(1) identities (2.1) for random planar bodies; (2) the key lemma by linear programming:
is there q with the prescribed sign pattern, int q = 0 [and int q x = 0], int_W q v = int_W q u = 0, and q != 0 on W (and on W^c)?
Controls: the same programs with one hypothesis removed must be feasible in some cases.   Usage: python3 check_lemma.py [seed]"""
import sys
import numpy as np
from scipy.optimize import linprog, brentq
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
N = 240                                   # nodes on the full circle

def body(sym, nv=3000):
    """random strictly convex smooth body as a function X(phi); 0 is the centroid"""
    while True:
        ks = [2, 4, 6] if sym else [2, 3, 4, 5]
        c = [(k, *(rng.normal(size=2) * rng.uniform(0.1, 0.45) / k**2)) for k in ks]
        H = lambda p: 1 + sum(a * np.cos(k * p) + b * np.sin(k * p) for k, a, b in c)
        H1 = lambda p: sum(k * (-a * np.sin(k * p) + b * np.cos(k * p)) for k, a, b in c)
        H2 = lambda p: sum(-k * k * (a * np.cos(k * p) + b * np.sin(k * p)) for k, a, b in c)
        p = np.linspace(0, 2 * np.pi, nv, endpoint=False)
        if (H(p) + H2(p)).min() > 0.05 and H(p).min() > 0.2: break
    T = np.array([[1, rng.uniform(-1, 1)], [0, rng.uniform(0.6, 1.8)]])
    X = np.stack([H(p) * np.cos(p) - H1(p) * np.sin(p), H(p) * np.sin(p) + H1(p) * np.cos(p)], 1) @ T.T
    cr = X[:, 0] * np.roll(X[:, 1], -1) - np.roll(X[:, 0], -1) * X[:, 1]
    area = cr.sum() / 2; cen = ((X + np.roll(X, -1, 0)) * cr[:, None]).sum(0) / (6 * area)
    return X - cen, area

def cap(X, area, D, phi):
    """level t, midpoint coordinate t', half length l of the chord cutting off D*area in direction phi"""
    th, tp = np.array([np.cos(phi), np.sin(phi)]), np.array([-np.sin(phi), np.cos(phi)])
    a, b = X @ th, X @ tp; a2, b2 = np.roll(a, -1), np.roll(b, -1)
    def cut(t):
        i = np.where((a < t) & (a2 >= t))[0][0]; j = np.where((a >= t) & (a2 < t))[0][0]
        si = b[i] + (t - a[i]) / (a2[i] - a[i]) * (b2[i] - b[i]); sj = b[j] + (t - a[j]) / (a2[j] - a[j]) * (b2[j] - b[j])
        return si, sj, i, j
    def poly(t):
        si, sj, i, j = cut(t); n = len(a); idx = np.arange(i + 1, (j if j > i else j + n) + 1) % n
        P = np.vstack([[t, si], np.stack([a[idx], b[idx]], 1), [t, sj]]); Pn = np.roll(P, -1, 0)
        cr = P[:, 0] * Pn[:, 1] - Pn[:, 0] * P[:, 1]
        return cr.sum() / 2, ((P + Pn) * cr[:, None]).sum(0) / 6, si, sj, P
    t = brentq(lambda s: poly(s)[0] - D * area, a.min() + 1e-6, a.max() - 1e-6, xtol=1e-13)
    A, mom, si, sj, P = poly(t)
    return t, (si + sj) / 2, (sj - si) / 2, mom, th, tp, P

# (1) identities: 2g' = int_W Q' v,   2g'' = int_W Q' u = (4/3) l^3 - 2g
for nv in (1500, 3000, 6000):
    rng = np.random.default_rng(1); err = fd = 0
    for _ in range(40):
        X, area = body(rng.random() < 0.5, nv); D = rng.uniform(0.03, 0.9); phi = rng.uniform(0, 2 * np.pi)
        t, t1, l, mom, th, tp, P = cap(X, area, D, phi); e = 1e-2
        gp, gm = (cap(X, area, D, phi + s)[3][0] for s in (e, -e)); g = mom[0]
        dQ = np.diff((P**2).sum(1)); v, u = (P[1:] + P[:-1]).T / 2 - np.array([[t], [t1]])      # arc of the cap from E_- to E_+
        I1, I2 = (dQ * v).sum(), (dQ * u).sum()
        err = max(err, abs(I1 - 2 * mom[1]), abs(I2 - (4 / 3 * l**3 - 2 * g))); fd = max(fd, abs(I1 - (gp - gm) / e), abs(I2 - 2 * (gp - 2 * g + gm) / e**2))
    print('identities (2.1), 40 random bodies, %d vertices: largest error %.1e; against finite differences of g: %.1e' % (nv, err, fd), flush=True)
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)

# (2) linear programs
def nodes(X):
    be = np.unwrap(np.arctan2(X[:, 1], X[:, 0])); b = be[0] + (np.arange(N) + 0.5) * 2 * np.pi / N
    r = np.interp(b, np.append(be, be[0] + 2 * np.pi), np.append(np.hypot(*X.T), np.hypot(*X[0])))
    return b, np.stack([r * np.cos(b), r * np.sin(b)], 1)
def feasible(sym, cons, D=None, on='W'):
    X, area = body(sym); D = rng.uniform(0.02, 0.5 if sym else 0.98) if D is None else D
    phi = rng.uniform(0, 2 * np.pi); t, t1, l, _, th, tp, _ = cap(X, area, D, phi); b, x = nodes(X); v, u = x @ th - t, x @ tp - t1; W = v > 0
    if sym:
        a, c = np.sort(rng.uniform(0, np.pi, 2)); s = np.where(((b - b[0]) % np.pi > a) & ((b - b[0]) % np.pi < c), 1., -1.)
    else:
        p = np.sort(rng.uniform(0, 2 * np.pi, 4)); s = np.where(np.searchsorted(p, b - b[0]) % 2 == 0, 1., -1.)
    s = s * rng.choice([-1, 1]); rows = [(s * W * v), (s * W * u)]              # q = s*z, z >= 0
    if 'int' in cons: rows.append(s)
    if 'cen' in cons: rows += [s * x[:, 0], s * x[:, 1]]
    tgt = [W * 1.] if on == 'W' else [W * 1., ~W * 1.]
    A = np.vstack(rows); G = -np.vstack(tgt)
    if sym: A, G = A[:, :N // 2] + A[:, N // 2:], G[:, :N // 2] + G[:, N // 2:]            # q has period pi
    r = linprog(np.zeros(A.shape[1]), A_eq=A, b_eq=np.zeros(len(A)), A_ub=G, b_ub=-np.ones(len(G)), bounds=(0, None), method='highs')
    return r.status == 0
n = 300
print('K = -K, two sign changes per half-turn, int q = 0 : feasible %d of %d (lemma: 0)' % (sum(feasible(True, 'int') for _ in range(n)), n), flush=True)
print('   control without int q = 0                      : feasible %d of %d' % (sum(feasible(True, '') for _ in range(n)), n), flush=True)
print('general K, <= 4 sign changes, int q = int q x = 0 : feasible %d of %d (lemma: 0; q nonzero on W and on W^c)' % (sum(feasible(False, 'int cen', on='both') for _ in range(n)), n), flush=True)
print('   control without int q x = 0                    : feasible %d of %d' % (sum(feasible(False, 'int', on='both') for _ in range(n)), n), flush=True)
