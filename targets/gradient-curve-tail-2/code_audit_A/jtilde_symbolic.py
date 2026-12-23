# Curated by Paata Ivanisvili
# Hostile audit A of N064: J~ of Lemma 4 for three polynomials (symbolic)
import sympy as sp
x,y=sp.symbols('x y',real=True)
def Jt(Pexpr):
    z=x+sp.I*y; P=sp.expand(Pexpr(z)); A=sp.expand(P*sp.conjugate(P)); 
    u=sp.log(A)/2-(x**2+y**2)/2
    ux,uy=sp.diff(u,x),sp.diff(u,y); g=ux**2+uy**2
    J=sp.diff(g,x)*uy-sp.diff(g,y)*ux
    return sp.factor(sp.simplify(sp.expand(sp.together(J*A**3))))
for name,f in [('z-1',lambda z:z-1),('z^2',lambda z:z**2),('z^2-2',lambda z:z**2-2)]:
    e=Jt(f); d=sp.Poly(sp.expand(e),x,y).total_degree() if e!=0 else None
    print(name,'J~ =',e if len(str(e))<200 else str(e)[:200]+'...','  total degree',d)
