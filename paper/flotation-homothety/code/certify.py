"""Rigorous (ball arithmetic, python-flint/arb) evaluation of the constants of blind_reconstruction_E2.md, Sections 3-5.

All integrals are bounded from above by upper Riemann sums whose step-wise suprema are justified by the monotonicity facts
(F1)-(F4) of Section 3 (on [kappa, P], P = 201/64 < pi) or by mean-value (Lipschitz) bounds (on [P, X]); the tails [X, oo)
are bounded in closed form.  Every arithmetic operation is an arb ball operation; the final numbers printed are upper
endpoints (for upper bounds) or lower endpoints (for lower bounds).

Run: nice -n 10 python3 certify.py            (about one minute, one core)
"""
import sys
import numpy as np
from flint import arb, ctx

ctx.prec = 120

P = arb(201) / 64                  # < pi; sigma is decreasing on (0, pi]
XT = arb(2000)                     # start of the analytic tail


def sig(x):
    return x.sin() / x


def gfun(x):                       # g(x) = sin x - x cos x >= 0, increasing on [0, pi]; sigma'(x) = -g(x)/x^2
    return x.sin() - x * x.cos()


def dsig(x):
    return -gfun(x) / (x * x)


def geom_grid(a, b, r):
    """exact binary grid points strictly between a and b (floats), ratio about r."""
    pts = []
    x = float(a) * r
    while x < float(b) / r:
        pts.append(x)
        x *= r
    return pts


def lin_grid(a, b, h):
    n = int((float(b) - float(a)) / h)
    return [float(a) + h * i for i in range(1, n) if float(a) + h * i < float(b) - h / 2]


def lip_bounds(a, b):
    """sup |sigma| and sup |sigma'| on [a, b], 0 < a < b, by the mean value theorem with (F3)."""
    w = b - a
    S = abs(sig(a)) + w * (1 / a + 1 / (a * a))
    Sp = abs(dsig(a)) + w * (1 / a + 2 / (a * a) + 2 / (a * a * a))
    return S, Sp


# ---------------------------------------------------------------- class k = 2 (mod 4)
def class2_integrals(kappa, delta, r=1 + 2e-5, h=0.01):
    """upper bounds for F1 = int_kappa^oo sigma^2/D^2 and F2 = int_kappa^oo sigma'^2/D^4, D = 1 - sigma - delta."""
    F1 = arb(0)
    F2 = arb(0)
    # monotone region [kappa, P]
    pts = [kappa] + [arb(t) for t in geom_grid(kappa, P, r)] + [P]
    sa = sig(pts[0])
    Da = 1 - sa - delta
    for i in range(len(pts) - 1):
        a, b = pts[i], pts[i + 1]
        sb = sig(b)
        Db = 1 - sb - delta
        gb = gfun(b)
        w = b - a
        F1 += w * (sa / Da) ** 2                       # (F1), (F4): sigma^2/D^2 decreasing on [kappa, pi]
        F2 += w * (gb / (a * a)) ** 2 / Da ** 4        # (F2): |sigma'| <= g(b)/a^2, D >= D(a)
        sa, Da = sb, Db
    # Lipschitz region [P, XT]
    pts = [P] + [arb(t) for t in lin_grid(P, XT, h)] + [XT]
    for i in range(len(pts) - 1):
        a, b = pts[i], pts[i + 1]
        S, Sp = lip_bounds(a, b)
        den = 1 - S - delta
        assert den > 0
        F1 += (b - a) * S ** 2 / den ** 2
        F2 += (b - a) * Sp ** 2 / den ** 4
    # tail [XT, oo): |sigma| <= 1/x, |sigma'| <= 1/x + 1/x^2
    den = 1 - 1 / XT - delta
    F1 += 1 / (XT * den ** 2)
    F2 += (1 / XT + 1 / XT ** 2 + 1 / (3 * XT ** 3)) / den ** 4
    return F1, F2


def cosh_ext(mu):
    """phi(y) = cosh(mu y)/cosh(mu) on [-1, 1]: a = int phi^2, b = int phi'^2."""
    ch2 = mu.cosh() ** 2
    q = (2 * mu).sinh() / (2 * mu)
    return (1 + q) / ch2, mu * mu * (q - 1) / ch2


def B2_of(kappa, mu=arb(21) / 20, **kw):
    delta = kappa ** 2 / 384
    ck = (kappa / 16).cos()
    F1, F2 = class2_integrals(kappa, delta, **kw)
    M = sig(kappa) / (ck * (1 - sig(kappa) - delta))   # >= |psi_2(kappa)| for every beta0 in (0, kappa/16]
    a, b = cosh_ext(mu)
    I2 = M ** 2 * kappa * a + 2 * F1 / ck ** 2
    J2 = M ** 2 * b / kappa + 2 * F2
    return dict(delta=delta, ck=ck, F1=F1, F2=F2, M=M, a=a, b=b, I2=I2, J2=J2, B2=(I2 * J2).root(4))


# ---------------------------------------------------------------- class k = 0 (mod 4)
def B0_of(kappa, h0=2e-4, h=0.01):
    """B0 = (I0 J0)^(1/4), uniform over beta0 in (0, kappa/16]; increasing in kappa (c_kappa decreases, sbar increases)."""
    ck = (kappa / 16).cos()
    sb = (kappa / 16) / (kappa / 16).sin()
    I0 = arb(0)
    J0 = arb(0)
    # monotone region [0, P]: sigma in [0, 1] decreasing
    pts = [arb(0)] + [arb(t) for t in lin_grid(0, P, h0)] + [P]
    for i in range(len(pts) - 1):
        a, b = pts[i], pts[i + 1]
        sa = arb(1) if i == 0 else sig(a)
        sbb = sig(b)
        supd = b / 3 if i == 0 else gfun(b) / (a * a)  # |sigma'(x)| = g(x)/x^2 <= x/3
        p = sb * sa / (ck * (ck + sb * sa))             # sup |psi_0|: increasing in sigma >= 0, in s; decreasing in c
        q = sb * supd / (ck + sbb) ** 2                 # |psi_0'| = s|sigma'|/(c + s sigma)^2 <= sbar|sigma'|/(c_k + sigma)^2
        I0 += (b - a) * p ** 2
        J0 += (b - a) * q ** 2
    pts = [P] + [arb(t) for t in lin_grid(P, XT, h)] + [XT]
    for i in range(len(pts) - 1):
        a, b = pts[i], pts[i + 1]
        S, Sp = lip_bounds(a, b)
        den = ck - sb * S
        assert den > 0
        I0 += (b - a) * (sb * S / (ck * den)) ** 2
        J0 += (b - a) * (sb * Sp / den ** 2) ** 2
    den = ck - sb / XT
    I0 += sb ** 2 / (XT * ck ** 2 * den ** 2)
    J0 += sb ** 2 * (1 / XT + 1 / XT ** 2 + 1 / (3 * XT ** 3)) / den ** 4
    I0, J0 = 2 * I0, 2 * J0
    return dict(I0=I0, J0=J0, B0=(I0 * J0).root(4))


# ---------------------------------------------------------------- closed form for all kappa in (0, 1/2]
def E_constants(h=0.01, r=1 + 2e-5):
    """E1 >= int_1^oo sigma^2/D*^2, E2 >= int_1^oo sigma'^2/D*^4, D* = 1 - sigma - 1/1536."""
    return class2_integrals(arb(1), arb(1) / 1536, r=r, h=h)


def closed_form(kappa, E1, E2, B0u, mu=arb(21) / 20):
    K = arb(128) / 21                  # 6 * 64/63
    Kp = 12 * (arb(64) / 63) ** 2      # 12 (64/63)^2
    gam = arb(536) / 10000             # >= (64/1260)/(1 - 64/1260) = 0.053513...
    ck = (kappa / 16).cos()
    a, b = cosh_ext(mu)
    I2 = K ** 2 / ck ** 2 * (a * (1 + gam * kappa ** 2) ** 2 / kappa ** 3
                             + 2 * (1 / (3 * kappa ** 3) + 2 * gam / kappa + gam ** 2)) + 2 * E1 / ck ** 2
    J2 = (K ** 2 * (1 + gam * kappa ** 2) ** 2 * b / (ck ** 2 * kappa ** 5)
          + 2 * Kp ** 2 * (1 / (5 * kappa ** 5) + 4 * gam / (3 * kappa ** 3) + 6 * gam ** 2 / kappa + 4 * gam ** 3 + gam ** 4 / 3)
          + 2 * E2)
    B2 = (I2 * J2).root(4)
    return dict(I2=I2, J2=J2, B2=B2, CL=2 / ck + B0u + B2)


def up(x):
    return float(x.upper()) if hasattr(x, "upper") else x


if __name__ == "__main__":
    fast = "--fast" in sys.argv
    kw = dict(r=1 + 2e-4, h=0.05) if fast else {}
    kappa = arb(91) / 1000
    print("gamma check: (64/1260)/(1-64/1260) =", (arb(64) / 1260) / (1 - arb(64) / 1260))
    a, b = cosh_ext(arb(21) / 20)
    print("cosh extension mu=21/20: a_phi =", a, " b_phi =", b)
    r2 = B2_of(kappa, **kw)
    print("kappa = 0.091:")
    for k in ["delta", "ck", "F1", "F2", "M", "I2", "J2", "B2"]:
        print("   %-6s" % k, r2[k])
    r0 = B0_of(kappa) if not fast else B0_of(kappa, h0=2e-3, h=0.05)
    r0h = B0_of(arb(1) / 2) if not fast else B0_of(arb(1) / 2, h0=2e-3, h=0.05)
    print("   class 0 at kappa=0.091:", {k: str(v) for k, v in r0.items()})
    print("   class 0 at kappa=1/2 (uniform):", {k: str(v) for k, v in r0h.items()})
    CL = 2 / r2["ck"] + r0["B0"] + r2["B2"]
    print("C_L(0.091) <= %.4f   (2/c = %.6f, B0 = %.5f, B2 = %.4f)" % (up(CL), up(2 / r2["ck"]), up(r0["B0"]), up(r2["B2"])))
    lb = 1 / (1 - sig(kappa))
    print("single-mode lower bound 1/(1 - sinc 0.091) >= %.4f ; 6/kappa^2 = %.4f" % (float(lb.lower()), float((6 / kappa ** 2).lower())))
    E1, E2 = E_constants(**kw)
    print("E1 <=", up(E1), " E2 <=", up(E2))
    for kap in [arb(91) / 1000, arb(1) / 2, arb(1) / 4, arb(1) / 10, arb(1) / 100, arb(1) / 1000]:
        cf = closed_form(kap, E1, E2, r0h["B0"])
        print("closed form kappa=%-7s: B2 <= %.4f  C_L <= %.4f  kappa^2*C_L <= %.5f" % (
            kap.mid().str(5), up(cf["B2"]), up(cf["CL"]), up(cf["CL"] * kap ** 2)))
