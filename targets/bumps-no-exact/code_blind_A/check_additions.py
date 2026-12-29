# Curated by Paata Ivanisvili
"""Second check of the auditor's additions (cross_check_additions.md).  Evidence only; no proof depends on it.

 F3 : n=1, the integrals of |H(f mu)|^2 / M mu over {R<|x|<2R} do not tend to 0 (three finite measures).
 H2 : n=1,2, random atomic pairs: P_Q(mu)P_Q(nu) <= (24^n * norm of the chain form)^2, with the lattices of
      Lemma 2.1 of the paper.
 H3 : n=1, blocks u_K, v_K: for every Q with sigma(Q)>0 there is a hole of size >= kappa l(Q), or sigma is flat on Q;
      max over Q of min(1/hole, flat ratio) has to stay bounded as K grows.  Exact integrals.
 H3g: n=1, glued weights: sup P_Q(u)P_Q(v).
 H6 : exact arithmetic: Q inside G_theta, no other construction cube meets G_theta.
"""
import math
import random
from fractions import Fraction as Fr

import numpy as np

random.seed(11)
rng = np.random.default_rng(11)


def left_ends(k):
    a = np.zeros(1)
    for i in range(1, k + 1):
        a = np.concatenate([a, a + 3.0 * 4.0 ** (-i)])
    return np.sort(a)


# ------------------------------------------------------------------ F3
def maxfun(xs, pts, ws):
    cum = np.concatenate([[0.0], np.cumsum(ws)])
    I, J = np.triu_indices(len(pts))
    mass = cum[J + 1] - cum[I]
    out = np.empty(len(xs))
    for q, x in enumerate(xs):
        L = np.maximum(pts[J], x) - np.minimum(pts[I], x)
        out[q] = np.max(mass / np.maximum(L, 1e-300))
    return out


print("F3: (1/m) * integral over {R<|x|<2R} of |H(f mu)|^2 dx/M mu, R = 4, 8, ..., 4*2^9")
for name, pts, ws in (("Lebesgue on [0,1]", (np.arange(60) + .5) / 60, np.full(60, 1 / 60)),
                      ("random atoms", np.sort(rng.random(12) * 3 - 1), rng.random(12)),
                      ("one atom", np.array([0.3]), np.array([5.0]))):
    row = []
    for j in range(10):
        R = 4.0 * 2 ** j
        t = R * (1 + (np.arange(200) + .5) / 200)
        xs = np.concatenate([-t[::-1], t])
        H = np.array([np.sum(ws / (x - pts)) for x in xs])
        row.append(float(np.mean(H ** 2 / maxfun(xs, pts, ws)) * 2 * R / ws.sum()))
    print("   ", name, ":", " ".join(f"{r:.3f}" for r in row))


# ------------------------------------------------------------------ H2
def lattice_cube(q, l):
    """a cube of one of the 2^n lattices of Lemma 2.1 that contains q+[0,l)^n; returns (corner, side)"""
    k = math.floor(-math.log2(3 * l))
    while 2.0 ** (-k) < 3 * l:
        k -= 1
    while 2.0 ** (-(k + 1)) >= 3 * l:
        k += 1
    h = 2.0 ** (-k)
    corner = []
    for x in q:
        for sh in (0.0, (-1) ** k / 3.0):
            e = h * (math.floor(x / h - sh) + sh)
            if x + l <= e + h * (1 + 1e-12) and x >= e - 1e-12 * h:
                corner.append(e)
                break
        else:
            raise RuntimeError("Lemma 2.1 violated")
    return np.array(corner), h


worst = {1: 0.0, 2: 0.0}
for n in (1, 2):
    for _ in range(1500):
        A, B = int(rng.integers(1, 9)), int(rng.integers(1, 9))
        sc = 2.0 ** rng.uniform(-6, 6, (A, 1)); X = rng.normal(size=(A, n)) * sc
        sc = 2.0 ** rng.uniform(-6, 6, (B, 1)); Y = rng.normal(size=(B, n)) * sc
        a = 2.0 ** rng.uniform(-8, 8, A); b = 2.0 ** rng.uniform(-8, 8, B)
        l = 2.0 ** rng.uniform(-8, 6)
        c = (X[0] if rng.random() < .5 else Y[0]) + l * rng.uniform(-1, 1, n)
        M = np.zeros((B, A))
        for j in range(0, 40):
            L = 2.0 ** j * l
            corner, h = lattice_cube(c - L / 2, L)
            inX = np.all((X >= corner) & (X < corner + h), 1); inY = np.all((Y >= corner) & (Y < corner + h), 1)
            M += np.outer(inY, inX) / h ** n
        nrm = np.linalg.norm(np.sqrt(b)[:, None] * M * np.sqrt(a)[None, :], 2)
        PX = l ** n * np.sum(a * (l + np.linalg.norm(X - c, axis=1)) ** (-2.0 * n))
        PY = l ** n * np.sum(b * (l + np.linalg.norm(Y - c, axis=1)) ** (-2.0 * n))
        worst[n] = max(worst[n], PX * PY / (24.0 ** n * nrm) ** 2)
print("H2: max of P_Q(mu)P_Q(nu)/(24^n * norm of the chain form)^2 (has to be <= 1):", {k: f"{v:.2e}" for k, v in worst.items()})


# ------------------------------------------------------------------ H3, n = 1
def pot(lo, hi, c, l):
    """exact integral of (l+|x-c|)^-2 over the intervals [lo,hi]"""
    def G(x):
        d = x - c
        return np.where(d >= 0, 1 / l - 1 / (l + np.abs(d)), 1 / (l + np.abs(d)) - 1 / l)
    return G(hi) - G(lo)


def blocks(K, eps0):
    L = left_ends(K)
    u = (L, L + 4.0 ** (-K), np.full(len(L), 2.0 ** K))
    lo, hi, d = [], [], []
    ends = np.concatenate([L, L + 4.0 ** (-K)])
    for k in range(K):
        for a in left_ends(k):
            best = None
            for cc in (1.5, 2.5):
                z = a + cc * 4.0 ** (-k - 1)
                h = 2.0 ** K * float(np.sum(np.log(np.abs(z - L)) - np.log(np.abs(z - L - 4.0 ** (-K)))))
                if best is None or abs(h) > best[0]:
                    best = (abs(h), z)
            assert best[0] >= 2.0 ** k / 8
            r = eps0 * 4.0 ** (-k)
            lo.append(best[1] - r); hi.append(best[1] + r); d.append(8.0 ** (-k) / (2 * r))
    lo, hi, d = map(np.array, (lo, hi, d))
    o = np.argsort(lo)
    return u, (lo[o], hi[o], d[o])


def dichotomy(meas, q, l):
    lo, hi, d = meas
    c = q + l / 2
    P = l * float(np.sum(d * pot(lo, hi, c, l)))
    in3 = (hi > q - l) & (lo < q + 2 * l)
    flat = float(np.max(d[in3])) / P if np.any(in3) else 0.0
    # largest distance from the support inside [q,q+l]
    m = (hi > q) & (lo < q + l)
    L, H = lo[m], hi[m]
    left = hi[hi <= q].max() if np.any(hi <= q) else -math.inf
    right = lo[lo >= q + l].min() if np.any(lo >= q + l) else math.inf
    h = 0.0
    if len(L):
        if L[0] > q:
            h = max(h, min(L[0] - q, (L[0] - left) / 2))
        if H[-1] < q + l:
            h = max(h, min(q + l - H[-1], (right - H[-1]) / 2))
        if len(L) > 1:
            h = max(h, float(np.max(L[1:] - H[:-1])) / 2)
    return P, flat, h / l


eps0 = 1 / 64
print("H3, n=1, eps0 = 1/64: max over Q of min(l/hole, flat ratio); the second number is sup P_Q(u_K)P_Q(v_K)")
data = {}
for K in range(2, 8):
    u, v = blocks(K, eps0)
    data[K] = (u, v)
    res = {"u": 0.0, "v": 0.0}
    top = 0.0
    for name, meas in (("u", u), ("v", v)):
        for _ in range(6000):
            i = random.randrange(len(meas[0]))
            p = random.uniform(meas[0][i], meas[1][i])
            l = 4.0 ** random.uniform(-K - 6, 4)
            q = p - l * random.random()
            P, flat, h = dichotomy(meas, q, l)
            val = min(1 / h if h > 0 else math.inf, flat if flat > 0 else math.inf)
            res[name] = max(res[name], val)
            other = v if name == "u" else u
            P2 = l * float(np.sum(other[2] * pot(other[0], other[1], q + l / 2, l)))
            top = max(top, P * P2)
    print(f"    K={K}: u {res['u']:.1f}, v {res['v']:.1f};  {top:.2f}")

# ------------------------------------------------------------------ H3, gluing, n = 1
best = 0.0
for _ in range(20000):
    K0 = random.randrange(2, 8)
    l = 4.0 ** random.uniform(-10, 14)
    c = 16.0 ** K0 + random.random() + (l * random.uniform(-1, 1) if random.random() < .7 else 16.0 ** K0 * random.uniform(-1, 1))
    Pu = Pv = 0.0
    for K, (u, v) in data.items():
        s = 16.0 ** K
        if abs(c - s) > 50 or l > 50:
            Pu += l / (l + abs(c - s)) ** 2 * 1.0 * 1.2
            Pv += l / (l + abs(c - s)) ** 2 * 4 / 3 * 1.2
        else:
            Pu += l * float(np.sum(u[2] * pot(u[0] + s, u[1] + s, c, l)))
            Pv += l * float(np.sum(v[2] * pot(v[0] + s, v[1] + s, c, l)))
    best = max(best, Pu * Pv)
print("H3, gluing, n=1, blocks K=2..7 at 16^K: sup P_Q(u)P_Q(v) =", round(best, 2))

# ------------------------------------------------------------------ H6
ok, cnt = True, 0
idx = [sum(d * 4 ** e for e, d in enumerate(ds)) for ds in
       [(a, b, c, d) for a in (0, 3) for b in (0, 3) for c in (0, 3) for d in (0, 3)]]
for _ in range(20000):
    th = Fr(random.randint(1, 64), 64)
    i = random.choice(idx)                       # unit scale: k = 0, G = [i, i+1]
    l = th * Fr(random.randint(257, 1024), 1024)  # theta/4 < l <= theta
    q = Fr(i) - l + (1 + l) * Fr(random.randint(1, 4096), 4096)   # all positions with Q meeting G
    if not (q <= i + 1 and q + l > i):
        continue
    ok &= i - th <= q and q + l <= i + 1 + th
    ok &= all(i2 == i or i2 + 1 < i - th or i2 >= i + 1 + th for i2 in idx)
    ok &= (1 + 2 * th) / l < 12 / th
    cnt += 1
print("H6: Q in G_theta, no other mass in G_theta, l(G_theta)/l(Q) < 12/theta:", ok, "tested", cnt)
