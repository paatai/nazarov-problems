# Prop. 3.1 with abstract labels: W(i,r)= union of minimal label sets carrying 7/8 of the u-mass, kappa_Q adversarial; crossing cubes occur. Checks all steps of Section 3.
import numpy as np, math, random, sys
from collections import defaultdict
def nested(a,b):
    (k,j),(kk,jj)=(a,b) if a[0]<=b[0] else (b,a); return (jj>>(kk-k))==j
def run(seed,p):
    rng=random.Random(seed); M=12; n=1<<M; q=p-1; nr=np.random.default_rng(seed)
    S=[(0,0)]; st=[(0,0)]
    while st and len(S)<400:
        k,j=st.pop(rng.randrange(len(st))); budget=.5; kids=[]
        for _ in range(rng.randint(1,5)):
            d=rng.choice([1,2,2,3,3,4])
            if k+d>M: continue
            c=(k+d,(j<<d)+rng.randrange(1<<d))
            if 2.0**-d<=budget+1e-12 and not any(nested(c,b) for b in kids): kids.append(c); budget-=2.0**-d
        S+=kids; st+=kids
    S=sorted(set(S)); cells=lambda c:slice(c[1]<<(M-c[0]),(c[1]+1)<<(M-c[0]))
    lu=np.zeros(n)
    for c in S[1:]:
        if rng.random()<.45: lu[cells(c)]+=rng.choice([1.2,1.6,2.2,3.0])   # principal cubes
        elif rng.random()<.3: lu[cells(c)]-=rng.choice([.5,1.])
    u=2.0**lu*np.exp(.2*nr.standard_normal(n)); K=rng.choice([40,120,400]); h=nr.integers(0,K,n)
    for c in S[1:]:                                                        # concentrated or spread again
        t=rng.random(); s=cells(c); m=s.stop-s.start
        if t<.45: x=nr.random(m)<.97; lab=rng.randrange(K); hh=h[s].copy(); hh[x]=lab; h[s]=hh
        elif t<.8: h[s]=nr.integers(0,K,m)
    cs=np.concatenate([[0],np.cumsum(u)])/n; mass={c:cs[(c[1]+1)<<(M-c[0])]-cs[c[1]<<(M-c[0])] for c in S}; uQ={c:mass[c]*2**c[0] for c in S}
    v=np.full(n,np.inf)
    for c in S: v[cells(c)]=np.minimum(v[cells(c)],(2.0**-rng.choice([0,0,0,1,2,3])/uQ[c])**q)
    vs=np.concatenate([[0],np.cumsum(v)])/n; vm={c:vs[(c[1]+1)<<(M-c[0])]-vs[c[1]<<(M-c[0])] for c in S}
    aQ={c:(uQ[c]**q*vm[c]*2**c[0])**(1/q) for c in S}; mx=max(aQ.values()); v=v/mx**q; vm={c:x/mx**q for c,x in vm.items()}; aQ={c:x/mx for c,x in aQ.items()}
    kap={c:max(1.,1/aQ[c]*2.0**-rng.choice([0,0,1,2])) for c in S}
    i={c:math.floor(math.log2(uQ[c])) for c in S}; r={c:math.floor(math.log2(kap[c])) for c in S}; l={c:max(0,math.floor(-math.log2(aQ[c])+1e-12)) for c in S}
    dist={}
    def D(c):
        if c not in dist: dist[c]=np.bincount(h[cells(c)],weights=u[cells(c)],minlength=K)/u[cells(c)].sum()
        return dist[c]
    W=defaultdict(set)
    for c in S:
        d=D(c); o=np.argsort(-d); k=int(np.searchsorted(np.cumsum(d[o]),7/8))+1; W[(i[c],r[c])]|=set(o[:k].tolist())
    P=max([1.]+[len(w)*2.0**(-q*rr) for (ii,rr),w in W.items()]); B=defaultdict(float)
    for (ii,rr),w in W.items():
        for x in w: B[x]+=2.0**(-q*rr)
    P=max(P,max(B.values()))
    F=[]; pi={}
    for c in S:
        fs=[f for f in F if nested(c,f)]
        if not fs or uQ[c]>2*uQ[max(fs)]: F.append(c); pi[c]=c
        else: pi[c]=max(fs)
    j={c:i[pi[c]]-i[c] for c in S}; assert min(j.values())>=-1; Rm=max(r.values())
    memo={}
    def rs(f,jj):
        if (f,jj) not in memo:
            memo[(f,jj)]=next((rr for rr in range(Rm+1) if (i[f]-jj,rr) in W and D(f)[list(W[(i[f]-jj,rr)])].sum()>=1/32),math.inf)
        return memo[(f,jj)]
    uR=mass[(0,0)]
    for jj in set(j.values()): assert sum(2.0**(-q*rs(f,jj))*mass[f] for f in F if rs(f,jj)<math.inf)<=32*P*uR*(1+1e-9)
    for f in F: assert rs(f,0)<=r[f]
    assert sum(kap[f]**(-q)*mass[f] for f in F)<=32*P*uR
    X=defaultdict(list); R=defaultdict(list); anc=lambda c,d:d[0]<c[0] and nested(c,d)
    for c in S:
        rr=rs(pi[c],j[c]); assert r[c]<=l[c]
        (R[(j[c],l[c]-rr)] if l[c]>=rr else X[(j[c],l[c])]).append(c)
    def one(cl):
        N=np.zeros(n); by=defaultdict(list)
        for c in cl: N[cells(c)]+=uQ[c]; by[pi[c]].append(c)
        G=[c for f,cc in by.items() for c in cc if not any(anc(c,d) for d in cc)]
        return (N**p*v).sum()/n/sum(uQ[c]**p*vm[c] for c in G),G
    lem=max(one(cl)[0] for cl in list(X.values())+list(R.values())); worst=(0,1); ent=0
    for (jj,ll),cl in X.items():
        G=one(cl)[1]
        for a in G:
            wa=list(W[(i[a],r[a])]); assert D(a)[wa].sum()>=7/8-1e-12 and D(pi[a])[wa].sum()<1/32 and pi[a]!=a and 1<=len(wa)<=P*2.0**(q*ll)*(1+1e-9)
            for b in G:
                if anc(b,a): assert anc(pi[b],a)
        for a in G:                                                        # (3.14) for every Q0, not only the extremal one
            V=set(W[(i[a],r[a])]); inside=[b for b in G if anc(b,a)]; bad=[b for b in inside if D(b)[list(V)].sum()<=.75]; bad=[b for b in bad if not any(anc(b,c) for c in bad)]
            assert sum(mass[b] for b in bad)<=mass[a]/2*(1+1e-9)
            good=[b for b in inside if not any(b==c or anc(b,c) for c in bad)]; s=sum(mass[b] for b in good)/mass[a]; assert s<=math.log(len(V)+1)+1e-9; ent=max(ent,s/math.log(len(V)+1))
            m=1+sum(mass[b] for b in inside)/mass[a]; assert m<=2+2*math.log(max(len(W[(i[b],r[b])]) for b in G)+1); worst=max(worst,(m,len(V)))
    tot=np.zeros(n)
    for c in S: tot[cells(c)]+=uQ[c]
    return len(S),len(F),sum(map(len,X.values())),P,lem,worst[0],ent,(tot**p*v).sum()/n/(P*uR)
for p in (1.4,2.,3.5):
    A=np.array([run(s,p) for s in range(150)]); print("p=%.1f: 150 trees, up to %d cubes, %d principal; crossing cubes: %d in %d trees; P in [%.1f,%.1f]; Lemma 3.2 const<=%.1f; Carleson const<=%.2f; (3.14) lhs/rhs<=%.2f; Prop. 3.1: max ratio to P u(R) %.2f"%(p,A[:,0].max(),A[:,1].max(),A[:,2].sum(),(A[:,2]>0).sum(),A[:,3].min(),A[:,3].max(),A[:,4].max(),A[:,5].max(),A[:,6].max(),A[:,7].max()),flush=True)
print("no assertion failed")
