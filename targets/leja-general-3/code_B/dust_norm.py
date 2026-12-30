# Curated by Paata Ivanisvili
# third report, Lemma 5: scale-free lower bound of the kernel J of -L^{1+s} for the four-corner Cantor set of ratio q.
# rho(z,w) = mu(smallest cluster containing z and w). Printed for every generation k of the separation: min and max of J rho^{2+s}, and the fraction of negative entries.
import numpy as np, sys, time
from dust_check import gen
q=float(sys.argv[1]); levels=[int(a) for a in sys.argv[2].split(',')]; ss=[float(a) for a in sys.argv[3].split(',')]
for m in levels:
    t=time.time(); P,mu,M,A0,L,fun=gen(q,m,0); del M,A0,L; n=len(P); idx=np.arange(n); k=np.full((n,n),-1,dtype=np.int8); rho=np.zeros((n,n))
    for g in range(m):
        lab=idx%4**g; nxt=idx%4**(g+1); same=lab[:,None]==lab[None,:]; diff=nxt[:,None]!=nxt[None,:]; pick=same&diff; mass=np.bincount(lab,weights=mu)[lab]; k[pick]=g; rho[pick]=np.broadcast_to(mass[:,None],(n,n))[pick]
    del same,diff,pick
    for s in ss:
        J=-fun(1+s)/mu[None,:]; out=[]
        for g in range(m):
            v=J[k==g]*rho[k==g]**(2+s); out.append('k=%d [%.2f, %.1f]%s'%(g,v.min(),v.max(),'' if v.min()>0 else ' neg.frac %.4f'%np.mean(v<0)))
        print('ratio %.2f s=%.3f m=%d n=%d: %s (%.0f s)'%(q,s,m,n,'; '.join(out),time.time()-t),flush=True)
