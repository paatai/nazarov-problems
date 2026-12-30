# Curated by Paata Ivanisvili
# test of the discretization of u_J in trop22.py
import time, numpy as np, trop22 as T
for n0 in (30,60,120):
    ed,x,s,g=T.setup(1,0,0,n0); K,q=T.gen(ed); print(n0,len(x),'u_J max',T.uP(K,q,s,np.ones(s.sum()))[1].max(),end=' ; ')
    ed,x,s,gap=T.setup(.5,.1,.5,n0); K,q=T.gen(ed); print('max u_Sigma',T.uP(K,q,s,np.ones(s.sum()))[1].max())
    for h in (0.001,0.02,0.1,0.5):
        t0=time.time(); t,om=T.ghost(s,x,K,q,h,1.0); print('   h',h,'t max',round(t.max(),4),'t in hole',round(t[gap].max(),4),round(time.time()-t0,2))
