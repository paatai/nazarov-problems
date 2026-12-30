# Curated by Paata Ivanisvili
# own test of (4.1): random positive measures (Gaussian clusters at very different distances from p = 0) in R^d, d = 12, 16, 30.
# Left side: int_{r0}^infty (r theta(p,r))^2 dr/r; right side: iint K(x-y).(Y(x)-Y(y)) dnu dnu, Monte Carlo, stratified over the pairs of clusters
# (a first version without strata missed pairs of light clusters and gave a wrong quotient once).
# Bound of the proof: right side >= c0 iint (2cosh(u-u'))^(-lam) dm dm, c0 = min r_0 >= 0.63, and left side <= (2^(s-1)/(2s-2)) 2^lam iint (2cosh(u-u'))^(-lam) dm dm.
import numpy as np
rng=np.random.default_rng(3)
def trial(d,s,n):
    m=rng.integers(1,6); c=rng.normal(size=(m,d)); c/=np.linalg.norm(c,axis=1)[:,None]; dist=np.exp(rng.uniform(-3,3,m)); c*=dist[:,None]
    sig=dist*np.exp(rng.uniform(-3,0,m))/np.sqrt(d); w=np.exp(rng.normal(0,3,m)); r0=np.exp(rng.uniform(-6,0))
    Y=lambda z:(np.sum(z*z,1)+r0*r0)[:,None]**((1-s)/2)*z; S=lambda i:c[i]+sig[i]*rng.normal(size=(n,d))
    rhs=var=0.
    for i in range(m):
        for j in range(m):
            x,y=S(i),S(j); v=x-y; val=np.sum(v*(Y(x)-Y(y)),1)*np.sum(v*v,1)**(-(s+1)/2); rhs+=w[i]*w[j]*val.mean(); var+=(w[i]*w[j])**2*val.var()/n
    rr=np.exp(np.linspace(np.log(r0),12,1200)); F=sum(w[i]*np.searchsorted(np.sort(np.linalg.norm(S(i),axis=1)),rr)/n for i in range(m))
    return np.trapezoid((rr**(1-s)*F)**2,np.log(rr)),rhs,np.sqrt(var)
for d in (12,16,30):
    for s in (3.1,3.5,4.0):
        R=[trial(d,s,12000) for _ in range(60)]; good=[l/r for l,r,e in R if e<.1*abs(r)]; neg=sum(r+3*e<0 for l,r,e in R); lam=(s-1)/2
        print('d=%d s=%.1f: %d of 60 runs with error < 10 per cent; largest quotient left/right %.3f (bound of the proof with c0=0.63: %.1f); negative right sides: %d'%(d,s,len(good),max(good),2**(s-1)/(2*s-2)*2**lam/.63,neg))
