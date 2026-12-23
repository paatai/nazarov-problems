# Curated by Paata Ivanisvili.
# plane against one variable for non-even p, polar grid
import sys
import numpy as np
from core1 import herm,OneD
from scipy.optimize import minimize
def run(p,d,D,t,starts=8,seed=0,nr=260,na=240):
    e=np.linspace(0,1,nr//5+1); xg,wg=np.polynomial.legendre.leggauss(5); h=.5*(e[1]-e[0]); q=(e[:-1,None]+h+h*xg[None]).ravel(); wq=np.tile(wg*h,len(e)-1)
    R=np.sqrt(2*D*max(p,2)/2)+8; r=R*q; wr=wq*R*r*np.exp(-r*r/2); th=2*np.pi*(np.arange(na)+.5)/na
    X=np.outer(r,np.cos(th)).ravel(); Y=np.outer(r,np.sin(th)).ravel(); W=np.repeat(wr,na)/na
    HX=herm(D,X); HY=herm(D,Y); idx=[(a,b) for a in range(D+1) for b in range(D+1) if d<=a+b<=D]; V=np.array([HX[a]*HY[b] for a,b in idx]); lev=np.array([a+b for a,b in idx])
    sc=(np.abs(V)**p@W)**(1/p); V=V/sc[:,None]; S=np.exp(-t*(lev-d)); rng=np.random.default_rng(seed)
    def fun(a):
        f=a@V; g=(a*S)@V; af=np.abs(f); ag=np.abs(g); F=W@af**p; G=W@ag**p
        return -(np.log(G)-np.log(F))/p, -(S*(V@(W*ag**(p-1)*np.sign(g)))/G-(V@(W*af**(p-1)*np.sign(f)))/F)
    o=OneD(p,d,D,t,m=9601); b1=o.opt(starts=16,seed=1); c1=b1[1]/o.sc; best=(9,)
    for s in range(starts):
        if s==0: a=np.array([c1[i[0]-d] if i[1]==0 else 0 for i in idx])*sc; a=a/np.linalg.norm(a)+1e-2*rng.standard_normal(len(idx))
        elif s==1: a=np.array([1.0*(i==(1,1)) for i in idx])+1e-2*rng.standard_normal(len(idx))
        else: a=rng.standard_normal(len(idx))*np.exp(-.4*(lev-d))
        z=minimize(fun,a,jac=True,method='L-BFGS-B',options=dict(maxiter=1500,ftol=1e-13,gtol=1e-8))
        if z.fun<best[0]: best=(z.fun,z.x/sc,s)
    c=best[1]; c=c/np.abs(c).max(); top=sorted(zip(np.abs(c),idx,c),reverse=True)[:6]
    print("p=%.3f (%d,%d) t=%g: one variable %.5f, plane %.5f (start %d)  %s | largest h-coefficients %s"%(p,d,D,t,b1[0],-best[0],best[2],'PLANE LARGER' if -best[0]>b1[0]+3e-4 else '',[(i,round(float(v),2)) for _,i,v in top]),flush=True)
if __name__=="__main__":
    for p,d,D,t in [(4/3,2,6,.2),(4/3,2,10,.2),(4/3,2,14,.2),(1.5,2,6,.2),(1.5,2,12,.2),(1.2,2,12,.2)]: run(p,d,D,t)
