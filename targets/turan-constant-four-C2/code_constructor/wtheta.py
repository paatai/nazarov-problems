# Curated by Paata Ivanisvili
# test of (W_theta) and (H') for sparse polynomials P(e^{iz}) with m+1 terms: zeros a_k+2 pi j - x0, height b_k
import numpy as np
from multiprocessing import Pool
T=2*np.pi
def run(seed):
    rng=np.random.default_rng(seed); out=[]
    for _ in range(400):
        m=int(rng.integers(2,8)); K=int(rng.integers(m,45)); ex=np.sort(np.concatenate([[0,K],rng.choice(np.arange(1,K),m-1,replace=False)])) if K>m else np.arange(m+1)
        if K<=m: K=m
        c=(rng.normal(size=m+1)+1j*rng.normal(size=m+1)*rng.integers(0,2))*np.exp(rng.normal(size=m+1)*rng.choice([0,1,3])*K/10*rng.random())
        if rng.random()<.4: # force zeros at 1 with high multiplicity (coalescing real zeros)
            r=int(rng.integers(1,m+1)); V=np.array([[float(e)**q for e in ex] for q in range(r)]); 
            try: u,s,vt=np.linalg.svd(V); N=vt[r:]; c=(rng.normal(size=N.shape[0])+0j) @ N if r<m+1 else c
            except Exception: pass
        co=np.zeros(K+1,complex); co[ex]=c; rt=np.roots(co[::-1]); rt=rt[abs(rt)>1e-12]
        a=np.angle(rt); b=np.abs(np.log(np.abs(rt)))
        th=np.linspace(.01,np.pi/2,120); cot=1/np.tan(th); cot[-1]=0
        for x0 in np.concatenate([rng.uniform(-np.pi,np.pi,6),[1e-6,-1e-6]]):
            C=b[:,None]*cot[None,:]; D=np.mod((C-(a[:,None]-x0))/T,1)+np.mod((-C-(a[:,None]-x0))/T,1)-1
            # right count minus left count = 1 - ... ; sign: number of points > c minus number of points < -c
            W=-(np.floor((C-(a[:,None]-x0))/T)+np.floor((-C-(a[:,None]-x0))/T)+1) - 2*(-(a[:,None]-x0)/T)*(-1)*(-1)
            W=W+0; W=(W).sum(0) if False else D.sum(0)
            h=2/np.pi*np.trapezoid(D.sum(0),th)
            out.append((abs(D.sum(0)).max()/m,abs(h)/m,m,K))
    o=np.array(out); return o
if __name__=="__main__":
    with Pool(8) as P: O=np.vstack(P.map(run,range(64)))
    for m in range(2,8):
        S=O[O[:,2]==m]; print("m=%d: samples %d, max |N_theta(right)-N_theta(left)|/m = %.4f, max |(H') average|/m = %.4f, theta-bound violated in %d cases"%(m,len(S),S[:,0].max(),S[:,1].max(),(S[:,0]>1.0001).sum()))
