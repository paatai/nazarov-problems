# Curated by Paata Ivanisvili
# Numerical check of Lemma 6.1 (two-point inequality for the new test field) and of the exponents in 5.4, 5.5, 6.7.
import numpy as np
from fractions import Fraction as F
rng=np.random.default_rng(1)
def pieces(x,r,m,s):
    # e = first basis vector; returns field X, weight A, vector f (R^d parts)
    u=x[0]; xp=x.copy(); xp[0]=0.0
    rho=np.sqrt(xp @ xp+r*r); n=np.sqrt(x @ x+r*r); ths=np.arctan(1/np.sqrt(m))
    if u<=0: return np.zeros_like(x),0.0,np.zeros_like(x)
    if u<=rho/np.sqrt(m):
        X=m*u*u*rho**(-2*m-2)*xp; X[0]=u*rho**(-2*m)
        return X,np.sqrt(m)*u*rho**(-m-1),np.sqrt((2*m+2)/(s-1))*xp/rho
    th=np.arctan2(u,rho); L=np.pi/2-ths
    p1=4*np.sqrt(m)*(np.pi/2-th)/L
    logP=m*np.log(1+1/m)+4*np.sqrt(m)/L*((np.pi/2-ths)**2-(np.pi/2-th)**2)/2
    P=np.exp(logP)
    xh=x/n; tau=-np.sin(th)*xp/rho; tau[0]=np.cos(th)
    f=(np.sqrt(2*m)*xh-p1/np.sqrt(8*m)*tau)/np.sqrt(s-1)
    return P*n**(-2*m)*x,np.sqrt(P)*n**(-m),f
for s,t1 in ((6,.01),(7,.01),(9,.01),(14,.0005)):
    d=s+6; m=(s-3)/2-0.1; d1=(1-(2*m+2)/(s-1))/2; worst=1e9; cont=0
    for k in range(120000):
        r=1.0; x=rng.normal(size=d)*10**rng.uniform(-1,1.3)/np.sqrt(d); x[0]=abs(x[0])*10**rng.uniform(-2.5,0.8)
        n=np.sqrt(x @ x+1); v=rng.normal(size=d); 
        if k%2: v=0.0*v; v[0]=rng.normal(); v[1:]=x[1:]*rng.normal()+0.1*rng.normal(size=d-1)
        v*=t1*n*rng.uniform()/np.linalg.norm(v); y=x-v
        X,A,f=pieces(x,r,m,s); Y,B,g=pieces(y,r,m,s)
        lhs=v @ (X-Y); rhs=(1-.5*d1)*A*B*(v @ v)-(s-1)*A*B*(f @ v)*(g @ v)
        worst=min(worst,(lhs-rhs)/((v @ v)*n**(-2*m)))
    print("s",s,"theta_1",t1,"min of (lhs-rhs)/(|v|^2|x|_r^{-2m}) =",worst,"  (should be >= 0 up to rounding)")
for s in range(6,13):
    kap=F(4) if s==6 else F(s+1,2)
    gs=F(s,2)+F(3,s*s-7)
    print(s,"g_s",float(gs),"kappa",float(kap),"beta",float((s-1+kap)/2),"improved",float(F(s,2)+F(s*s-5*s-2,2*s*(s+5))))
print("s=6: 60/19, 78/25, 90/29 =",60/19,78/25,90/29)
