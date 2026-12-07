"""Hostile audit: exact recomputation of constructor_A Prop. 4.1 (A4) and the Lemma M counterexample (A5).

Single-threaded; sympy for the closed forms, mpmath (50 digits) for independent quadrature.
"""
import sympy as sp
from mpmath import mp, mpf, quad, exp, sqrt, pi, inf, gamma

mp.dps = 50

# ---- A5: m = 1 (kappa = -1), V = 1 + |x| on R, delta = 1/2, b = -2 -------------------------------
x, s, y = sp.symbols("x s y", positive=True)
xr = sp.symbols("xr", real=True)
Zmu = sp.integrate((1 + sp.Abs(xr)) ** -2, (xr, -sp.oo, sp.oo))
G = (sp.integrate((1 - xr) ** -2, (xr, -2, 0)) + sp.integrate((1 + xr) ** -2, (xr, 0, sp.oo))) / Zmu
Zs = sp.simplify(sp.integrate(sp.exp(-s * (1 - xr)), (xr, -sp.oo, 0)) + sp.integrate(sp.exp(-s * (1 + xr)), (xr, 0, sp.oo)))
pi_dens = sp.simplify(s ** 1 * Zs / (sp.gamma(2) * Zmu))
Gs = sp.simplify((sp.integrate(sp.exp(-s * (1 - xr)), (xr, -2, 0)) + sp.integrate(sp.exp(-s * (1 + xr)), (xr, 0, sp.oo))) / Zs)
lhs_closed = sp.integrate(sp.sqrt(1 - y ** 2 / 2), (y, 0, 1))
rhs_closed = sp.Rational(1, 1) / (sp.Rational(1, 2) / G + sp.Rational(1, 2))
print("A5: Zmu =", Zmu, " G(-2) =", G, " Z(s) =", Zs, " pi density =", pi_dens, " G_s(-2) =", Gs)
print("A5: LHS closed form =", sp.nsimplify(sp.simplify(lhs_closed)), "=", sp.N(lhs_closed, 30))
print("A5: target sqrt(2)(pi+2)/8 =", sp.N(sp.sqrt(2) * (sp.pi + 2) / 8, 30))
print("A5: RHS phi_{-1,1/2}(G) =", rhs_closed, "=", sp.N(rhs_closed, 30))
print("A5: RHS - LHS =", sp.N(rhs_closed - sp.sqrt(2) * (sp.pi + 2) / 8, 30))
# independent mpmath quadrature directly in s
lhs_q = quad(lambda t: exp(-t) * sqrt(1 - exp(-2 * t) / 2), [0, 1, 10, inf])
print("A5: LHS by quadrature in s =", lhs_q)

# ---- A4: model nu_kappa, kappa = -1/m, V = 1 + xi/m on (0, inf) --------------------------------
worst = [mpf(0)] * 4
for m_ in [mpf("0.3"), mpf(1), mpf("2.5"), mpf(7)]:
    for a in [mpf("0.2"), mpf(1), mpf(5)]:
        for d in [mpf("0.1"), mpf("0.5"), mpf("0.9")]:
            # pi = s^m Z(s) / (Gamma(m+1) Zmu), Z(s) = e^{-s} m / s, Zmu = 1; substitute s = r^{1/m}
            # (ds = r^{1/m - 1} dr / m) to remove the s^{m-1} singularity at 0.
            Zmu_q = quad(lambda t: (1 + t / m_) ** (-(m_ + 1)), [0, 1, 10, 100, inf])
            w = lambda r: exp(-r ** (1 / m_)) / gamma(m_ + 1)
            tot = quad(w, [0, 1, 10, 100, inf])
            # nu_s(A_delta)^delta with A_delta = [a/delta, inf), nu_s = Exp(s/m)
            lhs = quad(lambda r: w(r) * exp(-r ** (1 / m_) * a / (m_ * d)) ** d, [0, 1, 10, 100, inf])
            nuA = (1 + a / m_) ** (-m_)
            nuAd = (1 + a / (m_ * d)) ** (-m_)
            phi = (d * nuAd ** (-1 / m_) + 1 - d) ** (-m_)
            for i, e in enumerate([Zmu_q - 1, tot - 1, lhs - nuA, phi - nuA]):
                worst[i] = max(worst[i], abs(e))
print("A4: max |Zmu-1|, |pi(R+)-1|, |mixture - nu(A)|, |phi(nu(A_delta)) - nu(A)| over "
      "m in {0.3,1,2.5,7}, a in {0.2,1,5}, delta in {0.1,0.5,0.9}:", [mp.nstr(v, 3) for v in worst])
