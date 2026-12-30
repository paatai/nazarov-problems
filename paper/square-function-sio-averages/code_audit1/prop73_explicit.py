# Curated by Paata Ivanisvili
# Proposition 7.3: the explicit operators of its proof, applied to a polynomial G(P,Q,R) with symbolic s (exact).
import sympy as sp
P,Q,R,s=sp.symbols('P Q R s')
V=(P,Q,R)
def fld(c): return lambda G: sp.expand(sum(ci*sp.diff(G,v) for ci,v in zip(c,V)))
Hx=fld((P,-Q,P-Q)); Hy=fld((P,P-R,-R)); Hz=fld((Q-R,Q,-R)); ED=fld((2*P,2*Q,2*R))
Es=lambda G: sp.expand(ED(G)/2+s*G)
lam=lambda G: -Es(Es(G))
# G not homogeneous, so that E_s is not a scalar
G=P**3*Q-2*P*Q*R**2+R*Q+3*P**2+5*R**3*Q**2
def neg(F): return lambda G: sp.expand(-F(G))
def sq(F,G): return F(F(G))
def fac(F,G): return sp.expand(sq(F,G)+lam(G))              # (F^2+lambda)G
def m2(F): return lambda G: sp.expand(F(G)-2*G)
def term(u,v,G): return sp.expand(fac(u,sp.expand(sq(m2(v),G)+lam(G)))-fac(v,sp.expand(sq(m2(u),G)+lam(G))))
c=lambda G: sp.expand(4*lam(G)+G)
for nm,u,v in (('(-Hx,-Hy)',neg(Hx),neg(Hy)),('(Hx,-Hz)',Hx,neg(Hz)),('(Hy,Hz)',Hy,Hz)):
    print(nm, sp.expand(term(u,v,G)-c(sp.expand(u(G)-v(G))))==0)
T1=term(neg(Hx),neg(Hy),G);T2=term(Hx,neg(Hz),G);T3=term(Hy,Hz,G)
print('2(4l+1)Hx G = T2+T3-T1:', sp.expand(T2+T3-T1-2*c(Hx(G)))==0)
