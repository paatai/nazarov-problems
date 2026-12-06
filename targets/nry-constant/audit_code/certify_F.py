"""Hostile audit: an independent certificate of Lemma F (J <= kappa on F, equality only at (s*,t*,0)).

Method (different from both certificates of constructor_A, which are 3D centered-form branch and bound with arb):
all arithmetic is EXACT rational arithmetic (gmpy2.mpq); range bounds are Taylor forms at box centres,
  P(sc+u, tc+v) = sum d_ab u^a v^b,  |u|<=rs, |v|<=rt   =>   P >= d_00 - sum_{(a,b)!=0} |d_ab| rs^a rt^b,
with kappa entering through a rational enclosure [kl, kh] (coefficients d_ab become rational intervals).

Coordinates (s,t,c), F = {s>=0, 0<=t<=1, c>=0, s(1-t)+c<=1}.  J = Num/Den with Den = 12(1+st)(2-c-s(1-t)^2) > 0 on F.
Phi := kappa*Den - Num = alpha(s,t) + beta(s,t) c + 3 c^2           (convex in c),
alpha = a(t) s^2 + b(t) s + 24 kappa,  a = (1-t)^2 (t^2+2t+3-12 kappa t) > 0 for t<1,
D(t) := 4 a (24 kappa) - b^2.

Part A (analytic, derive_J.py): st >= 8  =>  J <= 3/(4(1+st)) <= 1/12 < kappa.
Part B (face c=0): alpha >= 0 on {s>=0, 0<=t<=1}, equality only at (s*,t*):
   t=1: alpha = 24 kappa (1+s) > 0.  t<1: on each t-interval certify b > 0 (then alpha >= 24 kappa) or D > 0
   (then alpha > 0 for every real s); on I* = [tL,tR] containing t* certify D'' > 0; with D(t*) = D'(t*) = 0
   (exact, algebra_check.py) Taylor's formula gives D >= 0 on I*, equality only at t*.
Part C (c > 0): on boxes covering {(s,t) in [0,16]x[0,1]: s(1-t)<=1, st<=8} certify one of
   (C1) beta > 0                         => Phi > alpha >= 0 for c > 0 (uses Part B)
   (C2) 12 alpha - beta^2 > 0            => Phi > 0 for every real c
   (C3) beta + 6 cmax <= 0 and Phi(s,t,cmax) > 0, cmax = 1 - s(1-t)   => Phi decreasing on [0,cmax], Phi > 0 there
   Boxes with s_lo(1-t_hi) > 1 (empty fibre) or s_lo t_lo >= 8 (Part A) are discarded.
"""
import sys
import time
from math import comb
import sympy as sp
from gmpy2 import mpq

S, Tt, K, C = sp.symbols('s t k c')
Num = -(3 * C ** 2 - 4 * C * S * Tt + 6 * C * S - 4 * C + S ** 2 * Tt ** 4 - 4 * S ** 2 * Tt + 3 * S ** 2 + 4 * S * Tt ** 3 - 4 * S)
Den = 12 * (1 + S * Tt) * (2 - C - S * (1 - Tt) ** 2)
Phi = sp.expand(K * Den - Num)
assert sp.Poly(Phi, C).coeff_monomial(C ** 2) == 3
alpha = sp.expand(Phi.subs(C, 0))
beta = sp.expand(sp.Poly(Phi, C).coeff_monomial(C))
a_t = sp.Poly(alpha, S).coeff_monomial(S ** 2)
b_t = sp.Poly(alpha, S).coeff_monomial(S)
assert sp.expand(sp.Poly(alpha, S).coeff_monomial(1) - 24 * K) == 0
D_t = sp.expand(4 * a_t * 24 * K - b_t ** 2)
D2_t = sp.expand(sp.diff(D_t, Tt, 2))
cmax = 1 - S * (1 - Tt)
G2 = sp.expand(12 * alpha - beta ** 2)
G3a = sp.expand(beta + 6 * cmax)
G3b = sp.expand(Phi.subs(C, cmax))


def coeffs(expr, vars_):
    """dict e -> dict (exponents of vars_) -> mpq, e = power of kappa"""
    P = sp.Poly(sp.expand(expr), K, *vars_)
    out = {}
    for mon, cf in P.terms():
        e, rest = mon[0], mon[1:]
        cf = sp.Rational(cf)
        out.setdefault(e, {})[rest] = mpq(int(cf.p), int(cf.q))
    return out


# ---------------- rigorous enclosures of t*, kappa ----------------
def p6(x):
    return x ** 6 + 2 * x ** 5 + 8 * x ** 4 + 6 * x ** 3 + 7 * x ** 2 + 16 * x - 4


def kappa_of(x):  # kappa = J(sigma(t*), t*, 0) reduced mod p6 (algebra_check.py); increasing for x > 0
    return x ** 5 / 30 + x ** 4 / 20 + x ** 3 / 30 + x ** 2 / 60 + x / 10 + mpq(1, 15)


def sigma(x):
    return x ** 5 / 36 - x ** 4 / 12 + 5 * x ** 3 / 36 - 19 * x ** 2 / 36 + 4 * x / 3 + mpq(7, 9)


tl, th = mpq(0), mpq(1)
assert p6(tl) < 0 < p6(th)  # p6' > 0 on [0,1], so exactly one root t* in (0,1)
for _ in range(160):
    tm = (tl + th) / 2
    if p6(tm) < 0:
        tl = tm
    else:
        th = tm
KL, KH = kappa_of(tl), kappa_of(th)
assert KL < KH and KH - KL < mpq(1, 10 ** 40)


def kappa_pow_iv(e):
    return (KL ** e, KH ** e)


# ---------------- exact Taylor-form range bounds ----------------
def shift1(cs, x0):
    """coefficients (list, index = power) of p(x0 + u) given p(x) coefficients cs"""
    n = len(cs)
    out = []
    for a in range(n):
        acc = mpq(0)
        for i in range(a, n):
            if cs[i]:
                acc += cs[i] * comb(i, a) * x0 ** (i - a)
        out.append(acc)
    return out


def taylor2(cd, sc, tc):
    """cd: dict (i,j)->mpq ; returns dict (a,b)->mpq of P(sc+u, tc+v)"""
    if not cd:
        return {}
    di = max(i for i, j in cd) + 1
    dj = max(j for i, j in cd) + 1
    # shift in s for each j
    E = {}
    for j in range(dj):
        cs = [cd.get((i, j), mpq(0)) for i in range(di)]
        if any(cs):
            for a, v in enumerate(shift1(cs, sc)):
                if v:
                    E[(a, j)] = v
    out = {}
    for a in range(di):
        cs = [E.get((a, j), mpq(0)) for j in range(dj)]
        if any(cs):
            for b, v in enumerate(shift1(cs, tc)):
                if v:
                    out[(a, b)] = v
    return out


def bounds2(P, box):
    """rigorous [lower, upper] of polynomial P (coeffs() format, vars (s,t)) on box ((s0,s1),(t0,t1))"""
    (s0, s1), (t0, t1) = box
    sc, tc = (s0 + s1) / 2, (t0 + t1) / 2
    rs, rt = (s1 - s0) / 2, (t1 - t0) / 2
    lo_c, hi_c = {}, {}
    for e, cd in P.items():
        kl, kh = kappa_pow_iv(e)
        for ab, v in taylor2(cd, sc, tc).items():
            x1, x2 = v * kl, v * kh
            lo_c[ab] = lo_c.get(ab, mpq(0)) + min(x1, x2)
            hi_c[ab] = hi_c.get(ab, mpq(0)) + max(x1, x2)
    lo = lo_c.get((0, 0), mpq(0))
    hi = hi_c.get((0, 0), mpq(0))
    rad = mpq(0)
    for ab in lo_c:
        if ab == (0, 0):
            continue
        m = max(abs(lo_c[ab]), abs(hi_c[ab]))
        rad += m * rs ** ab[0] * rt ** ab[1]
    return lo - rad, hi + rad


def bounds1(P, iv):
    """same for a polynomial in t only (coeffs() with vars (t,)) on interval iv"""
    P2 = {e: {(0, j[0]): v for j, v in cd.items()} for e, cd in P.items()}
    return bounds2(P2, ((mpq(0), mpq(0)), iv))


def exact_identities():
    """D(t*) = D'(t*) = 0 for kappa = kappa(t*) (both computed in Q(t*) = Q[T]/p6), and kappa(t*) = J(sigma(t*), t*, 0)."""
    T = sp.symbols('T')
    p6T = sp.Poly(T ** 6 + 2 * T ** 5 + 8 * T ** 4 + 6 * T ** 3 + 7 * T ** 2 + 16 * T - 4, T)
    kT = T ** 5 / 30 + T ** 4 / 20 + T ** 3 / 30 + T ** 2 / 60 + T / 10 + sp.Rational(1, 15)
    sT = T ** 5 / 36 - T ** 4 / 12 + 5 * T ** 3 / 36 - 19 * T ** 2 / 36 + sp.Rational(4, 3) * T + sp.Rational(7, 9)
    red = lambda e: sp.Poly(sp.expand(e), T).rem(p6T)
    # kappa*Den - Num at (sigma, T, 0) must vanish  <=>  J(sigma(t*), t*, 0) = kappa(t*)  (Den(t*) != 0)
    ok0 = red((K * Den - Num).subs({C: 0, S: sT, Tt: T, K: kT})).is_zero
    ok1 = red(D_t.subs({Tt: T, K: kT})).is_zero
    ok2 = red(sp.diff(D_t, Tt).subs({Tt: T, K: kT})).is_zero
    print("exact in Q(t*): J(sigma,t*,0) = kappa(t*): %s;  D(t*) = 0: %s;  D'(t*) = 0: %s" % (ok0, ok1, ok2))
    assert ok0 and ok1 and ok2


def part_B(D_shift=0):
    Db = coeffs(D_t - D_shift, (Tt,))
    D2b = coeffs(D2_t, (Tt,))
    bb = coeffs(b_t, (Tt,))
    # I* around t*
    tL, tR = mpq(212, 1000), mpq(234, 1000)
    assert tL < tl and th < tR
    # D'' > 0 on I* (subdivide for a clean bound)
    n = 64
    for i in range(n):
        lo, hi = bounds1(D2b, (tL + (tR - tL) * i / n, tL + (tR - tL) * (i + 1) / n))
        assert lo > 0, "D'' not certified positive"
    stats = dict(b_pos=0, D_pos=0, maxdepth=0)
    minD = None

    def rec(t0, t1, d):
        nonlocal minD
        stats['maxdepth'] = max(stats['maxdepth'], d)
        if t0 >= tL and t1 <= tR:
            return
        if t1 <= tL or t0 >= tR or True:
            pass
        # pieces overlapping I* are split at its endpoints
        if t0 < tL < t1:
            rec(t0, tL, d + 1)
            rec(tL, t1, d + 1)
            return
        if t0 < tR < t1:
            rec(t0, tR, d + 1)
            rec(tR, t1, d + 1)
            return
        lo_b, _ = bounds1(bb, (t0, t1))
        if lo_b > 0:
            stats['b_pos'] += 1
            return
        lo_D, _ = bounds1(Db, (t0, t1))
        if lo_D > 0:
            stats['D_pos'] += 1
            minD = lo_D if minD is None else min(minD, lo_D)
            return
        assert d < 60, "Part B failed near t=%s" % float(t0)
        tm = (t0 + t1) / 2
        rec(t0, tm, d + 1)
        rec(tm, t1, d + 1)

    rec(mpq(0), mpq(1), 0)
    print("Part B: D''>0 certified on I* = [%s, %s] (contains t*); outside I*: %s; smallest certified D lower bound %.3e"
          % (tL, tR, stats, float(minD)))
    # at t=1: alpha = 24 kappa (1+s): check symbolic
    assert sp.expand(alpha.subs(Tt, 1) - 24 * K * (1 + S)) == 0
    # a(t) > 0 on [0,1): (1-t)^2 * (t^2 + (2-12k) t + 3) with 12k < 2
    assert 12 * KH < 2
    print("Part B: alpha(s,1) = 24k(1+s) > 0; a(t) = (1-t)^2 (t^2+(2-12k)t+3) > 0 on [0,1) since 12k < 2.  PASSED")


def part_C(max_depth=40, beta_shift=0):
    """beta_shift != 0 is only used by the mutation tests (test_certify_F.py)."""
    bet = beta - beta_shift
    Pb, P2, P3a, P3b = (coeffs(e, (S, Tt)) for e in (
        bet, sp.expand(12 * alpha - bet ** 2), sp.expand(bet + 6 * cmax), sp.expand(alpha + bet * cmax + 3 * cmax ** 2)))
    stats = dict(C1=0, C2=0, C3=0, empty=0, partA=0, maxdepth=0)
    minC2 = None
    stack = [((mpq(0), mpq(16)), (mpq(0), mpq(1)), 0)]
    while stack:
        (s0, s1), (t0, t1), d = stack.pop()
        stats['maxdepth'] = max(stats['maxdepth'], d)
        if s0 * (1 - t1) > 1:
            stats['empty'] += 1
            continue
        if s0 * t0 >= 8:
            stats['partA'] += 1
            continue
        box = ((s0, s1), (t0, t1))
        if bounds2(Pb, box)[0] > 0:
            stats['C1'] += 1
            continue
        lo2 = bounds2(P2, box)[0]
        if lo2 > 0:
            stats['C2'] += 1
            minC2 = lo2 if minC2 is None else min(minC2, lo2)
            continue
        if bounds2(P3a, box)[1] <= 0 and bounds2(P3b, box)[0] > 0:
            stats['C3'] += 1
            continue
        assert d < max_depth, "Part C failed at box s=[%s,%s] t=[%s,%s]" % (float(s0), float(s1), float(t0), float(t1))
        sm, tm = (s0 + s1) / 2, (t0 + t1) / 2
        # bisect the side that is longer relative to the natural scales (s ~ 2, t ~ 1)
        if (s1 - s0) / 2 >= (t1 - t0):
            stack += [((s0, sm), (t0, t1), d + 1), ((sm, s1), (t0, t1), d + 1)]
        else:
            stack += [((s0, s1), (t0, tm), d + 1), ((s0, s1), (tm, t1), d + 1)]
    print("Part C:", stats, " smallest certified lower bound in C2 boxes: %.3e" % float(minC2))
    print("Part C: PASSED")


if __name__ == "__main__":
    t0 = time.time()
    print("t* in [%s, %s] (width 2^-160)" % (float(tl), float(th)))
    print("kappa in [%.40f, ...] width %.1e" % (float(KL), float(KH - KL)))
    import mpmath as mp
    mp.mp.dps = 50
    print("kappa (50 digits) =", mp.nstr(mp.mpf(int(KL.numerator)) / int(KL.denominator), 45))
    # consistency: kappa enclosure vs direct evaluation of J(sigma(t*), t*, 0) at the endpoints of the t* enclosure
    Jf = sp.lambdify((S, Tt), (-Num / Den).subs(C, 0) * -1, 'mpmath')
    print("J(sigma(t*),t*,0) =", mp.nstr(Jf(mp.mpf(int(sigma(tl).numerator)) / int(sigma(tl).denominator),
                                            mp.mpf(int(tl.numerator)) / int(tl.denominator)), 45))
    assert sp.expand(alpha + beta * C + 3 * C ** 2 - Phi) == 0 and sp.expand(G3b - (alpha + beta * cmax + 3 * cmax ** 2)) == 0
    exact_identities()
    part_B()
    part_C()
    print("total time %.1fs" % (time.time() - t0))
