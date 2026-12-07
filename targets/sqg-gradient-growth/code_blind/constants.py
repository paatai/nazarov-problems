"""Exact / quadrature verification of the constants used in the S2 proofs (Lemmas 3-4, Prop. 5) and of the claimed constants."""
import sympy as sp
from mpmath import mp, quad, pi, sqrt, log, inf, mpf

mp.dps = 30
t, r, phi = sp.symbols("t r phi", positive=True)

# Lemma 3 with s = (1 - 1/t)_+ (l = 1): I1 = int (2s - s^2) t^-2, I2 = int |(s t^-3)'| t dt
s = 1 - 1 / t
I1 = sp.integrate((2 * s - s ** 2) / t ** 2, (t, 1, sp.oo))
h = sp.diff(s / t ** 3, t)
I2 = sp.integrate(h * t, (t, 1, sp.Rational(4, 3))) - sp.integrate(h * t, (t, sp.Rational(4, 3), sp.oo))
cD = sp.simplify(sp.pi / 16 * I1 ** 2 / I2)
print("Lemma 3: I1 =", I1, " I2 =", I2, " c_D = pi/16 I1^2/I2 =", cD, "=", sp.N(cD, 12))
print("   int_1^inf |4-3t| t^-4 dt =", sp.integrate((4 - 3 * t) / t ** 4, (t, 1, sp.Rational(4, 3))) + sp.integrate((3 * t - 4) / t ** 4, (t, sp.Rational(4, 3), sp.oo)))

# angular integrals (split at multiples of pi/2, where the integrands change sign; sympy's Abs over a period is unreliable)
q = [k * pi / 2 for k in range(5)]
print("int |cos| =", quad(lambda p: abs(mp.cos(p)), q), " int |sin cos| =", quad(lambda p: abs(mp.sin(p) * mp.cos(p)), q),
      " int sin^2 =", quad(lambda p: mp.sin(p) ** 2, q), " (expected 4, 2, pi)")

# Lemma 4 (sharp cut-off) and Prop. 5
a1, a2 = 1 / sp.sqrt(2), 4 / sp.pi
mstar = (cD / (3 * sp.sqrt(6) * a1 * sp.sqrt(a2))) ** sp.Rational(2, 3)
print("Prop 5: m_* =", sp.nsimplify(sp.simplify(mstar ** sp.Rational(3, 2))), "^(2/3) =", sp.N(mstar, 12),
      "; closed form (2 pi^1.5/(171 sqrt3))^(2/3) =", sp.N((2 * sp.pi ** 1.5 / (171 * sp.sqrt(3))) ** sp.Rational(2, 3), 12))
print("   with the claimed rule rho = 4 a2 m|g|^2/D (factor 8):", sp.N((cD / (8 * a1 * sp.sqrt(a2))) ** sp.Rational(2, 3), 12))

# Claimed constants
cDc = 3 * sp.log(2) ** 2 / 14
a1c, a2c = sp.sqrt(sp.Rational(2, 3)), 5 * sp.log(2) / sp.pi
print("claimed m_0 =", sp.N((cDc / (8 * a1c * sp.sqrt(a2c))) ** sp.Rational(2, 3), 12))
# reproduce claimed c_D: ramp sigma = t-1 on [1,2], 1 after; crude (A-B)^2 >= A^2-2AB and no angular saving (2pi instead of 4)
sig = sp.Piecewise((t - 1, t < 2), (1, True))
J1 = sp.integrate((t - 1) / t ** 2, (t, 1, 2)) + sp.integrate(1 / t ** 2, (t, 2, sp.oo))
hh1 = sp.diff((t - 1) / t ** 3, t)
I2r = (sp.integrate(hh1 * t, (t, 1, sp.Rational(3, 2))) - sp.integrate(hh1 * t, (t, sp.Rational(3, 2), 2))
       + sp.integrate(3 / t ** 4 * t, (t, 2, sp.oo)))
print("ramp: J1 =", sp.simplify(J1), " I2 =", sp.simplify(I2r), " J1^2/(8 I2) =", sp.simplify(J1 ** 2 / (8 * I2r)), " vs claimed c_D =", cDc)
# reproduce claimed alpha_1, alpha_2: linear cut-off chi = 1 on [0,1], 2-t on [1,2]; triangle inequality in the far part
chi_sq = 1 + sp.integrate((2 - t) ** 2, (t, 1, 2))
print("alpha_1 = sqrt(int chi^2 /2) =", sp.sqrt(chi_sq / 2), " (claimed", a1c, ")")
far_tri = (6 * (sp.integrate((t - 1) / t ** 2, (t, 1, 2)) + sp.integrate(1 / t ** 2, (t, 2, sp.oo))) + 4 * sp.integrate(1 / t, (t, 1, 2))) / (2 * sp.pi)
print("alpha_2 (triangle inequality) =", sp.simplify(far_tri), " (claimed", a2c, ")")
# with cancellation (|3(1-chi)/t^2 + chi'/t| t^... ) : (1/pi) int_1^inf |((1-chi) t^-3)'| t^2 dt
far_can = (sp.integrate(sp.Abs(3 - 2 * t) / t ** 2, (t, 1, 2)) + sp.integrate(3 / t ** 2, (t, 2, sp.oo))) / sp.pi
print("alpha_2 (with cancellation) =", sp.simplify(far_can), "=", sp.N(far_can, 8),
      "; resulting threshold with c_D=4pi/57 and optimal rho:",
      sp.N((cD / (3 * sp.sqrt(6) * a1c * sp.sqrt(far_can))) ** sp.Rational(2, 3), 8))

# Lemma T constant
print("Lemma T: 64/sqrt(pi) =", sp.N(64 / sp.sqrt(sp.pi), 8))

# Lambda normalisation: (1/2pi) int (1-cos z1)/|z|^3 dz = 1
sv = sp.symbols("sv", real=True)
val = sp.integrate((1 - sp.cos(sv)) * 2 / sv ** 2, (sv, -sp.oo, sp.oo)) / (2 * sp.pi)
print("Lambda kernel normalisation check (should be 1):", sp.simplify(val))
