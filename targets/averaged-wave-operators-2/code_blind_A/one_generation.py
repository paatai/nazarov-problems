# Curated by Paata Ivanisvili
# One generation: b clusters at positions t_i with weights w_i, numerator n_ij = al_i + be_j + g_i h_j, n_ii = 0 (rank 3),
# kernel K_ij = n_ij/(t_i-t_j).  Search for zero weighted row and column sums with effect S = sum w_i w_j n_ij/|t_i-t_j| != 0,
# and report the rank of the derivative of (row sums, column sums) with respect to (al,g,h).
import numpy as np
from scipy.optimize import least_squares
rng=np.random.default_rng(1)
def mats(z,t):
    b=len(t); al,g,h=z[:b],z[b:2*b],z[2*b:]; be=-al-g*h
    n=al[:,None]+be[None,:]+np.outer(g,h); d=t[:,None]-t[None,:]+np.eye(b)
    K=n/d; np.fill_diagonal(K,0); return n,K
def cons(z,t,w):
    n,K=mats(z,t); return np.concatenate([K@w,w@K])
def eff(z,t,w):
    n,K=mats(z,t); return (w[:,None]*w[None,:]*K*np.sign(t[:,None]-t[None,:])).sum()
print("Curated by Paata Ivanisvili")
for b in (3,4,5):
    best=[]
    for rep in range(400):
        t=np.sort(rng.uniform(0,1,b)); t=(t-t[0])/(t[-1]-t[0])
        if np.diff(t).min()<.08: continue
        w=np.ones(b)/b; z0=rng.normal(size=3*b)
        f=lambda z: np.concatenate([cons(z,t,w),[np.sum(mats(z,t)[1]**2)-1]])
        r=least_squares(f,z0,xtol=1e-14,ftol=1e-14,gtol=1e-14)
        if r.cost<1e-22 and np.abs(r.x).max()<50:
            J=np.array([(cons(r.x+1e-6*e,t,w)-cons(r.x-1e-6*e,t,w))/2e-6 for e in np.eye(3*b)]).T
            sv=np.linalg.svd(J,compute_uv=False); best.append((abs(eff(r.x,t,w)),sv[2*b-2],t,r.x))
    best.sort(key=lambda s:-min(s[0],s[1]))
    print("b=%d: solutions found %d; largest |S| %.3f"%(b,len(best),max([s[0] for s in best],default=0)))
    for s in best[:2]: print("   |S|=%.4f  sigma_{2b-1}=%.4f  t=%s"%(s[0],s[1],np.round(s[2],3)))
