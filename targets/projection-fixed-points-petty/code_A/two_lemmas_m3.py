# Curated by Paata Ivanisvili
# Test for constructor_A3.md, Lemmas 1 and 2 with m=3 (exact sums over discrete measures).
import numpy as np, itertools
from scipy.optimize import minimize
rng=np.random.default_rng(7)
def setup(U):
    n=len(U); T=np.array(list(itertools.product(range(n),repeat=3))); u=U[T]; D=np.linalg.det(u)
    H=lambda p: np.abs(np.einsum('i,abi->ab',p,np.cross(U[:,None],U[None]))).sum()
    HU=np.array([H(x) for x in U]); Z=np.abs(D).sum(); return T,u,D,H,HU,Z
def Rmin(U):
    T,u,D,H,HU,Z=setup(U)
    def R(p):
        p=p/H(p); s=0
        for i in range(3):
            w=u.copy(); w[:,i]=p; s+=np.minimum(np.abs(D),np.abs(np.linalg.det(w))*HU[T[:,i]]).sum()
        return s/Z
    vals=[R(x) for x in list(U)+list(rng.normal(size=(300,3)))]
    best=min(vals); x0=(list(U)+[None]*0)[int(np.argmin(vals[:len(U)]))]
    return best
U4=np.array([[1,0,0],[0,1,0],[0,0,1],[1,1,1.]]); Up=np.array([[1,0,0],[.5,.9,0],[-.5,.9,0],[0,0,1.]]); U3=np.eye(3)
print('Lemma 1, min R(p,1):  4 generic segments',round(Rmin(U4),4),'  prism over a hexagon (isolated line)',round(Rmin(Up),4),'  cube',round(Rmin(U3),4))
def ratio(U,L,P):        # omega = sum P_k delta_{L_k}, mean 0
    T,u,D,H,HU,Z=setup(U); n=len(U); m=len(L); val=L@U.T      # val[k,i]=l_k.u_i
    rhs=(P[:,None]*np.abs(val)).sum(); lhs=0
    for t,(idx,d) in enumerate(zip(T,D)):
        if abs(d)<1e-12: continue
        C=np.linalg.solve(U[idx].T,U.T)                        # u_x = sum C[i,x] u_idx[i]
        A=[val[:,idx[i]] for i in range(3)]
        X=(A[0][:,None,None,None]*C[0]+A[1][None,:,None,None]*C[1]+A[2][None,None,:,None]*C[2])
        W=P[:,None,None]*P[None,:,None]*P[None,None,:]
        lhs+=abs(d)*(W[...,None]*np.abs(X)).sum()
    return lhs/Z/rhs
for name,U in (('4 generic segments',U4),('prism over a hexagon',Up),('cube',U3)):
    r=[]
    for _ in range(40):
        k=rng.integers(2,5); L=rng.normal(size=(k,3)); P=rng.random(k); P/=P.sum(); L-=P@L; r.append(ratio(U,L,P))
    a=np.array([[0,0,1.],[0,0,-1.]]); r2=ratio(U,a,np.array([.5,.5]))
    print('Lemma 2, smallest ratio of the first moments:',name,round(min(r),4),'; l = +-e3:',round(r2,4))
