# Curated by Paata Ivanisvili
"""M(phi)/M(0)-1 at finite tilt towards / away from a vertex, family T = min(sqrt(1-|xi|^2), min_j w_j/c_j), c=(c1,c2,..,c2);
common samples, symmetrized over the position of the special vertex. Numerical evidence only."""
import numpy as np, sys
from scipy.optimize import minimize
from multiprocessing import Pool
def run(a):
    n,k,N,seed=a
    rng=np.random.default_rng(seed); kap=(k+1)/(k+2); g=rng.exponential(size=(N,n+1)); w=g/g.sum(1)[:,None]
    r=np.sqrt(np.maximum((1-(w*w).sum(1))*(n+1)/n,0)); srt=np.sort(w,1); m1=srt[:,0]; m2=srt[:,1]
    others=np.where(w==m1[:,None],m2[:,None],m1[:,None])          # min over the other coordinates, for each j
    R=np.repeat(r[:,None],n+1,1)
    def J(c1,c2,phi,sg):
        T=np.minimum(R,np.minimum(w/max(c1,1e-9),others/max(c2,1e-9))); W=T**(k+1); S=W.sum()
        s=np.sin(phi)*sg; Ew=(W*w).sum()/S; EH=kap*(W*T).sum()/S
        return np.cos(phi)*EH+s*(Ew-(1-Ew)/n)
    f0=minimize(lambda x:-J(x[0]**2,x[0]**2,0,1),[0.2],method='Nelder-Mead',options=dict(xatol=1e-5,fatol=1e-10)); M0=-f0.fun; c0=f0.x[0]
    out=[]
    for phi in (0.15,0.3):
        for sg in (1,-1):
            best=max(-minimize(lambda x:-J(x[0]**2,x[1]**2,phi,sg),st,method='Nelder-Mead',options=dict(xatol=1e-5,fatol=1e-10)).fun
                     for st in ([c0,c0],[np.sqrt(max(c0**2+sg*phi/2,1e-4)),np.sqrt(max(c0**2-sg*phi/2/n,1e-4))]))
            out.append((best/M0-1)/phi**2)
    return n,k,M0,c0**2,out
if __name__=="__main__":
    L=[(1,2),(2,2),(2,3),(2,4),(3,2),(3,3),(3,4),(4,3),(4,4),(4,5),(5,4),(5,5),(5,6),(6,6),(7,7),(8,8)]
    with Pool(4) as p:
        for n,k,M0,c,o in p.imap(run,[(n,k,400000,1) for n,k in L]):
            print("n=%d k=%d d=%d: g/D=%.5f c*=%.4f  (M(phi)/M0-1)/phi^2: phi=.15 %+.4f %+.4f | phi=.3 %+.4f %+.4f"%(n,k,n+k+1,M0/np.sqrt(2+2/n),c,*o),flush=True)
