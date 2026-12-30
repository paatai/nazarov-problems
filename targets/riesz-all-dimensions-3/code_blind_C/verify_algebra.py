# Curated by Paata Ivanisvili
# exact check of the polynomial identities used in Part A (b) and Part C
import sympy as sp
u,ka,i,m,c2=sp.symbols('u kappa i m c2')
P=(u+1)*(u+2)*((u+ka-i)**2-c2)-(u+1-i)*(u+2-i)*(u+ka)**2
Ps=sp.expand(P.subs(c2,i*(2*ka-3)))
claim=i*((2*ka*(ka-i-3)+3*i+5)*u+ka**2*(3-i)-8*ka+2*i+6)
print("P_* formula:",sp.expand(Ps-claim)==0)
V=ka**2*(i+3)-2*ka*(i**2+3*i+4)+3*i**2+7*i+6
print("value at u=i:",sp.expand((claim/i).subs(u,i)-V)==0,"; at kappa=2i:",sp.factor(V.subs(ka,2*i)),"; slope at kappa=2i:",sp.factor((2*ka*(ka-i-3)+3*i+5).subs(ka,2*i)))
print("c^2 bound:",sp.expand(i*(4*m-3)-(m-1+i)**2-(i-(m-i-1)**2))==0)
# part A (b)
a,de,y,si=sp.symbols('a delta y sigma'); b=a+de; q=sp.Rational(1,4)+y**2
N=((a**2-q)-2*sp.I*a*y)*((b**2-q)+2*sp.I*b*y); Den=(a**2-a+q)*(b**2+b+q)
ReN=(a**2-q)*(b**2-q)+4*a*b*y**2; ImN=-2*y*de*(a*b+q)
print("N:",sp.expand(N-(ReN+sp.I*ImN))==0)
lhs=(si-2)*ReN-2*y*ImN-(si-2)*Den
rhs=de*(de*((si-2)*(a-sp.Rational(1,2))+2*y**2*(2*a-(si-2)))+(si-2)*(a**2-sp.Rational(1,4))+y**2*(4*a**2+4*q-(si-2)))
print("kappa=4 identity:",sp.expand(lhs-rhs)==0)
# i=2 coefficients
k=sp.symbols('k',positive=True,integer=True)
R=sp.Rational
T=lambda kk: sp.expand(R(3,10)*(2*m)**(2*kk)+R(4,5)*2**(2*kk)+R(6,25)*m**(2*kk)-R(4,25)*(m+2)**(2*kk)-R(16,25)*(m+1)**(2*kk))
print("T1:",sp.factor(T(1))," T2(2)=",T(2).subs(m,2)," k=0 sum:",R(3,10)+R(4,5)+R(6,25)-R(4,25)-R(16,25)-R(27,50))
print("0.14-0.64*(3/4)^6 =",R(14,100)-R(64,100)*R(3,4)**6)
