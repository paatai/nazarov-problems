# Curated by Paata Ivanisvili
# bodies of revolution: h = 1 + sum c_k P_k(cos t); T1, T2, |H|^2; exact Legendre multipliers
import numpy as np, sys
from numpy.polynomial import legendre as Lg
from scipy.optimize import minimize
Lmax=int(sys.argv[1]); ks=np.arange(2,Lmax+1,2); Kbig=60; kb=np.arange(0,Kbig+1,2)
x,w=Lg.leggauss(400); s=np.sqrt(1-x*x); w=w/2
def P(k,x): c=np.zeros(k+1); c[k]=1; return Lg.legval(x,c)
def dP(k,x): c=np.zeros(k+1); c[k]=1; return Lg.legval(x,Lg.legder(c))
def d2P(k,x): c=np.zeros(k+1); c[k]=1; return Lg.legval(x,Lg.legder(c,2)) if k>1 else 0*x
B=np.array([P(k,x) for k in ks]); D1=np.array([dP(k,x) for k in ks]); D2=np.array([d2P(k,x) for k in ks])
P0=np.array([P(k,0.) for k in kb]); Bb=np.array([P(k,x) for k in kb]); Db=np.array([dP(k,x) for k in kb])
def geom(c):
    h=1+c@B; hx=c@D1; hxx=c@D2           # x=cos t: h_t=-s hx ; h_tt = s^2 hxx - x hx
    ht=-s*hx; r1=h+(s*s*hxx-x*hx); r2=h+ht*x/s      # principal radii: meridian, parallel
    r2=h-x*hx
    X=h*s+ht*x; Z=h*x-ht*s; rho=np.hypot(X,Z)
    return h,ht,r1,r2,X,Z,rho
def funcs(c):
    h,ht,r1,r2,X,Z,rho=geom(c); f=r1*r2; z=Z/rho; sw=np.sqrt(np.maximum(0,1-z*z))
    m=w*h*f/rho**3                         # d sigma_w (total 1)
    Bz=np.array([P(k,z) for k in kb]); Yk=(2*kb+1)*(Bz@(m*rho**2)); A=(Yk*P0)@Bb; At=-(s)*((Yk*P0)@Db)
    psi=np.log(h); a=np.log(A); psit=ht/h; at=At/A
    Dpsi=w@psit**2; T1=w@(psit*(psit+at)); H=psi+a; H=H-w@H
    phi=np.log(rho); pm=m@phi; v=m@(phi-pm)**2; t2=psit**2; Dphi=m@t2
    Y2=Yk[1]/Yk[0]
    return dict(T1=T1/Dpsi,H2=(w@H**2)/v,phi=v**.5,Dpsi=Dpsi,ratio=Dphi/Dpsi,lam=min(r1.min(),r2.min()),Y2=Y2,tot=m.sum(),hr=(h.min(),h.max()),gH=(w@(psit+at)**2)/Dpsi)
def obj(c,key):
    d=funcs(c)
    if not np.isfinite(d['T1']) or d['hr'][0]<.3: return 50.
    return d[key]+400*max(0,-d['lam'])**1+300*d['Y2']**2*0+PENAL*abs(d['Y2'])+(1e-3/d['phi'])**2
PENAL=float(sys.argv[3]) if len(sys.argv)>3 else 60.
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[2]))
    for key in ('T1','H2'):
        best=(9,None)
        for t in range(14):
            c=rng.normal(size=len(ks))/(ks*(ks+1.))*rng.uniform(.2,1.5); c[0]*=.1
            for _ in range(3):
                r=minimize(obj,c,args=(key,),method='Nelder-Mead',options=dict(maxiter=2500,maxfev=2500,xatol=1e-6,fatol=1e-7,adaptive=True)); c=r.x
            if r.fun<best[0]: best=(r.fun,r.x); d=funcs(r.x); print(key,t,round(r.fun,4),{k:(np.round(v,4) if not isinstance(v,tuple) else tuple(np.round(v,3))) for k,v in d.items()},np.round(r.x,4),flush=True)
