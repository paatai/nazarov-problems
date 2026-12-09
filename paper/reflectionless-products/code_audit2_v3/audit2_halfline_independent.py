#!/usr/bin/env python3
"""Paper audit 2 (version 3), independent checks for Section 10 (self-similar half-line measures).

Evidence only.  Routes independent of code/:
 (1) B(z) from its defining integral (quadrature) vs the Beta form and the two product forms of
     Lemma 10.2(a), at real and complex z in beta < Re z < 1 + beta; residue 1 at z = beta.
 (2) Re B > 0 at 4000 random points of the open strip beta < Re z < 1 + beta/2 (Im z log-uniform),
     on the left edge and the right edge; the right-edge formula of Lemma 10.2(d);
     the large-|Im z| behaviour Re B = O(|y|^{beta-2}), Im B ~ -pi h_beta y^{beta-1}.
 (3) Lemma 10.3: hat G(xi) = B(kappa + i xi) by quadrature; the formula for G_e.
 (4) D(kappa) of Lemma 8.11(c) by the direct series (mpmath, cancellation-free) vs the lattice sum
     (lambda^alpha - 1) sum_m G_e(m Lambda) of Remark 10.5(a).
 (5) The zeros of D: kappa = 1.27094647737 for beta = 0.5, lambda = 2; the offsets kappa - 1 - beta/2
     as lambda -> 1 (item (k)); sign of D at the first grid point of item (m) for lambda = 1.01.
 (6) Optional strengthening (audit suggestion): for fixed kappa_0 in (1+beta/2, 1+beta), D_lambda(kappa_0)
     is negative for lambda near 1 and positive for large lambda; locate lambda with D_lambda(kappa_0) = 0.
 (7) Theorem S mechanism: nu = t^{kappa-1}(1 + a cos(xi_1 log t)) dt on (0, inf):
     V_nu(e^x) = e^{alpha x}[B(kappa) + a Re(B(kappa + i xi_1) e^{i xi_1 x})], by direct quadrature.
"""
import random
import mpmath as mp

mp.mp.dps = 30
OUT = []


def P(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    OUT.append(s)


def k(t, b):
    if t == 0:
        return mp.mpf(0)
    return mp.sign(t) * abs(t) ** (-b)


def hb(b):
    return 2 / mp.pi * mp.gamma(1 - b) * mp.cos(mp.pi * b / 2)


def B_beta(z, b):
    return mp.beta(z, 1 - b) - mp.beta(b - z, 1 - b)


def B_prod2(z, b):
    return -hb(b) * mp.gamma(z) * mp.gamma(b - z) * mp.sin(mp.pi * (z - b / 2))


def B_prod3(z, b):
    return (mp.pi * hb(b) / (z - b) * mp.gamma(z) * mp.gamma(1 + b - z)
            * mp.rgamma(z - b / 2) * mp.rgamma(1 + b / 2 - z))


def B_quad(z, b):
    """Defining integral: substitution u = x^m near 0, quadrature on [1/2, 100], and for u > U = 100
    the expansion u^{-beta} - (u-1)^{-beta} = -sum_{k>=1} (beta)_k/k! u^{-beta-k}, integrated exactly."""
    f = lambda u: u ** (z - 1) * kplus(1, u, b)
    # [0, 1/2]: u^{z-1}[(1-u)^{-beta} + u^{-beta}], integrated termwise from (1-u)^{-beta} = sum (beta)_k/k! u^k
    h = mp.mpf("0.5")
    I0, c = h ** (z - b) / (z - b), mp.mpf(1)
    for kk in range(0, 140):
        if kk > 0:
            c = c * (b + kk - 1) / kk
        I0 += c * h ** (z + kk) / (z + kk)
    # |1-u|^{-beta} at u = 1: substitute u = 1 -+ x^n
    n = int(mp.ceil(1 / (1 - b))) + 1

    def gl(x):
        t = x ** n
        return (1 - t) ** (z - 1) * (t ** (-b) + (1 - t) ** (-b)) * n * x ** (n - 1)

    def gr(x):
        t = x ** n
        return (1 + t) ** (z - 1) * ((1 + t) ** (-b) - t ** (-b)) * n * x ** (n - 1)
    I1 = (mp.quad(gl, [0, mp.mpf("0.5") ** (mp.mpf(1) / n)]) + mp.quad(gr, [0, 1])
          + mp.quad(f, [2, 10, 100]))
    U = mp.mpf(100)
    tail, c = 0, mp.mpf(1)
    for kk in range(1, 40):
        c = c * (b + kk - 1) / kk
        tail -= c * U ** (z - b - kk) / (b + kk - z)
    return I0 + I1 + tail


def Ghat_quad(xi, kap, b, U=20):
    """int G(u) e^{-iu xi} du: quadrature on [-U, U], exact tails from
    G(u) = e^{-al u} + sum_{k>=0} (beta)_k/k! e^{-(al+beta+k)u} (u > 0),
    G(u) = -sum_{k>=1} (beta)_k/k! e^{(k-al)u} (u < 0)."""
    al = kap - b
    f = lambda u: G_stable(u, kap, b) * mp.expj(-u * xi)
    # |u|^{-beta} at u = 0: substitute u = -+ x^n on [-1, 1]
    n = int(mp.ceil(1 / (1 - b))) + 1
    gl = lambda x: f(-x ** n) * n * x ** (n - 1)
    gr = lambda x: f(x ** n) * n * x ** (n - 1)
    pts_l = [mp.mpf(j) for j in range(-U, 0)]
    pts_r = [mp.mpf(j) for j in range(1, U + 1)]
    I = mp.quad(f, pts_l) + mp.quad(gl, [0, 1]) + mp.quad(gr, [0, 1]) + mp.quad(f, pts_r)
    U = mp.mpf(U)
    w = mp.mpc(0, xi)
    tail = mp.exp(-(al + w) * U) / (al + w)
    c = mp.mpf(1)
    for kk in range(0, 40):
        if kk > 0:
            c = c * (b + kk - 1) / kk
        tail += c * mp.exp(-(al + b + kk + w) * U) / (al + b + kk + w)
        if kk > 0:
            tail -= c * mp.exp(-(kk - al - w) * U) / (kk - al - w)
    return I + tail


def G(u, kap, b):
    al = kap - b
    if u == 0:
        return mp.mpf(1)
    with mp.workdps(mp.mp.dps + 15):
        r = mp.exp(-al * u) * (1 + k(mp.expm1(u), b))
    return +r


def G_stable(u, kap, b):
    """G without cancellation: for u < 0, 1 - (1 - e^u)^{-beta} = -expm1(-beta log1p(-e^u))."""
    al = kap - b
    if u == 0:
        return mp.mpf(1)
    if u > 0:
        return mp.exp(-al * u) * (1 + mp.expm1(u) ** (-b))
    v = -u
    lg = mp.log1p(-mp.exp(-v)) if v > 1 else mp.log(-mp.expm1(-v))
    return -mp.exp(al * v) * mp.expm1(-b * lg)


def Ge_stable(u, kap, b):
    return (G_stable(u, kap, b) + G_stable(-u, kap, b)) / 2


def kplus(t, tau, b):
    """k(t - tau) + tau^{-beta}, cancellation-free for tau > 2t."""
    if tau > 2 * t:
        return -tau ** (-b) * mp.expm1(-b * mp.log1p(-t / tau))
    return k(t - tau, b) + tau ** (-b)


def Ge_formula(u, kap, b):
    al = kap - b
    if u == 0:
        return mp.mpf(1)
    au = abs(u)
    with mp.workdps(mp.mp.dps + 15):
        r = mp.cosh(al * u) - mp.sinh((kap - b / 2) * au) / (2 * mp.sinh(au / 2)) ** b
    return +r


def D_direct(lam, kap, b, tol=mp.mpf(10) ** -28):
    lam = mp.mpf(lam)
    tot = (lam - 1) ** (-b) * (1 + lam ** kap)
    j = 1
    while True:
        q = lam ** (-j)
        t = lam ** (-j * kap) * ((1 - q) ** (-b) - (lam - q) ** (-b))
        tot -= t
        if t < tol and j > 3:
            break
        j += 1
    m = 2
    while True:
        Q = lam ** m
        with mp.workdps(mp.mp.dps + 10):
            br = (Q - lam) ** (-b) * (-mp.expm1(-b * mp.log1p((lam - 1) / (Q - lam))))
        t = lam ** (m * kap) * br
        tot -= t
        if t < tol * (1 - lam ** (kap - 1 - b)) and m > 3:
            break
        m += 1
    return tot


def D_lattice(lam, kap, b, tol=mp.mpf(10) ** -28):
    lam = mp.mpf(lam)
    L = mp.log(lam)
    al = kap - b
    s = Ge_stable(0, kap, b)
    m = 1
    while True:
        t = 2 * Ge_stable(m * L, kap, b)
        s += t
        if abs(t) < tol and m > 3:
            break
        m += 1
    return (lam ** al - 1) * s


def V_direct(t, kap, b, a, xi1):
    """V_nu(t) = int [k(t - tau) + tau^{-beta}] tau^{kap-1}(1 + a cos(xi1 log tau)) dtau.
    [t/4, 64t] by quadrature; [0, t/4] and [64t, inf) termwise from the binomial series, exactly."""
    modes = [(mp.mpf(0), mp.mpf(1)), (xi1, a / 2), (-xi1, a / 2)]
    t0, T = t / 4, 64 * t
    dens = lambda tau: tau ** (kap - 1) * (1 + a * mp.cos(xi1 * mp.log(tau)))
    f = lambda tau: kplus(t, tau, b) * dens(tau)
    mid = mp.quad(f, [t0, t / 2, t, 2 * t, 4 * t, 16 * t, T])
    low = high = 0
    for eta, c in modes:
        p = kap - 1 + mp.mpc(0, eta)
        low += c * t0 ** (p + 1 - b) / (p + 1 - b)
        cc = mp.mpf(1)
        for kk in range(0, 80):
            if kk > 0:
                cc = cc * (b + kk - 1) / kk
            low += c * t ** (-b - kk) * cc * t0 ** (p + 1 + kk) / (p + 1 + kk)
        cc = mp.mpf(1)
        for kk in range(1, 60):
            cc = cc * (b + kk - 1) / kk
            e = p - b - kk + 1
            high += c * cc * t ** kk * T ** e / e
    return mp.re(mid + low + high)


def illinois(F, lo, hi, tol):
    flo, fhi = F(lo), F(hi)
    if flo * fhi > 0:
        raise ValueError("no sign change")
    side, xprev = 0, None
    for _ in range(300):
        x = (lo * fhi - hi * flo) / (fhi - flo)
        fx = F(x)
        if fx == 0:
            return x
        if fx * fhi > 0:
            hi, fhi = x, fx
            if side == -1:
                flo /= 2
            side = -1
        else:
            lo, flo = x, fx
            if side == 1:
                fhi /= 2
            side = 1
        if abs(hi - lo) < tol or (xprev is not None and abs(x - xprev) < tol):
            return x
        xprev = x
    return x


def main():
    random.seed(20261209)
    betas = [mp.mpf("0.3"), mp.mpf("0.5"), mp.mpf("0.8"), mp.mpf("0.95")]

    P("## (1) Lemma 10.2(a): defining integral vs Beta form vs product forms; residue at beta")
    for b in betas:
        e1 = e2 = e3 = 0
        for z in [b + mp.mpf("0.1"), (1 + b) / 2 + mp.mpf("0.3"), 1 + b / 2, 1 + b - mp.mpf("0.05"),
                  mp.mpc(b + mp.mpf("0.2"), "0.7"), mp.mpc(1 + b / 2 - mp.mpf("0.1"), "-3"), mp.mpc(1, "11")]:
            q = B_quad(z, b)
            sc = max(abs(q), mp.mpf(1))
            e1 = max(e1, abs(q - B_beta(z, b)) / sc)
            e2 = max(e2, abs(q - B_prod2(z, b)) / sc)
            e3 = max(e3, abs(q - B_prod3(z, b)) / sc)
        res = (mp.mpf("1e-12")) * B_beta(b + mp.mpf("1e-12"), b)
        P(f"beta={b}: max dev quad-Beta={mp.nstr(e1,3)}, quad-prod2={mp.nstr(e2,3)}, quad-prod3={mp.nstr(e3,3)};"
          f" eps*B(beta+eps) at eps=1e-12: {mp.nstr(res,15)}; B(1+beta/2)={mp.nstr(B_beta(1+b/2,b),3)}")

    P("## (2) Re B > 0: random points of the open strip, both edges; right-edge formula; asymptotics")
    for b in betas:
        neg, mn = 0, mp.inf
        for _ in range(4000):
            x = b + (1 + b / 2 - b) * mp.mpf(random.random())
            y = mp.mpf(10) ** (mp.mpf(random.uniform(-8, 6)))
            if random.random() < 0.5:
                y = -y
            v = mp.re(B_prod3(mp.mpc(x, y), b))
            if v <= 0:
                neg += 1
            sc = 1 if abs(y) < 1 else abs(y) ** (b - 2)
            mn = min(mn, v / sc)
        negL = sum(1 for i in range(200) if mp.re(B_prod3(mp.mpc(b, mp.mpf(10) ** (-6 + mp.mpf(i) / 18)), b)) <= 0)
        negR = sum(1 for i in range(200) if mp.re(B_prod3(mp.mpc(1 + b / 2, mp.mpf(10) ** (-6 + mp.mpf(i) / 18)), b)) <= 0)
        er = 0
        for xi in [mp.mpf("0.01"), mp.mpf("0.5"), mp.mpf(3), mp.mpf(40)]:
            z = mp.mpc(1 + b / 2, xi)
            fr = (hb(b) * (1 - b) * xi * mp.sinh(mp.pi * xi) * abs(mp.gamma(z)) ** 2
                  / abs((1 - b / 2 + 1j * xi) * (b / 2 - 1j * xi)) ** 2)
            er = max(er, abs(mp.re(B_beta(z, b)) - fr) / abs(fr))
        asy = []
        for x in [b + mp.mpf("0.01"), 1 + b / 2, 1 + b - mp.mpf("0.01")]:
            y = mp.mpf(10) ** 5
            z = B_prod3(mp.mpc(x, y), b)
            asy.append((mp.nstr(mp.re(z) / y ** (b - 2), 5), mp.nstr(mp.im(z) / (-mp.pi * hb(b) * y ** (b - 1)), 8)))
        P(f"beta={b}: interior #Re<=0: {neg}/4000 (min normalised {mp.nstr(mn,4)}); left edge #<=0: {negL}/200; right edge #<=0: {negR}/200;"
          f" right-edge formula rel err {mp.nstr(er,3)}; at y=1e5, x=beta+.01,1+beta/2,1+beta-.01: (Re B/y^(b-2), Im B/(-pi h y^(b-1))) = {asy}")

    P("## (3) Lemma 10.3: hat G = B(kappa+i xi) by quadrature; formula for G_e")
    for b in [mp.mpf("0.3"), mp.mpf("0.8")]:
        for kap in [b + mp.mpf("0.2"), 1 + b / 2, 1 + b - mp.mpf("0.1")]:
            e = 0
            for xi in [mp.mpf(0), mp.mpf("0.7"), mp.mpf(4)]:
                q = Ghat_quad(xi, kap, b)
                e = max(e, abs(q - B_beta(mp.mpc(kap, xi), b)))
            eg = max(abs(Ge_stable(u, kap, b) - Ge_formula(u, kap, b))
                     for u in [mp.mpf("1e-9"), mp.mpf("0.01"), mp.mpf("0.4"), mp.mpf(3), mp.mpf(25)])
            P(f"beta={b} kappa={mp.nstr(kap,4)}: max |hatG - B| over 3 xi = {mp.nstr(e,3)}; max |G_e formula - (G(u)+G(-u))/2| = {mp.nstr(eg,3)}")

    P("## (4) D: direct series vs lattice sum (lambda^alpha-1) sum_m G_e(m Lambda)")
    for b in [mp.mpf("0.3"), mp.mpf("0.5"), mp.mpf("0.8")]:
        e = 0
        for lam in ["1.25", "2", "5", "30"]:
            for kap in [b + mp.mpf("0.05"), 1 + b / 2, 1 + 3 * b / 4, 1 + b - mp.mpf("0.02")]:
                d1, d2 = D_direct(lam, kap, b), D_lattice(lam, kap, b)
                e = max(e, abs(d1 - d2) / max(1, abs(d1)))
        P(f"beta={b}: max rel dev direct vs lattice over 16 points: {mp.nstr(e,3)}; D(beta) at lambda=2: {mp.nstr(D_direct('2', b, b),20)}")

    P("## (5) zeros of D")
    b = mp.mpf("0.5")
    z = illinois(lambda kk: D_direct("2", kk, b), mp.mpf("1.26"), mp.mpf("1.3"), mp.mpf(10) ** -25)
    P(f"beta=0.5 lambda=2: zero of D = {mp.nstr(z,20)} (paper 1.27094647737)")
    for b in [mp.mpf("0.3"), mp.mpf("0.5"), mp.mpf("0.8")]:
        offs = []
        for lam in ["1.1", "1.05", "1.02", "1.01"]:
            F = lambda kk, lam=lam: D_lattice(lam, kk, b, tol=mp.mpf(10) ** -25)
            lo = 1 + b / 2 + mp.mpf("1e-9")
            if F(lo) <= 0:
                offs.append((lam, "D<=0 at 1+b/2+1e-9"))
                continue
            zz = illinois(F, lo, 1 + b / 2 + mp.mpf("0.05"), mp.mpf(10) ** -20)
            offs.append((lam, mp.nstr(zz - 1 - b / 2, 4)))
        dm = D_lattice("1.01", 1 + b / 2 + mp.mpf("1e-4"), b)
        P(f"beta={b}: smallest zero minus (1+beta/2): {offs}; D at 1+beta/2+1e-4 for lambda=1.01: {mp.nstr(dm,5)}")

    P("## (6) [audit suggestion] for fixed kappa_0 in (1+beta/2,1+beta), sign of D_lambda(kappa_0) in lambda")
    lams = ["1.01", "1.1", "2", "10", "100", "10000", "1000000", "1e9", "1e12"]
    for b, kap0 in [(mp.mpf("0.5"), mp.mpf("1.3")), (mp.mpf("0.5"), mp.mpf("1.4")),
                    (mp.mpf("0.3"), mp.mpf("1.2")), (mp.mpf("0.3"), mp.mpf("1.25"))]:
        signs = []
        for lam in lams:
            signs.append((lam, mp.nstr(D_direct(lam, kap0, b, tol=mp.mpf(10) ** -20), 4)))
        F = lambda ll: D_direct(mp.exp(ll), kap0, b, tol=mp.mpf(10) ** -20)
        grid = [mp.log(mp.mpf(x)) for x in lams]
        vals = [F(g) for g in grid]
        root = None
        for i in range(len(grid) - 1):
            if vals[i] < 0 < vals[i + 1]:
                root = mp.exp(illinois(F, grid[i], grid[i + 1], mp.mpf(10) ** -14))
                break
        chk = ""
        if root is not None:
            zz = illinois(lambda kk: D_direct(root, kk, b, tol=mp.mpf(10) ** -20), 1 + b / 2 + mp.mpf("1e-6"), 1 + b - mp.mpf("1e-4"), mp.mpf(10) ** -14)
            chk = f"; zero of D_lambda* on (1+b/2,1+b) from bisection: {mp.nstr(zz,12)}"
        P(f"beta={b} kappa0={kap0}: D_lambda(kappa0) = {signs}; lambda* = {mp.nstr(root,12) if root is not None else None}{chk}")

    P("## (7) Theorem S mechanism: V of t^{kappa-1}(1 + a cos(xi_1 log t)) dt")
    with mp.workdps(20):
        for b, kap, lam, a in [(mp.mpf("0.5"), mp.mpf("0.9"), mp.mpf(2), mp.mpf("0.6")),
                               (mp.mpf("0.5"), mp.mpf("1.25"), mp.mpf(3), mp.mpf("0.6")),
                               (mp.mpf("0.3"), mp.mpf("1.2"), mp.mpf(5), mp.mpf("0.9"))]:
            al = kap - b
            xi1 = 2 * mp.pi / mp.log(lam)
            e = 0
            for t in [mp.mpf("0.7"), mp.mpf(1), mp.mpf("1.9")]:
                q = V_direct(t, kap, b, a, xi1)
                x = mp.log(t)
                pred = mp.exp(al * x) * (B_beta(kap, b) + a * mp.re(B_beta(mp.mpc(kap, xi1), b) * mp.expj(xi1 * x)))
                e = max(e, abs(q - pred))
            P(f"beta={b} kappa={kap} lambda={lam} a={a}: max |V_quad - V_pred| at 3 points = {mp.nstr(e,3)}; "
              f"a_0 = B(kappa)/Lambda = {mp.nstr(B_beta(kap,b)/mp.log(lam),6)}, Re B(kappa+i xi_1) = {mp.nstr(mp.re(B_beta(mp.mpc(kap,xi1),b)),6)}")

    with open(__file__.replace(".py", "_output.txt"), "w") as fh:
        fh.write("\n".join(OUT) + "\n")


if __name__ == "__main__":
    main()
