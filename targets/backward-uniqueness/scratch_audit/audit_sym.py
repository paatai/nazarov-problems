"""Hostile audit of constructor_A.md: symbolic checks (sympy), written independently.

Everything is computed from the *definitions* (curve, A, time change), not from the
document's closed forms, and then compared with the document's formulas.
"""
import sympy as sp

ell, Th, k, eps, alpha, Lsym = sp.symbols('ell Theta k epsilon alpha L', positive=True)
q = 1 - k
phi = sp.Function('phi')(ell)          # GENERIC profile: identity (3.2) must not depend on it
dphi = sp.diff(phi, ell)

# coordinates (e_n, e_{n+1}, e_{n+2}); A restricted = alpha*diag(1, q, q^2), alpha = q^n
A = sp.diag(alpha, alpha * q, alpha * q**2)
E = sp.Matrix([sp.cos(phi), sp.sin(phi), 0])
Edot = sp.diff(E, ell)                  # d/dTheta = d/dell inside an epoch

# curve in log-radius parameter and the time change dt = <AE,E> dTheta
r = eps * sp.exp(-Th)                   # |y| = eps e^{-Theta}; Theta = n L + ell, d/dTheta r = -r
y = r * E
dy_dTh = -r * E + r * Edot              # d/dTheta of eps e^{-Theta} E(Theta)
dt_dTh = (E.T * A * E)[0]
dx_dt = dy_dTh / dt_dTh
g = A * dx_dt + y                        # g := d/dt(Ax) + x  (A constant, bounded)

# document's (3.1)
eta = dphi
sig = sp.sin(phi) * sp.cos(phi)
a = 1 - k * sp.sin(phi)**2
P1 = -sp.sin(phi) * (k * sig + eta) / a
P2 = sp.cos(phi) * (k * sig + q * eta) / a

chk = sp.simplify(g / r - sp.Matrix([P1, P2, 0]))
print("[sym] g/(eps e^-Theta) - (P1,P2,0) for a GENERIC profile phi:", list(chk))
print("[sym] <AE,E> - alpha*a :", sp.simplify(dt_dTh - alpha * a))

# Gamma formula of (3.2)
Gam = E - A * (E - Edot) / dt_dTh
print("[sym] (3.2) Gamma - (P1,P2,0):", list(sp.simplify(Gam - sp.Matrix([P1, P2, 0]))))

# derivatives claimed in Lemma P proof
print("[sym] dsigma/dell - eta cos2phi:", sp.simplify(sp.diff(sig, ell) - eta * sp.cos(2 * phi)))
print("[sym] da/dell + 2 k sigma eta:", sp.simplify(sp.diff(a, ell) + 2 * k * sig * eta))
F1 = -sp.sin(phi) * (k * sig + eta)
F2 = sp.cos(phi) * (k * sig + q * eta)
deta = sp.diff(eta, ell)
F1d_doc = -eta * sp.cos(phi) * (k * sig + eta) - sp.sin(phi) * (k * eta * sp.cos(2 * phi) + deta)
F2d_doc = -eta * sp.sin(phi) * (k * sig + q * eta) + sp.cos(phi) * (k * eta * sp.cos(2 * phi) + q * deta)
print("[sym] dF1 - doc:", sp.simplify(sp.diff(F1, ell) - F1d_doc))
print("[sym] dF2 - doc:", sp.simplify(sp.diff(F2, ell) - F2d_doc))

# polar form P = -(k sig eta/a) E + ((k sig + b eta)/a) Eperp, b = 1 - k cos^2 phi
Eperp = sp.Matrix([-sp.sin(phi), sp.cos(phi), 0])
b = 1 - k * sp.cos(phi)**2
polar = -(k * sig * eta / a) * E + ((k * sig + b * eta) / a) * Eperp
print("[sym] polar form - P:", list(sp.simplify(polar - sp.Matrix([P1, P2, 0]))))

# energy identity: d/dt <Ax,x> = -2|x|^2 + 2<g,x>
# <Ax,x> = r^2 <AE,E>; total d/dTheta = -2 r^2 <AE,E> + r^2 d<AE,E>/dell
dAxx_dTh = -2 * r**2 * dt_dTh + r**2 * sp.diff(dt_dTh, ell)
lhs = dAxx_dTh / dt_dTh
rhs = -2 * (y.T * y)[0] + 2 * (g.T * y)[0]
print("[sym] energy identity residual:", sp.simplify(lhs - rhs))
print("[sym] <Gamma,E> + k sig eta / a :", sp.simplify((Gam.T * E)[0] + k * sig * eta / a))

# ---- cosine profile specifics ----
phic = sp.pi / 4 * (1 - sp.cos(sp.pi * ell / Lsym))
etac = sp.diff(phic, ell)
print("\n[cos] eta =", sp.simplify(etac), " ; with L = pi^2/(4k):",
      sp.simplify(etac.subs(Lsym, sp.pi**2 / (4 * k))))
print("[cos] max|eta'| = pi^3/(4L^2) ->", sp.simplify((sp.pi**3 / (4 * Lsym**2)).subs(Lsym, sp.pi**2 / (4 * k))))
print("[cos] symmetry phi(L-ell) - (pi/2 - phi(ell)):", sp.simplify(phic.subs(ell, Lsym - ell) - (sp.pi / 2 - phic)))
I = sp.integrate(sp.sin(phic)**2, (ell, 0, Lsym))
print("[cos] int_0^L sin^2 phi d ell =", sp.simplify(I), " (expected L/2)")

# substitute cosine profile into P and its derivative, check node values P(0)=P(L)=0 and P'(0), P'(L)
subsd = {phi: phic}
P1c = P1.subs(sp.Derivative(phi, ell), etac).subs(phi, phic)
P2c = P2.subs(sp.Derivative(phi, ell), etac).subs(phi, phic)
for name, val in [("P(0)", (P1c.subs(ell, 0), P2c.subs(ell, 0))), ("P(L)", (P1c.subs(ell, Lsym), P2c.subs(ell, Lsym)))]:
    print("[cos]", name, "=", tuple(sp.simplify(v) for v in val))
dP1c = sp.diff(P1c, ell)
dP2c = sp.diff(P2c, ell)
print("[cos] P'(0) =", (sp.simplify(dP1c.subs(ell, 0)), sp.simplify(dP2c.subs(ell, 0))),
      " doc: (0, q pi^3/(4L^2))")
print("[cos] P'(L) =", (sp.simplify(dP1c.subs(ell, Lsym)), sp.simplify(dP2c.subs(ell, Lsym))),
      " doc: (pi^3/(4 q L^2), 0)")
print("[cos] P'(L)_1 - pi^3/(4qL^2):", sp.simplify(dP1c.subs(ell, Lsym) - sp.pi**3 / (4 * q * Lsym**2)))
print("[cos] P'(0)_2 - q pi^3/(4L^2):", sp.simplify(dP2c.subs(ell, 0) - q * sp.pi**3 / (4 * Lsym**2)))

# ---- constants ----
g0 = sp.symbols('gamma0', positive=True)
kk = g0 / 8
LL = sp.pi**2 / (4 * kk)
T = LL * (1 - kk / 2)
tprime = sp.simplify(T / kk)
print("\n[const] L =", sp.simplify(LL), "; t' =", tprime, "; doc t' - computed:",
      sp.simplify(tprime - 16 * sp.pi**2 / g0**2 * (1 - g0 / 16)))
print("[const] t'(gamma0=1) =", sp.nsimplify(tprime.subs(g0, 1)), "=", float(tprime.subs(g0, 1)))
print("[const] 92/21 + 12/49 =", sp.Rational(92, 21) + sp.Rational(12, 49), "(doc 680/147)")
print("[const] 8/7*23/6 =", sp.Rational(8, 7) * sp.Rational(23, 6), "; 64/49*3/2*(1/8) =", sp.Rational(64, 49) * sp.Rational(3, 2) / 8)
print("[const] 680 sqrt2/1176 =", float(680 * sp.sqrt(2) / 1176), "(< 0.818?)", float(680 * sp.sqrt(2) / 1176) < 0.818)
print("[const] 12/7 + 0.818 =", float(sp.Rational(12, 7) + sp.Rational(818, 1000)), "(<= 3)")
print("[const] 4/pi =", float(4 / sp.pi), "< 4/3:", float(4 / sp.pi) < 4 / 3)
print("[const] 3/2+1+4/pi =", float(sp.Rational(5, 2) + 4 / sp.pi), "<= 23/6 =", float(sp.Rational(23, 6)))
print("[const] e^{-L} at k=1/8: ", float(sp.exp(-2 * sp.pi**2)), " vs q >= 7/8")
print("[const] 3k = (3/8) gamma0 <= gamma; for gamma0<=2/3 ->", sp.Rational(3, 8) * sp.Rational(2, 3))
