import numpy as np
from lpgen import *
taus=np.concatenate([[1e-3,1e-2,3e-2,0.1],np.linspace(0.2,30,150),np.geomspace(31,1e4,40)])
Ls=list(range(0,30))+[35,40,50,70,100,150,200,400,1000,3000]
import sys
for s in [float(a) for a in sys.argv[1].split(',')]:
  for d in [np.inf]:
    ks=[k for k in np.arange(0.5,s+3.01,0.35) if abs(k-round(k))>0.04 and abs((s-k)/2-round((s-k)/2))>0.02]
    fams=[Family(1.0)]+[Family(k,lams=()) for k in ks if k>2]
    print('poly only'); solve(fams,s,d,Ls,taus)
    lams=[0.55,0.6,0.7,0.8,0.9,0.97,1.03,1.1,1.25,1.5,2.0,3.0]
    fams=[Family(1.0)]+[Family(k,lams=lams) for k in ks]
    print('poly+atoms'); solve(fams,s,d,Ls,taus)
