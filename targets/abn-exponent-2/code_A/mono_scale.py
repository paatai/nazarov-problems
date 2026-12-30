# Curated by Paata Ivanisvili
# Is the failure of (M) semiclassical?  Scale the examples up.
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, sys
from conv_test import delta, build
ex = [
 ([0.953,1.047],[0.3],[0.533,0.484],[0.15],0),
 ([0.701,0.619,0.681],[0.42,1.253],[0.618,0.81,0.602],[0.081,0.059],0),
 ([1.0,1.0],[0.3],[0.5,0.5],[0.15],0),
 ([1.0,1.0],[0.3],[0.7,0.3],[0.15],0),
 ([1.0,1.0],[0.5],[0.5,0.5],[0.25],0),
 ([1.0,1.0],[0.1],[0.5,0.5],[0.05],0),
 ([1.0,1.0],[0.1],[0.7,0.3],[0.05],0),
 ([1.4,0.6],[0.1],[0.7,0.3],[0.05],0),
 ([1.4,0.6],[0.2],[0.7,0.3],[0.1],0),
]
for sl,sg,c,g,k in ex:
    row=[]
    for r in [1.0,1.3,1.6,2.0]:
        S=build(np.array(sl)*r,np.array(sg)*r)
        out=[]
        for fac in [1.0,0.9,0.5,0.0]:
            gg=np.array(g,float); gg[k]*=fac
            d=delta(S,build(np.array(c)*r,gg*r))
            out.append(-np.log(max(d,1e-17))/(r*r))
        row.append(np.round(out,3).tolist())
    area=sum(sl)*sum(c)
    print(sl,sg,c,g,"pi*area",round(np.pi*area,3)); 
    for r,o in zip([1.0,1.3,1.6,2.0],row): print("   r",r,"L/r^2 for gap*1,.9,.5,0:",o)
