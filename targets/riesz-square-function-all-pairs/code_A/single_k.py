# Curated by Paata Ivanisvili
# d=infinity: single k (plus the k=1 family B0), many lambda atoms
import numpy as np, sys
from lpgen import *
import run_inf2 as R
R.Ls=list(range(0,16))+[18,20,24,30,40,60,100,200,1000]
s=float(sys.argv[1])
lams=np.concatenate([np.linspace(0.51,0.99,17),np.array([1.01,1.03,1.07,1.12,1.2,1.3,1.45,1.65,1.9,2.3,3,4,6,10])])
for k in [float(a) for a in sys.argv[2].split(',')]:
    fams=[Family(1.0),Family(k,lams=lams)]
    print('single k',k,end=' ')
    try: r,A,x=R.go(fams,s,np.inf)
    except Exception as e: print('ERR',e); continue
