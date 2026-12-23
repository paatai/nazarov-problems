# Curated by Paata Ivanisvili
# Exact rational bounds for the spectral estimate (Lemma 5 of constructor_A.md): -l_m(M^2) <= Theta_m * int V_phi, for m = 1, 2, 4, 8.
# phi = sum a_j Hhat_j (j odd), M = sum a_j lambda_{3j} Hhat_j(s), int V_phi = sum c_j a_j^2, c_j = 9j(j+m)/(3m+1) - lambda_{3j}^2.
from fractions import Fraction as Fr
from math import factorial, isqrt, pi
import sympy as sp
def poch(a, k):
    r = Fr(1)
    for i in range(k): r *= a+i
    return r
def dfact(k): return 1 if k <= 0 else k*dfact(k-2)
def lam(m, k):                                   # |P_k'(0)|, dimension d = 3m+2, k odd
    n = 3*m+1
    if m == 1: return Fr(2*dfact(k), dfact(k+1))
    r = Fr(dfact(n-2))
    for l in range(1, (n-3)//2+1): r /= k+2*l
    return r
def c(m, j): return Fr(9*j*(j+m), 3*m+1)-lam(m, 3*j)**2
def h2(m, j, i):                                 # square of the coefficient of s^i in the normalized Gegenbauer polynomial, parameter m/2
    a = Fr(m, 2); co = Fr(2**i)*poch(a, (j+i)//2)/(factorial(i)*factorial((j-i)//2)); nr = a/(j+a)*poch(Fr(m), j)/factorial(j)
    return co*co/nr
def up(x):                                       # rational upper bound of sqrt(x)
    D = 10**12; return Fr(isqrt(int(x*D*D))+1, D)
def l(m, k): return poch(Fr(-m, 2), k)/poch(Fr(1, 2), k)
# m = 1: trace bound with int_0^1 P_j^2/s^2 ds = 1 (j odd)
t1 = [(2*j+1)*lam(1, 3*j)**2/c(1, j) for j in range(1, 60, 2)]
print('m=1: first term', t1[0], ' sum of 30 terms %.6f' % float(sum(t1)), ' bound 3/7+(32/27)(pi^2/8-1) = %.4f' % (3/7+32/27*(pi**2/8-1)), ' terms <= 32/(27 j^2):', all(t1[i] <= Fr(32, 27*(2*i+1)**2) for i in range(1, 30)))
t2 = [2*lam(2, 3*j)**2*(j+1)**2/c(2, j) for j in range(1, 60, 2)]
print('m=2: first term', t2[0], ' sum of 30 terms %.6f' % float(sum(t2)), ' terms <= 4.7/(j+1)^4:', all(t2[i] <= Fr(47, 10*(2*i+2)**4) for i in range(1, 30)))
x = sp.symbols('x')
for m, J in ((4, 21), (8, 41)):
    N = {}
    for i in range(1, m, 2):
        js = [j for j in range(1, J+1, 2) if j >= i]; g = [h2(m, j, i)*lam(m, 3*j)**2/c(m, j) for j in js]
        # tail: j^3 g_j decreasing for j >= J (c_j is increasing); then sum_{j>J} g_j <= J g_J/4
        j = x+J
        num = (j+2)**3*(j+i+m)**2*(2*j+m+4)*(j+1)*(j+2)*((3*j+2)*(3*j+4)*(3*j+6))**2
        den = j**3*(j-i+2)**2*(2*j+m)*(j+m)*(j+m+1)*((3*j+3*m)*(3*j+3*m+2)*(3*j+3*m+4))**2
        ok = all(q >= 0 for q in sp.Poly(sp.expand(den-num), x).all_coeffs())
        N[i] = up(sum(g)+J*g[-1]/4)
        print('m=%d i=%d: N_i <= %.6f, tail part %.1e, tail monotone: %s, first terms %s' % (m, i, float(N[i]), float(J*g[-1]/4), ok, ' '.join('%.3e' % float(y) for y in g[:4])))
    T = sum(abs(l(m, (i+k)//2))*N[i]*N[k] for i in N for k in N)
    print('m=%d: Theta_m <= %.5f ;  first term %s' % (m, float(T), m*h2(m, 1, 1)*lam(m, 3)**2/c(m, 1)), ' l_m on s^(2k):', [str(l(m, k)) for k in range(m//2+1)])
