import numpy as np, sys
from lpgen import *
import run_inf2 as R
R.Ls=list(range(0,16))+[18,20,24,30,40,60,100,200,1000]
def configs(s):
    yield 'A', np.arange(2.3,min(s+2,9),0.5), [0.6,0.8,1.2,2.0]
    yield 'B', np.arange(1.3,min(s+2,9),0.4), [0.55,0.65,0.75,0.85,0.95,1.05,1.2,1.5,2.0,3.0]
    yield 'C', np.arange(0.3,min(s+3,10),0.35), [0.52,0.6,0.7,0.8,0.9,0.98,1.02,1.1,1.25,1.5,2.0,3.0,5.0]
for s in [float(a) for a in sys.argv[1].split(',')]:
    for name,ks,lams in configs(s):
        ks=[k if abs(k-round(k))>0.04 else k+0.07 for k in ks]
        ks=[k for k in ks if abs((s-k)/2-round((s-k)/2))>0.02]
        fams=[Family(1.0)]+[Family(k,lams=lams) for k in ks]
        print(name,'nk',len(ks),end=' ')
        r,A,x=R.go(fams,s,np.inf)
