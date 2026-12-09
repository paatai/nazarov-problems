"""Interval check of the constants of Theorems G and H and Corollary I (Section 7 of the paper).

With kM = 2 + sqrt 2, A = 2^(pi kappa/2), E = 1/(1 - e^-eta), beta = A kM eta + eps/sqrt 2, L = log(1 + eps^-2),
  S(eps)  = 2 + 3 log 2 + pi^2/12 + (1 + eps^2)(1 + L) + L^2/2,     rho0 = 4 A beta + kappa S(eps),
  Lup     = (eps^-2 + 2 log(1/eps) + 2.47)/pi,                     Ldown = 0.8420 + 2 kM beta,
Theorem G gives int|f| >= (1 - rho0)/E * W(a), and Theorem H gives the constant (E + 2 Lup + 2 Ldown)/(1 - rho0).
All four constants are evaluated in interval arithmetic (mpmath.iv) at the parameters used in the paper.
The script also locates kappa_0 (the largest kappa for which rho0 < 1 is possible), checks two integrals used in the
proof of Lemma 7.4 and the quadrature of the first part of that lemma, and locates the sign change of F'' for the
endpoint model of Remark 7.10.

usage: python3 constants_check.py > constants_check.txt
"""
import mpmath as mp
from mpmath import iv

iv.dps = 30
mp.mp.dps = 30


def parts(kappa, eta, eps):
    k, h, e = iv.mpf(kappa), iv.mpf(eta), iv.mpf(eps)
    kM = 2 + iv.sqrt(2)
    A = iv.exp(iv.pi * k * iv.log(2) / 2)
    E = 1 / (1 - iv.exp(-h))
    beta = A * kM * h + e / iv.sqrt(2)
    L = iv.log(1 + 1 / e ** 2)
    S = 2 + 3 * iv.log(2) + iv.pi ** 2 / 12 + (1 + e ** 2) * (1 + L) + L ** 2 / 2
    rho0 = 4 * A * beta + k * S
    Lup = (1 / e ** 2 + 2 * iv.log(1 / e) + iv.mpf("2.47")) / iv.pi
    Ldown = iv.mpf("0.8420") + 2 * kM * beta
    return dict(A=A, E=E, beta=beta, S=S, rho0=rho0, Lup=Lup, Ldown=Ldown)


def show(x, n=12):
    return "[%s, %s]" % (mp.nstr(mp.mpf(x.a.a), n), mp.nstr(mp.mpf(x.b.b), n))


def rho0_limit(kappa, eps):
    """rho0 in the limit eta -> 0 (floating point)."""
    k, e = mp.mpf(kappa), mp.mpf(eps)
    A = mp.e ** (mp.pi * k * mp.log(2) / 2)
    L = mp.log(1 + 1 / e ** 2)
    S = 2 + 3 * mp.log(2) + mp.pi ** 2 / 12 + (1 + e ** 2) * (1 + L) + L ** 2 / 2
    return 2 * mp.sqrt(2) * A * e + k * S


if __name__ == "__main__":
    print("Theorem G: 1/c_G <= E/(1 - rho0)")
    for kappa, eta, eps, claim in [("0.001", "0.0332", "0.0076", "66.46"), ("0.005", "0.0262", "0.0285", "105.81")]:
        p = parts(kappa, eta, eps)
        inv = p["E"] / (1 - p["rho0"])
        print("  kappa=%s eta=%s eps=%s: A in %s, E in %s, beta in %s, S in %s" % (
            kappa, eta, eps, show(p["A"]), show(p["E"]), show(p["beta"]), show(p["S"])))
        print("     rho0 in %s ; 1/c_G in %s ; claim 1/c_G <= %s : %s" % (
            show(p["rho0"]), show(inv), claim, bool(inv.b <= mp.mpf(claim))))
    print("Theorem H: C_H <= (E + 2 Lup + 2 Ldown)/(1 - rho0)")
    for kappa, eta, eps, claim in [("0.001", "0.0163", "0.1194", "272.68"), ("0.005", "0.0146", "0.1166", "335.09"),
                                   ("0", "0.0167", "0.1201", "260.07")]:
        p = parts(kappa, eta, eps)
        C = (p["E"] + 2 * p["Lup"] + 2 * p["Ldown"]) / (1 - p["rho0"])
        print("  kappa=%s eta=%s eps=%s: rho0 in %s, E in %s, Lup in %s, Ldown in %s" % (
            kappa, eta, eps, show(p["rho0"]), show(p["E"]), show(p["Lup"]), show(p["Ldown"])))
        print("     C_H in %s ; claim C_H <= %s : %s" % (show(C), claim, bool(C.b <= mp.mpf(claim))))

    # kappa_0: sup of kappa with min over 0 < eps <= 1/2 of rho0(eta -> 0) < 1 (rho0 increases with eta).
    def gmin(kappa):
        f = lambda e: rho0_limit(kappa, e)
        grid = [mp.mpf(i) / 4000 for i in range(1, 2001)]
        e0 = min(grid, key=f)
        lo, hi = max(e0 - mp.mpf(1) / 4000, mp.mpf(1) / 10 ** 6), min(e0 + mp.mpf(1) / 4000, mp.mpf(1) / 2)
        for _ in range(80):
            a1, a2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
            if f(a1) < f(a2):
                hi = a2
            else:
                lo = a1
        return f((lo + hi) / 2), (lo + hi) / 2
    lo, hi = mp.mpf(0), mp.mpf("0.1")
    for _ in range(50):
        mid = (lo + hi) / 2
        if gmin(mid)[0] < 1:
            lo = mid
        else:
            hi = mid
    print("kappa_0 (largest kappa with inf rho0 < 1) = %s ; minimizing eps = %s" % (mp.nstr(lo, 8), mp.nstr(gmin(lo)[1], 6)))
    print("  inf over eps of rho0 at kappa = 0.0336: %s (must be < 1)" % mp.nstr(gmin(mp.mpf("0.0336"))[0], 10))

    print("Integrals used in the proof of Lemma 7.4")
    v1 = mp.quad(lambda u: mp.log(1 / u) / (1 - u), [0, mp.mpf(1) / 2])
    print("  int_0^1/2 log(1/u)/(1-u) du = %s ; pi^2/12 + (log 2)^2/2 = %s" % (
        mp.nstr(v1, 20), mp.nstr(mp.pi ** 2 / 12 + mp.log(2) ** 2 / 2, 20)))
    v2 = mp.quad(lambda w: mp.log(1 + w) / w ** 2, [1, mp.inf])
    print("  int_1^inf log(1+w)/w^2 dw = %s ; 2 log 2 = %s" % (mp.nstr(v2, 20), mp.nstr(2 * mp.log(2), 20)))
    print("  int_0^1/2 G(u) du against its bound I(eps) = (1+eps^2)(1+L) + L^2/2 + pi^2/12:")
    for eps in ["0.0076", "0.0285", "0.1166", "0.1194", "0.5"]:
        e = mp.mpf(eps)
        L = mp.log(1 + 1 / e ** 2)
        us = e ** 2 / (1 + e ** 2)
        G = lambda u: mp.log(1 / u) / u * min(1 / (1 - u), u / (e ** 2 * (1 - u) ** 2))
        val = mp.quad(G, [0, us, mp.mpf(1) / 2])
        bound = (1 + e ** 2) * (1 + L) + L ** 2 / 2 + mp.pi ** 2 / 12
        print("    eps=%s: integral %s <= bound %s : %s" % (eps, mp.nstr(val, 10), mp.nstr(bound, 10), val <= bound))

    print("Endpoint model: F(x) = (2 pi x/(1 - exp(-2 pi x)))^(1/2)")
    F = lambda x: mp.sqrt(2 * mp.pi * x / (1 - mp.e ** (-2 * mp.pi * x))) if x != 0 else mp.mpf(1)
    F2 = lambda x: mp.diff(F, x, 2)
    x0 = mp.findroot(F2, mp.mpf("0.2"))
    print("  F'' vanishes at x = %s ; F''(0.1) = %s > 0, F''(0.3) = %s < 0" % (
        mp.nstr(x0, 8), mp.nstr(F2(mp.mpf("0.1")), 6), mp.nstr(F2(mp.mpf("0.3")), 6)))
    for tau in ["1", "3.14159265358979"]:
        t = mp.mpf(tau)
        h = lambda g: F(g) + F(t - g)
        gs = [mp.mpf(i) / 100 for i in range(-1000, 1000)]
        gmn = min(gs, key=h)
        print("  tau=%s: min_gamma F(gamma)+F(tau-gamma) ~ %s at gamma ~ %s ; value at gamma=tau/2: %s" % (
            mp.nstr(t, 6), mp.nstr(h(gmn), 7), mp.nstr(gmn, 4), mp.nstr(h(t / 2), 7)))
    print("  F(-pi/2)/pi = %s (the model value for kappa = -1/2)" % mp.nstr(F(-mp.pi / 2) / mp.pi, 6))
