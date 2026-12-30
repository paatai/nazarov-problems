# Curated by Paata Ivanisvili
# Exact checks of the formulas in the paper (evidence only; every formula can be verified by hand).
# Usage: python3 check_identities.py        (sympy; about 10 seconds)
import itertools
import sympy as sp

print('Curated by Paata Ivanisvili')
X, Y, Z, s, S, gam, p = sp.symbols('X Y Z s S gamma p')
R = sp.Rational
ok = lambda name, e: print(f'{name}: {"ok" if sp.simplify(sp.expand(e)) == 0 else "FALSE"}')

# (2.1), (2.2)
x = [(X+Y+Z)/2, (X-Y-Z)/2, (-X+Y-Z)/2, (-X-Y+Z)/2]
pi = (X**2-Y**2)*(X**2-Z**2)*(Y**2-Z**2)
ok('(2.1) trace', sum(x)); ok('(2.1) norm', sum(t**2 for t in x)-(X**2+Y**2+Z**2))
prod = 1
for i, j in itertools.combinations(range(4), 2):
    prod *= x[i]-x[j]
ok('(2.2)', prod-pi)
ok('pi is harmonic', sum(sp.diff(pi, v, 2) for v in (X, Y, Z)))

# (3.6), (3.7), (3.8) for X > Y > Z >= 0
U = lambda a, b, c=1: (a**2-b**2)*(a**3-c*b**3)*b**2           # Upsilon(a, b) for a > b >= 0
Us = U(X, Y)+U(Y, Z)-U(X, Z)
D = X**2-Z**2
Q = sum(Y**(4-k)*Z**k for k in range(5))
Q1 = R(1, 144)*((3*Y+Z)**4+(Y+3*Z)**4)+R(1, 24)*(Y+Z)**4+R(2, 9)*(Y**4+Z**4)
ok('(3.6)', sp.numer(sp.together(X-Us/pi-Y**2*Z**2/((X+Y)*D)-Q/((Y+Z)*D))))
ok('(3.7)', Q-Q1-R(1, 6)*(Y**4+Z**4))
S38 = ((Y+Z)**4+(Y-Z)**4)/(12*(X+Y)*D)+(Y**4+Z**4)/(6*(X+Y)*(X+Z)*(Y+Z))+Q1/((Y+Z)*D)
ok('(3.8)', sp.numer(sp.together(X-Us/pi-S38)))

# Lemma 3.9: the integral over zeta (I12 = 11/12 I10, I14 = 143/168 I10; S = sin^2(2 theta)) and J
ok('integral over zeta', S*R(143, 168)/4+1-3*R(11, 12)+2*R(143, 168)-(143*S-32)/672)
b = (1-2*p**2)**2*(572*p**2*(1-p**2)-32)
h = 1/sp.sqrt(2)
J1 = sp.integrate(sp.expand(p**2*(1-p**2)*b), (p, 0, h)); J2 = sp.integrate(sp.expand((1-p**2)**2*b), (p, h, 1))
ok('J1', J1-187*sp.sqrt(2)/315); ok('J2', J2-(53*sp.sqrt(2)/63-R(64, 63)))
print('J =', sp.simplify(J1-J2), '=', sp.N(J1-J2, 12))

# Lemma 4.1: sin^5 is annihilated by (d^2+1)(d^2+9)(d^2+25)
t = sp.symbols('t'); f = sp.sin(t)**5
for k in (1, 9, 25):
    f = sp.diff(f, t, 2)+k*f
ok('(d^2+1)(d^2+9)(d^2+25) sin^5', sp.expand(f.rewrite(sp.exp)))

# Section 7, remark (1): other choices X - gamma Y^3/X^2
Ug = U(X, Y, gam)+U(Y, Z, gam)-U(X, Z, gam)
Sg = ((Y+Z)**4+(Y-Z)**4)/(12*(X+Y)*D)+(Y**4+Z**4)/(6*(X+Y)*(X+Z)*(Y+Z))+(gam*Q-(Y**4+Z**4)/6)/((Y+Z)*D)
ok('remark (1), sum', sp.numer(sp.together(X-Ug/pi-Sg)))
a = (3+sp.sqrt(5))/2
ok('remark (1), gamma = 2/5', R(2, 5)*Q-(Y**4+Z**4)/6-((a*Y+Z)**4+(Y+a*Z)**4)/(30*a**2))
print('remark (1), largest gamma with positive mean value:', sp.N(J1/J2, 8))
