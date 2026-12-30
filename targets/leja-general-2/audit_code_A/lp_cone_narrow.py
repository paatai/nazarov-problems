# Curated by Paata Ivanisvili
# Narrow cone: does c' become positive when atoms at smaller scales lo near p are allowed? (Lemma 5 predicts yes for every cs > 0.)
import numpy as np
from lp_cone import run
for cs,lo,n in [(2.0,1e-3,60),(2.0,1e-6,70),(1.0,1e-6,70),(1.0,1e-9,90),(0.6,1e-9,90),(0.6,1e-12,110)]:
    print("omega=pi/6 cs=%.2f lo=%.0e"%(cs,lo),run(np.pi/6,cs,lo,n=n),flush=True)
