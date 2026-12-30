# Curated by Paata Ivanisvili
# Independent numerical test of (2.9), (2.10), (2.3), (2.4), d = 3, same signed test function as in check_identities.py
import numpy as np, sys
sys.path.insert(0,__file__.rsplit('/',1)[0])
from check_identities import *
R=0.75; m=5
# --- (2.9): xi = q(y)(1-|v|^2/R^2)_+^m, q = 1+0.7 y1-0.4 y2, even in h;  g1 = -q R^2 (1-..)_+^{m+1}/(2(m+1))
a=sp.symbols('a1 a2 a3'); s=1-(a[0]**2+a[1]**2+a[2]**2)/sp.Integer(1)/sp.Rational(9,16)
q=1+sp.Rational(7,10)*a[0]-sp.Rational(2,5)*a[1]
xi=q*s**m; g1=-q*sp.Rational(9,16)*s**(m+1)/(2*(m+1))
assert sp.simplify(sp.diff(g1,a[2])-a[2]*xi)==0
L=lambda e: sum(sp.diff(e,t,2) for t in a)
lam=lambda e: sp.lambdify(a,sp.factor(e),'numpy',cse=True)
f_Lxi=lam(L(xi)); f_d1xi=lam(sp.diff(xi,a[0])); f_dxi=[lam(sp.diff(xi,a[i])) for i in (0,1)]
f_dLg=[lam(sp.diff(L(g1),a[i])) for i in (0,1)]; f_ddd=[[lam(sp.diff(g1,a[0],a[b],a[c])) for c in (0,1)] for b in (0,1)]
n=130; t=(np.arange(n)+.5)/n*2*R-R; dv=(2*R/n)**3
tot=np.zeros(4)
for h in t:
    A,B=np.meshgrid(t,t,indexing='ij'); H=np.full_like(A,h); ins=(A*A+B*B+H*H<R*R)
    p=[A+z[0],B+z[1],H+z[2]]; Fv=F(p); ut=phi(fV(*p))-uz; psi=ut-h*Fv[2]; Fp2=Fv[0]**2+Fv[1]**2
    P=[[Fv[b]*Fv[c]-(Fp2 if b==c else 0) for c in (0,1)] for b in (0,1)]
    ar=(A,B,H)
    tot[0]+=-np.sum(np.where(ins,psi*Fv[0]*f_Lxi(*ar),0))
    tot[1]+=-2*np.sum(np.where(ins,Fv[0]*(Fv[0]*f_dxi[0](*ar)+Fv[1]*f_dxi[1](*ar)),0))
    tot[2]+=np.sum(np.where(ins,sum(P[0][c]*f_dLg[c](*ar) for c in (0,1)),0))
    tot[3]+=-np.sum(np.where(ins,sum(P[b][c]*f_ddd[b][c](*ar) for b in (0,1) for c in (0,1)),0))
tot*=dv
ball=lambda v: v[0]**2+v[1]**2+v[2]**2<R**2
lhs=surf_int(lambda v,ul: ul*f_d1xi(*v),ball)
print(f"(2.9) lhs={lhs:.6f} rhs={tot.sum():.6f} diff={lhs-tot.sum():.1e}  terms {np.round(tot,6)}")
# --- (2.3), (2.4)
r0,r1=0.3,0.7; om=4*np.pi
rad=lambda v: np.sqrt(v[0]**2+v[1]**2+v[2]**2)
nu,w=sphere()
def A_(rho): 
    p=[z[i]+rho*nu[i] for i in range(3)]; u=phi(fV(*p))-uz
    return np.array([np.sum(w*u*nu[i]) for i in range(3)])*rho**2/(4/3*np.pi*rho**3)   # int_B grad u = int_dB u nu
for i in range(3):
    l=surf_int(lambda v,ul: v[i]*(np.maximum(rad(v),r0)**-3-r1**-3),lambda v: rad(v)<r1)/om
    print(f"(2.3) component {i+1}: lhs={l:.6f} rhs={(A_(r1)-A_(r0))[i]:.6f}")
p=[z[i]+r1*nu[i] for i in range(3)]; Fv=F(p); Y=sum(Fv[i]*nu[i] for i in range(3))-(phi(fV(*p))-uz)/r1
for i in range(3):
    print(f"(2.4) component {i+1}: lhs={surf_int(lambda v,ul: v[i]+0*ul,lambda v: rad(v)<r1):.6f} rhs={r1*np.sum(w*nu[i]*Y)*r1**2:.6f}")
# --- (2.10): chi = (1-|y|^2/r^2)_+^4, heights 0 < h1 < h2 and h2 < h1 < 0
r=0.6; chi=lambda A,B: np.clip(1-(A*A+B*B)/r**2,0,None)**4
dchi=lambda A,B: [-8*c/r**2*np.clip(1-(A*A+B*B)/r**2,0,None)**3 for c in (A,B)]
n2=500; tt=(np.arange(n2)+.5)/n2*2*r-r; A,B=np.meshgrid(tt,tt,indexing='ij'); da=(2*r/n2)**2
def slice_(h):
    H=np.full_like(A,h); p=[A+z[0],B+z[1],H+z[2]]; Fv=F(p); psi=phi(fV(*p))-uz-h*Fv[2]; f2=Fv[0]**2+Fv[1]**2; dc=dchi(A,B)
    return np.sum(chi(A,B)*(psi**2-h*h*f2))*da, np.sum(2*chi(A,B)*f2+psi*(Fv[0]*dc[0]+Fv[1]*dc[1]))*da
for h1,h2 in ((0.05,0.45),(-0.04,-0.4)):
    N=80; hh=h1+(np.arange(N)+.5)/N*(h2-h1); I=sum(2*abs(h)*slice_(h)[1] for h in hh)*abs(h2-h1)/N
    lo,hi=min(h1,h2),max(h1,h2)
    K=surf_int(lambda v,ul: 2*np.abs(v[2])*chi(v[0],v[1])*ul,lambda v:(v[2]>lo)&(v[2]<hi)&(v[0]**2+v[1]**2<r*r))
    w1,w2=slice_(h1)[0],slice_(h2)[0]
    print(f"(2.10) h1={h1} h2={h2}: w(h1)={w1:.6f} rhs={w2+I+K:.6f} diff={w1-w2-I-K:.1e}  [w(h2)={w2:.4f} bulk={I:.4f} mass={K:.4f}]")
