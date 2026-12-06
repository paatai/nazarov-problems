"""Rigorous (ball arithmetic) verification that
    S = min( Bt, P^, C*Phi )
is a Bellman supersolution, where Bt = 1 on (-inf,0], 1/(1+x^2) on [0,inf); P^ = P on [xE, XCUT]
(+inf elsewhere), P(x) = sum_k a_k T_k(w(x)), w = 2(Phi(x)-US)/(UE-US) - 1; parameters in ub_design.json
(float64 numbers read as exact dyadic rationals).  Conclusion (see blind_reconstruction.md): c <= C.

Checks:
  S2  P' < 0 on [XPL, XCUT]                                  (S continuous and nonincreasing)
  S3  P > Bt on [XPL, xc - D1]                                (P^ inactive left of the cover)
  S4  P > C*Phi on [xs + D2, XCUT]                           (P^ inactive right of the cover)
  S5  min(Bt, P^) < C*Phi on [0, sqrt3]                      (C*Phi active only on [sqrt3, inf))
  QS  Q(x,t) = phi''(t)+phi''(-t) < 0, phi(r) = P(X(x,r)), on cover x [0, TAU0]   (small tau)
  BB  F_P(x,tau) = P(x) - S(X(x,-tau))/2 - S(X(x,tau))/2 > 0 on cover x [TAU0, TAUHI]  (centred form)
  TL  same for tau in [TAUHI, 1) by monotonicity.
"""
import json
import sys
import time
from fractions import Fraction
from flint import arb, ctx

ctx.prec = 96
import os
D = json.load(open(os.environ.get("UB_DESIGN", "ub_design.json")))
XE, XC, XS = D["xE"], D["xc"], D["xs"]
XPL, XCUT = 0.85, 2.0                  # domain of P^ is [XPL, XCUT]
D1, D2 = 1e-4, 1e-3
XLO, XHI = XC - D1, XS + D2            # the cover
TAU0 = 0.085
TAUHI = max(0.995, round(1.0 / XLO + 0.002, 4))


def chebder_exact(c):
    c = list(c)
    n = len(c) - 1
    der = [Fraction(0)] * n
    for j in range(n, 2, -1):
        der[j - 1] = 2 * j * c[j]
        c[j - 2] += Fraction(j) * c[j] / (j - 2)
    if n > 1:
        der[1] = 4 * c[2]
    der[0] = c[1]
    return der


A0 = [Fraction(v) for v in D["coef"]]
A1 = chebder_exact(A0)
A2 = chebder_exact(A1)
A3 = chebder_exact(A2)
A0a, A1a, A2a, A3a = ([arb(v.numerator) / v.denominator for v in L] for L in (A0, A1, A2, A3))

C = arb(D["C"])
US, UE = arb(D["US"]), arb(D["UE"])
DU = UE - US
SQ = (arb.pi() / 2).sqrt()
R2 = arb(2).sqrt()
SQRT3 = arb(3).sqrt()


def iv(a, b):
    return arb(a).union(arb(b))


def cheb(c, w):
    b1 = arb(0); b2 = arb(0)
    for ck in reversed(c[1:]):
        b1, b2 = ck + 2 * w * b1 - b2, b1
    return c[0] + w * b1 - b2


def cheb_mv(c, dc, w):
    """mean-value form: c(w) in c(mid w) + c'(w) [-rad w, rad w]; tighter than Clenshaw on balls."""
    r = w.rad()
    if r == 0:
        return cheb(c, w)
    return cheb(c, w.mid()) + cheb(dc, w) * arb(0, r)


def Phi(x):
    return SQ * (x / R2).erfc()


def gauss(x):
    return (-(x * x) / 2).exp()


def wof(x):
    return 2 * (Phi(x) - US) / DU - 1


def P(x):
    return cheb_mv(A0a, A1a, wof(x))


def dP(x):
    return -cheb_mv(A1a, A2a, wof(x)) * (2 / DU) * gauss(x)


def sig1(x):
    return cheb_mv(A1a, A2a, wof(x)) * (2 / DU)


def sig2(x):
    return cheb_mv(A2a, A3a, wof(x)) * (2 / DU) ** 2


def Bt(y):          # only used for y > 0 in the cover computations
    return 1 / (1 + y * y)


def dBt(y):
    return -2 * y / (1 + y * y) ** 2


def CPhi(y):
    return C * Phi(y)


def dCPhi(y):
    return -C * gauss(y)


def clip_P(Y):
    """Y intersected with [XPL, XCUT] (or None)."""
    lo, hi = Y.lower(), Y.upper()
    if hi < XPL or lo > XCUT:
        return None
    lo = lo if lo > XPL else arb(XPL)
    hi = hi if hi < XCUT else arb(XCUT)
    return lo.union(hi)


def S_up(y):
    """ball whose upper end bounds S(y) from above (y > 0)."""
    cands = [Bt(y), CPhi(y)]
    if y > XPL and y < XCUT:
        cands.append(P(y))
    return min(cands, key=lambda a: float(a.upper()))


def dS_hull(Y):
    """ball containing S'(y) for all y in Y where S is differentiable (Y > 0)."""
    vals = [(Bt(Y), dBt, Y), (CPhi(Y), dCPhi, Y)]
    Yp = clip_P(Y)
    if Yp is not None:
        vals.append((P(Yp), dP, Yp))
    U = min(float(v[0].upper()) for v in vals)
    out = None
    for v, df, dom in vals:
        if float(v.lower()) <= U * (1 + 1e-12) + 1e-300:
            d = df(dom)
            out = d if out is None else out.union(d)
    return out


# ---------------- 1D static checks ----------------
def check1d(name, f, a, b, minw=1e-12):
    stack = [(a, b)]; n = 0
    while stack:
        lo, hi = stack.pop(); n += 1
        if f(iv(lo, hi)):
            continue
        if hi - lo < minw:
            raise RuntimeError(f"{name}: failed on [{lo!r},{hi!r}]")
        m = 0.5 * (lo + hi); stack += [(lo, m), (m, hi)]
    print(f"  {name}: OK ({n} intervals)", flush=True)


def static_checks():
    check1d("S2  P'<0 on [XPL,XCUT]", lambda Y: dP(Y) < 0, XPL, XCUT)
    check1d("S3  P>Bt on [XPL,xc-D1]", lambda Y: P(Y) - Bt(Y) > 0, XPL, XLO)
    check1d("S4  P>C Phi on [xs+D2,XCUT]", lambda Y: P(Y) - CPhi(Y) > 0, XHI, XCUT)
    check1d("S5a Bt<C Phi on [0,XPL]", lambda Y: Bt(Y) - CPhi(Y) < 0, 0.0, XPL)
    s3 = float(SQRT3.upper()) + 1e-12
    check1d("S5b min(Bt,P)<C Phi on [XPL,sqrt3]",
            lambda Y: (Bt(Y) - CPhi(Y) < 0) or (P(Y) - CPhi(Y) < 0), XPL, s3)
    # also: C*Phi(0) >= 1 so that S = 1 on (-inf,0]
    assert CPhi(arb(0)) > 1
    print("  C*Phi(0) > 1: OK")


# ---------------- small tau: Q < 0 ----------------
def Qbox(X, T):
    tot = arb(0)
    for s in (1, -1):
        r = s * T
        om = 1 - r * r
        Xs = (X + r) / om.sqrt()
        if not (Xs > XPL and Xs < XCUT):
            return None
        Xr = (1 + X * r) / om ** 1.5
        Xrr = (X + 3 * r + 2 * X * r * r) / om ** 2.5
        g = gauss(Xs)
        tot += sig2(Xs) * g * g * Xr * Xr + sig1(Xs) * g * (Xs * Xr * Xr - Xrr)
    return tot


def check_Q(nx0=200, nt0=8):
    stack = []
    for i in range(nx0):
        for j in range(nt0):
            stack.append((XLO + (XHI - XLO) * i / nx0, XLO + (XHI - XLO) * (i + 1) / nx0,
                          TAU0 * j / nt0, TAU0 * (j + 1) / nt0))
    n = 0; t0 = time.time()
    while stack:
        xa, xb, ta, tb = stack.pop(); n += 1
        q = Qbox(iv(xa, xb), iv(ta, tb))
        if q is not None and q < 0:
            continue
        if xb - xa < 1e-7:
            raise RuntimeError(f"QS failed at x=[{xa},{xb}] t=[{ta},{tb}] Q={q}")
        if (xb - xa) > (tb - ta):
            m = 0.5 * (xa + xb); stack += [(xa, m, ta, tb), (m, xb, ta, tb)]
        else:
            m = 0.5 * (ta + tb); stack += [(xa, xb, ta, m), (xa, xb, m, tb)]
        if n % 1000000 == 0:
            print(f"    ... Q: {n} boxes, stack {len(stack)}, last x=[{xa:.6f},{xb:.6f}] t=[{ta:.6f},{tb:.6f}] "
                  f"Q={q}, {time.time()-t0:.0f}s", flush=True)
    print(f"  QS  Q<0 on cover x [0,{TAU0}]: OK ({n} boxes, {time.time()-t0:.0f}s)", flush=True)


# ---------------- larger tau: centred form ----------------
def F_center(x, t):
    om = (1 - t * t).sqrt()
    return P(x) - S_up((x - t) / om) / 2 - S_up((x + t) / om) / 2


def grad(X, T):
    om2 = 1 - T * T
    om = om2.sqrt()
    Ym, Yp = (X - T) / om, (X + T) / om
    dm, dp = dS_hull(Ym), dS_hull(Yp)
    Gx = dP(X) - (dm + dp) / (2 * om)
    Gt = (dm * (1 - X * T) - dp * (1 + X * T)) / (2 * om2 * om)
    return Gx, Gt


def box_ok(xa, xb, ta, tb):
    xm, tm = 0.5 * (xa + xb), 0.5 * (ta + tb)
    Fc = F_center(arb(xm), arb(tm))
    if not (Fc > 0):
        return False, Fc
    Gx, Gt = grad(iv(xa, xb), iv(ta, tb))
    hx = max(arb(xb) - arb(xm), arb(xm) - arb(xa))
    ht = max(arb(tb) - arb(tm), arb(tm) - arb(ta))
    low = Fc - abs(Gx).upper() * hx - abs(Gt).upper() * ht
    return (low > 0), low


def check_BB(nx0=256, nt0=128):
    stack = []
    for i in range(nx0):
        for j in range(nt0):
            stack.append((XLO + (XHI - XLO) * i / nx0, XLO + (XHI - XLO) * (i + 1) / nx0,
                          TAU0 + (TAUHI - TAU0) * j / nt0, TAU0 + (TAUHI - TAU0) * (j + 1) / nt0))
    n = 0; t0 = time.time(); minw = 1.0
    while stack:
        xa, xb, ta, tb = stack.pop(); n += 1
        ok, low = box_ok(xa, xb, ta, tb)
        if ok:
            continue
        w = max(xb - xa, tb - ta)
        minw = min(minw, w)
        if w < 1e-9:
            raise RuntimeError(f"BB failed at x=[{xa},{xb}] t=[{ta},{tb}] low={low}")
        # split the side with the larger contribution
        if (xb - xa) >= (tb - ta):
            m = 0.5 * (xa + xb); stack += [(xa, m, ta, tb), (m, xb, ta, tb)]
        else:
            m = 0.5 * (ta + tb); stack += [(xa, xb, ta, m), (xa, xb, m, tb)]
        if n % 200000 == 0:
            print(f"    ... {n} boxes, stack {len(stack)}, min width {minw:.2e}, {time.time()-t0:.0f}s", flush=True)
    print(f"  BB  F_P>0 on cover x [{TAU0},{TAUHI}]: OK ({n} boxes, min width {minw:.2e}, "
          f"{time.time()-t0:.0f}s)", flush=True)


def check_tail(nx0=4000):
    assert 1 / arb(XLO) < TAUHI
    n = 0
    for i in range(nx0):
        xa = XLO + (XHI - XLO) * i / nx0; xb = XLO + (XHI - XLO) * (i + 1) / nx0
        a = arb(xa); om = (1 - arb(TAUHI) ** 2).sqrt()
        low = P(arb(xb)) - S_up((a - TAUHI) / om) / 2 - S_up((a + TAUHI) / om) / 2
        assert low > 0, (xa, xb, low)
        n += 1
    print(f"  TL  tau in [{TAUHI},1): OK ({n} cells)", flush=True)


if __name__ == "__main__":
    what = sys.argv[1:] or ["static", "Q", "tail", "BB"]
    print(f"design: C = {D['C']!r}, xc = {XC}, xs = {XS}, cover = [{XLO}, {XHI}]")
    if "static" in what:
        static_checks()
    if "Q" in what:
        check_Q()
    if "tail" in what:
        check_tail()
    if "BB" in what:
        check_BB()
    print("ALL REQUESTED CHECKS PASSED")
