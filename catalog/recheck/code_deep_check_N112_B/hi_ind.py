# Curated by Paata Ivanisvili
"""Fixed dimension n, N1<=n<=247: own program for an upper bound of p/a on the whole square 0<=r=a/n<=a_n/n, 0<=h_*=H_f/a<=1.
Ingredients (all re-derived by hand, see the report): entry bounds of Section 22 (own iteration), slices and heat dissipation of
Section 24 with the CORRECTED parity test (the displayed 'sharper test' of Section 24.1 has an algebra error), tail kernels of 25.1,
support excess and parallel body of 25.3 / Lemma 15.1, transport inequality with 2.895 (Section 23).  Not used: the mixed determinant estimate.
Arithmetic: ball arithmetic for all scalars; the sums over the 1023 heat cells are double precision sums of positive terms with tables
rounded up and a relative allowance 1e-10 (true rounding error < 1e-12)."""
from ivl import *
from math import comb, factorial, sqrt as fs, exp as fe, log as fl
import numpy as np, sys, time
ctx.prec = 110
HF = Fraction(1, 2)
ONE = arb(1)
EE = arb(1).exp()
GUARD = Q("0.0000000001")


def amin(*l):
    return min(l, key=lambda x: float(x.upper()))


def amax(*l):
    return max(l, key=lambda x: float(x.upper()))


phi = lambda t: (t + 2) / 2 + 3 / (4 * t + 2)
psi_ = lambda t: t + 1 / t + 1 / (t + 2 + 1 / t)
lfun = lambda t: t * (t + 1) ** 2 / phi(t)
chi = lambda R: (R + 2) / (2 * R * (1 + R) ** 2)
OFF = {3: 2, 4: 4, 5: 7, 6: 9, 7: 11, 8: 13, 9: 15, 10: 17, 11: 19}
B1 = Q("1.00707")
TMAX = Fraction(23, 10)
MESH = 1024
REPAIR = False          # hi_ind.py alone: corrected parity test without the improved variance inequality


class Dim:
    """tables for one dimension"""

    def __init__(s, n):
        s.n = n; s.N = arb(n)
        N = s.N
        s.eta = (N + 3) * (N + 4) / ((N + 1) * (N + 2))
        s.an = Q(Fraction(n, 2)) * (arb.pi() * (N + 2)).log() - Q(Fraction(n, 2) + 1).lgamma() - Q("1.2296") * n
        s.rmax = Fraction(float((s.an / n).upper())).limit_denominator(10 ** 7) + Fraction(1, 10 ** 6)
        # parity: 2 g k^2/(1+g k) > eta b1^2 (1+g b1-g H)/(b1+H+g b1^2), H=k/(1+g k).
        # eta=2: corrected form of the text's test.  eta<2 (REPAIR=True): variance inequality for g-strongly log-concave laws,
        # eta+g*lam*eta^2=2 with lam = lower bound of the least eigenvalue of the tilted covariance (see sec24_parity_error.py)
        g = Q(Fraction(33, 10 * n))
        s.etaV = arb(2)
        if REPAIR:
            ew = entry(s, Fraction(0), s.rmax, Fraction(0), Fraction(1))
            q = (Q("0.15") * ew['v'] + Q("0.06") * Q("0.38") * (Q("0.8") / ew['L']) ** n + Q("0.38") * (Q("0.7") / ew['L']) ** n * N / ((N - 1) * Q("0.7"))) * (1 + ew['A2'])
            lam = (1 - q.sqrt()) / (1 + Q("2.6") * ew['v'])
            assert lam > Q("0.5")
            s.etaV = (-1 + (1 + 8 * g * lam).sqrt()) / (2 * g * lam)
        def ok(k):
            H = k / (1 + g * k)
            return g * k * k / (1 + g * k) > s.etaV / 2 * B1 ** 2 * (1 + g * B1 - g * H) / (B1 + H + g * B1 ** 2)
        a, b = 1.0, 8.0
        for _ in range(45):
            m = (a + b) / 2
            if ok(Q(Fraction(m))):
                b = m
            else:
                a = m
        s.Ke = Q(Fraction(b)); assert ok(s.Ke)
        s.H = s.Ke / (1 + g * s.Ke); s.Ko = (s.Ke + B1) / (1 + g * s.Ke)
        assert s.Ko / n < Q("0.039")
        s.tab = {k: s.heat_table(k) for k in (4, 6, 8, 10, 12)}
        s.ck = {}
        s.lr = {}
        for k in (4, 6, 8, 10, 12, 14):
            l = k * (k + n - 2); r = Fraction(1)
            for i in range(1, k, 2):
                r *= Fraction(i, n + i - 2)
            d = Fraction(1)
            for i in range(k):
                d *= Fraction(n + 2 * i, n)
            s.ck[k] = Q(l * l * r * r * d / factorial(k)); s.lr[k] = Q((l * r) ** 2)
        s.aux = [s.aux_gauge(Fraction(3)), s.aux_gauge(Fraction(33, 10))]
        s.rows = None

    def Brad(s, A):
        """constant B of the radial test u^2-(K/n)(..)^2>=1-KB/n for the cutoff A=max(1,c) (three verified versions, see sec22_25_scalars.py)"""
        if s.Ko / s.n < Q("0.033"):
            return Q("1.96") + 8 * (A - 1) if A < Q("1.18") else None
        if s.Ko / s.n < Q("0.034"):
            return 2 + Q("8.5") * (A - 1) if A < Q("1.145") else None
        return Q("2.35") + 13 * (A - 1) if A < Q("1.135") else None

    # -- heat coefficients C_{hi}(x) on [c/M,(c+1)/M], c>=1, rounded up
    def heat_table(s, k):
        n, h = s.n, k - 1
        mu = [Fraction(i) + Fraction(2 * i * (i - 1), n) for i in range(h + 1)]
        T = np.zeros((h + 1, MESH - 1))
        for i in range(h + 1):
            pr = 1
            for j in range(i + 1, h + 1):
                pr *= j * j
            inv = []
            for j in range(i, h + 1):
                d = Fraction(1)
                for l in range(i, h + 1):
                    if l != j:
                        d *= mu[l] - mu[j]
                inv.append(Q(pr / d))
            e = mu[i] - h - Fraction(k * (k - 2), n)
            for c in range(1, MESH):
                x0 = Q(Fraction(c, MESH)); lx = x0.log()
                if i == h:
                    S = ONE
                else:
                    S = sum((v * (Q(mu[j] - mu[i]) * lx).exp() for v, j in zip(inv, range(i, h + 1))), arb(0))
                xe = (Q(e) * lx).exp() if e <= 0 else (Q(e) * Q(Fraction(c + 1, MESH)).log()).exp()
                T[i, c - 1] = float((S * xe).upper()) * (1 + 1e-14)
        return T

    # -- auxiliary gauge of Section 24 with parameter cg/(n+2): constants on [.75,TMAX]
    def aux_gauge(s, cg):
        n = s.n; c = Q(cg / (n + 2))
        w = lambda j, t: t ** (j + 1) * (1 + c * (t - 1)) ** (-n - j)
        m = 330
        lo_, hi_ = Fraction(3, 4), TMAX
        k2 = k2p = k4 = k4p = arb(0); w2m = arb(0)
        X1 = (Fraction(998, 1000), Fraction(1002, 1000))
        # near 1: |1-w_j| <= D_j |t-1| with D_j = sup|w_j'| there
        X = fival(*X1)
        D2 = abs(w(2, X) * (3 / X - (n + 2) * c / (1 + c * (X - 1)))); D4 = abs(w(4, X) * (5 / X - (n + 4) * c / (1 + c * (X - 1))))
        V1 = X * (X + 1) ** 2
        k2, k2p, k4, k4p = D2 ** 2 / V1, D2 ** 2 / phi(X), D4 ** 2 / V1, D4 ** 2 / phi(X)
        w2m = w(2, X)
        def mono(j, a, b):
            """enclosure of w_j on [a,b]: endpoint values when the logarithmic derivative has a sign"""
            t = fival(a, b)
            dl = (j + 1) / t - (n + j) * c / (1 + c * (t - 1))
            return w(j, Q(a)).union(w(j, Q(b))) if (dl > 0 or dl < 0) else w(j, t)
        nodes = [X1[0]]
        while nodes[-1] > lo_:
            nodes.append(max(lo_, 1 - (1 - nodes[-1]) * Fraction(103, 100)))
        cells_ = [(nodes[i + 1], nodes[i]) for i in range(len(nodes) - 1)]
        nodes = [X1[1]]
        while nodes[-1] < hi_:
            nodes.append(min(hi_, 1 + (nodes[-1] - 1) * Fraction(103, 100)))
        cells_ += [(nodes[i], nodes[i + 1]) for i in range(len(nodes) - 1)]
        cells_ = [(Fraction(float(a)), Fraction(float(b))) for a, b in cells_]
        for a, b in cells_:
            t = fival(a, b); z_ = a if a > 1 else b          # endpoint closest to 1
            W2, W4 = mono(2, a, b), mono(4, a, b)
            zq = Q(z_)
            q = (zq * zq - 1) ** 2 * zq; ph = phi(zq) * (zq - 1) ** 2   # both are smallest at the endpoint closest to 1
            if b < 1:
                ph = phi(t) * (zq - 1) ** 2
            k2 = k2.max((1 - W2) ** 2 / q); k2p = k2p.max((1 - W2) ** 2 / ph)
            k4 = k4.max((1 - W4) ** 2 / q); k4p = k4p.max((1 - W4) ** 2 / ph)
            w2m = w2m.max(W2)
            z = 1 + c * (t - 1)
            assert (1 / t - n * c / z) ** 2 - 1 / t ** 2 + n * c * c / z ** 2 > 0
        z = 1 + c * (X - 1)
        assert (1 / X - n * c / z) ** 2 - 1 / X ** 2 + n * c * c / z ** 2 > 0 and 1 - n * c < 0
        return [arb(x.upper()) for x in (k2, k2p, k4, k4p, w2m)]

    # -- tails on a grid of L
    def rows_build(s, vmax, almax):
        n, N = s.n, s.N
        a_ = Q(Fraction(3, 2 * n))
        old = ctx.prec; ctx.prec = 260
        t = Fraction(1395, 1000)
        while True:
            T_ = Q(t)
            I0 = (arb.pi() / a_).sqrt() / 2 * (T_ * T_ / (4 * a_)).exp() * (T_ / (2 * a_.sqrt())).erfc()
            I1 = (1 - T_ * I0) / (2 * a_); I2 = (I0 - T_ * I1) / (2 * a_)
            if I2 / I0 > Q("1.00001"):
                break
            t -= Fraction(1, 2000)
        ctx.prec = old
        tt = Q(t)
        J0 = Q("2.30")
        s.Lgrid = [Fraction(i, 400) for i in range(328, 401)]
        s.rowtab = {}
        xs = np.arange(0, 60 * 40 + 1) / 40.0
        wt = np.exp(-xs[:-1]) - np.exp(-xs[1:])                # mass of the cells
        qs = np.arange(1, 921) * 2.30 / 920
        for k in (10, 12, 14):
            corr = (k == 10 and n <= 154)
            if corr and n >= 127:
                g = lambda y: y ** 5 * (1 + y / 4) / (1 + y) ** 4 * (1 - (1 + y) ** -5.0) ** 3
                b = 17
            elif corr:
                g = lambda y: y ** 5 * (100 + 83 * y + 13 * y * y) / (100 * (1 + y) ** 5) * (1 - (1 + y) ** -4.0) ** 3
                b = 17
            else:
                g = lambda y, k=k: y ** (k // 2) * (1 + y / 4) / (1 + y) ** (k // 2 - 1)
                b = k + 1
            wp = Q(Fraction(k * k * comb(k, k // 2), 2 ** k))
            for Lf in s.Lgrid:
                L = Q(Lf); best = None
                for d in (13, 15, 17, 19, 21, 23, 26):
                    l = L * (-Q(d) / n).exp()
                    M = float((tt * tt * n * l * l).lower()) * (1 - 1e-13)
                    # g increasing: right endpoints; beyond 60 use g(y)<=y^{k/2}(..)<= y^{k/2} and the incomplete gamma tail
                    main = Q(Fraction(float(np.sum(g(xs[1:] ** 2 / M) * wt)))) * (1 + GUARD)
                    tail = sum((Q(Fraction(factorial(k), factorial(i))) * Q(60) ** i for i in range(k + 1)), arb(0)) * (-Q(60)).exp() / Q(Fraction(M)) ** (k // 2)
                    if k // 2 > 0:
                        main += tail * (1 + Q(Fraction(1, 4)) * 0) + tail * 0
                    main = main * (1 + 2 * vmax) / (I0 * tt) * (Q("1.5") * (l * l - 1)).exp() / l
                    ll = float(l.lower()) * (1 - 1e-14)
                    gi = Q(Fraction(float(np.sum(g(qs ** 2 / ll ** 2))) * 2.30 / 920)) * (1 + GUARD)
                    short = Q("0.31") * N.sqrt() * (N - 1) / (N - 1 - b) * (-Q(d)).exp() / (l * l) * gi
                    l0 = L * (-Q(46) / n).exp()
                    far = factorial(k) * (almax / (2 * N)) ** (k // 2) * J0 ** (4 - k) / l0 ** 5
                    deep = 8 * N ** 3 * (N - 1) / (N - 6) * (-Q(46)).exp() / l0 ** 6
                    val = main + short + far + deep
                    best = val if best is None else amin(best, val)
                pre = (N - 4) ** 2 * wp if (corr and n >= 127) else (N - 4) * (N - 6) * wp
                if corr:
                    best += (300 + 1100 * 155 / N) / Q(155) ** 5 if n >= 127 else (280 + 900 * 126 / N) / Q(126) ** 5
                s.rowtab[k, Lf] = arb((pre * best).upper())
        s.vmax, s.almax = vmax, almax

    def T(s, k, L):
        g = [x for x in s.Lgrid if Q(x) <= L]
        return s.rowtab[k, g[-1]]


def entry(D, rm, rp, hm, hp, rounds=7, rad=None):
    n, N = D.n, D.N
    rp_, hm_ = Q(rp), Q(hm)
    al, de = (Q("1.74"), Q("2.850")) if n >= 130 else (Q("1.81"), Q("3.486"))
    d0 = Q("6.25") * de
    ds = arb(9); vb = arb(9); bs = Q("1.05"); Tm = Q("2.49"); b = bs; A2 = arb(1000)
    k34 = Q(Fraction(3, 4))
    for it in range(rounds):
        L = (-rp_ - de / N).exp()
        m0 = k34 ** (n - 1) / L ** n
        Um = 1 - 3 * Q("0.67") ** (n - 1) / L ** n
        v = amin((1 + 8 * (N + d0) / N ** 2) / D.eta - 1, vb)
        Vt = N * (N + 4) / (N + 2) ** 2 * (1 + v) - 1
        q2 = m0 + amin(Q("0.12") * Vt, Q("0.16") * ds)
        w4 = lambda t: t ** 5 * (1 + 3 * (t - 1) / (N + 2)) ** (-n - 4)
        wT = w4(Tm)
        for i in range(0, 5):
            l = L * (Q(i) / N).exp()
            wl = w4(l); wl = wl if wl < wT else wT if wT < wl else wl.min(wT)
            F = N * (N + 1) / ((N + 2) * (N + 3) * Um * wl)
            f0 = Q("2.2") if l > Q("0.94") else Q(3)
            assert l > Q("0.7")
            dd = 1 - F * q2
            if dd > 0:
                A2 = amin(A2, (8 * F + 2 * f0 * Q(i - 1).exp() / ((N - 1) * l) + 2 * m0) / dd)
        # b_*
        ex = arb(0)
        P = 60; Rs = [Q(Fraction(2, 5)) + Q(Fraction(47, 100 * P)) * i for i in range(P + 1)]
        for i in range(P):
            gg = (chi(Rs[i]) - Q("0.51")) * (1 - Rs[i] ** 2) ** 2
            if gg > 0:
                ex += gg * (Rs[i + 1] ** n - Rs[i] ** n)
        ex = (ex + Rs[0] ** (n - 1) * 2) * Q("0.38") / L ** n
        assert chi(Rs[P]) < Q("0.51")
        cand = [bs, 1 + Q("0.51") * v + ex]
        if ds < Q("0.5"):
            cand.append(N / ((N - 1) * (1 - ds)) * (N / (N + 2)).sqrt())
        bs = amin(*cand)
        cb = [bs, 1 / (1 - m0 - Q("0.6") * Vt)]
        if ds < Q("0.5"):
            cb.append(1 / (1 - ds))
        b = amin(*cb)
        H2 = 8 * al * al + d0
        dd = L ** (3 * N / (N - 1)); kap = (dd - 1 - dd.log()) / (2 * (1 - dd) ** 2)
        d0 = amin(d0, A2 * (b * b * m0 + b * Vt * amax(psi_(k34), psi_(Tm))))
        C0 = b * b * A2 + b * H2 / 4
        den = 1 - 5 * kap * C0 / (N - 1)
        if den > 0:
            ds = amin(ds, (1 - hm_) * N * rp_ / ((N - 1) * den))
            d0 = amin(d0, (111 * b * b * A2 + 69 * b * H2) * ds / 40)
        if rad is not None:                      # radial information from the cap argument (caps.py)
            ds = amin(ds, rad['ds']); vb = amin(vb, b * rad['Vt'] + 4 * (1 + b * rad['Vt']) / (N * (N + 4)))
            d0 = amin(d0, (111 * b * b * A2 + 69 * b * H2) * ds / 40)
        de = amin(de, kap * d0)
        for _ in range(3):
            disc = (9 - D.eta) * (8 * (N + d0) - (D.eta - 1) * N ** 2)
            al = amin(al, bs * (1 + (8 * al - N * (D.eta - 1) + disc.sqrt()) / (2 * N * D.eta)) ** Q(Fraction(3, 2)))
        if ds < 1:
            l = L * (1 / N).exp(); l = l if l < 1 else (ONE if l > 1 else l.min(ONE))
            H0 = N * (N + 1) / ((N + 2) * (N + 3) * Um * w4(l).min(wT))
            De = 6 * H0 + 9 / ((N - 1) * l) + 3 * m0 - 1
            pr = ONE
            for i in range(1, 5):
                pr *= N + i
            c4 = 6 * ((N + 1) * (N + 2)) ** 2 / pr
            for _ in range(2):
                He = c4 * al * al - 2 * al + 1 + v + 2 * ((c4 - 1) * al * al * v).sqrt()
                al = amin(al, 1 + ((111 * b * b * De + 69 * b * He) * ds / 40).sqrt())
        Tm = amin(Tm, Q("1.32") * (6 * al / arb.pi()).sqrt())
        if ds < 9:
            D0 = b * lfun(Tm) * ds
            vb = amin(v, D0 + 4 * (1 + D0) / (N * (N + 4)))
    L = (-rp_ - de / N).exp()
    m0 = k34 ** (n - 1) / L ** n
    Vt = N * (N + 4) / (N + 2) ** 2 * (1 + vb) - 1
    return dict(L=L, v=vb, A2=A2, b=b, bs=bs, al=al, d0=d0, ds=ds, Tm=Tm, m0=m0, Vt=Vt)


XL = np.arange(1, MESH) / MESH


def psi_d(i):
    if i == 0:
        return Q(HF), Q(Fraction(1, 6))
    x = Q(i).exp() - 1; lg = Q(i)
    return ((1 + x) * lg - x) / x ** 2, -(lg * x * x - 2 * x * ((1 + x) * lg - x)) / x ** 4


PSI = [(Q(Fraction(i, 4)).exp(),) + psi_d(Fraction(i, 4)) for i in range(0, 41)]


def bound(D, rm, rp, hm, hp, info=False, data=None, rad=None):
    n, N = D.n, D.N
    e = entry(D, rm, rp, hm, hp, rad=rad)
    assert D.Ko / n < Q("0.034") or e['Tm'] * (1 + 2 / N).sqrt() < Q("2.32")          # range of the third radial test in Brad
    assert e['Tm'] < Q(TMAX) and e['v'] < D.vmax and e['al'] < D.almax
    rm_, rp_, hp_ = Q(rm), Q(rp), Q(hp)
    L, v, A2, al = e['L'], e['v'], e['A2'], e['al']
    sc = lambda c: Q("0.38") * (Q(c) / L) ** n * N / ((N - 1) * Q(c))
    z0 = (720 * v * v) ** Q(Fraction(1, 3)) * al / 2
    DW = amin(((1 + A2) * (Q("0.012") * v + sc("0.78"))).sqrt(), Q("0.043") * z0 + sc("0.78"), Q("0.020") * z0 + sc("0.83"))
    q4 = amax(arb(2), A2 - 2 * N / (N + 2))

    def par(j, K, cap=None):
        """cap: upper limit of A (the constants in D_W are proved for A<=1.16, sec24_DW.py)"""
        o = OFF[j]
        while True:
            c = L * (Q(o) / N).exp(); A = c if c > 1 else (ONE if c < 1 else c.max(ONE))
            B = D.Brad(A) if cap is None or A < cap else None
            if B is not None:
                break
            o -= 1
        ee = Q("0.8") * N * factorial(j - 1) * Q(o).exp() / ((N - 1) * (N - 3) * c)
        return c, 1 - K * B / N, K * j * j / c ** 2, ee

    def step(j, K, m, Ap):
        c, be, g, ee = par(j, K)
        return amin(N * Ap, (be * m + g * (Ap + ee) + Q("0.000001")) / (be + g / N))

    def proj(j, Ap):
        c, be, g, ee = par(j, D.H, Q("1.16")); best = None
        for dl in (Fraction(1, 10), Fraction(1, 5), Fraction(2, 5)):
            den = be + g / N - B1 / D.Ke * (1 + Q(1 / dl)) * DW
            if not den > 0:
                continue
            au = (g * (Ap + ee) + Q("0.000001")) / den; cu = B1 / D.Ke * (1 + Q(dl)) / den
            if best is None or up(au) < up(best[0]):
                best = (au, cu)
        return best

    def heat(k, A, mm):
        """bound of |T_k|^2/a"""
        C = D.tab[k]; h = k - 1; c = (1 + Q(Fraction(k - 2, n))) ** 2
        T = A[h]; res = None
        pj = proj(h, A[h - 1])
        for T1 in ([T, pj[0]] if pj else [T]):
            Af = np.array([up(a) for a in A[:h]] + [up(T1)])
            y = 1 / ((Af @ C) * (1 + 1e-12))
            I = Q(Fraction(float(y.sum()))) / MESH; I = ival(I * (1 - GUARD), I * (1 + GUARD))
            P1 = Q(Fraction(float((C[h] * y * y).sum()))) / MESH * (1 + GUARD)
            P2 = Q(Fraction(float((XL * y * y).sum()))) / MESH * (1 - GUARD)
            best = T
            if pj:
                au, cu = pj
                if k == 4:
                    if cu * P1 < P2:
                        best = amin(T, au)
                else:
                    ex = 1 + (2 * k - 4) / n
                    be = Q(Fraction(float(((XL * y * y) * (XL ** (-ex) - 1)).sum() / (XL * y * y).sum()))) * (1 + GUARD)
                    # b_k decreasing in x, so the left endpoint value is an upper bound; weights x at the right endpoint cost < 1/c-relative: use x_{i+1}/x_i
                    be = be * Q(2)
                    BB = (Q(h * n) / (n + 2 * k - 4)) ** 2 * mm
                    for dl in (Fraction(1, 5), Fraction(1, 2), Fraction(1), Fraction(3, 2)):
                        if cu * (1 + Q(dl)) * P1 < P2:
                            best = amin(best, au + cu * (1 + Q(1 / dl)) * be ** 2 * BB)
            q = I + P1 * (best - T1) if best > T1 else I * 1 + (Q(Fraction(float((C[h] * y * y).sum()))) / MESH * (1 - GUARD)) * (best - T1)
            val = 2 * hp_ * q / (c * I * I)
            res = val if res is None else amin(res, val)
        return res

    def rad_e(k, ek, Ak):
        """|T_k|^2/a <= (J(eta)/a)(A_k+eta s_k), J(eta)=E_mu (1-1/f)^2/(1+eta/f)"""
        if rad is None:
            return ek
        sk = Q(Fraction(factorial(k)))
        for i in range(k):
            sk /= 1 + Q(Fraction(2 * i, n))
        return amin(ek, *[J_ * (Ak + eta_ * sk) for eta_, J_ in rad['J']])

    a = rp_ * n
    M4b = arb(10) ** 18
    for it in range(3):
        A3 = step(3, D.Ko, arb(0), A2)
        pj = proj(3, A2)
        if pj:
            au, cu = pj; c, be, _, ee = par(3, D.Ko); k0 = D.Ko / c ** 2; den = be + 9 * k0 / N
            for lm in (Fraction(1, 5), Fraction(3, 10), Fraction(2, 5)):
                lm = Q(lm)
                A0 = (9 * k0 * (A2 + ee) + Q("0.00001")) / den
                b0 = (2 * lm * (be + 3 * k0 / N) + lm * lm * (be - (1 - 1 / N + ee / 2) * k0 - Q("0.00001"))) / den
                if b0 > 0 and A0 > au:
                    A3 = amin(A3, au + cu * (A0 - au) / (b0 + cu))
        A = [ONE, ONE, A2, A3]
        w = {}
        e4 = heat(4, A, arb(0))
        M4 = amin(e4 * a, M4b)
        # fourth-moment feedback
        A4f = step(4, D.Ke, amin(M4, N * A3), A3)
        e4 = rad_e(4, e4, A4f); M4 = amin(M4, e4 * a); A4f = step(4, D.Ke, amin(M4, N * A3), A3)
        for (k2, k2p, k4, k4p, w2m) in D.aux:
            q2 = e['m0'] + amin(k2 * e['Vt'], k2p * e['ds']); qq = e['m0'] + amin(k4 * e['Vt'], k4p * e['ds'])
            Br = N * (N + 1) / ((N + 2) * (N + 3)) * (w2m ** 2 * (Q("28.223") * N).sqrt() + 3 * A2 * q2) / (1 - 4 * e['m0'])
            M4 = amin(M4, (Br + ((A4f + 96) * qq).sqrt()) ** 2)
        if rad is not None:                    # the same estimate with the radial distribution (linear programs in caps.py)
            s4_ = 24 * N ** 4 / (N * (N + 2) * (N + 4) * (N + 6))
            for (w2_, q2_, U0_, J4_) in rad.get('T4', []):
                Br = N * (N + 1) / ((N + 2) * (N + 3)) * (w2_ ** 2 * (Q("28.223") * N).sqrt() + 3 * A2 * q2_) / U0_
                for eta_, J_ in J4_:
                    M4 = amin(M4, (Br + (J_ * (A4f + eta_ * s4_)).sqrt()) ** 2)
        M4b = amin(M4b, M4)
        if rm > 0:
            e4 = amin(e4, M4 / (rm_ * n))
        A4f = step(4, D.Ke, amin(M4, N * A3), A3)
        w[4] = D.ck[4] * e4
        # means of fourth slices for tensors of order >= 6 ; and of order 5
        best = arb(0)
        N4 = [M4, A3, q4 * q4, A3, M4]
        for k in (6, 8, 10, 12, 14):
            best = amax(best, sum((comb(4, i) * comb(k - 4, i) * N4[i] for i in range(0, min(4, k - 4) + 1)), arb(0)) / comb(k, 4))
        m4 = amin(best, M4, N * A3)
        A4 = step(4, D.Ke, m4, A3)
        A.append(A4)
        A45 = step(4, D.Ke, amin((M4 + 4 * A3) / 5, M4, N * A3), A3)
        A55 = step(5, D.Ko, arb(0), A45)
        A.append(step(5, D.Ko, arb(0), A4))
        e6 = heat(6, A, M4)
        e6 = rad_e(6, e6, step(6, D.Ke, amin(e6 * a, N * A[5]), A[5])); w[6] = D.ck[6] * e6
        M6 = e6 * a
        n1 = (A55.sqrt() + 5 * M4.sqrt()) ** 2; n2 = ((A2 * A4f).sqrt() + 8 * A3.sqrt()) ** 2; n3 = amax(A3 + 18, 6 + 9 * q4) ** 2
        N6 = [M6, n1, n2, n3, n2, n1, M6]
        best = arb(0)
        for k in (8, 10, 12, 14):
            best = amax(best, sum((comb(6, i) * comb(k - 6, i) * N6[i] for i in range(0, min(6, k - 6) + 1)), arb(0)) / comb(k, 6))
        A.append(step(6, D.Ke, amin(best, M6, N * A[5]), A[5]))                 # slices X^6 of tensors of order >= 8 only
        A6f = step(6, D.Ke, amin(M6, N * A[5]), A[5])                          # full evaluation of a tensor of order 6 (mean up to M6)
        A.append(step(7, D.Ko, arb(0), A[6]))
        e8 = heat(8, A, M6); e8 = rad_e(8, e8, step(8, D.Ke, amin(e8 * a, N * A[7]), A[7])); w[8] = D.ck[8] * e8; M8 = e8 * a
        A.append(step(8, D.Ke, amin(M8, N * A[7]), A[7])); A.append(step(9, D.Ko, arb(0), A[8]))
        e10 = heat(10, A, M8); e10 = rad_e(10, e10, step(10, D.Ke, amin(e10 * a, N * A[9]), A[9])); w[10] = D.ck[10] * e10; M10 = e10 * a
        A.append(step(10, D.Ke, amin(M10, N * A[9]), A[9])); A.append(step(11, D.Ko, arb(0), A[10]))
        e12 = heat(12, A, M10); e12 = rad_e(12, e12, N * A[11]); w[12] = D.ck[12] * e12
    tl = {}
    for k in (10, 12, 14):
        T = D.T(k, L); om = D.lr[k]
        c = [hp_ * (d * T + (u - x * d) * om) / u ** 2 for x, u, d in PSI]
        if rm > 0:
            c.append(T / (rm_ * n))
        if rad is not None:
            c += [J_ * (T + eta_ * om) for eta_, J_ in rad['J']]
            if rm > 0 and k in rad.get('S', {}):
                c.append(rad['S'][k] / (rm_ * n))
        tl[k] = amin(*c)
    if data is not None:
        data.update(e=e, L=L, v=v, al=al, b=e['b'], A=A, A4f=A4f, A6f=A6f, M={4: M4, 6: M6, 8: M8, 10: M10}, ebar={k: w[k] / D.ck[k] for k in w}, tl=tl, q4=q4, DW=DW, w=w, m4=m4, rad=rad,
                    m6=amin(best, M6, N * A[5]), N6=N6, N4=N4)
        return None
    base = {k: w[k] for k in (4, 6, 8)}
    opts = [{**base, 10: tl[10]}, {**base, 10: w[10], 12: tl[12]}, {**base, 10: w[10], 12: w[12], 14: tl[14]}]
    best = None
    for ws in opts:
        ks = sorted(ws); last = ks[-1]
        lam = lambda j: Q(Fraction(j * (j + n - 2), n))
        W = sum(ws.values(), arb(0)); G = sum((ws[j] / lam(j) for j in ks), arb(0)); V = sum((ws[j] / lam(j) ** 2 for j in ks), arb(0))
        DD = sum((ws[j] * Q(1 - Fraction(n - 2, j * (j + n - 2))) for j in ks if j < last), arb(0)) + ws[last]
        Z = arb.pi() * (1 + Q(2) / n) * (3 * rp_ * N / (N - 1)).exp()
        Gf, Wf, Zf, rf = up(G), up(W), up(Z), lo(rm_)
        fun = lambda t: rf * t * t + max(t - Gf, 0) ** 2 / (n * Wf)
        a_, b_ = Gf, 200.0
        for _ in range(55):
            mid = (a_ + b_) / 2
            if fun(mid) + Gf * (1 + fun(mid) / mid) ** 2 <= Gf * Zf:
                a_ = mid
            else:
                b_ = mid
        F0 = Q(Fraction(b_ * (1 + 1e-9)))
        bb = rm_ * F0 * F0 + (F0 - G) ** 2 / (N * W)
        assert F0 > G and bb + G * (1 + bb / F0) ** 2 > G * Z
        for e100 in (6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 27, 30, 34, 38, 44):
            eta = Q(Fraction(100, 100 + e100)); Gam = -(1 - eta).log() - eta
            p0 = Q(3) if Gam > eta ** 2 else (2 + eta ** 2 / Gam) * Q("1.00000001")
            B = 1 - p0 / 2 * (rp_ * V / N).sqrt()
            if not B > 0:
                continue
            val = ((G + p0 * V) / N + Gam * DD + (1 - eta) * F0) / B + V * ((p0 / (B * N)) ** 2 + 4 / N)
            if best is None or up(val) < up(best):
                best = val; ib = (dict((k, up(x)) for k, x in ws.items()), float(F0.mid()), e100)
    zm = arb.pi() / (6 * e['b'] ** 2 * al)
    assert zm > Q("0.25")
    if rm > 0:
        score = best + (1 + Q("0.965") * rm_ * best).log() / (2 * rm_)
    else:
        score = Q(Fraction(593, 400)) * best
    if info:
        return score, best, ib, {k: up(x) for k, x in e.items()}
    return score


def run(n, verbose=False, limit=6000):
    t0 = time.time()
    D = Dim(n)
    # maximal v and alpha over all cells: evaluate the entry at the worst corner (r=rmax,h=0) -- both increase with r_+ and decrease with h_-
    e = entry(D, Fraction(0), D.rmax, Fraction(0), Fraction(1))
    D.rows_build(e['v'] * Q("1.0001"), e['al'] * Q("1.0001"))
    st = []
    nr, nh = 10, 5
    for i in range(nr):
        for j in range(nh):
            st.append((D.rmax * i / nr, D.rmax * (i + 1) / nr, Fraction(j, nh), Fraction(j + 1, nh)))
    cells = 0; worst = 0
    while st:
        c = st.pop()
        s = bound(D, *c)
        if s < 1:
            cells += 1; worst = max(worst, up(s)); continue
        rm, rp, hm, hp = c
        if (rp - rm) < Fraction(1, 10 ** 5) or cells + len(st) > limit:
            return n, False, cells, (float(rm), float(rp), float(hm), float(hp), up(s)), time.time() - t0
        if (rp - rm) * 5 > (hp - hm):
            m = (rm + rp) / 2; st += [(rm, m, hm, hp), (m, rp, hm, hp)]
        else:
            m = (hm + hp) / 2; st += [(rm, rp, hm, m), (rm, rp, m, hp)]
    return n, True, cells, worst, time.time() - t0


if __name__ == "__main__":
    a, b = int(sys.argv[1]), int(sys.argv[2])
    st = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    for n in range(a, b + 1, st):
        print("n=%d proved=%s cells=%d worst=%s time=%.0fs" % run(n), flush=True)
