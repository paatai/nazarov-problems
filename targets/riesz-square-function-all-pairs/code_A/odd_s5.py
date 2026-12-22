# Curated by Paata Ivanisvili
# d=infinity, s=5: B0 + family k=3 with cubic Q (Q(3)=0, q0=-2q1).  Multiplier of c^l (up to positive factors):
# f = Re{ Xb0 Xb1 Xb2 [ i t + Q(3-it)/X_{-1} ] },  X_j=(a+2j+i t)/2, a=l-1.
import sympy as sp
a,t,T,q1,q2=sp.symbols('a t T q1 q2',real=True)
I=sp.I
X=lambda j:(a+2*j+I*t)/2
Xb=lambda j:(a+2*j-I*t)/2
q3=-q1-3*q2; q0=-2*q1
w=3-I*t
Q=q0+q1*w+q2*w*(w-1)/2+q3*w*(w-1)*(w-2)/6
P=Xb(0)*Xb(1)*Xb(2)
G=sp.expand(P*(I*t*X(-1)*Xb(-1)+Q*Xb(-1)))
Gr=sp.expand(sp.re(G)) if False else sp.expand((G+sp.conjugate(G))/2)
Gr=sp.simplify(sp.expand(Gr))
Gp=sp.Poly(sp.expand(Gr),t)
print('polynomial in t, coefficients:')
for mon,c in Gp.terms():
    print(mon, sp.factor(c))
Gs=sp.expand(Gr.subs(t,sp.sqrt(T)))
print('G(a,T)=',sp.collect(sp.expand(Gs),T))
print('a=-1:',sp.factor(sp.expand(Gs.subs(a,-1))))
print('a=0:',sp.factor(sp.expand(Gs.subs(a,0))))
print('a=1:',sp.factor(sp.expand(Gs.subs(a,1))))
print('a=2:',sp.factor(sp.expand(Gs.subs(a,2))))
