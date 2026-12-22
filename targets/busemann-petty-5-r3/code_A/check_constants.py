# Curated by Paata Ivanisvili
# Constants of constructor_A.md, in exact rational arithmetic (square roots are enclosed between rationals).
from fractions import Fraction as F
import math
def sqrt_encl(x,d=10**15):                       # x Fraction >= 0
    n=math.isqrt(x.numerator*d*d//x.denominator); lo=F(n,d); hi=F(n+1,d)
    assert lo*lo<=x<=hi*hi; return lo,hi
s5lo,s5hi=sqrt_encl(F(5))
# Proposition A: p(t)=al+be t^2+ga t^4, |t|<=p(t); mean value (1+sqrt5)/6; bound C/|K| <= g=(1+sqrt5)/4
glo,ghi=(1+s5lo)/4,(1+s5hi)/4; print('g in',float(glo),float(ghi))
# Corollary (ratio of h in isotropic position): tau_1 with 1-tau+tau^2/3 = 1/(2g)
y=1/(2*ghi)                                      # smaller right side -> larger tau
disc_lo,_=sqrt_encl(1-F(4,3)*(1-y)); tau1=F(3,2)*(1-disc_lo); print('tau_1 <=',float(tau1))
D=lambda t:F(1,3)-t+F(35,24)*t**2-F(6,5)*t**3+F(23,40)*t**4-F(3,20)*t**5+t**6/60
N=lambda t:F(1,3)-t/2+t**2/5
k2=F(1649,1000)
D1=lambda t:-1+F(35,12)*t-F(18,5)*t**2+F(23,10)*t**3-F(3,4)*t**4+t**5/10
N1=lambda t:-F(1,2)+F(2,5)*t
D2=lambda t:F(35,12)-F(36,5)*t+F(69,10)*t**2-3*t**3+t**4/2
T=F(45,100); assert tau1<T
print('W(T)=',float(k2*D(T)-N(T)),' W(tau_1)=',float(k2*D(tau1)-N(tau1)),' W\'(T)=',float(k2*D1(T)-N1(T)),' W\'\'(T) >=',float(k2*(F(35,12)-F(36,5)*T+F(69,10)*T**2-3*T**3)-F(2,5)))
assert k2*D(tau1)-N(tau1)>0 and k2*D1(T)-N1(T)<0 and k2*(F(35,12)-F(36,5)*T+F(69,10)*T**2-3*T**3)-F(2,5)>0
om=F(1285,1000); assert om**2>k2
# Theorem B
eta=(om**3-1)/(om**3+1); co=F(15,128)+F(63,64)*eta**2/(20-14*eta**2)
print('eta=',float(eta),' coefficient=',float(co),' 4*om*co=',float(4*om*co),' 4*om*co*3/2=',float(6*om*co)); assert 6*om*co<1
# (lam-3/8)(lam+5/16)=lam^2-lam/16-15/128 ; value at lam=-1/2
l=F(-1,2); assert l*l-l/16-F(15,128)==F(21,128)
P=[F(1)];                                        # P_k(0), k even
for k in range(2,60,2): P.append(P[-1]*F(-(k-1),k))
assert all(F(-5,16)<=x<=F(3,8) for x in P[2:]); print('P_k(0), k=2..12:',[str(x) for x in P[1:7]])
print('all assertions hold')
