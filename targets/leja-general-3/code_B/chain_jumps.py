# Curated by Paata Ivanisvili
# Mean number of jumps of the neutral chain (constructor_B6.md) as a function of the number T of later nodes, tau = 0.3.
import numpy as np
from chain_test import clusters,land
from tails import koch,fill,leja
rng=np.random.default_rng(5)
for nm,z in (('circle',np.exp(2j*np.pi*(np.arange(20000)+.3)/20000)/2),('Koch',fill(koch(6),5e-4)/1.2)):
    z=np.unique(z); N=640; x=z[leja(z,N+1,0.3,rng)]; out=[]
    for T,rep in ((10,60),(40,60),(160,40),(640,16)):
        js=[]
        for r in range(rep):
            b=N-T; c=0
            while b<N:
                E=x[b+1:N+1]; ci,d=clusters(E,x[b]); b=b+1+int(ci[land(E[ci],d,x[b],1.5)]); c+=1
            js.append(c)
        out.append('T=%d: %.1f +- %.1f'%(T,np.mean(js),np.std(js)/np.sqrt(rep)))
    print(nm,'; '.join(out),flush=True)
