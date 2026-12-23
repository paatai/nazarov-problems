# Curated by Paata Ivanisvili
# Audit of 5.2: the path H in D={-N..N}^d from e^1 to e^2 is built as described there, and all claims about it are checked:
# self-avoiding, inside D, right ends, the sets N_j (5x5 square and all its neighbours) pairwise disjoint and inside D,
# H cap N_j = B_j, x_j-e_1, y_j+e_1; B_j passed in one block; mirror image is a different path; density |H|/|D|, J/|D|.
import itertools, sys
CORE=[(0,0),(0,1),(0,2),(1,2),(1,1),(1,0),(1,-1),(0,-1),(0,-2),(1,-2),(2,-2),(2,-1),(2,0),(2,1),(2,2),(3,2),(4,2),(4,1),(3,1),(3,0),(3,-1),(3,-2),(4,-2),(4,-1),(4,0)]
assert sorted(CORE)==sorted((a,b) for a in range(5) for b in range(-2,3)) and all(abs(p[0]-q[0])+abs(p[1]-q[1])==1 for p,q in zip(CORE,CORE[1:]))
assert [(a,-b) for a,b in CORE]!=CORE and CORE[0]==(0,0) and CORE[-1]==(4,0)
def snake(g,k):                                   # Hamiltonian path of {1..g}^k that starts in (1,..,1)
    if k==1: return [(i,) for i in range(1,g+1)]
    out=[]; sub=snake(g,k-1)
    for i in range(1,g+1): out+=[(i,)+z for z in (sub if i%2 else sub[::-1])]
    return out
def build(d,N):
    g=(N-8)//8
    if g%2: g-=1
    if g<2: return None
    H=[]; blocks=[]
    def go(x):                                    # append a straight segment to x (one coordinate changes)
        p=H[-1]; k=[i for i in range(d) if p[i]!=x[i]]
        assert len(k)<=1
        if k:
            i=k[0]; s=1 if x[i]>p[i] else -1
            for t in range(p[i]+s,x[i]+s,s): H.append(p[:i]+(t,)+p[i+1:])
    zs=[tuple(8*c for c in z) for z in snake(g,d-1)]
    H.append((N,)+(0,)*(d-1)); go((N-4,)+(0,)*(d-1))
    cur=[0]*(d-1)
    for i in range(d-1): cur[i]=8; go((N-4,)+tuple(cur))
    go((N-8,)+zs[0]); side=1
    for r,z in enumerate(zs):
        assert H[-1]==(side*(N-8),)+z
        starts=[8*i+2 for i in range(-N,N) if abs(8*i)<=N-24]
        if side==1:
            for a in sorted(starts,reverse=True):
                go((a+5,)+z); H.extend((a+c,)+((z[0]+b),)+z[1:] for c,b in reversed(CORE)); blocks.append((a,z))
        else:
            for a in sorted(starts):
                go((a-1,)+z); H.extend((a+c,)+((z[0]+b),)+z[1:] for c,b in CORE); blocks.append((a,z))
        go((-side*(N-8),)+z); side=-side
        if r+1<len(zs): go((side*(N-8),)+zs[r+1])
    z=zs[-1]; assert side==1; go((N-2,)+z); cur=list(z)
    for i in range(1,d-1): cur[i]=0; go((N-2,)+tuple(cur))
    cur[0]=1; go((N-2,)+tuple(cur)); go((N,)+tuple(cur))
    return H,blocks
def check(d,N):
    r=build(d,N)
    if r is None: return None
    H,B=r; S=set(H); idx={x:i for i,x in enumerate(H)}
    assert len(S)==len(H) and all(sum(abs(a-b) for a,b in zip(p,q))==1 for p,q in zip(H,H[1:])) and all(abs(a)<=N for x in H for a in x)
    assert H[0]==(N,)+(0,)*(d-1) and H[-1]==(N,1)+(0,)*(d-2)
    seen=set()
    for a,z in B:
        sq={(a+c,z[0]+b)+z[1:] for c in range(5) for b in range(-2,3)}; Nj=set(sq)
        for x in sq:
            for i in range(d):
                for s in (-1,1): Nj.add(x[:i]+(x[i]+s,)+x[i+1:])
        assert not (Nj&seen) and all(abs(t)<=N for x in Nj for t in x); seen|=Nj
        assert Nj&S==sq|{(a-1,)+z,(a+5,)+z}
        i=sorted(idx[x] for x in sq); assert i[-1]-i[0]==24 and {H[i[0]],H[i[-1]]}=={(a,)+z,(a+4,)+z}
    vol=(2*N+1)**d; return len(H)/vol,len(B)/vol,len(B)
print("Curated by Paata Ivanisvili")
for d,Ns in ((2,list(range(26,130))+[200,333]),(3,list(range(26,70))),(4,[26,27,32,33,40,41])):
    out=[(N,check(d,N)) for N in Ns]; ok=[(N,r) for N,r in out if r]; print("d=%d: H built and all claims checked for %d values of N (%d..%d); smallest |H|/|D| %.4f, smallest J/|D| %.5f, at the largest N: |H|/|D| = %.4f, J = %d"%(d,len(ok),ok[0][0],ok[-1][0],min(r[0] for N,r in ok),min(r[1] for N,r in ok),ok[-1][1][0],ok[-1][1][2]))
