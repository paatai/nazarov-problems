# Curated by Paata Ivanisvili
import sys; sys.path.insert(0,'.'); sys.path.insert(0,'/tmp/work')
from counter_zonoid import run
import numpy as np
rho0=lambda t:.05+t*t
prev=None
for e in (1e-3,1e-4,1e-5,1e-6,1e-7,1e-8,1e-9,1e-10):
    r=run(rho0,1.0,e); d=r[0]-r[1]
    print('zonoid, eps %.0e: ratio at the pole %.5f  S(K) %.5f  S(PiK) %.5f  S(K)-S(PiK) %+.5f  slope %s'%(e,r[2],r[0],r[1],d,'' if prev is None else '%.5f'%((d-prev)/np.log(10)))); prev=d
