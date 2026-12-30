# Curated by Paata Ivanisvili
# Random test: the box bounds of own_four_variables.cpp against numerical integration at random points of the box.
import ctypes, numpy as np, sys
sys.path.insert(0,'.')
from explore import lhs, rhs, c0
from explore2 import rhs2
lib=ctypes.CDLL('./lib.so'); lib.L.restype=ctypes.c_double; lib.R.restype=ctypes.c_double; lib.setup()
rng=np.random.default_rng(7); arr=(ctypes.c_double*8)
worst=[9,9,9]; gap=[]
for it in range(3000):
    w=rng.choice([0,1e-3,1e-2,5e-2,0.1])*rng.random(4)
    t1=rng.random()*0.9875; t2=min(t1+w[0],0.9875); c1=0.8+0.2*rng.random(); c2=min(1,c1+w[1])
    y1=rng.random(); y2=min(1,y1+w[2]); h1=rng.random(); h2=min(1,h1+w[3])
    if y1==0: continue
    p=arr(t1,t2,c1,c2,y1,y2,h1,h2)
    L=lib.L(p);R1=lib.R(p,1);R2=lib.R(p,2)
    for j in range(3):
        u=rng.random(4) if j else np.round(rng.random(4))
        t=t1+u[0]*(t2-t1);c=c1+u[1]*(c2-c1);y=y1+u[2]*(y2-y1);h=h1+u[3]*(h2-h1)
        l=lhs(c,t,y,h)[0]
        worst[0]=min(worst[0],l-L)
        worst[1]=min(worst[1],R1-rhs(c,t)); worst[2]=min(worst[2],R2-rhs2(c,t))
        if max(w)==0: gap.append((l-L,R1-rhs(c,t)))
gap=np.array(gap)
print("min over tests of true LHS - box bound: %.2e;  box bound - true RHS: region 1 %.2e, region 2 %.2e"%tuple(worst))
print("degenerate boxes: loss of the LHS bound between %.1e and %.1e; loss of the RHS bound between %.1e and %.1e"%(gap[:,0].min(),gap[:,0].max(),gap[:,1].min(),gap[:,1].max()))
