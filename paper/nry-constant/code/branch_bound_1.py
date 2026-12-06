"""Independent certificate of Lemma 5.2 of the paper: 3D branch and bound in ball arithmetic, cube coordinates.

    Phi(m,t,c) := kappa*Den - Num >= 0   on  D = {0<=m, 0<=c, m+c<=1, 0<=t<=1},

with equality only at p* = (m*, t*, 0) and on the degenerate segment {m=0, t=1} (where Den = 0).
Here J = Num/Den is the reduced functional of the two-atom measure s*delta_{1-t} + c*delta_1, m = s(1-t).

Parametrization of D by the unit cube: c = (1-m) g, (m,t,g) in [0,1]^3.
Regions:
  S0 = {m <= DM}            : Phi = (1-t)*Phi1 + m*Phi2, certify Phi1 > 0 and Phi2 > 0 there.
  B  = Bm x Bt x [0, BG]    : certify dPhi/dc > 0 on B, Hessian_{(m,t)} Phi(.,.,0) positive definite on Bm x Bt,
                              and p* in the interior of Bm x Bt; Phi(p*)=0, grad Phi(p*)=0 are exact (algebra.py).
  rest                      : certify Phi > 0 by a centered (mean-value) form, bisecting as needed.
All arithmetic is arb ball arithmetic (python-flint); box endpoints are dyadic, hence exact.
"""
import sys
import time
import sympy as sp
from flint import arb, ctx

ctx.prec = 120

m_, t_, c_, g_, k_ = sp.symbols('m t c g k')
Num = (1 - t_) * (4 * m_ * (1 + t_ + t_ ** 2) - m_ ** 2 * (t_ ** 2 + 2 * t_ + 3) + 4 * c_ - 3 * c_ ** 2) - c_ * m_ * (6 - 4 * t_)
Den = 12 * (1 - t_ + m_ * t_) * (2 - m_ * (1 - t_) - c_)
Phi = sp.expand(k_ * Den - Num)
Phi2 = sp.expand(sp.cancel(Phi.subs(t_, 1) / m_))
Phi1 = sp.expand(sp.cancel((Phi - m_ * Phi2) / (1 - t_)))
assert sp.expand((1 - t_) * Phi1 + m_ * Phi2 - Phi) == 0

PhiT = sp.expand(Phi.subs(c_, (1 - m_) * g_))  # cube coordinates
grad = [sp.expand(sp.diff(PhiT, v)) for v in (m_, t_, g_)]
dPhi_dc = sp.expand(sp.diff(Phi, c_))
P0 = Phi.subs(c_, 0)
Hmm_ = sp.expand(sp.diff(P0, m_, 2))
Hmt_ = sp.expand(sp.diff(P0, m_, t_))
Htt_ = sp.expand(sp.diff(P0, t_, 2))


def make_fun(expr, vars_):
    """Return a python function of arb arguments (vars_ + kappa) evaluating expr exactly in ball arithmetic."""
    e = sp.collect(sp.expand(expr), k_, evaluate=False)
    parts = []
    for kk, sub in e.items():
        deg_k = 0 if kk == 1 else sp.degree(kk, k_)
        poly = sp.Poly(sub, *vars_)
        mons = [(mon, sp.Rational(cf)) for mon, cf in poly.terms()]
        parts.append((deg_k, mons))

    def f(args, kap):
        total = arb(0)
        for deg_k, mons in parts:
            acc = arb(0)
            for mon, cf in mons:
                term = arb(cf.p) / cf.q
                for a, ex in zip(args, mon):
                    if ex:
                        term = term * (a ** ex)
                acc += term
            total += acc * (kap ** deg_k) if deg_k else acc
        return total
    return f


fPhiT = make_fun(PhiT, (m_, t_, g_))
fgrad = [make_fun(gi, (m_, t_, g_)) for gi in grad]
fPhi1 = make_fun(Phi1.subs(c_, (1 - m_) * g_), (m_, t_, g_))
fPhi2 = make_fun(Phi2.subs(c_, (1 - m_) * g_), (m_, t_, g_))
fdPdc = make_fun(dPhi_dc.subs(c_, (1 - m_) * g_), (m_, t_, g_))
fHmm = make_fun(Hmm_, (m_, t_))
fHmt = make_fun(Hmt_, (m_, t_))
fHtt = make_fun(Htt_, (m_, t_))


def kappa_and_pstar():
    """Rigorous balls for t*, m*, kappa from a rational isolating interval of the root of p6 in (0,1)."""
    t = sp.symbols('t')
    p6 = sp.Poly(t**6 + 2*t**5 + 8*t**4 + 6*t**3 + 7*t**2 + 16*t - 4, t)
    ivs = [iv for iv, mult in p6.intervals(eps=sp.Rational(1, 10**34)) if iv[0] >= 0]
    assert len(ivs) == 1
    lo, hi = ivs[0]
    assert p6.eval(lo) * p6.eval(hi) < 0
    tl = arb(lo.p) / lo.q
    th = arb(hi.p) / hi.q
    tb = tl.union(th)
    sig = tb ** 5 / 36 - tb ** 4 / 12 + 5 * tb ** 3 / 36 - 19 * tb ** 2 / 36 + 4 * tb / 3 + arb(7) / 9
    mb = sig * (1 - tb)
    num = (1 - tb) * (4 * mb * (1 + tb + tb ** 2) - mb ** 2 * (tb ** 2 + 2 * tb + 3))
    den = 12 * (1 - tb + mb * tb) * (2 - mb * (1 - tb))
    kb = num / den
    return tb, mb, kb


def iv(lo, hi):
    return arb(lo).union(arb(hi))


def main(DM_exp=11, Bm=(835, 837, 10), Bt=(227, 229, 10), BG_exp=6, maxdepth=40):
    t0 = time.process_time()
    tb, mb, kb = kappa_and_pstar()
    print("t* in", tb.str(25), "\nm* in", mb.str(25), "\nkappa in", kb.str(30))
    DM = arb(1) / 2 ** DM_exp
    Bm_lo, Bm_hi = arb(Bm[0]) / 2 ** Bm[2], arb(Bm[1]) / 2 ** Bm[2]
    Bt_lo, Bt_hi = arb(Bt[0]) / 2 ** Bt[2], arb(Bt[1]) / 2 ** Bt[2]
    BG = arb(1) / 2 ** BG_exp
    # (c) p* strictly inside B2
    assert (mb - Bm_lo) > 0 and (Bm_hi - mb) > 0 and (tb - Bt_lo) > 0 and (Bt_hi - tb) > 0
    print("p* lies in the interior of B2: OK")

    # ---- region B: Hessian PD on B2 and dPhi/dc > 0 on B (with subdivision) ----
    def check_B(box, depth=0):
        (ml, mh), (tl, th), (gl, gh) = box
        M, T, G = iv(ml, mh), iv(tl, th), iv(gl, gh)
        hmm = fHmm((M, T), kb)
        hmt = fHmt((M, T), kb)
        htt = fHtt((M, T), kb)
        det = hmm * htt - hmt * hmt
        dpc = fdPdc((M, T, G), kb)
        if hmm > 0 and det > 0 and dpc > 0:
            return 1
        if depth > 12:
            raise RuntimeError("B check failed at %s" % (box,))
        mm = (ml + mh) / 2
        tm = (tl + th) / 2
        gm = (gl + gh) / 2
        n = 0
        for a in ((ml, mm), (mm, mh)):
            for b in ((tl, tm), (tm, th)):
                for cc in ((gl, gm), (gm, gh)):
                    n += check_B((a, b, cc), depth + 1)
        return n
    nB = check_B(((Bm_lo, Bm_hi), (Bt_lo, Bt_hi), (arb(0), BG)))
    print("region B certified (Hessian PD, dPhi/dc>0) with", nB, "sub-boxes")

    # ---- main branch and bound on the cube ----
    stack = [((arb(0), arb(1)), (arb(0), arb(1)), (arb(0), arb(1)), 0)]
    stats = dict(rest=0, slab=0, inB=0, maxdepth=0, evals=0)
    minmargin = None
    while stack:
        (ml, mh), (tl, th), (gl, gh), d = stack.pop()
        stats['maxdepth'] = max(stats['maxdepth'], d)
        if d > maxdepth:
            raise RuntimeError("max depth exceeded at box m=[%s,%s] t=[%s,%s] g=[%s,%s]" % (ml, mh, tl, th, gl, gh))
        # inside B?
        if (ml >= Bm_lo) and (mh <= Bm_hi) and (tl >= Bt_lo) and (th <= Bt_hi) and (gh <= BG):
            stats['inB'] += 1
            continue
        M, T, G = iv(ml, mh), iv(tl, th), iv(gl, gh)
        stats['evals'] += 1
        if mh <= DM:
            p1 = fPhi1((M, T, G), kb)
            p2 = fPhi2((M, T, G), kb)
            if p1 > 0 and p2 > 0:
                stats['slab'] += 1
                continue
        else:
            # centered form
            xm, xt, xg = (ml + mh) / 2, (tl + th) / 2, (gl + gh) / 2
            val = fPhiT((xm, xt, xg), kb)
            gr = [f((M, T, G), kb) for f in fgrad]
            enc = val + gr[0] * iv(ml - xm, mh - xm) + gr[1] * iv(tl - xt, th - xt) + gr[2] * iv(gl - xg, gh - xg)
            if enc > 0:
                stats['rest'] += 1
                lb = enc.lower()
                if minmargin is None or lb < minmargin:
                    minmargin = lb
                continue
            # natural extension as a second chance
            nat = fPhiT((M, T, G), kb)
            if nat > 0:
                stats['rest'] += 1
                continue
        # subdivide along the widest side (relative to cube)
        wm, wt, wg = (mh - ml), (th - tl), (gh - gl)
        if wm >= wt and wm >= wg:
            md = (ml + mh) / 2
            stack.append(((ml, md), (tl, th), (gl, gh), d + 1))
            stack.append(((md, mh), (tl, th), (gl, gh), d + 1))
        elif wt >= wg:
            md = (tl + th) / 2
            stack.append(((ml, mh), (tl, md), (gl, gh), d + 1))
            stack.append(((ml, mh), (md, th), (gl, gh), d + 1))
        else:
            md = (gl + gh) / 2
            stack.append(((ml, mh), (tl, th), (gl, md), d + 1))
            stack.append(((ml, mh), (tl, th), (md, gh), d + 1))
    print("cube certified:", stats, " smallest certified lower bound of Phi on a 'rest' box:", minmargin)
    print("cpu time %.1fs" % (time.process_time() - t0))


if __name__ == "__main__":
    main()
