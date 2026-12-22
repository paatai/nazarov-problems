# Curated by Paata Ivanisvili
"""Iteration f -> T(f)=|Lambda f|^{q-2} Lambda f (for star bodies: K -> I_k K) on O(a)xO(b)-invariant even functions on S^{n-1}, q=n/k, p=q'.
R(T(f)) >= R(f) (monotone).  Random positive and signed starts; report the final R (ellipsoids: R=1) and the smallest monotonicity defect."""
import numpy as np, time
from scipy.special import eval_jacobi, roots_jacobi, gammaln
def setup(n,a,b,k,J,Q):
    al,be=b/2-1,a/2-1; s,w=roots_jacobi(Q,al,be); w=w/w.sum()
    P=np.array([eval_jacobi(j,al,be,s)/np.exp(gammaln(j+al+1)-gammaln(j+1)-gammaln(al+1)) for j in range(J)]); N=(P**2*w).sum(1)
    m=np.ones(J)
    for j in range(1,J): m[j]=-m[j-1]*(2*(j-1)+k)/(2*(j-1)+n-k)
    return s,w,((m[:,None]*(P*w/N[:,None])).T@P)
def main():
    rng=np.random.default_rng(11); t0=time.time()
    for n,k,splits in ((5,2,((1,4),(2,3))),(7,3,((2,5),(3,4))),(8,3,((3,5),(4,4))),(7,2,((3,4),))):
        p,q=n/(n-k),n/k
        for a,b in splits:
            s,w,L=setup(n,a,b,k,120,400); T=lambda f:np.abs(f@L)**(q-1)*np.sign(f@L); nr=lambda f,r:(np.abs(f)**r@w)**(1/r)
            R=lambda f:nr(f@L,q)/nr(f,p); ends=[];worst=0
            for i in range(20):
                phi=np.arccos(np.clip(s,-1,1))/2; f=np.zeros_like(s)
                for _ in range(rng.integers(1,6)): c=rng.uniform(0,np.pi/2); f+=rng.uniform(.3,2)*(1 if i%2==0 else rng.choice([-1,1]))*np.exp(-((phi-c)/rng.uniform(.05,.6))**2)
                f+= .05 if i%2==0 else 0; r=R(f); r0=r
                for it in range(4000):
                    f=T(f); f/=nr(f,p); r2=R(f); worst=min(worst,r2-r)
                    if abs(r2-r)<1e-14 and it>100: break
                    r=r2
                ends.append(r)
            print('n=%d k=%d O(%d)xO(%d): 20 starts, final R between %.8f and %.8f, largest decrease in one step %.1e [%ds]'%(n,k,a,b,min(ends),max(ends),worst,time.time()-t0),flush=True)
main()
