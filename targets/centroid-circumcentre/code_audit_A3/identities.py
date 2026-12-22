# Curated by Paata Ivanisvili
# High-precision checks of formulas of constructor_A3.md (N121): (2.1)=(Def), (2.2) <=> E'(0)=0 <=> (8.4), (7.1), (7.2) against automatic differentiation of (2.3),
# (8.1)-(8.3) against (2.3), and the quotient formula of audit_hostile_A3.md, Section 3, against (2.3).  No proof uses this file.
import sys, random
sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else '../code_A3')
import one_sided as OS
from flint import arb, arb_series, acb, ctx
ctx.prec = 300; ctx.cap = 4; OS.ctx.prec = 300; ctx.cap = 4
random.seed(3)
f = lambda x: float(x.mid()) if hasattr(x, 'mid') else float(x)
def I(g, a, b):
    return acb.integral(lambda z, _: g(z), acb(a), acb(b)).real
def Cser(m, a):
    r = ((a.cos() ** m if m else arb_series([1], 4)) * a.derivative()).integral(); return r + OS.C0(m, a[0])
w1 = w2 = w3 = w4 = w5 = 0
for d in (3, 4, 5, 7, 12, 40, 150, 600, 3000):
    q = OS.Dim(d); n = d - 1; h = q.h = arb(q.h.mid())
    S = (1 - h * h).sqrt(); q.S = S; q.r0 = S / h; q.rho = (arb(1) / n - h ** n * (1 - S) / d) / (1 - h) - 1; q.eps = d * (1 - h)
    gam = d * h / (d + 1); r0 = q.r0
    # (Def): t = 1 - y^2
    L = I(lambda y: (1 - y * y - gam) * (1 - y * y) ** (d - 2) * y * (2 - y * y).sqrt() * 2 * y, 0, (1 - h).sqrt()); R = h ** d / (arb(d - 1) * d * (d + 1)); w1 = max(w1, abs(f(L / R - 1)))
    be = r0 * r0; A = 1 + be; SA = A.sqrt(); e1 = d * be / 2; et = arb(1) / (d - 2); K = n * d * r0 ** 3 / 3; nu = 1 / ((n - 1) * r0) if d > 2 else None
    G = lambda x: 3 * K * (1 - x * x) / (SA * (1 + be * x * x).sqrt() * (SA + (1 + be * x * x).sqrt())) * (e1 * (A.log() - (1 + be * x * x).log()) / be).exp()
    I0, I1 = I(G, 0, 1), I(lambda x: x * G(x), 0, 1); G0 = G(acb(0)).real; Cs = q.rho / ((n - 1) * be)
    w2 = max(w2, abs(f(I0 - 1)), abs(f(q.E1(arb(0)))) * n * d, abs(f(Cs * G0 + I1 - (1 + et + nu * SA))))
    p = lambda y: (1 - et * y) ** (d - 2)
    for k in range(5):
        lo = -0.97 * min(f(q.eps), f(q.smax)); s0 = arb(random.uniform(lo, 0.97 * f(q.smax)))
        s = arb_series([s0, 1], 4); c = (1 - s * s).sqrt(); phi = s.asin(); T = s / c; ps = (q.rho * T).atan(); hp = h - s / d; p1 = hp.acos(); a, b = phi + ps, phi + p1
        E = c * (Cser(d - 1, b) - Cser(d - 1, a)) + s * (a.cos() ** n - b.cos() ** n) / n - h * (Cser(d - 2, b) - Cser(d - 2, a)) - hp * b.cos() ** n / (n * d)
        w3 = max(w3, abs(f(E[0] / q.E(s0) - 1)), abs(f(E[1] / q.E1(s0) - 1)), abs(f(2 * E[2] / q.E2(s0) - 1)))
        c0 = c[0]; om = (n - 1) * T[0] * r0; D = -n * d * E[0] / (h ** d * c0 ** (n - 1)); soe = (1 + et) * 2 / (3 * K) * c0; vs = soe * om * be * SA / 2; m = soe * A * SA * (1 - vs / 2) / (1 - vs) ** 2
        x1 = (1 + m * om).sqrt(); bb = c0 * (1 - vs) ** d * (1 - et * om * x1) ** n; D2 = bb - I(lambda x: p(om * x) * G(x), Cs * om, x1); w4 = max(w4, abs(f(D2 / D - 1)))
        lam = lambda u: (1 + u).log() / u; La = lambda u: -(1 - u).log() / u; La1 = lambda u: (La(u) - 1) / u; E2 = lambda u: (u.exp() - 1 - u) / (u * u)
        LL = nu * nu * om * lam((nu * om) ** 2) / 2 + nu * c0 * SA * La(vs) + (1 + et) * x1 * La(et * om * x1)
        Q1 = -nu * nu * lam((nu * om) ** 2) / 2 + nu * nu * c0 * SA * (s0 / (1 + c0) - c0 * SA * La1(vs) / d) - (1 + et) * (m / (1 + x1) + et * x1 * x1 * La1(et * om * x1)) + LL * LL * E2(-om * LL)
        Q2 = I(lambda x: (p(om * x) - 1 + om * x) / (om * om) * G(x), 0, 1)
        H = lambda x: 3 * K / (SA * (1 + be * x * x).sqrt() * (SA + (1 + be * x * x).sqrt())) * (e1 * (A.log() - (1 + be * x * x).log()) / be).exp(); g0 = H(acb(0)).real
        Q3 = (m / (1 + x1)) ** 2 * I(lambda t: t * (2 + (x1 - 1) * t) * H(1 + (x1 - 1) * t) * p(om * (1 + (x1 - 1) * t)), 0, 1)
        # t p1(C w^2 t) = (1-p(C w^2 t))/(C w^2);  (1-Ga)/Y with Y = (C w t)^2, so t^2 (1-Ga)/Y = (1-Ga)/(C w)^2
        Q4 = -Cs * Cs * om * I(lambda t: (1 - p(Cs * om * om * t)) / (Cs * om * om) * G(Cs * om * t), 0, 1) - Cs ** 3 * om * g0 * I(lambda t: t * t * H(Cs * om * t) / g0 + (1 - H(Cs * om * t) / g0) / (Cs * om) ** 2, 0, 1)
        w5 = max(w5, abs(f((Q1 - Q2 + Q3 + Q4) * om * om / D - 1)))
print('largest relative differences: (Def)-(2.1) %.0e; int G = 1, E\'(0) = 0, (8.4) %.0e; (2.3), (7.1), (7.2) against automatic differentiation %.0e; (8.1)-(8.3) %.0e; quotient formula of the audit %.0e' % (w1, w2, w3, w4, w5))
