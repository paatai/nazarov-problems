# Curated by Paata Ivanisvili
import sympy as sp
a,T,q=sp.symbols('a T q',real=True)
t=sp.symbols('t',real=True)
I=sp.I
X=lambda j:(a+2*j+I*t)/2
Xb=lambda j:(a+2*j-I*t)/2
w=3-I*t
Q=q*(w-3)*(w-4)/2
P=Xb(0)*Xb(1)*Xb(2)
G=sp.expand(P*(I*t*X(-1)*Xb(-1)+Q*Xb(-1)))
Gr=sp.expand((G+sp.conjugate(G))/2)
Gs=sp.expand(sp.simplify(Gr.subs(t,sp.sqrt(T))))
g=sp.Poly(sp.expand(Gs/T),T)
print('G/T =',[sp.factor(c) for c in g.all_coeffs()])
for av in (-1,0,1,2,3): print('a=',av, sp.factor(sp.expand(Gs.subs(a,av))))
c2,c1,c0=[sp.expand(c) for c in g.all_coeffs()]
disc=sp.factor(sp.expand(c1**2-4*c2*c0))
print('disc=',disc)
