# Curated by Paata Ivanisvili
"""Addition E: the eigenvalue 0 of (D+D*)/2 on H(Z_M) is simple (two smallest moduli of eigenvalues, smallest gap)."""
import numpy as np, scipy.linalg as sl
from scipy.optimize import brentq
def example(n,dl=0.1):
    j=np.arange(-n,n+1)
    with np.errstate(divide="ignore"):
        r=np.where(j==0,0.0,(-1.0)**j*dl/np.abs(j))
    r[n]=1-r.sum()
    R=lambda z:np.sum(r/(z-2*np.pi*j)); zs=[]
    for k in range(1,n+1):
        p=2*np.pi*k; left=r[n+k]>0
        a,b=(p-np.pi/2,p-1e-9) if left else (p+1e-9,p+np.pi/2)
        zs.append(brentq(R,a,b,xtol=1e-13))
    return np.array(zs)
for n,M in ((1,2),(1,5),(2,3),(2,10),(5,6),(5,20),(5,100),(20,21),(20,80),(80,320)):
    z=example(n); far=2*np.pi*np.arange(n+1,M+1)
    xi=np.concatenate([-far[::-1],-z[::-1],[0],z,far])
    d=xi[None,:]-xi[:,None]; G=np.sinc(d/(2*np.pi))
    lam=sl.eigh(0.5*(xi[:,None]+xi[None,:])*G,G,eigvals_only=True)
    a=np.sort(np.abs(lam)); sep=np.diff(np.sort(xi)).min()
    g=np.sort(lam); gaps=np.diff(g).min()
    print(n,M,'two smallest |eigenvalues| %.1e %.4f   smallest gap %.4f   separation %.4f'%(a[0],a[1],gaps,sep))
