# Curated by Paata Ivanisvili
# Test of Claim 2 on the grid of 30-60-90 triangles (evidence only).
# Points have integer coordinates (a,b) in the basis e1=(1,0), e2=(1/2,sqrt(3)/2); lattice triangles have side 6; the cells are
# the 6 triangles into which the medians divide a lattice triangle.  Directions of the sides: multiples of 30 degrees.
# Claim 2 for an odd number of copies of Q in a region whose sides cancel: for the class of the directions 0,60,...,300 and
# for the class 30,90,...,330 the total lengths in the directions 0,120,240 and 60,180,300 (resp. 30,150,270 and 90,210,330) agree.
import sys, time
from collections import Counter
sys.setrecursionlimit(100000)
def rot(p): return (-p[1],p[0]+p[1])
def ref(p): return (p[0]+p[1],-p[1])
def cells_of(up,i,j):
    if up: T=[(6*i,6*j),(6*i+6,6*j),(6*i,6*j+6)]; c=(6*i+2,6*j+2)
    else:  T=[(6*i+6,6*j),(6*i+6,6*j+6),(6*i,6*j+6)]; c=(6*i+4,6*j+4)
    out=[]
    for k in range(3):
        a,b=T[k],T[(k+1)%3]; m=((a[0]+b[0])//2,(a[1]+b[1])//2)
        out.append(cell(a,m,c)); out.append(cell(m,b,c))
    return out
def ccw(t):
    (a,b),(c,d),(e,f)=t
    return (c-a)*(f-b)-(d-b)*(e-a)>0
def cell(*t):
    t=tuple(t)
    if not ccw(t): t=(t[0],t[2],t[1])
    k=t.index(min(t)); return t[k:]+t[:k]
def shift(c,v): return cell(*[(p[0]+v[0],p[1]+v[1]) for p in c])
# neighbour table from a patch
patch=[c for i in range(-2,3) for j in range(-2,3) for u in (0,1) for c in cells_of(u,i,j)]
edge={}
for c in patch:
    for k in range(3): edge.setdefault(frozenset((c[k],c[(k+1)%3])),[]).append(c)
base=[c for u in (0,1) for c in cells_of(u,0,0)]
NB={c:[d for k in range(3) for d in edge[frozenset((c[k],c[(k+1)%3]))] if d!=c] for c in base}
def home(c):    # translation class
    sx=sum(p[0] for p in c); sy=sum(p[1] for p in c)
    v=(-(sx//18)*6,-(sy//18)*6); return shift(c,v),v
def nb(c):
    h,v=home(c)
    return [shift(d,(-v[0],-v[1])) for d in NB[h]]
def norm(P):
    mx=min(sum(p[0] for p in c)//18 for c in P); my=min(sum(p[1] for p in c)//18 for c in P)
    return tuple(sorted(shift(c,(-6*mx,-6*my)) for c in P))
def orbit(P):
    S=set(); Q=list(P)
    for f in range(2):
        for r in range(6):
            S.add(norm(Q)); Q=[cell(*[rot(p) for p in c]) for c in Q]
        Q=[cell(*[ref(p) for p in c]) for c in Q]
    return S
def grow(n):
    cur={min(orbit([base[0]]))}
    yield 1,cur
    for k in range(2,n+1):
        nxt=set()
        for p in cur:
            s=set(p)
            for c in p:
                for d in nb(c):
                    if d not in s: nxt.add(min(orbit(list(p)+[d])))
        cur=nxt; yield k,cur
def boundary(P):
    E={}
    for t in P:
        for i in range(3):
            a,b=t[i],t[(i+1)%3]
            if (b,a) in E: del E[(b,a)]
            else: E[(a,b)]=1
    return list(E)
# directions: class E: e1=(1,0) and rotations; class O: (1,1) (30 degrees) and rotations
DE={}; DO={}
d=(1,0); e=(1,1)
for k in range(6):
    DE[d]=k; DO[e]=k; d=rot(d); e=rot(e)
def dirlen(a,b):
    x,y=b[0]-a[0],b[1]-a[1]
    for L in (6,4,3,2,1):
        if x%L==0 and y%L==0:
            u=(x//L,y//L)
            if u in DE: return 'E',DE[u],L
            if u in DO: return 'O',DO[u],L
    raise ValueError((x,y))
def signed(P):
    C=Counter()
    for a,b in boundary(P):
        t,k,L=dirlen(a,b); C[t]+=L*(1 if k%2==0 else -1)
    return C['E'],C['O']
def simple(P):
    B=boundary(P); nxt={}
    for a,b in B:
        if a in nxt: return False
        nxt[a]=b
    a0=B[0][0]; a=nxt[a0]; n=1
    while a!=a0: a=nxt[a]; n+=1
    return n==len(B)
def cart(p): return (2*p[0]+p[1],p[1])     # x-coordinate times 2; the y-coordinate is p[1]*sqrt(3)/2
def convex(P):
    B=dict(boundary(P)); a0=next(iter(B)); a=a0; seq=[]
    while True:
        b=B[a]; seq.append((b[0]-a[0],b[1]-a[1])); a=b
        if a==a0: break
    return all(u[0]*v[1]-u[1]*v[0]>=0 for u,v in zip(seq,seq[1:]+seq[:1]))
def corners(P):
    B=dict(boundary(P)); a0=next(iter(B)); a=a0; seq=[]
    while True:
        b=B[a]; seq.append((b[0]-a[0],b[1]-a[1])); a=b
        if a==a0: break
    ds=[]
    for u in seq:
        g=max(abs(u[0]),abs(u[1]),1)
        for L in (6,4,3,2,1):
            if u[0]%L==0 and u[1]%L==0: g=L; break
        d=(u[0]//g,u[1]//g); ds.append(DE[d]*2 if d in DE else DO[d]*2+1)
    return [ (ds[(i+1)%len(ds)]-ds[i])%12 for i in range(len(ds)) if ds[(i+1)%len(ds)]!=ds[i]]     # exterior angles / 30 degrees
def region_rect(k,j,x0):       # width 3k, height 6j rows
    out=[]
    for J in range(0,j):
        for I in range(-j-2,k+j+3):
            for u in (0,1):
                for c in cells_of(u,I,J):
                    if all(2*x0<=2*p[0]+p[1]<=2*x0+6*k and 0<=p[1]<=6*j for p in c): out.append(c)
    assert len(out)==6*k*j,(len(out),k,j)
    return out
def region_hex(a,b,c):         # centrally symmetric hexagon with sides 6a,6b,6c
    out=[]
    for J in range(0,b+c):
        for I in range(-c-1,a+b+2):
            for u in (0,1):
                for t in cells_of(u,I,J):
                    if all(0<=p[1]<=6*(b+c) and -6*c<=p[0]<=6*a and 0<=p[0]+p[1]<=6*(a+b) for p in t): out.append(t)
    assert len(out)==12*(a*b+b*c+c*a),(len(out),a,b,c)
    return out
def cover(R,orb,limit=60000):
    R=sorted(R,key=lambda c:(sum(p[1] for p in c),2*sum(p[0] for p in c)+sum(p[1] for p in c)))
    idx={c:i for i,c in enumerate(R)}
    bycls={}
    for c in R: bycls.setdefault(home(c)[0],[]).append(home(c)[1])
    pl=[set() for _ in R]
    for O in orb:
        h,v=home(O[0])
        for w in bycls.get(h,[]):
            t=(v[0]-w[0],v[1]-w[1])
            m=0; f=10**9; ok=True
            for c in O:
                i=idx.get(shift(c,t))
                if i is None: ok=False; break
                m|=1<<i; f=min(f,i)
            if ok: pl[f].add(m)
    full=(1<<len(R))-1; cnt=[0]; seen=set()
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
    KIND={}
    nmax=int(sys.argv[1]); cmax=int(sys.argv[2]); tmax=float(sys.argv[3]); t0=time.time()
    regs=[]
    for k in range(1,cmax//6+1):
        for j in range(1,cmax//(6*k)+1):
            for x0 in (0,3): regs.append(('rect',k,j,x0,region_rect(k,j,x0)))
    for a in range(1,6):
        for b in range(0,a+1):
            for c in range(0,b+1):
                if a*b+b*c+c*a and 12*(a*b+b*c+c*a)<=cmax: regs.append(('hex',a,b,c,region_hex(a,b,c)))
    for k,S in grow(nmax):
        S=[p for p in S if simple(p)]
        bal=[p for p in S if signed(p)==(0,0)]
        odd_b=odd_u=unk=tests=0; ex=None
        for P in S:
            b=signed(P)==(0,0); orb=orbit(P)
            for r in regs:
                if len(r[4])%k: continue
                n=len(r[4])//k
                if n%2==0 or n==1: continue
                tests+=1
                a=cover(r[4],orb)
                if a is None: unk+=1
                elif a:
                    if b:
                        odd_b+=1; ex=ex or (P,r[:4],n)
                        if r[0]=='rect' and convex(P) and corners(P)!=[3,3,3,3]: print('  COUNTEREXAMPLE TO CLAIM 1',P,r[:4],n)
                        KIND[(r[0],tuple(corners(P)) if convex(P) else 'not convex')]=KIND.get((r[0],tuple(corners(P)) if convex(P) else 'not convex'),0)+1
                    else: odd_u+=1; print('  COUNTEREXAMPLE TO CLAIM 2',P,r[:4],n)
            if time.time()-t0>tmax: print('time'); break
        print('cells',k,'pieces',len(S),'balanced',len(bal),'tests',tests,'odd tilings: balanced',odd_b,'unbalanced',odd_u,'undecided',unk,'%.0fs'%(time.time()-t0),flush=True)
        if ex: print('   example',ex)
        if time.time()-t0>tmax: break
    print('odd tilings by kind of region and exterior angles of the piece (unit 30 degrees):',KIND)
