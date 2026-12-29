# Curated by Paata Ivanisvili
"""n >= 475 WITHOUT the external input (P) (arXiv:2610.07728).
(P) enters Section 12 only through H_3 >= sup E P[Y^3]^2.  Classical replacement (P[Y^3] is odd, so centred):
  E P[Y^3]^2 <= C_P E|grad P[Y^3]|^2 = 9 C_P E|P[Y^2,.]|^2 <= 9 C_P H_2,
  C_P <= 16 (E|Y|)^2/(log 2)^2 <= 16 n/(log 2)^2 :
Kannan-Lovasz-Simonovits (1995), Theorem 5.1: surface >= (log 2/M_1) vol(A)vol(A^c)/vol, M_1 = E|Y| <= sqrt n; hence Cheeger constant h >= log 2/(2 M_1), C_P <= 4/h^2.
Then H_3 is a constant times n, so (K'/n) B_3 H_3 / s^{1/3} is constant and all monotonicity statements of Section 12 persist."""
from base import *
n = A(475); al = A(Fr('1.40')); D = 2*al*A(Fr('3.66')).sqrt(); L = A(Fr('.821')); Kp = A(Fr('6.61'))
H2 = 8*al**2+D**2; h3 = 9*16/A(2).log()**2*H2                 # H_3 = h3 * n
dp = 4*n/((n-1)*(n-3)*L); B3 = A(Fr(9, 5))*A(Fr(5, 28))**3
A3 = (9*Kp*(13+dp)/L**2+A(Fr(1, 10**6))+Kp*B3*h3)/(1-A(Fr('2.75'))**2*Kp/n)
C4 = 6*(1+2/n)**2*(1+2/n)*(1+4/n)*(1+6/n)/(1-1/n**2)**2; u4 = 2*C4*(A3+141)/n**2*(4+8/n)/(4*(1+2/n)**2); d3 = 3*(1+2/n)*(1+4/n)/(2*(n-1)**2)*A3
c3, c5 = A(Fr('.8'))/A(Fr('1.62')), A(Fr('.8'))/A(Fr('3.02')); ds = c3*d3+c5*A(Fr('.0455')); assert lt(ds, '.025')
P = (A(Fr('2.37'))**2+2*A(Fr('2.37'))+3)/(2*(1+4*A(477))); r = ((P+A(Fr('1.08'))*c3)*u4+(P+A(Fr('1.08'))*c5)*A(Fr('.49')))/A(Fr('.30'))
print("n >= 475 without (P): A_3 <= %s s^{1/3}, u_4 <= %s s^{-5/3}, d_3 <= %s s^{-5/3}, d_* <= %s s^{-3/2}, b/a <= %s/s" % tuple(x.str(6, radius=False) for x in (A3, u4, d3, ds, r)))
assert lt(r*A(Fr('4.1')), 5) and lt(r*A(Fr('.58')), 5)
print("b/a <= %s/s contradicts b/a >= 5/(4.1+.58 log s) for all s >= 1: Theorem 1.1 for n >= 475 does not need (P)." % r.str(4, radius=False))
