# Curated by Paata Ivanisvili
"""Cube [-1,1]^n: test of the candidate (P5) for Problem 5: (E h^p)^{1/p} (|K^o|/kappa_n)^{1/n} > kappa_{n-1} vr^{n-1} (E A^{-p})^{1/p}, vr=(|K|/kappa_n)^{1/n}. A solution of Problem 5 satisfies <= (Busemann).
A(u)=2^n f_u(0), f_u(0)=(1/pi) int_0^inf prod sin(u_i t)/(u_i t) dt (n>=3; for n=3 the closed form of the sections of the cube is used as a control)."""
import numpy as np
from math import lgamma, exp, pi
rng=np.random.default_rng(3); kap=lambda n: exp(n/2*np.log(pi)-lgamma(n/2+1))
def A3(u):      # section of [-1,1]^3 by u^perp: volume/height formula with sorted |u_i|, a>=b>=c
    a,b,c=np.sort(np.abs(u),1)[:,::-1].T; return np.where(a>=b+c,4/a,(4*(a*b+b*c+c*a)-2*(a*a+b*b+c*c))/(2*a*b*np.maximum(c,1e-12)))
def A(u,T=400.,m=8001):
    t=np.linspace(0,T**.5,m)**2; out=np.empty(len(u))
    for i,x in enumerate(np.abs(u)): out[i]=np.trapezoid(np.prod(np.sinc(np.outer(t,x)/pi),1),t)/pi
    return 2**u.shape[1]*out
print('Curated by Paata Ivanisvili')
for n,m in ((3,400000),(5,6000),(8,4000),(12,3000),(20,2000)):
    U=rng.normal(size=(m,n)); U/=np.linalg.norm(U,axis=1)[:,None]; h=np.abs(U).sum(1); a=A3(U) if n==3 else A(U); vr=2/kap(n)**(1/n); pol=(2**n/exp(lgamma(n+1))/kap(n))**(1/n)
    if n==3: print('  control n=3: |closed form/integral-1| <= %.1e'%np.abs(A3(U[:200])/A(U[:200])-1).max())
    print('n=%d'%n,' '.join('p=%g: left/right %.4f'%(p,(h**p).mean()**(1/p)*pol/(kap(n-1)*vr**(n-1)*(a**(-p)).mean()**(1/p))) for p in (1,2,8)),' min,max of h*A/(kappa_{n-1} vr^{n-1}/(|K^o|/kappa_n)^{1/n}): %.3f %.3f'%tuple(np.quantile(h*a*pol/(kap(n-1)*vr**(n-1)),[0,1])),flush=True)
