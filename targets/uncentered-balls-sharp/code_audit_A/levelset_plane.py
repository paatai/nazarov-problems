# Curated by Paata Ivanisvili
# Direct tests in the plane, independent of the Voronoi argument (evidence only).
# (A) Theorem 2 for measures mu = sum of point masses: t |{M mu > t}| >= mu(R^2) for all t > 0. M mu(x) is computed exactly at the grid points:
#     the supremum over closed discs D containing x of mu(D)/|D| is attained at a smallest enclosing disc of {x} and some of the masses,
#     hence at a disc with diameter [x,p] or [p,q], or at a circumscribed disc of x,p,q or p,q,r.
# (B) Theorem A2.1: lambda |{c : average of phi over B(c, dist(c,Z)) > lambda}| <= int phi for Z finite and phi = sum of point masses.
# (C) the same as (B) for a function phi = constant on U (then the ratio tends to 1: the constant one cannot be improved).
import numpy as np, itertools, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
def circum(a, b, c):
    d = 2 * ((b[..., 0] - a[..., 0]) * (c[..., 1] - a[..., 1]) - (b[..., 1] - a[..., 1]) * (c[..., 0] - a[..., 0]))
    B = ((b - a) ** 2).sum(-1); C = ((c - a) ** 2).sum(-1)
    with np.errstate(divide='ignore', invalid='ignore'):
        ux = ((c[..., 1] - a[..., 1]) * B - (b[..., 1] - a[..., 1]) * C) / d; uy = ((b[..., 0] - a[..., 0]) * C - (c[..., 0] - a[..., 0]) * B) / d
    return np.stack([a[..., 0] + ux, a[..., 1] + uy], -1), np.sqrt(ux ** 2 + uy ** 2)
def Mmu(X, P, m):
    best = np.zeros(len(X)); eps = 1e-9
    def use(cen, r):                                   # one disc for every x (arrays) ; must contain x
        nonlocal best
        ok = np.isfinite(r) & (r > 0) & (np.linalg.norm(X - cen, axis=1) <= r * (1 + eps) + 1e-12)
        mass = np.zeros(len(X))
        for p, w in zip(P, m): mass += w * (np.linalg.norm(cen - p, axis=1) <= r * (1 + eps) + 1e-12)
        with np.errstate(divide='ignore', invalid='ignore'): v = np.where(ok, mass / (np.pi * r ** 2), 0)
        best = np.maximum(best, np.where(np.isfinite(v), v, 0))
    n = len(P)
    for p in P: use((X + p) / 2, np.linalg.norm(X - p, axis=1) / 2)
    for i, j in itertools.combinations(range(n), 2):
        c = (P[i] + P[j]) / 2; use(np.broadcast_to(c, X.shape), np.full(len(X), np.linalg.norm(P[i] - P[j]) / 2))
        c, r = circum(X, np.broadcast_to(P[i], X.shape), np.broadcast_to(P[j], X.shape)); use(c, r)
    for i, j, k in itertools.combinations(range(n), 3):
        c, r = circum(P[i], P[j], P[k])
        if np.isfinite(r): use(np.broadcast_to(c, X.shape), np.full(len(X), r))
    return best
def grid(L, N):
    g = (np.arange(N) + .5) / N * 2 * L - L; return np.stack(np.meshgrid(g, g), -1).reshape(-1, 2), (2 * L / N) ** 2
worst = 9
for trial in range(24):
    n = int(rng.integers(2, 8)); kind = trial % 3
    if kind == 0: P = rng.uniform(-1, 1, (n, 2)); m = rng.exponential(size=n)
    elif kind == 1:
        P = np.array([[i, j] for i in range(3) for j in range(3)][:n + 2], float) - 1 + .05 * rng.normal(size=(n + 2, 2)); m = np.ones(len(P))
    else: a = np.arange(n + 1) * 2 * np.pi / (n + 1); P = np.stack([np.cos(a), np.sin(a)], 1); m = np.ones(n + 1)
    X, da = grid(6.0, 260); v = np.sort(Mmu(X, P, m))[::-1]; area = np.arange(1, len(v) + 1) * da
    sel = (area > 0.4) & (v > 1.3 * v[X[:, 0].argsort()[0]])  # levels whose set is resolved and inside the window
    edge = np.abs(X).max(1) > 5.95; tmin = Mmu(X[edge], P, m).max() * 1.05
    sel = (area > 0.4) & (v > tmin)
    r = (v * area)[sel].min() / m.sum(); worst = min(worst, r)
print("(A) smallest value of t|{M mu > t}| / mu(R^2) over 24 measures and all resolved levels: %.3f (Theorem 2: >= 1)" % worst, flush=True)
worst = 0
for trial in range(300):
    nz, np_ = int(rng.integers(1, 12)), int(rng.integers(1, 40)); Z = rng.uniform(-1, 1, (nz, 2))
    P = rng.uniform(-1.2, 1.2, (np_, 2)) if trial % 2 else Z[rng.integers(0, nz, np_)] + 10 ** rng.uniform(-1.5, -.3) * rng.normal(size=(np_, 2))
    m = rng.exponential(size=np_); X, da = grid(3.0, 500)
    r = np.sqrt(((X[:, None] - Z[None]) ** 2).sum(-1)).min(1); mass = np.zeros(len(X))
    for p, w in zip(P, m): mass += w * (np.linalg.norm(X - p, axis=1) < r)
    A = np.sort(mass / (np.pi * r ** 2))[::-1]; area = np.arange(1, len(A) + 1) * da
    edge = np.abs(X).max(1) > 2.97; tmin = (mass / (np.pi * r ** 2))[edge].max()
    sel = (area > .05) & (A > max(tmin, 1e-9)); 
    if sel.any(): worst = max(worst, (A * area)[sel].max() / m.sum())
print("(B) largest value of lambda|{A phi > lambda}| / int phi over 300 random cases with point masses: %.3f (Theorem A2.1: <= 1)" % worst, flush=True)
# (C): U = (0,1)^2, phi = 1 on U: A_U phi = 1 on U, so for lambda < 1 the ratio is lambda
print("(C) phi = 1 on a bounded U: A_U phi = 1 on U, ratio = lambda for every lambda < 1, so the constant is at least 1 for every body K")
