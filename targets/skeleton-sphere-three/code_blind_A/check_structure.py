# Curated by Paata Ivanisvili
# Tests of the steps of the proof, in the coordinate with the saddle s at infinity:
# P(w) = w^3 - 3 g w + d, g = f^2 > 1/2, Re d < 0, Im d < 0,  N(w) = w^2 - g + 2 g |w|^2 - d conj(w).
# A case whose double precision test fails is repeated with 60 digits (recheck); only failures
# that persist are counted as wrong.
import sys
import mpmath as mp
import numpy as np

mp.mp.dps = 60

rng = np.random.default_rng(5)
M = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
cnt = dict(roots=0, crit=0, types=0, far=0, axes=0, gam=0, delt=0, rechecked=0, wrong=0)
npts = {3: 0, 5: 0}


def chord2(w, v):
    return abs(w - v) ** 2 / (1 + abs(v) ** 2)      # times 4/(1+|w|^2)


def bad(what, *a):
    cnt["wrong"] += 1
    if cnt["wrong"] < 20:
        print("WRONG", what, a)


def recheck(g, a, b):
    """Critical points and their types with 60 digits. Returns (ok, number of critical points incl. s)."""
    g, a, b = mp.mpf(g), mp.mpf(a), mp.mpf(b)
    d = mp.mpc(-a, -b)
    # (4x^2-4ax+a^2)((2g+1)x^2+ax-g) + (2g-1)b^2x^2 + b^2 x(a-2x)
    co = [4 * (2 * g + 1), 4 * a - 4 * a * (2 * g + 1),
          -4 * g - 4 * a * a + a * a * (2 * g + 1) + (2 * g - 1) * b * b - 2 * b * b,
          4 * a * g + a ** 3 + a * b * b, -g * a * a]
    crit = []
    for x in mp.polyroots(co, maxsteps=500, extraprec=400):
        if abs(mp.im(x)) > mp.mpf(10) ** -30 * (1 + abs(x)):
            continue
        x = mp.re(x)
        w = mp.mpc(x, b * x / (a - 2 * x))
        assert abs(w * w - g + 2 * g * abs(w) ** 2 - d * mp.conj(w)) < mp.mpf(10) ** -20 * (1 + abs(w) ** 2) * (1 + g + abs(d))
        C = mp.cos(2 * mp.arg(w))
        h = 2 * C + g * (2 - 1 / abs(w) ** 2)
        crit.append((w, abs(g - w * w) / (2 * abs(w) * abs(w + g * mp.conj(w))), h, C))
    r = mp.polyroots([1, 0, -3 * g, d], maxsteps=500, extraprec=400)
    w1 = [w for w in r if mp.re(w) > 0][0]
    w2 = [w for w in r if mp.re(w) < 0 and mp.im(w) > 0][0]
    w3 = [w for w in r if mp.re(w) < 0 and mp.im(w) < 0][0]
    ch = lambda w, v: abs(w - v) ** 2 / (1 + abs(v) ** 2)
    q = lambda sx, sy: [c for c in crit if mp.sign(mp.re(c[0])) == sx and mp.sign(mp.im(c[0])) == sy]
    c1, c2, c3, c4 = q(1, 1), q(-1, 1), q(-1, -1), q(1, -1)
    ok = mp.im(w1) > 0 and abs(w1) > abs(w2) > abs(w3)
    ok = ok and len(c1) == 1 and len(c2) == 0 and len(c3) == 1 and len(c4) in (0, 2)
    ok = ok and c1[0][1] > 1 and c1[0][2] < -1 and c3[0][1] < 1 and c3[0][2] > 1
    ok = ok and all(abs(c[2]) < 1 for c in c4) and (len(c4) == 0 or (c4[0][1] - 1) * (c4[1][1] - 1) < 0)
    ok = ok and all((c[1] < 1) == (4 * g * (c[2] + c[3]) > c[2] ** 2 - 2 * c[2] * c[3] - 3) for c in crit)
    ok = ok and all(ch(c[0], w2) > max(ch(c[0], w1), ch(c[0], w3)) for c in c4 if c[1] < 1)
    ok = ok and ch(c3[0][0], w1) > max(ch(c3[0][0], w2), ch(c3[0][0], w3))
    return bool(ok), 3 + len(c4)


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
    fail = not (len(c1) == 1 and len(c2) == 0 and len(c3) == 1 and len(c4) in (0, 2))
    if not fail:
        ok = c1[0][1] > 1 and c1[0][2] < -1 and c3[0][1] < 1 and c3[0][2] > 1
        ok = ok and all(abs(c[2]) < 1 for c in c4)
        if len(c4) == 2:
            ok = ok and (c4[0][1] - 1) * (c4[1][1] - 1) < 0
        for (w, t, h, C) in crit:          # saddle iff 4g(h+C) > h^2 - 2hC - 3
            ok = ok and (t < 1) == (4 * g * (h + C) - (h * h - 2 * h * C - 3) > 0)
        for (w, t, h, C) in c4:
            if t < 1:                      # third saddle: farthest point must be w2
                cnt["far"] += 1
                ok = ok and chord2(w, w2) > max(chord2(w, w1), chord2(w, w3))
        ok = ok and chord2(c3[0][0], w1) > max(chord2(c3[0][0], w2), chord2(c3[0][0], w3))
        cnt["types"] += 1
        fail = not ok
    nc = 3 + len(c4)
    if fail:
        cnt["rechecked"] += 1
        good, nc = recheck(g, a, b)
        if not good:
            bad("critical points (60 digits)", g, d)
    npts[nc] = npts.get(nc, 0) + 1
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
