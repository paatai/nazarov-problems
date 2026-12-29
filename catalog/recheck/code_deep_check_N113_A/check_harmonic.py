# Curated by Paata Ivanisvili
"""Sections 8-11 and Appendices B, C of arXiv:2612.41857v1: Proposition 4.2 for 47 <= n <= 474,
re-implemented from the printed formulas.  All comparisons are certified with Arb balls; floating point
is used only to choose parameters (u, p, s, r_*, lambda).
usage: check_harmonic.py first_n last_n [D]   (D: use also ||S-I|| <= 2 alpha sqrt(Delta), as in Section 12)"""
import sys
from common_bp8 import *
ctx.prec = 128
E = lambda q: A(q).exp()
B1 = Q("1.000001")
def spm(n):
    for end, a, b in ((50, ".88", "2"), (51, ".88", "1.93"), (52, ".85", "2"), (54, ".85", "1.93"), (57, ".82", "1.93"), (64, ".775", "1.93"), (78, ".775", "1.85"), (277, ".80", "1.85"), (474, ".775", "1.85")):
        if n <= end: return Q(a), Q(b)
def least(vals):                      # the ball with the smallest upper bound (every member is an admissible bound)
    return min(vals, key=lambda v: float(v.upper()))
def larger(x, y): return x if x > y else (y if y > x else x.union(y))
_exp = [E(Q(-i, 64)) for i in range(4097)]
def tilt_lemmas():
    """the one-variable inequalities for Omega=e^{1.5(1-R^2)}, W=e^{3(1-R)} (they do not depend on n)"""
    def pos(f, df, d2f, lo, hi, name, z=None):
        """f>0 on [lo,hi]; if z is given f(z)=f'(z)=0 and f''>0 near z"""
        st = [(Q(lo), Q(hi), 0)]; c = 0
        while st:
            a, b, k = st.pop(); X = ball(a, b); m = (a + b) / 2; c += 1
            if z is not None and a <= z <= b and d2f(X) > 0: continue
            if f(A(m)) - A((b - a) / 2) * abs(df(X)) > 0: continue
            if k > 40: raise SystemExit("FAIL " + name)
            st += [(a, m, k + 1), (m, b, k + 1)]
        return c
    Om = lambda r: (A(Q("1.5")) * (1 - r * r)).exp(); W = lambda r: (3 * (1 - r)).exp()
    pos(lambda r: Om(r) - 1 / r - 1 + r * r, lambda r: -3 * r * Om(r) + 1 / r**2 + 2 * r, lambda r: (9 * r * r - 3) * Om(r) - 2 / r**3 + 2, ".61", "2", "T1", Q(1))
    # R>=2: 1/R+1-R^2<0.  T2 on [.8,8]; for R>=8: 2.4x^2 > 1.5x+1.. with x=R^2-1>=63 and W<1
    c24 = A(Q("2.4"))
    pos(lambda r: c24 * (1 - r * r) ** 2 - W(r) + 1 + A(Q("1.5")) * (1 - r * r), lambda r: -4 * c24 * r * (1 - r * r) + 3 * W(r) - 3 * r, lambda r: -4 * c24 * (1 - 3 * r * r) - 9 * W(r) - 3, ".8", "8", "T2", Q(1))
    # T3: g=sqrt(.1 (W+.002)) |1-R^2| - |W-R^-3| >= 0;  W<=R^-3.  Divide by (1-R)^2 near 1:
    # R^-3-W = (R-1)^2 int_0^1 (1-s)(12 u^-5 - 9 e^{3(1-u)}) ds, u=1+s(R-1);  |R^-3-W| <= (3/2+..)(R-1)^2
    st = [(Q(".8"), Q(8), 0)]
    while st:
        a, b, k = st.pop(); X = ball(a, b)
        if a <= 1 <= b and b - a < Q(1, 50):
            sup = abs(12 / X**5 - 9 * W(X)) / 2          # |R^-3-W| <= sup (R-1)^2
            if sup**2 * (X - 1) ** 2 < A(Q(".1")) * (1 + X) ** 2 * (W(X) + A(Q(".002"))): continue
        elif (W(X) - X**-3) ** 2 / (W(X) + A(Q(".002"))) < A(Q(".1")) * (1 - X * X) ** 2: continue
        if k > 40: raise SystemExit("FAIL T3")
        m = (a + b) / 2; st += [(a, m, k + 1), (m, b, k + 1)]
    certainly(1 / (A(8) ** 6 * A(Q(".002"))) < A(Q(".1")) * 63**2, "T3 above 8")
    st = [(Q(1), Q(6), 0)]
    while st:                                            # T4: R^-5 <= W+.002 for R>=1 (6^-5<.002)
        a, b, k = st.pop(); m = (a + b) / 2; X = ball(a, b)
        if W(A(m)) + A(Q(".002")) - A(m) ** -5 - A((b - a) / 2) * abs(-3 * W(X) + 5 / X**6) > 0: continue
        if k > 40: raise SystemExit("FAIL T4")
        st += [(a, m, k + 1), (m, b, k + 1)]
    assert Q(1, 6**5) < Q(".002")
    print("PASS one-variable inequalities for the two tilts")
def run(n, useD=False):
    o = {}; g = g_(n); certainly(g < 4, "g"); ast = a_star(n); Le = 10 / (1 + g) - 1
    zp = (arb.pi() * A(1 + Q(2, n))).sqrt() * (A(Q("1.5")) * ast / (n - 1)).exp()
    sm, sp = spm(n); D2 = n * (1 - sm) * (sp - 1); xi = Q((n + 3) * (n + 4), (n + 1) * (n + 2)) - 1
    Dl = -n * (A(1 - sm) * A(sp).log() + A(sp - 1) * A(sm).log()) / (2 * A(sp - sm)); v = A((1 + 8 * (n + D2) / n**2) / (1 + xi) - 1)
    cn = A(Q(n, n + 2)) ** A(Q(n, 2))
    for _ in range(5):
        L = (-(ast + Dl) / n).exp()
        bp = least([1 + A((u + 2) / (2 * u * (1 + u) ** 2)) * v + cn / A((n - 1) * u) * (A(u) / L) ** n for u in [Q(".7") + Q(".006") * i for i in range(50)]])
        Dl = least([Dl, n * bp.log()])
    L = (-(ast + Dl) / n).exp()
    t = (A(8 * sp - n * xi) + A((8 - xi) * (8 * (n + D2) - n * n * xi)).sqrt()) / A(2 * n * (1 + xi)); al = bp * (1 + t) ** A(Q(3, 2))
    certainly(al < A(sp) and A(sm) < L ** A(Q(3 * n, n - 1)), f"(8.4) n={n}")
    D = A(D2).sqrt()
    if useD: D = least([D, 2 * al * Dl.sqrt()]); v = least([v, (1 + 8 * (n + D * D) / n**2) / A(1 + xi) - 1])
    r5 = A(5).sqrt(); sal = al.sqrt(); s8 = A(8).sqrt(); K223 = A(Q("22.3"))
    H = {1: al, 2: 8 * al**2 + D * D, 3: (33 * al * sal + 3 * D * sal) ** 2}; m0 = (n * H[3]).sqrt()
    H[4] = (132 * K223.sqrt() * al**2 + 6 * D * s8 * al) ** 2 + m0**2; H[5] = (660 * K223 * al**2 * sal + 330 * D * al * sal + 5 * m0 * sal) ** 2
    certainly(2 * n * (A(Q(".61")) / L) ** n / A(Q(".61") * (n - 1)) < A(Q(1, 10**6)), "tilt cov"); certainly(20 * A(n) ** 5 / (A(3) ** (n - 3) * L**n) < A(Q(1, 10**6)), "small balls")
    x8 = (A(Q(".8")) / L) ** n; Zp = 1 + A(Q("2.4")) * v + E(3) * x8; e0 = n * x8 / A((n - 6) * Q(".8") ** 6) + v / 10; b1 = A(B1); certainly(e0 < 1, "e0")
    d1 = e0 * (8 * Zp * b1**2 + A(Q(".002")) * H[2]) / (1 - e0); cand = []
    for i in range(6):
        u = Q(i, 2); l = L * E(u / n)
        if l < 1: cand.append(l**-5 * (3 * (l - 1)).exp() * (b1 * (8 * b1**2 + d1) + A(Q(".002")) * H[2]) + 10 * E(-1 + Q(1, n) + u) / ((n - 1) * l))
    A2 = least(cand); a0 = Q(3, n); m = 0
    while True:
        Ke = Q("2.93") + Q(".012") * (n - 79) + Q(m, 100)
        if a0 * Ke**2 * (1 + Ke / (1 + a0 * Ke)) > B1**2 * (1 + a0 * Ke): break
        m += 1
    Ko = (Ke + B1) / (1 + a0 * Ke); assert max(Ke, Ko) <= n and a0 * B1 < 1
    uj = {3: Q("1.4"), 4: Q(4), 5: Q("6.3")}; sv = v.sqrt()
    def rec(j, K, Ap, mm):
        l = L * E(uj[j] / n); dp = 2 * n * factorial(j - 1) * E(uj[j]) / ((n - 1) * (n - 3) * l); c = A(K) / l**2; best = []
        for i in range(11):
            p = 1 + Q(i, 10); be = 1 - K / (4 * n) * (3 * p - 1 / p) ** 2; Bj = Q("4.5") * p / (2 * j - 1) * (Q(2 * j - 1) / ((2 * j + 1) * p * p)) ** j
            if be <= 0 or (j == 4 and not (A(be) > 9 * A(K) * sv / n)): continue
            Ej = 2 * A(Bj) * H[4] + 9 * sv * mm if j == 4 else A(Bj) * H[j]
            best.append((A(be) * mm + c * j * j * (Ap + dp) + A(Q(1, 10**6)) + A(K / n) * Ej) / (A(be) + c * j * j / n))
        return least(best)
    A3 = rec(3, Ko, A2, A(0)); eta = {0: Q(1)}
    for j in range(0, 10, 2): eta[j + 2] = -Q(j + 1, n + j - 1) * eta[j]
    lam = lambda j: j * (n + j - 2)
    def NN(j):
        r = Q(1)
        for i in range(j): r *= 1 + Q(2 * i, n)
        return r
    CC = lambda j: lam(j) ** 2 * eta[j] ** 2 * Q(n) ** (j - 2) / factorial(j) * NN(j)
    def heat(j, AA):
        h = j - 1; S = A(0); ex = [i + 1 - j + Q(2 * i * (i - 1) - j * (j - 2), n) for i in range(h + 1)]; de = [1 + Q(4 * i, n) for i in range(h + 1)]
        assert all(e < 0 or i == h for i, e in enumerate(ex)); cf = [A(comb(h, i) * Q(factorial(h), factorial(i))) * A(AA[i]) for i in range(h + 1)]
        for q in range(1, 480):
            lx = [(A(Q(q, 480))).log(), A(Q(q + 1, 480)).log()]; d = A(0)
            for i in range(h + 1):
                f1 = (A(ex[i]) * (lx[0] if ex[i] < 0 else lx[1])).exp()
                d += cf[i] * f1 * (((1 - (A(de[i]) * lx[0]).exp()) / A(de[i])) ** (h - i) if h > i else 1)
            S += 1 / d
        S = S / 480
        return 2 * A(CC(j)) / (A(Q(n) ** (j - 2) * (1 + Q(j - 2, n)) ** 2) * S)
    AA = {0: Q(1), 1: Q(1), 2: A2, 3: A3}; R4 = heat(4, AA); M42 = ast * R4 * n * n / A(CC(4)); AA[4] = rec(4, Ke, A3, M42); AA[5] = rec(5, Ko, AA[4], A(0)); R6 = heat(6, AA)
    l = L * E(Q("1.4") / n); dp = 4 * n * E(Q("1.4")) / ((n - 1) * (n - 3) * l); c = A(Ko) / l**2; me = []
    for i in range(11):                # Section B.5, directional cubic
        p = 1 + Q(i, 10); be = 1 - Ko / (4 * n) * (3 * p - 1 / p) ** 2
        if be <= 0: continue
        B3 = Q("4.5") * p / 5 * (Q(5) / (7 * p * p)) ** 3; B1_ = Q("1.5") / p
        for si in range(21):
            s = A(Q(si, 2)); F0 = c * (9 * A2 + s * s + dp * (9 + s * s / 2)) + A(Q(1, 10**6)) + A(Ko / n) * ((A(B3) * H[3]).sqrt() + s * (A(B1_) * H[1]).sqrt()) ** 2 - (A(be) + c / n) * s * s
            if not F0 > 0: continue
            a_, b_ = A(be) + 9 * c / n, (A(be) + 3 * c / n) * s; me.append(((b_ * b_ + a_ * F0).sqrt() - b_) / a_)
    me = least(me); d3 = A((3 * eta[2]) ** 2 / 6 * NN(3)) * me**2; d5 = A((5 * eta[4]) ** 2 / 120 * NN(5)) * AA[5]
    # ---- Appendix C: rows
    J0 = Q("2.05"); HH = A(Q(n, 60)).log() if n > 60 else A(0); nu, nu0 = 11 + 4 * HH, 29 + 6 * HH; l, l0 = L * (-nu / n).exp(), L * (-nu0 / n).exp()
    certainly(al * A((1 + Q(2, n)) * Q(n + 1, 2)) <= 2 * n, "(C.2)"); certainly(2 * kappa(n - 1) / kappa(n) * cn <= A(Q(".31")) * A(n).sqrt(), ".31")
    for k in (7, 8): certainly((A(3).sqrt() + A(k - 2).sqrt()) ** 2 > 3 * (l * l + A(J0**2)), "J0")
    def Bim(i, mm, t): return sum(((-Q(3, 2 * n)) ** r * factorial(i + 2 * r) / (factorial(r) * t ** (i + 2 * r + 1)) for r in range(mm + 1)), Q(0))
    t0 = Q("1.32")
    while not (Bim(0, 15, t0) > 0 and Bim(2, 15, t0) > B1 * Bim(0, 14, t0)): t0 -= Q(1, 100)
    B0 = A(Bim(0, 15, t0)); fac = 1 / (A(t0) * A(n).sqrt() * l); y1 = [(A(Q(i, 64)) * fac) ** 2 for i in range(1, 4097)]; y2 = [(A(J0 * Q(i, 160)) / l) ** 2 for i in range(1, 161)]
    e64 = E(Q(1, 64)) - 1; E15 = E(Q("1.5"))
    def T(k):
        gq = (lambda y: y * (y / (1 + y)) ** 3) if k == 8 else (lambda y: y * (y / (1 + y)) ** 2 * (y / (1 + y)).sqrt())
        S = e64 * sum((_exp[i + 1] * gq(y) for i, y in enumerate(y1)), A(0)) + E(-64) * (64**2 + 128 + 2) / (A(t0**2 * n) * l * l)
        r1 = (1 + (E15 - A(Q("2.5"))) * v) * (A(Q("1.5")) * (l * l - 1)).exp() / (l * B0) * S / A(t0)
        r2 = A(Q(".31") * (n - 1)) * A(n).sqrt() * (-nu).exp() / l**2 * A(Q(1, n - k - 2) - Q(1, n - 1)) * sum((gq(y) for y in y2), A(0)) * A(J0 / 160)
        r3 = factorial(k) * (al / (2 * n)) ** A(Q(k, 2)) / (A(J0) ** (k - 2) * l0**3) + 4 * n * n * (n - 1) * (-nu0).exp() / ((n - 4) * l0**4)
        return r1 + r2 + r3
    T7, T8 = T(7), T(8); DD = Q((n - 4) * 8 * 70, 256); d7 = A(DD) * T7; TT = E(15); mm = (1 + TT) * (1 + TT).log() - TT; u = mm / TT**2; p = 2 * mm / TT**3 - (1 + TT).log() / TT**2
    R8 = (p * n * A(DD) * T8 + (u - (1 + TT) * p) * A(n * (1 + lam(8)) * eta[8] ** 2)) / u**2
    pi_ = lambda i: Q((i + 1) ** 2 * (n + i - 2), (n + 2 * i - 2) * (1 + lam(i))); u4, u6 = A(Q(n * (1 + lam(4)), lam(4) ** 2)) * R4, A(Q(n * (1 + lam(6)), lam(6) ** 2)) * R6
    ee = {3: A(1 - pi_(4)) * u4, 5: A(pi_(4)) * u4 + A(1 - pi_(6)) * u6, 7: A(pi_(6)) * u6 + R8}; dd = {3: d3, 5: d5, 7: d7}
    U0 = (zp**2 + 2 * zp + 3) / (2 * n) * (n * n * R4 / lam(4) ** 2 + n * n * R6 / lam(6) ** 2 + n * R8 / (1 + lam(8)))
    def Cl(la, r):
        c = {j: Q(4, 5) / (j * (1 - la) - Q(8, 5) * la) for j in dd}; assert all(x > 0 for x in c.values()); ds = sum((A(c[j]) * dd[j] for j in dd), A(0)); F = A(r * r) - ell(A(r)) / ds
        if not ds >= A(Q(1, 8)):
            w = 1 - 8 * ds; w = w if w > 0 else ball(0, 1); x = 2 / (1 + w.sqrt()); F = larger(F, x * x - ell(x) / ds)
        return U0 + F * sum((A(c[j]) * ee[j] for j in dd), A(0))
    lcs = (n - 1) * (2 * lgam(Q(n - 1, 2)) - lgam(Q(n, 2)) - lgam(Q(n - 2, 2)) - A(1 - Q(1, n)).log() / 2)
    certainly(lcs < 0 and n - 2 > 3 * zp * zp, "Lemma 9.3"); rs = None
    for i in range(178, 601):
        r = Q(i, 100)
        if lcs + (A(r) / arb.pi().sqrt()).log() > ast * Cl(Q(0), r): rs = r; break
    if rs is None: raise SystemExit(f"FAIL barrier n={n}")
    best = min(((Cl(Q(i, 200), rs) / A(Q(i, 200)), i) for i in range(12, 110)), key=lambda z: float(z[0].upper()))
    b = best[0] * ast; good = b < A(Q("3.20")) if n <= 52 else best[0] < Le - A(Q(".12"))
    certainly(good, f"Prop 4.2 n={n}", f"{best[0]} {Le}")
    return dict(r=rs, lam200=best[1], ratio=best[0], bmax=b, Le=Le, astar=ast, zp=zp, bp=bp, al=al, U0=U0, d3=d3, d5=d5, d7=d7, e3=ee[3], e5=ee[5], e7=ee[7])
if __name__ == "__main__":
    lo, hi = int(sys.argv[1]), int(sys.argv[2]); uD = len(sys.argv) > 3; tilt_lemmas(); wm = None
    for n in range(lo, hi + 1):
        o = run(n, uD); m = float(A(Q("3.20")) - o["bmax"]) if n <= 52 else float(o["Le"] - A(Q(".12")) - o["ratio"]); wm = min(wm, (m, n)) if wm else (m, n)
        print(f"n={n} r*={float(o['r'])} 200lambda={o['lam200']} C/lambda={float(o['ratio']):.5f} L_ent={float(o['Le']):.5f} b<={float(o['bmax']):.4f} margin={m:.4f} PASS", flush=True)
    print(f"ALL PASS n={lo}..{hi}, smallest margin {wm}")
