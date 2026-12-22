# Curated by Paata Ivanisvili
# Tests of the steps of the proof, in the coordinate with the saddle s at infinity:
# P(w) = w^3 - 3 g w + d, g = f^2 > 1/2, Re d < 0, Im d < 0,  N(w) = w^2 - g + 2 g |w|^2 - d conj(w).
import sys
import numpy as np

rng = np.random.default_rng(5)
M = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
cnt = dict(roots=0, order=0, crit=0, types=0, far=0, axes=0, gam=0, delt=0, wrong=0)
npts = {3: 0, 5: 0}


def chord2(w, v):
    return abs(w - v) ** 2 / (1 + abs(v) ** 2)      # times 4/(1+|w|^2)


def bad(what, *a):
    cnt["wrong"] += 1
    if cnt["wrong"] < 20:
        print("WRONG", what, a)


for it in range(M):
    g = 0.5 + 10 ** rng.uniform(-5, 3)
    f = np.sqrt(g)
    scale = rng.choice([1.0, f ** 3, f])
    a, b = scale * 10 ** rng.uniform(-4, 2), scale * 10 ** rng.uniform(-4, 2)
    d = -a - 1j * b
    P = lambda w: w ** 3 - 3 * g * w + d
    dP = lambda w: 3 * w ** 2 - 3 * g
    X = lambda w: -np.conj(dP(w) / P(w)) + 3 * w / (1 + abs(w) ** 2)
    r = np.roots([1, 0, -3 * g, d])
    q1 = [w for w in r if w.real > 0 and w.imag > 0]
    q2 = [w for w in r if w.real < 0 and w.imag > 0]
    q3 = [w for w in r if w.real < 0 and w.imag < 0]
    cnt["roots"] += 1
    if not (len(q1) == len(q2) == len(q3) == 1):
        bad("quadrants", g, d, r)
        continue
    w1, w2, w3 = q1[0], q2[0], q3[0]
    if not abs(w1) > abs(w2) > abs(w3):
        bad("order", g, d, r)
    # axes
    for x in f * 10 ** rng.uniform(-2, 2, 4) * rng.choice([-1, 1], 4):
        cnt["axes"] += 1
        if np.sign(X(x + 0j).imag) != np.sign(x * x - g):
            bad("real axis", g, d, x)
        if not X(1j * x).real < 0:
            bad("imaginary axis", g, d, x)
    # critical points: y = b x/(a - 2x), quartic in x (x = -X of the report)
    pol = np.polyadd(np.polymul(np.polymul([2, -a], [2, -a]), [2 * g + 1, a, -g]),
                     np.polyadd([(2 * g - 1) * b * b, 0, 0], np.polymul([b * b, 0], [-2, a])))
    xs = np.roots(pol)
    xs = np.real(xs[abs(xs.imag) < 1e-9 * (1 + abs(xs))])
    crit = []
    for x in xs:
        w = x + 1j * b * x / (a - 2 * x)
        N = w ** 2 - g + 2 * g * abs(w) ** 2 - d * np.conj(w)
        if abs(N) > 1e-6 * (abs(w) ** 2 * (1 + 2 * g) + g + abs(d * w)):
            continue
        num, den = abs(g - w * w), 2 * abs(w) * abs(w + g * np.conj(w))
        C = np.cos(2 * np.angle(w))
        h = 2 * C + g * (2 - 1 / abs(w) ** 2)
        crit.append((w, num / den, h, C))
    nq = lambda s, t: [c for c in crit if np.sign(c[0].real) == s and np.sign(c[0].imag) == t]
    c1, c2, c3, c4 = nq(1, 1), nq(-1, 1), nq(-1, -1), nq(1, -1)
    cnt["crit"] += 1
    if not (len(c1) == 1 and len(c2) == 0 and len(c3) == 1 and len(c4) in (0, 2)):
        if min([abs(c[1] - 1) for c in c4] + [1]) > 1e-3:
            bad("number of critical points", g, d, crit)
        continue
    npts[3 + len(c4)] += 1
    ok = c1[0][1] > 1 and c1[0][2] < -1 + 1e-9 and c3[0][1] < 1 and c3[0][2] > 1 - 1e-9
    ok = ok and all(abs(c[2]) < 1 + 1e-9 for c in c4)
    if len(c4) == 2:
        ok = ok and (c4[0][1] - 1) * (c4[1][1] - 1) < 0
    cnt["types"] += 1
    if not ok:
        bad("types", g, d, crit)
    for (w, t, h, C) in crit:              # saddle iff 4g(h+C) > h^2 - 2hC - 3
        lhs = 4 * g * (h + C) - (h * h - 2 * h * C - 3)
        if abs(t - 1) > 1e-6 and (t < 1) != (lhs > 0):
            bad("type formula", g, d, w, t, lhs)
    for (w, t, h, C) in c4:
        if t < 1:                          # third saddle: farthest point must be w2
            cnt["far"] += 1
            if not chord2(w, w2) > max(chord2(w, w1), chord2(w, w3)):
                bad("farthest point of the third saddle", g, d, w)
    if not chord2(c3[0][0], w1) > max(chord2(c3[0][0], w2), chord2(c3[0][0], w3)):
        bad("farthest point of c3", g, d)
    # barriers: P(w) = lam P(F), lam > 1
    for F, name in ((f, "gam"), (-f, "delt")):
        p = P(F)
        for lam in 1 + 10 ** rng.uniform(-4, 4, 4):
            for w in np.roots([1, 0, -3 * g, d - lam * p]):
                darg = (dP(w) * X(w) / P(w)).imag
                if name == "gam":
                    if w.real < 0:
                        continue           # third preimage arc, from -2f
                    cnt[name] += 1
                    if not (darg * w.imag < 0):     # upper arc: arg P decreases; lower arc: increases
                        bad("Gamma_f crossing", g, d, lam, w, darg)
                else:
                    if not (w.real < 0 and w.imag > 0):
                        continue
                    cnt[name] += 1
                    if not darg > 0:
                        bad("Gamma_-f crossing in Q2", g, d, lam, w, darg)
print(cnt)
print("configurations with 3 and 5 critical points:", npts)
