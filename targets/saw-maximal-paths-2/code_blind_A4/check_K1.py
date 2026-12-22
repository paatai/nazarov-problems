# Curated by Paata Ivanisvili
# Brute-force test of Statement K1: all open fillings before and after the surgeries are enumerated. Evidence only.
import random, sys, time
rnd=random.Random(11)
def nb(z): return ((z[0]+1,z[1]),(z[0]-1,z[1]),(z[0],z[1]+1),(z[0],z[1]-1))
def paths(x,y,op,limit=[0]):
    # all self-avoiding paths from x to y in the set op
    out=[]; P=[x]; used={x}
    def rec(z):
        limit[0]+=1
        if limit[0]>200000: raise OverflowError
        if z==y: out.append(tuple(P)); return
        for w in nb(z):
            if w in op and w not in used:
                used.add(w); P.append(w); rec(w); P.pop(); used.discard(w)
    if x in op and y in op: rec(x)
    return out
def fillings(L,op):
    limit=[0]
    def rec(k,op):
        if k==len(L): return [()]
        res=[]
        for p in paths(L[k][0],L[k][1],op,limit):
            for rest in rec(k+1,op-set(p)): res.append((p,)+rest)
        return res
    return rec(0,frozenset(op))
def longest(F):
    m=max(sum(map(len,f)) for f in F); return m,[f for f in F if sum(map(len,f))==m]
def randpath(free,n):
    x=rnd.choice(sorted(free)); P=[x]
    while len(P)<n:
        c=[w for w in nb(P[-1]) if w in free and w not in P]
        if not c: break
        P.append(rnd.choice(c))
    return P
W,H=9,7; Q={(i,j) for i in range(W) for j in range(H)}
t0=time.time(); tests=multi=nplaces=two=0; ratio=0
while time.time()-t0<100 and tests<4000:
    npairs=rnd.choice([1,1,2]); used=set(); r=[]
    for _ in range(npairs):
        free=Q-used
        P=randpath(free,rnd.randint(1,14)); r.append(tuple(P)); used|=set(P)
    extra={z for z in Q-used if rnd.random()<0.15}
    op=used|extra; L=[(p[0],p[-1]) for p in r]
    try: F=fillings(L,op)
    except OverflowError: continue
    m,lon=longest(F)
    if len(lon)!=1: continue
    r=lon[0]; V={z for p in r for z in p}
    # search for places
    cand=[]
    for k,tau in enumerate(r):
        for i in range(len(tau)-1):
            for j in range(i+1,min(len(tau),i+6)):
                seg=set(tau[i:j+1]); rest=V-seg
                Fp={z for z in Q-V if not any(w in rest for w in nb(z))}
                st=[w for w in nb(tau[i]) if w in Fp]
                if not st: continue
                for _ in range(3):
                    U={rnd.choice(st)}; size=rnd.randint(2,11)
                    while len(U)<size:
                        fr=[w for z in U for w in nb(z) if w in Fp and w not in U]
                        if not fr: break
                        U.add(rnd.choice(fr))
                    try: ps=[p for p in paths(tau[i],tau[j],U|{tau[i],tau[j]},[0])]
                    except OverflowError: continue
                    # exclude the direct edge if j=i+1 (0 sites in U)
                    best=max((len(p)-2 for p in ps),default=0)
                    top=[p for p in ps if len(p)-2==best]
                    if best>=j-i and len(top)>=2:
                        hull=U|{w for z in U for w in nb(z)}|seg
                        cand.append((k,i,j,U,top,hull))
    if not cand: continue
    rnd.shuffle(cand); pl=[]
    for c in cand:
        if all(not(c[5]&d[5]) for d in pl): pl.append(c)
        if len(pl)==3: break
    for sub in ([pl] if len(pl)==1 else [pl,pl[:1]]):
        op2=set(op)
        for k,i,j,U,top,hull in sub:
            tau=r[k]; ends={tau[i],tau[j]}
            op2|=U; op2-=set(tau[i+1:j]); op2-={w for z in U for w in nb(z) if w not in U and w not in ends}
        try: F2=fillings(L,op2)
        except OverflowError: continue
        _,lon2=longest(F2)
        pred={tuple(r)}
        for k,i,j,U,top,hull in sub:
            new=set()
            for f in pred:
                p=f[k]; a=p.index(r[k][i]); b=p.index(r[k][j])
                for q in top: new.add(f[:k]+(p[:a]+q+p[b+1:],)+f[k+1:])
            pred=new
        assert set(lon2)==pred,(L,sorted(op),sub)
        tests+=1; nplaces+=len(sub); two+=len(sub)>=2; ratio=max(ratio,len(pred))
print("K1:",tests,"surgeries checked,",two,"of them at two or three places at once; largest number of new longest fillings",ratio,"- no failure")
