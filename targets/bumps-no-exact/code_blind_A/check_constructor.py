# Curated by Paata Ivanisvili
"""Written AFTER constructor_A.md was opened (for the section "Comparison" of
blind_reconstruction_A.md).  Numerical tests; no proof depends on them.

 (1) constructor, n = 1: porosity >= 1/256 and boundedness of P_Q(mu) P_Q(nu) for ALL intervals Q
     (also those that do not meet the Cantor set);
 (2) constructor, n = 2: porosity > 0 and boundedness of P_Q(mu) P_Q(nu) for all squares, and the
     divergence of || R_{mu,delta} 1 ||^2;
 (3) Section 7 of blind_reconstruction_A.md: inequality (7.5) and the bound for |Q|^2 P_mu P_nu for the
     smeared (absolutely continuous) pair, n = 1 and n = 2, with theta = 1/5000.
"""
import math
import random

import numpy as np

random.seed(3)
rng = np.random.default_rng(3)


def left_ends(k):
    a = np.zeros(1)
    for i in range(1, k + 1):
        a = np.concatenate([a, a + 3.0 * 4.0 ** (-i)])
    return np.sort(a)


K = 10
LE = [left_ends(k) for k in range(K + 3)]
CANTOR = np.sort(np.concatenate([LE[K + 2], LE[K + 2] + 4.0 ** (-K - 2)]))
MC = np.full(len(CANTOR), 1.0 / len(CANTOR))

# ---------------------------------------------------------------- (1)
z, w = [], []
ok_h = True
for k in range(K):
    u = 4.0 ** (-k - 1)
    for a in LE[k]:
        cand = [a + 1.5 * u, a + 2.5 * u]
        h = [abs(float(np.sum(MC / (c - CANTOR)))) for c in cand] if k <= 6 else [1.0, 0.0]
        i = int(np.argmax(h))
        if k <= 6:
            ok_h &= h[i] >= 2.0 ** k / 8 * (1 - 1e-9)
        z.append(cand[i])
        w.append(8.0 ** (-k))
z, w = np.array(z), np.array(w)
F = np.sort(np.concatenate([CANTOR, z]))
kap, top = math.inf, {}
for _ in range(20000):
    l = math.exp(random.uniform(math.log(4.0 ** (-K + 5)), math.log(200.0)))
    a = random.uniform(-l, 1.0) if random.random() < 0.5 else float(F[random.randrange(len(F))]) - l * random.random()
    c = a + l / 2
    inside = F[(F > a) & (F < a + l)]
    left, right = F[F <= a], F[F >= a + l]
    best = 0.0
    if len(inside):
        best = max(best, np.max(np.diff(inside)) / 2 if len(inside) > 1 else 0.0)
        # the holes next to the end points of Q: the point may be the end point itself
        lo = left[-1] if len(left) else -math.inf
        hi = right[0] if len(right) else math.inf
        best = max(best, min(inside[0] - a, (inside[0] - lo) / 2), min(a + l - inside[-1], (hi - inside[-1]) / 2))
    else:
        best = l / 2
    kap = min(kap, best / l)
    PQm = l * float(np.sum(MC * (l + np.abs(CANTOR - c)) ** -2.0))
    PQn = l * float(np.sum(w * (l + np.abs(z - c)) ** -2.0))
    sc = math.floor(-math.log(l, 4))
    top[sc] = max(top.get(sc, 0.0), PQm * PQn)
print("(1) |h(z_I)| >= 2^k/8:", ok_h, "; smallest hole / l =", round(kap, 4), "(claimed >= 1/256 =", round(1 / 256, 4), ")")
print("    max P_Q(mu)P_Q(nu) by scale:", " ".join(f"{j}:{top[j]:.2f}" for j in sorted(top)))

# ---------------------------------------------------------------- (2)
K2 = 11
at = np.concatenate([np.stack([(np.arange(2 ** k) + 0.5) * 2.0 ** (-k), np.full(2 ** k, 2.0 ** (-k))], 1) for k in range(1, K2)])
aw = np.concatenate([np.full(2 ** k, 2.0 ** (-3 * k)) for k in range(1, K2)])
g = (np.arange(4000) + 0.5) / 4000
kap2, top2 = math.inf, {}
for _ in range(3000):
    l = math.exp(random.uniform(math.log(2.0 ** (-K2 + 4)), math.log(50.0)))
    if random.random() < 0.7:
        p = at[random.randrange(len(at))] if random.random() < 0.5 else np.array([random.random(), 0.0])
        q = p - l * np.array([random.random(), random.random()])
    else:
        q = np.array([random.uniform(-l, 1.0), random.uniform(-2 * l, 1.0)])
    pts = q + l * (rng.random((400, 2)))
    dE = np.hypot(np.maximum(np.maximum(-pts[:, 0], pts[:, 0] - 1), 0), pts[:, 1])
    near = at[(at[:, 0] > q[0] - l) & (at[:, 0] < q[0] + 2 * l) & (at[:, 1] > q[1] - l) & (at[:, 1] < q[1] + 2 * l)]
    dA = np.full(len(pts), np.inf)
    if len(near):
        dA = np.sqrt(((pts[:, None, :] - near[None, :, :]) ** 2).sum(2)).min(1)
    kap2 = min(kap2, float(np.max(np.minimum(dE, dA))) / l)
    c = q + l / 2
    if l < 0.004:
        xs = np.unique(np.clip(np.concatenate([g, c[0] + l * np.linspace(-30, 30, 4001)]), 0, 1))
        mid = 0.5 * (xs[1:] + xs[:-1])
        Pm = l ** 2 * float(np.sum(np.diff(xs) * (l + np.hypot(mid - c[0], c[1])) ** -4.0))
    else:
        Pm = l ** 2 * float(np.mean((l + np.hypot(g - c[0], c[1])) ** -4.0))
    Pn = l ** 2 * float(np.sum(aw * (l + np.hypot(at[:, 0] - c[0], at[:, 1] - c[1])) ** -4.0))
    sc = math.floor(-math.log(l, 2) / 2)
    top2[sc] = max(top2.get(sc, 0.0), Pm * Pn)
inc = []
for k in range(1, 9):
    cI = (np.arange(2 ** k) + 0.5) * 2.0 ** (-k)
    h = 2.0 ** (-k)
    # int_0^1 h (|c-y|^2+h^2)^(-3/2) dy in closed form
    val = ((1 - cI) / np.hypot(1 - cI, h) + cI / np.hypot(cI, h)) / h
    inc.append(float(np.sum(2.0 ** (-3 * k) * val ** 2)))
print("(2) n=2: largest hole found / l >=", round(kap2, 4), "; max P_Q(mu)P_Q(nu) by scale:",
      " ".join(f"{j}:{top2[j]:.2f}" for j in sorted(top2)))
print("    increments of ||R_mu 1||^2 over the generations:", " ".join(f"{x:.2f}" for x in inc))

# ---------------------------------------------------------------- (3)
theta = 1 / 5000
K3 = 8
Yp, Ya, Yg, Zp, Zb, Zg = [], [], [], [], [], []


def build(n):
    Yp, Ya, Yg, Zp, Zb, Zg = [], [], [], [], [], []
    for k in range(K3):
        u = 4.0 ** (-k - 1)
        for c in (1.4, 2.6):
            Yp.append(LE[k] + c * u); Ya.append(np.full(2 ** k, 2.0 ** (-k) / ((k + 1) * (k + 2)))); Yg.append(np.full(2 ** k, 4.0 ** (-k)))
        for c in (1.8, 2.2):
            Zp.append(LE[k] + c * u); Zb.append(np.full(2 ** k, (k + 1) * 2.0 ** k * 4.0 ** (-2 * n * k))); Zg.append(np.full(2 ** k, 4.0 ** (-k)))
    return [np.concatenate(v) for v in (Yp, Ya, Yg, Zp, Zb, Zg)]


for n in (1, 2):
    Yp, Ya, Yg, Zp, Zb, Zg = build(n)
    P = np.concatenate([Yp, Zp]); Gp = np.concatenate([Yg, Zg])
    F = np.sort(np.concatenate([CANTOR, P]))
    ok75, top3, cnt = True, {}, 0
    minratio = math.inf
    while cnt < 4000:
        iy, iz = random.randrange(len(Yp)), None
        # a second point of the other kind, near or far
        d = np.abs(Zp - Yp[iy])
        iz = int(np.argsort(d)[min(len(d) - 1, int(rng.geometric(0.3)) - 1)]) if random.random() < 0.7 else random.randrange(len(Zp))
        y1 = Yp[iy] + theta * Yg[iy] * (random.random() - 0.5)
        z1 = Zp[iz] + theta * Zg[iz] * (random.random() - 0.5)
        lo, hi = min(y1, z1), max(y1, z1)
        l = (hi - lo) * math.exp(random.expovariate(1.0)) * (1 + 1e-6)
        if l > 100 or l < 4.0 ** (-K3 + 3):
            continue
        a = hi - l + (lo - (hi - l)) * random.random()
        # the point s of (7.4): the best hole is at least as good; take the midpoint of the largest gap of F in J
        ins = np.concatenate([[a], F[(F > a) & (F < a + l)], [a + l]])
        gaps = np.diff(ins)
        i = int(np.argmax(gaps))
        s = 0.5 * (ins[i] + ins[i + 1])
        hole = float(np.min(np.abs(F - s)))
        if hole < l / 240:
            ok75 = False
        dist = np.abs(s - P)
        ok75 &= bool(np.all(Gp <= 4820 * dist * (1 + 1e-9)))
        ok75 &= bool(np.all(dist - theta * Gp / 2 >= dist / 2 - 1e-15))
        minratio = min(minratio, float(np.min(dist / Gp)))
        # potentials of the smeared measures, upper bound through the last coordinate
        Pm = float(np.sum(Ya * (np.abs(s - Yp) - theta * Yg / 2) ** (-2.0 * n)))
        Pn = float(np.sum(Zb * (np.abs(s - Zp) - theta * Zg / 2) ** (-2.0 * n)))
        sc = math.floor(-math.log(l, 4))
        top3[sc] = max(top3.get(sc, 0.0), l ** (2 * n) * Pm * Pn)
        cnt += 1
    print(f"(3) n={n}: (7.5) and g(p) <= 4820|p-s|: {ok75}; smallest |p-s|/g(p) = {minratio:.4f}")
    print("    max |Q|^2 P_mu P_nu by scale:", " ".join(f"{j}:{top3[j]:.1e}" for j in sorted(top3)))
