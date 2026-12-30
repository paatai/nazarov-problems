# Curated by Paata Ivanisvili
# paper audit 2, N121: Theorem 1 for random polygons inscribed in the unit circle with circumcentre 0. (These two lines were added at the merge.)
# random and optimized polygons: |b-o|/diam and Prop 3.1 for polygons with acute contact triangle
import numpy as np
from scipy.spatial import ConvexHull
rng=np.random.default_rng(3); best=[0,0,0]; worst=-9
kR=.38900467
def b_of(P):
    Q=np.roll(P,-1,0); l=np.hypot(*(Q-P).T); return ((P+Q)/2*l[:,None]).sum(0)/l.sum(), l.sum()
def evalu(ang,extra):
    P=np.array([[np.cos(a),np.sin(a)] for a in ang]); P=np.vstack([P,extra]) if len(extra) else P
    H=P[ConvexHull(P).vertices]; b,L=b_of(H); D=max(np.hypot(*(H-p).T).max() for p in H); return np.hypot(*b),L,D
for t in range(60000):
    a0=rng.uniform(0,2*np.pi); g=rng.uniform(0,np.pi,2)
    if g.sum()<np.pi or max(g)>np.pi: continue          # 0 in the triangle
    ang=[a0,a0+g[0],a0+g[0]+g[1]]
    m=rng.integers(0,9); c=rng.uniform(0,2*np.pi); w=rng.uniform(0,2)
    ex=[c+w*(u-.5) for u in rng.random(m)]
    r,L,D=evalu(ang+ex,np.zeros((0,2))); best=[max(best[0],r),max(best[1],r/D),max(best[2],np.pi*r/L)]
print('random polygons: max |b|/R, /D, /wbar',best,' bounds',kR,kR/2,.23788257)
