# Curated by Paata Ivanisvili
"""Exact (rational) checks of the harmonic analysis in constructor_A.md, Section 3, and of (Q1):
(1) -Delta z^{-a} = 2a(n-3-2a) z^{-a-1} - 2a(n-2-2a) z^{-a} for zonal functions, z = 1-t^2, a = 1/2, 3/2 (symbolically);
(2) Taylor coefficients of K1/c_n, K2/c_n: positive for m >= 1, n >= 10; bounds n(3/2)_m/m!, 3n^2(5/2)_m/m!;
(3) lambda_k = P_k(0) (Gegenbauer polynomial of dimension n, normalized by P_k(1) = 1);
(4) E_k lambda_k^2 = Funk-Hecke multiplier of K1, E_k^2 lambda_k^2 = that of K2 (numerically, 30 digits);
(5) E_k lambda_k^2 is decreasing in even k >= 4 and n^3 E_4 lambda_4^2 is bounded, n >= 8."""
from fractions import Fraction as F
import sympy as sp, mpmath as mp
t = sp.symbols('t'); z = 1-t**2; ok = True
for N in (7, 10, 23):
    for a in (sp.Rational(1, 2), sp.Rational(3, 2)):
        q = z**(-a); lap = z*sp.diff(q, t, 2)-(N-1)*t*sp.diff(q, t); ok &= sp.simplify((-lap-2*a*(N-3-2*a)*z**(-a-1)+2*a*(N-2-2*a)*z**(-a))*z**(a+1)) == 0
print("(1)", ok)
def poch(x, m):
    r = F(1)
    for i in range(m): r *= x+i
    return r
def fac(m): return poch(F(1), m)
bad = 0
for N in range(10, 121):
    for m in range(1, 60):
        A, B, C = poch(F(1, 2), m)/fac(m), poch(F(3, 2), m)/fac(m), poch(F(5, 2), m)/fac(m); q1 = (N-4)*B-(N-3)*A; q2 = 3*(N-4)*(N-6)*C-(N-4)*(4*N-18)*B+(N-3)**2*A
        bad += not (0 < q1 <= N*B and 0 < q2 <= 3*N*N*C)
print("(2) violations:", bad)
def lam(k, N):
    r = F((-1)**(k//2))
    for i in range(1, k, 2): r *= i
    for i in range(N-1, N+k-2, 2): r /= i
    return r
def P0(k, N):                                       # value at 0 by the three term recurrence (k+N-2) P_{k+1} = (2k+N-2) t P_k - k P_{k-1}
    p, c = F(1), F(0)
    for j in range(1, k): p, c = c, -F(j)*p/(j+N-2)
    return c if k else p
print("(3)", all(lam(k, N) == P0(k, N) for N in range(3, 30) for k in range(2, 30, 2)))
mp.mp.dps = 30
def P(k, N, x):
    p, c = mp.mpf(1), x
    for j in range(1, k): p, c = c, ((2*j+N-2)*x*c-j*p)/(j+N-2)
    return c if k else p
err = 0
for N in (10, 13, 20):
    w = lambda x: (1-x*x)**(mp.mpf(N-3)/2); W = mp.quad(w, [-1, 0, 1]); cn = W/mp.quad(lambda x: (1-x*x)**(mp.mpf(N-4)/2), [-1, 0, 1])
    K1 = lambda x: cn*((N-4)*(1-x*x)**mp.mpf(-1.5)-(N-3)*(1-x*x)**mp.mpf(-.5)); K2 = lambda x: cn*(3*(N-4)*(N-6)*(1-x*x)**mp.mpf(-2.5)-(N-4)*(4*N-18)*(1-x*x)**mp.mpf(-1.5)+(N-3)**2*(1-x*x)**mp.mpf(-.5))
    for k in (0, 2, 4, 6, 8):
        E = k*(k+N-2); L = mp.mpf(lam(k, N).numerator)/lam(k, N).denominator if k else mp.mpf(1)
        for K, v in ((K1, E*L**2), (K2, E*E*L**2)): err = max(err, abs(mp.quad(lambda x: K(x)*P(k, N, x)*w(x), [-1, -.5, 0, .5, 1])/W-v))
print("(4) max error %.1e" % float(err))
dec = all(k*(k+N-2)*lam(k, N)**2 > (k+2)*(k+N)*lam(k+2, N)**2 for N in range(8, 200) for k in range(4, 80, 2)); print("(5) decreasing:", dec, " max n^3 E_4 lam_4^2 = %.2f" % max(float(N**3*4*(N+2)*lam(4, N)**2) for N in range(8, 2000)), " limit 36")
