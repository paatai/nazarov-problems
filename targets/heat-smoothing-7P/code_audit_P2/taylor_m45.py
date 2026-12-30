# Curated by Paata Ivanisvili
# local bounds (u in (0,4) only) for m = 4, 5
import warnings; warnings.filterwarnings("ignore")
import numpy as np
src=open('taylor_own.py').read().split('if __name__')[0]; exec(src)
import time
for m,k in ((4,14),(5,12)):
    t=time.time(); c,_,_=run(m,list(np.geomspace(1e-4,1,k))+[1.3,1.7,2.2,2.8,3.4,4.0],rounds=3,prec=300,eps=1e-12); print("m =",m,"local bound c <=",c,round(time.time()-t,1),"s",flush=True)
