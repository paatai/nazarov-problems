# Curated by Paata Ivanisvili
# Independent check of the flow in Lemma 3.1 (staircases). Evidence only; the proof was checked by hand.
# Part A: no zero coordinates. The amount carried by a site depends only on the vector (u_k), k != i, and the recursion
#         refers to smaller vectors only, so it is computed without truncation error and without a parameter m.
# Part B: d = 3, all sites of L_m with level <= 5, zero coordinates included, for small and for large m.
# The lemma claims carried <= 1+eps with eps*|D_m| < 1 only for m >= m_0(d); eps = C tau^(-m/d) decays slowly.
import itertools
def psi_of(tau): return lambda t: 1.0 if t<=1 else tau**(1-t)
def bulk(db,N):
    tau=1+1/(16*db*db); psi=psi_of(tau); f={}
    vec=[u for u in itertools.product(range(N+1),repeat=db) if min(u)<=5]; vec.sort(key=sum)
    mx=[0]*6
    for u in vec:
        h=min(u)
        if h==0: v=1.0
        else:
            v=0.0
            for j in range(db):
                x=tuple(u[l]-(2 if l==j else 1) for l in range(db))
                if min(x)<0: continue
                lx=min(x)
                if lx>3: continue
                v+=f[x]*psi(x[j]-lx)/sum(psi(x[l]-lx) for l in range(db))
        f[u]=v; mx[h]=max(mx[h],v)
    return mx,[1,1-1/(2*db),1,1-1/(4*db*db),1,1]
for db,N in ((1,30),(2,400),(3,60),(4,18)):
    mx,b=bulk(db,N); ok=all(a<=c+1e-12 for a,c in zip(mx,b))
    print("A: d",db+1,"entries up to",N,"carried on levels 0..5",[round(a,5) for a in mx],"bounds",[round(c,5) for c in b],"ok" if ok else "VIOLATED",flush=True)
def info(x):
    M=max(x); i=x.index(M); u={k:M-x[k]-(1 if k<i else 0) for k in range(len(x)) if k!=i}; return i,u,min(u.values())
def full3(m):
    tau=1+1/64; psi=psi_of(tau); L=set()
    for M in range(m//3,m+1):
        for s in range(0,7):
            c=m-2*M+s
            if M-s>=0 and 0<=c<=M: L.update(itertools.permutations((M,M-s,c)))
    by=[[] for _ in range(6)]; I={}
    for x in L:
        I[x]=info(x)
        if I[x][2]<=5: by[I[x][2]].append(x)
    carry={x:1.0 for x in by[0]}; mx=[1.0]+[0]*5
    for h in range(4):
        for x in by[h]:
            c=carry.get(x,0.0)
            if c==0: continue
            i,u,l=I[x]; ks=[k for k in u if x[k]>0]; S=sum(psi(u[k]-l) for k in ks)
            for k in ks:
                y=list(x); y[i]+=1; y[k]-=1; y=tuple(y)
                carry[y]=carry.get(y,0.0)+c*psi(u[k]-l)/S*(2 if y[k]==0 else 1)
    for h in range(1,6): mx[h]=max(carry.get(x,0.0) for x in by[h])
    D=sum(2**sum(1 for a in x if a) for x in by[0]); return mx,D
for m in (30,90,300,900,2000,4000,6000):
    mx,D=full3(m); e=max(max(mx)-1,0); print("B: d 3 m",m,"carried",[round(a,6) for a in mx],"eps*|D_m| =",'%.3g'%(e*D),"< 1" if e*D<1 else "not < 1: m is too small for this flow",flush=True)
