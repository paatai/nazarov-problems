# Curated by Paata Ivanisvili
"""Checks for the explicit supersolution of the weak-type (1,1) problem with A_1 weights (N027 (a)).

S = 2Q,  K = 84(Q+1)log(1+Q)+4Q,  r = S|f|,
G   = K F + (1-lam)^2 (3w-(1+r)w^2/(S^2 m)-m) - 42 m (1+r)log(1+r)
B1  = min(w,G) for |f|<=1/2,  B1 = w for |f|>1/2
B   = inf_{t>0} B1(tF, tf, t lam, w, m)

Part 1  exact symbolic check of the second derivative used in the proof (sympy)
Part 2  worst case of the second derivative over the whole parameter box (random search + local ascent)
Part 3  one-step inequality on the original domain D_Q (random splittings on many scales + adversarial search)
Part 4  the same for B, with the infimum over one common finite set of t (this preserves the inequality exactly)
Part 5  obstacle, positivity, size
Part 6  mutation tests: the test must detect wrong constants
"""
import numpy as np, sympy as sp, sys
rng = np.random.default_rng(20261221)
QS = [1.0, 1.25, 2.0, 5.0, 40.0, 1e3, 1e6]


def constants(Q, M=42.0, kfac=1.0):
    return 2 * Q, kfac * (2 * M * (Q + 1) * np.log1p(Q) + 4 * Q)


def B1(F, f, lam, w, m, Q, D=3.0, M=42.0, kfac=1.0):
    S, K = constants(Q, M, kfac)
    r = S * np.abs(f)
    G = K * F + (1 - lam) ** 2 * (D * w - (1 + r) * w * w / (S * S * m) - m) - M * m * (1 + r) * np.log1p(r)
    return np.where(np.abs(f) > 0.5, w, np.minimum(w, G))


# ---------------------------------------------------------------- Part 1
def part1():
    t = sp.symbols('t', real=True)
    F, k1, f, al, y, be, w, ga, S, K = sp.symbols('F k1 f al y be w ga S K', real=True)
    # m = 1, sigma = w/S, rho = 1+S|f| on a segment with f>0 or f<0 (sign s0), y = 1-lam
    s0 = sp.symbols('s0')
    ft, yt, sg = f + al * t, y + be * t, w + ga * t          # sg = sigma
    rho = 1 + S * s0 * ft
    G = K * (F + k1 * t) + yt ** 2 * (3 * S * sg - rho * sg ** 2 - 1) - 42 * rho * sp.log(rho)
    G2 = sp.diff(G, t, 2).subs(t, 0)
    e = S * s0 * al
    rho0 = 1 + S * s0 * f
    A = 3 * S * w - rho0 * w ** 2 - 1
    A1 = 3 * S * ga - e * w ** 2 - 2 * rho0 * w * ga
    A2 = -4 * e * w * ga - 2 * rho0 * ga ** 2
    claimed = 2 * be ** 2 * A + 4 * y * be * A1 + y ** 2 * A2 - 42 * e ** 2 / rho0
    d = sp.simplify(sp.expand(G2 - claimed))
    print('Part 1: symbolic difference of second derivatives =', d)
    assert d == 0


# ---------------------------------------------------------------- Part 2
def second(Q, rho, sig, y, e, be, ga, M=42.0, D=3.0):
    S = 2 * Q
    A = D * S * sig - rho * sig ** 2 - 1
    A1 = D * S * ga - e * sig ** 2 - 2 * rho * sig * ga
    A2 = -4 * e * sig * ga - 2 * rho * ga ** 2
    return 2 * be ** 2 * A + 4 * y * be * A1 + y ** 2 * A2 - M * e ** 2 / rho


def part2(M=42.0, verbose=True):
    worst_all = -np.inf
    for Q in QS:
        S = 2 * Q
        n = 400000
        lu = lambda a, b: np.exp(rng.uniform(np.log(a), np.log(b), n)) if b > a else np.full(n, a)
        rho = np.where(rng.random(n) < .2, 1 + Q, lu(1, 1 + Q)); sig = np.where(rng.random(n) < .3, 1.0, lu(1 / S, 1))
        y = np.where(rng.random(n) < .3, 1.0, rng.random(n)); e = np.ones(n) * rng.choice([-1., 1.], n)
        be = rng.choice([-1., 1.], n) * np.where(rng.random(n) < .6, 1.0, rng.random(n)) / S
        ga = rng.choice([-1., 1.], n) * lu(1e-4 / S, 1e4)
        P = np.array([rho, sig, y, be, ga]); val = second(Q, rho, sig, y, e, be, ga, M) * rho      # |e|=1
        idx = np.argsort(-val)[:2000]; P = P[:, idx]; e = e[idx]; val = val[idx]
        step = 0.3
        for it in range(400):
            N = P * np.exp(step * rng.normal(size=P.shape))
            N[0] = np.clip(N[0], 1, 1 + Q); N[1] = np.clip(N[1], 1 / S, 1); N[2] = np.clip(N[2], 0, 1)
            N[3] = np.clip(N[3], -1 / S, 1 / S)
            v = second(Q, N[0], N[1], N[2], e, N[3], N[4], M) * N[0]
            b = v > val; P[:, b] = N[:, b]; val[b] = v[b]
            if it % 50 == 49: step *= 0.6
        worst_all = max(worst_all, val.max())
        if verbose: print('Part 2: Q=%-8g sup of rho*G\'\'/e^2 = %.4f  (must be <= 0)' % (Q, val.max()))
    return worst_all


# ---------------------------------------------------------------- Part 3
def splittings(Q, n):
    lu = lambda a, b: np.exp(rng.uniform(np.log(a), np.log(b), n)) if b > a else np.full(n, float(a))
    m1 = np.ones(n); m2 = np.where(rng.random(n) < .5, 1.0, lu(1, 2 * Q))
    w1 = lu(1, Q); w1 = np.where(rng.random(n) < .25, 1.0, w1); w1 = np.where(rng.random(n) < .1, Q, w1)
    w2 = m2 * lu(1, Q); w2 = np.where(rng.random(n) < .25, m2, w2); w2 = np.where(rng.random(n) < .2, np.minimum(Q * m2, np.maximum(m2, 2 * Q - w1)), w2)
    f = rng.normal(size=n) * lu(1e-3 / Q, 1.); df = rng.normal(size=n) * lu(1e-3 / Q, 1.)
    lam = 1 - rng.uniform(-1.3, 1.3, n)
    eps = np.where(rng.random(n) < .5, rng.choice([-1., 1.], n), rng.uniform(-1, 1, n))
    f1, f2, l1, l2 = f - df, f + df, lam - eps * df, lam + eps * df
    F1 = np.abs(f1) * m1 * (1 + np.where(rng.random(n) < .6, 0, lu(1e-3, 10)))
    F2 = np.abs(f2) * m2 * (1 + np.where(rng.random(n) < .6, 0, lu(1e-3, 10)))
    ok = .5 * (w1 + w2) <= Q
    return [a[ok] for a in (F1, f1, l1, w1, m1, F2, f2, l2, w2, m2)]


def gap(Q, X, fun):
    F1, f1, l1, w1, m1, F2, f2, l2, w2, m2 = X
    a = fun(F1, f1, l1, w1, m1, Q); b = fun(F2, f2, l2, w2, m2, Q)
    c = fun((F1 + F2) / 2, (f1 + f2) / 2, (l1 + l2) / 2, (w1 + w2) / 2, np.minimum(m1, m2), Q)
    return (c - (a + b) / 2) / ((w1 + w2) / 2)


def part3(fun=B1, rounds=6, n=300000, verbose=True, name='B1'):
    worst_all = np.inf
    for Q in QS:
        worst = np.inf; tot = 0
        for _ in range(rounds):
            X = splittings(Q, n); g = gap(Q, X, fun); tot += len(g); worst = min(worst, g.min())
            # adversarial local descent from the points with 0 < gap small
            idx = np.argsort(np.where(g > 1e-14, g, np.inf))[:3000]; Y = np.array([x[idx] for x in X]); gg = g[idx]
            for it in range(60):
                s = 10 ** rng.uniform(-5, -1, Y.shape[1]); Z = Y * (1 + s * rng.normal(size=Y.shape)) + 1e-6 / Q * s * rng.normal(size=Y.shape) * (np.arange(10)[:, None] % 5 < 3)
                F1, f1, l1, w1, m1, F2, f2, l2, w2, m2 = Z
                w1 = np.clip(w1, m1, Q * m1); w2 = np.clip(w2, m2, Q * m2)
                d = l2 - l1; lim = np.abs(f2 - f1); c = .5 * (l1 + l2); d = np.clip(d, -lim, lim); l1, l2 = c - d / 2, c + d / 2
                F1 = np.maximum(F1, np.abs(f1) * m1); F2 = np.maximum(F2, np.abs(f2) * m2)
                Z = np.array([F1, f1, l1, w1, m1, F2, f2, l2, w2, m2]); ok = .5 * (w1 + w2) <= Q * np.minimum(m1, m2)
                h = np.where(ok, gap(Q, Z, fun), np.inf); b = h < gg; Y[:, b] = Z[:, b]; gg[b] = h[b]
            worst = min(worst, gg.min())
        worst_all = min(worst_all, worst)
        if verbose: print('Part 3 (%s): Q=%-8g %d splittings, minimal gap/w = %.3e  (must be >= -rounding)' % (name, Q, tot, worst))
    return worst_all


# ---------------------------------------------------------------- Part 4
TH = np.exp(np.linspace(np.log(1e-3), np.log(1e3), 121))


def Bhom(F, f, lam, w, m, Q):
    out = np.array(w, float).copy()
    for t in TH: out = np.minimum(out, B1(t * F, t * f, t * lam, w, m, Q))
    return out


# ---------------------------------------------------------------- Part 5
def part5():
    for Q in QS:
        S, K = constants(Q); n = 500000
        lu = lambda a, b: np.exp(rng.uniform(np.log(a), np.log(b), n)) if b > a else np.full(n, float(a))
        m = lu(.1, 10); w = m * np.where(rng.random(n) < .2, S, lu(1, S)); f = rng.normal(size=n) * lu(1e-3 / Q, 1)
        F = np.abs(f) * m * (1 + np.where(rng.random(n) < .5, 0, lu(1e-3, 10))); lam = rng.uniform(-1, 3, n)
        b = B1(F, f, lam, w, m, Q); assert b.min() >= -1e-12 * S and (b <= w * (1 + 1e-15)).all()
        z = (np.abs(1 - lam) >= 1) | (np.abs(f) >= .5); assert np.abs(b - w)[z].max() <= 1e-9 * S
        c = B1(F, f, np.ones(n), w, m, Q); assert (c <= K * F * (1 + 1e-12) + 1e-12).all()
        m2 = m * rng.uniform(0, 1, n) + (1 - rng.uniform(0, 1, n)) * 0; ok = (w <= S * m2) & (m2 > 0)
        assert (B1(F, f, lam, w, m2, Q)[ok] >= b[ok] - 1e-9 * w[ok]).all()
        print('Part 5: Q=%-8g  0<=B1<=w, B1=w on the obstacle, B1(.,lam=1)<=K F, B1 decreasing in m: ok;  K/(Q log(1+Q)) = %.2f' % (Q, K / (Q * np.log1p(Q))))


if __name__ == '__main__':
    part1()
    w2 = part2(); assert w2 <= 1e-9
    g = part3(); assert g >= -1e-9
    g = part3(Bhom, rounds=1, n=40000, name='B'); assert g >= -1e-9
    part5()
    print('Part 6 (mutations; negative values = violation detected):')
    print('   42 -> 6 in the entropy term, worst second derivative:', '%.3f' % part2(6.0, verbose=False), '(positive = violated)')
    bad = lambda F, f, l, w, m, Q: B1(F, f, l, w, m, Q, M=1.0)
    print('   42 -> 1, minimal gap: %.3e' % part3(bad, rounds=2, verbose=False))
    bad = lambda F, f, l, w, m, Q: B1(F, f, l, w, m, Q, kfac=0.3)
    print('   K -> 0.3 K, minimal gap: %.3e' % part3(bad, rounds=2, verbose=False))
    print('ALL CHECKS PASSED')
