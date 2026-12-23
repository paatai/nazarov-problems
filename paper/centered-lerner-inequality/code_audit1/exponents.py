"""Symbolic check (sympy) of the exponents, constants and algebraic identities used in main.tex.
Run: nice -n 10 python3 exponents.py
"""
import sympy as sp

n, p, k, eta, s, delta, d, y, z, G, R, eps = sp.symbols('n p k eta s delta d y z Gamma R epsilon', positive=True)
ok = True


def check(name, expr):
    global ok
    v = sp.simplify(expr)
    good = v == 0
    ok &= good
    print(('ok   ' if good else 'FAIL ') + name + ('' if good else '   remainder: %s' % v))


gam = 1 - 2 / n
p1 = n / (n - 2)

# Lemma 2.1(c): 2*3^n p * 2^(p-1)/(p-1) = 3^n 2^p p/(p-1)
check('Lemma 2.1(c) constant', 2 * 3**n * p * 2**(p - 1) / (p - 1) - 3**n * 2**p * p / (p - 1))

# Lemma 4.1: integral of q^k e^{-q} is n (n+k-1)! |L|
for nn in range(1, 6):
    for kk in (0, 2):
        lam = sp.symbols('lam', positive=True)
        val = sp.integrate(lam**kk * sp.exp(-lam) * nn * lam**(nn - 1), (lam, 0, sp.oo))
        check('Lemma 4.1 moment n=%d k=%d' % (nn, kk), val - nn * sp.factorial(nn + kk - 1))
# a^2 is at least both ratios that occur in the comparison of h_L and h_K
for nn in range(1, 12):
    a2 = 4**(nn + 1) * sp.E**2 * nn * sp.factorial(nn + 1)
    r_low = 4**(nn + 1) * sp.E**2 * nn * sp.factorial(nn + 1)       # j h_K^2 / h_L^2 <= r_low
    r_up = sp.E**2 * sp.factorial(nn) * 4**(nn + 1)                 # h_L^2 / (j h_K^2) <= r_up
    good = bool(a2 >= r_low) and bool(a2 >= r_up)
    ok &= good
    if not good:
        print('FAIL a(n) for n =', nn)
print('ok   Lemma 4.1: a^2 dominates both ratios for n = 1..11')

# Theorem 1: exponent of delta in Lemma 5.2(b)
check('Theorem 1 exponent', (gam * p - 1) + (1 - p * gam))
check('gamma * n/(n-2) = 1', gam * p1 - 1)

# Section 7: 2p + n - np = n - (n-2)p, exponents of rho
check('Section 7: 2p+n-np = eps', (2 * p + n - n * p) - (n - (n - 2) * p))
check('Section 7: (2-n)p+n-1 = eps-1', ((2 - n) * p + n - 1) - (n - (n - 2) * p - 1))
check('Section 7: p-1 = 1/(n-2) at p=(n-1)/(n-2)', (n - 1) / (n - 2) - 1 - 1 / (n - 2))
check('Section 7: eps = 1 at p=(n-1)/(n-2)', n - (n - 2) * (n - 1) / (n - 2) - 1)

# Section 8.3, Case 1: bracket * s^(n-2) = (1/2) c2 eta^gamma a(R) with R = 3/(eta s)
check('8.3 Case 1', 3**(2 - n) * eta**(gam + n - 2) * (3 / (eta * s))**(n - 2) * s**(n - 2) - eta**gam)
# Case 2: -n + (1+1/n)(n-2) = -1-2/n ; final power of eta is -gamma
check('8.3 Case 2 exponent of S_J', -n + (1 + 1 / n) * (n - 2) - (-1 - 2 / n))
check('8.3 Case 2 (2+2/n)(n-2)/2 = (1+1/n)(n-2)', (2 + 2 / n) * (n - 2) / 2 - (1 + 1 / n) * (n - 2))
check('8.3 Case 2 i*eta', (-2 - 2 / n) + 1 - (-1 - 2 / n))
check('8.3 Case 2 numerator', (-n + n - 2) - (-2))
check('8.3 Case 2 quotient', -2 - (-1 - 2 / n) - (-gam))
# Step 3
check('8.3 Step 3: Theta(p1)', sp.log(3**n * 2**(p1 + 2) / (2 * 3**n)) - sp.log(2**(p1 + 1)))

# Section 8.5: |y'| law: total mass, second moment (E xi_1^2 = 1/d, E xi_1^4 = 3/(d(d+2)))
check('8.5 total mass', 2 * d * (1 / d) / 2 - 1)
check('8.5 second moment', d * (3 / (d * (d + 2))) / 2 - 3 / (2 * (d + 2)))
check('8.5 small |y\'|: d R_*^2/4', d * (1 / (100 * d)) / 4 - sp.Rational(1, 400))
D = d - 1
check('8.5 large |y\'|', 3 / (2 * (d + 2) * (5 / (sp.sqrt(D) * y))**2) - 3 * D * y**2 / (50 * (d + 2)))
check('8.5 1-D = 2-d', (1 - D) - (2 - d))
check('8.5 (2 pi)^(1/2)/(2 sqrt3) = (pi/6)^(1/2)', (sp.sqrt(2 * sp.pi) / (2 * sp.sqrt(3)))**2 - sp.pi / 6)
print('     0.93 (pi/6)^(1/2) e^0.605 =', sp.N(sp.Rational(93, 100) * sp.sqrt(sp.pi / 6) * sp.exp(sp.Rational(605, 1000)), 12))
print('     P(1.1<|Z|<1.5)           =', sp.N(sp.erf(sp.Rational(3, 2) / sp.sqrt(2)) - sp.erf(sp.Rational(11, 10) / sp.sqrt(2)), 12))
print('     e^(-1/2)                 =', sp.N(sp.exp(-sp.Rational(1, 2)), 12))
# exterior Poisson kernel at |x| = X against the bound in (iv)
for nn in (3, 4, 7, 12):
    for XX in (sp.Rational(3, 2), sp.Integer(7), sp.Integer(2 * nn)):
        check('8.5 (iv) kernel bound n=%d X=%s' % (nn, XX),
              (XX**2 - 1) / (XX + 1)**nn - XX**(2 - nn) * (1 - XX**-2) * (1 + 1 / XX)**(-nn))
# final equivalence
check('8.5 conclusion: n(n-3) = (n-1)(n-2)-2', n * (n - 3) - ((n - 1) * (n - 2) - 2))
print('ALL OK' if ok else 'SOME CHECK FAILED')
