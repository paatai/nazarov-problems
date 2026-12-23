# Curated by Paata Ivanisvili
"""Independent floating point check of the ray conditions: the minimal weight w is computed by Runge-Kutta from the full-ray equation (no closed forms). Prints, for each d,
min of (allowed value at u2 - w(u2)) and max of the partial-ray quotient (must be < 1) over a grid of half planes, sigma in [-s1, 0.985/g], s1=0.36 (d<=8), 0.27 (d>=9)."""
import numpy as np, sys
from scipy.optimize import brentq
from scipy.integrate import quad
def consts(d):
    e=lambda t: quad(lambda p:(np.cos(p)-np.cos(t))*np.cos(p)**(d-2),0,t,epsabs=1e-14)[0]-np.cos(t)**d/(d*(d-1)); t=brentq(e,.05,1.4,xtol=1e-14); return np.cos(t),np.sin(t)
def check(d,eta,kap,sig,rho,n=1200):
    c=d*eta/(d+1); g=((d-1)*kap+1)/eta; he=eta-sig/d; tau=np.sqrt(rho**2-sig**2); u0=np.arcsin(sig/rho); th=np.arccos(eta/rho); u1,u2=u0-th,u0+th; Y=lambda u:sig*np.sin(u)+tau*np.cos(u)
    W=lambda u:1+(np.sin(u)-sig*Y(u))/np.sqrt(max(1-Y(u)**2,1e-30)); ws=0.; q=-9.; ys=np.linspace(0,c,60)[1:]
    def rhs(u,w):      # cos u w' from Phi_u(1) = (1-g sigma)(Y-eta), not negative
        y=Y(u); t=min(1,he/y); A=t**(d-1)*(he/(d-1)-t*y/d); H=t**d*(t*y-eta); return max(0.,((1-g*sig)*(y-eta)-w*H)/A)
    f=lambda u,w:rhs(u,w)/np.cos(u); us=np.linspace(u1,u2,n+1); h=us[1]-us[0]; w=0.
    for i,u in enumerate(us[:-1]):
        if i%9==5:
            ex=w-W(u)
            if ex>0: q=max(q,(ex*(ys/Y(u))*(eta-ys)/np.maximum(rhs(u,w)*(he/(d-1)-ys/d),1e-300)).max())
        k1=f(u,w); k2=f(u+h/2,w+h/2*k1); k3=f(u+h/2,w+h/2*k2); k4=f(u+h,w+h*k3); w+=h/6*(k1+2*k2+2*k3+k4)
    wr=W(u2)
    if sig>0:
        uR=u0+np.arccos(he/rho); vs=np.linspace(uR,u2,301); h=vs[1]-vs[0]; W2=wr; f2=lambda u,x:(W2*(Y(u)-eta)+x*(he/Y(u))**d*sig/d)/((he/Y(u))**(d-1)*he/(d*(d-1)))/np.cos(u)
        for u in vs[:-1]: k1=f2(u,wr); k2=f2(u+h/2,wr+h/2*k1); k3=f2(u+h/2,wr+h/2*k2); k4=f2(u+h,wr+h*k3); wr+=h/6*(k1+2*k2+2*k3+k4)
    return wr-w,q
if __name__=="__main__":
    print('Curated by Paata Ivanisvili')
    for d in map(int,sys.argv[1].split(',')):
        eta,kap=consts(d); g=((d-1)*kap+1)/eta; a=(9,);b=(-9,)
        for sig in np.r_[np.linspace(-(.36 if d<9 else .27),0,10),np.linspace(0,.985/g,9)[1:]]:
            for lam in (0,.003,.02,.06,.15,.3,.5,.75,.95):
                m,q=check(d,eta,kap,sig,np.sqrt(1-lam*kap**2)); a=min(a,(m,round(sig,3),lam)); b=max(b,(q,round(sig,3),lam))
        print('d=%d eta=%.6f c_d=%.6f g=%.4f: min margin %.5f at (sigma,lambda)=%s ; max partial quotient %.3f at %s'%(d,eta,d*eta/(d+1),g,a[0],a[1:],b[0],b[1:]),flush=True)
