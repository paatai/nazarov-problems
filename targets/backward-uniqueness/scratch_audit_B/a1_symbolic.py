"""Hostile audit B -- symbolic checks (sympy) of the formulas behind Theorem 1, Lemma 3.4, Lemma 3.5,
the psi_4 constants of Section 4.3/Prop 5.5, and the Fourier formulas of Prop 5.1.
Independent of the constructor's scripts."""
import sympy as sp

t, s, u, v, w, c, xi = sp.symbols('t s u v w c xi', real=True)
d, lam0, b0 = sp.symbols('delta lambda0 b0', positive=True)
psi = sp.Function('psi')

mu = d**2
tp = lam0 / mu
lam = lam0 * (1 - t / tp)
E = (1 - t / tp)**(1 / mu)
W = sp.log(s / lam) / d

# ---- 1. equation s*x_t + x = g in the ORIGINAL variables, psi generic
x = b0 * s**sp.Rational(-1, 2) * E * psi(W)
g = b0 * s**sp.Rational(-1, 2) * E * ((1 - s / lam) * psi(W) + d * (s / lam) * sp.diff(psi(w), w).subs(w, W))
res = sp.simplify(s * sp.diff(x, t) + x - g)
print("1. residual s x_t + x - g (generic psi):", res)

# ---- 2. U-coordinates: (U phi)(u) = e^{u/2} phi(e^u); claim Ux = b0 e^{-tau} Psi(u-l), Ug = b0 e^{-tau} Gamma(u-l)
tau = -sp.log(1 - t / tp) / mu
ell = sp.log(lam)
Ux = sp.exp(u / 2) * x.subs(s, sp.exp(u))
Psi = lambda z: psi(z / d)
dPsi = lambda z: sp.diff(psi(w), w).subs(w, z / d) / d
Gam = lambda z: (1 - sp.exp(z)) * Psi(z) + mu * sp.exp(z) * dPsi(z)
chk_x = sp.simplify(sp.expand_log(Ux - b0 * sp.exp(-tau) * Psi(u - ell), force=True))
Ug = sp.exp(u / 2) * g.subs(s, sp.exp(u))
chk_g = sp.simplify(sp.expand_log(Ug - b0 * sp.exp(-tau) * Gam(u - ell), force=True))
print("2. Ux - b0 e^-tau T_l Psi =", chk_x, " ;  Ug - b0 e^-tau T_l Gamma =", chk_g)
print("   ell(tau) = -1 - mu tau when lam0 = e^-1:",
      sp.simplify((ell - (-1 - mu * tau)).subs(lam0, sp.exp(-1))))
print("   tau'(t) - 1/lambda(t) =", sp.simplify(sp.diff(tau, t) - 1 / lam))

# ---- 3. Lemma 3.2: ||f - aTf||^2 = (1-a)^2||f||^2 + a||f - Tf||^2 for an isometry T (algebra on <f,f>=F, <f,Tf>=C)
a, F, C = sp.symbols('a F C', real=True)
lhs = F - 2 * a * C + a**2 * F
rhs = (1 - a)**2 * F + a * (2 * F - 2 * C)
print("3. Lemma 3.2 identity:", sp.simplify(lhs - rhs) == 0)

# ---- 4. Lemma 3.4: R(c) = int psi(w) psi(w-c) dw, psi = cos^2(pi w/2) on [-1,1]
p2 = sp.cos(sp.pi * w / 2)**2
Rint = sp.integrate(sp.expand(sp.expand_trig(p2 * p2.subs(w, w - c))), (w, c - 1, 1))
Rclaim = sp.Rational(1, 4) * ((2 - c) * (1 + sp.cos(sp.pi * c) / 2) + 3 / (2 * sp.pi) * sp.sin(sp.pi * c))
diffR = sp.simplify(sp.expand_trig(sp.simplify(Rint - Rclaim)))
print("4. R(c) integral - claimed formula (0<=c<=2):", diffR)
for cv in [0, sp.Rational(1, 3), 1, sp.Rational(3, 2)]:
    print("   numeric check c =", cv, sp.N(Rint.subs(c, cv) - Rclaim.subs(c, cv), 15))
Rp = sp.diff(Rclaim, c)
Rp_claim = sp.Rational(1, 4) * (-1 + sp.cos(sp.pi * c) - sp.pi / 2 * (2 - c) * sp.sin(sp.pi * c))
print("   R'(c) claimed formula ok:", sp.simplify(Rp - Rp_claim) == 0)

# ---- 5. exact norms for psi = cos^2 (Lemma 3.5)
dp2 = sp.diff(p2, w)
ddp2 = sp.diff(p2, w, 2)
I = lambda f: sp.simplify(sp.integrate(sp.expand(sp.expand_trig(f)), (w, -1, 1)))
print("5. ||psi||^2 =", I(p2**2), " ||psi'||^2 =", I(dp2**2), " ||psi''||^2 =", I(ddp2**2))
print("   ||w psi||^2 =", I(w**2 * p2**2), " claimed (2-15/pi^2)/8 =", sp.simplify((2 - 15 / sp.pi**2) / 8))
print("   ||w psi'||^2 =", I(w**2 * dp2**2), " claimed pi^2/12-1/8")
print("   int w^2 cos(pi w) =", I(w**2 * sp.cos(sp.pi * w)), "; int w^2 cos(2 pi w) =", I(w**2 * sp.cos(2 * sp.pi * w)))

# ---- 6. psi_4 constants
p4 = sp.cos(sp.pi * w / 2)**4
d1 = sp.diff(p4, w)
print("6. ||psi4||^2 =", I(p4**2), " ||psi4'||^2 =", I(d1**2), " ratio^2 =", sp.simplify(I(d1**2) / I(p4**2)))
print("   |psi4'| formula check:", sp.simplify(sp.expand_trig(-d1 - sp.pi * sp.cos(sp.pi * w / 2)**2 * sp.sin(sp.pi * w))) == 0)
for k in range(1, 5):
    dk = sp.diff(p4, w, k)
    print(f"   psi4^({k})(1) =", sp.simplify(dk.subs(w, 1)))

# ---- 7. Fourier transform of psi = cos^2 and Gamma-hat formula
z = sp.symbols('z')
psihat = sp.integrate(p2 * sp.exp(-sp.I * w * z), (w, -1, 1))
claim = sp.pi**2 * sp.sin(z) / (z * (sp.pi**2 - z**2))
for zv in [sp.Rational(7, 10), 3, 2 * sp.pi + sp.I / 5, 1 + 2 * sp.I]:
    print("7. psihat check z =", zv, sp.N(psihat.subs(z, zv) - claim.subs(z, zv), 12))
