# Curated by Paata Ivanisvili
import sys,numpy as np
from joint import Prob
dl=float(sys.argv[1])
for s in [float(x) for x in sys.argv[2].split(',')]:
    o=Prob([(1-dl,1.)],s,h0=min(.02,dl/8)).maxL(); print("delta=%.2f s=%.2f:"%(dl,s),o if o is None or o[0]=='b<0' else np.round(o,4),flush=True)
