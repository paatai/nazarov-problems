# Curated by Paata Ivanisvili
# (3.3), (3.6), (3.7) of the blind reconstruction of A5: polynomial identities, symbolically (integrator)
import sympy as sp
lam,y=sp.symbols('lambda y',real=True); S=sp.sin(3*y); c=sp.cos(3*y); r6=sp.sqrt(6)
P=lam**3-lam/2+S/(3*r6); Q1=(r6*lam**2+S*lam-r6/3)/c; Q2=(r6*S*lam**2+lam-r6*S/3)/c
e1=(S-r6*lam)*P/(2*c)+sp.diff(Q1,lam)*P-Q1*sp.diff(P,lam)/2+c/(2*r6)
e2=(1-r6*S*lam)*P/(2*c)+sp.diff(Q2,lam)*P-Q2*sp.diff(P,lam)/2+c*lam/2
print('identity 1:',sp.simplify(sp.expand(e1*c).rewrite(sp.exp)),' identity 2:',sp.simplify(sp.expand(e2*c).rewrite(sp.exp)))
print('d_y P - cos3y/sqrt6 =',sp.simplify(sp.diff(P,y)-c/r6))
Ip,Im,Jp,Jm=sp.symbols('Ip Im Jp Jm'); s,k=sp.symbols('s k') # s=sin3y,k=cos3y; s'=3k,k'=-3s
D=lambda e:sum(sp.diff(e,v)*d for v,d in ((Ip,(s*Ip-Jp)/(2*k)),(Im,(s*Im-Jm)/(2*k)),(Jp,(Ip-s*Jp)/(2*k)),(Jm,(Im-s*Jm)/(2*k)),(s,3*k),(k,-3*s)))
A=Ip*Im; Psi=-(Jp*Im+Ip*Jm)/2; F=(Ip*Im-Jp*Jm)/3; Xi=(Ip*Im+Jp*Jm)/2; h=Xi-F/2
z=lambda e:sp.simplify(sp.factor(sp.expand(e)).subs(k**2,1-s**2)) if False else sp.simplify(sp.expand(sp.numer(sp.together(e))).subs(k**2,1-s**2))
print([z(e) for e in (D(A)-(s*A+Psi)/k, D(Psi)+3*F/(2*k), D(F)-sp.Rational(2,3)*D(A)+s*F/k, h-A+2*F, D(D(h))+h-9*F/(2*k**2))])
