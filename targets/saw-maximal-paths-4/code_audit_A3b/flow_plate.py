"""Lemmas 3 and 4 in d = 3 (evidence only): F(Pi) for oblique plates Pi = A x [-h,2h] and for the translate Pi+z',
z' = lattice vector next to (3h+3 sqrt 3) nu, site percolation with p = 0.36, 0.45, 0.6 (p_c^site(Z^3) = 0.3116...).
F = largest number of vertex-disjoint open crossings (maximal flow with vertex capacity 1)."""
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_flow
rng=np.random.default_rng(11); d=3
def plate(nu,W,a,h,z):
    R=int(a+4*h)+3; g=np.stack(np.meshgrid(*[np.arange(-R,R+1)]*3,indexing='ij'),-1).reshape(-1,3); l=g@nu; q=g@W
    return g[(np.abs(q)<=a/2).all(1)&(l>=-h)&(l<=2*h)]+z
def flow(P,nu,z,h,op):
    P=P[op[tuple(P.T)]]; n=len(P); ix=-np.ones(op.shape,int); ix[tuple(P.T)]=np.arange(n); l=(P-z)@nu; r=[np.arange(n)]; c=[np.arange(n)+n]
    for e in np.vstack([np.eye(3,dtype=int),-np.eye(3,dtype=int)]):
        j=ix[tuple((P+e).T)]; m=j>=0; r.append(np.nonzero(m)[0]+n); c.append(j[m])
    lo=np.nonzero(l<-h+1)[0]; hi=np.nonzero(l>2*h-1)[0]; r+=[np.full(len(lo),2*n),hi+n]; c+=[lo,np.full(len(hi),2*n+1)]
    r=np.concatenate(r); c=np.concatenate(c); return maximum_flow(csr_matrix((np.ones(len(r),np.int32),(r,c)),shape=(2*n+2,2*n+2)),2*n,2*n+1).flow_value
for a,h in [(16,4),(28,5),(44,6)]:
    for p in (.36,.45,.6):
        X=[];D=[]
        for i in range(14 if a<40 else 8):
            Q=np.eye(3) if i%4==0 else np.linalg.qr(rng.normal(size=(3,3)))[0]; nu=Q[:,0]; W=Q[:,1:]
            z1=np.round((3*h+3*3**.5)*nu).astype(int); S=2*(int(a+8*h)+12); z=np.full(3,S//2); op=rng.random((S,S,S))<p
            P=plate(nu,W,a,h,np.zeros(3,int)); f=flow(P+z,nu,z,h,op); g=flow(P+z+z1,nu,z+z1,h,op); X+=[f/a**2,g/a**2]; D.append(abs(f-g)/a**2)
        print("a=%d h=%d p=%.2f: F/a^2 mean %.3f min %.3f max %.3f;  |F-F'|/a^2 mean %.4f max %.4f"%(a,h,p,np.mean(X),min(X),max(X),np.mean(D),max(D)),flush=True)
