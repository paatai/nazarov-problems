"""Independent certificate of Lemma 5.2 of the paper: 3D branch and bound in ball arithmetic, coordinates (s, t, c).

Psi(s delta_{1-t} + c delta_1) = J(s,t,c) = (-A+2X)/(2+2H) - Ma/A with
   A = 1 - s(1-t)^2/2 - c/2,  Ma = -1/2 + s(1-t)^2(2+t)/6 + c/3,  H = s t,  X = -s t^2/2.
Since 2A(1+H) > 0 on the feasible set, J <= kappa  <=>  Phi' := 2A(1+H)*kappa - [(-A+2X)A - 2(1+H)Ma] >= 0.

Feasible set F = {s>=0, 0<=t<=1, c>=0, s(1-t)+c<=1}.
 * Analytic part (Step 1 of the proof of Lemma 5.2): if s t >= 8 then J <= 3/(4(1+st)) < kappa.
 * Remaining compact part F' = F n {st <= 8} subset of [0,16] x [0,1] x [0,1]:
   boxes certainly outside F' are discarded; boxes inside the small box B around (s*,t*,0) are handled by
   (Hessian_{(s,t)} Phi'(.,.,0) positive definite) + (dPhi'/dc > 0); all other boxes: Phi' > 0 by centered form.
"""
import time
import sympy as sp
from flint import arb, ctx

ctx.prec = 120
s_, t_, c_, k_ = sp.symbols('s t c k')
A = 1 - s_ * (1 - t_) ** 2 / 2 - c_ / 2
Ma = -sp.Rational(1, 2) + s_ * (1 - t_) ** 2 * (2 + t_) / 6 + c_ / 3
H = s_ * t_
X = -s_ * t_ ** 2 / 2
PhiP = sp.expand(2 * A * (1 + H) * k_ - ((-A + 2 * X) * A - 2 * (1 + H) * Ma))
grad = [sp.expand(sp.diff(PhiP, v)) for v in (s_, t_, c_)]
P0 = PhiP.subs(c_, 0)
Hss, Hst, Htt = [sp.expand(e) for e in (sp.diff(P0, s_, 2), sp.diff(P0, s_, t_), sp.diff(P0, t_, 2))]
dPdc = grad[2]


def make_fun(expr, vars_):
    e = sp.collect(sp.expand(expr), k_, evaluate=False)
    parts = []
    for kk, sub in e.items():
        dk = 0 if kk == 1 else sp.degree(kk, k_)
        parts.append((dk, [(mon, sp.Rational(cf)) for mon, cf in sp.Poly(sub, *vars_).terms()]))

    def f(args, kap):
        tot = arb(0)
        for dk, mons in parts:
            acc = arb(0)
            for mon, cf in mons:
                term = arb(cf.p) / cf.q
                for a, ex in zip(args, mon):
                    if ex:
                        term *= a ** ex
                acc += term
            tot += acc * kap ** dk if dk else acc
        return tot
    return f


V3 = (s_, t_, c_)
fP = make_fun(PhiP, V3)
fG = [make_fun(g, V3) for g in grad]
fdc = make_fun(dPdc, V3)
fHss, fHst, fHtt = [make_fun(e, (s_, t_)) for e in (Hss, Hst, Htt)]


def iv(a, b):
    return arb(a).union(arb(b))


def enclosures():
    t = sp.symbols('t')
    p6 = sp.Poly(t**6 + 2*t**5 + 8*t**4 + 6*t**3 + 7*t**2 + 16*t - 4, t)
    (lo, hi), = [iv_ for iv_, mult in p6.intervals(eps=sp.Rational(1, 10**34)) if iv_[0] >= 0]
    assert p6.eval(lo) * p6.eval(hi) < 0
    tb = iv(arb(lo.p) / lo.q, arb(hi.p) / hi.q)
    sb = tb**5/36 - tb**4/12 + 5*tb**3/36 - 19*tb**2/36 + 4*tb/3 + arb(7)/9
    Ab = 1 - sb * (1 - tb) ** 2 / 2
    Mab = -arb(1) / 2 + sb * (1 - tb) ** 2 * (2 + tb) / 6
    kb = (-Ab - sb * tb ** 2) / (2 + 2 * sb * tb) - Mab / Ab
    return tb, sb, kb


def main(Bs=(1074, 1076, 10), Bt=(227, 229, 10), Bc_exp=9, maxdepth=60):
    t0 = time.process_time()
    tb, sb, kb = enclosures()
    print("t* in", tb.str(22), " s* in", sb.str(22), " kappa in", kb.str(28))
    # analytic part: 3/(4(1+8)) < kappa
    assert arb(3) / 36 < kb
    sl, sh = arb(Bs[0]) / 2 ** Bs[2], arb(Bs[1]) / 2 ** Bs[2]
    tl, th = arb(Bt[0]) / 2 ** Bt[2], arb(Bt[1]) / 2 ** Bt[2]
    ch = arb(1) / 2 ** Bc_exp
    assert sb - sl > 0 and sh - sb > 0 and tb - tl > 0 and th - tb > 0
    # B checks with subdivision
    def checkB(b, d=0):
        (a0, a1), (b0, b1), (e0, e1) = b
        S, T, C = iv(a0, a1), iv(b0, b1), iv(e0, e1)
        hss, hst, htt = fHss((S, T), kb), fHst((S, T), kb), fHtt((S, T), kb)
        if hss > 0 and hss * htt - hst * hst > 0 and fdc((S, T, C), kb) > 0:
            return 1
        assert d < 14, "B check failed"
        am, bm, em = (a0 + a1) / 2, (b0 + b1) / 2, (e0 + e1) / 2
        return sum(checkB((x, y, z), d + 1) for x in ((a0, am), (am, a1)) for y in ((b0, bm), (bm, b1))
                   for z in ((e0, em), (em, e1)))
    nB = checkB(((sl, sh), (tl, th), (arb(0), ch)))
    print("B = [%s,%s]x[%s,%s]x[0,%s] certified with %d sub-boxes" % (sl, sh, tl, th, ch, nB))
    stack = [((arb(0), arb(16)), (arb(0), arb(1)), (arb(0), arb(1)), 0)]
    st = dict(certified=0, discarded=0, inB=0, maxdepth=0)
    while stack:
        (a0, a1), (b0, b1), (e0, e1), d = stack.pop()
        st['maxdepth'] = max(st['maxdepth'], d)
        assert d <= maxdepth, "depth exceeded at %s" % ((a0, a1, b0, b1, e0, e1),)
        # certainly outside F' ?  (s(1-t)+c >= s_lo(1-t_hi)+c_lo > 1, or s t >= s_lo t_lo > 8)
        if a0 * (1 - b1) + e0 > 1 or a0 * b0 > 8:
            st['discarded'] += 1
            continue
        if a0 >= sl and a1 <= sh and b0 >= tl and b1 <= th and e1 <= ch:
            st['inB'] += 1
            continue
        S, T, C = iv(a0, a1), iv(b0, b1), iv(e0, e1)
        ms, mt, mc = (a0 + a1) / 2, (b0 + b1) / 2, (e0 + e1) / 2
        g = [f((S, T, C), kb) for f in fG]
        enc = fP((ms, mt, mc), kb) + g[0] * iv(a0 - ms, a1 - ms) + g[1] * iv(b0 - mt, b1 - mt) + g[2] * iv(e0 - mc, e1 - mc)
        if enc > 0 or fP((S, T, C), kb) > 0:
            st['certified'] += 1
            continue
        # bisect the side with the largest width (s measured in units of 16)
        ws, wt, wc = (a1 - a0) / 16, b1 - b0, e1 - e0
        if ws >= wt and ws >= wc:
            stack += [((a0, ms), (b0, b1), (e0, e1), d + 1), ((ms, a1), (b0, b1), (e0, e1), d + 1)]
        elif wt >= wc:
            stack += [((a0, a1), (b0, mt), (e0, e1), d + 1), ((a0, a1), (mt, b1), (e0, e1), d + 1)]
        else:
            stack += [((a0, a1), (b0, b1), (e0, mc), d + 1), ((a0, a1), (b0, b1), (mc, e1), d + 1)]
    print("certified:", st, " cpu time %.1fs" % (time.process_time() - t0))


if __name__ == "__main__":
    main()
