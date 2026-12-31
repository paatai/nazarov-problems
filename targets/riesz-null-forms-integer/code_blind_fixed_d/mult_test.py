# Curated by Paata Ivanisvili
# Test of the multiplier formula b^_l(tau) = 2 pi^{d/2} tau sum b(u,v) Gamma(De-u-v)/Gamma(u+v-1) Im(conj(G_v) G_u) against direct quadrature.
import numpy as np
from fractions import Fraction as Fr
from flint import arb,acb,ctx
from alg import expand,VL
ctx.prec=200
def A(q): q=Fr(q); return arb(q.numerator)/arb(q.denominator)
def formula(b2,d,l,tau):
    De=A(Fr(d,2)+1); x=A(Fr(l-1,2)); eta=A(Fr(tau).limit_denominator(1000))/2; G={}
    def g(u2):
        if u2 not in G: u=A(Fr(u2,2)); G[u2]=acb(x+u,eta).gamma()*acb(x+De-u,-eta).rgamma()
        return G[u2]
    S=arb(0)
    for (u,v),c in b2.items():
        w=A(Fr(u+v,2)); r=(w-1).rgamma() if not (u+v)%2==0 or (u+v)//2>1 else arb(0)
        S+=A(c)*(De-w).gamma()*r*(g(v).conjugate()*g(u)).imag
    return 2*arb.pi()**A(Fr(d,2))*2*eta*S
def quad(B,d,l,tau):
    # b^_l = |S^{d-2}| int dt cos(tau t) int_{-1}^1 beta(t,2c) P_l(c)(1-c^2)^{(d-3)/2} dc; beta = sum b (C^2-4)^k d/dt[2 sinh((u-v)t) R^{1-u-v}]
    from math import gamma,pi
    gx,gw=np.polynomial.legendre.leggauss(60)
    def comp(edges):
        x=[];w=[]
        for a,b in zip(edges[:-1],edges[1:]): x.append((a+b)/2+(b-a)/2*gx); w.append((b-a)/2*gw)
        return np.concatenate(x),np.concatenate(w)
    T,WT=comp([0]+[2.0**-k for k in range(14,-1,-1)]+[1.5,2,3,4,5,6,7,8,9]); th,Wt=comp([0]+[np.pi*2.0**-k for k in range(16,-1,-1)])
    c=np.cos(th); lam=(d-2)/2; Pm,P=np.ones_like(c),(c if l>0 else np.ones_like(c))
    for n in range(1,l): Pm,P=P,(2*(n+lam)*c*P-n*Pm)/(n+2*lam)
    def beta(T):
        TT=np.atleast_1d(T)[:,None]; R=4*np.sinh(TT/2)**2+4*np.sin(th/2)[None]**2; K=np.zeros_like(R)
        for k,u,v,co in B:
            a=float(u-v); g=float(1-u-v); K+=float(co)*(-4*np.sin(th)[None]**2)**k*(2*a*np.cosh(a*TT)*R**g+2*np.sinh(a*TT)*g*R**(g-1)*2*np.sinh(TT))
        return K @ (Wt*P*np.sin(th)**(d-2))
    ang=2*pi**((d-1)/2)/gamma((d-1)/2); tail=(np.exp(1j*tau*9)/(1-1j*tau)).real*beta(9.0)[0]
    return 2*ang*(np.sum(WT*np.cos(tau*T)*beta(T))+tail)
F=Fr
tests=[('integer k=0',5,8,[(0,F(3),F(0),F(1)),(0,F(1),F(0),F(-1)),(0,F(2),F(1),F(2))]),
 ('half-int k=0',4,7,[(0,F(5,2),F(0),F(1)),(0,F(1),F(0),F(-2)),(0,F(1,2),F(0),F(1)),(0,F(3,2),F(1,2),F(3)),(0,F(2),F(1,2),F(-1))]),
 ('half-int k<=2',4,9,[(0,F(1),F(1,2),F(1)),(1,F(3),F(0),F(1)),(1,F(1,2),F(0),F(-1)),(1,F(5,2),F(1),F(2)),(2,F(4),F(0),F(1,2)),(2,F(3,2),F(0),F(-1,2)),(2,F(5,2),F(2),F(1,3))])]
for name,m,d,B in tests:
    b2=expand(B)
    for l,tau in ((0,0.6),(1,0.6),(2,3.0),(5,1.0)):
        a=float(formula(b2,d,l,tau)); q=quad(B,d,l,tau); print('%-14s s=%d d=%d l=%d tau=%.1f formula %.10g quadrature %.10g rel.diff %.1e'%(name,m,d,l,tau,a,q,abs(a-q)/abs(a)))
