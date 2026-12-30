# Curated by Paata Ivanisvili
# Paper audit 1 (N100): sanity check of the optional example of issue 5 (dense set of points with left derivative 1 and right derivative -1).
# phi'(x) = sign(q_i - x), i = largest index with x in J_i, J_i centred at q_i with length 2^-i min(1, min_{j<i}|q_i-q_j|); phi' = 1 elsewhere.
import numpy as np
from fractions import Fraction
rng=np.random.default_rng(1); q=[float(x) for x in 1+rng.random(60)]
L=[2.0**-(i+1)*min([1.0]+[abs(q[i]-q[j]) for j in range(i)]) for i in range(len(q))]
def slopes(j,r):
    # exact integration of phi' over (q_j - r, q_j) and (q_j, q_j + r) by splitting at all end points and centres
    out=[]
    for a,b in ((q[j]-r,q[j]),(q[j],q[j]+r)):
        pts=[a,b]+[p for i in range(len(q)) for p in (q[i]-L[i]/2,q[i],q[i]+L[i]/2) if a<p<b]; pts=sorted(set(pts)); s=0
        for u,v in zip(pts,pts[1:]):
            m=(u+v)/2; I=[i for i in range(len(q)) if abs(m-q[i])<L[i]/2]; s+=(v-u)*((1 if q[I[-1]]>m else -1) if I else 1)
        out.append(s/r)
    return out
for j in (0,3,7,12):
    print("q_%d: difference quotients from the left and the right at r = |J_j|/2^k:"%(j+1),[tuple(round(x,5) for x in slopes(j,L[j]/2**k)) for k in (1,3,6,10)])
