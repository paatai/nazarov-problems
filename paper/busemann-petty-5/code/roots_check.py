"""Hostile audit B: independent checks of the root claims of constructor_B.md, Sec. 5, for
    Q_k(nu) = prod_{j=0}^{k-1} (nu + 2j + 1) - (2k+1)!!.
Methods (none shares code with code_B/radon_roots.py):
 (A) exact count of roots with Re > 0 through the Cauchy index of Im Q(iy) / Re Q(iy), computed with an exact
     Sturm sequence over Q (Routh-Hurwitz theorem in Cauchy-index form);  the last nonzero Sturm remainder is the
     gcd of Re Q(iy) and Im Q(iy), so the same run decides exactly whether Q has a root on the imaginary axis;
 (B) rigorous inclusion of every root: approximations z_i from mpmath.polyroots are converted to exact Gaussian
     rationals and the Weierstrass corrections W_i = Q(z_i) / prod_{j != i}(z_i - z_j) are computed EXACTLY; the
     zeros of Q are the eigenvalues of diag(z_i) - W 1^T, so by Gerschgorin every zero lies in a disc
     |z - z_i| <= d |W_i|, and disjoint discs contain exactly one zero each; the sign of Re is certified when the
     disc does not meet the imaginary axis;
 (C) exact test that all roots are simple: gcd(Q, Q') = 1 over Q;
 (D) real roots: exact Sturm counts on (-inf, -1) and (-1, +inf);
 (E) the number Theta_k of constructor_B.md Sec. 5 Remark (2), to 50 digits, and its distance to 2 pi Z.
Run: nice -n 10 python3 roots_check.py [Kmax] > roots_check.txt
"""
from fractions import Fraction as F
import math
import sys
import mpmath as mp

KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 60


# ---------- exact univariate polynomials over Q: lists of Fractions, index = degree ----------
def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def pmul(a, b):
    r = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return trim(r)


def prem(a, b):
    """remainder of a modulo b over Q"""
    a = trim(a)
    b = trim(b)
    db = len(b) - 1
    lb = b[-1]
    a = list(a)
    while len(a) - 1 >= db and any(a):
        if a[-1] == 0:
            a.pop()
            continue
        c = a[-1] / lb
        sh = len(a) - 1 - db
        for i in range(db + 1):
            a[sh + i] -= c * b[i]
        a.pop()
    return trim(a) if a else [F(0)]


def positive_normalize(p):
    """divide by a positive rational so that coefficients are coprime integers (signs unchanged)"""
    p = trim(p)
    if not any(p):
        return p
    den = 1
    for c in p:
        den = den * c.denominator // math.gcd(den, c.denominator)
    ints = [int(c * den) for c in p]
    g = 0
    for c in ints:
        g = math.gcd(g, abs(c))
    return [F(c, g) for c in ints]


def deg(p):
    p = trim(p)
    return -1 if (len(p) == 1 and p[0] == 0) else len(p) - 1


def sign_at_inf(p, plus):
    p = trim(p)
    lc = p[-1]
    d = len(p) - 1
    s = 1 if lc > 0 else -1
    if not plus and d % 2 == 1:
        s = -s
    return s


def sign_at(p, x):
    v = F(0)
    for c in reversed(p):
        v = v * x + c
    return 0 if v == 0 else (1 if v > 0 else -1)


def sturm_chain(p0, p1):
    ch = [positive_normalize(p0), positive_normalize(p1)]
    while deg(ch[-1]) > 0:
        r = prem(ch[-2], ch[-1])
        if deg(r) < 0:
            break
        ch.append(positive_normalize([-c for c in r]))
    return ch


def variations(signs):
    s = [x for x in signs if x != 0]
    return sum(1 for a, b in zip(s, s[1:]) if a != b)


def Qk(k):
    p = [F(1)]
    for j in range(k):
        p = pmul(p, [F(2 * j + 1), F(1)])
    df = 1
    for i in range(1, 2 * k + 2, 2):
        df *= i
    p[0] -= df
    return p


def split_iy(p):
    """Q(iy) = U(y) + i V(y)"""
    U = [F(0)] * len(p)
    V = [F(0)] * len(p)
    for j, c in enumerate(p):
        r = j % 4
        if r == 0:
            U[j] += c
        elif r == 1:
            V[j] += c
        elif r == 2:
            U[j] -= c
        else:
            V[j] -= c
    return trim(U), trim(V)


def rhp_count_exact(p):
    """(number of roots with Re > 0, gcd degree of U and V); valid when gcd degree is 0"""
    d = deg(p)
    U, V = split_iy(p)
    if d % 2 == 0:
        ch = sturm_chain(U, V)   # Cauchy index I(V/U) = Var(-inf) - Var(+inf)
    else:
        ch = sturm_chain(V, U)   # Cauchy index I(U/V)
    g = ch[-1]
    I = variations([sign_at_inf(c, False) for c in ch]) - variations([sign_at_inf(c, True) for c in ch])
    nR = (d + I) // 2 if d % 2 == 0 else (d - I) // 2
    assert (d + I) % 2 == 0 and (d - I) % 2 == 0
    return nR, deg(g)


def pderiv(p):
    return trim([F(i) * p[i] for i in range(1, len(p))]) if len(p) > 1 else [F(0)]


def gcd_deg(a, b):
    a, b = positive_normalize(a), positive_normalize(b)
    while deg(b) >= 0 and any(b):
        a, b = b, prem(a, b)
        b = positive_normalize(b) if any(b) else [F(0)]
    return deg(a)


def real_root_count(p, a, b):
    """number of distinct real roots in (a, b], a or b may be None (= -inf / +inf)"""
    ch = sturm_chain(p, pderiv(p))
    va = variations([sign_at_inf(c, False) if a is None else sign_at(c, a) for c in ch])
    vb = variations([sign_at_inf(c, True) if b is None else sign_at(c, b) for c in ch])
    return va - vb


# ---------- (B) rigorous inclusion discs in exact arithmetic ----------
def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def csub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def ceval(p, z):
    v = (F(0), F(0))
    for c in reversed(p):
        v = cmul(v, z)
        v = (v[0] + c, v[1])
    return v


def abs2(a):
    return a[0] * a[0] + a[1] * a[1]


def to_frac(x):
    return F(mp.nstr(x, mp.mp.dps + 5, strip_zeros=False, min_fixed=-mp.inf, max_fixed=mp.inf)) if x != 0 else F(0)


def sqrt_upper(q):
    """rational r >= sqrt(q) (q >= 0 rational)"""
    if q == 0:
        return F(0)
    r = F(mp.nstr(mp.sqrt(mp.mpf(q.numerator) / q.denominator) * (1 + mp.mpf(10) ** (-20)), 30))
    while r * r < q:
        r *= F(11, 10)
    return r


def certified_roots(p, k):
    d = deg(p)
    mp.mp.dps = 60 + 3 * k
    coeffs = [int(c) for c in reversed(p)]  # highest first (p has integer coefficients, monic)
    rts = mp.polyroots(coeffs, maxsteps=800, extraprec=40 * k + 200)
    Z = [(to_frac(mp.re(r)), to_frac(mp.im(r))) for r in rts]
    rad = []
    for i, zi in enumerate(Z):
        num = ceval(p, zi)
        den = (F(1), F(0))
        for j, zj in enumerate(Z):
            if j != i:
                den = cmul(den, csub(zi, zj))
        W2 = abs2(num) / abs2(den)
        rad.append(sqrt_upper(F(d * d) * W2))
    disjoint = True
    for i in range(d):
        for j in range(i + 1, d):
            dz2 = abs2(csub(Z[i], Z[j]))
            if dz2 <= (rad[i] + rad[j]) ** 2:
                disjoint = False
    nR = sum(1 for i in range(d) if Z[i][0] > rad[i])
    nL = sum(1 for i in range(d) if Z[i][0] < -rad[i])
    undecided = d - nR - nL
    maxrad = max(rad)
    others = [i for i in range(d) if abs2(csub(Z[i], (F(2), F(0)))) > (rad[i] + F(1, 10 ** 6)) ** 2]
    mx = max(Z[i][0] for i in others) if others else F(0)
    imin = min(abs(Z[i][0]) - rad[i] for i in range(d))   # certified lower bound for min |Re root|
    return dict(disjoint=disjoint, nR=nR, nL=nL, undecided=undecided, maxrad=maxrad, maxRe_other=mx,
                minabsRe=imin, roots=rts)


def theta(k):
    mp.mp.dps = 50
    target = mp.mpf(1)
    for i in range(1, 2 * k + 2, 2):
        target *= i
    f = lambda y: mp.fsum(mp.log(y * y + (2 * j + 1) ** 2) for j in range(k)) - 2 * mp.log(target)
    lo, hi = mp.mpf(0), mp.mpf(1)
    while f(hi) < 0:
        hi *= 2
    for _ in range(220):
        mid = (lo + hi) / 2
        if f(mid) < 0:
            lo = mid
        else:
            hi = mid
    y = (lo + hi) / 2
    th = mp.fsum(mp.atan(y / (2 * j + 1)) for j in range(k))
    dist = abs(th - 2 * mp.pi * mp.nint(th / (2 * mp.pi)))
    return y, th, dist


def main():
    print("Q_k(nu) = prod_{j<k}(nu+2j+1) - (2k+1)!!; columns: k, n=2k+2, (A) #Re>0 exact (Sturm/Cauchy index),"
          " gcd(ReQ(iy),ImQ(iy)) degree [0 = no imaginary-axis root], (B) certified #Re>0/#Re<0/undecided,"
          " discs disjoint, max disc radius, certified max Re over roots != 2, certified min |Re root| (lower bound),"
          " (C) gcd(Q,Q') degree [0 = simple roots], (D) #real roots in (-inf,-1], (-1,inf), (E) y_k, Theta_k,"
          " dist(Theta_k, 2 pi Z)", flush=True)
    first_fail = None
    second = None
    for k in range(1, KMAX + 1):
        p = Qk(k)
        assert sign_at(p, F(2)) == 0
        nR, gdeg = rhp_count_exact(p)
        cr = certified_roots(p, k)
        sdeg = gcd_deg(p, pderiv(p))
        rneg = real_root_count(p, None, F(-1))
        rpos = real_root_count(p, F(-1), None)
        y, th, dist = theta(k)
        rc = (nR == 1 and gdeg == 0)
        if not rc and first_fail is None:
            first_fail = k
        if nR >= 5 and second is None:
            second = k
        print(f"k={k:3d} n={2*k+2:3d} (A) Re>0: {nR}, gcd deg {gdeg} | (B) {cr['nR']}/{cr['nL']}/{cr['undecided']},"
              f" disjoint {cr['disjoint']}, maxrad {float(cr['maxrad']):.1e}, maxRe(others) {float(cr['maxRe_other']): .6f},"
              f" min|Re| >= {float(cr['minabsRe']):.4f} | (C) {sdeg} | (D) {rneg}, {rpos} |"
              f" (E) y={mp.nstr(y, 12)} Theta={mp.nstr(th, 15)} dist={mp.nstr(dist, 6)} | RC_k {rc}", flush=True)
        if k in (11, 12, 55, 56):
            mp.mp.dps = 30
            crit = sorted([r for r in cr['roots'] if abs(r - 2) > 1e-20], key=lambda r: -mp.re(r))[:4]
            print("      roots != 2 with largest real parts:", [mp.nstr(r, 12) for r in crit], flush=True)
    print(f"first k with RC_k false: {first_fail}; first k with >= 5 roots in Re>0: {second}")


if __name__ == "__main__":
    main()
