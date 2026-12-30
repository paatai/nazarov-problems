# Curated by Paata Ivanisvili
# concentric spheres with prescribed masses: two different exteriors must give the same radii in the limit
import numpy as np
from radial import kern
def solve(w,kap,s,ext,th,it=300):
    """sum_j w_j kap(r_j/r_i) + ext(r_i) = th r_i^{1+s}; damped Newton in log r"""
    n=len(w); x=np.log(np.cumsum(w))/(s) ; x=np.arange(n)*0.3+x*0.3; h=1e-6
    def F(x):
        R=np.exp(x[None,:]-x[:,None]); K=kap(R)*w[None,:]; return (K.sum(1)+ext(np.exp(x))-th*np.exp((1+s)*x))/np.cumsum(w)
    f=F(x)
    for k in range(it):
        J=np.array([(F(x+h*e)-F(x-h*e))/(2*h) for e in np.eye(n)]).T; d=-np.linalg.solve(J,f); a=min(1,.3/np.abs(d).max())
        gap=np.diff(x); 
        while np.any(np.diff(x+a*d)<=0.2*gap) or np.abs(F(x+a*d)).max()>np.abs(f).max(): 
            a/=2
            if a<1e-9: return x,np.abs(f).max()
        x=x+a*d; f=F(x)
        if np.abs(f).max()<1e-11: break
    return x,np.abs(f).max()
if __name__=="__main__":
    rng=np.random.default_rng(5)
    for d,s in ((2,1.5),(3,2.5)):
        kap,W1=kern(d,s)
        for name,mk in (("equal masses",lambda n:np.ones(n)),("random exp(1.5 x)",lambda n:np.exp(1.5*np.random.default_rng(11).normal(size=60))[:n])):
            for n in (6,12,24,40):
                w=mk(n); x,e1=solve(w,kap,s,lambda r:0*r,1.0); y,e2=solve(w,kap,s,lambda r:50*w.sum()*kap(200*w.sum()/r),0.0) if False else solve(w,kap,s,lambda r:0*r-r**(3.0+s),0.0)
                print("d,s",d,s,name,"n",n,"r_1/r_0, r_2/r_0: linear trap %.5f %.5f | cubic trap %.5f %.5f"%(np.exp(x[1]-x[0]),np.exp(x[2]-x[0]),np.exp(y[1]-y[0]),np.exp(y[2]-y[0])),"err %.0e %.0e"%(e1,e2),flush=True)
