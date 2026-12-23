# Curated by Paata Ivanisvili
"""Numerical experiment: certificate for a fixed tilt tau.  Every N>=0 with trace 1 and <Nv,v>=tau^2 is a convex combination of e(x)e with |e|=1, <e,v>=tau (rank-one decomposition).
Condition at each point, for all unit e=(sqrt(1-tau^2) e_h, tau): <e, D Psi e> >= G.   usage: python3 equal_tilt.py d nr tau1,tau2,..."""
import sys,time,numpy as np,cvxpy as cp,scipy.sparse as sp
from universal_certificate import mesh,cd
def solve(d,nr,nth,tau,mult=False):
    P,T=mesh(nr,nth); n=len(P); m=len(T); r,t=P[:,0],P[:,1]
    x,y=r[T],t[T]; D=(x[:,1]-x[:,0])*(y[:,2]-y[:,0])-(x[:,2]-x[:,0])*(y[:,1]-y[:,0])
    gx=np.c_[y[:,1]-y[:,2],y[:,2]-y[:,0],y[:,0]-y[:,1]]/D[:,None]; gy=np.c_[x[:,2]-x[:,1],x[:,0]-x[:,2],x[:,1]-x[:,0]]/D[:,None]
    row=np.repeat(np.arange(m),3); Dx=sp.csr_matrix((gx.ravel(),(row,T.ravel())),(m,n)); Dy=sp.csr_matrix((gy.ravel(),(row,T.ravel())),(m,n))
    psi=cp.Variable(n,nonneg=True); H=cp.Variable(n); V=cp.Variable(n); g=cp.Variable(); k1=cp.Variable(); k2=cp.Variable(); g0=cd(d)
    con=[cp.SOC(psi,cp.vstack([H,V])),H[np.where(r==0)[0]]==0]
    con+=[k1==0,k2==0] if not mult else [cp.abs(k1)<=20,cp.abs(k2)<=20]
    a=Dx@H; b=(Dy@H+Dx@V)/2; c=Dy@V; px=Dx@psi; py=Dy@psi; s2=1-tau**2
    for k in range(3):
        i=T[:,k]; S=sp.csr_matrix((np.ones(m),(np.arange(m),i)),(m,n)); G=d*(S@psi)+cp.multiply(r[i],px)+cp.multiply(t[i],py)-g+t[i]
        tr=t[i]*r[i]*(d+2)/2; tt=(d+2)*t[i]**2-(1+(d+1)*g0**2); bb=b-k1*tr-k2*(r[i]/2); cc=c-k1*tt-k2*(t[i]-g0)
        for z in ((1,-1) if d==2 else (1,.5,0,-.5,-1)):
            if z*z==1: con.append(s2*a+2*tau*s2**.5*z*bb+tau**2*cc>=G)
            else: con.append(cp.multiply(r[i],s2*z*z*a+2*tau*s2**.5*z*bb+tau**2*cc-G)+s2*(1-z*z)*(S@H)>=0)
    pr=cp.Problem(cp.Minimize(g),con); t0=time.time(); pr.solve(solver=cp.CLARABEL); return g.value,pr.status,time.time()-t0,k1.value,k2.value
if __name__=='__main__':
    d,nr=int(sys.argv[1]),int(sys.argv[2]); base=None
    for tau in map(float,sys.argv[3].split(',')):
        g=solve(d,nr,2*nr,tau); base=g[0] if base is None else base
        print('d=%d nr=%d tau=%.3f: gamma-c_d=%.5f, minus value at first tau: %+.5f'%(d,nr,tau,g[0]-cd(d),g[0]-base),g[1],'%.0fs'%g[2],flush=True)
