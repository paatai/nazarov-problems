"""Auditor 1: exact (sympy) checks of Proposition 3.4(a),(d),(e), the listed values in Lemma 3.1,
and the covariance identity of Remark 3.2.  Independent of the scripts in code/."""
import random
from sympy import (symbols, expand, simplify, binomial, legendre, sqrt, conjugate, I, pi, Rational,
                   Poly, integrate, cos, Integer, S)

s, t = symbols('s t')
x1, x2, x3 = symbols('x1 x2 x3')
n = (s**2 - t**2, I*(s**2 + t**2), 2*s*t)


def iota(Phi):
    return expand(Phi.subs({x1: n[0], x2: n[1], x3: n[2]}, simultaneous=True))


# (a) n(C^2) lies in the null cone
print("(a) q(n(s,t)) =", expand(n[0]**2 + n[1]**2 + n[2]**2))

# (e) normalization
ok_e = True
for m in range(0, 11):
    w, ws = x1 + I*x2, x1 - I*x2
    ok_e &= expand(iota(w**m) - (-2)**m * t**(2*m)) == 0
    ok_e &= expand(iota(ws**m) - 2**m * s**(2*m)) == 0
    ok_e &= expand(iota(x3**m) - 2**m * (s*t)**m) == 0
    r2 = x1**2 + x2**2 + x3**2
    # Z_m(x) = |x|^m P_m(x3/|x|), a polynomial since P_m has the parity of m
    Pm = Poly(legendre(m, symbols('y')), symbols('y'))
    Zm = sum(c * x3**k * r2**((m - k)//2) for (k,), c in Pm.terms())
    ok_e &= expand(iota(Zm) - binomial(2*m, m) * (s*t)**m) == 0
    # Z_m is harmonic
    ok_e &= expand(Zm.diff(x1, 2) + Zm.diff(x2, 2) + Zm.diff(x3, 2)) == 0
print("(e) iota(w^m), iota(w*^m), iota(x3^m), iota(Z_m) = binom(2m,m)(st)^m, Z_m harmonic, m<=10:", ok_e)

# (d) reality condition for random real homogeneous Phi of degree m <= 5
random.seed(1)
sb, tb = symbols('sb tb')        # stand-ins for conj(s), conj(t)
ok_d = True
for m in range(1, 6):
    for _ in range(3):
        Phi = sum(random.randint(-5, 5) * x1**i * x2**j * x3**(m - i - j)
                  for i in range(m + 1) for j in range(m + 1 - i))
        F = iota(Phi)
        lhs = expand(F.subs({s: -tb, t: sb}, simultaneous=True))
        # conj(F(s,t)) for real Phi: conjugate coefficients and replace s,t by sb,tb
        Fc = expand(sum(conjugate(c) * sb**a * tb**b for (a, b), c in Poly(F, s, t).terms()))
        ok_d &= expand(lhs - (-1)**m * Fc) == 0
print("(d) F(-conj t, conj s) = (-1)^m conj F(s,t), 15 random real Phi, m<=5:", ok_d)


# Lemma 3.1 listed values
def beta(k, l):
    P = lambda j: legendre(j, 0)
    return simplify(2*pi*k*l*(P(k + l - 2) - P(k - 1)*P(l - 1)))


listed = {(3, 3): 9*pi/4, (3, 5): -15*pi/4, (3, 7): 315*pi/64, (5, 5): 425*pi/64,
          (5, 7): -1155*pi/128, (7, 7): 6419*pi/512}
print("Lemma 3.1 listed values:", all(simplify(beta(k, l) - v) == 0 for (k, l), v in listed.items()))
ok_c = True
for a in range(0, 13):
    for b in range(0, 13):
        k, l = 2*a + 1, 2*b + 1
        br = binomial(2*a + 2*b, a + b) - binomial(2*a, a)*binomial(2*b, b)
        ok_c &= simplify(beta(k, l) - 2*pi*k*l*(-1)**(a + b)*br/4**(a + b)) == 0
        ok_c &= (br > 0) if (a >= 1 and b >= 1) else (br == 0)
print("Lemma 3.1(c) closed form and bracket sign, 0<=a,b<=12:", ok_c)

# Remark 3.2: E X^{2n} = binom(2n,n)/4^n for X = cos(alpha), alpha uniform; Cov = bracket/4^{a+b}
al = symbols('alpha')
mom = {j: integrate(cos(al)**(2*j), (al, 0, 2*pi)) / (2*pi) for j in range(0, 13)}
ok_m = all(simplify(mom[j] - binomial(2*j, j)/Integer(4)**j) == 0 for j in mom)
ok_cov = all(simplify(mom[a + b] - mom[a]*mom[b]
                      - (binomial(2*a + 2*b, a + b) - binomial(2*a, a)*binomial(2*b, b))/Integer(4)**(a + b)) == 0
             for a in range(0, 7) for b in range(0, 7))
print("Remark 3.2: moments E X^{2n} (n<=12):", ok_m, "; Cov(X^{2a},X^{2b}) = bracket/4^{a+b} (a,b<=6):", ok_cov)
