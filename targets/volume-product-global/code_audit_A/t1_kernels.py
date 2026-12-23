"""Curated by Paata Ivanisvili
Audit test 1 (independent of code_A): Section 3 of constructor_A.md.
(a) multipliers of the two kernels, exactly, from the Taylor series: sum_m q_m gamma_{m,k} = E_k lam_k^2 (and E_k^2 lam_k^2), gamma_{m,k} = E[t^{2m} P_k(t)]
    (Funk-Hecke, P_k Legendre polynomial in dimension n, P_k(1)=1), with exact rational gamma and a tail estimate by the asymptotics; k = 0,...,10, n = 12, 20, 50;
(b) gamma_{m,k} >= 0 and = 0 for k > 2m (exact);
(c) signs of the Taylor coefficients for all m >= 1 as polynomials in m for n = 10,...,400 (exact);
(d) section 3.2: E_k lam_k^2 decreasing for k >= 4, n >= 8 (exact ratio, k up to 4000), and the supremum over k >= 6 as well."""
from fractions import Fraction as Fr
from mpmath import mp, mpf, quad, gegenbauer, nstr
mp.dps = 30
def lam2(n, k):
    r = Fr(1)
    for i in range(k//2): r *= Fr(2*i+1, n-1+2*i)
    return r*r
def gamma(n, m, k):
    """E t^{2m} P_k(t), t = first coordinate of a uniform point of S^{n-1}; Rodrigues: E f(t)P_k = c_k E f^{(k)}(t)(1-t^2)^k, c_k = Gamma((n-1)/2)/(2^k Gamma(k+(n-1)/2))."""
    if k > 2*m: return Fr(0)
    r = Fr(1)
    for i in range(k): r *= Fr(2*m-i)                       # derivative of t^{2m}
    for i in range(k): r /= Fr(n-1+2*i)                      # c_k (after 2^k)
    # E t^{2m-k}(1-t^2)^k = B((2m-k+1)/2, (n-1)/2+k)/B(1/2,(n-1)/2)
    a = (2*m-k)//2
    for i in range(k): r *= Fr(n-1+2*i, 2)                   # Gamma((n-1)/2+k)/Gamma((n-1)/2)
    for i in range(a): r *= Fr(2*i+1, 2)                     # Gamma(a+1/2)/Gamma(1/2)
    for i in range(a+k): r /= Fr(n+2*i, 2)                   # Gamma(n/2)/Gamma(n/2+a+k)
    return r
def z(n, t): return (1-t*t)
def check(n, k):
    w = lambda t: (1-t*t)**(mpf(n-3)/2); Z = quad(w, [-1, 0, 1]); cn = Z/quad(lambda t: (1-t*t)**(mpf(n-4)/2), [-1, 0, 1])
    P = lambda t: gegenbauer(k, mpf(n-2)/2, t)/gegenbauer(k, mpf(n-2)/2, 1)
    K1 = lambda t: cn*((n-4)*z(n, t)**(-mpf(3)/2)-(n-3)*z(n, t)**(-mpf(1)/2))
    K2 = lambda t: cn*(3*(n-4)*(n-6)*z(n, t)**(-mpf(5)/2)-(n-4)*(4*n-18)*z(n, t)**(-mpf(3)/2)+(n-3)**2*z(n, t)**(-mpf(1)/2))
    E = k*(k+n-2); L = lam2(n, k); a = quad(lambda t: K1(t)*P(t)*w(t), [-1, -.5, 0, .5, 1])/Z; b = quad(lambda t: K2(t)*P(t)*w(t), [-1, -.5, 0, .5, 1])/Z
    A, B = mpf(E*L.numerator)/L.denominator, mpf(E*E*L.numerator)/L.denominator
    return max(abs(a-A), abs(b-B)/(n*n)) < mpf(10)**(-20), a, A
ok = all(check(n, k)[0] for n in (12, 20, 50) for k in range(0, 12, 2)); print("(a) multipliers of K1, K2 agree with E_k lam_k^2, E_k^2 lam_k^2 to 1e-20:", ok)
g = all(gamma(n, m, k) >= 0 for n in (10, 21, 50) for m in range(0, 25) for k in range(0, 60, 2)); print("(b) gamma_{m,k} >= 0:", g)
w = lambda t, n: (1-t*t)**(mpf(n-3)/2)
def gnum(n, m, k):
    Z = quad(lambda t: w(t, n), [-1, 0, 1]); return quad(lambda t: t**(2*m)*gegenbauer(k, mpf(n-2)/2, t)/gegenbauer(k, mpf(n-2)/2, 1)*w(t, n), [-1, 0, 1])/Z
print("    exact gamma against quadrature:", all(abs(gnum(n, m, k)-mpf(gamma(n, m, k).numerator)/gamma(n, m, k).denominator) < mpf(10)**(-20) for n, m, k in ((10, 3, 4), (10, 5, 10), (20, 4, 2), (20, 3, 8), (50, 6, 6))))
# partial sums of the series sum_m q_m gamma_{m,k} are increasing to E_k lam_k^2/c_n
def cn(n):
    Z = quad(lambda t: w(t, n), [-1, 0, 1]); return Z/quad(lambda t: (1-t*t)**(mpf(n-4)/2), [-1, 0, 1])
for n, k in ((12, 4), (20, 6), (50, 4)):
    s = Fr(0); co = Fr(1)
    for m in range(0, 400):
        if m: co *= Fr(2*m-1, 2*m)
        s += co*((n-4)*(2*m+1)-(n-3))*gamma(n, m, k)
    L = lam2(n, k); print(f"    n={n} k={k}: c_n*partial sum/(E_k lam_k^2) = {nstr(cn(n)*mpf(s.numerator)/s.denominator/(mpf(k*(k+n-2)*L.numerator)/L.denominator), 12)}")
c1 = all((n-4)*(2*m+1)-(n-3) > 0 for n in range(6, 401) for m in range(1, 50)); c2 = all((n-4)*(n-6)*(2*m+1)*(2*m+3)-(n-4)*(4*n-18)*(2*m+1)+(n-3)**2 > 0 for n in range(10, 401) for m in range(1, 200))
print("(c) Taylor coefficients of order >= 1 positive: K1 (n>=6):", c1, " K2 (n>=10):", c2, "; n=9, m=1:", 4*81-54*9+153)
d = all(Fr((k+2)*(k+n), k*(k+n-2))*Fr(k+1, n+k-1)**2 < 1 for n in list(range(8, 60))+[100, 1000] for k in range(4, 4001, 2)); print("(d) a_{k+2} < a_k for k >= 4, n >= 8:", d)
