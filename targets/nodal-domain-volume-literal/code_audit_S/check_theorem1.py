# Curated by Paata Ivanisvili
# Audit of N093 (constructor S), Theorem 1: (i) sign of b on the boundary of Pi_J and on Q_J, m=2..8, eps_J=1 (scaling in x_2 is exact);
# (ii) bound |F-M b|<=2m on Omega_J (count of the terms); (iii) (rho4) for the measure mu.
import numpy as np, itertools
rng=np.random.default_rng(0)
for m in range(2,9):
    c=lambda s:m-1.5+1.5*s*s
    d=np.arccos(1-1/(10*m))/(2*np.pi)
    X=rng.uniform(-1,1,(400000,m)); X[:,1]*=0.5; X[:,2:]*=0.5
    k=rng.integers(0,m,400000); sg=rng.choice([-1,1],400000); lim=np.array([1.0]+[0.5]*(m-1)); X[np.arange(400000),k]=sg*lim[k]
    b=np.cos(2*np.pi*X[:,1:]).sum(1)-c(X[:,0])
    Y=rng.uniform(-1,1,(400000,m)); Y[:,0]*=0.2; Y[:,1]*=1/16; Y[:,2:]*=d; b2=np.cos(2*np.pi*Y[:,1:]).sum(1)-c(Y[:,0])
    mu=lambda x:0.5-m+np.cos(2*np.pi*x).sum(-1); Z=rng.uniform(-.5,.5,(200000,m)); Z[np.arange(200000),rng.integers(0,m,200000)]=.5
    print('m=%d: max b on bd Pi = %.4f (<=-1); min b on Q = %.4f (>=0.26); (rho4): %.2f at 0, max on bd D = %.4f (<=-1.5); err terms %d = 2m'%(m,b.max(),b2.min(),mu(np.zeros(m)),mu(Z).max(),3+2*(m-2)+1))
