# Curated by Paata Ivanisvili
# Test of Conjecture M (constructor D6, Section 7) for s=2, n=3: a plane that is split into two sheets z=+-eta(r) near the centre.
# nu = sum over the two sheets of (rho(r)/2)dx.  Theta(z,t)=t^{-1} int exp(-|X-Z|^2/2t)dnu/(2 pi).
# I = int X.R(X) exp(-|X|^2/2t0) dnu,  R(X)=int (X-Y)|X-Y|^{-3}dnu(Y).
import numpy as np
from numba import njit, prange
import sys
R0=1.0
def eta(r,eps): 
    u=np.clip(1-(r/R0)**2,0,None); return eps*u**1.0*(u>0)*np.where(u>0,1,0)
@njit
def eta_s(r,eps):
    u=1-(r/1.0)**2
    return eps*u if u>0 else 0.0
@njit
def rho_s(r,p):
    lam,al,be,ga=p[0],p[1],p[2],p[3]
    return 1+lam*(np.exp(-r*r/(2*al))-ga*(al/be)*np.exp(-r*r/(2*be)))
@njit(parallel=True)
def theta(zs,zets,ts,eps,p,rg,wr,nph):
    # radial centre z on the first axis, height zeta
    out=np.zeros((zs.size,zets.size,ts.size))
    cph=np.cos((np.arange(nph)+0.5)*np.pi/nph)
    for i in prange(zs.size):
        for k in range(ts.size):
            t=ts[k]; 
            for j in range(zets.size):
                tot=0.0
                for a in range(rg.size):
                    r=rg[a]; e=eta_s(r,eps); ro=rho_s(r,p)
                    hp=np.exp(-(e-zets[j])**2/(2*t))+np.exp(-(e+zets[j])**2/(2*t))
                    # angular average of exp(-(r^2+z^2-2 r z c)/2t)
                    s=0.0
                    if zs[i]==0: s=np.exp(-r*r/(2*t))
                    else:
                        for b in range(nph): s+=np.exp(-(r*r+zs[i]**2-2*r*zs[i]*cph[b])/(2*t))
                        s/=nph
                    tot+=wr[a]*r*ro*0.5*hp*s
                out[i,j,k]=tot/t
    return out
@njit(parallel=True)
def Ival(eps,p,t0,xr,wx,rh,wh,nph):
    res=np.zeros(xr.size)
    ph=(np.arange(nph)+0.5)*np.pi/nph
    for i in prange(xr.size):
        r=xr[i]; ex=eta_s(r,eps); rx=rho_s(r,p); Gx=np.exp(-(r*r+ex*ex)/(2*t0)); tot=0.0
        for a in range(rh.size):
            h=rh[a]; sa=0.0
            for b in range(nph):
                c=np.cos(ph[b]); y1=r+h*c; y2=h*np.sin(ph[b]); ry=np.sqrt(y1*y1+y2*y2); ey=eta_s(ry,eps); rr=rho_s(ry,p); Gy=np.exp(-(ry*ry+ey*ey)/(2*t0))
                # tangential: (x-y).(xGx-yGy)
                tang=((-h*c)*(r*Gx)-((r-y1)*y1+(-y2)*y2)*Gy) if h<1.0 else 2*(-h*c)*(r*Gx)
                for sg in (1.0,-1.0):
                    dz=ex-sg*ey; ver=dz*(ex*Gx-sg*ey*Gy) if h<1.0 else 2*dz*ex*Gx
                    d2=h*h+dz*dz
                    sa+=rr*0.5*(tang+ver)/(d2*np.sqrt(d2))
            tot+=wh[a]*h*sa*(2*np.pi/nph)
        res[i]=0.5*tot*rx*2*np.pi*r   # both signs of x are equal by symmetry (rho/2 each)
    return np.sum(res*wx)
def gl(a,b,n):
    x,w=np.polynomial.legendre.leggauss(n); return 0.5*(b-a)*x+0.5*(b+a),0.5*(b-a)*w
def comp(edges,n):
    X=[];W=[]
    for a,b in zip(edges[:-1],edges[1:]):
        x,w=gl(a,b,n); X.append(x);W.append(w)
    return np.concatenate(X),np.concatenate(W)
if __name__=="__main__":
    eps=float(sys.argv[1]); lam=float(sys.argv[2]); al=float(sys.argv[3]); be=float(sys.argv[4]); ga=float(sys.argv[5])
    p=np.array([lam*eps**2,al,be,ga])
    rg,wr=comp(list(np.linspace(0,4,61))+[4.5,5,6,7,9,11,14,18,24,32,42],8)
    ts=np.exp(np.linspace(np.log(0.0015),np.log(60),130)); zs=np.unique(np.concatenate([[0],np.linspace(0.05,3,40),np.linspace(0.7,1.2,26)])); zets=np.array([0,0.5*eps,eps])
    th=theta(zs,zets,ts,eps,p,rg,wr,400)
    i,j,k=np.unravel_index(np.argmax(th),th.shape); print("max Theta-1 = %.3e at z=%.3f zeta=%.3f t=%.4f ; far value 0"%(th[i,j,k]-1,zs[i],zets[j],ts[k]))
    # refine t0 at z=0
    tt=np.exp(np.linspace(np.log(ts[max(k-3,0)]),np.log(ts[min(k+3,ts.size-1)]),400)); t1=theta(np.array([0.0]),np.array([0.0]),tt,eps,p,rg,wr,8)[0,0]; t0=tt[np.argmax(t1)]; print("t0=%.4f, Theta(0,t0)-1=%.4e, max over the grid with z>0: %.4e"%(t0,t1.max()-1,th[1:].max()-1))
    xr,wx=comp([0,0.2,0.4,0.6,0.8,1.0,1.3,1.8,2.5,4,6,9],10)
    he=[0]+list(np.exp(np.linspace(np.log(eps*0.02),0.0,28)))+[1.25,1.5,1.75,2,2.5,3,3.5,4,5,6,7,8,10,12,15,20,28,40,60,100,200,400,1000]
    for nph,m in ((60,6),(120,8)):
        rh,wh=comp(he,m); print("I = %.6e   (nph=%d)"%(Ival(eps,p,t0,xr,wx,rh,wh,nph),nph))
    x,w=gl(0,1,60); pred=2*np.pi**2*np.sum(w*np.array([eta_s(q,eps) for q in x])*(x**2/t0-1)*np.exp(-x**2/(2*t0))*x)
    print("first order prediction in h: %.6e"%pred)
