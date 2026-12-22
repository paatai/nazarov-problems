# Curated by Paata Ivanisvili
# Search for a counterexample to Claim 1 (evidence only): convex lattice polygons Q (3 to 6 corners) in a box, copies under the 8
# symmetries of the lattice Z^2 and lattice translations; exact cover of rectangles a x b by an odd number of copies.
# Necessary condition that is tested: generic sample points are covered exactly once.  A hit is then checked exactly.
import sys, random, time
from fractions import Fraction as F
from itertools import combinations
random.seed(5)
B=int(sys.argv[1]); Amax=int(sys.argv[2]); tmax=float(sys.argv[3]); K=int(sys.argv[4]) if len(sys.argv)>4 else 14
def hull_ok(P):       # P in ccw order, strictly convex
    n=len(P)
    for i in range(n):
        a,b,c=P[i],P[(i+1)%n],P[(i+2)%n]
        if (b[0]-a[0])*(c[1]-b[1])-(b[1]-a[1])*(c[0]-b[0])<=0: return False
    return True
def area2(P): return sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P)))
def order(S):
    cx=sum(p[0] for p in S); cy=sum(p[1] for p in S); n=len(S)
    import math
    return sorted(S,key=lambda p: math.atan2(n*p[1]-cy,n*p[0]-cx))
def norm(P):
    mx=min(p[0] for p in P); my=min(p[1] for p in P); return tuple(sorted((p[0]-mx,p[1]-my) for p in P))
def orb(P):
    out=set(); Q=list(P)
    for f in range(2):
        for r in range(4):
            out.add(norm(Q)); Q=[(-y,x) for x,y in Q]
        Q=[(-x,y) for x,y in Q]
    return out
def isrect(P):
    if len(P)!=4: return False
    return all((P[(i+1)%4][0]-P[i][0])*(P[(i+2)%4][0]-P[(i+1)%4][0])+(P[(i+1)%4][1]-P[i][1])*(P[(i+2)%4][1]-P[(i+1)%4][1])==0 for i in range(4))
pts=[(x,y) for x in range(B+1) for y in range(B+1)]
polys=set()
for q in range(3,7):
    if B>=4 and q>=6: break
    for S in combinations(pts,q):
        if min(p[0] for p in S) or min(p[1] for p in S): continue
        O=order(S)
        if hull_ok(O): polys.add(min(orb(O)))
polys=sorted(polys,key=lambda P:(area2(order(P)),len(P)))
print('polygons',len(polys),flush=True)
def clip_area(P,Q):          # exact area of the intersection of two convex polygons (ccw)
    P=[(F(x),F(y)) for x,y in P]
    n=len(Q)
    for i in range(n):
        a,b=Q[i],Q[(i+1)%n]
        f=lambda p:(b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])
        R=[]
        for k in range(len(P)):
            u,v=P[k],P[(k+1)%len(P)]; fu,fv=f(u),f(v)
            if fu>=0: R.append(u)
            if (fu>0 and fv<0) or (fu<0 and fv>0):
                t=fu/(fu-fv); R.append((u[0]+t*(v[0]-u[0]),u[1]+t*(v[1]-u[1])))
        P=R
        if len(P)<3: return F(0)
    return abs(sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P))))/2
def samples(a,b):
    out=[]
    for x in range(a):
        for y in range(b):
            for k in range(K): out.append((x+random.random(),y+random.random()))
    return sorted(out)
def inside(P,p):
    n=len(P)
    for i in range(n):
        a,b=P[i],P[(i+1)%n]
        if (b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])<=0: return False
    return True
regs={}
t0=time.time(); hits=rect=unk=tests=0
for P in polys:
    A2=area2(order(P)); O=[order(o) for o in orb(P)]; R=isrect(order(P))
    for a in range(1,Amax+1):
        for b in range(a,Amax//a+1):
            if 2*a*b%A2 or (2*a*b//A2)%2==0 or 2*a*b//A2==1: continue
            if (a,b) not in regs: regs[(a,b)]=samples(a,b)
            S=regs[(a,b)]; pl=[[] for _ in S]
            for o in O:
                w=max(p[0] for p in o); h=max(p[1] for p in o)
                for x in range(a-w+1):
                    for y in range(b-h+1):
                        Q=[(p[0]+x,p[1]+y) for p in o]; m=0; f=None
                        for i,s in enumerate(S):
                            if x<s[0]<x+w and y<s[1]<y+h and inside(Q,s):
                                m|=1<<i
                                if f is None: f=i
                        if f is not None: pl[f].append((m,tuple(Q)))
            full=(1<<len(S))-1; cnt=0; seen=set(); found=False; over=False
            tests+=1
            bad={}
            def disjoint(Q,used):
                for U in used:
                    k=(Q,U)
                    if k not in bad: bad[k]=clip_area(Q,U)>0
                    if bad[k]: return False
                return True
            # state = set of covered sample points; two different sets of pieces with the same covered points may differ in the exact
            # overlaps, so the exact test is made only for sample points sets that were reached (sound for 'found', and every state
            # that is dropped was reached before by pieces that cover the same sample points)
            stack=[(0,())]
            while stack:
                m,used=stack.pop()
                if m==full: found=True; break
                if (m,used) in seen: continue
                seen.add((m,used)); cnt+=1
                if cnt>40000: over=True; break
                i=(~m&(m+1)).bit_length()-1
                for q,Q in pl[i]:
                    if not m&q and disjoint(Q,used): stack.append((m|q,tuple(sorted(used+(Q,)))))
            if over: unk+=1
            if found:
                if R: rect+=1
                else: hits+=1; print('HIT',P,a,b,2*a*b//A2,flush=True)
    if time.time()-t0>tmax: print('time limit at polygon area2',A2); break
print('tests',tests,'odd covers by rectangles',rect,'by other convex polygons',hits,'undecided',unk,'%.0fs'%(time.time()-t0))
