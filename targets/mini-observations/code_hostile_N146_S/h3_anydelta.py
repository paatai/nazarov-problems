"""Hostile audit of Theorem S (N146): the endpoint example at arbitrary fixed delta (evidence only).

mu_m = m*delta_0 + lambda_[m^2,1] - m*(image of lambda_[1,m^-2] under w -> 1/w);  u_m = U^mu_m + C_m.
Independent parametrisation by d = A - alpha in (0, A), A = log((1+m)/(1-m)):
    x(d) = (1-a) sinh(A - d/2) sinh(d/2),   u(d) = A - d - m log( sinh(A - d/2) / sinh(d/2) ),   a = m^2.
(cosh A - cosh alpha = 2x/(1-a) and the closed form u = alpha - m log(S/Delta) of constructor B, Thm 3, step (3).)
Checks:
 (Q) closed form vs direct quadrature of U^mu + C (C fixed by u = 0 at an interior point of [a,1]);
 (S) sublevel lengths x_t by bisection in log d; ratios
       r1 = |F| / (|E|^c (log(1/|E|))^{-2(1-c)}),  r2 = same with log(e/|E|),  limit claimed (2 delta/e)^{2(1-c)};
 (L2) Lemma 1.2 on K = E = [0, x_delta], I = [0, l], l = kappa1 k^c Lam^{-2(1-c)}: u(l) <= -c delta, and slack x_{c delta}/l;
 (L1) Lemma 1.1 on the same K with I = [0, l], R in {2l, 10l, 1/Lam^2, 1/4}: sup_I u = u(l) <= M - (M+delta) theta;
 (T)  Theorem S slack |F| / (kappa2 phi(|E|)) with delta_0 = delta;
 (C)  monotonicity/continuity of m -> |E_m| on a grid (needed to hit every small value of |E|).
"""
import mpmath as mp

mp.mp.dps = 60


def A_of(m):
    return mp.log((1 + m) / (1 - m))


def x_of_d(d, m):
    a = m * m
    A = A_of(m)
    return (1 - a) * mp.sinh(A - d / 2) * mp.sinh(d / 2)


def u_of_d(d, m):
    A = A_of(m)
    return A - d - m * (mp.log(mp.sinh(A - d / 2)) - mp.log(mp.sinh(d / 2)))


def d_of_x(x, m):
    """invert x(d) (increasing on (0, A)) by bisection in log d"""
    A = A_of(m)
    lo, hi = mp.mpf(-10**7), mp.log(A)
    for _ in range(400):
        mid = (lo + hi) / 2
        if x_of_d(mp.e ** mid, m) < x:
            lo = mid
        else:
            hi = mid
    return mp.e ** ((lo + hi) / 2)


def u_of_x(x, m):
    a = m * m
    if x >= a:
        return mp.mpf(0)
    if x <= 0:
        return -mp.inf
    return u_of_d(d_of_x(x, m), m)


def x_level(t, m):
    """unique x in (0, m^2) with u(x) = -t; returns log x"""
    A = A_of(m)
    lo, hi = mp.mpf(-10**7), mp.log(A) - mp.mpf(10) ** -40
    for _ in range(500):
        mid = (lo + hi) / 2
        if u_of_d(mp.e ** mid, m) < -t:
            lo = mid
        else:
            hi = mid
    d = mp.e ** ((lo + hi) / 2)
    return mp.log(x_of_d(d, m))


def quad_check(m):
    a = m * m
    # density sqrt(t-a)/(pi t sqrt(1-t)) dt with t = a + (1-a) sin^2(th) equals 2(1-a) sin^2(th) / (pi t) dth
    tt = lambda th: a + (1 - a) * mp.sin(th) ** 2
    w = lambda th: 2 * (1 - a) * mp.sin(th) ** 2 / (mp.pi * tt(th))
    mass = mp.quad(w, [0, mp.pi / 2])

    def Umu(z):
        f = lambda th: mp.log(abs(z - tt(th))) * w(th)
        pts = [0, mp.pi / 2]
        if mp.im(z) == 0 and a < mp.re(z) < 1:
            pts = [0, mp.asin(mp.sqrt((mp.re(z) - a) / (1 - a))), mp.pi / 2]
        return m * mp.log(abs(z)) + mp.quad(f, pts)

    C = -Umu(mp.mpf(a + (1 - a) * mp.mpf('0.37')))
    out = [f"m={float(m)}: mass of continuous part = {mp.nstr(mass, 15)} (expect {float(1 - m)})"]
    for xr in [mp.mpf('0.05') * a, mp.mpf('0.5') * a, mp.mpf('0.93') * a]:
        out.append(f"   x={mp.nstr(xr, 6)}: quad u = {mp.nstr(Umu(xr) + C, 15)}, closed form u = {mp.nstr(u_of_x(xr, m), 15)}")
    for xr in [a + (1 - a) * mp.mpf('0.01'), mp.mpf('0.6'), mp.mpf('0.999')]:
        out.append(f"   x={mp.nstr(xr, 6)} in [a,1]: quad u = {mp.nstr(Umu(xr) + C, 12)} (expect 0)")
    return out


def phi(logt, c):
    return mp.e ** (c * logt) * (-logt) ** (-2 * (1 - c))


if __name__ == "__main__":
    for m in [mp.mpf('0.3'), mp.mpf('0.05')]:
        for line in quad_check(m):
            print(line)
    print()
    print("(S),(T): ratios along the family; lim r1 = lim r2 claimed = (2 delta/e)^(2(1-c))")
    print(" delta   c     m        log|E|        r1=|F|/phi(|E|)   r2(log e/|E|)   (2d/e)^(2(1-c))   |F|/(kappa2 phi)")
    for delta in [mp.mpf('0.25'), mp.mpf(1), mp.mpf(4)]:
        for c in [mp.mpf('0.1'), mp.mpf('0.5'), mp.mpf('0.9')]:
            kap2 = mp.mpf(4) ** (-c) * mp.e ** (-2 / delta) / 32
            for m in [mp.mpf('0.1'), mp.mpf('0.01'), mp.mpf('0.001'), mp.mpf('0.0001')]:
                lE = x_level(delta, m)
                lF = x_level(c * delta, m)
                if lE > -2:
                    continue
                r1 = mp.e ** (lF) / phi(lE, c)
                r2 = mp.e ** (lF - c * lE) * (1 - lE) ** (2 * (1 - c))
                lim = (2 * delta / mp.e) ** (2 * (1 - c))
                print(f" {float(delta):<6} {float(c):<5} {float(m):<8} {mp.nstr(lE, 8):>14}   {mp.nstr(r1, 6):>10}      {mp.nstr(r2, 6):>10}      {mp.nstr(lim, 6):>8}        {mp.nstr(r1 / kap2, 6)}")
    print()
    print("(L2),(L1): Lemma 1.2 and Lemma 1.1 on K = E = [0, x_delta] (u_m increasing on [0,m^2])")
    worst_L1 = -mp.inf
    nL1 = 0
    for delta in [mp.mpf('0.25'), mp.mpf(1), mp.mpf(4)]:
        for c in [mp.mpf('0.1'), mp.mpf('0.5'), mp.mpf('0.9')]:
            kap1 = mp.mpf(4) ** (-c) * mp.e ** (-2 / delta) / 2
            for m in [mp.mpf('0.2'), mp.mpf('0.05'), mp.mpf('0.01'), mp.mpf('0.002')]:
                lk = x_level(delta, m)
                if lk > -2:
                    continue
                k = mp.e ** lk
                Lam = -lk
                l = kap1 * k ** c * Lam ** (-2 * (1 - c))
                ul = u_of_x(l, m)
                slack = mp.e ** (x_level(c * delta, m)) / l
                print(f" delta={float(delta):<5} c={float(c):<4} m={float(m):<6}: Lemma1.2 u(l)+c*delta = {mp.nstr(ul + c * delta, 6):>12} (<=0 required);  x_(c delta)/l = {mp.nstr(slack, 6)}")
                for lf in [mp.mpf(1), mp.mpf(3), mp.mpf(30), mp.mpf(1000)]:
                    ll = l * lf
                    if ll < k:
                        continue
                    for R in [2 * ll, 10 * ll, Lam ** -2, mp.mpf('0.25'), mp.mpf(1)]:
                        if R < 2 * ll:
                            continue
                        M = 2 * mp.sqrt(R)
                        theta = mp.log((R - ll) / ll) / mp.log(4 * (R - ll) / k)
                        diff = u_of_x(ll, m) - (M - (M + delta) * theta)
                        worst_L1 = max(worst_L1, diff)
                        nL1 += 1
    print(f" Lemma 1.1: {nL1} (I,R) pairs on the extremal family; max of sup_I u - [M-(M+delta)theta] = {mp.nstr(worst_L1, 6)} (<= 0 required)")
    print()
    print("(C): m -> |E_m| at delta = 1 and delta = 4 (should be increasing, continuous, -> 0)")
    for delta in [mp.mpf(1), mp.mpf(4)]:
        prev = None
        mono = True
        ms = [mp.mpf(j) / 400 for j in range(1, 201)]
        for m in ms:
            v = x_level(delta, m)
            if prev is not None and v <= prev:
                mono = False
            prev = v
        print(f" delta={float(delta)}: log|E_m| increasing on m in [1/400, 1/2] grid: {mono}; log|E_(1/400)| = {mp.nstr(x_level(delta, ms[0]), 8)}, log|E_(1/2)| = {mp.nstr(prev, 8)}")
