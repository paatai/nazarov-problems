# Curated by Paata Ivanisvili
# Lemma 7.1, deterministic part (thinning, farthest-point order, properties (b)-(e)) on random and adversarial point sets.
# Normalisation r_* = 1, one cube Q_a=[0,1)^m (and a few more).  "Peaks" = points of a finite set; crowded = at least N0 points.
# For each minimal crowded cube Q the point x_Q is an ARBITRARY point of the set in Q (the lemma only uses x_Q in Q).
import numpy as np, sys
rng = np.random.default_rng(7)

def crowded(pts, N0, maxlev=40):
    lev = 0; T = {}; idx = {(0,) + tuple(np.floor(p).astype(int)): None for p in pts}
    cells = {}
    for i, p in enumerate(pts):
        cells.setdefault(tuple(np.floor(p).astype(int)), []).append(i)
    cur = {k: v for k, v in cells.items() if len(v) >= N0}
    T[0] = cur
    while cur and lev < maxlev:
        lev += 1; nxt = {}
        for k, v in cur.items():
            for i in v:
                kk = tuple(np.floor(pts[i] * 2.0**lev).astype(int))
                nxt.setdefault(kk, []).append(i)
        nxt = {k: v for k, v in nxt.items() if len(v) >= N0}
        T[lev] = nxt; cur = nxt
    return T

def check(pts, N0, m, adversarial):
    T = crowded(pts, N0)
    nT = sum(len(v) for v in T.values())
    if nT == 0: return None
    L = []
    for lev in sorted(T):
        child_par = {tuple(c // 2 for c in k) for k in T.get(lev + 1, {})}
        for k, v in T[lev].items():
            if k not in child_par:
                if adversarial:   # point closest to a corner of the cube
                    c = np.array(k) / 2.0**lev
                    i = min(v, key=lambda j: np.sum((pts[j] - c)**2))
                else:
                    i = v[rng.integers(len(v))]
                L.append((2.0**-lev, i))
    # thinning
    L.sort(key=lambda a: a[0]); sel = []
    for r, i in L:
        if all(np.linalg.norm(pts[i] - pts[j]) >= r for _, j in sel): sel.append((r, i))
    X = np.array([pts[i] for _, i in sel]); R = np.array([r for r, _ in sel]); n = len(sel)
    order = [int(rng.integers(n))]; d = [np.inf]
    dist = np.linalg.norm(X - X[order[0]], axis=1); par = [None]
    near = np.zeros(n, int)
    rem = set(range(n)) - {order[0]}
    while rem:
        j = max(rem, key=lambda a: dist[a]); d.append(dist[j]); par.append(near[j]); order.append(j); rem.discard(j)
        nd = np.linalg.norm(X - X[j], axis=1); upd = nd < dist
        near[upd] = len(order) - 1; dist = np.minimum(dist, nd)
    X = X[order]; R = R[order]; d = np.array(d)
    delta = np.where(d >= 1, 1.0, 2.0**np.floor(np.log2(np.where(d >= 1, 1.0, d))))
    D = np.linalg.norm(X[:, None] - X[None], axis=2)
    for i in range(n):
        for l in range(n):
            if i != l:
                assert D[i, l] >= max(R[i], R[l]) - 1e-15, "b"
                if l < i: assert D[i, l] >= delta[i] - 1e-15, "c"
        if i: assert delta[i] <= delta[i-1], "order"
        assert delta[i] >= R[i], "delta>=r"
        if d[i] < 1:
            p = par[i]
            assert p < i and delta[i] <= D[i, p] < 2 * delta[i] and R[p] <= delta[i] <= delta[p], "d"
    u = np.log2(delta / R)
    S = np.sum(1 + u)
    assert nT <= 9**m * S, "e"
    return nT, n, S, nT / S

def cloud(kind, m):
    if kind == 0: return rng.random((200, m)) * np.array([2.0] + [1.0]*(m-1))
    if kind == 1:  # nested clusters: geometric accumulation at a point
        c = rng.random(m); P = []
        for j in range(26): P.append(c + rng.normal(size=(6, m)) * 2.0**-j * 0.3)
        P = np.vstack(P)
    if kind == 2:  # long chains near dyadic boundaries, neighbours of very different size
        P = []
        for _ in range(6):
            c = np.round(rng.random(m) * 8) / 8 + rng.normal(size=m) * 2.0**-20
            j = rng.integers(2, 24); P.append(c + rng.normal(size=(12, m)) * 2.0**-j)
        P.append(rng.random((60, m))); P = np.vstack(P)
    if kind == 3:  # branching random walk
        P = [rng.random(m)]; Q = []
        for g in range(5):
            P = [p + rng.normal(size=m) * 0.35 * 3.0**-(g+1) for p in P for _ in range(3)]
            Q += P
        P = np.array(Q)
    if kind == 4:  # points on a line and on a curve
        t = rng.random(250); P = np.zeros((250, m)); P[:, 0] = t; P[:, 1] = 0.5 + 0.2 * np.sin(6 * t) + rng.normal(size=250) * 1e-4
    P = np.clip(P, 0, 1 - 1e-12)
    return np.unique(P, axis=0)

worst = {}
for m in (2, 3):
    for kind in range(5):
        w = 0; cnt = 0
        for t in range(12):
            pts = cloud(kind, m)
            for N0 in (2, 4, 9):
                for adv in (False, True):
                    out = check(pts, N0, m, adv)
                    if out: cnt += 1; w = max(w, out[3])
        print(f"m={m} kind={kind}: {cnt} instances, all of (b)-(e) hold; max |T|/sum(1+u) = {w:.2f}  (allowed 9^m = {9**m})", flush=True)
