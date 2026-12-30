# Curated by Paata Ivanisvili
import numpy as np
rng=np.random.default_rng(1)
def setup(n):
    P=rng.normal(size=n)+1j*rng.normal(size=n)
    d=np.abs(P[:,None]-P[None,:]); np.fill_diagonal(d,np.inf)
    e=np.min(d,axis=1)/22
    # need |s-s'|>=22 max(eps): eps_s<=min dist/22 suffices
    return P,e
def sol(P,e,z):
    n=len(P); k=-np.log(np.abs(P[:,None]-P[None,:])+np.diag(e)); A=np.zeros((n+1,n+1)); A[:n,:n]=k; A[:n,n]=1; A[n,:n]=1
    r=np.append(-np.log(np.abs(z-P)),1); x=np.linalg.solve(A,r); return x[:n],-x[n]
worst=1; 
for t in range(300):
    n=rng.integers(3,30); P,e=setup(n+1); m=P[-1]; em=e[-1]; S=P[:-1]; es=e[:-1]
    z=rng.normal()+1j*rng.normal()
    if np.any(np.abs(z-P)<2*e): continue
    p,c=sol(S,es,z); pp,cc=sol(P,e,z); pm,cm=sol(S,es,m)
    Gzm=-np.log(abs(z-m))+p @ np.log(np.abs(S-m))+c; Gmm=-np.log(em)+pm @ np.log(np.abs(S-m))+cm
    assert abs(pp[-1]-Gzm/Gmm)<1e-8 and np.allclose(pp[:-1],p-pp[-1]*pm,atol=1e-8) and abs(cc-(c-pp[-1]*cm))<1e-8
    assert Gmm>=np.log(20)-1e-9 and p.min()>-1e-10 and c>-1e-10 and Gzm>-1e-10
    worst=min(worst,p.min())
print('ok',worst)
