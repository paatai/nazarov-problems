# Curated by Paata Ivanisvili
"""Sanity check of the combinatorics of Lemma 1 and of the closure (no functions involved):
random arc-sets F on the circle, theta-closure, thickness, median scale, disjointness of J_c^+-,
gain |G_1| >= (1+theta/16)|G|, and |E'| >= |G|/4 for random shift tuples."""
import numpy as np
rng = np.random.default_rng(3)


def norm(arcs):
    """arcs: list of (a, length); union on the circle R/Z, as a sorted list of components (start in [0,1), length),
    or None if the union is the whole circle"""
    pieces = []
    for a, l in arcs:
        if l >= 1:
            return None
        a %= 1.0
        if a + l <= 1:
            pieces.append([a, a + l])
        else:
            pieces += [[a, 1.0], [0.0, a + l - 1.0]]
    pieces.sort()
    out = []
    for lo, hi in pieces:
        if out and lo <= out[-1][1] + 1e-15:
            out[-1][1] = max(out[-1][1], hi)
        else:
            out.append([lo, hi])
    if out[0][0] <= 1e-15 and out[-1][1] >= 1 - 1e-15:
        if len(out) == 1:
            return None
        first = out.pop(0)
        out[-1][1] = 1.0 + first[1]
        if out[-1][1] - out[-1][0] >= 1 - 1e-12:
            return None
    return [(lo, hi - lo) for lo, hi in out]


def gaps(comp):
    K = len(comp)
    return [((comp[(i + 1) % K][0] - (comp[i][0] + comp[i][1])) % 1.0 if K > 1 else 1 - comp[0][1], i, (i + 1) % K) for i in range(K)]


def closure(comp, th):
    while comp is not None:
        assert all(l > 0 for _, l in comp) and abs(measure(comp) + sum(g for g, _, _ in gaps(comp)) - 1) < 1e-9
        thin = [(g, i, j) for g, i, j in gaps(comp) if g <= th * (comp[i][1] + comp[j][1])]
        if not thin:
            return comp
        new = [(a, l) for a, l in comp]
        for g, i, j in thin:
            a, l = comp[i]
            new.append((a + l, g))
        comp = norm(new)
    return None


def measure(comp):
    return 1.0 if comp is None else sum(l for _, l in comp)


def grow(comp, th):
    L = np.array([l for _, l in comp]); m = L.sum()
    cand = sorted({l / 8 for l in L}, reverse=True)
    ds = next(d for d in cand if L[L >= 8 * d - 1e-15].sum() >= m / 2)
    assert L[L <= 8 * ds + 1e-15].sum() >= m / 2 - 1e-12
    h = th / 2 * np.minimum(L, ds)
    Js = []
    for (a, l), hc in zip(comp, h):
        Js += [(a - hc, a + hc), (a + l - hc, a + l + hc)]
    pts = sorted((lo % 1.0, hi - lo) for lo, hi in Js)
    for k in range(len(pts)):
        a, l = pts[k]; b = pts[(k + 1) % len(pts)][0] + (1 if k == len(pts) - 1 else 0)
        assert a + l <= b + 1e-14, "arcs J overlap"
    new = norm([(a, l) for a, l in comp] + [(lo, hi - lo) for lo, hi in Js])
    return new, ds


def inter_shift(comp, shifts, N=200001):
    x = (np.arange(N) + 0.5) / N
    inE = np.ones(N, bool)
    for s in shifts:
        y = (x + s) % 1.0
        hit = np.zeros(N, bool)
        for a, l in comp:
            hit |= ((y - a) % 1.0) <= l
        inE &= hit
    return inE.mean()


cnt = cl = 0
worst = np.inf
for t in range(20000):
    th = rng.choice([1 / 16, 1 / 32, 1 / 200])
    K = int(rng.integers(1, 9))
    comp = norm([(rng.random(), 1e-9 + rng.random() ** 4 * rng.choice([0.01, 0.1, 0.5])) for _ in range(K)])
    if comp is None:
        continue
    G = closure(comp, th)
    if G is None:
        cl += 1; continue
    assert all(g > th * (G[i][1] + G[j][1]) for g, i, j in gaps(G)), "closure not thick"
    mG = measure(G)
    assert mG <= 1 / (1 + 2 * th) + 1e-9 and mG >= measure(comp) - 1e-9
    G1, ds = grow(G, th)
    ratio = measure(G1) / mG
    assert ratio >= 1 + th / 16 - 1e-9, (ratio, th)
    worst = min(worst, (ratio - 1) / th)
    if t % 400 == 0:
        e = min(inter_shift(G, rng.random(int(rng.integers(2, 30))) * 4 * ds) for _ in range(3))
        assert e >= mG / 4 - 1e-4, (e, mG)
    cnt += 1
print(f"{cnt} thick sets checked ({cl} closures were the whole circle); min (|G1|/|G|-1)/theta = {worst:.4f} (claimed >= 1/16 = 0.0625)")
print("all assertions hold")
