"""Theorem 4 (theta_0 = pi/3, N = 3): alpha_n = b + 2c cos(pi n/3).  Exact verification of the formulas of the proof.
B = b^2, C = c^2.  det(E - J_Y(0)) = F(E) - 2 Pi, Pi = p_0 p_1 p_2."""
import sympy as sp
b, c, E, B, C, t = sp.symbols('b c E B C t')
al = {n: sp.expand(b + 2 * c * sp.cos(sp.pi * sp.Rational(n, 3))) for n in range(6)}
A = lambda k: al[k % 6]
P2 = [sp.expand((1 - A(2 * n - 3)) * (1 - A(2 * n - 2) ** 2) * (1 + A(2 * n - 1))) for n in range(3)]
Q = [sp.expand((1 - A(2 * n - 1)) * A(2 * n) - (1 + A(2 * n - 1)) * A(2 * n - 2)) for n in range(3)]
F = sp.expand((E - Q[0]) * (E - Q[1]) * (E - Q[2]) - P2[1] * (E - Q[2]) - P2[2] * (E - Q[0]) - P2[0] * (E - Q[1]))
Fclaim = E ** 3 + 6 * (B + C) * E ** 2 + 3 * (B - C + 1) * (3 * B - 3 * C - 1) * E + 2 * (B ** 3 - 6 * B ** 2 * C + 6 * B ** 2 + 9 * B * C ** 2 - 18 * B * C - 3 * B - 4 * C ** 3 - 12 * C)
assert sp.expand(F - Fclaim.subs({B: b ** 2, C: c ** 2})) == 0
Pi2 = (1 - (b + c) ** 2) ** 2 * (1 - (b - c) ** 2) ** 2 * (1 - (b + 2 * c) ** 2) * (1 - (b - 2 * c) ** 2)
assert sp.expand(P2[0] * P2[1] * P2[2] - Pi2) == 0
print('F(E) and Pi^2 verified')
r2 = (1 - B + C) ** 2 + 16 * B * C
assert sp.expand(sp.diff(Fclaim, E).subs(E, -2 * (B + C) + t) - 3 * (t ** 2 - r2)) == 0
print("F'(-2(B+C)+t) = 3(t^2 - r^2), r^2 = (1-B+C)^2 + 16BC")
Kpoly = sp.expand(Fclaim.subs(E, -2 * (B + C) - t) / 2 - t ** 3 / 2 - 0)
Kp = sp.expand((Fclaim.subs(E, -2 * (B + C) - t)).subs(t, t))
# F(E_*)/2 with t = r, t^2 = r2
FE = sp.expand(Fclaim.subs(E, -2 * (B + C) - t))
odd = sp.expand(FE.coeff(t, 3) * t * r2 + FE.coeff(t, 1) * t)
even = sp.expand(FE.coeff(t, 2) * r2 + FE.coeff(t, 0))
assert sp.expand(odd - 2 * t * r2) == 0
print('F(E_*)/2 = r^3 + ', sp.expand(even / 2))
Pi = (1 - 2 * (B + C) + (B - C) ** 2) * sp.sqrt(1 - 2 * (B + 4 * C) + (B - 4 * C) ** 2)
assert sp.expand((Pi ** 2).subs({B: b ** 2, C: c ** 2}) - Pi2) == 0
H = sp.sqrt(r2) ** 3 + even / 2 - Pi
print('H(B,0) =', sp.simplify(sp.expand(H.subs(C, 0) - ((1 - B) ** 2) ** sp.Rational(3, 2) + (1 - B) ** 2 * sp.sqrt((1 - B) ** 2))), '(polynomial part; r^3 and Pi both equal (1-B)^3)')
print('H(0,C): r = 1+C, Pi = (1-C)^2 (1-4C):', sp.expand((1 + C) ** 3 + (even / 2).subs(B, 0) - (1 - C) ** 2 * (1 - 4 * C)))
ser = sp.series(H.subs({B: t * B, C: t * C}), t, 0, 6).removeO()
for k in range(6):
    print('H, degree', k, ':', sp.factor(sp.expand(ser).coeff(t, k)))
