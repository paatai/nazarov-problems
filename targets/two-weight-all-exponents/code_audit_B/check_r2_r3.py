# Curated by Paata Ivanisvili
# Remarks R2, R3 of the hostile audit of N017 B.
# (R3) finite planar measures on two separated squares S, S': HS = int int (x_1-y_1)^2 ds dw against the tests on 1_S and 1_S' only.
# (R2) P=|x-y|^2: A_P (P=|x-y|^2, kernel order n+2) against the one-tailed A_2 constants with a hole, n=1,2, with common point masses.
import numpy as np
rng=np.random.default_rng(7)
def r3(L0,K,L):
    S=rng.uniform(-.5,.5,(K,2)); ang=rng.uniform(0,2*np.pi)
    if rng.random()<.5: ang=np.pi/2+rng.normal()*10**rng.uniform(-6,-1)
    X=rng.uniform(-.5,.5,(L,2))+L0*np.array([np.cos(ang),np.sin(ang)])
    if rng.random()<.6:   # both sets close to one vertical line
        S[:,0]=np.clip(10**rng.uniform(-5,-1)*rng.normal(size=K),-.5,.5); X[:,0]=np.clip(10**rng.uniform(-5,-1)*rng.normal(size=L),-.5,.5)
        X[:,1]=L0+rng.uniform(-.5,.5,L)
    s=10**rng.uniform(-6,6,K); w=10**rng.uniform(-6,6,L)
    d=X[:,None,:]-S[None,:,:]; k=d[...,0]/np.sum(d*d,-1)**1.5
    HS=np.einsum('i,ij,j->',w,d[...,0]**2,s)*L0**-6.
    t1=np.sum(w*(k @ s)**2)/s.sum(); t2=np.sum(s*(k.T @ w)**2)/w.sum()
    return HS/(t1+t2)
for L0 in (6.,12.,40.):
    v=[r3(L0,rng.integers(1,9),rng.integers(1,9)) for _ in range(20000)]
    print('R3: distance/side=%5.0f  max of HS/(test on 1_S + dual test on 1_S\')=%.3f  min=%.3f'%(L0,max(v),min(v)))
def cubes(pts,n,rng,N=4000):
    ls=10**rng.uniform(-5,1.5,N); c=pts[rng.integers(0,len(pts),N)]+rng.uniform(-.7,.7,(N,n))*ls[:,None]; return ls,c
def r2(n,K):
    Y=rng.uniform(0,1,(K,n))*10**rng.uniform(-4,0,(K,1)); X=rng.uniform(0,1,(K,n))*10**rng.uniform(-4,0,(K,1))
    j=rng.integers(1,K); X[:j]=Y[:j]                      # common point masses
    s=10**rng.uniform(-4,4,K); w=10**rng.uniform(-4,4,K)
    A=AP=0.
    ls,cs=cubes(np.vstack([X,Y]),n,rng)
    D=np.sqrt(np.sum((X[:,None]-Y[None])**2,-1))
    for l,c in zip(ls,cs):
        ix=np.all(abs(X-c)<=l/2,1); iy=np.all(abs(Y-c)<=l/2,1)
        dy=l+np.sqrt(np.sum((Y-c)**2,1)); dx=l+np.sqrt(np.sum((X-c)**2,1))
        A=max(A,w[ix].sum()*np.sum((s/dy**(2*n))[~iy]),s[iy].sum()*np.sum((w/dx**(2*n))[~ix]))
        AP=max(AP,np.einsum('i,ij,j->',w[ix],D[ix]**4,s/dy**(2*n+4)),np.einsum('j,ij,i->',s[iy],D[:,iy]**4,w/dx**(2*n+4)))
    return AP/A
for n in (1,2):
    v=[r2(n,int(rng.integers(3,9))) for _ in range(150)]
    print('R2: n=%d  A_P^2/A^2 (P=|x-y|^2, hole in A, common point masses, 150 random pairs): max %.3f'%(n,max(v)))
