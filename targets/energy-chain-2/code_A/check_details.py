"""Curated by Paata Ivanisvili.  Details of the pointwise inequality (evidence and exact algebra)."""
import numpy as np, sympy as sp
a,b,d,v,s=sp.symbols('a b d v s',positive=True)
# region a,b <= 2:  S=v, q=v^2/2
P=(2*a**2*b-2)*(1-a)+(b**2-1)*(a*b+a**2/2-sp.Rational(3,2))
print("P expansion residual:",sp.expand(P.subs(b,a+d)-(-(a-1)**4/2+2*a*(a-1)*(a+2)*d+(7*a**2-3)*d**2/2+a*d**3)))
g=sp.Rational(2,3)*v**3-3*v**2+sp.Rational(7,3)
R=2*a**2*b-2-3*(b**2-1)+g.subs(v,a)-g.subs(v,b)
print("I1 expansion:",sp.factor(sp.expand(R.subs(b,a+d)).coeff(d,0)),"| linear coeff:",sp.expand(R.subs(b,a+d)).coeff(d,1),"| d^2:",sp.factor(sp.expand(R.subs(b,a+d)).coeff(d,2)))
D=a*b-a**2+a**2/2-b**2/2; print("D for a,b<=2:",sp.factor(D))
Sl=2+2*sp.log(v/2)
D1=a*b-(2/b)*a**2+a**2/2-(4*b-6); print("D(a<=2<b) at a=2:",sp.factor(D1.subs(a,2)))
D2=2*b-a**2+(4*a-6)-b**2/2; print("D(b<=2<a)+(a-2)^2+(2-b)^2/2:",sp.expand(D2+(a-2)**2+(2-b)**2/2))
D3=2*b-(2/b)*a**2+(4*a-6)-(4*b-6); print("D(a,b>2):",sp.factor(D3))
W=(2*v**3-2)*(1-Sl)+(v**2-1)*(2*v+4*v-6-sp.Rational(3,2))
print("W(2)=",sp.simplify(W.subs(v,2)),"; W' for v>2:",sp.expand(sp.diff(W,v)))
Wf=sp.lambdify(v,W); x=np.geomspace(2,1e6,200001); print("max of W(v)/v^3 on [2,1e6]:",(Wf(x)/x**3).max())
print("mass law, energy law:",[sp.expand(e) for e in (
 (s**2-a*b)-((s**2/2+s*a)-(a**2/2+a*b)+(s-a)**2/2), a**2*(b-a)-((b**3-a**3)/3-(b-a)**2*(2*a+b)/3))])
# slope xi = 1-K0 used near the final time
import importlib.util
V=2.0
S=lambda v: np.where(v<=V, v, V+V*np.log(np.maximum(v,V)/V)); Sp=lambda v: np.where(v<=V,1.0,V/np.maximum(v,V))
q=lambda v: np.where(v<=V,.5*v*v,2*V*v-1.5*V*V); gg=lambda v: np.where(v<=V,2/3*v**3-3*v*v+7/3,2/3*V**3-3*V*V+7/3)
def F(A,B,kap,Lam,xi):
    e=np.exp(-(B*B-xi)/kap)
    return Lam*((2*A*A*B-2)*(1-S(A))+kap*(Sp(A)*A*B-Sp(B)*A*A*e)+kap*(q(A)-1.5)-kap*e*(q(B)-1.5))+2*A*A*B-2-3*kap*(1-e)+gg(A)-e*gg(B)
for kap in (1e5,1e6,1e8):
    for Lam in (10.,kap**.1,kap**.2):
        Bc=kap**.45; aa=np.concatenate([np.linspace(0,12,2401),np.geomspace(12,30*kap**.5,1200)]); b1=np.concatenate([np.linspace(0,12,2401),np.geomspace(12,Bc,600)])
        A,B=np.meshgrid(aa,b1,indexing='ij'); f=F(A,B,kap,Lam,-11.)
        b2=np.geomspace(Bc,30*kap**.5,800); A2,B2=np.meshgrid(aa,b2,indexing='ij'); r=F(A2,B2,kap,Lam,-11.)/(Lam*kap*(1-np.exp(-(B2**2+11)/kap))*B2)
        print("xi=-11 kappa=%.0e Lam=%6.1f: max F/Lam (b<=B)=%.2f ; b>=B: max ratio %.3f"%(kap,Lam,f.max()/Lam,r.max()))
