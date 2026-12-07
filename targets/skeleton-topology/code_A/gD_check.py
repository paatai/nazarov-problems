import numpy as np
from poly_model import PModel
r=np.sqrt(41/20)
m=PModel([r,-r],[0,0,0,0,0.2])
cps=m.critical_points(0,1.3)
for c in cps: print(np.round(c[0],5), c[1], np.round(abs(c[2]),4), "U=%.6f"%m.U(c[0]))
sad=[c[0] for c in cps if c[1]=='saddle']; mx=[c[0] for c in cps if c[1]=='max']
for s in sad:
    out=m.separatrices(s, maxima=mx)
    print("saddle",np.round(s,4),{k:(np.round(v[0],3) if v[0] is not None else ('end',np.round(v[1],2))) for k,v in out.items()})
