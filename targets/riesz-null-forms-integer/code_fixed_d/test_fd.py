# Curated by Paata Ivanisvili
"""Independent test of the multiplier formula in a fixed dimension, for single kernels L=(D/(PQ))^k e(u,v), B=VL:
 int dt e^{-i tau t} |S^{d-2}| int_{-1}^1 beta(t,2c)P_l(c)(1-c^2)^{(d-3)/2}dc  (graded Gauss quadrature, double precision)
against 2 pi^{d/2} tau sum_i sigma_k Gamma(..)/Gamma(..) a_{l,k,i} Im(conj G_v G_u)  (programmed again with mpmath)."""
import numpy as np, mpmath as mp, random
from scipy.special import eval_gegenbauer
mp.mp.dps=30
def formula(d,k,u,v,l,tau):
    eta=mp.mpf(tau)/2; lam=mp.mpf(d)/2-1; De=mp.mpf(d)/2+1; tot=mp.mpf(0)
    sg=(-4)**k*mp.rf(mp.mpf(d-1)/2,k)*mp.gamma(De+k-u-v)*mp.rgamma(u+v-1)
    for i in range(k+1):
        if 2*i>l: continue
        a=mp.rf(-k,i)/mp.factorial(i)*mp.rf(lam,k)/mp.rf(2*lam,2*k)*(l+lam+k-2*i)*mp.ff(l,2*i)*mp.rf(2*lam+l,2*k-2*i)/mp.rf(lam+l-i,k+1)
        x=mp.mpf(l-2*i-1)/2; G=lambda w: mp.gamma(mp.mpc(x+w,eta))/mp.gamma(mp.mpc(x+De+k-w,-eta)); tot+=a*mp.im(mp.conj(G(v))*G(u))
    return 2*mp.pi**(mp.mpf(d)/2)*tau*sg*tot
gx,gw=np.polynomial.legendre.leggauss(24)
def panels(edges):
    X=[];W=[]
    for a,b in zip(edges[:-1],edges[1:]): X.append((a+b)/2+(b-a)/2*gx); W.append((b-a)/2*gw)
    return np.concatenate(X),np.concatenate(W)
T,WT=panels([0]+[2.0**(j/1.0) for j in range(-14,-1)]+list(np.arange(0.5,60.1,0.5)))
TH,WTH=panels([0]+[2.0**(j/1.0) for j in range(-14,-1)]+list(np.arange(0.5,3.01,0.25))+[np.pi])
def quad(d,k,u,v,l,tau):
    t=T[:,None]; th=TH[None,:]; R=4*np.sinh(t/2)**2+4*np.sin(th/2)**2; Rt=2*np.sinh(t); X=-4*np.sin(th)**2
    a=u-v; q=1-u-v; be=X**k*(2*a*np.cosh(a*t)*R**q+2*np.sinh(a*t)*q*R**(q-1)*Rt)
    P=eval_gegenbauer(l,d/2-1,np.cos(TH))/eval_gegenbauer(l,d/2-1,1.0)
    area=float(2*mp.pi**(mp.mpf(d-1)/2)/mp.gamma(mp.mpf(d-1)/2))
    inner=(be*(P*np.sin(TH)**(d-2)*WTH)[None,:]).sum(1)
    return 2*area*float((inner*np.cos(tau*T)*WT).sum())
random.seed(5); worst=0
for trial in range(60):
    d=random.choice([9,10,11,12,13,14,17,20,23]); k=random.choice([0,1,2]); tot=random.randint(3,min(12,d-1))/2
    vs=[j/2 for j in range(0,int(2*tot)+1) if j/2<tot-j/2]; v=random.choice(vs); u=tot-v
    if tot==1: continue
    # decay in t: exponent |u-v|-(u+v-1) = 1-2v must be negative
    if v<1: v=1.0; u=max(u,1.5); tot=u+v
    if 2*tot>=d-1: continue
    l=random.randint(0,9); tau=random.uniform(0.2,7)
    A=quad(d,k,u,v,l,tau); B=float(formula(d,k,mp.mpf(u),mp.mpf(v),l,tau)); r=abs(A-B)/max(abs(B),1e-300); worst=max(worst,r)
    print("d=%2d k=%d u=%.1f v=%.1f l=%d tau=%.3f  quadrature % .12e  formula % .12e  rel %.1e"%(d,k,u,v,l,tau,A,B,r))
print("largest relative difference",worst)
