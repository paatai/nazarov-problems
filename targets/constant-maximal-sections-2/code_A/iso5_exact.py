# Curated by Paata Ivanisvili
# Exact problem in R^5=Sym_0(3) for SO(3)-invariant bodies: h_K(Y)=r(1+phi(X)), X=sqrt6 tr(Y^3)/r^3, r=|Y|, phi=sum c_k P_k(X) (Legendre).
import numpy as np, sys
from numpy.polynomial import legendre as Lg
E=np.zeros((5,3,3)); s2=np.sqrt(2)
E[0]=np.diag([1,-1,0])/s2; E[1]=np.diag([1,1,-2])/np.sqrt(6)
E[2][1,2]=E[2][2,1]=1/s2; E[3][0,2]=E[3][2,0]=1/s2; E[4][0,1]=E[4][1,0]=1/s2
T=np.einsum('aij,bjk,cki->abc',E,E,E); T=sum(T.transpose(p) for p in [(0,1,2),(0,2,1),(1,0,2),(1,2,0),(2,0,1),(2,1,0)])/6*np.sqrt(6)
def jet(Y,c,hess=True):
    # value, gradient, Hessian of r*F(X), F=1+phi ; Y (N,5)
    r2=np.einsum('ni,ni->n',Y,Y); r=np.sqrt(r2); Th=Y/r[:,None]
    p2=np.einsum('abc,na->nbc',T,Th); p1=np.einsum('nbc,nb->nc',p2,Th); X=np.einsum('nc,nc->n',p1,Th)
    F=1+Lg.legval(X,c); F1=Lg.legval(X,Lg.legder(c)); F2=Lg.legval(X,Lg.legder(c,2))
    gX=3*(p1-X[:,None]*Th)            # tangential gradient of X on the sphere (at r=1)
    val=r*F; grad=F[:,None]*Th+F1[:,None]*gX
    if not hess: return val,grad
    # Hessian of the 1-homogeneous extension at r=1: spherical Hessian + F g ; Hess_S X = 6 p2 (tangential part) - 3X g
    P=np.eye(5)[None]-Th[:,:,None]*Th[:,None,:]
    HX=np.einsum('nab,nbc,ncd->nad',P,6*p2,P)-3*X[:,None,None]*P
    H=F2[:,None,None]*gX[:,:,None]*gX[:,None,:]+F1[:,None,None]*HX+F[:,None,None]*P
    return val,grad,H/r[:,None,None]
def quad(n0,n1,n2):
    k=np.arange(1,n0+1); x0=np.cos(k*np.pi/(n0+1)); w0=np.pi/(n0+1)*np.sin(k*np.pi/(n0+1))**2
    z,wz=np.polynomial.legendre.leggauss(2*n1); z=z[n1:]; wz=2*wz[n1:]
    ph=(np.arange(n2)+0.5)*np.pi/n2; wp=np.full(n2,2*np.pi/n2)
    A,B,C=np.meshgrid(x0,z,ph,indexing='ij'); W=(w0[:,None,None]*wz[None,:,None]*wp[None,None,:]).ravel()
    s=np.sqrt(1-A**2); t=np.sqrt(1-B**2)
    return np.stack([A.ravel(),(s*t*np.cos(C)).ravel(),(s*t*np.sin(C)).ravel(),(s*B).ravel()],1),W
def flat(b): return np.array([np.sin(b),np.cos(b),0,0,0])   # placeholder, fixed below
# flat directions: angle beta with X=cos 3beta ; wall at beta=0 : diag(1,1,-2)/sqrt6 has X=sqrt6*(1+1-8)/6^{1.5}=-1 -> use -E1
def fl(b): return -np.cos(b)*E1+np.sin(b)*E0
E0=np.eye(5)[0]; E1=np.eye(5)[1]
def frame(b):
    u=fl(b); v=fl(b+np.pi/2); return u,np.stack([v,np.eye(5)[2],np.eye(5)[3],np.eye(5)[4]])
def sig3(M):
    t1=np.einsum('nii->n',M); M2=M @ M; t2=np.einsum('nii->n',M2); t3=np.einsum('nij,nji->n',M2,M); return (t1**3-3*t1*t2+2*t3)/6
def section(b,s,c,x,W,lam0=None):
    u,B=frame(b); X4=x @ B; lam=np.zeros(len(x)) if lam0 is None else lam0.copy()
    for it in range(30):
        v,g,H=jet(X4+lam[:,None]*u,c); d=g @ u-s; dd=np.einsum('i,nij,j->n',u,H,u); st=-d/dd; lam+=np.clip(st,-0.3,0.3)
        if abs(st).max()<1e-13: break
    v,g,H=jet(X4+lam[:,None]*u,c); Hu=H @ u; dd=Hu @ u; HB=np.einsum('ai,nij,bj->nab',B,H,B); q=Hu @ B.T
    M=HB-q[:,:,None]*q[:,None,:]/dd[:,None,None]; hs=v-lam*s
    return np.sum(W*hs*sig3(M))/4,lam
def proj(b,c,x,W):
    u,B=frame(b); v,g,H=jet(x @ B,c); HB=np.einsum('ai,nij,bj->nab',B,H,B); return np.sum(W*v*sig3(HB))/4
def Mmax(b,c,x,W):
    s=0.0; h=2e-3; lam=None
    for it in range(12):
        A0,lam=section(b,s,c,x,W,lam); Ap,_=section(b,s+h,c,x,W,lam); Am,_=section(b,s-h,c,x,W,lam)
        d1=(Ap-Am)/(2*h); d2=(Ap-2*A0+Am)/h**2; ds=-d1/d2; s+=ds
        if abs(ds)<1e-9: break
    A0,lam=section(b,s,c,x,W,lam); return A0,s
def density(c,X):
    # surface area density det(Hess+h) on S^4 as a function of X: use a generic point of the flat with angle a
    a=np.arccos(np.clip(X,-1,1))/3; Y=np.array([fl(t) for t in a]); v,g,H=jet(Y,c)
    ev=np.linalg.eigvalsh(H); return np.prod(ev[:,1:],1) if True else None, ev
def even_part(codd,K,it=60):
    # solve s_e = 1 for the even part: fixed point f_e = -(Delta+4)^{-1}[sum_{j>=2} sigma_j]_e
    xg,wg=np.polynomial.legendre.leggauss(2*K+8); k=np.arange(K+1); Pk=np.array([Lg.legval(xg,np.eye(K+1)[j]) for j in k])
    c=codd.copy(); lam=9.0*k*(k+1)
    for i in range(it):
        a=np.arccos(xg)/3; Y=np.array([fl(t) for t in a]); v,g,H=jet(Y,c)
        t1=np.einsum('nii->n',H); M2=H @ H; t2=np.einsum('nii->n',M2); M3=M2 @ H; t3=np.einsum('nii->n',M3); t4=np.einsum('nij,nji->n',M2,M2)
        s4=(t1**4-6*t1**2*t2+3*t2**2+8*t1*t3-6*t4)/24
        sk=(Pk*wg) @ s4*(2*k+1)/2; sk[0]-=1; upd=sk/(4-lam); upd[1::2]=0
        c=c-upd
        if abs(upd).max()<1e-14: break
    return c,H,s4
if __name__=="__main__":
    x,W=quad(16,8,16); K=8
    print("ball: vol4 =",proj(0.3,np.zeros(K+1),x,W),np.pi**2/2, Mmax(0.3,np.zeros(K+1),x,W))
    for A in (0.02,0.05,0.08,0.1):
        codd=np.zeros(K+1); codd[1]=A; c,H,s4=even_part(codd,K)
        ev=np.linalg.eigvalsh(H); 
        bs=np.array([1e-9,np.pi/18,np.pi/9,np.pi/6]); P=[proj(b,c,x,W) for b in bs]; M=[Mmax(b,c,x,W)[0] for b in bs]
        g=np.array(P)-np.array(M)
        print(f"A={A}: min eig {np.sort(ev,1)[:,1].min():.3f} P={np.array(P)} gap/A^2={g/A**2}")
