# Curated by Paata Ivanisvili
# Test of Claim 2 and search for counterexamples on the tetrakis (45 degree) grid; evidence only.
# Cells: every unit square of the grid is cut into 4 right isosceles triangles by its two diagonals.
# Pieces: simply connected unions of cells.  For every piece Q: does a rectangle a x b have an exact cover by an odd
# number of copies (all 8 isometries that preserve the grid)?  Claim 2 says: only if Q is balanced, i.e. for each of the
# four lines of directions the sides with the direction u and the sides with the direction -u have the same total length.
import sys, itertools, random
sys.setrecursionlimit(10000)
# cell (x,y,k), k=0 bottom,1 right,2 top,3 left; vertices with doubled coordinates
def tri(c):
    x,y,k=c; X,Y=2*x,2*y; m=(X+1,Y+1)
    q=[(X,Y),(X+2,Y),(X+2,Y+2),(X,Y+2)]
    return (q[k],q[(k+1)%4],m)
def nb(c):
    x,y,k=c
    out=[(x,y,(k+1)%4),(x,y,(k+3)%4)]
    out.append({0:(x,y-1,2),1:(x+1,y,3),2:(x,y+1,0),3:(x-1,y,1)}[k])
    return out
def rot(c):      # rotation by 90 degrees ccw about the origin: (x,y)->(-y,x)
    x,y,k=c; return (-y-1,x,(k+1)%4)
def ref(c):      # reflection x -> -x
    x,y,k=c; return (-x-1,y,{0:0,1:3,2:2,3:1}[k])
def norm(P):
    mx=min(c[0] for c in P); my=min(c[1] for c in P)
    return tuple(sorted((c[0]-mx,c[1]-my,c[2]) for c in P))
def orbit(P):
    S=set(); Q=list(P)
    for f in range(2):
        for r in range(4):
            S.add(norm(Q)); Q=[rot(c) for c in Q]
        Q=[ref(c) for c in Q]
    return S
def grow(n):
    cur={norm([(0,0,0)])}; cur={min(orbit(p)) for p in cur}
    yield 1,cur
    for k in range(2,n+1):
        nxt=set()
        for p in cur:
            s=set(p)
            for c in p:
                for d in nb(c):
                    if d not in s: nxt.add(min(orbit(norm(list(p)+[d]))))
        cur=nxt; yield k,cur
def boundary(P):
    E={}
    for c in P:
        t=tri(c)
        for i in range(3):
            a,b=t[i],t[(i+1)%3]
            if (b,a) in E: del E[(b,a)]
            else: E[(a,b)]=1
    return list(E)
def balanced(P):
    from collections import Counter
    C=Counter()
    for a,b in boundary(P):
        dx,dy=b[0]-a[0],b[1]-a[1]; L=max(abs(dx),abs(dy))
        C[(dx//L,dy//L)]+=L          # within one direction class lengths are proportional to L
    return all(C[u]==C[(-u[0],-u[1])] for u in [(1,0),(0,1),(1,1),(1,-1)])
def simple(P):   # boundary is one closed curve that visits every vertex once
    B=boundary(P); nxt={}
    for a,b in B:
        if a in nxt: return False
        nxt[a]=b
    a0=B[0][0]; a=nxt[a0]; n=1
    while a!=a0: a=nxt[a]; n+=1
    return n==len(B)
def convex(P):
    B=dict(boundary(P)); a=next(iter(B)); start=a
    d0=None; seq=[]
    while True:
        b=B[a]; seq.append((b[0]-a[0],b[1]-a[1])); a=b
        if a==start: break
    for i in range(len(seq)):
        u,v=seq[i],seq[(i+1)%len(seq)]
        if u[0]*v[1]-u[1]*v[0]<0: return False
    return True
def cover(W,H,P,limit=200000):
    cells=[(x,y,k) for x in range(W) for y in range(H) for k in range(4)]
    idx={c:i for i,c in enumerate(cells)}
    pl=[[] for _ in cells]
    for O in orbit(P):
        mx=max(c[0] for c in O); my=max(c[1] for c in O)
        for x in range(W-mx):
            for y in range(H-my):
                m=0; f=10**9
                for c in O:
                    i=idx[(c[0]+x,c[1]+y,c[2])]; m|=1<<i; f=min(f,i)
                pl[f].append(m)
    full=(1<<len(cells))-1; cnt=[0]; seen=set()
    def rec(m):
        if m==full: return True
        if m in seen: return False
        cnt[0]+=1
        if cnt[0]>limit: raise OverflowError
        i=(~m&(m+1)).bit_length()-1
        for q in pl[i]:
            if not m&q and rec(m|q): return True
        seen.add(m); return False
    try: return rec(0)
    except OverflowError: return None
if __name__=='__main__':
    nmax=int(sys.argv[1]); Amax=int(sys.argv[2])
    tot={}
    for k,S in grow(nmax):
        S=[p for p in S if simple(p)]
        odd_bal=odd_unb=unk=ev=conv=0
        for P in S:
            b=balanced(P); cv=convex(P); conv+=cv
            for W in range(1,Amax+1):
                for H in range(W,Amax//W+1):
                    if 4*W*H%k: continue
                    n=4*W*H//k
                    if n%2==0 or n==1: continue
                    if b and k%4==0 and all(((x,y,j) in P) for (x,y,_) in P for j in range(4)) : continue   # polyominoes: skipped
                    r=cover(W,H,P)
                    if r is None: unk+=1
                    elif r:
                        if b: odd_bal+=1
                        else: odd_unb+=1; print('  COUNTEREXAMPLE TO CLAIM 2',P,W,H,n)
                        if cv: print('  convex piece',P,W,H,n)
        print('cells',k,'pieces',len(S),'convex',conv,'odd tilings: balanced pieces',odd_bal,'unbalanced',odd_unb,'undecided',unk,flush=True)
