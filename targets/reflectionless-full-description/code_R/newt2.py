# Curated by Paata Ivanisvili
import numpy as np, sys
from nonlin2 import *
s=1.5; k0=1.858247149; th=setup(s)
def run(eps,u,nh=3,ns=3,it=7):
    def res(u):
        Fx,Fy=field(u[0],np.concatenate([[eps],u[1:nh]]),u[nh:],s,th)
        return np.concatenate([[2*(Fy*np.cos((2*i+1)*th)).mean() for i in range(nh)],[2*(Fx*np.sin((2*i+2)*th)).mean() for i in range(ns)]]),max(abs(Fx).max(),abs(Fy).max())
    r,mx=res(u); print(" start",abs(r).max(),flush=True)
    for n in range(it):
        J=np.zeros((6,6))
        for i in range(6): d=np.zeros(6); d[i]=1e-4; J[:,i]=(res(u+d)[0]-res(u-d)[0])/2e-4
        if n==0: print(" J diag",np.round(np.diag(J),3),"cond",np.linalg.cond(J))
        st=np.linalg.solve(J,r); t=1.0
        while t>1e-3:
            r2,m2=res(u-t*st)
            if abs(r2).max()<abs(r).max(): break
            t/=2
        u,r,mx=u-t*st,r2,m2; print(" it",n,"step",t,"mode res %.2e"%abs(r).max(),"max|F| %.2e"%mx,"k %.6f"%u[0],flush=True)
        if abs(r).max()<1e-9: break
    return u,mx
eps=float(sys.argv[1]); u,mx=run(eps,np.array([k0,0,0,-1.8*eps**2,0,0.])); print("eps",eps,"u",u,"(k-xi0)/eps^2",(u[0]-k0)/eps**2,"max|F|",mx)
