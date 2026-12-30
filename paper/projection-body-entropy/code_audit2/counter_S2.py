# Curated by Paata Ivanisvili
# run in this folder
import sys; sys.path.insert(0,'.')
from counter_S import run
import numpy as np
rho=lambda t:.05+(1-t*t)**4
for mass in (1.0,):
    prev=None
    for e in (1e-2,1e-3,1e-4,1e-5,1e-6,1e-7,1e-8,1e-9,1e-10,1e-11,1e-12):
        r=run(rho,mass,e); d=r[0]-r[1]
        print('eps %.0e  q1 %.5f m1 %.5f  S(K) %.5f S(PiK) %.5f  S(K)-S(PiK) %+.5f  slope per log(1/eps): %s   predicted %.5f'%(e,r[2],r[3],r[0],r[1],d,'' if prev is None else '%.5f'%((d-prev)/np.log(10)),2*(r[2]-r[3])))
        prev=d
