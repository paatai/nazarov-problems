# Curated by Paata Ivanisvili
"""As universal_certificate.py, with one extra scalar multiplier kappa for the identity that holds when the centre o is a critical point of |g-o| on conv P under projective maps of the ball:
   int_K [ (d+2) <Nv,x> <x,v> - (1+(d+1) gamma0^2) <Nv,v> ] dx = 0,   gamma0=|g|.
Pointwise condition: sym D Psi - G I - kappa A(x) >= 0,  A(x) = (d+2) <x,v> sym(x v^T) - (1+(d+1) gamma0^2) v v^T.   gamma0 is fixed to c_d.  usage: python3 critical_certificate.py d nr nth"""
import sys,time,numpy as np,cvxpy as cp,scipy.sparse as sp
from universal_certificate import mesh,cd
def solve(d,nr,nth,g0=None,kap=True,full=True,tol=None):
    g0=g0 or cd(d); P,T=mesh(nr,nth); n=len(P); m=len(T); r,t=P[:,0],P[:,1]
    x,y=r[T],t[T]; D=(x[:,1]-x[:,0])*(y[:,2]-y[:,0])-(x[:,2]-x[:,0])*(y[:,1]-y[:,0])
    gx=np.c_[y[:,1]-y[:,2],y[:,2]-y[:,0],y[:,0]-y[:,1]]/D[:,None]; gy=np.c_[x[:,2]-x[:,1],x[:,0]-x[:,2],x[:,1]-x[:,0]]/D[:,None]
    row=np.repeat(np.arange(m),3); Dx=sp.csr_matrix((gx.ravel(),(row,T.ravel())),(m,n)); Dy=sp.csr_matrix((gy.ravel(),(row,T.ravel())),(m,n))
    psi=cp.Variable(n,nonneg=True); H=cp.Variable(n); g=cp.Variable(); k0=cp.Variable(); con=[H[np.where(r==0)[0]]==0]; a=Dx@H; px=Dx@psi; py=Dy@psi
    if full: V=cp.Variable(n); con.append(cp.SOC(psi,cp.vstack([H,V]))); b=(Dy@H+Dx@V)/2; c=Dy@V
    else: con.append(cp.abs(H)<=psi)
    if not kap: con.append(k0==0)
    for k in range(3):
        i=T[:,k]; S=sp.csr_matrix((np.ones(m),(np.arange(m),i)),(m,n)); G=d*(S@psi)+cp.multiply(r[i],px)+cp.multiply(t[i],py)-g+t[i]
        if full:
            bb=b-k0*(d+2)*t[i]*r[i]/2; cc=c-k0*((d+2)*t[i]**2-(1+(d+1)*g0**2)); con.append(cp.SOC(a+cc-2*G,cp.vstack([2*bb,a-cc])))
        else: con.append(a>=G)
        if d>2: con.append(S@H-cp.multiply(r[i],G)>=0)
    pr=cp.Problem(cp.Minimize(g),con); t0=time.time(); pr.solve(solver=cp.CLARABEL); return g.value,k0.value,pr.status,time.time()-t0
if __name__=='__main__':
    d=int(sys.argv[1])
    for nr in map(int,sys.argv[2].split(',')):
        h=solve(d,nr,2*nr,full=False); u=solve(d,nr,2*nr,kap=False); c=solve(d,nr,2*nr)
        print('d=%d nr=%d c_d=%.5f | excess: horizontal N %.5f, universal %.5f, with multiplier %.5f (kappa=%.4f) | extra over horizontal: %.5f -> %.5f'%(d,nr,cd(d),h[0]-cd(d),u[0]-cd(d),c[0]-cd(d),c[1],u[0]-h[0],c[0]-h[0]),c[2],'%.0fs'%(h[3]+u[3]+c[3]),flush=True)
