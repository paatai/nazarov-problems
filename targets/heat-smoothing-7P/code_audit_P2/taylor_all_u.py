# Curated by Paata Ivanisvili
# The same with all u > 0 (this is what Proposition 10 gives for functions that are analytic on (s_0,oo)^4)
import warnings; warnings.filterwarnings("ignore")
import numpy as np, taylor_own as T, mp89
import re
src=open('taylor_own.py').read().split('if __name__')[0].replace("list(np.linspace(1,4,40))","list(np.geomspace(1,1e5,60))"); exec(src)
for m in (2,3): 
    c,_,_=run(m,list(np.geomspace(1e-5,1e5,26)),rounds=4); print("m =",m,"all u > 0: c <=",c,flush=True)
