# Curated by Paata Ivanisvili
"""Check of the mechanism of Section 7 of constructor_A3.md on two local functionals with known variance.

nu(T) = mean density of the functional for g(y) + T cos(y_1 + phi), averaged over phi; nu(T) = sum_q b_q T^q / (2^q ((q/2)!)^2),
so b_2 = 4 [T^2] nu, b_4 = 64 [T^4] nu.  Stationary phase in Lemma 7.1 gives for the sphere
    Var J_4 = b_4^2 n^2 log n (1+o(1))        (lengths scaled by n),
and b_2 = 0 (second order cancellation).  Known: nodal length 1/32 (Wigman), critical points 1/(27 pi^2) (Cammarota-Wigman)."""
import sympy as sp

# --- nodal length: density at the phase a:  phi(T cos a) * E|(T sin a, 0) + N(0, I/2)|, Rice mean = sqrt(pi)/2 * 1F1(-1/2; 1; -T^2 sin^2 a)
T, a = sp.symbols('T a', real=True)
z = -T ** 2 * sp.sin(a) ** 2
F = 1 + sum(sp.rf(sp.Rational(-1, 2), k) * z ** k / sp.factorial(k) ** 2 for k in range(1, 4))
dens = sp.series(sp.exp(-T ** 2 * sp.cos(a) ** 2 / 2), T, 0, 7).removeO() * F / sp.sqrt(2 * sp.pi) * sp.sqrt(sp.pi) / 2
c = [sp.simplify(sp.integrate(sp.expand(dens).coeff(T, q), (a, 0, 2 * sp.pi)) / (2 * sp.pi)) for q in (0, 2, 4, 6)]
print("nodal length: nu(0) =", c[0], " b_2 =", 4 * c[1], " b_4 =", sp.simplify(64 * c[2]), " b_4^2 =", sp.simplify((64 * c[2]) ** 2),
      " b_6 =", sp.simplify(2 ** 6 * 36 * c[3]))

# --- critical points: density at the phase a: (1/pi) exp(-T^2 sin^2 a) * A(T cos a), A(t) = E|(g11 - t) g22 - g12^2| = a0 + a2 t^2 + a4 t^4 + ...
# Cameron-Martin: a2 = E[|D| (W^2 - 3)]/2, a4 = E[|D| (W^4 - 18 W^2 + 27)]/24, W = 3 g11 - g22 (variance 3).
# With g11, g22 = p/2 +- q/sqrt 8, g12 = z/sqrt 8 (p, q, z standard), s = q^2 + z^2: D = (2 p^2 - s)/8, means over the angle
# of (q, z): W^2 -> p^2 + s, W^4 -> p^4 + 6 p^2 s + 3 s^2/2.
p, s = sp.symbols('p s', positive=True)


def E(poly):
    """E[|2p^2 - s|/8 * poly(p, s)], s exponential with mean 2"""
    w = sp.exp(-s / 2) / 2
    I1 = sp.integrate(sp.expand((2 * p ** 2 - s) * poly) * w, (s, 0, 2 * p ** 2))
    I2 = sp.integrate(sp.expand((s - 2 * p ** 2) * poly) * w, (s, 2 * p ** 2, sp.oo))
    g = sp.expand(sp.simplify(I1 + I2)) * sp.exp(-p ** 2 / 2)
    return sp.simplify(2 * sp.integrate(sp.expand(g), (p, 0, sp.oo)) / sp.sqrt(2 * sp.pi) / 8)


W2, W4 = p ** 2 + s, p ** 4 + 6 * p ** 2 * s + sp.Rational(3, 2) * s ** 2
a0, a2, a4 = E(sp.Integer(1)), E(W2 - 3) / 2, E(W4 - 18 * W2 + 27) / 24
b2 = sp.simplify(4 / sp.pi * (a2 - a0) / 2)
b4 = sp.simplify(64 / sp.pi * (3 * a0 / 16 - a2 / 8 + 3 * a4 / 8))
print("critical points: a0 =", a0, " a2 =", a2, " a4 =", a4, " b_2 =", b2, " b_4 =", b4, " b_4^2 =", sp.simplify(b4 ** 2), " known: 1/(27 pi^2)")
