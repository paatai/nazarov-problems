"""Curated by Paata Ivanisvili

Check of Lemma 4 (high-precision evaluation of the map), of (4.2) and of the
variance relation in Section 8 (symbolic) of blind_reconstruction_A.md.
"""
import mpmath as mp
import sympy as sp

mp.mp.dps = 60
phi = lambda t: t/mp.sqrt(1 - t**2)
phiinv = lambda t: t/mp.sqrt(1 + t**2)


def F(v, z, e):
    z1 = (mp.cbrt(2*v**3 - (v + e*z)**3) - v)/e
    r = v + e*z1
    v2 = phiinv(2*r/mp.sqrt(1 - e**2 - r**2) - phi(v))
    return v2, (r - v2)/e


print("Lemma 4: errors of a, b at eps = 1e-20")
for v, z in [(0.2, 3.0), (0.5, 1.7), (0.7, 0.4), (0.9, 0.8)]:
    v, z, e = mp.mpf(v), mp.mpf(z), mp.mpf(10)**(-20)
    v2, z2 = F(v, z, e)
    a, b = (v - v2)/e, (z2 - z)/e
    b0 = 2*z**2/v - v + 3*v*z**2/(1 - v**2)
    print("  v=%s z=%s:" % (mp.nstr(v, 3), mp.nstr(z, 3)), mp.nstr(a - 2*z, 3), mp.nstr(b - b0, 3))

v, C, b, k, T, I1 = sp.symbols('v C b k T I1', positive=True)
zz = ((2 - v**2)*(1 - v**2) + C*(1 - v**2)**sp.Rational(3, 2))/v**2
print("ODE of Section 4 for z_C^2 (should be 0):",
      sp.simplify(sp.diff(zz, v) + 2*zz/v + 3*v*zz/(1 - v**2) - v))

# uniform distribution on [0,b]: b*I2 - I1^2 = k*b^2/(1-b^2), I1' = G, I2' = G^2, T = b*G - I1
G = (T + I1)/b
I2 = (I1**2 + k*b**2/(1 - b**2))/b
eq = sp.expand(I2 + b*G**2 - 2*I1*G - k*sp.diff(b**2/(1 - b**2), b))
print("T^2 - k*b^2*(1+b^2)/(1-b^2)^2 (should be 0):",
      [sp.simplify(t**2 - k*b**2*(1 + b**2)/(1 - b**2)**2) for t in sp.solve(eq, T)])
print("v^2*T^2 - z_0^2 for k=1, b^2=1-v^2 (should be 0):",
      sp.simplify((v**2*b**2*(1 + b**2)/(1 - b**2)**2).subs(b, sp.sqrt(1 - v**2)) - zz.subs(C, 0)))
