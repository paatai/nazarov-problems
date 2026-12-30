# Curated by Paata Ivanisvili
# Exact Gaussian density of the two sheets, p=2, n=3: D(z,u,t)=Theta((z,u e),t)-1 =
#   P_t[ (1+h^2 H) (1/2)sum_{+-} exp(-(+-h eta-u)^2/2t) ](z)-1; radial functions of x in R^2.
import numpy as np
from scipy.special import ive
from scipy.optimize import minimize
from two_sheets import panels, field, predict
def dens(z,u,t,h,eta,H,rmax):
    st=np.sqrt(t); lo,hi=0.0,rmax
    e=np.unique(np.clip(np.concatenate([np.linspace(lo,hi,41),z+st*np.linspace(-9,9,37)]),lo,hi)); r,w=panels(e,8)
    e1=h*eta(r); a=-(e1-u)**2/(2*t); b=-(e1+u)**2/(2*t); hh=h*h*H(r)
    if u==0: f=np.expm1(a)*(1+hh)+hh
    else: f=.5*(np.expm1(a)+np.expm1(b))*(1+hh)+hh        # minus 1; outside rmax: flat plane
    k=np.exp(-(r-z)**2/(2*t))*ive(0,r*z/t)*r/t
    v=np.sum(w*k*f)
    if u!=0:
        r2,w2=panels(np.clip(np.unique(np.concatenate([[rmax],z+st*np.linspace(-9,9,37),[rmax+9*st]])),rmax,None),8)
        v+=np.expm1(-u*u/(2*t))*np.sum(w2*np.exp(-(r2-z)**2/(2*t))*ive(0,r2*z/t)*r2/t)
    return v
def search(h,eta,H,rmax,tmin=1e-7,tmax=1e4,zmax=6.0,nt=90,nz=40):
    T=np.geomspace(tmin,tmax,nt); best=[]
    for t in T:
        Z=np.unique(np.concatenate([np.linspace(0,zmax,nz),np.linspace(0,1,9)*(zmax+3*np.sqrt(t))]))
        for z in Z: best.append((dens(z,0,t,h,eta,H,rmax),z,t))
    best.sort(reverse=True); top=best[0][0]; loc=[]
    for v,z,t in best[:60]:                                 # local refinement of the best grid points
        r=minimize(lambda q:-dens(abs(q[0]),0,np.exp(q[1]),h,eta,H,rmax)/top,[z,np.log(t)],method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-13,maxiter=600))
        loc.append((-r.fun*top,abs(r.x[0]),np.exp(r.x[1])))
    loc.sort(reverse=True); return loc
if __name__=='__main__':
    print('Curated by Paata Ivanisvili'); eta=lambda r:np.maximum(1-r*r,0)
    print('(1) examples of the text: a b g lambda h | max(Theta)-1, |z0|, t0 | number of different local maxima among the best 60 starts | max over u != 0, minus max | I at the maximum | first order')
    for a,b,g,lam,h in ((.2,.6,1.2,4.5,.02),(.2,.6,1.2,4.5,.05),(.15,1.2,1.5,3.2,.10)):
        H=lambda r:lam*(np.exp(-r*r/(2*a))-g*a/b*np.exp(-r*r/(2*b))); L=search(h,eta,H,9*np.sqrt(b))
        v,z,t=L[0]; pts={(round(x[1],3),round(x[2],3)) for x in L if x[0]>v*(1-1e-6)}
        off=max(dens(zz,u,tt,h,eta,H,9*np.sqrt(b)) for zz in np.linspace(0,1.5,7) for tt in np.geomspace(1e-5,3,40) for u in h*np.array([.05,.2,.5,1,1.5]))
        print(a,b,g,lam,h,'| %.4e %.1e %.4f |'%(v,z,t),pts,'| %.1e | %.5f | %.4f'%(off-v,field(h,eta,H,t,2,rmax=6),predict(h,eta,t,2)),flush=True)
