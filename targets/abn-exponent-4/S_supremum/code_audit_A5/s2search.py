# Curated by Paata Ivanisvili : adversarial search against (S2): random Sigma (|Sigma|=1, 2-4 components), asymmetric profiles, large bounds
import numpy as np, time
from s2test import expo, V, BAD
rng=np.random.default_rng(11)
prof=[[(.5,2.5,.6)],[(.5,2.5,1.5)],[(.5,1.6,.9)],[(.5,.6,1.5),(.6,2.0,.4)],[(.5,1.5,.8),(-.6,-.5,1.5)],[(.5,.55,3.)]]
xs=[-.45,-.25,0.,.2,.35,.47]; T=9; t0=time.time(); W=-9; W2=-9
for steps in prof:
    ref=expo(T,[(-.5,.5)],steps,xs); v=np.array([V(x,steps) for x in xs]); w1=-9; w2=-9; arg=None
    for k in range(28):
        n=rng.integers(2,5); L=rng.dirichlet(np.ones(n)*rng.choice([.4,1,4])); L=np.maximum(L,.02); L/=L.sum()
        g=np.exp(rng.uniform(np.log(.01),np.log(1.5),n-1)); x=0; Sg=[]
        for i in range(n): Sg.append((x,x+L[i])); x+=L[i]+(g[i] if i<n-1 else 0)
        e=expo(T,Sg,steps,xs); a=np.nanmax(e-ref); 
        if a>w1: w1=a; arg=[(round(p,3),round(q,3)) for p,q in Sg]
        w2=max(w2,np.nanmax(e-v))
    print('profile',steps,' max over Sigma,x of (e_t-e_t(interval)) = %.4f ; of (e_t-V) = %.4f ; worst'%(w1,w2),arg,'%.0fs'%(time.time()-t0),flush=True); W=max(W,w1); W2=max(W2,w2)
print('overall',W,W2,' values computed, not finite, largest error radius:',BAD)
