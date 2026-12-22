# Curated by Paata Ivanisvili
# Checks for constructor_A.md (N165): exponents (exact arithmetic), the mode sum, the identity for p,
# the transport formula for p, and the elementary bounds of Lemma 12 (numerical, not part of the proof).
from fractions import Fraction as F
import numpy as np

# 1. Exponents. Every quantity is kappa^(c0 + c1*eta + c2*eps), eps = (1/14-eta)/10, 0 <= eta < 1/14.
# A linear function of eta is >= m on [0,1/14] iff this holds at both ends.
def val(c, eta):
    eps = (F(1, 14) - eta) / 10
    return c[0] + c[1] * eta + c[2] * eps
def add(*cs): return tuple(sum(c[i] for c in cs) for i in range(3))
def mul(a, c): return tuple(F(a) * x for x in c)
kap = (F(1), F(0), F(0)); b = (F(1, 2), F(-1), F(0)); Y = (F(1, 2), F(-1), F(-1)); rho = (F(2, 9), F(0), F(0))
l1 = (F(1, 6), F(1, 3), F(1)); H = (F(5, 4), F(1, 2), F(6)); e2 = (F(1, 4), F(1, 2), F(6))
d1 = (F(0), F(2), F(2)); a2 = (F(0), F(2), F(4)); RT = (F(-1, 2), F(-1), F(0)); eps = (F(0), F(0), F(1)); one = (F(0),)*3
S = add(mul(2, eps), b, rho, mul(2, kap))
tests = {  # name: (left, right): need exponent(left) - exponent(right) > 0, i.e. left << right
 'kappa <= b^2': (kap, mul(2, b)), 'Y << rho': (Y, rho), 'rho << l1': (rho, l1), 'l1 << a2': (l1, a2), 'l1 << d1': (l1, d1),
 'b << l1^2': (b, mul(2, l1)), 'a2 << 1': (a2, one),
 '(alpha) l1^3 << k^(2eps) R_T^-(1+nu)': (mul(3, l1), add(mul(2, eps), (F(1, 2), F(1), F(4, 7)))),
 '(beta) a2 << k^(2eps) d_A': (a2, add(mul(2, eps), (F(0), F(2), F(1)+F(4, 7)))),
 'lambda: b^2/l1^3 << k^(1/5)': (add(mul(2, b), mul(-3, l1)), (F(1, 5), F(0), F(0))),
 'E: rho^2': (mul(2, rho), e2), 'E: rho b^2/l1^4': (add(rho, mul(2, b), mul(-4, l1)), e2),
 'E: b^3/rho^3': (add(mul(3, b), mul(-3, rho)), e2), 'E: kappa/Y': (add(kap, mul(-1, Y)), e2), 'E: kappa/rho': (add(kap, mul(-1, rho)), e2),
 'E: rho b^2/l1^3': (add(rho, mul(2, b), mul(-3, l1)), e2), 'E: kappa vs e2*Y': (kap, add(e2, Y)),
 'H: kappa b^2/l1^3': (add(kap, mul(2, b), mul(-3, l1)), H), 'H: kappa b/d1': (add(kap, b, mul(-1, d1)), H),
 'H: kappa b': (add(kap, b), H), 'H: kappa^2/b': (add(mul(2, kap), mul(-1, b)), H), 'H: kappa^2/Y': (add(mul(2, kap), mul(-1, Y)), H),
 'H: kappa b^3/rho^3': (add(kap, mul(3, b), mul(-3, rho)), H), 'H: kappa b^2/l1^2': (add(kap, mul(2, b), mul(-2, l1)), H),
 'H: S small y: kappa b e2/Y': (add(kap, b, e2, mul(-1, Y)), H), 'H: S: kappa b^2/rho^2': (add(kap, mul(2, b), mul(-2, rho)), H),
 'H: S: k^(6/5) b/rho': (add((F(6, 5), F(0), F(0)), b, mul(-1, rho)), H),
 'tail: H << kappa b/Y': (H, add(kap, b, mul(-1, Y))), 'monotone tail: kappa b^3/Y^3 << kappa b/Y': (add(kap, mul(3, b), mul(-3, Y)), add(kap, b, mul(-1, Y))),
 'Gamma: kY*k/Y^2': (add(mul(2, kap), mul(-1, Y)), add((F(1, 6), F(0), F(0)), H)), 'Gamma: kY b^3/rho^4': (add(kap, Y, mul(3, b), mul(-4, rho)), add((F(1, 6), F(0), F(0)), H)),
 'Gamma: kY b^2/l1^4': (add(kap, Y, mul(2, b), mul(-4, l1)), add((F(1, 6), F(0), F(0)), H)), 'Gamma: kY rho': (add(kap, Y, rho), add((F(1, 6), F(0), F(0)), H)),
 'P: k^-eps rho Y^3H^2/(kb) << S': (add(mul(-1, eps), rho, mul(3, Y), mul(2, H), mul(-1, kap), mul(-1, b)), S),
 'P: k^-eps e2^2 rho b k Y << S': (add(mul(-1, eps), mul(2, e2), rho, b, kap, Y), S),
 'P: k^-eps e2^2 rho b h0^2 << S R_T (t=0)': (add(mul(-1, eps), mul(2, e2), rho, b, mul(2, b)), add(S, RT)),
 'P: feedback rho k b^2/Y^4 << 1': (add(rho, kap, mul(2, b), mul(-4, Y)), one),
 'P: R_T^(1/2) << Y^(-7/2)': (mul(F(-7, 2), Y), mul(F(1, 2), RT)),   # reversed below
 'f: kappa Y << b^2': (add(kap, Y), mul(2, b)), 'e: kappa Y^2 << b^3': (add(kap, mul(2, Y)), mul(3, b)),
}
bad = 0
for name, (l, r) in tests.items():
    d = tuple(x - y for x, y in zip(l, r))
    if name.startswith('P: R_T'): d = tuple(-x for x in d)
    v0, v1 = val(d, F(0)), val(d, F(1, 14)); vm = val(d, F(1, 14) - F(1, 1000))
    ok = ((v0 > 0 or (v0 == 0 and '<=' in name)) and vm > 0 and v1 >= 0)
    bad += (not ok)
    print(f"{'ok ' if ok else 'BAD'} {name:45s} margin at eta=0: {float(v0):.4f}, at eta->1/14: {float(v1):.4f}")
print('failed exponent tests:', bad)

# 2. The sum sigma in Lemma 2.
k = np.arange(3, 2000001, 2, dtype=float)
sig = np.sum(1 / (k**2 / np.sqrt(2) - k)) + 1.5 / (2 * 2e6)
print('sigma =', sig, ' (1-1/sqrt2)*sigma =', (1 - 1/np.sqrt(2)) * sig)

# 3. Identities for p with B(y) = (2 b/pi) arctan-type front: B = b*(2/pi)*atan(y/k).
rng = np.random.default_rng(1)
bb, kk = 0.7, 0.3
B = lambda y: bb * 2 / np.pi * np.arctan(y / kk); Yinv = lambda q: kk * np.tan(np.pi * q / (2 * bb))
P = lambda y: bb * 2 / np.pi * (y * np.arctan(y / kk) - kk / 2 * np.log(1 + (y / kk)**2))   # primitive of B
p = lambda y, th: (Yinv(th) - y) * th - (P(Yinv(th)) - P(y))
y, y2 = rng.normal(size=(2, 200000)) * 2; Z, Z2 = rng.normal(size=(2, 200000)) * 2; s = y2 - y
lhs = (Z - y) * (B(Z) - B(Z2)) - ((P(Z) - P(y)) - (P(Z + s) - P(y + s))) - (p(y, B(Z)) - p(y2, B(Z2)))
rhs = P(Z + s) - P(Z2) - B(Z2) * (Z + s - Z2)
print('identity error', np.max(np.abs(lhs - rhs)), ' min of right side', rhs.min())

# 4. Transport formula: B(y,t) = b*(2/pi)*atan(y/k(t)), k' = -lam k + kap (exact solution of B_t - lam y B_y + kap Lam B = 0).
lam, kap_ = 0.8, 0.05
def pt(y, th, kt): 
    Yi = kt * np.tan(np.pi * th / (2 * bb)); Pr = lambda v: bb * 2 / np.pi * (v * np.arctan(v / kt) - kt / 2 * np.log(1 + (v / kt)**2))
    return (Yi - y) * th - (Pr(Yi) - Pr(y))
LamB = lambda v, kt: bb * 2 / np.pi * v / (v**2 + kt**2)              # Lam of (2/pi) atan(y/k) is (2/pi) y/(y^2+k^2)
for _ in range(3):
    y0, th0, u2, Lth = rng.normal(), rng.uniform(-.6, .6), rng.normal(), rng.normal(); h = 1e-5; k0 = 0.3
    num = (pt(y0 + h*u2, th0 - h*kap_*Lth, k0 + h*(-lam*k0 + kap_)) - pt(y0 - h*u2, th0 + h*kap_*Lth, k0 - h*(-lam*k0 + kap_))) / (2*h)
    Zz = k0 * np.tan(np.pi * th0 / (2 * bb)); w = th0 - bb * 2 / np.pi * np.arctan(y0 / k0)
    IL = bb / np.pi * np.log((Zz**2 + k0**2) / (y0**2 + k0**2))        # int_y^Z Lam B
    print('D_t p numeric %.8f formula %.8f' % (num, -lam*pt(y0, th0, k0) - w*(u2 + lam*y0) - kap_*((Zz - y0)*Lth - IL)))
