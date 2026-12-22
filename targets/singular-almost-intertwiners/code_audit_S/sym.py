# Curated by Paata Ivanisvili
# independent symbolic check of Step B (own derivation)
from sympy import *
b=symbols('b',real=True); x=symbols('x',positive=True); r=symbols('rho',positive=True)
p=2/pi*b**2/(1+b**2)**2
print('mass',integrate(p,(b,-oo,oo)),' int w^2',simplify(integrate(p/b**2,(b,-oo,oo))),' max p',simplify(p.subs(b,1)-1/(2*pi)))
B=symbols('B')
# vbar*p = 2/pi b^2/(b+i)^4
print('vbar p identity',simplify(((b-I)/(b+I))**2*p-2/pi*b**2/(b+I)**4))
X=symbols('X',real=True)
res=limit(diff(B**2*exp(I*X*B),B,3)/6,B,-I)
F=simplify(2/pi*(-2*pi*I)*res); print('F for x<0 :',factor(F))
Fm=F.subs(X,-x)
Hm=I*x*exp(-x)
prod=simplify(expand(Fm*Hm)); print('F(-x)H(-x)=',factor(prod))
mean=simplify(integrate(prod,(x,0,r))/r); print('mean=',factor(mean), ' rho=1:',simplify(mean.subs(r,1)),' rho=4:',simplify(mean.subs(r,4)))
print('check mean formula',simplify(mean+I/3*r**2*(4-r)*exp(-2*r)))
