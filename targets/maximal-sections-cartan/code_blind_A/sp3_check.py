# Curated by Paata Ivanisvili
# Exact (symbolic) checks for blind_reconstruction_A4.md: the integrals (2.1), (4.3), the constants of Section 3, the functional Lambda,
# the constant in Corollary 5.2, Lemma 6.1, the two identities in Lemma 6.2 and the final numbers.
import sympy as sp

x, y, a, b = sp.symbols('x y a b', positive=True)
S, tau, xi, eta, xip, h, z = sp.symbols('S tau xi eta xip h z', real=True)
Q = sp.Rational
W = x * y * (a - x) * (a + y) * (b + x) * (b - y)


def dbl(g, X=a, Y=b):
    """integral of a rational function (denominator (x+y)^2 at most) over [0,X] x [0,Y]; the logarithms must cancel"""
    G = sp.integrate(sp.apart(sp.together(g), y), (y, 0, Y))
    H = sp.integrate(sp.expand(sp.expand_log(G, force=True)), (x, 0, X))
    H = sp.simplify(sp.expand_log(sp.expand(H), force=True))
    assert not H.has(sp.log)
    return H


zero = lambda e: sp.simplify(sp.expand(e)) == 0
ab = a * b
assert zero(dbl(W) - ab ** 3 * (a + 2 * b) * (2 * a + b) / 144)
assert zero(dbl(W / (x + y) ** 2) - ab ** 3 / 12)
assert zero(dbl(W * (x - y) / (x + y) ** 2) - ab ** 3 * (a - b) / 36)
assert zero(dbl(W * x * y / (x + y) ** 2) - ab ** 4 / 72)
print('(2.1): True')

w = x * y * (1 - x ** 2) * (1 - y ** 2)
J0, J2, J4 = [dbl(w * g, 1, 1) for g in ((x + y) ** 2, (x - y) ** 2, (x - y) ** 4 / (x + y) ** 2)]
assert (J0, J2, J4) == (Q(139, 1800), Q(11, 1800), Q(1, 600))
f = lambda t: (139 + 66 * t ** 2 - 9 * t ** 4) / Q(640)
assert zero(Q(45, 8) * (J0 / 2 + 3 * tau ** 2 * J2 - Q(3, 2) * tau ** 4 * J4) - f(tau))
sg = sp.symbols('sigma', real=True)
assert zero(f(tau) - f(sg) - (tau - sg) * sp.diff(f(sg), sg) - (tau - sg) ** 2 * (66 - 9 * (tau ** 2 + 2 * tau * sg + 3 * sg ** 2)) / 640)
print('Theta = nu_1 (139 + 66 tau^2 - 9 tau^4)/640 and its second difference: True')

# section function (2.2): first part
E, T, t, l = sp.symbols('E T t l', real=True)                    # E = cos eps
c1 = (z ** 6 / 384) * (a + 2 * b) * (2 * a + b) / 144 - (z ** 5 / 160) * (T ** 2 / 12 + l * T * (a - b) / 18 - l ** 2 * a * b / 18)
c2 = T ** 4 * z ** 4 / (1536 * a * b)
R2, R3 = sp.sqrt(2), sp.sqrt(3)
sub = {a: (E - R3 * S) / R2, b: (E + R3 * S) / R2, l: sp.sqrt(Q(3, 2)) * eta}
val = 3840 * (c1 + c2).subs(sub).subs(T, t + 2 * eta * S)
want = Q(5, 48) * (3 - 4 * S ** 2) * z ** 6 - (2 * t ** 2 + 4 * t * eta * S - eta ** 2 * (1 - 4 * S ** 2)) * z ** 5 + 5 * (t + 2 * eta * S) ** 4 * z ** 4 / (1 - 4 * S ** 2)
assert zero(sp.simplify((val - want).subs(E, sp.sqrt(1 - S ** 2))))
print('(2.2): True')

# Lambda
Lam = lambda e: (lambda s: sp.expand(s.coeff(S, 0) - Q(260, 729) * s.coeff(S, 2) + Q(8, 243) * s.coeff(S, 4)))(sp.expand(sp.series(e, S, 0, 5).removeO()))
s_ = sp.symbols('s')
assert zero(sp.series((3 * S - 4 * S ** 3) ** 2 / 9 + Q(8, 243) * (3 * S - 4 * S ** 3) ** 4, S, 0, 6).removeO() - S ** 2)
w2, w4, f2, f4 = sp.symbols('w2 w4 f2 f4')                       # [w]_2 = f2/9, [w]_4 = 8 f2/243 + f4/81
assert zero(-4 * f2 / 9 + Q(8, 3) * (8 * f2 / 243 + f4 / 81) - (-Q(260, 729) * f2 + Q(8, 243) * f4))
Aform = (1 - S ** 2) ** Q(-3, 2) * (Q(5, 48) * (3 - 4 * S ** 2) * z ** 2 + (1 - 4 * S ** 2) * eta ** 2 * z + 80 * S ** 4 * eta ** 4 / (1 - 4 * S ** 2))
assert zero(Lam(Aform) - Q(640, 2187) * (z + 3 * eta ** 2) ** 2)
print('Lambda(A_K) = C\' (640/2187) int z^4 xi^4: True')
u2 = (b - a) / 3
i0, i2, i4 = [sp.factor(dbl(W * g) / (ab * (a + b)) ** 3) for g in ((x + y) ** 2, (2 * u2 + x - y) ** 2, (2 * u2 + x - y) ** 4 / (x + y) ** 2)]
sym = lambda p, q, r, d: (p * (a ** 4 + b ** 4) + q * a * b * (a ** 2 + b ** 2) + r * a ** 2 * b ** 2) / (d * (a + b) ** 3)
assert zero(i0 - sym(10, 35, 49, 1800)) and zero(i2 - sym(10, 35, 9, 16200)) and zero(i4 - sym(190, -535, 771, 48600))
C = sp.sqrt(1 - S ** 2)
th = 90 * (i0 / (2 * R2) + Q(3, 2) * R2 * tau ** 2 * i2 - Q(3, 4) * R2 * tau ** 4 * i4)
th = sp.simplify(th.subs({a: (C - R3 * S) / R2, b: (C + R3 * S) / R2}))
ser = sp.expand(sp.series(th, S, 0, 5).removeO())
F = [ser.coeff(S, k) for k in range(5)]
assert zero(F[0] - f(tau)) and zero(F[1]) and zero(F[3])
assert zero(F[2] - (-7 + 342 * tau ** 2 - 483 * tau ** 4) / Q(1280)) and zero(F[4] - (53 - 1218 * tau ** 2 - 18743 * tau ** 4) / Q(5120))
assert zero(F[0] - Q(260, 729) * F[2] + Q(8, 243) * F[4] - Q(160, 729))
assert Q(1, 8) * Q(160, 729) * Q(8, 3) == Q(160, 2187) and Q(640, 2187) / 4 == Q(160, 2187)
print('(4.3), expansion of Theta_eps, Lambda(Theta_eps(1,tau)) = 160/729 for all tau: True')

# Corollary 5.2: c = -Lambda(N)
A0, J = sp.symbols('A0 J')
assert zero(-Lam((1 - S ** 2) ** Q(-3, 2) * (2 * h ** 2 * A0 * S ** 2 + 5 * J * S ** 4)) - Q(8, 729) * (56 * h ** 2 * A0 - 15 * J))
print('Corollary 5.2: True')

# Lemma 6.1, 6.2: with zeta = xi^2 - 3 eta^2, d/deta F(eta, xi) = F_eta + xi' F_xi
Z = xi ** 2 - 3 * eta ** 2
D = lambda e: sp.diff(e, eta) + xip * sp.diff(e, xi)
g = xi * xip + eta
# B-integrand, with h A0 = int eta z^5 inserted once in the term h^2 A0
B1 = 56 * h * eta * Z ** 5 + 15 * Z ** 4 * (16 * eta ** 4 - (2 * eta - h) ** 4)
B2 = 80 * h * eta * Z ** 5 + 120 * h * Z ** 4 * g * eta ** 2 - 15 * h ** 2 * Z ** 4 * ((h - 4 * eta) ** 2 + 8 * eta ** 2)
assert zero(B2 - B1 - 12 * h * D(Z ** 5 * eta ** 2))
assert zero(D(Z ** 6) - 12 * Z ** 5 * (g - 4 * eta))
s = eta / xi
assert zero(D(Z ** 5 * eta) - xi ** 2 * Z ** 4 * (1 - 33 * s ** 2 + 10 * xip * s))
assert zero(D(Z ** 5 * eta ** 3 / xi ** 2) - xi ** 2 * Z ** 4 * (3 * s ** 2 - 39 * s ** 4 + xip * (8 * s ** 3 + 6 * s ** 5)))
print('Lemmas 6.1, 6.2 (identities up to total derivatives): True')
q1 = lambda v: 33 * v ** 2 - 1 - 10 / sp.sqrt(3) * v
q2 = lambda v: 37 * v ** 2 - 3 - 8 / sp.sqrt(3) * v
assert q1(sp.sqrt(Q(2, 25))) > 0 and q2(sp.sqrt(Q(1, 7))) > 0
assert Q(2, 25) * Q(1, 7) * Q(25, 19) == Q(2, 133) and Q(2, 133) < Q(1, 64) and Q(2, 729) * Q(35, 4) == Q(35, 1458) < Q(1, 40)
print('numbers in Lemma 6.2, Proposition 6.3, Theorem 6.4: True')
