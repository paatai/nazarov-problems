# Curated by Paata Ivanisvili
# Evidence only (N029, constructor_A7.md). Endpoint p=n/(n-2), radial f=rho^{2-n} L(log rho), L>=0 random and NOT monotone (several bumps, several widths), n=4,5,6.
# Q = (int (M_lam f)^p - f^p) / (lam int f^p). The theorem says Q >= c_n for all f. M_lam f is computed on a grid of radii and of centre shifts (so it is underestimated).
# Control: for the superharmonic function min(1,|x|^{2-n}) and lam=0 the computed gain must vanish (errors of the grid).
import numpy as np
from scipy.special import betainc
rng=np.random.default_rng(11)
K=640; ell=np.linspace(-13,13,K); rho=np.exp(ell); dl=ell[1]-ell[0]
def weights(n,u,r):     # mean over B(u e, r) of a radial function = int f(t) w(t) dt
    lo,hi=max(u-r,0),u+r; m=120; t=lo+(hi-lo)*(np.arange(m)+.5)/m; dt=(hi-lo)/m
    if u<1e-12: frac=np.ones(m)
    else:
        c=np.clip((t*t+u*u-r*r)/(2*t*u),-1,1); a=.5*betainc((n-1)/2,.5,1-c*c); frac=np.where(c>=0,a,1-a)
    w=frac*n*t**(n-1)/r**n*dt; return t,w/w.sum()
def run(n,lam,trials):
    p=n/(n-2); jr=np.linspace(np.log(.04),np.log(6),19); rows=[]
    for x in jr:
        r=np.exp(x)
        for v in (-1,0,1):
            t,w=weights(n,abs(1+v*lam*r),r); rows.append((np.log(t),w))
    out=[]
    for k in range(trials):
        m=rng.integers(1,7); L=sum(rng.uniform(.1,1)*np.exp(-np.abs((ell-rng.uniform(-9,9))/rng.uniform(.15,5))**rng.choice([1,2,6])) for _ in range(m)); f=L*rho**(2.-n); F=f.copy()
        for lt,w in rows:
            I=np.interp((ell[:,None]+lt[None,:]).ravel(),ell,np.log(f+1e-300),left=-700,right=-700).reshape(K,-1); F=np.maximum(F,(np.exp(I)*w).sum(1))
        meas=rho**n*dl; out.append(((F**p-f**p)*meas).sum()/(lam*(f**p*meas).sum()))
    return min(out),np.median(out)
for n in (4,5,6):
    for lam in (.2,.05,.0125): print("n=%d lam=%.4f  min Q=%.3f  median Q=%.2f"%((n,lam)+run(n,lam,60)),flush=True)
def control(n,lam):
    f=np.minimum(1,rho**(2.-n)); p=n/(n-2); F=f.copy()
    for x in np.linspace(np.log(.04),np.log(6),19):
        r=np.exp(x)
        for v in ((-1,0,1) if lam>0 else (0,)):
            t,w=weights(n,abs(1+v*lam*r),r); I=np.interp((ell[:,None]+np.log(t)[None,:]).ravel(),ell,np.log(f)).reshape(K,-1); F=np.maximum(F,(np.exp(I)*w).sum(1))
    s=ell<9; return ((F**p-f**p)*rho**n)[s].sum()/(f**p*rho**n)[s].sum()
for n in (4,5,6): print("control n=%d: relative gain %.1e for lam=0; gain/lam = %s for lam=0.2, 0.05, 0.0125"%(n,control(n,0),", ".join("%.2f"%(control(n,l)/l) for l in (.2,.05,.0125))))
