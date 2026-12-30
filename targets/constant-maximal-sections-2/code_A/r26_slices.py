# Curated by Paata Ivanisvili
# F_4 on a 26-dimensional subspace E of R^d (constructor_A9.md): the inequalities between moments for integrals over all slices.
# Exact rational arithmetic. The polynomials psi_1, psi_2, psi_3 and p_1,...,p_4 are those of maximal-sections-cartan/constructor_A5.md, code_A5/r26.py.
import sympy as sp
from sympy import Rational as R
z, et, tau = sp.symbols('z eta tau', positive=True); r = sp.symbols('r', nonnegative=True)
def ok(name, cond): print(('ok   ' if cond else 'FAIL ')+name); assert cond
def up(e):
    e = sp.sqrt(e); f = R(int(sp.floor(e*10**7))+1, 10**7); assert f**2 >= e**2; return f          # rational upper bound of a square root
psi2 = z**11*R(9, 2)*tau*(34*et-35*tau)+z**10*R(33, 5)*tau*(1892*et**3+1995*et**2*tau+1280*et*tau**2+364*tau**3)+176*z**9*et**2*tau*(86*et**3+105*et**2*tau+80*et*tau**2+28*tau**3)
psi3 = z**11*R(105, 8)*tau*(50*et+13*tau)+z**10*R(33, 4)*tau*(1204*et**3+1407*et**2*tau+1024*et*tau**2+392*tau**3) \
       -z**9*R(44, 3)*tau*(33390*et**5+48405*et**4*tau+38240*et**3*tau**2+17640*et**2*tau**3+4704*et*tau**4+560*tau**5)
# rho = density of S = -(coefficient of tau^2 in psi_1): 421 z^11 + 11286/5 z^10 eta^2 + 3168 z^9 eta^4
s0, s1, s2 = R(421), R(11286, 5), R(3168); S = s0+s1*r+s2*r**2
# (a) int z^k eta^(2i+2) <= 2/7((2i+1)/(k+1)+1/6) int z^(k+1) eta^(2i)
def qa(k, i): return R(2, 7)*(R(2*i+1, k+1)+R(1, 6))
q = [qa(10-i, i) for i in range(4)]; ok('moment ratios', q == [R(17, 231), R(2, 15), R(13, 63), R(25, 84)])
m1, m2 = q[0], q[0]*q[1]                                   # M_1 <= m1 M_0, M_2 <= m2 M_0
# int eta^2 rho <= kap1 int z^12
kap1 = s0*qa(11, 0)+s1*qa(10, 1)*qa(11, 0)+s2*qa(9, 2)*qa(10, 1)*qa(11, 0); th = kap1/(4*s0)
print('tau0^2 <= th * int z^12 / int z^11, th =', th, float(th))
# Borell's inequality for h = sqrt z, all dimensions n' >= 1:  g1(n') = prod (22+i)^2/((20+i)(24+i)), g2(n') = prod (22+i)^3/((18+i)(24+i)^2), i = 1..n'
n = sp.symbols('n', positive=True)
g1 = (21+n)*(22+n)/(21*22)*R(23*24)/((23+n)*(24+n)); g2 = (19+n)*(20+n)*(21+n)*(22+n)/R(19*20*21*22)*(R(23*24)/((23+n)*(24+n)))**2
def prod(f, N):
    o = R(1)
    for i in range(1, N+1): o *= f(i)
    return o
ok('telescoping products (n = 1..12)', all(g1.subs(n, N) == prod(lambda i: R((22+i)**2, (20+i)*(24+i)), N) and g2.subs(n, N) == prod(lambda i: R((22+i)**3, (18+i)*(24+i)**2), N) for N in range(1, 13)))
G1, G2 = sp.limit(g1, n, sp.oo), sp.limit(g2, n, sp.oo); ok('limits', G1 == R(92, 77) and G2 == R((23*24)**2, 19*20*21*22))
ok('every factor > 1, so the products are smaller than their limits', all((22+i)**2 > (20+i)*(24+i) for i in range(1, 50)) and sp.expand((22+n)**2-(20+n)*(24+n)) == 4 and sp.expand((22+n)**3-(18+n)*(24+n)**2) == 12*n+280)
Z10 = th*G1; Z9 = R(8, 105)*Z10; W9 = th**2*G2            # tau0^2 int z^10 <= Z10 M0;  tau0^2 int z^9 eta^2 <= Z9 M0;  tau0^4 int z^9 <= W9 M0
ok('int z^9 eta^2 <= 8/105 int z^10', qa(9, 0) == R(8, 105)); print('Z10, Z9, W9 =', float(Z10), float(Z9), float(W9))
e1, e2, e3, e4 = up(Z10*m1), up(Z9*m2), up(W9*Z9), W9      # |tau0| int z^10|eta|, |tau0| int z^9|eta|^3, |tau0|^3 int z^9|eta|, tau0^4 int z^9
d2, d3 = sp.diff(psi2, tau), sp.diff(psi3, tau)
def cf(e, i, k, j): return sp.Poly(sp.expand(e), tau, z, et).coeff_monomial(tau**i*z**k*et**j)
ok('coefficients of G2, G3', [cf(d2, 1, 11, 0), cf(d2, 1, 10, 2), cf(d2, 1, 9, 4), cf(d2, 2, 10, 1), cf(d2, 2, 9, 3), cf(d2, 3, 10, 0), cf(d2, 3, 9, 2)] == [-315, 26334, 36960, 25344, 42240, R(48048, 5), 19712]
   and [cf(d3, 1, 11, 0), cf(d3, 1, 10, 2), cf(d3, 1, 9, 4), cf(d3, 2, 10, 1), cf(d3, 2, 9, 3), cf(d3, 3, 10, 0), cf(d3, 3, 9, 2), cf(d3, 4, 9, 1), cf(d3, 5, 9, 0)] == [R(1365, 4), R(46431, 2), -1419880, 25344, -1682560, 12936, -1034880, -344960, -49280])
ok('no other terms', len(sp.Poly(sp.expand(d2-d2.subs(tau, 0)), tau, z, et).terms()) == 7 and len(sp.Poly(sp.expand(d3-d3.subs(tau, 0)), tau, z, et).terms()) == 9)
rest2 = 25344*e1+42240*e2+R(48048, 5)*Z10+19712*Z9
rest22 = 2*(25344*e1+42240*e2)+3*(R(48048, 5)*Z10+19712*Z9)
rest3 = 25344*e1+1682560*e2+12936*Z10+1034880*Z9+344960*e3+49280*e4
print('rests', float(rest2), float(rest22), float(rest3))
def linear_ok(maj, K):       # maj(M) <= K*(421 M0+2257.2 M1+3168 M2) for all moments with 0 <= M1 <= q0 M0, 0 <= M2 <= q1 M1
    c = [sp.Poly(maj-K*S, r).coeff_monomial(r**i) for i in range(3)]
    c1 = c[1]+max(c[2], 0)*q[1]; return c[0]+max(c1, 0)*q[0] <= 0
K2, K22, K3 = R(33, 5), R(23, 2), R(47)
ok('|G2| <= 6.6 S', linear_ok(-315+rest2+26334*r+36960*r**2, K2) and 315+rest2 <= K2*s0)
ok('|second derivative of psi_2| <= 11.5 S', linear_ok(-315+rest22+26334*r+36960*r**2, K22) and 315+rest22 <= K22*s0)
ok('|G3| <= 47 S', linear_ok(R(1365, 4)+rest3+R(46431, 2)*r, K3) and rest3+max(0, (1419880-K3*s2-K3*s1/q[1]))*m2 <= K3*s0)
L3, L4 = R(3008, 229635), -R(128, 229635)
T0 = up(R(272, 10))/2; T1 = up(sp.Integer(185))/2+K2/2*T0
total = 8+L3*T1**2-L4*((up(sp.Integer(5900))+K3*T0)*T1+K22/2*T1**2)
print('T0 <=', float(T0), ' T1 <=', float(T1), ' total <=', float(total)); ok('total < 13.6 < 14', total < R(136, 10))
