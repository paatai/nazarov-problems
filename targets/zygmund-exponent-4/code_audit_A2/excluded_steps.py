# Curated by Paata Ivanisvili
# constructor_A2.md, 4.2: one arc [y,y+s] to the right of x, step t in [1/2,1] (unit t_B). The report claims that the set of t for which
# some multiple l*t, l>=1, lies in the arc has measure at most 2.4*s when s<=1/4 (and is empty when y<1/4).
# Exact measure of the union over l, maximised over a grid and random points. Evidence only.
import random
from fractions import Fraction as F
random.seed(3)
H=F(1,2)
def bad(y,s):
    iv=[]; l=1
    while l*H<=y+s:
        a,b=max(H,y/l),min(F(1),(y+s)/l)
        if a<b: iv.append((a,b))
        l+=1
    iv.sort(); m=F(0); e=None
    for a,b in iv:
        if e is None or a>e: m+=b-a; e=b
        elif b>e: m+=b-e; e=b
    return m
best=(0,); n=0; near=0
for i in range(0,1201):
    for s in (F(1,1000),F(1,100),F(213,10000),F(1,20),F(1,10),F(1,4)):
        y=F(i,200); m=bad(y,s); n+=1
        if y<F(1,4): near=max(near,m)
        if m/s>best[0]: best=(m/s,y,s)
for _ in range(20000):
    y=F(random.randint(0,40000),1000); s=F(random.randint(1,2500),10000); m=bad(y,s); n+=1
    if y<F(1,4): near=max(near,m)
    if m/s>best[0]: best=(m/s,y,s)
assert best[0]<=F(24,10) and near==0
print(n,'arcs; largest (excluded measure)/s = %.4f at y=%s, s=%s; bound 2.4; for y<1/4 nothing is excluded: %s'%(float(best[0]),best[1],best[2],near==0))
