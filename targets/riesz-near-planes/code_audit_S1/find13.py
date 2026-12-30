# Curated by Paata Ivanisvili
# which intervals belong to F_s13.npy?  The text demands E f = one tenth of the orthant measure (e = 0.1*2^-13) and E_mu|x|^2 = 13.
import numpy as np
from s14_own import *
for s in (14,13):
    F=np.load(V+f'F_s{s}.npy'); z=Ex(s,[0,.24,.67,2.3],F); lm=np.log(z.mult); n=z.n.astype(float)
    def stats(E):
        E=np.concatenate([[0],E,[np.inf]]); q=np.diff(Phi(E)); u=np.where(np.isfinite(E),E,0); m2=(q-np.diff(u*ph(u)))/q
        w=np.exp(lm+n @ np.log(q))*F; e=w.sum(); return e*2**s/.1, (w*(n @ m2)).sum()/e
    print('s=%d printed intervals .24,.67,2.3: Ef/(0.1*2^-s) = %.6f, E|x|^2 = %.6f'%((s,)+stats([.24,.67,2.3])))
    best=[]
    for a in np.arange(.14,.361,.01):
        for b in np.arange(.5,.951,.01):
            for c in np.arange(1.7,2.901,.05):
                r=stats([a,b,c]); best.append((abs(r[0]-1)+abs(r[1]-s),round(a,3),round(b,3),round(c,3),r))
    best.sort(key=lambda t:t[0]); print('   best grid points:',[(b[1:4],'%.6f %.6f'%b[4]) for b in best[:4]])
