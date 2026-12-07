"""Hostile audit: high-precision verification of a counterexample family to Lemma M' (constructor_A §5).

Family: K = (-L, R), V(x) = 1 - x on (-L, 0], V(x) = 1 + eps*x on [0, R) (eps >= 0), b = eta in [0, R).
V is convex and positive, nondecreasing on (b, R); for eps > 0 and eta > 0 also V'(b-) = eps > 0 (case (b) of Thm 5.1).
mu ~ V^{-(m+1)}, nu_s ~ e^{-sV}, pi(ds) = s^m Z(s) ds / (Gamma(m+1) Z_mu), G_s = nu_s((b, R)), G = mu((b, R)).
LHS = int G_s^delta pi(ds), RHS = (delta G^{-1/m} + 1 - delta)^{-m}.  All x-integrals in closed form, s-integral by
mpmath tanh-sinh quadrature (40 digits), plus a fully independent 2D check (x and s by quadrature) for one case.
"""
from mpmath import mp, mpf, quad, exp, expm1, log, gamma, inf, e1, euler

mp.dps = 40


def model_quantities(m, L, R, eps, eta):
    m, R, eps, eta = mpf(m), mpf(R), mpf(eps), mpf(eta)
    Linf = (L == inf)
    L = inf if Linf else mpf(L)

    def powint_left():  # int_{-L}^0 (1-x)^{-(m+1)} dx
        return (1 - (1 + L) ** (-m)) / m if not Linf else 1 / m

    def powint_lin(p, q):  # int_p^q (1+eps x)^{-(m+1)} dx
        if eps == 0:
            return q - p
        return ((1 + eps * p) ** (-m) - (1 + eps * q) ** (-m)) / (m * eps)

    Zmu = powint_left() + powint_lin(0, R)
    Tmu = powint_lin(eta, R)
    G = Tmu / Zmu

    def lapl_left(s):  # int_{-L}^0 e^{-s(1-x)} dx
        return exp(-s) * (-expm1(-s * L)) / s if not Linf else exp(-s) / s

    def lapl_lin(s, p, q):  # int_p^q e^{-s(1+eps x)} dx
        if eps == 0:
            return exp(-s) * (q - p)
        return exp(-s) * (exp(-s * eps * p) - exp(-s * eps * q)) / (s * eps)

    def Z(s):
        return lapl_left(s) + lapl_lin(s, 0, R)

    def T(s):
        return lapl_lin(s, eta, R)

    return Zmu, G, Z, T


def lhs_rhs(m, delta, L, R, eps=0, eta=0):
    m, delta = mpf(m), mpf(delta)
    Zmu, G, Z, T = model_quantities(m, L, R, eps, eta)
    w = lambda s: s ** m * Z(s) / (gamma(m + 1) * Zmu)
    pts = [0, mpf(1) / 10 ** 6, mpf(1) / 10 ** 3, mpf(1) / 10, 1, 10, 100, inf]
    norm = quad(w, pts)
    lhs = quad(lambda s: w(s) * (T(s) / Z(s)) ** delta, pts)
    rhs = (delta * G ** (-1 / m) + 1 - delta) ** (-m)
    return lhs, rhs, G, norm - 1


if __name__ == "__main__":
    # (1) m = 1, L = inf, eps = eta = 0: closed form of the first-order (delta -> 0) defect
    print("(1) m=1, K=(-inf,R), V=max(1,1-x), b=0. First-order condition E_pi[log(1/G_S)] <= m(G^{-1/m}-1) = 1/R.")
    print("    E(R) = R e^{1/R} E1(1/R)/(R+1) - (log R - gamma):")
    for R in [2, 3, 5, 10, 100, 1000]:
        R = mpf(R)
        E = R * exp(1 / R) * e1(1 / R) / (R + 1) - (log(R) - euler)
        Zmu, G, Z, T = model_quantities(1, inf, R, 0, 0)
        Eq = quad(lambda s: s * Z(s) / Zmu * log(Z(s) / T(s)), [0, mpf(1) / 1000, 1, 10, inf])
        print(f"    R={mp.nstr(R, 5):>6}: E={mp.nstr(E, 15)} (quadrature {mp.nstr(Eq, 15)}), 1/R={mp.nstr(1 / R, 15)}, "
              f"E-1/R={mp.nstr(E - 1 / R, 6)}")
    # (2) exact LHS vs RHS for finite delta
    print("(2) exact LHS vs RHS (LHS < RHS means Lemma M' FAILS):")
    cases = [(1, d, inf, R, 0, 0) for R in [5, 10, 100] for d in ["0.001", "0.01", "0.05", "0.1", "0.3"]]
    cases += [(m, d, inf, 10, 0, 0) for m in ["0.25", "0.5", "2", "5"] for d in ["0.01", "0.1"]]
    cases += [(1, "0.01", 10 ** 4, 10, 0, 0), (1, "0.01", inf, 10, "0.01", "0.01"), (1, "0.01", inf, 10, "0.001", "0.1"),
              (2, "0.05", inf, 20, "0.005", "0.05"), ("0.05", "0.0195533650", "2.34e6", "1390", 0, 0)]
    for (m, d, L, R, eps, eta) in cases:
        lhs, rhs, G, nerr = lhs_rhs(m, d, L, R, eps, eta)
        tag = "FAIL" if lhs < rhs else "ok"
        print(f"    m={m} delta={d} L={L} R={R} eps={eps} b={eta}: G={mp.nstr(G, 10)} LHS={mp.nstr(lhs, 20)} "
              f"RHS={mp.nstr(rhs, 20)} LHS-RHS={mp.nstr(lhs - rhs, 6)} norm_err={mp.nstr(nerr, 3)} {tag}")
    # (3) fully independent 2D check (x-integrals by quadrature too) for m=1, delta=0.01, L=inf, R=10, eps=0.01, b=0.01
    m, d, R, eps, eta = mpf(1), mpf("0.01"), mpf(10), mpf("0.01"), mpf("0.01")
    V = lambda x: 1 - x if x <= 0 else 1 + eps * x
    Zmu = quad(lambda x: V(x) ** (-(m + 1)), [-inf, -1, 0, R])
    G = quad(lambda x: V(x) ** (-(m + 1)), [eta, R]) / Zmu
    Zs = lambda s: quad(lambda x: exp(-s * V(x)), [-inf, -1, 0, R])
    Ts = lambda s: quad(lambda x: exp(-s * V(x)), [eta, R])
    mp.dps = 20
    lhs2 = quad(lambda s: s ** m * Zs(s) / (gamma(m + 1) * Zmu) * (Ts(s) / Zs(s)) ** d, [0, mpf("0.01"), 1, 10, 60])
    rhs2 = (d * G ** (-1 / m) + 1 - d) ** (-m)
    print(f"(3) independent 2D quadrature, m=1 delta=0.01 L=inf R=10 eps=0.01 b=0.01: LHS={mp.nstr(lhs2, 15)} "
          f"RHS={mp.nstr(rhs2, 15)} LHS-RHS={mp.nstr(lhs2 - rhs2, 6)} (s-range truncated at 60; omitted mass < e^-60)")
