# Curated by Paata Ivanisvili
"""Scaled functions in ball arithmetic.  Points near sqrt3 are written y = sqrt3 - T*theta.
 RP(T,ta,tb)  -> (R/T^4, P/T^4) for a = sqrt3 - T ta, b = sqrt3 - T tb   (P,R logarithmic weights, g = R - P)
 thm(T,ta,tb) -> (sqrt3 - M(a,b))/T
 psi(T,ta,tb) -> psi(a,b)/(phi(sqrt3) T^5), psi = (Phi(a)+Phi(b))/2 - Phi(M(a,b))
 dPhi(T,t1,t2)-> (Phi(sqrt3-T t1) - Phi(sqrt3-T t2))/(phi(sqrt3) T)
All results are balls that contain the exact values for all parameters in the argument balls.
"""
from flint import arb, ctx
S3 = None

def init(prec):
    global S3, SQ2, SQPI2, PH3
    ctx.prec = prec
    S3 = arb(3).sqrt(); SQ2 = arb(2).sqrt(); SQPI2 = (arb.pi() / 2).sqrt()
    PH3 = (-arb(3) / 2).exp()

init(128)

def hull(x, y):
    return arb(x).union(arb(y))

def sym(x):
    """ball [-|x|,|x|]"""
    return arb(0, abs(arb(x)).upper())

def lo(x):
    return x.lower()

def up(x):
    return x.upper()

def cube(x):
    return x * x * x

def RP(T, ta, tb):
    k = (ta - tb) / 2; th = (ta + tb) / 2
    mu = S3 - T * th; h = T * k; d = 1 + h * h
    xt = mu * k / d; xi = T * xt
    q = float(abs(xi).upper()) ** 2
    q = max(q, float(abs(h).upper()) ** 2)
    if not q < 0.95:            # box too large for the series: no information (all comparisons with nan are False)
        return arb("nan"), arb("nan")
    K = 4; p = q * q
    tiny = 2.0 ** (-min(ctx.prec, 1000)) if ctx.prec < 1000 else 0.0
    while K < 4000 and p > max(tiny, 1e-300):
        p *= q; K += 1
    gg = xt * k * k * ((S3 + mu) * th + 6 * T * k * k + 3 * T * T * T * k * k * k * k) / (3 * d * d)
    x2 = xi * xi; h2 = h * h
    e = xt * xt * k * k / 2
    a1 = k * k * k * k; a2 = xt * xt * xt * xt
    sgn = 1
    for n in range(2, K):
        e += (sgn * a1 / n - a2 / n) / 2
        gg -= T * a2 * xt / (2 * n + 1)
        a1 = a1 * h2; a2 = a2 * x2; sgn = -sgn
    rem = (abs(a1) / (1 - h2) + abs(a2) / (1 - x2)) * (1 + abs(T * xt))
    err = arb(0, rem.upper())
    return e + gg + err, e - gg + err

def thm(T, ta, tb):
    k = (ta - tb) / 2; th = (ta + tb) / 2
    mu = S3 - T * th; h = T * k; rd = (1 + h * h).sqrt()
    return th + mu * T * k * k / (rd * (1 + rd))

def w(T, th):
    """phi(sqrt3 - T th)/phi(sqrt3)"""
    return (T * th * (S3 - T * th / 2)).exp()

def Phi(x):
    return SQPI2 * (x / SQ2).erfc()

def is_tight(T):
    return bool(T.rad() < T.mid() * arb(10) ** (-12)) and bool(T > 0)

def psi(T, ta, tb):
    ta = arb(ta); tb = arb(tb)
    if is_tight(T):
        Tc = T.mid(); ac = ta.mid(); bc = tb.mid()
        old = ctx.prec
        ctx.prec = old + 400
        s3 = arb(3).sqrt(); q2 = arb(2).sqrt(); f = (arb.pi() / 2).sqrt()
        a = s3 - Tc * ac; b = s3 - Tc * bc
        h = (b - a) / 2; m = (a + b) / 2 / (1 + h * h).sqrt()
        v = f * (((a / q2).erfc() + (b / q2).erfc()) / 2 - (m / q2).erfc()) / ((-arb(3) / 2).exp() * Tc ** 5)
        ctx.prec = old
        v = +v
        r, p = RP(T, ta, tb)
        T4 = T * T * T * T
        ga = abs(p * (1 + abs(p * T4))) * w(T, ta) / 2       # |d psihat/d theta_a|
        gb = abs(r * (1 + abs(r * T4))) * w(T, tb) / 2
        relT = T.rad() / T.mid()
        err = ga * ta.rad() + gb * tb.rad() + relT * 3 * (abs(ta) * ga + abs(tb) * gb + 6 * abs(v))
        return v + arb(0, err.upper())
    # T in a small ball containing 0: psihat = (ta+tb)(ta-tb)^4/64 + error
    r, p = RP(T, ta, tb)
    d4 = (ta - tb) * (ta - tb); d4 = d4 * d4
    main = (ta + tb) * d4 / 64
    # psihat = 1/2 int_{tb}^{ta} w (e^{T^4 Rhat(ta,th)} - 1)/T^4 dth and Rhat = (ta-th)^3(3ta+5th)/32 + O(T)
    n = 8; E = arb(0)
    for j in range(n):
        th = tb + (ta - tb) * hull(arb(j) / n, arb(j + 1) / n)
        rr, pp = RP(T, ta, th)
        z3 = cube(ta - th) * (3 * ta + 5 * th) / 32
        # difference bounded through the interval [0,T]: evaluate |rr - z3| with common dependence removed
        D = RPdiff(T, ta, th)
        T4 = T * T * T * T
        dd = D + abs(w(T, th) - 1) * (abs(z3) + D) + w(T, th) * abs(rr) * abs(rr) * T4 * (abs(rr) * T4).exp()
        if not dd.is_finite():
            return arb("nan")
        if dd.upper() > E.upper():
            E = arb(dd.upper())
    return main + arb(0, (E * abs(ta - tb) / 2).upper())

def RPdiff(T, ta, tb):
    """upper bound of |Rhat(T,ta,tb) - Rhat(0,ta,tb)|, |Phat(T,..)-Phat(0,..)| for T in a ball [0,t]"""
    k = abs((ta - tb) / 2); th = abs((ta + tb) / 2); t = arb(T.upper())
    # Rhat is analytic in T; |d/dT| bounded by the series with absolute values, crude explicit bound
    kk = arb(k.upper()); tt = arb(th.upper())
    B = kk * kk * kk * (40 * tt * tt + 40 * kk * kk + 40 * tt * kk + 40 * kk + 40 * tt)
    return B * t

def dPhi(T, t1, t2):
    t1 = arb(t1); t2 = arb(t2)
    if is_tight(T):
        Tc = T.mid(); a = t1.mid(); b = t2.mid()
        old = ctx.prec; ctx.prec = old + 150
        s3 = arb(3).sqrt(); q2 = arb(2).sqrt(); f = (arb.pi() / 2).sqrt()
        v = f * (((s3 - Tc * a) / q2).erfc() - ((s3 - Tc * b) / q2).erfc()) / ((-arb(3) / 2).exp() * Tc)
        ctx.prec = old; v = +v
        err = w(T, t1) * t1.rad() + w(T, t2) * t2.rad() + (T.rad() / T.mid()) * 4 * (abs(t1) + abs(t2) + 1)
        return v + arb(0, err.upper())
    ww = w(T, t1).union(w(T, t2)).union(arb(1))
    return (t1 - t2) * ww

def lhat(T, lam):
    """(1 - exp(-lam T^4))/T^4"""
    T4 = T * T * T * T
    x = lam * T4
    # 1 - x/2 <= (1-e^{-x})/x <= 1 for x >= 0;   general enclosure through the series
    if abs(x).upper() < arb("0.5"):
        s = 1 - x / 2 + x * x / 6 - x * x * x / 24
        rem = arb(0, (abs(x) ** 4 / 60).upper())
        return lam * (s + rem)
    return (1 - (-x).exp()) / T4

# derivatives with respect to a and b (in x), divided by T^3 ------------------------------------------------------------
def derivs(T, ta, tb):
    """returns Ra, Rb, Pa, Pb (all /T^3) and alpha, beta"""
    k = (ta - tb) / 2; th = (ta + tb) / 2
    mu = S3 - T * th; h = T * k; d = 1 + h * h
    a = S3 - T * ta; b = S3 - T * tb
    U = 1 + b * h; V = 1 - a * h
    core = k * k * mu * (th * (S3 + mu) + 3 * T * k * k)
    Ra = -core / (2 * d * d * V)
    Pb = -core / (2 * d * d * U)
    Rb = k * k * (a * (S3 + a) * ta - 5 * (a * a - 1) * k - 4 * a * T * k * k - (2 * a * a - 4) * T * T * cube(k)
                  - 4 * a * cube(T) * cube(k) * k) / (2 * d * d * V)
    Pa = k * k * (b * (S3 + b) * tb + 5 * (b * b - 1) * k - 4 * b * T * k * k + (2 * b * b - 4) * T * T * cube(k)
                  - 4 * b * cube(T) * cube(k) * k) / (2 * d * d * U)
    d32 = d * d.sqrt()
    return Ra, Rb, Pa, Pb, U / (2 * d32), V / (2 * d32)

def cubic(T, ta, k):
    """balls for ((R-P)/2)/k^3 and ((R+P)/2)/k^3 (R,P scaled by T^4) for a = sqrt3 - T ta, half distance h = T k, 0 <= k <= 0.25;
    regular at k = 0:  (R-P)/2 = xi h^2 (3-mu^2+6h^2+3h^4)/(3d^2) - xi^5(1/5+xi^2/7+...),
    (R+P)/2 = (h^2-log(1+h^2))/2 + (xi^2+log(1-xi^2))/2 + xi^2h^2/2,  xi = mu h/d; needs xi^2 <= 0.07, h^2 <= 0.3"""
    th = ta - k; mu = S3 - T * th; h = T * k; d = 1 + h * h
    xt = mu / d
    if not ((xt * h) ** 2 < arb("0.07") and h * h < arb("0.3")):
        return arb("nan"), arb("nan")
    g2 = xt * ((S3 + mu) * th + 6 * T * k * k + 3 * T * T * T * k * k * k * k) / (3 * d * d) - T * k * k * xt * xt * xt * xt * xt * hull("0.2", "0.25")
    E = k * (hull("0.2", "0.25") - xt * xt * xt * xt / 4 * hull(1, "1.1") + xt * xt / 2)
    return g2, E
