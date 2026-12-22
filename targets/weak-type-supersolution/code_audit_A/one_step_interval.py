# Curated by Paata Ivanisvili
"""Audit A of N027: rigorous test of the one-step inequality at grid points (independent of code_A).

All data are rational and exact; only log is enclosed by ball arithmetic (128 bits).  For a splitting (V,V_+,V_-) we compute an
enclosure of D = B1(V) - (B1(V_+)+B1(V_-))/2.  Result classes:
   pos   the enclosure is positive (inequality certified, strict)
   zero  equality for a structural reason, decided exactly: B1 = w at all three points, or B1 = G at all three points, f,
         lambda, m do not change and either w does not change or lambda = 1 (then G is affine along the segment), or f = 0,
         lambda = 1 at all three points (then G = K F)
   open  the enclosure contains 0 and none of the above (listed; none is expected)
   neg   the enclosure is negative (inequality violated)
Splittings of type 1: random points of a tensor grid in weights/minima, f, lambda, multiplier eps in {0,+-1/2,+-1}, F; the grid
contains the degenerate cases m_+ != m_-, w_+- = m_+-, w_+- = Q m_+-, F = |f|m, f_+ f_- < 0, |f| = 1/2, |f| > 1/2, |1-lambda| = 1,
> 1, df = 0, w_+- up to (2Q-1)m.  The grid in f is refined at the scale 1/(84 log(1+Q)) where B1 < w is possible.
Splittings of type 2: near the worst direction of the second derivative (second_derivative.py), steps of all sizes.
usage: python3 one_step_interval.py [number of splittings per Q and type] [seed]
"""
import random, sys
from flint import arb, fmpq, ctx
ctx.prec = 128
H = fmpq(1, 2)


class Fun:
    def __init__(self, Q, ent=42, kfac=None):
        self.Q = Q
        self.S = 2 * Q
        self.ent = ent
        L = arb(1 + Q).log()
        self.K = 2 * ent * arb(Q + 1) * L + arb(4 * Q)
        if kfac is not None:
            self.K = self.K * arb(kfac)
        self.cache = {}

    def rhologrho(self, af):
        v = self.cache.get(af)
        if v is None:
            r = arb(1 + self.S * af)
            v = r * r.log()
            if len(self.cache) < 200000:
                self.cache[af] = v
        return v

    def G(self, F, f, lam, w, m):
        af = abs(f)
        poly = (1 - lam) ** 2 * (3 * w - (1 + self.S * af) * w * w / (self.S ** 2 * m) - m)
        return self.K * arb(F) + arb(poly) - self.ent * arb(m) * self.rhologrho(af)

    def B1(self, V):
        """returns (enclosure, branch) with branch 'w' (B1 = w for sure), 'G' (B1 = G < w for sure), '?'"""
        F, f, lam, w, m = V
        if abs(f) > H:
            return arb(w), 'w'
        g = self.G(F, f, lam, w, m)
        d = g - arb(w)
        if d >= 0:
            return arb(w), 'w'
        if d < 0:
            return g, 'G'
        return g.union(arb(w)), '?'


def scale(Q):
    x = 1.0 / (84 * float(arb(1 + Q).log()))
    return fmpq(int(x * 2 ** 30), 2 ** 30)


def grids(Q):
    q = [fmpq(1), (1 + Q) / 2, Q]
    fs = [fmpq(0)]
    L = scale(Q)
    small = [L * z for z in (fmpq(1, 100), fmpq(1, 20), fmpq(1, 8), fmpq(1, 4), fmpq(2, 5), fmpq(3, 5), fmpq(4, 5), fmpq(1), fmpq(6, 5))]
    for z in small * 3 + [1 / (200 * Q), 1 / (20 * Q), 1 / (3 * Q), fmpq(1, 50), fmpq(1, 9), fmpq(3, 10), fmpq(9, 20), H, fmpq(51, 100), fmpq(7, 5)]:
        fs += [z, -z]
    ys = [fmpq(0), fmpq(1, 20), fmpq(3, 10), fmpq(3, 5), fmpq(9, 10), fmpq(99, 100), fmpq(1), fmpq(11, 10), fmpq(2)]
    ys += [-y for y in ys[1:]]
    eps = [fmpq(0), H, -H, fmpq(1), fmpq(-1)]
    xs = [fmpq(0), fmpq(0), 1 / (1000 * Q), fmpq(1, 10), fmpq(3)]
    mus = [fmpq(1), fmpq(1), fmpq(11, 10), (1 + Q) / 2 + 1, Q + 1, 2 * Q]
    return q, fs, ys, eps, xs, mus


def classify(fun, Vp, Vm, cnt, br, opens, wst):
    Fp, fp, lp, wp, mp = Vp
    Fm, fm, lm, wm, mm = Vm
    Q = fun.Q
    for F, f, l, w, m in (Vp, Vm):
        assert m > 0 and F >= abs(f) * m and m <= w <= Q * m
    V = tuple((x + z) / 2 for x, z in zip(Vp[:4], Vm[:4])) + (min(mp, mm),)
    assert V[3] <= Q * V[4] and abs(lp - lm) <= abs(fp - fm)
    a, b, c = fun.B1(V), fun.B1(Vp), fun.B1(Vm)
    D = a[0] - (b[0] + c[0]) / 2
    key = a[1] + b[1] + c[1]
    if key == 'www':
        k = 'zero'                                      # w = (w_+ + w_-)/2 exactly
    elif D > 0:
        k = 'pos'
    elif D < 0:
        k = 'neg'
    elif key == 'GGG' and fp == fm and lp == lm and ((mp == mm and (wp == wm or lp == 1)) or (fp == 0 and lp == 1)):
        k = 'zero'
    else:
        k = 'open'
        opens.append((V, Vp, Vm, key))
    cnt[k] += 1
    br[key] = br.get(key, 0) + 1
    if k in ('pos', 'neg'):
        rel = float(D.mid()) / float(V[3])
        if wst[0] is None or rel < wst[0]:
            wst[0] = rel


def rat(x):
    return fmpq(int(x * 2 ** 40), 2 ** 40)


def type2(Q, rnd):
    """splitting close to the worst direction: m_+ = m_- = 1 or m_- > 1, |dlambda| = |df|, dsigma aligned"""
    S = float(2 * Q)
    L = float(scale(Q))
    f = rnd.choice((-1, 1)) * L * rnd.choice((0, 1e-3, .02, .1, .3, .6))
    y = rnd.choice((-1, 1)) * rnd.choice((.05, .2, .4, .5, .55, .6, .7, .9))
    sg = min(.5, max(1 / S, rnd.choice((.5, .49, .4, .25, .1, .01))))
    df = L * rnd.choice((1, .3, .1, .01, 1e-3)) * rnd.uniform(.3, 1) * rnd.choice((-1, 1))
    b = rnd.choice((-1, 1))
    rho = 1 + S * abs(f)
    a = rho / S
    e = S * df * (1 if f >= 0 else -1)
    g = b * (3 - 2 * a * sg) - y * sg
    ds = g * e / rho / y * rnd.uniform(.8, 1.2)
    w, dw = rat(sg * S), rat(ds * S)
    w = min(w, Q)
    w = max(w, fmpq(1))
    lim = w - 1
    if abs(dw) > lim:
        dw = lim if dw > 0 else -lim
    dl = -b * (1 if f >= 0 else -1) * rat(df)          # y' = b e/S = b sign(f) f'
    f, df = rat(f), rat(df)
    lam = 1 - rat(y)
    mp = mm = fmpq(1)
    wp, wm = w + dw, w - dw
    if wp > Q:
        mp = wp / Q
    if wm > Q:
        mm = wm / Q
    if rnd.random() < .2:
        if dw > 0:
            mp = max(mp, wp / min(Q, fmpq(2)))
        else:
            mm = max(mm, wm / min(Q, fmpq(2)))
    fp, fm = f + df, f - df
    return (abs(fp) * mp, fp, lam + dl, wp, mp), (abs(fm) * mm, fm, lam - dl, wm, mm)


def test(Q, n, rnd, ent=42, kfac=None, verbose=True, typ=1):
    fun = Fun(Q, ent, kfac)
    q, fs, ys, eps, xs, mus = grids(Q)
    cnt = dict(pos=0, zero=0, open=0, neg=0)
    br = {}
    wst = [None]
    opens = []
    done = 0
    while done < n:
        if typ == 2:
            Vp, Vm = type2(Q, rnd)
            done += 1
            classify(fun, Vp, Vm, cnt, br, opens, wst)
            continue
        mp, mm = fmpq(1), rnd.choice(mus)
        if rnd.random() < .5:
            mp, mm = mm, mp
        wp, wm = mp * rnd.choice(q), mm * rnd.choice(q)
        m = min(mp, mm)
        r = rnd.random()
        if r < .35:                                     # push one side to the largest value allowed by <w> <= Qm
            if mp == m:
                wm = min(Q * mm, max(mm, 2 * Q * m - wp))
            else:
                wp = min(Q * mp, max(mp, 2 * Q * m - wm))
        w = (wp + wm) / 2
        if w > Q * m:
            continue
        done += 1
        fp, fm = rnd.choice(fs), rnd.choice(fs)
        if rnd.random() < .3:                           # small steps
            fm = fp + (fm - fp) / 64
        y = rnd.choice(ys)
        dl = rnd.choice(eps) * (fp - fm) / 2
        lp, lm = 1 - y + dl, 1 - y - dl
        Fp = abs(fp) * mp * (1 + rnd.choice(xs)) + (rnd.choice(xs) / Q ** 2 if rnd.random() < .3 else 0)
        Fm = abs(fm) * mm * (1 + rnd.choice(xs)) + (rnd.choice(xs) / Q ** 2 if rnd.random() < .3 else 0)
        classify(fun, (Fp, fp, lp, wp, mp), (Fm, fm, lm, wm, mm), cnt, br, opens, wst)
    if verbose:
        print('type %d  Q=%-8s n=%d  %s  smallest nonzero D/w = %.3e   branches (V,V+,V-): %s'
              % (typ, Q, n, cnt, wst[0], dict(sorted(br.items(), key=lambda z: -z[1]))), flush=True)
    return cnt, opens


if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 40000
    rnd = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 2027)
    bad = 0
    for Q in (fmpq(1), fmpq(5, 4), fmpq(2), fmpq(7, 2), fmpq(10), fmpq(100), fmpq(10 ** 4), fmpq(10 ** 6)):
        for typ in (1, 2):
            c, o = test(Q, n, rnd, typ=typ)
            bad += c['neg'] + c['open']
            for z in o[:5]:
                print('   open case:', z)
    print('violations or undecided cases:', bad)
    print('mutations (a correct test must find violations):')
    for ent, kf in ((18, None), (10, None), (42, fmpq(1, 10))):
        tot = 0
        for Q in (fmpq(2), fmpq(100), fmpq(10 ** 4), fmpq(10 ** 6)):
            for typ in (1, 2):
                c, _ = test(Q, n, rnd, ent=ent, kfac=kf, verbose=False, typ=typ)
                tot += c['neg']
        print('   entropy constant %s (K changed accordingly), extra factor of K: %s -> %d violations' % (ent, kf, tot))
    assert bad == 0
    print('ALL CHECKS PASSED')
