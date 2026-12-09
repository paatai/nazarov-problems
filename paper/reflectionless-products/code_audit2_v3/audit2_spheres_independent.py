#!/usr/bin/env python3
"""Paper audit 2 (version 3), independent checks for Section 9 (concentric spheres).

Independent of the scripts in code/: for d = 3 the field of the unit sphere is
computed from the elementary closed form
    g(u) = int |u e_1 - y|^{1-s} dsigma(y) = 2 pi [(1+u)^a - |1-u|^a] / (a u),  a = 3 - s,
    phi(u) = g'(u) / (1 - s),
and for d = 2 by direct quadrature in the variable v = 1 - y_1.  Evidence only.

Checks:
 (1) closed form vs quadrature (d = 3); phi(1) = g(1)/2; the bounds of Lemma 9.1(c),(d).
 (2) Kelvin positivity rho^s phi(rho) + phi(1/rho) > 0 and its integral formula (Lemma 9.2).
 (3) Mellin closed form of Lemma 9.7 vs quadrature, real and complex kappa (d = 3).
 (4) Lemma 9.8 (phase): Re M(1 + i xi) > 0, arg in (-pi/2, 0), on a log grid, d in {2,3,4,5,10}.
 (5) kappa*(lambda) by direct summation (d = 3, s = 2.5), compared with item (l).
 (6) Lemma 9.9 at kappa = 1: Sigma_lambda(1) = (2/Lambda) sum_{n>=1} Re M(1 + i xi_n).
 (7) Theorem P: kappa* -> 1 as lambda -> 1, kappa* -> 1 + beta as lambda -> infinity;
     Riemann sums Lambda Sigma_lambda(kappa_1) -> M(kappa_1).
 (8) d = 2, s = 1.5: kappa*(2) by direct angular quadrature, compared with item (l).
"""
import mpmath as mp

mp.mp.dps = 30
OUT = []


def P(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    OUT.append(s)


def omega(n):
    """H^n(S^n) = 2 pi^{(n+1)/2} / Gamma((n+1)/2); omega(0) = 2."""
    return 2 * mp.pi ** (mp.mpf(n + 1) / 2) / mp.gamma(mp.mpf(n + 1) / 2)


# ---------------- d = 3 closed form ----------------
def g3(u, s):
    a = 3 - s
    if u == 0:
        return 4 * mp.pi
    return 2 * mp.pi / (a * u) * ((1 + u) ** a - abs(1 - u) ** a)


def phi3(u, s):
    u = mp.mpf(u)
    a = 3 - s
    if u == 0:
        return mp.mpf(0)
    if u == 1:
        return g3(1, s) / 2
    # phi(u) = phi'(0) u (1 + O(u^2)) and phi(u) = omega_2 u^{-s} (1 + O(u^{-2}))
    if u < mp.mpf("1e-16"):
        return -4 * mp.pi * (s - 2) / 3 * u
    if u > mp.mpf("1e16"):
        return 4 * mp.pi * u ** (-s)
    extra = int(2 * abs(mp.log10(u))) + 10
    with mp.workdps(mp.mp.dps + extra):
        sg = 1 if u < 1 else -1
        gp = 2 * mp.pi / a * (a * ((1 + u) ** (a - 1) + sg * abs(1 - u) ** (a - 1)) / u
                              - ((1 + u) ** a - abs(1 - u) ** a) / u ** 2)
        r = gp / (1 - s)
    return +r


def phi3_near1(t, sg, s):
    """phi3 at u = 1 - sg*t (sg = +1: u < 1, sg = -1: u > 1), with t = |1 - u| given exactly."""
    a = 3 - s
    u = 1 - sg * t
    gp = 2 * mp.pi / a * (a * ((1 + u) ** (a - 1) + sg * t ** (a - 1)) / u - ((1 + u) ** a - t ** a) / u ** 2)
    return gp / (1 - s)


# ---------------- generic d by quadrature (v = 1 - y_1) ----------------
def phi_quad(u, d, s):
    u = mp.mpf(u)
    w = omega(d - 2)
    e = mp.mpf(d - 3) / 2
    if u == 1:
        # integrand ~ v^{-p} at 0 with p = (s-d+2)/2; substitute v = x^m, m = 1/(1-p)
        p = (s - d + 2) / 2
        m = 1 / (1 - p)
        f = lambda x: (2 * x ** m) ** ((1 - s) / 2) * (x ** m * (2 - x ** m)) ** e * m * x ** (m - 1)
        g = lambda v: (2 * v) ** ((1 - s) / 2) * (v * (2 - v)) ** e
        return w / 2 * (mp.quad(f, [0, 1]) + mp.quad(g, [1, 2]))
    # for small u the quadrature cancels down to phi(u) ~ phi'(0) u: use phi'(0) u (rel. error O(u^2))
    # below 1e-8 and extra working precision above
    if u < mp.mpf("1e-8"):
        return -(s - d + 1) * omega(d - 1) / d * u
    extra = int(2 * max(0, -mp.log10(u))) + 5
    with mp.workdps(mp.mp.dps + extra):
        dl = (u - 1) ** 2
        f = lambda v: (u - 1 + v) * ((u - 1) ** 2 + 2 * u * v) ** (-(s + 1) / 2) * (v * (2 - v)) ** e
        pts = sorted(set([mp.mpf(0)] + [x for x in [dl / 10, dl, 10 * dl, 100 * dl, mp.mpf(1)] if 0 < x < 2] + [mp.mpf(2)]))
        r = w * mp.quad(f, pts)
    return +r


def kelvin_integral(rho, d, s):
    """(1 + 1/rho) int (1 - y_1) |rho^{-1} e_1 - y|^{-s-1} dsigma, via v = 1 - y_1."""
    r = 1 / mp.mpf(rho)
    w = omega(d - 2)
    e = mp.mpf(d - 3) / 2
    dl = (1 - r) ** 2
    f = lambda v: v * ((1 - r) ** 2 + 2 * r * v) ** (-(s + 1) / 2) * (v * (2 - v)) ** e
    pts = sorted(set([mp.mpf(0)] + [x for x in [dl, 10 * dl, mp.mpf(1)] if 0 < x < 2] + [mp.mpf(2)]))
    return (1 + r) * w * mp.quad(f, pts)


def M_closed(kap, d, s):
    beta = s - d + 1
    return (mp.pi ** (mp.mpf(d) / 2) * mp.gamma(1 - beta / 2) / mp.gamma((s + 1) / 2)
            * mp.gamma((d - 1 + kap) / 2) * mp.gamma((beta + 1 - kap) / 2)
            * mp.rgamma((1 - kap) / 2) * mp.rgamma((d + 1 - beta + kap) / 2))


def Sigma(lam, kap, phi, beta, d, tol=mp.mpf(10) ** -26):
    lam = mp.mpf(lam)
    L = mp.log(lam)
    tot = phi(1)
    # j >= 1: terms ~ lam^{j(kap-beta-1)}; j <= -1: terms ~ lam^{-|j|(d-1+kap)}
    j = 1
    while True:
        t = lam ** (j * (kap - beta)) * phi(lam ** (-j))
        tot += t
        if abs(t) < tol * (1 - lam ** (kap - beta - 1)) and j > 5:
            break
        j += 1
    j = 1
    while True:
        t = lam ** (-j * (kap - beta)) * phi(lam ** j)
        tot += t
        if abs(t) < tol * (1 - lam ** (-(d - 1 + kap))) and j > 5:
            break
        j += 1
    return tot


def illinois(F, lo, hi, tol):
    flo, fhi = F(lo), F(hi)
    if flo * fhi > 0:
        raise ValueError(f"no sign change on [{lo},{hi}]: {flo}, {fhi}")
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
    # (1) closed form vs quadrature, d = 3
    P("## (1) d=3 closed form of phi vs quadrature; bounds of Lemma 9.1")
    for s in [mp.mpf("2.3"), mp.mpf("2.5"), mp.mpf("2.9")]:
        beta = s - 2
        err = 0
        for u in ["0.01", "0.3", "0.9", "0.999", "1", "1.001", "1.2", "3", "40"]:
            u = mp.mpf(u)
            a, b = phi3(u, s), phi_quad(u, 3, s)
            err = max(err, abs(a - b) / abs(b))
        c0 = beta * omega(2) * mp.mpf(2) ** (-1 - s) / 3
        okd = all(phi3(mp.mpf(i) / 100, s) <= -c0 * mp.mpf(i) / 100 for i in range(1, 100))
        okpos = all(phi3(1 + mp.mpf(i) / 10, s) > 0 for i in range(1, 400))
        okb1 = all(abs(phi3(mp.mpf(i) / 100, s)) <= s * omega(2) * (mp.mpf(i) / 100) * (1 - mp.mpf(i) / 100) ** (-s - 1) for i in range(1, 100))
        okb2 = all(abs(phi3(u, s)) <= omega(2) * abs(u - 1) ** (-s) for u in [mp.mpf(i) / 37 for i in range(1, 400) if i != 37])
        slope = phi3(mp.mpf("1e-8"), s) / mp.mpf("1e-8")
        P(f"s={s}: max rel err closed vs quad = {mp.nstr(err,3)}; phi(1)={mp.nstr(phi3(1,s),15)} = g(1)/2 = {mp.nstr(g3(1,s)/2,15)};"
          f" phi(u)<=-c0 u on (0,1): {okd}; phi>0 on (1,41): {okpos}; bound s*om*u(1-u)^(-s-1): {okb1}; bound om|u-1|^-s: {okb2};"
          f" phi'(0)={mp.nstr(slope,12)} vs -beta*om/d={mp.nstr(-beta*omega(2)/3,12)}")

    # (2) Kelvin
    P("## (2) Lemma 9.2: rho^s phi(rho) + phi(1/rho) = (1+1/rho) int (1-y1)|e1/rho - y|^{-s-1} > 0")
    for (d, s) in [(3, mp.mpf("2.5")), (3, mp.mpf("2.9")), (2, mp.mpf("1.5")), (4, mp.mpf("3.5"))]:
        ph = (lambda u, s=s: phi3(u, s)) if d == 3 else (lambda u, d=d, s=s: phi_quad(u, d, s))
        err, mn = 0, mp.inf
        for rho in ["1.0001", "1.01", "1.3", "2", "5", "50", "1000"]:
            rho = mp.mpf(rho)
            lhs = rho ** s * ph(rho) + ph(1 / rho)
            rhs = kelvin_integral(rho, d, s)
            err = max(err, abs(lhs - rhs) / abs(rhs))
            mn = min(mn, lhs)
        P(f"d={d} s={s}: max rel err identity = {mp.nstr(err,3)}; min of lhs on sample = {mp.nstr(mn,10)} (>0: {mn > 0})")

    # (3) Mellin closed form vs quadrature, d = 3
    P("## (3) Lemma 9.7: Mellin closed form vs quadrature (d=3, phi closed form)")
    for s in [mp.mpf("2.3"), mp.mpf("2.5"), mp.mpf("2.9")]:
        beta = s - 2
        err = 0
        for kap in [mp.mpf("-1.5"), mp.mpf("-0.3"), mp.mpf("0.5"), mp.mpf(1), beta + mp.mpf("0.9"),
                    mp.mpc("0.7", "1.3"), mp.mpc("1", "2.5"), mp.mpc("-1", "-0.8")]:
            f = lambda u: u ** (beta - kap - 1) * phi3(u, s)
            # integrand ~ u^{beta-kappa} at 0: substitute u = x^m on [0, 1/2]
            m = int(mp.ceil(1 / (1 + beta - mp.re(kap)))) + 1
            g = lambda x: f(x ** m) * m * x ** (m - 1)
            # integrand ~ |1-u|^{2-s} at u = 1: integrate in t = |1-u| = x^10, with |1-u| passed exactly
            hl = lambda x: (1 - x ** 10) ** (beta - kap - 1) * phi3_near1(x ** 10, 1, s) * 10 * x ** 9
            hr = lambda x: (1 + x ** 10) ** (beta - kap - 1) * phi3_near1(x ** 10, -1, s) * 10 * x ** 9
            num = (mp.quad(g, [0, mp.mpf("0.5") ** (mp.mpf(1) / m)])
                   + mp.quad(hl, [0, mp.mpf("0.5") ** mp.mpf("0.1")]) + mp.quad(hr, [0, 1])
                   + mp.quad(f, [2, 10, mp.inf]))
            cl = M_closed(kap, 3, s)
            e = abs(num - cl) / max(abs(cl), mp.mpf(1)) if kap != 1 else abs(num - cl)
            err = max(err, e)
        P(f"s={s}: max (rel) deviation quad vs closed form over 8 points: {mp.nstr(err,3)}; M(1) = {mp.nstr(M_closed(mp.mpf(1),3,s),5)};"
          f" sign M on (1-d,1+beta): +{mp.nstr(M_closed(mp.mpf('0.5'),3,s),5)} at 0.5, {mp.nstr(M_closed(1+beta/2,3,s),5)} at 1+beta/2")

    # (4) phase grid
    P("## (4) Lemma 9.8 (phase): arg M(1+i xi) in (-pi/2, 0) on xi in 10^[-3,4] (141 pts)")
    for d in [2, 3, 4, 5, 10]:
        for beta in [mp.mpf("0.01"), mp.mpf("0.3"), mp.mpf("0.7"), mp.mpf("0.99")]:
            s = d - 1 + beta
            ok, amin, amax = True, mp.inf, -mp.inf
            for i in range(141):
                xi = mp.mpf(10) ** (-3 + mp.mpf(i) / 20)
                z = M_closed(mp.mpc(1, xi), d, s)
                a = mp.arg(z)
                amin, amax = min(amin, a), max(amax, a)
                if not (-mp.pi / 2 < a < 0 and mp.re(z) > 0):
                    ok = False
            P(f"d={d} beta={beta}: all in (-pi/2,0): {ok}; arg range [{mp.nstr(amin,6)}, {mp.nstr(amax,6)}]")

    # (5) kappa* for (3, 2.5)
    P("## (5) kappa*(lambda), d=3, s=2.5, direct summation with the elementary closed form (item (l))")
    s = mp.mpf("2.5"); beta = s - 2
    ph = lambda u: phi3(u, s)
    # values printed by code/check_spheres_exponents_output.txt (hypergeometric route); paper rounds to 6 digits
    paper = {"1.1": "1.01781661062974", "1.5": "1.12876074709903", "2": "1.22376347013058",
             "4": "1.34766861477333", "10": "1.40799141297081", "100": "1.4540423952676"}
    ks = {}
    for lam in ["1.1", "1.5", "2", "4", "10", "100"]:
        F = lambda k, lam=lam: Sigma(mp.mpf(lam), k, ph, beta, 3)
        ksr = illinois(F, mp.mpf("1.0001"), 1 + beta - mp.mpf("0.02"), mp.mpf(10) ** -22)
        ks[lam] = ksr
        P(f"lambda={lam}: kappa*={mp.nstr(ksr,15)} (paper {paper[lam]}); Sigma(kappa_H)={mp.nstr(F((s+2-6)/2),8)} >0;"
          f" Sigma(1)={mp.nstr(F(mp.mpf(1)),10)} >0; |Sigma(kappa*)|={mp.nstr(abs(F(ksr)),3)}")

    # (6) Fejer identity at kappa = 1, d = 3, s = 2.5
    P("## (6) Lemma 9.9 at kappa=1: Sigma_lambda(1) vs (2/Lambda) sum_{n>=1} Re M(1+i xi_n), Euler-Maclaurin tail")
    for lam in ["1.5", "2", "10"]:
        lamm = mp.mpf(lam); L = mp.log(lamm)
        direct = Sigma(lamm, mp.mpf(1), ph, beta, 3)
        f = lambda x: mp.re(M_closed(mp.mpc(1, 2 * mp.pi * x / L), 3, s))
        N = 200
        part = mp.fsum(f(n) for n in range(1, N + 1))
        # Euler-Maclaurin tail sum_{n>N} f(n) = int_N^inf f - f(N)/2 - f'(N)/12 + f'''(N)/720 ...
        tail = mp.quad(f, [N, 2 * N, 10 * N, 100 * N, mp.inf]) - f(N) / 2 - mp.diff(f, N) / 12 + mp.diff(f, N, 3) / 720
        four = 2 / L * (part + tail)
        allpos = all(f(n) > 0 for n in range(1, N + 1))
        P(f"lambda={lam}: direct={mp.nstr(direct,15)}; Fourier={mp.nstr(four,15)}; diff={mp.nstr(direct-four,3)}; first {N} terms positive: {allpos}")

    # (7) limits
    P("## (7) Theorem P: limits of kappa*, Riemann sums")
    tl = mp.mpf(10) ** -14
    for lam, lo, hi in [("1.02", "1.000001", "1.2"), ("1.005", "1.000001", "1.2"),
                        ("1000", "1.3", "1.499"), ("1000000", "1.3", "1.499")]:
        F = lambda k, lam=lam: Sigma(mp.mpf(lam), k, ph, beta, 3, tol=tl)
        ksr = illinois(F, mp.mpf(lo), mp.mpf(hi), mp.mpf(10) ** -12)
        P(f"lambda={lam}: kappa*={mp.nstr(ksr,12)}; kappa*-1={mp.nstr(ksr-1,4)}; 1+beta-kappa*={mp.nstr(1+beta-ksr,4)}")
    k1 = mp.mpf("1.1")
    for lam in ["2", "1.1", "1.01", "1.001"]:
        lamm = mp.mpf(lam)
        P(f"Riemann: lambda={lam}: Lambda*Sigma(1.1)={mp.nstr(mp.log(lamm)*Sigma(lamm,k1,ph,beta,3,tol=tl),10)} vs M(1.1)={mp.nstr(M_closed(k1,3,s),10)}")

    # (8) d = 2, s = 1.5, lambda = 2 by angular quadrature (different route from item (l))
    P("## (8) d=2, s=1.5, lambda=2: kappa* by direct quadrature of phi")
    with mp.workdps(20):
        s2 = mp.mpf("1.5"); b2 = s2 - 1
        cache = {}

        def ph2(u):
            key = mp.nstr(u, 18)
            if key not in cache:
                cache[key] = phi_quad(u, 2, s2)
            return cache[key]
        F = lambda k: Sigma(mp.mpf(2), k, ph2, b2, 2, tol=mp.mpf(10) ** -17)
        ksr = illinois(F, mp.mpf("1.1"), mp.mpf("1.15"), mp.mpf(10) ** -15)
        P(f"d=2 s=1.5 lambda=2: kappa*={mp.nstr(ksr,14)} (constructor 1.12883239851778, item (l) scripts)")

    with open(__file__.replace(".py", "_output.txt"), "w") as fh:
        fh.write("\n".join(OUT) + "\n")


if __name__ == "__main__":
    main()
