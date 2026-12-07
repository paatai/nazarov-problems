"""Exact checks of the finite configurations used in main.tex.

All numbers are Python Fractions (sympy is used only for two symbolic identities),
so every comparison below is exact.  Checked:

  * Lemma 2.4 on random rational segments;
  * Proposition 3.1: the dyadic example (A_J <= 1, u_J v_J <= s, the Bellman points
    of the intervals I_k, and the value (N/2+1)s of the sum in (2.3));
  * Theorem 1.1: the points X_w, Y_w, Y'_w, X_{lam w}, Z_w, the identity
    X_w = Z_w + (Y_w - Z_w)/lam, membership in Omega^o (also of the half-open segment
    (Z_w, Y_w]), the gain region, and the increment (lam-1) ell eta' of one cycle;
  * Theorem 1.2: the identities (4.1), the memberships (i)-(iv) of Section 4, the gain
    region, and the closed formula for eta together with eta >= c tau Lambda L_0 / 2;
  * Theorem 1.3: the identities (5.1)-(5.3), Lemma 5.1, a_E <= 1/2, the bookkeeping that
    gives (5.4), Gamma > 0 for delta_1 < theta rho c, and the values rho(d, lam)
    against 3K/(K+1/2)^2;
  * the identity (7.1) and the limit of rho(d, lam_d) (symbolically).

Run:  python3 check_cycles.py > check_cycles.txt
"""
import random
from fractions import Fraction as Fr
from math import floor

import sympy as sp

out = print
NCHECK = 0


def check(cond, what):
    global NCHECK
    if not cond:
        raise AssertionError(what)
    NCHECK += 1


def lin_pos(p, d, open0):
    """p + t d > 0 for t in (0,1] if open0, for t in [0,1] otherwise."""
    return p + d > 0 and (p >= 0 if open0 else p > 0)


def quad_pos(a, b, c, open0):
    """a t^2 + b t + c > 0 for t in (0,1] if open0, for t in [0,1] otherwise."""
    if a + b + c <= 0:
        return False
    if open0:
        if c < 0 or (c == 0 and (b < 0 or (b == 0 and a <= 0))):
            return False
    elif c <= 0:
        return False
    if a > 0:
        ts = -b / (2 * a)
        if 0 < ts < 1 and a * ts * ts + b * ts + c <= 0:
            return False
    return True


class Domain:
    """Omega^o(delta, P) = {0<A<1; u,v,L>0; uv<delta; L<P sqrt(uv)}."""

    def __init__(self, delta, P):
        self.delta = Fr(delta)
        self.P2 = Fr(P) ** 2

    def pt(self, x):
        u, v, L, A = x
        return (u > 0 and v > 0 and L > 0 and 0 < A < 1
                and u * v < self.delta and L * L < self.P2 * u * v)

    def seg(self, p, q, open0=False):
        """[p,q] in Omega^o (open0=False), or p + t(q-p) in Omega^o for 0<t<=1."""
        d = [qi - pi for pi, qi in zip(p, q)]
        pu, pv, pL, pA = p
        du, dv, dL, dA = d
        ok = all(lin_pos(p[i], d[i], open0) for i in range(3))
        ok = ok and lin_pos(pA, dA, open0) and lin_pos(1 - pA, -dA, open0)
        # delta - u(t) v(t)  and  P^2 u(t) v(t) - L(t)^2  are quadratics in t
        ok = ok and quad_pos(-du * dv, -(pu * dv + pv * du), self.delta - pu * pv, open0)
        ok = ok and quad_pos(self.P2 * du * dv - dL * dL,
                             self.P2 * (pu * dv + pv * du) - 2 * pL * dL,
                             self.P2 * pu * pv - pL * pL, open0)
        return ok


def R(mu, x):
    u, v, L, A = x
    return (mu * u, v / mu, L, A)


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


def mul(t, x):
    return tuple(t * a for a in x)


def gain_region(x, K):
    u, v, L, A = x
    return L >= K * u * v


def fl(x):
    return "%.6g" % float(x)


ZERO = (Fr(0), Fr(0), Fr(0), Fr(0))


# ---------------------------------------------------------------- Lemma 2.4
def lemma_products(trials=3000, seed=1):
    rnd = random.Random(seed)
    for _ in range(trials):
        p = (Fr(rnd.randint(0, 40), rnd.randint(1, 9)), Fr(rnd.randint(0, 40), rnd.randint(1, 9)))
        q = (Fr(rnd.randint(0, 40), rnd.randint(1, 9)), Fr(rnd.randint(0, 40), rnd.randint(1, 9)))
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        d = (q[0] - p[0], q[1] - p[1])
        a, b, c = d[0] * d[1], p[0] * d[1] + p[1] * d[0], p[0] * p[1]
        cand = [Fr(0), Fr(1)]
        if a < 0:
            ts = -b / (2 * a)
            if 0 < ts < 1:
                cand.append(ts)
        top = max(a * t * t + b * t + c for t in cand)
        check(top <= max(p[0] * p[1], q[0] * q[1], 2 * m[0] * m[1]), "Lemma 2.4")
    out("Lemma 2.4: max of r1 r2 on [p,q] <= max{p1 p2, q1 q2, 2 m1 m2} on %d random rational segments" % trials)


# ---------------------------------------------------------- Proposition 3.1
def dyadic_example(N, s):
    """Intervals of length >= 2^-N; below that level there are no charges, the weights
    are constant on I_N (with uv = s) and u = 0 on each J_k."""
    pieces = [((Fr(0), Fr(1, 2 ** N)), Fr(2 ** N), s / 2 ** N)]
    for k in range(N):
        pieces.append(((Fr(1, 2 ** (k + 1)), Fr(1, 2 ** k)), Fr(0), Fr(3, 2) * s / 2 ** k))
    charges = {(k, 0): (Fr(1, 2) if k < N else Fr(1)) for k in range(N + 1)}

    def avg(j, m):
        lo, hi = Fr(m, 2 ** j), Fr(m + 1, 2 ** j)
        iu = iv = Fr(0)
        for (a, b), uval, vval in pieces:
            ov = max(Fr(0), min(hi, b) - max(lo, a))
            iu += ov * uval
            iv += ov * vval
        return iu * 2 ** j, iv * 2 ** j

    avgs = {(j, m): avg(j, m) for j in range(N + 1) for m in range(2 ** j)}
    total = Fr(0)
    for (j, m), (uJ, vJ) in avgs.items():
        A = L = Fr(0)
        for (k, mk), a in charges.items():
            if k >= j and (mk >> (k - j)) == m:      # I_k is contained in J
                uk, vk = avgs[(k, mk)]
                A += a * Fr(1, 2 ** k)
                L += a * uk * vk * Fr(1, 2 ** k)
        A *= 2 ** j
        L *= 2 ** j
        check(A <= 1, "A_J <= 1")
        check(uJ * vJ <= s, "u_J v_J <= s")
        if m == 0:
            check((uJ, vJ, L, A) == (Fr(2 ** j), s / 2 ** j, s, Fr(1)), "x_{I_k}")
            total += charges[(j, 0)] * uJ * L * Fr(1, 2 ** j)
    check(total == (Fr(N, 2) + 1) * s, "sum in (2.3)")
    check(avgs[(0, 0)][0] == 1, "u(I_0) = 1")
    return total


# ------------------------------------------------------------- Theorem 1.1
def tower(c, d1, delta, P):
    c, d1, delta, P = map(Fr, (c, d1, delta, P))
    dom = Domain(delta, P)
    lam = 2
    while not d1 * (lam + 1) / (2 * lam) < c:
        lam += 1
    lam = Fr(lam)
    theta = (1 + d1 * (lam + 1) / (2 * lam * c)) / 2
    ell = min(P ** 2 / lam, 4 * delta / (lam + 1) ** 2) / 2
    etap = c * theta - d1 * (lam + 1) / (2 * lam)
    check(etap > 0 and 0 < theta < 1, "eta' > 0")
    check(lam * ell < P ** 2 and (lam + 1) ** 2 * ell < 4 * delta, "choice of ell")
    for w in (Fr(1), Fr(3), Fr(5, 7), Fr(1, 1000)):
        X = (w, lam * ell / w, ell, theta / lam)
        Y = (lam * w, ell / w, lam * ell, theta)
        Yp = (lam * w, ell / w, lam * ell, theta / lam)
        Z = (Fr(0), (lam + 1) * ell / w, Fr(0), Fr(0))
        Xl = (lam * w, lam * ell / (lam * w), ell, theta / lam)
        for x in (X, Y, Yp, Xl):
            check(dom.pt(x), "tower: point in Omega^o")
        check(dom.seg(Z, Y, open0=True), "tower: (Z_w, Y_w] in Omega^o")
        check(X == add(Z, mul(1 / lam, sub(Y, Z))), "tower: X_w = Z_w + (Y_w - Z_w)/lam")
        check(gain_region(Y, 1) and gain_region(Yp, 1), "tower: gain region")
        gain = c * Y[2] * (Y[3] - Yp[3])
        loss = d1 * (Yp[2] ** 2 - Xl[2] ** 2) / (2 * Yp[0] * Yp[1])
        check(gain - loss == (lam - 1) * ell * etap, "tower: increment of one cycle")
    cycles = floor(1 / ((lam - 1) * ell * etap)) + 1
    out("  c=%s delta1=%s delta=%s P=%s: lam=%s theta=%s ell=%s eta'=%s; %d cycles give g > 1"
        % (c, d1, delta, P, lam, fl(theta), fl(ell), fl(etap), cycles))


# ------------------------------------------------------------- Theorem 1.2
def slide(K, c, d1, delta, P):
    K, c, d1, delta, P = map(Fr, (K, c, d1, delta, P))
    dom = Domain(delta, P)
    tau = 1 - d1 * K / (4 * c)
    check(0 < tau <= 1, "slide: 0 < tau <= 1")
    eps, theta = tau / 2, 1 - tau / 4
    lam = 1 / theta
    n = 1
    while lam ** n < 4 / tau:
        n += 1
    Lam = lam ** n
    s0 = min(eps * (1 - eps) * delta, P ** 2 / (2 * K ** 2)) / Lam ** 2
    L0 = K * Lam * s0
    for u0 in (Fr(1), Fr(7, 3)):
        v0 = s0 / u0

        def xk(k, A):
            return (lam ** k * Lam * u0 / eps, lam ** k * eps * v0 / Lam, lam ** k * L0, A)

        y = (Lam * u0, Lam * v0, eps * L0, eps * theta)
        ym = (Fr(0), (Lam ** 2 - eps ** 2) * v0 / ((1 - eps) * Lam), Fr(0), Fr(0))
        ys = R(Lam / eps, y)
        check(y == add(ym, mul(eps, sub(xk(0, theta), ym))), "slide: y = y_- + eps((x_0,theta) - y_-)")
        for k in range(n):
            check(xk(k, theta / lam) == mul(1 / lam, xk(k + 1, theta)), "slide: (x_k,theta/lam)")
        check(ys == (Lam ** 2 * u0 / eps, eps * v0, eps * L0, eps * theta), "slide: y*")
        check(ys == (xk(n, eps * theta)[0], xk(n, eps * theta)[1], eps * L0, eps * theta),
              "slide: y* differs from (x_n, eps theta) only in L")
        for k in range(n + 1):
            for A in (theta, theta / lam, eps * theta):
                check(dom.pt(xk(k, A)) and gain_region(xk(k, A), K), "slide: (i)")
        check(dom.pt(y) and dom.pt(ys), "slide: (ii)")
        check(dom.seg(ym, xk(0, theta), open0=True), "slide: (iii)")
        for k in range(n):
            check(dom.seg(ZERO, xk(k + 1, theta), open0=True), "slide: (iv)")
        total = sum(c * xk(k, theta)[2] * (theta - theta / lam) for k in range(n))
        total += c * xk(n, theta)[2] * (theta - eps * theta)
        uv = xk(n, theta)[0] * xk(n, theta)[1]
        total -= d1 * (xk(n, theta)[2] ** 2 - ys[2] ** 2) / (2 * uv)
        eta = Lam * L0 * (c * theta * ((1 - 1 / Lam) / lam + 1 - eps)
                          - d1 * K * (1 - eps ** 2 / Lam ** 2) / 2)
        check(total == eta, "slide: closed formula for eta")
        check(eta >= c * tau * Lam * L0 / 2 > 0, "slide: eta >= c tau Lambda L0 / 2")
    out("  K=%s delta1/c=%s delta=%s P=%s: tau=%s n=%d Lambda=%s eta/(c Lambda L0)=%s"
        % (K, d1 / c, delta, P, tau, n, fl(Lam), fl(eta / (c * Lam * L0))))


# ------------------------------------------------------------- Theorem 1.3
def satellite(K, d, t, theta, c, delta, P, report=True):
    K, t, theta, c, delta, P = map(Fr, (K, t, theta, c, delta, P))
    dom = Domain(delta, P)
    r = Fr(2, 3) * t / 2 ** d
    lam = 2 - r
    q = (2 - lam) * (2 - 1 / lam)
    aE = (K - 1) * (2 ** d - Fr(1, 2)) / (4 ** d * q - 1) if 4 ** d * q > 1 else None
    if aE is None or aE > Fr(1, 2):
        if report:
            out("  K=%s d=%d t=%s: (d, lam) not admissible" % (K, d, t))
        return None
    alpha = Fr(1, 2) + aE
    a = (1 - alpha / 2 ** d) / 2
    kappa = 2 ** (d + 1) * (2 - lam)
    check(Fr(1, 2) <= lam < 2 and 0 < q <= 1, "sat: 1/2 <= lam < 2, 0 < q <= 1")
    check(Fr(1, 2) <= alpha <= 1 and Fr(1, 4) <= a <= Fr(1, 2), "sat: ranges of alpha, a")
    sigma = min(delta / (2 * 4 ** d * q), P ** 2 * q / K ** 2) / 2
    X = (Fr(1), sigma, K * sigma, theta)
    Xp = (Fr(1), sigma, K * sigma, (1 - a) * theta)
    Xb = (Fr(1), sigma, (K - a) * sigma, (1 - a) * theta)
    Y = [mul(Fr(2) ** i, (2 - lam, (2 - 1 / lam) * sigma, (K - 2 * a) * sigma, (1 - 2 * a) * theta))
         for i in range(d + 1)]
    E = Y[d]
    uE, vE, LE, AE = E
    sE = uE * vE
    Ep = (uE, vE, LE, theta / 2)
    Eb = (uE, vE, K * sigma / 2, theta / 2)
    ER = (Fr(0), 2 * vE - sigma / kappa, Fr(0), Fr(0))
    check(uE == kappa / 2 and sE == 4 ** d * q * sigma, "sat: (5.1) u_E, s_E")
    check(LE == (2 ** d * (K - 1) + alpha) * sigma and AE == alpha * theta, "sat: (5.1) L_E, A_E")
    check(Xb == mul(Fr(1, 2), add(R(lam, X), Y[0])), "sat: (5.2) X-bar")
    for i in range(d):
        check(Y[i] == mul(Fr(1, 2), Y[i + 1]), "sat: (5.2) Y_i")
    check(Eb == mul(Fr(1, 2), add(R(kappa, X), ER)), "sat: (5.2) E-bar")
    check(LE - K * sigma / 2 == aE * sE >= 0, "sat: (5.3)")
    for x in [X, Xp, Xb, Ep, Eb, R(lam, X), R(kappa, X)] + Y:
        check(dom.pt(x), "sat: Lemma 5.1(i)")
    check(dom.seg(R(lam, X), Y[0]), "sat: Lemma 5.1(ii)")
    check(ER[1] > 0 and dom.seg(ER, R(kappa, X), open0=True), "sat: Lemma 5.1(iii)")
    for i in range(d):
        check(dom.seg(ZERO, Y[i + 1], open0=True), "sat: t Y_{i+1}")
    check(gain_region(X, K) and AE >= theta / 2, "sat: gain region at X, A_E >= theta/2")
    check(R(lam, X)[0] / (2 * Xb[0]) == lam / 2 and Y[0][0] / (2 * Xb[0]) == (2 - lam) / 2,
          "sat: weights of the split at X-bar")
    check(R(kappa, X)[0] / (2 * Eb[0]) == 1, "sat: weight of the split at E-bar")

    def Gamma(d1):
        g1 = c * X[2] * (X[3] - Xp[3])
        g2 = -d1 * (X[2] ** 2 - Xb[2] ** 2) / (2 * sigma)
        g5 = -d1 * (LE ** 2 - Eb[2] ** 2) / (2 * sE)
        return (g1 + g2 + (2 - lam) / 2 * g5) / sigma

    D = a * (K - a / 2) + (2 - lam) / 2 * aE * ((2 ** d * (K - 1) + alpha) / 2 + K / 4)
    for d1 in (Fr(0), Fr(1, 3), Fr(2)):
        g2c = d1 * aE * ((2 ** d * (K - 1) + alpha) / 2 + K / 4)
        check(Gamma(d1) == a * (c * K * theta - d1 * (K - a / 2)) - (2 - lam) / 2 * g2c,
              "sat: formula for Gamma")
        check(Gamma(d1) == a * c * K * theta - d1 * D, "sat: Gamma = acK theta - delta1 D")
    rho = a * K / D
    d1 = Fr(99, 100) * theta * rho * c
    check(Gamma(d1) > 0, "sat: Gamma > 0 below the threshold")
    if report:
        out("  K=%s d=%d t=%s: lam=%s 4^d q=%s a_E=%s rho(d,lam)=%s  [3K/(K+1/2)^2=%s]"
            % (K, d, t, fl(lam), fl(4 ** d * q), fl(aE), fl(rho), fl(3 * K / (K + Fr(1, 2)) ** 2)))
    return rho


# ---------------------------------------------------------- symbolic checks
def symbolic():
    u, v, L, A, du, dv, dL, dA, e = sp.symbols('u v L A du dv dL dA e', real=True)
    s0, L0, A0 = sp.symbols('s0 L0 A0', real=True)
    cf = sp.symbols('f0:10', real=True)
    S, Lv, Av = sp.symbols('S Lv Av', real=True)
    mon = [1, S - s0, Lv - L0, Av - A0, (S - s0) ** 2, (S - s0) * (Lv - L0), (S - s0) * (Av - A0),
           (Lv - L0) ** 2, (Lv - L0) * (Av - A0), (Av - A0) ** 2]
    Fpoly = sum(ci * mi for ci, mi in zip(cf, mon))

    def Fof(sv, lv, av):
        return Fpoly.subs({S: sv, Lv: lv, Av: av}, simultaneous=True)

    B = lambda x: x[0] * Fof(x[0] * x[1], x[2], x[3])
    x = (u, v, L, A)
    w = (du, dv, dL, dA)
    lhs = sp.diff(B(tuple(xi + e * wi for xi, wi in zip(x, w))), e, 2).subs(e, 0)
    s = u * v
    at = {S: s, Lv: L, Av: A}
    Fs, FL, FA = [sp.diff(Fpoly, z).subs(at, simultaneous=True) for z in (S, Lv, Av)]
    H = sp.Matrix(3, 3, lambda i, j: sp.diff(Fpoly, (S, Lv, Av)[i], (S, Lv, Av)[j]).subs(at, simultaneous=True))
    alpha = du / u
    what = sp.Matrix([u * dv + v * du, dL, dA])
    xi = sp.Matrix([2 * Fs, FL, FA])
    rhs = u * ((what.T * H * what)[0] + 2 * alpha * (xi.T * what)[0] - 2 * s * alpha ** 2 * Fs)
    check(sp.simplify(sp.expand(lhs - rhs)) == 0, "identity (7.1)")
    out("identity (7.1) holds for B = u F(uv, L, A) with F a general quadratic polynomial (all 2-jets)")

    Kp, tp, dp = sp.symbols('K t d', positive=True)
    Q = sp.symbols('Q', positive=True)        # Q = 2^d, so q_d = t/Q
    lam_d = sp.solve(sp.Eq((2 - sp.Symbol('l')) * (2 - 1 / sp.Symbol('l')), tp / Q), sp.Symbol('l'))
    lam_d = [r for r in lam_d if sp.limit(r, Q, sp.oo) == 2][0]
    aE = (Kp - 1) * (Q - sp.Rational(1, 2)) / (Q * tp - 1)
    al = sp.Rational(1, 2) + aE
    aa = (1 - al / Q) / 2
    Dd = aa * (Kp - aa / 2) + (2 - lam_d) / 2 * aE * ((Q * (Kp - 1) + al) / 2 + Kp / 4)
    lim = sp.simplify(sp.limit(aa * Kp / Dd, Q, sp.oo))
    check(sp.simplify(lim - 3 * Kp / (Kp + sp.Rational(1, 2)) ** 2) == 0, "limit of rho")
    out("limit of rho(d, lam_d) as d -> oo, with (2-lam_d)(2-1/lam_d) = t 2^-d: %s" % sp.factor(lim))


def main():
    out("Exact checks for main.tex (Fractions; no floating point in any comparison).")
    out("")
    lemma_products()
    out("")
    out("Proposition 3.1 (dyadic example):")
    for N in (1, 2, 3, 5, 8, 11):
        for s in (Fr(1, 3), Fr(5, 2)):
            tot = dyadic_example(N, s)
        out("  N=%d: A_J <= 1, u_J v_J <= s, x_{I_k} = (2^k, s 2^-k, s, 1), sum = (N/2+1) s = %s for s = 5/2"
            % (N, tot))
    out("")
    out("Theorem 1.1 (cycle of Section 3; K = 1, delta1 < 2c):")
    for (c, d1, delta, P) in [(1, 0, 1, 1), (1, 1, 1, 1), (1, Fr(3, 2), 1, 1), (1, Fr(19, 10), 1, 1),
                              (1, Fr(199, 100), 1, 1), (2, 3, Fr(1, 10), 3), (Fr(1, 2), Fr(9, 10), 5, Fr(1, 4))]:
        tower(c, d1, delta, P)
    out("")
    out("Theorem 1.2 (cycle of Section 4; delta1 < 4c/K):")
    for (K, d1, delta, P) in [(1, 0, 1, 1), (1, 1, 1, 1), (1, 3, 1, 1), (1, Fr(39, 10), 1, 1),
                              (2, 1, 1, 1), (2, Fr(19, 10), Fr(1, 10), 3), (Fr(1, 2), 7, 1, 1),
                              (4, Fr(9, 10), 1, 1), (8, Fr(49, 100), 1, 1), (10, Fr(39, 100), 2, Fr(1, 2)),
                              (Fr(1, 10), 39, 1, 1)]:
        slide(K, 1, d1, delta, P)
    out("")
    out("Theorem 1.3 (recursion of Section 5; theta = 9/10, delta = P = 1):")
    for K in (1, Fr(3, 2), Fr(1866, 1000), 2, 3):
        t = 2 * (Fr(K) - 1) + 1
        for d in (3, 6, 10, 16, 24, 40):
            satellite(K, d, t, Fr(9, 10), 1, 1, 1)
    satellite(2, 12, 3, Fr(1, 2), Fr(3, 7), Fr(1, 100), 5)
    out("")
    symbolic()
    out("")
    out("%d exact checks; all exact checks passed" % NCHECK)


if __name__ == "__main__":
    main()
