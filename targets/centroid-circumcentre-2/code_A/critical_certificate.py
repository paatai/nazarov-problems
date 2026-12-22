# Curated by Paata Ivanisvili
"""As universal_certificate.py, with one extra scalar multiplier kappa for the identity that holds when the centre o is a critical point of |g-o| on conv P under projective maps of the ball:
   int_K [ (d+2) <Nv,x> <x,v> - (1+(d+1) gamma0^2) <Nv,v> ] dx = 0,   gamma0=|g|,   and a second multiplier kappa2 for int_K (<Nv,x>-gamma0 <Nv,v>) dx = 0 (that is g = gamma0 v).
Pointwise condition: sym D Psi - G I - kappa A(x) - kappa2 B(x) >= 0,  A(x) = (d+2) <x,v> sym(x v^T) - (1+(d+1) gamma0^2) v v^T,  B(x) = sym(x v^T) - gamma0 v v^T.   gamma0 is fixed to c_d.  usage: python3 critical_certificate.py d nr nth"""
import sys,time,numpy as np,cvxpy as cp,scipy.sparse as sp
from universal_certificate import mesh,cd
def solve(d,nr,nth,g0=None,kap=True,full=True,tol=None,kap2=True):
    g0=g0 or cd(d); P,T=mesh(nr,nth); n=len(P); m=len(T); r,t=P[:,0],P[:,1]
    x,y=r[T],t[T]; D=(x[:,1]-x[:,0])*(y[:,2]-y[:,0])-(x[:,2]-x[:,0])*(y[:,1]-y[:,0])
    gx=np.c_[y[:,1]-y[:,2],y[:,2]-y[:,0],y[:,0]-y[:,1]]/D[:,None]; gy=np.c_[x[:,2]-x[:,1],x[:,0]-x[:,2],x[:,1]-x[:,0]]/D[:,None]
    row=np.repeat(np.arange(m),3); Dx=sp.csr_matrix((gx.ravel(),(row,T.ravel())),(m,n)); Dy=sp.csr_matrix((gy.ravel(),(row,T.ravel())),(m,n))
    psi=cp.Variable(n,nonneg=True); H=cp.Variable(n); g=cp.Variable(); k0=cp.Variable(); k2=cp.Variable(); con=[H[np.where(r==0)[0]]==0]; a=Dx@H; px=Dx@psi; py=Dy@psi
    if full: V=cp.Variable(n); con.append(cp.SOC(psi,cp.vstack([H,V]))); b=(Dy@H+Dx@V)/2; c=Dy@V
    else: con.append(cp.abs(H)<=psi)
    if not kap: con.append(k0==0)
    if not kap2: con.append(k2==0)
    for k in range(3):
        i=T[:,k]; S=sp.csr_matrix((np.ones(m),(np.arange(m),i)),(m,n)); G=d*(S@psi)+cp.multiply(r[i],px)+cp.multiply(t[i],py)-g+t[i]
        if full:
            tr=t[i]*r[i]*(d+2)/2; tt=(d+2)*t[i]**2-(1+(d+1)*g0**2); bb=b-k0*tr-k2*(r[i]/2); cc=c-k0*tt-k2*(t[i]-g0); con.append(cp.SOC(a+cc-2*G,cp.vstack([2*bb,a-cc])))
        else: con.append(a>=G)
        if d>2: con.append(S@H-cp.multiply(r[i],G)>=0)
    pr=cp.Problem(cp.Minimize(g),con); t0=time.time(); pr.solve(solver=cp.CLARABEL); return g.value,k0.value,pr.status,time.time()-t0,k2.value
if __name__=='__main__':
    d=int(sys.argv[1])
    for nr in map(int,sys.argv[2].split(',')):
        h=solve(d,nr,2*nr,full=False); a=solve(d,nr,2*nr,kap2=False); c=solve(d,nr,2*nr); e=(d+1)*cd(d)/d
        print('d=%d nr=%d c_d=%.5f | excess: horizontal N %.5f, one multiplier %.5f, two multipliers %.5f | extra over horizontal: %.5f -> %.5f | kappa1=%.4f kappa2=%.4f mu(eta)=%.4f'%(d,nr,cd(d),h[0]-cd(d),a[0]-cd(d),c[0]-cd(d),a[0]-h[0],c[0]-h[0],c[1],c[4],c[1]*(d+2)*e+c[4]),c[2],'%.0fs'%(h[3]+a[3]+c[3]),flush=True)
