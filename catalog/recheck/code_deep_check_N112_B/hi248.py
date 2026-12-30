# Curated by Paata Ivanisvili
"""All dimensions N >= 248 at once: own program for the upper bound of p/a, from the printed description
(Sections 15, 22.3, 24, 25), ball arithmetic.  N = s*248, s>=1; every quantity below is an upper bound for all s>=1
after division by the power of s indicated in the text.  h_* = H_f/a is replaced by 1.
Result per cell r=a/N in [r-,r+]: bound of p/a and of (223/150)*p/a; the latter must be < 1."""
from ivl import *
from math import comb, factorial, exp as fexp, sqrt as fsqrt
import time
ctx.prec = 160
n = 248
nA = arb(n)
E = arb(1).exp()
v, bst, al, d0, b1 = Q("0.0168"), Q("1.010"), Q("1.34"), Q(5), Q("1.00001")
H2 = 8 * al * al + d0
half = Fraction(1, 2)


def amin(l):
    """a valid upper bound: any member is an upper bound, take the one with the smallest upper end"""
    return min(l, key=lambda x: float(x.upper()))


# ---- parity constants (weaker test of Section 24.1 with 1 in place of b_1): gam K^2 (1+K/(1+gam K)) > b1^2 (1+gam K)
gam = Q(3) / n
Ke = Q("4.17746")
assert gam * Ke ** 2 * (1 + Ke / (1 + gam * Ke)) > b1 ** 2 * (1 + gam * Ke)
assert gam * Ke ** 2 < b1                       # condition for the scaling K <= sqrt(s) K
Ko = (Ke + b1) / (1 + gam * Ke)
print("K_e, K_o:", up(Ke), up(Ko))


def cn(j):
    pr = arb(1)
    for i in range(1, j + 1):
        pr *= n + i
    return factorial(j) * ((nA + 1) * (nA + 2)) ** Q(Fraction(j, 2)) / pr


PLIST = [Fraction(100 + 2 * i, 100) for i in range(0, 41)]


def excess(i, p):
    """list of bounds of (9/4) E_*(Q-p^2)_+ |Pi_i|^2 ; for i=3 only the variants with sqrt(v)"""
    P = Q(p)
    base = Q("4.5") * (nA * al / 2) ** Q(Fraction(i, 2)) / ((i + 1) * P ** (i - 1)) * Q(Fraction(i - 1, i + 1)) ** Q(Fraction(i - 1, 2))
    out = []
    if i > 3:
        out.append(base * factorial(i))
    if p > 1:
        out.append(base * (factorial(2 * i) * v).sqrt() / (P * P - 1))
        b = 1 + P * P + 2 * (P * P - 1) / (i + 1)
        q = (b + (b * b - 4 * P * P).sqrt()) / 2
        c2 = Q(720) if i == 3 else cn(2 * i)
        out.append(Q(Fraction(9, 4)) * (nA * al / 2) ** Q(Fraction(i, 2)) * (c2 * v).sqrt() * (q - P * P) / ((q - 1) * q ** Q(Fraction(i + 1, 2))))
    return out


EXC = {i: [(p, amin(excess(i, p))) for p in PLIST if excess(i, p)] for i in range(3, 10)}


def slice_bound(i, A, m, L):
    K = Ke if i % 2 == 0 else Ko
    e = Q("0.8") * n * factorial(i - 1) / ((nA - 1) * (nA - 3) * L)
    g = K * i * i / (L * L)
    cand = [n * A[i - 1]]
    for p, F in EXC[i]:
        P = Q(p)
        beta = 1 - K * (3 * P - 1 / P) ** 2 / (4 * nA)
        if not beta > 9 * K * v.sqrt() / n:
            continue
        FF = F if i % 2 else 2 * F + 9 * v.sqrt() * m
        cand.append((beta * m + g * (A[i - 1] + e) + Q("0.000001") + K * FF / n) / (beta + g / n))
    return amin(cand)


MESH = 512
_tab = {}


def heat_table(k):
    """upper bounds (floats, rounded up) of C(h,i)^2 (h-i)! x^{i-h-k(k-2)/n} (1-x)^{h-i} on [c/512,(c+1)/512], c>=1; decreasing in x"""
    if k in _tab:
        return _tab[k]
    h = k - 1
    T = []
    for c in range(1, MESH):
        x = Q(Fraction(c, MESH))
        row = []
        for i in range(h + 1):
            ex = Fraction(i - h) - Fraction(k * (k - 2), n)
            assert ex < 0
            row.append(comb(h, i) ** 2 * factorial(h - i) * x ** Q(ex) * (1 - x) ** (h - i))
        T.append(row)
    _tab[k] = T
    return T


def Ck(k):
    l = k * (k + n - 2)
    r = Fraction(1)
    for i in range(1, k, 2):
        r *= Fraction(i, n + i - 2)
    d = Fraction(1)
    for i in range(k):
        d *= n + 2 * i
    return l, r, l * l * r * r * d / (Fraction(n) ** 2 * factorial(k))


def heat(k, A, rm, rp):
    T = heat_table(k)
    I = arb(0); J = arb(0)
    for c in range(1, MESH):
        D = arb(0)
        for i in range(k):
            D += A[i] * T[c - 1][i]
        y = Q(Fraction(float((1 / D).lower())).limit_denominator(10 ** 60))
        y = y * Q("0.999999999999")          # certainly below 1/D
        assert y * D < 1
        I += y / MESH
        J += Q(Fraction(c, MESH)) * y * y / MESH
    Is = I + 2 * rm * J / I
    M2 = 2 * rp * n / Is
    w = 2 * Q(Ck(k)[2]) / (arb(n) ** (k - 2) * Is)
    return M2, w


# ---- comparison law exp(-t x - a x^2), a=1.5/n: second moment >= b1
a_ = Q(Fraction(3, 2 * n))
tt = Q("1.3935")


def law(t):
    I0 = (arb.pi() / a_).sqrt() / 2 * (t * t / (4 * a_)).exp() * (t / (2 * a_.sqrt())).erfc()
    I1 = (1 - t * I0) / (2 * a_)
    I2 = (I0 - t * I1) / (2 * a_)
    return I0, I2 / I0


ctx.prec = 300
while True:
    I0, sec = law(tt)
    if sec > b1:
        break
    tt -= Q("0.0005")
print("comparison law: t =", up(tt), " second moment", lo(sec), " mass", lo(I0))
ctx.prec = 160
J0 = Q("2.30")
# monotonicity in h for h>=l, l<=1:   (sqrt3+sqrt(k-2))^2/(1+J0^2) >= 3
assert (Q(3).sqrt() + Q(10).sqrt()) ** 2 > 3 * (1 + J0 ** 2)
# E Omega <= 1+2 Var Q :  exp(1.5 y) <= 1+1.5 y+2 y^2 for y<=1
assert E ** Q(Fraction(3, 2)) - Q("2.5") < 2
# density of (q,h): 2 (n-1) kappa_{n-1}/kappa_n (n/(n+2))^{n/2} <= .31 sqrt n (n-1): 2*.38*kappa_{n-1}/kappa_n, kappa_{n-1}/kappa_n <= sqrt((n+1)/(2 pi))
assert 2 * Q("0.372") * ((nA + 1) / (2 * arb.pi() * nA)).sqrt() < Q("0.31") and (1 + 2 / nA) ** (-nA / 2) < Q("0.372")


def g_int(l):
    """int_0^{J0} g(q^2/l^2) dq, g(y)=y^6(1+y/4)/(1+y)^5 increasing: upper Riemann sum"""
    m = 1150
    s = arb(0)
    for i in range(1, m + 1):
        y = (J0 * i / m) ** 2 / (l * l)
        s += y ** 6 * (1 + y / 4) / (1 + y) ** 5
    return s * J0 / m


def T12(L):
    out = []
    for d in (19, 21, 23):
        l = L * (-Q(d) / n).exp()
        main = (1 + 2 * v) / (I0 * tt) * (Q("1.5") * (l * l - 1)).exp() / l * factorial(12) / (tt * tt * n * l * l) ** 6
        short = Q("0.31") * nA.sqrt() * (nA - 1) / (nA - 14) * (-Q(d)).exp() / (l * l) * g_int(l)
        l0 = L * (-Q(46) / n).exp()
        far = factorial(12) * (al / (2 * nA)) ** 6 * J0 ** -8 / l0 ** 5
        deep = 4 * nA ** 2 * 2 * nA * (nA - 1) / (nA - 6) * (-Q(46)).exp() / l0 ** 6
        wk = Q(Fraction(144 * comb(12, 6), 2 ** 12))
        out.append((nA - 4) ** 2 * wk * (main + short + far + deep))
    return amin(out)


# coefficients of (1-3s/4)(1-s)^{-5/2} dominate w'_{12+2i}/w'_12 : ratio test
def coef_check(k):
    c = Fraction(1); w = Fraction(1)
    pre = Fraction(1)                       # (5/2)_i / i!
    for i in range(0, 400):
        prev = pre
        pre = pre * (Fraction(5, 2) + i) / (i + 1)
        cc = pre - Fraction(3, 4) * prev    # coefficient of s^{i+1}
        j = k + 2 * i
        w = w * Fraction((j + 2) ** 2, j * j) * Fraction(j + 1, j + 2)
        assert cc >= w
        # successive ratios: cc_{i+1}/cc_i >= w ratio is a rational inequality; checked numerically far out
    return True


coef_check(12)


def psi_d(i):
    """psi and -psi' at x=e^i-1 (closed forms)"""
    if i == 0:
        return Q(half), Q(Fraction(1, 6))
    x = Q(i).exp() - 1
    lg = Q(i)
    u = ((1 + x) * lg - x) / x ** 2
    d = -(lg * x * x - 2 * x * ((1 + x) * lg - x)) / x ** 4
    return u, d


l12, r12, _ = Ck(12)
om12 = Q((l12 * r12) ** 2)
for j in range(12, 60, 2):                 # (l_j r_j)^2 decreasing
    a_j, b_j = Ck(j), Ck(j + 2)
    assert a_j[0] * a_j[1] > b_j[0] * b_j[1]


def cell(rm, rp):
    rm, rp = Q(rm), Q(rp)
    L = (-rp - Q(3) / n).exp()
    zeta = Q("0.38") * (Q("0.78") / L) ** n * n * Q("0.78") ** -6 / (nA - 6)
    fac = L ** -5 * (3 * (L - 1)).exp()
    A2 = fac * (8 * b1 + H2 * (Q("0.2025") * v + zeta)) + Q("0.002") * H2 + 4 * nA * Q(half).exp() / ((nA - 1) * (nA + 4) * L)
    A = [arb(1), arb(1), A2]
    M2, w = {}, {}
    for i in range(3, 10):
        m = arb(0)
        if i % 2 == 0:
            m = amin([M2[i], n * A[i - 1]])
        A.append(slice_bound(i, A, m, L))
        if i % 2 == 1:
            M2[i + 1], w[i + 1] = heat(i + 1, A, rm, rp)
    T = T12(L)
    c = []
    for i in range(0, 41):
        u, d = psi_d(Fraction(i, 4))
        c.append((d * T + (u - Q(Fraction(i, 4)).exp() * d) * om12) / u ** 2)
    if rm > 0:
        c.append(T / (rm * n))
    w[12] = amin(c)
    W = sum(w.values(), arb(0))
    G = sum((w[j] / j for j in w), arb(0))
    V = sum((w[j] / (j * j) for j in w), arb(0))
    D = sum((w[j] * Q(1 - Fraction(n - 2, j * (j + n - 2))) for j in w if j < 12), arb(0)) + w[12]
    Z = arb.pi() * (1 + Q(2) / n) * (3 * rp * n / (n - 1)).exp()
    assert Z > 3
    # F0: float bisection, then certified
    Gf, Wf, Zf, rf = up(G), up(W), up(Z), lo(rm)
    fun = lambda t: rf * t * t + max(t - Gf, 0) ** 2 / (n * Wf)
    lo_, hi_ = Gf, 100.
    for _ in range(60):
        mid = (lo_ + hi_) / 2
        if fun(mid) + Gf * (1 + fun(mid) / mid) ** 2 <= Gf * Zf:
            lo_ = mid
        else:
            hi_ = mid
    F0 = Q(Fraction(hi_ * 1.000001).limit_denominator(10 ** 9))
    bb = rm * F0 * F0 + (F0 - G) ** 2 / (n * W)
    assert F0 > G and bb + G * (1 + bb / F0) ** 2 > G * Z
    # peak comparison: z^2 >= pi/(6 b^2 alpha) > 1/4
    assert arb.pi() / (6 * bst ** 2 * al) > Q("0.25")
    best = None
    for e100 in list(range(2, 60, 1)):
        eps = Fraction(e100, 100)
        eta = Q(1 / (1 + eps))
        Gam = -(1 - eta).log() - eta
        p0 = amin([Q(3)]) if Gam > eta ** 2 else (2 + eta ** 2 / Gam) * Q("1.0000001")
        assert (p0 - 2) * Gam >= eta ** 2 or (p0 - 2) * Gam > eta ** 2
        B = 1 - p0 / 2 * (rp * V / n).sqrt()
        if not B > 0:
            continue
        val = ((G + p0 * V) / n + Gam * D + (1 - eta) * F0) / B + V * ((p0 / (B * n)) ** 2 + Q(4) / n)
        if best is None or up(val) < best[0]:
            best = (up(val), eps, val)
    return best[2], dict(w={k: up(x) for k, x in w.items()}, A=[up(a) for a in A], F0=up(F0), eps=float(best[1]))


if __name__ == "__main__":
    t0 = time.time()
    worst = 0
    cells = 38
    for i in range(cells):
        rm, rp = Fraction(i, 200), Fraction(i + 1, 200)
        val, info = cell(rm, rp)
        score = Q(Fraction(223, 150)) * val
        assert score < 1
        worst = max(worst, up(score))
        if i % 6 == 0 or i == cells - 1:
            print("r in [%.3f,%.3f]: p/a <= %.6f  score <= %.6f  F0 %.3f eps %.2f  w4..w12 %s" % (rm, rp, up(val), up(score), info["F0"], info["eps"], " ".join("%.4f" % info["w"][k] for k in sorted(info["w"]))))
    print("38 cells of [0,.19], every N>=248: worst score", worst, "< 1   (text: .9069789298)   time %.0fs" % (time.time() - t0))
