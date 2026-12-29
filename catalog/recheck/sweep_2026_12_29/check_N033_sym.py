# Curated by Paata Ivanisvili
# independent symbolic checks of the identities in Section 3 (a,b free, h=(b-a)/2)
from sympy import *
a,b=symbols('a b',positive=True)
h=(b-a)/2; d=1+h**2; m=(a+b)/2/sqrt(d); U=1+b*h; V=1-a*h
print('alpha',simplify(diff(m,a)-U/(2*d**Rational(3,2))), 'beta',simplify(diff(m,b)-V/(2*d**Rational(3,2))))
P=log(U)-Rational(3,2)*log(d)+(a**2-m**2)/2; R=log(V)-Rational(3,2)*log(d)+(b**2-m**2)/2
print('Ra=(U/V)Pb',simplify(diff(R,a)-U/V*diff(P,b)))
print('m^2-1',simplify(m**2-1-(a*b-1)/d))
H=symbols('H',positive=True)
Rb=diff(R,b).subs(b,a+2*H)
br=-H**2*(a**3-3*a+5*(a**2-1)*H+4*a*H**2+(2*a**2-4)*H**3+4*a*H**4)
D=1+H**2; VV=1-a*H
print('(12)',simplify(together(2*D**2*VV*Rb-br)))
Pfix=P.subs(b,a+2*H); 
print('dP/dh', simplify(together(diff(Pfix,H)-H**2*(a+H)*(a**2+2*a*H-2*H**2-3)/((1+H**2)**2*(1+a*H+2*H**2)))))
# formulas p,q,w with a=s A0, b=s B0, h=s H1, u=t/s, H1=u z
s=sqrt(3); u,z=symbols('u z',positive=True)
A0=1-u; H1=u*z; B0=A0+2*H1
sub={a:s*A0,b:s*B0}
dd=1+3*H1**2; UU=1+3*B0*H1; V1=1-3*A0*H1
t3=(s*u)**3
p=-z**2*(3*A0*(u-2)-18*A0**2*u**2*z**3+3*A0**2*z-36*A0*u**3*z**4-12*A0*u*z**2-z)
q=3*z**2*(A0+H1)*(u-2+2*A0*z-2*u*z**2)
w=-z**2*(3*A0*(u-2)+18*A0**2*u**2*z**3+15*A0**2*z+36*A0*u**3*z**4+12*A0*u*z**2-12*u**2*z**3-5*z)
A=simplify(together(diff(P,a).subs(sub)/t3)); J=simplify(together(diff(P,b).subs(sub)/t3)); W=simplify(together(diff(R,b).subs(sub)/t3))
print('A-p/l',simplify(A-p/(2*dd**2*UU))); print('J-q/l',simplify(J-q/(2*dd**2*UU))); print('W-w/r',simplify(W-w/(2*dd**2*V1)))
